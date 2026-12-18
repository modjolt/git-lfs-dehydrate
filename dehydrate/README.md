<!-- modjolt:generated start -->

# git-lfs/git-lfs: git lfs dehydrate [--drop-objects] [<path>...]: turn checked-out LFS files…

**Author not named**

A community mod. Not reviewed by ModJolt. Not endorsed by git-lfs.

git lfs dehydrate [--drop-objects] [<path>...]: turn checked-out LFS files back into pointer files to free disk space (the opposite of git lfs checkout), skipping modified files and keeping git status clean; --drop-objects also removes their local copies in .git/lfs/objects, but only when HEAD is on the remote, never objects of unpushed commits or stashes

![A terminal: assets and .git/lfs take 172M each; git lfs dehydrate --drop-objects 'assets/**' dehydrates 3 files and removes 3 local objects; then assets takes 12K and .git/lfs 0B, git status shows onl](evidence/dehydrate.png)

_A terminal: assets and .git/lfs take 172M each; git lfs dehydrate --drop-objects 'assets/**' dehydrates 3 files and removes 3 local objects; then assets takes 12K and .git/lfs 0B, git status shows onl (mod content `6aa4495576e5`, 2026-12-18)._

## Use

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** There is no link to paste. The request appears when the mod is published. Until then this copy is the mod.

To run it yourself: approve it in your own terminal, then `modjolt use`.

Nothing from the mod runs until you approve it in your own terminal. ModJolt is tested with Node.js 20, 22 and 24.

## Share

Nothing is sent until you approve a publish plan in your own terminal. The repository would be under your GitHub account. The description would not call it an official ModJolt mod.

## Where it runs, and what was checked

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. The checks ran the app on the host. | Code: commit `a662a6dbfedf` (from tag `v3.8.1`), mod content `6aa4495576e5`. Environment: macOS 27.3 (Apple silicon), on the host. Checks: dehydrate passed, stock-unchanged passed. Date: 2026-12-18. ModJolt 0.4.0-rc.6. |
| Linux | Not recorded. | Not recorded. |

ModJolt has not reviewed this mod. The author's own verification is not assumed: ModJolt runs every check again on your machine when you import it.

## What it does and does not do

It changes these files of git-lfs/git-lfs at commit `a662a6dbfedf` (from tag `v3.8.1`):

- `commands/command_dehydrate.go`
- `docs/man/git-lfs-dehydrate.adoc`
- `docs/man/git-lfs.adoc`
- `t/t-dehydrate.sh`

| Check | What it shows | Command |
|---|---|---|
| `dehydrate` | proof: failed without the mod, passed with it | `python3 "$MODJOLT_CHECKS/dehydrate.py" dehydrate` |
| `stock-unchanged` | guard: passed with and without the mod | `python3 "$MODJOLT_CHECKS/dehydrate.py" stock` |

Flagged by the automatic screen (shown again before you approve):

- build or shell scripts (t/t-dehydrate.sh)
- runs other programs or evaluates code (commands/command_dehydrate.go)
- names a new network address: git-lfs.github.com (t/t-dehydrate.sh)

It does not touch your existing copies of git-lfs or their data: your agent fetches a fresh copy. Undo restores code, not data the app stored while the mod ran. A check proves the behaviour it tests, not that the code is safe.

**Safety.** Someone else's code. Its checks, dependency install and build then run in the operating system's sandbox and with no network (the dependency download alone reaches package hosts, pinned by the lock file, and runs nothing; the rest of the install and builds then run sandboxed without network). The app then runs with your own rights.

## Licence

- Upstream: [git-lfs/git-lfs](https://github.com/git-lfs/git-lfs), MIT; its licence file: [UPSTREAM-LICENSE.md](UPSTREAM-LICENSE.md) (`LICENSE.md`). The change follows the upstream licence.
- This repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)), unless their creator says otherwise.
- Independent of the git-lfs/git-lfs project. Licence notices stay if the credit below is removed.

<!-- modjolt:generated end -->

Made with [ModJolt](https://github.com/modjolt/modjolt). This line may be removed. The licence notice stays.
