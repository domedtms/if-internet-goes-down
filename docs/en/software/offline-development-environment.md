# Rebuild a command-line tool from a Git backup

[Project home](../../../README.md) · [Italiano](../../it/software/offline-development-environment.md)

If the laptop disappears, which part of your project can you still build? Try it with a real file from this repository. You will restore `main` from a Git bundle, package the existing note-search script as a Python application and start its command-line interface. The exercise needs Git, CPython **3.12** with its standard library and a POSIX shell. It fits on a spare drive and needs no model weights.

## Decide exactly which revision to keep

Start with a complete local clone containing the [note-search script](../../examples/ai/search_notes.py) on local branch `main`. With network access, fetch the branch you intend to archive and compare its commit with your local `main`. If you only have a shallow or partial clone, obtain a full clone of the intended revision first. Work from the repository root and inspect the output below. Write down the full commit ID of `main`, the branch name, Git version and original remote URL with any embedded credentials removed.

```sh
git status --short --branch --untracked-files=all
git rev-parse --is-shallow-repository
git rev-parse refs/heads/main
git submodule status --recursive
```

From that root, create a **new sibling directory**. The chained command stops if the kit name already exists. The branch name selects its complete reachable history. To keep another branch or tag, name its ref as an additional argument after `main`. Avoid revision ranges for a standalone recovery copy. An incremental bundle may require an earlier commit already present at the destination. [Git bundle format and prerequisites](https://git-scm.com/docs/git-bundle)

```sh
mkdir ../recovery-kit &&
  git bundle create ../recovery-kit/project.bundle refs/heads/main &&
  git bundle verify ../recovery-kit/project.bundle &&
  git bundle list-heads ../recovery-kit/project.bundle
```

![The bundle follows main through three connected commits. Changes in the working directory, a submodule repository and Git LFS objects have separate recovery paths.](../../../assets/diagrams/software/bundle-boundary.svg)

*Illustrative history. Compare the ID next to `refs/heads/main` with your own record.*

| Where the missing material lives | What to bring |
| --- | --- |
| Working tree and index | Uncommitted edits, staged changes, ignored files and untracked fixtures need their own copy. Inspect `git diff` and `git diff --cached`. Back up the actual files you need, with permissions, plus a note of staged versus unstaged work if that matters. Inspect ignored build inputs separately. Exclude credentials. |
| Submodules | The parent records a commit ID and `.gitmodules`. For each required submodule, including nested ones, make a standalone bundle from a named ref reaching the recorded commit. Keep a path-to-bundle map. In the restored parent run `git submodule init`, clone each local bundle into its recorded empty path and check out the recorded commit there. Repeat from each parent for nested modules and compare `git submodule status --recursive` with your record. [Git submodules](https://git-scm.com/docs/gitsubmodules) |
| Git LFS | A pointer is enough to reconstruct the Git tree. Opening the asset also requires its content. While connected, materialize the files for the exact revision with Git LFS. Preserve those files with their paths and independent checksums, or back up the LFS object store with its tools. For a bundle with LFS, clone with `GIT_LFS_SKIP_SMUDGE=1` and restore the matching payloads before opening a representative asset. [Git LFS](https://git-lfs.com/) |
| Remotes and local settings | The new clone’s `origin` points at the bundle. Keep the original URL separately for reconnection. Save any required hooks and reviewed local configuration explicitly. The bundle does not carry the original `.git/config`, hooks or reflogs. |

## Pack tools that will start on the replacement machine

For this Python build on Ubuntu 24.04 amd64, first start a spare machine from your [verified installation media](offline-operating-systems.md). Record the installed OS and architecture, `git --version`, `python3 --version`, and test `python3 -m zipapp --help`. Preserve the original media and the exact offline installation packages for any missing tools, including all dependencies absent from that base. A copied `/usr/bin/python3` depends on the system libraries and Python standard library. Run the tests on the restored base before putting the media away.

For an editor, the Linux **VS Code `.tar.gz`** supports portable mode. Keep the original archive, release/build identifier, target architecture, license and a trusted transfer digest. Extract it into a new directory and create `data/` beside its `code` executable. Use the vendor’s Linux sandbox prerequisites for that installation and filesystem. Start `./code` there and open a restored source file. Carry exact publisher-provided `.vsix` files for necessary extensions, including their required extensions and any language servers, debug adapters or SDKs downloaded on first use. Install from **Extensions → … → Install from VSIX…** in the fresh copy and trigger the feature offline. An ordinary local text editor is enough for the exercise below. Check Microsoft’s binary terms and each extension’s terms before sharing. [Portable mode](https://code.visualstudio.com/docs/setup/portable) · [VSIX installation](https://code.visualstudio.com/docs/configure/extensions/extension-marketplace) · [VS Code license](https://code.visualstudio.com/license)

For the [npm exercise](offline-package-management.md), a concrete runtime is `node-v24.23.0-linux-x64.tar.xz` for compatible glibc Linux x64. Keep the archive and signed checksum list from its version directory. Verify the signature using trusted Node release keys, then match the archive’s SHA-256 against the authenticated list. Extract into a fresh directory, prepend its `bin/` to the current shell’s `PATH` and check `command -v node`, `node -v` and `npm -v`. For a native project also keep the exact compiler, linker, make, headers, SDKs and system libraries as installable packages for the target. Compile and run one of the project’s native targets on the clean machine. The Python build below needs no C compiler. [Node 24.23.0 release files](https://nodejs.org/dist/v24.23.0/) · [Node release keys and verification](https://github.com/nodejs/release-keys)

### If the project needs a portable compiler

For a small Go project on the same Linux x86-64 machine, keep the official `go1.27.3.linux-amd64.tar.gz` archive. From a new directory containing that file, check the release digest below against the official download page, then extract into the empty destination. This puts the compiler and standard library under the local `go/` directory. Preserve that distribution’s license. [Go downloads and SHA-256 values](https://go.dev/dl/) · [Go toolchain selection](https://go.dev/doc/toolchain)

```sh
sha256sum -c <<'SUM' && tar -xzf go1.27.3.linux-amd64.tar.gz
65efbc80fdc1fa2cd2631cad5b481777a68e8725f34e89f50fc6ac714e379b40  go1.27.3.linux-amd64.tar.gz
SUM
```

With networking disconnected, these commands compile and execute a program using only the standard library. Expect `kit OK`. `GOTOOLCHAIN=local` keeps the selected compiler in use and `GOPROXY=off` disables module downloads. For a real module, preserve its `go.mod`, `go.sum` and complete vendor directory and test its actual build with `-mod=vendor`. A project using cgo also needs a compatible C toolchain and its native libraries.

```sh
mkdir smoke && cd smoke &&
  printf '%s\n' 'package main' 'import "fmt"' 'func main() { fmt.Println("kit OK") }' > main.go &&
  GOTOOLCHAIN=local GOPROXY=off ../go/bin/go build -o kit-check main.go &&
  ./kit-check
```

## Restore, build and run

Copy the bundle and your commit record to a separate drive. Keep a SHA-256 record of the bundle independently and compare it after transfer. In a new empty directory containing only the restored `project.bundle`, disconnect the network and detach the original drive. Clone the saved branch explicitly. Compare the printed commit with your record before building.

```sh
git clone --branch main ./project.bundle restored &&
  git -C restored rev-parse HEAD &&
  git -C restored fsck --full
```

From that same directory build a `.pyz` using only the restored source. Python runs `__main__.py` when it opens this archive. The build directory and its output sit beside the clone, so the restored source stays clean. [Python zipapp](https://docs.python.org/3.12/library/zipapp.html)

```sh
mkdir app &&
  cp restored/docs/examples/ai/search_notes.py app/__main__.py &&
  python3 -m zipapp app -o search-notes.pyz &&
  python3 search-notes.pyz --help
```

The help should list `build` and `find`. In this fresh directory with no `notes/`, run `python3 search-notes.pyz build`. The expected failure is `Place UTF-8 .txt files in notes/ first.` This checks both startup and an application code path with a known outcome. The full [document-search workflow](../ai/offline-document-intelligence.md) also needs its texts, model files and local service. For your own project keep one small real input and its expected output, rebuild from the recovered source and compare results. A missing executable points to the tool kit. A missing import points to the dependency kit. A clean clone with missing data points back to the material outside the bundle.

*Checked 1 December 2026. A local bundle of the merged project was cloned into a fresh directory and the Python archive was built and run there. Editor, native compiler and replacement-machine installation are separate reader tests.*
