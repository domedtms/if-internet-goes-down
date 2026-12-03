# Recover the earlier parts list with restic

[Project home](../../../README.md) · [Italiano](../../it/backup/encrypted-incremental-backups.md)

The workshop has changed a bracket from 32 to 36 mm. Keep today’s drawing open and recover the list that went with yesterday’s order. This drill uses two invented text files, two snapshots, one removable drive and a fresh restore directory on Debian amd64. Use a private local working directory outside any share or sync folder. Run the sections in the same shell and stop at any unexpected result.

## Put a verified reader in the offline kit

On a trusted Linux amd64 preparation machine, open the **0.20.0** release and save `restic_0.20.0_linux_amd64.bz2`, `SHA256SUMS`, `SHA256SUMS.asc` and the project’s public key as `gpg-key-alex.asc` in a new directory. Open a shell in that directory. Keep its manual and BSD 2-Clause notice with the binary. The official manifest hashes the **compressed** download. [Release files](https://github.com/restic/restic/releases/tag/v0.20.0) · [Verification instructions](https://github.com/restic/restic/blob/v0.20.0/doc/020_installation.rst) · [Public key](https://restic.net/gpg-key-alex.asc) · [Licence](https://github.com/restic/restic/blob/v0.20.0/LICENSE)

```sh
archive=restic_0.20.0_linux_amd64.bz2
gpg --show-keys --with-fingerprint gpg-key-alex.asc
gpg --dearmor --output release-key.gpg gpg-key-alex.asc
gpgv --keyring "$PWD/release-key.gpg" SHA256SUMS.asc SHA256SUMS
```

Compare the full signing fingerprint with the one in the versioned installation instructions, **CF8F 18F2 8445 7597 3F79 D4E1 91A6 868B D3F7 A907**. The key download also contains a revoked predecessor. Require a good signature by the stated signing key. The next command selects the exact archive entry from the signed list. Require a checksum match before unpacking.

```sh
awk -v file="$archive" '$2 == file' SHA256SUMS > selected.sha256 &&
sha256sum --strict -c selected.sha256 &&
bzip2 -dc "$archive" > restic &&
chmod 0755 restic && ./restic version &&
sha256sum restic > restic.sha256 &&
tool="$PWD/restic"
```

Expect `restic 0.20.0` and `linux/amd64`. Keep both compressed and ready-to-run copies, plus a trusted digest of the extracted binary stored separately. On the recovery machine, recheck that digest before running its local executable. If the kit is mounted with execution disabled, copy the verified executable into a private executable directory first and point `tool` to its absolute path. Preserve the verification utilities with their dependencies if they are absent from the recovery base.

## Make the first snapshot

Change to an empty writable work directory on the **source disk**. The following creates a private exercise folder and a two-entry checksum reference outside the data tree. Keep an independent copy of the reference before changing the list.

```sh
umask 077
lab=$(mktemp -d "$PWD/shelf-drill.XXXXXXXX") &&
mkdir "$lab/workshop" "$lab/reference" &&
cd "$lab" &&
printf '%s\n' 'Bracket: 32 mm' > workshop/parts-check.txt &&
printf '%s\n' 'Shelf A' > 'workshop/bench note.txt' &&
(cd workshop && sha256sum -- parts-check.txt 'bench note.txt') > reference/v1.sha256
```

Use an already mounted, operator-writable Linux backup volume. Substitute its actual mount point, compare the device with its recorded label or UUID (`lsblk -f`), and confirm it is separate from the source. If the mount check fails, stop. A directory can still exist after the drive has been removed.

```sh
disk=/media/backup-a
mountpoint "$disk" && findmnt --mountpoint "$disk" &&
df -h "$disk"
```

```sh
repo="$disk/shelf-restic-drill"
mountpoint -q "$disk" && mkdir -m 0700 "$repo" && "$tool" -r "$repo" init
```

The plain `mkdir` deliberately fails if a repository directory already exists. On a later visit to the **same** repository, check the device again and skip initialization. Enter a unique password only at restic’s prompts. Store a recoverable copy of it separately from the disk and from the machine. Preserve the whole repository, including its `keys/` files. Access needs a surviving key file and its matching password. Losing every usable pair makes the data unrecoverable. [Local repositories](https://github.com/restic/restic/blob/v0.20.0/doc/030_preparing_a_new_repo.rst) · [Repository keys](https://github.com/restic/restic/blob/v0.20.0/doc/070_encryption.rst)

From the exercise directory, back up the **relative** name so that the restore tree will contain `workshop/`. Record the first snapshot ID after a successful exit. Treat unreadable files or a partial backup as an incomplete run.

```sh
"$tool" -r "$repo" backup workshop
```

## Change one file and read the repository back

```sh
printf '%s\n' 'Bracket: 36 mm' > workshop/parts-check.txt &&
"$tool" -r "$repo" backup workshop &&
"$tool" -r "$repo" snapshots
```

Record the second ID. Each snapshot describes a complete view. Restic can reuse chunks it already has, including those of the unchanged bench note. Both dates can depend on the same stored chunks. Two snapshots on one disk still share its fate. Encryption protects stored contents. It does not prevent deletion by someone with write access or protect plaintext on the source and restore disks. [Paths and change detection](https://github.com/restic/restic/blob/v0.20.0/doc/040_backup.rst)

```sh
"$tool" -r "$repo" check && "$tool" -r "$repo" check --read-data
```

The first check examines repository structure and references. The second reads and verifies every pack. Use the full read for this tiny repository. For a large one, budget the time for a full read or schedule numbered subsets such as `--read-data-subset=1/4` through `4/4` and log each pass. Coverage refers to the pack set being checked. A single random percentage cannot establish complete coverage. If a check fails, keep the evidence and try the other independent repository. [Check modes](https://github.com/restic/restic/blob/v0.20.0/doc/045_working_with_repos.rst)

## Read yesterday’s dimensions beside today’s

At the blank input line after `read`, paste the **first snapshot ID** and press Enter. Inspect the listing for both files under `/workshop` before proceeding. Use the password recovered from its separate location for this part.

```sh
read -r first && "$tool" -r "$repo" ls "$first"
```

```sh
out=$(mktemp -d "$lab/restore.XXXXXXXX") &&
"$tool" -r "$repo" restore "$first" --target "$out" &&
(cd "$out/workshop" && sha256sum -c "$lab/reference/v1.sha256") &&
cat "$out/workshop/parts-check.txt" "$lab/workshop/parts-check.txt"
```

Both checksum entries should say `OK`. The two lines should read **32 mm**, then **36 mm**. Record the snapshot ID, elapsed time and result. Eject and disconnect the drive after disk activity finishes. For a drill on B, start again with the original 32 mm fixture, make both snapshots in B’s own repository and use its first ID for the restore. Keep enough history to cover the time it takes to notice a bad edit. [Restoring a snapshot](https://github.com/restic/restic/blob/v0.20.0/doc/050_restore.rst) · [Check a migrated or damaged copy](data-integrity-long-term-preservation.md)

*Release manifest signature checked 2 December 2026. The restic commands were reviewed against 0.20.0. Repository creation and restore are reader exercises.*
