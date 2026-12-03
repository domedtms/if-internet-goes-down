# Keep a searchable Python manual on a spare drive

[Project home](../../../README.md) · [Italiano](../../it/software/offline-developer-documentation.md)

A script fails on a colleague’s laptop because it reads a UTF-8 file using the system’s default encoding. Can you look up the right argument on that laptop with the network disconnected? An extracted copy of the Python manual gives you a simple acceptance test, even in a browser that has never visited python.org.

## Save a complete edition

On the target, run `python3 --version`. This example follows CPython **3.12** on Ubuntu and the English **3.12.16** manual. Match the minor series first, then note any patch difference. From the 3.12 documentation download page choose **HTML → .zip**. Put `python-3.12-docs-html.zip` in a new directory. That filename follows the minor series and may be reused for a later build. Record the full edition shown in `index.html`, download URL and date beside the archive. [Official downloads](https://docs.python.org/3.12/download.html)

From that directory, record a transfer checksum and keep a second copy of the digest somewhere you trust. Extract into a fresh directory, preserving `_static`, the indexes and every module page. The checksum lets you recognize these bytes after a move. Its authority comes from when and where you obtained that first copy.

```sh
sha256sum python-3.12-docs-html.zip > docs.sha256
mkdir manual && unzip -q python-3.12-docs-html.zip -d manual
```

## Find an answer from the files

Disconnect from the network and open `manual/python-3.12-docs-html/index.html` from the file manager. Follow **Global module index → pathlib**, then use the browser’s Find command for `Path.read_text`. The method accepts `encoding`. Try the answer below in any empty directory with Python 3.12. TemporaryDirectory keeps the example’s file separate from your own notes. Expect `caffè`. [Official pathlib reference](https://docs.python.org/3.12/library/pathlib.html#pathlib.Path.read_text)

```sh
python3 - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as work:
    note = Path(work) / "note.txt"
    note.write_text("caffè", encoding="utf-8")
    print(note.read_text(encoding="utf-8"))
PY
```

If full-text search stays blank under `file://`, open `genindex.html` or `library/pathlib.html` directly in the extracted tree. Both are ordinary HTML files. A bookmark stores an address. A browser cache or an offline web app belongs to a particular profile and can be evicted. Test portability by opening the files in a different profile or on a second machine.

## Keep the reference that matches an installed command

For the companion [Git recovery exercise](offline-development-environment.md), run `git --version`, then `man -w 1 git-bundle` on the Ubuntu machine. A printed path shows where the installed manual lives. Run `man 1 git-bundle`, type `/verify`, press Enter and use `q` to leave. If the page is missing, save the matching Git manual package and a readable export while connected. With `man`, `col` and that page installed, the following writes a plain-text copy in your new kit directory. Open it and find `verify` before packing it. Keep the Git version and manual’s copyright information with the export. [Git bundle manual](https://git-scm.com/docs/git-bundle)

```sh
MANWIDTH=80 man -P cat 1 git-bundle | col -b > git-bundle.txt
```

## Restore from the archive alone

Copy the original ZIP, `docs.sha256`, the version record and `git-bundle.txt` to a separate drive. On another computer with an archive reader and browser, make a **new empty directory** and copy those files into it. Unmount the first drive. Compare `docs.sha256` with your independent record. On Linux run `sha256sum -c docs.sha256` there, then repeat the extraction only after `OK`. With the network disconnected, find the `encoding` argument and the Git `verify` entry again. If text loads without styling, check that `_static` survived. A broken module link usually means only part of the tree was copied.

The Python manual includes its own license page. Preserve it and the notices in the archive. The PSF License Version 2 covers the documentation, with the additional Zero-Clause BSD option for documentation code examples and separate notices for incorporated material. [Python licenses](https://docs.python.org/3.12/license.html)

*Checked 1 December 2026. The official ZIP was copied, checksum-verified and extracted in a fresh directory. The edition and the local `Path.read_text` entry were checked there.*
