# Reinstall a project’s packages with the network disconnected

[Project home](../../../README.md) · [Italiano](../../it/software/offline-package-management.md)

Suppose a project turns Markdown notes into HTML. Saving the source and its list of dependencies gets you halfway. The other half is being able to turn `# Kit` into `<h1>Kit</h1>` in a fresh directory, using only the files on your backup. Here are two independent versions of that test, for Python and Node.js. Use a disposable project directory for each.

## Python · keep the wheels named by the lock

Use CPython **3.12** with working `venv`, `ensurepip` and pip on the target OS. On Ubuntu prepare the matching `python3-venv` support in advance. Record `python3 --version`, `python3 -m pip --version` and `python3 -m pip debug --verbose` on the preparation machine. Work on a machine matching the restore target. These two wheels are tagged `py3-none-any`. A native wheel may require a particular Python implementation and ABI, CPU, OS and libc. For such a project make a separate tested wheelhouse per target. [pip download and target selection](https://pip.pypa.io/en/stable/cli/pip_download/)

![The project requires markdown-it-py, which requires mdurl. Each of the two pinned packages has a wheel in the offline directory.](../../../assets/diagrams/software/wheelhouse.svg)

*Illustrative dependency tree for this exact example, without extras.*

Save the following as `requirements.lock`. The base install of `markdown-it-py` requires `mdurl`. Each SHA-256 below comes from the **wheel** entry for that exact release on PyPI. The source archive has a different hash. For your own project lock every resolved dependency, including enabled extras and platform-specific requirements, and record the hashes of the files you approve. A hash binds the install to particular bytes. Both example releases declare MIT. Keep the license texts and any third-party notices shipped inside each wheel. [Parser release](https://pypi.org/project/markdown-it-py/4.3.0/) · [mdurl release](https://pypi.org/project/mdurl/0.1.2/) · [pip hash checking](https://pip.pypa.io/en/stable/topics/secure-installs/)

```text
markdown-it-py==4.3.0 --hash=sha256:7aa1511a46c39138de78d9eba92ce47e63124d8003fc98b3a351909e04239efa
mdurl==0.1.2 --hash=sha256:84008a41e51615a49fc9966191ff91509e3c40b939176e643fd50a5c2196b8f8
```

While connected, run this beside the lock. Expect two `.whl` files. If pip cannot find a compatible wheel, stop here. Build and verify that wheel on the intended platform while connected, with its compiler, headers and build dependencies, or choose a supported target. Update the lock with the verified artifact before retrying.

```sh
mkdir wheels && python3 -m pip download --only-binary=:all: \
  --require-hashes --dest wheels -r requirements.lock
```

Transfer `wheels/` and `requirements.lock` into a fresh recovery directory. Disconnect the network and unmount the preparation drive. In that directory create a new virtual environment, install and test. `--no-cache-dir` prevents a previous pip download from rescuing an incomplete copy. Expect `pip check` to report no broken requirements and the last command to print `<h1>Kit</h1>`. Recreate the environment when moving computers. [pip install](https://pip.pypa.io/en/stable/cli/pip_install/)

```sh
python3 -m venv .venv &&
  .venv/bin/python -m pip install --no-cache-dir --no-index --find-links=./wheels \
    --only-binary=:all: --require-hashes -r requirements.lock &&
  .venv/bin/python -m pip check &&
  .venv/bin/python -c 'from markdown_it import MarkdownIt; print(MarkdownIt().render("# Kit").strip())'
```

## npm · fill a dedicated cache and prove a cold install

Use a compatible **Node.js 24 LTS and npm 11** pair. Record exact versions with `node -v` and `npm -v`, and record `node -p 'process.platform + " " + process.arch'`. Save the matching Node distribution. Start in an empty directory on the target platform. Create a small project and its lock while connected. The lock pins the parser and the packages it pulls in, including `linkify-it`. For an existing application, use its own reviewed `package.json`, `package-lock.json`, workspace source and project npm settings. [Markdown-it](https://github.com/markdown-it/markdown-it) · [Node release lines](https://nodejs.org/en/about/previous-releases)

```sh
mkdir project npm-cache && cd project &&
  npm init -y &&
  npm install --package-lock-only --save-exact --ignore-scripts --no-audit --no-fund markdown-it@15.0.3
```

**`npm ci` removes the target project’s existing `node_modules`.** Check `pwd` and both manifest names before each run. Use the disposable `project` copy. With the network still available, populate the sibling cache using the actual install settings and run the conversion. `npm cache verify` checks the stored entries. A successful command here alone cannot establish that the transferred cache is complete. [npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci/) · [npm cache](https://docs.npmjs.com/cli/v11/commands/npm-cache/)

```sh
npm ci --cache ../npm-cache --include=dev --include=optional --no-audit --no-fund &&
  npm cache verify --cache ../npm-cache &&
  printf '# Kit\n' | ./node_modules/.bin/markdown-it
```

On the recovery machine, recreate the two sibling directories from the backup. Copy the **complete** prepared `npm-cache/`, including `_cacache`, and just the two manifests into the new `project/` for this example. Start without `node_modules`, with the network disconnected, then run the following from the restored `project/`. Expect the same heading. Keep the known-good cache snapshot read-only and use a writable copy during rehearsal. npm treats its cache as disposable. For a long-lived project also retain approved package tarballs and their lockfile integrity records so a lost cache can be rebuilt and tested while connected.

```sh
npm ci --offline --cache ../npm-cache --include=dev --include=optional --no-audit --no-fund &&
  printf '# Kit\n' | ./node_modules/.bin/markdown-it
```

## When the real application still fails

- **Cache miss or lock mismatch.** An `ENOTCACHED` error identifies a request npm could not satisfy. Return to the preparation copy and repeat with the same npm version, registry, lock, workspaces and tree-shaping settings such as `legacy-peer-deps`. Keep necessary project configuration without credentials. A cache warmed on macOS can omit Linux-only optional binaries. Exercise every feature that depends on one. [npm offline mode](https://docs.npmjs.com/cli/v11/using-npm/config/#offline)

- **Install succeeds, build fails.** Lifecycle scripts may contact other servers, invoke Git or download a prebuilt binary. `--offline` governs npm’s requests. Disconnect the machine to test child processes too. Preserve required file/Git dependencies, external downloads with checksums, and any approved script settings. Native addons can require matching Node headers, Python, make, C/C++ toolchain and system libraries. `--ignore-scripts` can leave those addons unusable. Run the project’s actual build and tests on the matching OS, CPU and libc before sealing the kit. [node-gyp prerequisites](https://github.com/nodejs/node-gyp) · [Development environment recovery](offline-development-environment.md)

Keep the lock, runtime archive, package bytes and per-package license and notice files together. Private packages may have separate access and copying terms. Keep any credentials outside the distributable kit.

*Checked 1 December 2026 against pip and npm documentation and registry release records. The dependency installations and platform-specific builds are reader tests.*
