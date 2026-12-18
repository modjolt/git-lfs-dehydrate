# Git LFS, with git lfs dehydrate

<!-- modjolt:generated start -->
<img src="images/modjolt-mark.png" alt="ModJolt" width="160">

**Official [ModJolt](https://github.com/modjolt/modjolt) mod.** ModJolt: you describe the feature you want in an app, Claude Code builds it, and ModJolt keeps it working when the app updates. Not endorsed by Git LFS's maintainers.

![A terminal: assets and .git/lfs take 172M each; git lfs dehydrate --drop-objects 'assets/**' dehydrates 3 files and removes 3 local objects; then assets takes 12K and .git/lfs 0B, git status shows only the edited main.c, and git lfs pull brings assets back to 172M](images/dehydrate.png)

Free the disk space your LFS files take, without breaking the repository: `git lfs dehydrate` turns checked-out LFS files back into their small pointer files, the opposite of `git lfs checkout`. Add `--drop-objects` and the copies in `.git/lfs` go too, once the commit is on the remote. `git status` stays clean, files with local changes are never touched, and `git lfs pull` brings everything back. For [Git LFS](https://github.com/git-lfs/git-lfs) 3.8.1.

**Get it.** One `git-lfs` binary: put it on your PATH ahead of the one you have, or replace it. It reads and writes the same repositories and pointer files as stock Git LFS. On Linux x64:

```bash
curl -fsSL https://github.com/modjolt/git-lfs-dehydrate/releases/download/v1/git-lfs-dehydrate_linux_amd64.tar.gz | tar xz && ./git-lfs/git-lfs version
```

[All downloads](https://github.com/modjolt/git-lfs-dehydrate/releases/latest): Linux x64 and ARM64, macOS Apple silicon and Intel.

**Asked for in** [git-lfs #1189](https://github.com/git-lfs/git-lfs/issues/1189).

## Install

**Runs on macOS.** Not tried on Linux yet.

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** Paste:

```text
Give me git-lfs/git-lfs with this exact mod: https://github.com/modjolt/git-lfs-dehydrate/tree/795bd2b3138d825f9a5f99990fe269b6e2ac0998/dehydrate and nothing else. Use ModJolt from its Claude Code plugin; if ModJolt is not installed, stop and ask me to run /plugin install modjolt --marketplace modjolt/modjolt first. Use a fresh copy of the Git LFS version the mod names. Show me what the mod changes and stop for my own approval before any third-party code runs. Then open the working app.
```

Nothing from the mod runs until you approve it in your own terminal. The link is pinned to commit `795bd2b3138d825f9a5f99990fe269b6e2ac0998`.

## What it does and does not do

Git LFS gets one command, `git lfs dehydrate [--drop-objects] [--dry-run] [<glob-pattern>...]`.

- Each LFS file whose content is exactly the object in `HEAD` is replaced with its pointer file, written to a temporary file first and keeping its permissions. Git's index is refreshed, so `git status` shows nothing new.
- Files with local changes are skipped and named. Missing files and files that are already pointers are left alone.
- Glob patterns limit it to some paths, as with `git lfs checkout`.
- `--drop-objects` also removes the local copies in `.git/lfs/objects`. It only runs when `HEAD` is on the remote that `git lfs prune` checks (`origin` by default); otherwise it stops before changing anything. Objects that unpushed commits or stashes need are always kept, the same rule `git lfs prune` uses.
- `--dry-run` shows what would happen.
- `git lfs help dehydrate`, a man page and a shell test in Git LFS's own suite come with it.

Limits: like `git lfs prune` without `--verify-remote`, `--drop-objects` trusts that a pushed commit's objects reached the LFS server and does not ask the server. It works on the current checkout only, not other worktrees. The workarounds in the thread either reset the whole working tree (`git read-tree` plus `checkout -f`) or throw away local changes to LFS files (`rm` plus `git checkout`); this command replaces only clean LFS files.

**Create.** Ask Claude to extend this mod and keep these checks. That stays on your machine until you share it.

**Share.** A mod you publish is a community mod under your name. It is not an official ModJolt mod.

## Checks and the tested code

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. | 2026-12-18, on a Mac. Code: Git LFS v3.8.1, mod tree `795bd2b3138d825f9a5f99990fe269b6e2ac0998`. Evidence: `dehydrate/images/dehydrate.png` in that tree. Checks: `dehydrate` and `stock-unchanged`. |
| Linux | The app can run on Linux. | Not recorded. |

Needs Go 1.25 or newer. The checks need Python 3.8 or newer and Git. The download at the top needs neither Go nor ModJolt.

## Licence

Independent mod, not endorsed by Git LFS's maintainers; the code change follows Git LFS's MIT licence ([UPSTREAM-LICENSE](dehydrate/UPSTREAM-LICENSE)); this repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)).

Made with [ModJolt](https://github.com/modjolt/modjolt). Make the feature. Keep the change. Share the feature, not the fork.
<!-- modjolt:generated end -->
