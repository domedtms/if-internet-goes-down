# Read one offline library from several devices

[Project home](../../../README.md) · [Italiano](../../it/infrastructure/shared-knowledge-server.md)

One good copy of an encyclopedia can serve the whole workbench. Leave the dated ZIM on `shelf`. A phone or laptop on the [workshop LAN](offline-local-network.md) needs only its browser and the address on the workshop card. Start with one article you know is in that edition and one link from it that a second reader can follow.

![Illustrative service map. Browser requests on port 8080 read the Kiwix catalogue and ZIM. A separate authenticated SMB connection on 445 reaches only the workshop share.](../../../assets/diagrams/infrastructure/service-paths.svg)

## Put one verified edition in its permanent location

Use the [Debian server and offline packages](offline-home-server.md). Debian 13 packages `kiwix-tools` 3.7.0-1.1 for amd64. At its local console, run `kiwix-serve --version` and `kiwix-serve --help`. Check that `--address`, `--port`, `--library` and `--blockexternal` are listed. The procedure uses this release’s XML catalogue. [Debian package](https://packages.debian.org/trixie/kiwix-tools) · [Versioned serve manual](https://manpages.debian.org/trixie/kiwix-tools/kiwix-serve.1.en.html) · [Kiwix Serve documentation](https://kiwix-tools.readthedocs.io/en/latest/kiwix-serve.html)

Reuse the ZIM and published hash saved in [Read Wikipedia offline](../knowledge/wikipedia.md). Pick material intended for everyone on this LAN. A course that needs learner accounts or progress tracking belongs in the [Kolibri classroom workflow](../knowledge/offline-courses.md#share-lessons-with-kolibri). Keep the content’s credits and check its reuse terms, including individual media, before serving it to others. [Wikimedia terms](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use)

At the server console as root, substitute the actual path and original dated filename for the example below. Check free space first. Use an empty destination for the first import. Compare the printed digest with the saved publisher value **before** adding the file to the catalogue. Keep the USB original intact.

```sh
src=/media/kit/edition_YYYY-MM.zim
install -d -m 0755 /srv/kiwix/zim
zim="/srv/kiwix/zim/$(basename "$src")"
install -m 0644 "$src" "$zim"
sha256sum "$zim"
```

```sh
kiwix-manage /srv/kiwix/library.xml add "$zim"
chmod 0644 /srv/kiwix/library.xml
kiwix-manage /srv/kiwix/library.xml show
```

Check the title and path in the listing. `library.xml` tells the server which archives to open. The articles and any embedded search index travel inside the ZIM. A content search depends on the edition having that index. Keep both the XML and the `zim/` directory under the same root when moving the collection. [Catalogue manager](https://manpages.debian.org/trixie/kiwix-tools/kiwix-manage.1.en.html)

## Start a read-only service when the PC boots

Verify the reserved `192.168.50.10` is already on the wired interface and the host firewall admits TCP 8080 only from the trusted LAN. Substitute your actual reserved address in the unit and URL. Save the unit below as `/etc/systemd/system/shelf-library.service`. `DynamicUser=yes` gives the foreground process an unprivileged identity. Root owns the archives and catalogue. A high port avoids any need for privileged port access. [Service identity and filesystem protection](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html)

```ini
[Unit]
Description=Workshop Kiwix library
Wants=network-online.target
Requires=nftables.service
After=network-online.target nftables.service

[Service]
DynamicUser=yes
ExecStart=/usr/bin/kiwix-serve --address=192.168.50.10 --port=8080 --blockexternal --library /srv/kiwix/library.xml
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
NoNewPrivileges=yes
Restart=on-failure
RestartSec=10s

[Install]
WantedBy=multi-user.target
```

```sh
systemctl daemon-reload
systemctl enable --now shelf-library.service
systemctl status --no-pager shelf-library.service
ss -ltn 'sport = :8080'
```

Expect `192.168.50.10:8080` in the local address column. `127.0.0.1` would make the service reachable only on the server itself. A wildcard (`0.0.0.0`, `*` or `[::]`) broadens the listener. Stop the service and correct the binding if it differs from the intended LAN address. The workshop URL uses plain **HTTP** because this Kiwix instance serves public reading material over a trusted, isolated LAN. Anyone allowed through the firewall can read it. Keep forms, credentials and private documents elsewhere.

## Prove that a second reader gets a fresh page

1. Leave the WAN disconnected. Shut down the PC cleanly, start the router from cold, then boot `shelf`. Leave the console at the login prompt. On a second device join the trusted Wi-Fi, turn off cellular fallback and open `http://192.168.50.10:8080/` in a fresh private window. No Kiwix client is required there.
2. Select the expected edition. Read a sentence from an article you have not opened on this device and follow an internal link. Compare the sentence with the same edition on your prepared reader. Record article, edition date and URL. A cached home page or a working search box alone is insufficient.
3. If the catalogue is empty, check `kiwix-manage /srv/kiwix/library.xml show`, the file paths and their read permissions. For a refused connection check `journalctl -b -u shelf-library.service`, the reserved address and the listener. If it works on the server’s LAN address but times out from Wi-Fi, check the guest network and firewall. External links can require the internet even when the article itself is complete.

On a replacement, restore the verified dated ZIM, XML and unit to their original paths on the [rebuilt host](offline-home-server.md). If the XML was lost, rebuild it with `kiwix-manage … add` for each restored ZIM. Recheck ownership and read permissions, run `daemon-reload`, enable the service and repeat the two-device check. For a new edition, keep the old files until the new article opens from the client after a restart.

*Sources checked 2 December 2026 against the trixie tools. Serving a ZIM and reading it across the disconnected LAN are reader tests.*
