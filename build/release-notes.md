Git LFS 3.8.1 with one change: `git lfs dehydrate` turns checked-out LFS files back into pointer files to free disk space, and `--drop-objects` also removes their copies in `.git/lfs` once the commit is on the remote. Modified files are never touched. See [the mod's page](https://github.com/modjolt/git-lfs-dehydrate) for what it does and does not do.

Built from Git LFS's source at v3.8.1 (`a662a6db`) and [the patch in this repository](https://github.com/modjolt/git-lfs-dehydrate/blob/main/dehydrate/patch.diff) by [a public workflow](https://github.com/modjolt/git-lfs-dehydrate/blob/main/.github/workflows/release.yml), which runs Git LFS's Go tests for its commands and the shell tests for dehydrate, checkout, prune and completion, then the mod's checks with each download on Linux x64, Linux ARM64 and macOS Intel. The macOS Apple silicon file was tried the same way on an Apple silicon Mac by hand. `gh attestation verify <file> --repo modjolt/git-lfs-dehydrate` shows where a file was built.

| File | For |
|---|---|
| `git-lfs-dehydrate_linux_amd64.tar.gz` | Linux, x64 |
| `git-lfs-dehydrate_linux_arm64.tar.gz` | Linux, ARM64 |
| `git-lfs-dehydrate_darwin_arm64.tar.gz` | macOS, Apple silicon |
| `git-lfs-dehydrate_darwin_amd64.tar.gz` | macOS, Intel |

Each holds one `git-lfs` binary. Put it in place of the `git-lfs` on your `PATH` (keep the old one); repositories and settings stay as they are, and everything else works as in Git LFS 3.8.1. `git lfs version` says `git-lfs/3.8.1-modjolt.1`. There is no Windows build.

On a Mac, a file downloaded in a browser needs `xattr -d com.apple.quarantine git-lfs` before it starts.

Not made or endorsed by Git LFS's maintainers. Git LFS is MIT licensed; the source of this build is Git LFS v3.8.1 plus the patch linked above.
