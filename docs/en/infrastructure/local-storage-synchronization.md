# Keep a workshop file on an authenticated local share

[Project home](../../../README.md) · [Italiano](../../it/infrastructure/local-storage-synchronization.md)

A revised parts list should be in the same place tomorrow, whichever laptop is on the bench. Give one operator a writable folder on `shelf`. The file stays on the server when the laptop disconnects. For a one-time handoff without a server, use the [local file transfer guide](../communication/local-file-sharing.md).

![Illustrative service paths. SMB on port 445 leads to workshop with authenticated read/write access. The public Kiwix catalogue uses a different port and directory.](../../../assets/diagrams/infrastructure/service-paths.svg)

## Give one account one directory

Start with the [Debian 13 amd64 server](offline-home-server.md), its reserved address `192.168.50.10` and the firewall already active. The kit includes Debian’s Samba 4.22 series and `samba-common-bin`. Use `smbd --version` at the local console to record the installed build. This standalone setup uses a current SMB3-capable client with SMB encryption support, the server’s internal ext4 disk and an independent recovery drive. [Debian package](https://packages.debian.org/trixie/samba) · [Samba 4.22 settings](https://www.samba.org/samba/docs/4.22/man-html/smb.conf.5.html)

Use a root console on the fresh server. `bench` is an example account for one operator. Check that the name and destination are unused. Create a Unix identity with no login shell or home, and a directory only that identity can traverse and write. The parent stays root-owned. Keep private vaults, home directories, the recovery drive and `/srv/kiwix` outside the share.

```sh
useradd --no-create-home --user-group --shell /usr/sbin/nologin bench
install -d -o root -g root -m 0755 /srv/samba
install -d -o bench -g bench -m 0700 /srv/samba/workshop
```

## Publish the folder on TCP 445

With `smbd` and `nmbd` stopped, keep a separate copy of the package’s `/etc/samba/smb.conf`. On this dedicated host use the complete configuration below in its place. Enter your reserved LAN IP in `interfaces` and keep loopback for local account tools. Direct connections by IP need only TCP 445. Keep `nmbd` disabled. The [host firewall](offline-home-server.md) limits incoming connections by interface and source subnet. Keep the router free of WAN port mappings.

```ini
[global]
    server role = standalone server
    security = user
    map to guest = Never
    interfaces = 127.0.0.1 192.168.50.10
    bind interfaces only = yes
    smb ports = 445
    server min protocol = SMB3_00
    server smb encrypt = required
    load printers = no
    disable spoolss = yes

[workshop]
    path = /srv/samba/workshop
    valid users = bench
    guest ok = no
    read only = no
    create mask = 0600
    directory mask = 0700
```

`valid users` controls who may enter the share. Filesystem ownership still decides what that user can do there. The masks cap permissions on new items. `smbd` uses its packaged privileged startup to bind port 445 and perform file operations as the authenticated Unix identity. The operator gets no system login. Check the configuration with `testparm -s` and review the service list for unintended shares. Then run `smbpasswd -a bench` as root and enter a distinct SMB password at the prompts. Keep the password out of scripts and the share. [Configuration check](https://www.samba.org/samba/docs/4.22/man-html/testparm.1.html) · [SMB accounts](https://www.samba.org/samba/docs/4.22/man-html/smbpasswd.8.html)

To start the share after the firewall and network at boot, run `systemctl edit smbd.service` and save the following drop-in in the editable area. Include this drop-in in the recovery kit. Check `ip -br -4 address` for the reservation before starting the service now.

```ini
[Unit]
Requires=nftables.service
Wants=network-online.target
After=nftables.service network-online.target
```

```sh
systemctl enable --now smbd.service
systemctl status --no-pager smbd.service
ss -ltn 'sport = :445'
```

Expect the reserved IPv4 and loopback. If you see a wildcard or an unexpected interface, stop `smbd` and correct the binding. Keep SMB1 and guest access off if an old client cannot negotiate the required protocol or encryption. Use a compatible client. [Service bindings and encryption](https://www.samba.org/samba/docs/4.22/man-html/smb.conf.5.html)

## Write, disconnect and read the file back

1. On a Mac, make a **new empty local folder**. Save `parts-check.txt` there with one distinctive line. Keep it as the original and run `shasum -a 256 parts-check.txt` in that folder. Record the 64-character digest somewhere off the share.
2. With the WAN unplugged, open Finder’s **Go → Connect to Server** and enter `smb://192.168.50.10/workshop`. On Windows use the File Explorer address bar and `\\192.168.50.10\workshop`. From a fresh client session without stored credentials, verify that guest access or an unknown user cannot open the folder. Then connect as registered user `bench` with the SMB password. Copy the file to the share using a name that is still free.
3. Close the file and eject the share. Shut down the server cleanly. Cold-start the router, then the server, still without WAN. Reconnect from the client and copy the shared file into a **different empty local folder**. Eject again. Open the retrieved file and rerun the hash command there. All 64 digits must match the original. On Windows PowerShell use `Get-FileHash -Algorithm SHA256 .\parts-check.txt` for both copies. Letter case in the digest is immaterial.
4. If authentication fails, disconnect any existing session for this IP and check the saved username, SMB password and `valid users`. If login works but writes fail, check `ls -ld /srv/samba/workshop`, `df -h /srv/samba/workshop` and `read only`. After a boot, verify the lease and the actual listener before changing permissions. Leave the firewall enabled.

## Recover yesterday’s file without changing today’s

The server holds the working copy. A laptop needs a deliberate local copy to work away from the LAN. A sync tool could maintain copies on several machines, including propagating an unwanted edit or deletion. A RAID mirror can keep a server running through some disk failures and will mirror a deletion as well. For this single-folder workflow, keep a dated, **independent and normally disconnected** copy on a separate device.

For a drill, close client files, copy the harmless specimen onto independent media and verify its digest against the recorded original. Disconnect the medium. Later retrieve the specimen from it into an empty local folder with the share ejected, compare the digest and open the file. On a mismatch retain both copies and find the last verified version. To return a good copy to the share, use a fresh filename and compare before replacing anything.

For a replacement server, retain the share tree with its Unix ownership and modes on suitable media or in a permissions-preserving archive, plus `smb.conf`, the systemd drop-in and the recorded `id bench`. With the old host off and clients disconnected, [restore the base](offline-home-server.md), recreate the Unix account with the recorded UID/GID or map ownership to the new `bench`, then recreate its SMB password interactively. Restore the files before enabling `smbd`. Repeat the denied-guest check and round trip from a second device. Keep the detached recovery copy until both succeed.

*Sources checked 2 December 2026. SHA-256 comparison was exercised on local synthetic files. SMB authentication, client writes and the disconnected restart are reader tests.*
