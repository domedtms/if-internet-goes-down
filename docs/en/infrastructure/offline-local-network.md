# Keep the workshop LAN running without its uplink

[Project home](../../../README.md) · [Italiano](../../it/infrastructure/offline-local-network.md)

A phone reports “no internet” just as someone needs a page from the workshop library. Leave it on Wi-Fi. The page lives on a mini PC plugged into the router two metres away. The useful test is whether the phone can open that page after **everything starts with the WAN already unplugged**.

![Illustrative workshop LAN. A Wi-Fi client at .101 reaches the wired server at .10 through the router at .1. Only the WAN branch is disconnected.](../../../assets/diagrams/infrastructure/workshop-lan.svg)

## Give the server an address you can write on a card

Use one router you control with a built-in Ethernet switch, Wi-Fi access point and DHCP server. Plug the mini PC into a **LAN** port. If you already use a separate access point, bridge it to the same LAN and leave address assignment to the router. A standalone access point may provide Wi-Fi without providing any addresses. Check the manual for local setup, compatible Wi-Fi bands and security modes, and operation after a restart without a cloud login.

| On the workshop card | Example value |
| --- | --- |
| Trusted LAN / subnet mask | `192.168.50.0/24` / `255.255.255.0` |
| Router and default gateway | `192.168.50.1` |
| Wired server, hostname `shelf` | `192.168.50.10` by DHCP reservation |
| Ordinary client leases | `.100`–`.199`, e.g. `192.168.50.101` |
| Library / file share | `http://192.168.50.10:8080/` / `smb://192.168.50.10/workshop` |

These are private RFC 1918 examples. Keep your existing subnet and substitute its values throughout all four guides. At the router’s **local** settings, record the wired adapter’s MAC or client identifier from its lease and reserve one free address for it. Exclude that address from ordinary allocation. Some routers require reservations inside their pool and exclude them automatically. Follow that model’s rule and write down the resulting address. Reconnect the server and check the new lease at both ends. A lease expires or renews. A reservation tells this DHCP server which address to offer the same client next time. [Private addresses](https://www.rfc-editor.org/rfc/rfc1918) · [DHCP leases](https://www.rfc-editor.org/rfc/rfc2131)

The gateway carries traffic destined for other networks. Two hosts on this `/24` exchange frames through the switch or access point even if the gateway has no upstream route. A name adds a separate dependency. `shelf.home.arpa` works if the local DNS server has that record and the client uses it. `shelf.local` needs an mDNS responder on the server and multicast support on the same link. The setup here uses the numeric address, including on clients with encrypted DNS or a VPN that bypasses the router’s resolver. [Home DNS names](https://www.rfc-editor.org/rfc/rfc8375) · [Multicast DNS](https://www.rfc-editor.org/rfc/rfc6762)

## Start with the WAN disconnected

1. While online, save this card, the router manual and the [server setup](offline-home-server.md). Check that clients can join the protected main Wi-Fi. Keep guests isolated. Leave WAN administration, port forwarding, exposed-host/DMZ and automatic port mappings for these services off. Keep the router’s inbound IPv6 firewall in place too.
2. Once the [library](shared-knowledge-server.md) is prepared, shut the server down cleanly. Disconnect the router’s **WAN/uplink** on your own test network. Keep the LAN cable in place. Start the router and any separate switch or access point, wait for DHCP, then start `shelf` and join the Wi-Fi from a second device. On a phone, turn off mobile data and choose to stay connected if prompted.
3. Read the phone’s Wi-Fi details and the server’s `ip -br -4 address`. Both should have different addresses in the recorded subnet. In a fresh private browser window, enter `http://192.168.50.10:8080/`, open a previously unvisited article and follow an internal link. Record the title and client address. If the library is not built yet, a fresh [LocalSend file transfer](../communication/local-file-sharing.md) between two prepared clients can establish that peers can communicate. Repeat the library check when the server is ready.

## Read the symptom before changing settings

- **Wi-Fi is visible but the client has only `169.254.x.x` for IPv4.** Check power to the DHCP router, the LAN cable to the access point and the lease pool. A remembered network name alone proves very little.
- **The client gets a lease but cannot open the server by IP.** Check the server’s actual lease, the service and its LAN firewall rule at the console. Check guest isolation, wired-to-wireless restrictions and VPN settings. Use a permitted trusted network if policy isolates peers. Reaching the router’s login page proves only the path to the router.
- **The IP works but the name fails.** Keep using the printed URL. Check the local DNS record or mDNS support separately. A phone that keeps leaving Wi-Fi may need its automatic cellular fallback disabled for the exercise.
- **Everything disappears when power goes out.** Trace the power path to the server, router and any separate switch or access point. A UPS covers only what is plugged into it, for a time that depends on load and battery condition. Practise a clean server shutdown while power remains.

*Sources checked 2 December 2026. The topology is illustrative. The disconnected boot and client checks are reader exercises.*
