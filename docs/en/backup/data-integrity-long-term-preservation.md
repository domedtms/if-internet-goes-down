# Check a parts list after a move

[Project home](../../../README.md) · [Italiano](../../it/backup/data-integrity-long-term-preservation.md)

A replacement disk contains a file called `parts-check.txt`. It opens and the dimensions look plausible. Which revision arrived? Compare its bytes with a record made when someone accepted the 32 mm drawing. Keep that record outside the folder you are checking.

## Make a reference while the source is known

Use regular files on Linux with GNU `find` and GNU `sha256sum`. Start with a new private workspace.

```sh
audit=$(mktemp -d /tmp/shelf-audit.XXXXXXXX)
```

For a standalone drill, recreate the two accepted files below.

```sh
data="$audit/accepted"
mkdir "$data" &&
printf '%s\n' 'Bracket: 32 mm' > "$data/parts-check.txt" &&
printf '%s\n' 'Shelf A' > "$data/bench note.txt"
```

If you already [restored the earlier snapshot](encrypted-incremental-backups.md) in this shell, you can skip that setup. Set `data="$out/workshop"` and verify the restored files with `(cd "$data" && sha256sum -c "$lab/reference/v1.sha256")`, using the reference you kept at capture. In either case, proceed with the accepted files.

```sh
manifest="$audit/workshop-v1.sha256"
(cd "$data" && find . -type f -exec sha256sum -- {} +) > "$manifest" &&
(cd "$data" && sha256sum -c "$manifest")
```

Work on closed, stable files. `find .` starts at the same logical root on both disks. Each entry begins with `./`, so moving the collection as a whole leaves the reference usable. Passing names directly to `-exec … {} +` handles whitespace without splitting paths and includes regular dotfiles. The manifest stays **outside** the data tree. Check that the run completed successfully, both expected files appear and both say `OK`. Discard a partial manifest after a read error and investigate the source before trying again. [Debian trixie SHA-256 manual](https://manpages.debian.org/trixie/coreutils/sha256sum.1.en.html) · [GNU find on trixie](https://manpages.debian.org/trixie/findutils/find.1.en.html)

Keep a dated copy of this accepted manifest independently, with controlled write access. For the drill the sibling file is convenient. On the same disk it could disappear or be edited along with the data. A SHA-256 match establishes agreement with a reference. Someone who can replace both the data and reference can make altered files pass. For a published file authenticate the publisher’s signed manifest or confirm its digest through a trusted channel. For workshop files record who accepted the revision and when.

## See exactly what the check can tell you

Use a fresh destination in the audit directory. After the first check, introduce two faults **only in this disposable copy**. Run the blocks one at a time.

```sh
cp -R "$data" "$audit/trial" &&
(cd "$audit/trial" && sha256sum -c "$manifest")
```

```sh
printf '%s\n' 'extra line' >> "$audit/trial/parts-check.txt" &&
mv "$audit/trial/bench note.txt" "$audit/withheld-note.txt" &&
(cd "$audit/trial" && sha256sum -c "$manifest")
```

The first check should give two matches. The second must exit unsuccessfully, reporting a digest mismatch for the changed list and an unreadable or missing `./bench note.txt`. An error for **every** entry can mean you started one directory too high. Recheck the root and mount point before judging the disk. Extra files are invisible to `-c`. Compare the directory inventory separately if unexpected additions matter. The manifest covers regular-file contents. Record empty directories, symbolic links, ownership, permissions and extended attributes separately when restoring a service.

![One accepted SHA-256 reference is used for both reads. Both files match on the first pass. On the second, the parts list differs and the bench note is missing.](../../../assets/diagrams/backup/manifest-check.svg)

To recover, leave the suspect tree untouched. In the drill the accepted source stands in for a known-good independent copy. In the field, obtain the same revision from the other medium or a verified snapshot and use the separately held manifest.

```sh
mkdir "$audit/recovered" &&
cp "$data/parts-check.txt" "$data/bench note.txt" "$audit/recovered/" &&
(cd "$audit/recovered" && sha256sum -c "$manifest")
```

Require both matches and open the recovered list. Confirm **32 mm** against the order. The hash detects changed bytes. The independent copy supplies the bytes needed for repair. Verify on a Linux filesystem able to represent the original names. GNU checksum files escape certain unusual names, including embedded newlines and backslashes. Keep the matching tool with the kit. macOS `shasum` and PowerShell `Get-FileHash` can verify an individual ordinary file by comparing the digest. Their output formats and filesystem naming rules differ. Case-only names can collide and text-mode transfers can change line endings. Copy the original bytes intact.

## Move a collection without losing the last readable copy

Set a review date according to how often the material changes, how long a full read takes and how hard it is to replace. Inspect after transport, storage errors or a change of reader as well. Log medium ID, dataset revision, manifest, check date and any read errors. A connector you can no longer attach is reason enough to migrate while a reader still works. No fixed age guarantees a readable disk. [Digital Preservation Coalition on fixity](https://www.dpconline.org/handbook/technical-solutions-and-tools/fixity-and-checksums)

Read the trusted copy, transfer to a **new empty** target, safely eject it, then remount it and verify from its data root against the independent reference. Check the expected names and open a representative file with the saved reader. For an export or cultural collection, keep the [catalogue and rights record](../digital-archives/digital-heritage-preservation.md) beside the work. Record the new medium’s ID and result. Keep the previous verified copy until the replacement passes and another independent copy is available. If a read fails, stop writing to the suspect medium and start from the other copy. The next drill puts this evidence to work on a [replacement server](disaster-recovery.md).

*Synthetic files checked on macOS, 3 December 2026. The Linux commands were also reviewed against the trixie manuals.*
