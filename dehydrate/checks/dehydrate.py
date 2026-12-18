"""Checks for the dehydrate mod of git-lfs.

  python3 dehydrate.py dehydrate   the new command: git lfs dehydrate turns clean LFS files back into pointers,
                                   --drop-objects frees the local copies only when they are safe on the remote
  python3 dehydrate.py stock       what must not change: checkout, ls-files and prune behave as before

Everything runs offline: the remote is a bare repository in a temporary folder (Git LFS's file transfer).
git-lfs is $GIT_LFS_BIN or $MODJOLT_BUILD/git-lfs; it is put first on PATH so Git's filters use it.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LFS = Path(os.environ.get('GIT_LFS_BIN') or Path(os.environ.get('MODJOLT_BUILD', '.')) / 'git-lfs').resolve()
POINTER = b'version https://git-lfs.github.com/spec/v1\n'


def fail(msg):
    print('FAIL: ' + msg)
    sys.exit(1)


def ok(msg):
    print('ok: ' + msg)


class Repo:
    def __init__(self):
        self.root = Path(os.path.realpath(tempfile.mkdtemp(prefix='lfs-')))
        bindir = self.root / 'bin'
        bindir.mkdir()
        shutil.copy2(LFS, bindir / 'git-lfs')
        home = self.root / 'home'
        home.mkdir()
        self.env = {**os.environ, 'HOME': str(home), 'GIT_CONFIG_NOSYSTEM': '1', 'XDG_CONFIG_HOME': str(home),
                    'PATH': f'{bindir}{os.pathsep}{os.environ["PATH"]}', 'GIT_TERMINAL_PROMPT': '0'}
        for k, v in [('user.name', 'check'), ('user.email', 'check@example.com'), ('init.defaultBranch', 'main')]:
            self.git('config', '--global', k, v, cwd=self.root)
        self.git('lfs', 'install', '--skip-repo', cwd=self.root)
        self.git('init', '-q', '--bare', 'origin.git', cwd=self.root)
        self.git('clone', '-q', 'origin.git', 'work', cwd=self.root)
        self.work = self.root / 'work'

    def git(self, *args, cwd=None, check=True):
        r = subprocess.run(['git', *args], cwd=cwd or self.work, env=self.env, capture_output=True, text=True)
        if check and r.returncode != 0:
            fail(f'git {" ".join(args)} exited {r.returncode}: {(r.stdout + r.stderr)[-600:]}')
        return r

    def write(self, name, data):
        p = self.work / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        return hashlib.sha256(data).hexdigest()

    def read(self, name):
        return (self.work / name).read_bytes()

    def obj(self, oid):
        return self.work / '.git' / 'lfs' / 'objects' / oid[:2] / oid[2:4] / oid

    def status(self):
        return self.git('status', '--porcelain').stdout

    def close(self):
        shutil.rmtree(self.root, ignore_errors=True)


def setup(r):
    r.git('lfs', 'track', '*.bin')
    data = {name: os.urandom(200_000 + i) for i, name in enumerate(['a.bin', 'dir/c d.bin', 'm.bin'])}
    oids = {name: r.write(name, d) for name, d in data.items()}
    r.git('add', '.')
    r.git('commit', '-qm', 'three LFS files')
    r.git('push', '-q', 'origin', 'main')
    return data, oids


def dehydrate():
    r = Repo()
    try:
        data, oids = setup(r)
        r.write('m.bin', b'local edit, not committed\n' * 100)
        out = r.git('lfs', 'dehydrate')
        for name in ['a.bin', 'dir/c d.bin']:
            got = r.read(name)
            if not got.startswith(POINTER) or oids[name].encode() not in got or len(got) > 200:
                fail(f'{name} should now be its pointer file, got {len(got)} bytes starting {got[:60]!r}')
        if r.read('m.bin') != b'local edit, not committed\n' * 100:
            fail('the modified m.bin must be left alone')
        if 'm.bin' not in out.stdout + out.stderr:
            fail(f'the output should name the skipped modified file m.bin: {out.stdout + out.stderr!r}')
        st = r.status()
        if st.strip() != 'M m.bin':
            fail(f'git status should show only the local edit to m.bin, got {st!r}')
        ok('git lfs dehydrate: a.bin and "dir/c d.bin" are pointer files again, the modified m.bin is skipped and named, git status shows only m.bin')
        if not all(r.obj(oids[n]).exists() for n in ['a.bin', 'dir/c d.bin']):
            fail('without --drop-objects the local copies in .git/lfs/objects must stay')
        r.git('lfs', 'checkout')
        if r.read('a.bin') != data['a.bin'] or r.read('dir/c d.bin') != data['dir/c d.bin']:
            fail('git lfs checkout should bring the contents back from the local copies')
        if r.status().strip() != 'M m.bin':
            fail(f'after git lfs checkout git status should be as before, got {r.status()!r}')
        ok('without --drop-objects the local copies stay, and git lfs checkout brings the files back unchanged')

        r.git('lfs', 'dehydrate', '--drop-objects', 'a.bin')
        if r.obj(oids['a.bin']).exists():
            fail('--drop-objects a.bin should remove the local copy of a.bin (its commit is on origin)')
        if not r.obj(oids['dir/c d.bin']).exists() or r.read('dir/c d.bin') != data['dir/c d.bin']:
            fail('a file that was not named must not be touched')
        r.git('lfs', 'pull')
        if r.read('a.bin') != data['a.bin']:
            fail('git lfs pull should download a.bin again from origin')
        ok('--drop-objects a.bin removes only that local copy; git lfs pull downloads it back from origin, unchanged')

        oid = r.write('new.bin', os.urandom(150_000))
        r.git('add', 'new.bin')
        r.git('commit', '-qm', 'not pushed yet')
        before = r.read('new.bin')
        res = r.git('lfs', 'dehydrate', '--drop-objects', 'new.bin', check=False)
        if res.returncode == 0 or not r.obj(oid).exists() or r.read('new.bin') != before:
            fail(f'with an unpushed HEAD, --drop-objects must refuse and change nothing (exit {res.returncode}, '
                 f'object kept {r.obj(oid).exists()}): {(res.stdout + res.stderr)[-300:]!r}')
        ok('with a commit that is not on origin yet, --drop-objects refuses and changes nothing: '
           + (res.stdout + res.stderr).strip().splitlines()[-1][:110])
        print('OK: git lfs dehydrate frees working-tree space safely, and --drop-objects only what origin has')
    finally:
        r.close()


def stock():
    r = Repo()
    try:
        data, oids = setup(r)
        ls = r.git('lfs', 'ls-files').stdout
        if ls.count(' * ') != 3:
            fail(f'git lfs ls-files should list three checked-out files, got {ls!r}')
        r.git('lfs', 'prune')
        if not all(r.obj(o).exists() for o in oids.values()):
            fail('git lfs prune must keep the objects of the current checkout')
        (r.work / 'a.bin').unlink()
        r.git('checkout', '--', 'a.bin')
        if r.read('a.bin') != data['a.bin'] or r.status() != '':
            fail('git checkout should restore a.bin through the LFS filter')
        ok('without the new command: ls-files, prune and checkout behave as before')
        print('OK: the rest of git-lfs is unchanged')
    finally:
        r.close()


if __name__ == '__main__':
    {'dehydrate': dehydrate, 'stock': stock}[sys.argv[1]]()
