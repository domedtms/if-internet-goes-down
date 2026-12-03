# Rebuild the workshop server from a shelf kit

[Project home](../../../README.md) · [Italiano](../../it/infrastructure/offline-home-server.md)

If the mini PC fails, the useful question is what you can put into its replacement. This build uses an existing **Intel/AMD x86-64 PC**, wired Ethernet, a local keyboard and display, and an expendable internal disk. Debian boots from that disk. The browser library and the writable share live under `/srv` on its ext4 filesystem. A separate removable drive holds the recovery copy. No container registry or online login is needed at startup.

![Illustrative recovery kit. The same DVD-1 base and saved Debian packages rebuild the system. Separate copies of configuration and service data restore the library and workshop share.](../../../assets/diagrams/infrastructure/rebuild.svg)

## Make the base installation repeatable

1. While online, obtain **Debian 13.8 “trixie”, amd64 DVD-1**, `SHA512SUMS` and `SHA512SUMS.sign` from the same Debian image directory. Save the exact ISO. On a trusted preparation computer verify the detached signature against Debian’s published **image signing key** and fingerprint, then compare the ISO’s SHA-512 with its signed entry. Stop on any mismatch. The full first DVD can install this base without a mirror. [Release](https://www.debian.org/releases/trixie/) · [DVD images](https://www.debian.org/distrib/) · [Authenticating the image](https://www.debian.org/CD/verify)
2. Write the verified image to a spare USB using an image writer. Identify the stick by model and capacity before confirming the erase. Boot the target from it in its recorded firmware mode. Disconnect backups and other writable drives. **Partitioning will erase the selected target.** Use a blank or expendable disk you can positively identify. Choose guided partitioning, all files in one partition, ext4 for `/`. Name the machine `shelf`, set a local administrator password and create an ordinary user. These instructions use a root shell at the physical console (`su -`).
3. Install from DVD with **no network mirror**, selecting only *standard system utilities* at software selection. Deselect desktop, SSH and web server. Record ISO filename, firmware mode, partition choice and task selection. After removing the installer, boot from disk. Check `dpkg --print-architecture` for `amd64`, `df -h /srv` for room for both services and `ip -br link` for the wired interface. If the disk or Ethernet adapter needs extra firmware, preserve its compatible package and test that hardware before relying on the kit. [Debian installation guide](https://www.debian.org/releases/trixie/amd64/)

## Pack the dependencies while connected

Use a **fresh copy of that exact installation**, before adding services or updates. A disposable amd64 VM with the same base package versions and selections can stand in for the PC. APT omits dependencies already present on the preparation machine. An everyday Debian workstation makes an unreliable donor. Record the base inventory before connecting. For this download enable Debian’s signed `trixie`, `trixie-updates` and `trixie-security` repositories (`main`), disable the DVD source, and keep signature checking enabled. [APT sources](https://manpages.debian.org/trixie/apt/sources.list.5.en.html) · [APT download options](https://manpages.debian.org/trixie/apt/apt-get.8.en.html)

On a donor installed without a mirror, these entries can go in a new `/etc/apt/sources.list.d/shelf.list`. Use them only if equivalent entries are absent. Connect this donor to the internet for the download.

```text
deb https://deb.debian.org/debian trixie main
deb https://deb.debian.org/debian trixie-updates main
deb https://security.debian.org/debian-security trixie-security main
```

Mount a separate writable drive at `/media/kit` (substitute its actual mount point). Use a new empty `packages` directory and a fresh cache. Run each step only after the previous one succeeds. The `.deb` files include the resolver’s selected dependencies and any required upgrades from this particular base.

```sh
mountpoint /media/kit
mkdir /media/kit/packages
dpkg-query -W > /media/kit/base-packages.txt
cache=$(mktemp -d /var/tmp/shelf-apt.XXXXXXXX)
chmod 0755 "$cache"
apt-get update
apt-get -o Dir::Cache::archives="$cache" --download-only --no-install-recommends install \
  ifupdown dhcpcd-base nftables samba samba-common-bin kiwix-tools
cp "$cache"/*.deb /media/kit/packages/
cd /media/kit/packages
sha256sum ./*.deb > SHA256SUMS
```

Keep a trusted copy of this manifest apart from the kit. Rehearse on a clean installation from the same DVD, with **all network adapters disconnected**, from the console. Compare `dpkg-query -W` with the saved baseline and account for hardware-specific differences. Compare the manifest with the trusted copy, check that the directory contains no additional `.deb` files, then run the following in the kit’s `packages` directory. Reject a proposed removal, missing dependency or request for a mirror. Collect the missing packages on a matching clean donor and repeat the offline install. A list of names alone cannot rebuild the machine.

```sh
sha256sum -c SHA256SUMS && apt-get --no-install-recommends install ./*.deb
```

## Bring up one wired interface and two service ports

Packages can start their services during installation. Keep Ethernet unplugged, Wi-Fi off, and stop the packaged file services until the share is configured. At the console run `systemctl disable --now nmbd smbd`. On this minimal ifupdown installation, keep the loopback entries in `/etc/network/interfaces`. Ensure the wired interface has one IPv4 DHCP stanza, as below. Replace `enp2s0` everywhere with the name from `ip -br link`. Use the [router reservation](offline-local-network.md) for `.10`. [Debian interface configuration](https://manpages.debian.org/trixie/ifupdown/interfaces.5.en.html)

```text
auto enp2s0
iface enp2s0 inet dhcp
```

On this **new, dedicated host only**, inspect `nft list ruleset`. If another firewall manages it, retain its rules and have its administrator apply equivalent limits. For a fresh host with no other policy, save the following as `/etc/nftables.conf`, substituting your interface and subnet. The `inet` input policy covers IPv4 and IPv6. Only the trusted IPv4 LAN gets the two application ports. DHCP replies reach the wired client. Loopback and basic network control traffic still work. [nft syntax](https://manpages.debian.org/trixie/nftables/nft.8.en.html)

```nftables
flush ruleset
table inet shelf {
    chain input {
        type filter hook input priority filter; policy drop;
        iifname "lo" accept
        ct state established,related accept
        iifname "enp2s0" udp sport 67 udp dport 68 accept
        meta l4proto { icmp, ipv6-icmp } accept
        iifname "enp2s0" ip saddr 192.168.50.0/24 tcp dport { 445, 8080 } accept
    }
    chain forward {
        type filter hook forward priority filter; policy drop;
    }
}
```

Check and load it before attaching the cable. Confirm `policy drop` and the interface, subnet and ports in the live listing. Leave router forwarding and WAN management off. Connect only the trusted LAN, then reboot from the internal disk with the WAN unplugged. At the console confirm `systemctl is-active nftables`, `nft list table inet shelf` and `ip -br -4 address` before enabling either service.

```sh
nft -c -f /etc/nftables.conf && nft -f /etc/nftables.conf
systemctl enable nftables
nft list table inet shelf
```

## What goes back onto a replacement

Set up the [read-only library](shared-knowledge-server.md) and [authenticated share](local-storage-synchronization.md). Keep the ISO, signed checksums, package kit and a paper copy of the network card. Separately preserve the service data, unit, share definition, network and firewall files, file owners and modes. Record `dpkg-query -W` after setup. Maintain a verified detached copy and keep any recovery secrets accessible to the operator outside the share. When connected again, plan Debian security updates and rebuild and rehearse a dated kit before retiring the old one.

For a drill, switch the old server off. Install the same base on a spare disk, restore the package set offline and reapply the firewall **with the replacement’s interface name**. Move the router reservation to the new wired adapter. Recreate the service accounts, restore data to the same paths and verify hashes and permissions before enabling the units. Boot router first, then server, and use a separate client to read an article and write and retrieve a harmless file. Keep the old disk and recovery copy intact until both checks pass.

*Sources checked 2 December 2026. Package installation, firewall loading and recovery on hardware are reader rehearsals.*
