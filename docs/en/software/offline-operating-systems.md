# Prepare an Ubuntu USB you can boot without internet

[Project home](../../../README.md) · [Italiano](../../it/software/offline-operating-systems.md)

A laptop that will not start is a poor place to discover that its recovery stick was made for another processor. Make the stick on a working Ubuntu desktop, then try it on the **actual recovery machine** while its normal disk still works. A live session is enough to test the keyboard, display and storage controller. Installing to a disk is a separate decision.

## Choose the image for this PC

This walkthrough uses **Ubuntu Desktop 24.04.5.1 LTS, amd64**, on an Intel or AMD 64-bit PC with UEFI. On the target, `uname -m` on Linux should report `x86_64`. ARM64 machines, including Apple silicon, need a different boot path. Record the PC model, firmware boot mode and Secure Boot setting. Use the vendor’s one-time boot menu and keep the existing firmware settings. A machine limited to legacy BIOS needs its own boot test. [Ubuntu release files](https://releases.ubuntu.com/24.04/)

While connected, save `ubuntu-24.04.5.1-desktop-amd64.iso`, `SHA256SUMS` and `SHA256SUMS.gpg` from that release in a new empty directory. Use the full desktop ISO so the base installer can read its payload locally. Have a spare 16 GB or larger USB stick, power, a verified separate backup and, for an installation rehearsal, a spare target with at least 25 GB available. Keep disk-encryption recovery keys accessible independently of this PC. [Desktop installation guide](https://ubuntu.com/desktop/docs/en/latest/tutorial/install-ubuntu-desktop/)

## Authenticate the list, then check the image

Use a trusted Ubuntu preparation machine with GnuPG, GNU coreutils and its distribution-supplied Ubuntu keyring. In the download directory, export only the image signing key identified by Ubuntu’s published full fingerprint. The locally trusted keyring provides the trust anchor. [Ubuntu image verification and fingerprints](https://documentation.ubuntu.com/security/software-integrity/image-verification/)

```sh
key=843938DF228D22F7B3742BC0D94AA3F0EFE21092
gpg --batch --no-default-keyring \
  --keyring /usr/share/keyrings/ubuntu-archive-keyring.gpg \
  --export "$key" > ubuntu-image.gpg &&
  test -s ubuntu-image.gpg &&
  gpgv --keyring ./ubuntu-image.gpg SHA256SUMS.gpg SHA256SUMS
```

Continue only after a successful signature from the expected key. In this directory the chosen ISO must be the only image from the list. Run the next check and look for the **exact filename** followed by `OK`. A missing key, bad signature, absent filename or checksum error stops the procedure. Get a fresh copy from the release site and investigate before writing a device.

```sh
sha256sum --check --ignore-missing SHA256SUMS
```

## Write the removable drive

**Writing the image erases the entire selected device.** Back up the stick, disconnect backup drives, open GNOME **Disks** and note which drives are present. Insert just the intended stick. Select the newly appeared *drive* and compare its model and capacity with the physical device. If two entries could match, eject the stick and identify which entry disappears before continuing.

Close windows using the stick. In the drive menu choose **Restore Disk Image…**, select the verified ISO, then check the destination model and capacity once more in the confirmation dialog. Start the restore only when both match. Wait for completion, eject and label the stick with the release and architecture. Keep the original ISO, both checksum files, exported public key and fingerprint record on another drive. [Ubuntu’s illustrated Disks procedure](https://documentation.ubuntu.com/desktop/en/latest/how-to/create-a-bootable-usb-stick/)

## Rehearse a boot before you need an installation

1. Disconnect Ethernet, Wi-Fi and tethering. Select the UEFI entry for the USB stick in the one-time boot menu. At the installer’s network screen continue without internet and choose **Try Ubuntu**. Open a terminal, try the keyboard and display, then run `lsblk -o NAME,SIZE,MODEL,TYPE` to identify the internal disk without writing to it. Shut down and boot the original system with the stick removed. Files written in a normal live session can disappear at shutdown.

2. If offline installation matters, repeat on a **spare machine with an expendable disk**. Disconnect every other writable disk you can, including backups. Choose the interactive default installation, skip online updates and third-party downloads. **Erase disk destroys the target’s partitions and data.** Compare the model and capacity in the installer’s final storage summary against your spare disk. Cancel if the target is missing or ambiguous. Complete the installation only on the confirmed spare disk, remove the USB when prompted and sign in after a disconnected reboot.

3. Record what worked in the installed system. If storage, graphics or wireless hardware needs extra firmware, keep the exact vendor or distribution packages, dependencies, supported kernel version and installation notes. Preserve the original OS recovery media too. Rehearse those drivers on the spare target before relying on them. Keep package copyright notices and check vendor terms separately before sharing drivers or modified media. [Canonical’s distribution policy](https://canonical.com/legal/intellectual-property-policy) · [Restore the development tools](offline-development-environment.md)

*Checked 1 December 2026. The release manifest’s detached signature was verified with the published image key. USB writing, physical boot and offline installation are reader tests.*
