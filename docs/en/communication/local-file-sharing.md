# Hand over a file when the router has lost its internet connection

[Project home](../../../README.md) · [Italiano](../../it/communication/local-file-sharing.md)

The workshop has two Macs, one powered Wi-Fi router and a revised shelf list. The internet connection is down. The aim is to leave the second Mac with a readable, byte-for-byte copy of `shelf-list.txt`. LocalSend can do that as long as the computers can reach each other on the local network (LAN). The router's upstream internet connection (WAN) can stay disconnected.

![Illustrative network. Computers A and B exchange a file through the local Wi-Fi access point. The separate WAN link is broken.](../../../assets/diagrams/communication/lan-without-wan.svg)

*The solid path is the one the file takes. Losing power to the access point would break that path too.*

## Prepare the two ends

While connected, get the native app for each device from LocalSend's download page. It lists Windows, macOS, Linux, Android and iOS. Use a package that matches the operating system and processor. Open both copies and grant local-network access where prompted. At the receiving end choose a writable destination with enough space, leave encryption on and require approval for incoming files. Disable automatic acceptance, including for favourites, for this exercise. Ask the recipient to read out the device name shown in their app. [Official downloads](https://localsend.org/download) · [Project documentation](https://github.com/localsend/localsend) · [Changes to receiving defaults](https://localsend.org/changelog)

## Make one transfer without WAN

1. Save a small plain-text shelf list on A with one distinctive entry, such as **Tray 4 — washers**. Keep the original. On your own router, leave Wi-Fi and local addressing running while disconnecting its internet uplink. Both Macs should remain on that LAN. Alternatively, join a password-protected hotspot you control if it stays active without mobile data and allows its clients to reach each other.
2. Open LocalSend on B and keep it visible. On A choose the file in **Send**, then choose B from the nearby devices. Check the displayed name with the person holding B. On B check the incoming name and file before accepting. If there is no prompt when you expected one, check the automatic acceptance settings before trying a sensitive file. [LocalSend walkthrough](https://localsend.org/)
3. On B locate the received file, open it and read the distinctive entry back to A. If the destination already contains a file with that name, receive into an empty folder so the check uses the new copy.
4. On each Mac open Terminal in the folder containing its own copy and run the command below. Compare all 64 hexadecimal characters shown before the filename, in person or over an independently trusted channel. Matching SHA-256 values confirm the contents match. They say nothing about who wrote the original. If they differ, keep A's original, set B's copy aside and repeat into a fresh folder.

```sh
shasum -a 256 shelf-list.txt
```

## If the other device never appears

First check that both apps are open and both machines are still on the same local network. A guest Wi-Fi network can give both machines an address while isolating them from each other. Move to a trusted LAN or your own hotspot that permits client-to-client traffic. Keep guest isolation in place on networks other people use.

LocalSend normally discovers peers using UDP multicast. The native apps then negotiate the transfer and send the file over a separate connection. A visible name followed by a failed transfer is a reason to check B's receipt prompt, destination space and firewall. For the default configuration, allow the app incoming TCP and UDP on port **53317** on the trusted LAN only. Keep the firewall enabled. Where local policy prevents peer traffic, use an approved removable drive and repeat the same hash check. [Firewall and isolation guidance](https://github.com/localsend/localsend) · [Discovery and transfer protocol](https://github.com/localsend/protocol)

## After a device is erased

Keep a separate copy of the shelf list and, where offered, the official installer for the exact desktop platform plus any required dependencies. Store sensitive files on protected media. A store listing, a receipt in LocalSend's history or an app already installed on another phone cannot rebuild a blank device. Mobile installation may need a store connection, signing checks or device permission. Until a spare can install, launch, receive and verify a fresh file offline, count only the already-prepared pair as available. If all you need to pass is a short note, see [nearby messaging with Briar](offline-messaging.md).

*Source check, 2 December 2026. The hash command was exercised on local synthetic files. The two-Mac transfer and hotspot are reader exercises.*
