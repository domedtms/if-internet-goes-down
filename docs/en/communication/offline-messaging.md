# Exchange a private note between two nearby Android phones

[Project home](../../../README.md) · [Italiano](../../it/communication/offline-messaging.md)

Two people are setting out chairs at a workshop. They need to agree on a table number while mobile data and the venue's internet are down. With Briar on both Android phones, they can add each other in person and exchange a private note over Bluetooth. If there is a working local Wi-Fi network, it offers a second path. Agree on a meeting point before you split up.

## Prepare while you have a connection

Get Briar from the project's Android download page, which links to Google Play, F-Droid and the project's signed APK. Each person opens their own app, chooses a nickname and sets a strong password they can retrieve securely. The identity and keys live on that phone. Protect the phone with a screen lock and check what message previews reveal on the lock screen. If you expect to receive messages with the screen off, review Briar's Android battery prompts and rehearse that case separately. The project is in maintenance mode and reports that background operation on Android can be unreliable. [Android distribution](https://briarproject.org/download-briar/) · [Account and device settings](https://briarproject.org/manual/) · [Project maintenance notice](https://www.briarproject.org/news/2026-maintenance-mode/)

## Introduce the phones, face to face

1. With both people present and signed in, turn off mobile data and Wi-Fi on both phones. Keep Bluetooth on. This isolates the Bluetooth path for the first exchange.
2. On **each** phone, open the contacts list, tap **+** and choose **Add contact nearby**. Allow camera access and the Bluetooth discovery permissions Android requests. Depending on the Android version these may include nearby devices, location or temporary Bluetooth visibility.
3. Scan the code on the other person's live screen, then let them scan yours. Keep Briar open while the phones connect. Check that the new contact appears on **both** phones before walking away. A nickname alone can belong to someone else. If pairing stalls, both people return to the list and restart the nearby procedure. The separate invitation-link workflow for distant contacts needs internet access. [Briar quick start](https://briarproject.org/quick-start/)

## Tell a queued note from a delivered one

With the contacts established, switch Bluetooth off on B so there is no remaining path. On A open B's private conversation and send **Table 7, blue chairs**. Seeing the text on A proves only that A has the note. Bring the phones together again, turn Bluetooth back on and keep Briar in the foreground on both. If needed, use **Connect via Bluetooth** in the conversation. Once they connect, Briar can synchronize the pending note. Ask B to read it on their own screen and reply **Blue chairs at 7**. The exercise passes when A sees that reply. [Offline reconnection](https://briarproject.org/quick-start/)

![Illustrative sequence. With the link down, A holds a note for B. After reconnection the note goes to B. A distinct reply travels back to A.](../../../assets/diagrams/communication/queued-note.svg)

*The final arrow is a reply written by the recipient. A green contact indicator only reports a connection.*

To try Wi-Fi on its own, keep mobile data off, disable Bluetooth after onboarding, enable Wi-Fi in Briar if needed and join both phones to the same trusted LAN or a hotspot that allows peers to communicate without internet. Send a **different** table number and check a fresh reply. Nearby Bluetooth needs no access point. Local Wi-Fi needs an access point or hotspot that stays up. In this two-phone setup, a third person's passing phone cannot carry a private note on to B. Briar can synchronize shared forum posts with participating contacts under different rules. [Private messages and forum sync](https://briarproject.org/quick-start/)

## If the reply never comes

Check that B is signed in, that both apps can use the chosen transport and that Android has not suspended either app. Bring them back to the same room and try with both screens awake. If the exchange works only then, record that limitation. Leave an unconfirmed note pending and use the agreed meeting point for anything time-sensitive.

Losing the original phone, erasing app data or forgetting the password can cost you the identity, contacts and local history. Briar offers no account backup or password reset. Keeping a verified APK may let a compatible Android device reinstall the software if local policy permits. It cannot restore another phone's keys. On a replacement, create a new identity, tell people about the change through a trusted route and repeat the mutual scan. Practice a fresh installation only on a spare device. For handing over a document on a LAN, see [local file sharing](local-file-sharing.md). [Recovery limits](https://briarproject.org/manual/)

*Source check, 2 December 2026. Pairing, background reception and message delivery are two-device reader exercises. No Android session was tested for this guide.*
