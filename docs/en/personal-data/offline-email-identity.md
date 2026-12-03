# Recover a message, its attachment and an encrypted vault

[Project home](../../../README.md) · [Italiano](../../it/personal-data/offline-email-identity.md)

Suppose a fictional booking confirmation has a subject you remember, a room number in the second paragraph and a seating plan attached. Finding the subject in a mail client proves very little. Reading the room number and opening the plan from a backup, with the network disconnected, tells you what you have actually kept.

## Make the message independent of the mailbox

1. In Thunderbird open **Account Settings → Synchronization & Storage** for the IMAP account. Enable keeping messages on this computer and inspect **Advanced**. Select each required folder, including nested folders and Sent if relevant. Check age and size limits. Wait for synchronization to finish. A header can arrive long before the body. IMAP also propagates deletions. [Mozilla’s IMAP synchronization guide](https://support.mozilla.org/en-US/kb/imap-synchronization)
2. Under **Local Folders** create a dated folder. Select the required messages in the source folder and use **Copy To** to place copies there. Leave the originals in place. Work offline and open an older message *from Local Folders*. Read the second paragraph and open a known, safe attachment. An inline remote picture or a link to a shared drive may require a separate authorized file download. Leave remote images blocked.
3. For one message use **File → Save As → File** and keep the `.eml` on an encrypted volume. An EML can carry a message and the attachments embedded in it. Thunderbird’s default MBOX storage groups messages by folder. Its optional Maildir storage uses individual files. A folder index (`.msf`) alone cannot supply the messages. Keep the existing storage format for a profile backup. [Mozilla on MBOX and Maildir](https://support.mozilla.org/en-US/kb/maildir-thunderbird)

## Back up the profile and try a restore

In **≡ → Tools → Export**, save the profile ZIP directly to encrypted storage. Mozilla documents a **2 GB** ZIP limit. For a profile over that size, use the export screen’s **Open profile folder** link, quit Thunderbird completely and copy the entire profile folder to a new encrypted destination. Check for any custom mail storage located outside the profile and back it up separately. A profile holds address books and settings and can contain saved logins or tokens. Treat the whole backup as a secret. [Mozilla’s profile export and large-profile procedure](https://support.mozilla.org/en-US/kb/thunderbird-export)

Keep a second dated copy on independent encrypted media. Disconnect the network and try **Tools → Import** in a disposable, empty Thunderbird profile. Choose the backed-up profile ZIP or profile folder as appropriate. Leave that test profile offline. Open the message in its local folder, read the room number, open the embedded plan and look up a contact. For an EML-only copy, open the file directly and repeat the body and attachment checks. A successful EML test covers that message. Folder structure, account settings and address books require their own checks. [Thunderbird’s import options](https://support.mozilla.org/en-US/kb/thunderbird-import)

## Prove that the vault opens without the service

Use a **synthetic** KeePassXC database for the first rehearsal. Create a new database, choose a unique master passphrase and add a single entry titled *Exhibition booking* with a harmless note. Save the encrypted `.kdbx`, lock it and copy it to a second device or independent medium. Working offline, open the **copy** in KeePassXC and read the note. For a real vault, back up the KDBX directly. CSV or HTML credential exports expose entries as plaintext. [KeePassXC user guide](https://keepassxc.org/docs/KeePassXC_UserGuide)

![Illustrative recovery paths. The KDBX and its required unlocking factors open a local vault. Account recovery uses a separate provider route that needs a network connection.](../../../assets/diagrams/personal-data/vault-recovery.svg)

*Illustrative paths. Row A ends at the local entry. Row B reaches the online provider, which decides which factors it accepts.*

If you enabled a **key file**, opening the KDBX requires the exact file as well as the configured passphrase. Back up the key file independently and keep it apart from the vault. If you also require a hardware challenge-response key, rehearse with the designated spare. Plan how you could obtain each factor after losing your main device. One encrypted disk holding both your only vault and the only means of unlocking the disk creates a circular dependency. KeePassXC cannot reset a forgotten database password. [KeePassXC’s key-file and recovery guidance](https://keepassxc.org/docs/)

## Keep the account recovery route separate

Record which second factors each important service actually accepts. A password in KDBX cannot recreate a device-bound passkey, replace a missing security key or supply an MFA factor you never enrolled. A synced passkey depends on the relevant credential manager and its recovery rules. A configured authenticator may generate time-based codes offline, but the provider must still be reachable to verify a sign-in. [Passkeys and supported devices](https://support.google.com/accounts/answer/13548313)

Where the provider offers recovery codes, keep the current set in a separately protected recovery store outside the everyday vault, with an independent unlock path. Avoid loose text files, screenshots, email drafts and synced Downloads. For Google, a backup code is single-use, and generating a new set invalidates the previous set. Rehearse locating the protected copy without displaying, entering or consuming a real code. The local vault test proves you can read the stored entry. Only the provider can complete an online account recovery. [Google’s backup-code rules](https://support.google.com/accounts/answer/1187538)

*Documentation checked 2 December 2026. The booking and vault entry are fictional. Mailbox synchronization, profile import, KDBX unlocking and provider recovery are reader exercises. Keep profiles, mail, vaults, key files, codes and any screenshots outside the repository.*
