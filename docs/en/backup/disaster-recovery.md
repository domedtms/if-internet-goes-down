# Bring the workshop back on a spare disk

[Project home](../../../README.md) · [Italiano](../../it/backup/disaster-recovery.md)

Start the clock when the workshop loses its server. Stop it when a second device can read a fresh article, retrieve the right parts list and save a new file. Use the same `shelf` built in the infrastructure guides, one replacement x86-64 PC or spare boot disk, and an isolated LAN. Keep the original host powered off throughout the rebuild.

## Pack a recoverable set before the failure

The small [restic exercise](encrypted-incremental-backups.md) proves you can select a revision. A server needs a larger snapshot. At its local console, record both package inventories from the [base installation and package kit](../infrastructure/offline-home-server.md), firmware mode, disk layout, wired interface and MAC, DHCP reservation, unit locations, share permissions and a known article from the dated ZIM. Keep the credentials and recovery instructions separately. Record the expected hash of the accepted share file outside the repository.

```sh
systemctl cat smbd.service
systemctl cat shelf-library.service
id bench
stat -c '%u:%g %a %n' /srv/samba/workshop /srv/kiwix /srv/kiwix/library.xml
```

Put the harmless 32 mm list in a **fresh** subfolder of a rehearsal share only if needed for the drill. Record its path and hash before capture. Never replace a working parts list to manufacture a test.

Close client files, disconnect writers and take the library out of service for catalogue changes. Capture a consistent, approved revision of both trees and their configuration. On the reference build the custom Samba drop-in lives under `/etc/systemd/system/smbd.service.d/`. Confirm the paths with `systemctl cat`. Include any additional files it or the network configuration references. For example, on **your prepared server**, using the verified restic executable and a mounted backup disk with an initialized repository for the server, capture the following from the root console. Set `tool` and `repo` to their actual absolute paths in that shell. Verify the device identity and mount before each session.

```sh
"$tool" -r "$repo" backup /srv/samba/workshop /srv/kiwix \
  /etc/network/interfaces /etc/nftables.conf /etc/samba/smb.conf \
  /etc/systemd/system/smbd.service.d /etc/systemd/system/shelf-library.service
```

Record the successful snapshot ID, check the repository with a full data read and list that ID. These absolute paths put `/etc/…` and `/srv/…` in the snapshot. Confirm the XML, actual dated ZIM, unit, drop-in and workshop files are present. Keep the ISO, complete offline package kit, executable, manifest and unlock information available without either service. Update the independent off-site repository on its own schedule and record its own ID.

## Boot from the kit with the old disk out of reach

1. **Isolate the LAN.** Unplug the WAN and switch off the old `shelf`. Start the router first. Use its local controls to reserve `192.168.50.10` for the replacement’s wired adapter in `192.168.50.0/24`. Record the old mapping for rollback. Leave the replacement’s Ethernet unplugged and Wi-Fi off for installation. [Workshop LAN card](../infrastructure/offline-local-network.md)
2. **Install the recorded base.** Disconnect the old disk and all backup media before partitioning. Identify the blank destination by model and capacity. Use the kit’s authenticated **Debian 13.8 trixie amd64 DVD-1**, recorded firmware mode and original *standard system utilities* selection, without a network mirror. Check the boot from internal ext4 storage. This procedure is tied to that DVD and base inventory. [Debian 13.8 release](https://www.debian.org/News/2026/20261121) · [amd64 installation guide](https://www.debian.org/releases/trixie/amd64/) · [Image signatures](https://www.debian.org/CD/verify)
3. **Install the matched packages offline.** Compare `dpkg-query -W` with the base inventory. Use the kit’s `/media/kit/base-packages.txt` and the `packages/SHA256SUMS` verified against its independently held copy. Account for all files, including dependencies, upgrades and any firmware needed on this hardware. Follow the [offline package installation](../infrastructure/offline-home-server.md#pack-the-dependencies-while-connected) for ifupdown, DHCP client, nftables, Samba tools and Kiwix. Stop if APT asks for a mirror, a removal or a missing package. Packages can start daemons during installation. Keep Ethernet unplugged and run `systemctl disable --now nmbd smbd` before connecting it.

## Restore into an empty tree and inspect it

Check `df -h /var/tmp /srv` for enough room for both the staged and final data on the new disk. Use a private ext4 volume with adequate space if necessary. At the replacement’s root console set `tool` to the verified offline executable, `repo` to the mounted repository and `snapshot` to its recorded server snapshot ID. Inspect `"$tool" -r "$repo" ls "$snapshot"` before restoring. Leave the other recovery medium detached.

```sh
stage=$(mktemp -d /var/tmp/shelf-restore.XXXXXXXX) &&
"$tool" -r "$repo" restore "$snapshot" --target "$stage" &&
ls -ld "$stage/srv/samba/workshop" "$stage/srv/kiwix"
```

Before promoting anything, compare the staged parts list with its independently recorded SHA-256 and the staged ZIM with its publisher digest. Read both from the paths under `$stage`. Inspect the share’s numeric owner and mode against the inventory. Keep services stopped. If any check fails, leave it in place and restore another known-good snapshot into a **different empty directory**. Keep the suspect disk and last verified copy intact.

1. Recreate the local `bench` user and group with the recorded UID/GID, no login shell and no home. Check for ID collisions first. If they are already used, map ownership explicitly on the restored workshop tree. The Kiwix unit uses `DynamicUser=yes` and needs readable content without a permanent login. [Account and share procedure](../infrastructure/local-storage-synchronization.md)
2. On this **replacement only**, keep separate copies of the package defaults. Review the staged `interfaces`, `nftables.conf`, `smb.conf`, Samba drop-in and `shelf-library.service` before putting them at their recorded paths. Substitute the actual Ethernet interface in both networking and firewall configuration. Keep loopback, wired DHCP, SMB3 with required encryption, guest denial and the two units’ ordering after nftables. Recreate the standalone SMB credential with `smbpasswd -a bench` at its prompts. Leave the services stopped. [Samba 4.22 settings](https://www.samba.org/samba/docs/4.22/man-html/smb.conf.5.html)
3. Copy the checked trees into **unused** final data paths on the replacement, preserving Unix ownership and modes (for example `cp -a` as root on ext4). Keep `/srv/samba` root-owned, `/srv/samba/workshop` owned by `bench` with mode 0700, and the catalogue and dated files under `/srv/kiwix/library.xml` and `/srv/kiwix/zim/` root-owned and readable by Kiwix. Compare the final ZIM with its publisher digest, the final workshop list with its accepted hash and the access modes with the saved record. If a data destination is occupied, stop and use a clean target. [Library layout and unit](../infrastructure/shared-knowledge-server.md)
4. Review the output of each command below. Expect a single intended disk share, the correct ZIM edition and path, and valid firewall syntax. With the new host still isolated, load and enable the verified firewall as in the [base guide](../infrastructure/offline-home-server.md#bring-up-one-wired-interface-and-two-service-ports). Inspect the live `inet shelf` rules for the wired interface, trusted subnet and TCP 445/8080. Then attach only the trusted LAN, verify the DHCP address, run `systemctl daemon-reload` and `systemctl enable --now shelf-library.service smbd.service`. Leave `nmbd` disabled.

```sh
testparm -s
kiwix-manage /srv/kiwix/library.xml show
nft -c -f /etc/nftables.conf
```

## Accept the replacement from the other side of the LAN

With the backup disk ejected, shut down cleanly, cold-start the router, then the server. Keep WAN disconnected and disable cellular fallback on the second device. At the server console check for `192.168.50.10` on the wired interface, three `active` lines, the expected LAN-only firewall rules and the listeners below.

```sh
ip -br -4 address
systemctl is-active nftables smbd shelf-library
nft list table inet shelf
ss -ltn 'sport = :445 or sport = :8080'
```

- **Library.** Expect Kiwix on `192.168.50.10:8080`. In a fresh private browser window open `http://192.168.50.10:8080/`, select the recorded edition, read the chosen article and follow its internal link. Compare a sentence on the destination page with your saved edition. [Trixie Kiwix manual](https://manpages.debian.org/trixie/kiwix-tools/kiwix-serve.1.en.html)
- **Workshop.** Expect SMB on TCP 445 on the reserved IP and loopback. From a fresh client session verify guest denial, then connect to `smb://192.168.50.10/workshop` as `bench`. Retrieve the recorded list into an empty local folder and check its hash. Under a new, unused share name write a harmless note, eject the share, reconnect and read the note back into another empty local folder. Compare its SHA-256 with the client original. The read proves the restored revision survived. The write and reconnect exercise the permissions and storage.
- **Decision.** Record snapshot date, last included edit, observed data loss, elapsed recovery time and both client results on the [recovery card](offline-backup-strategy.md). Keep ordinary writers disconnected until acceptance. On failure, isolate and power off the replacement before reverting the reservation. Bring back the old host only if it is known healthy. For a failed or suspect original, stay isolated and retry with another verified copy. Retain the rehearsal writes separately.

If the inventory includes a [model and runtime](../ai/ai-model-preservation.md), [Git bundle and software kit](../software/offline-development-environment.md), [private export](../personal-data/personal-data-preservation.md) or [captured web archive](../digital-archives/offline-web-archiving.md), run its own offline acceptance test on the appropriate private machine. Keep those files outside the public Kiwix library.

*References checked 2 December 2026. Package installation, hardware replacement and the two-device WAN-disconnected drill are reader tests.*
