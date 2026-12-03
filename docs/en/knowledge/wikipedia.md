# Read Wikipedia offline with Kiwix

[Project home](../../../README.md) · [Italiano](../../it/knowledge/wikipedia.md)

You need two things on the device you plan to use offline. **Kiwix** is the free reader. A **ZIM file** holds a dated copy of Wikipedia in the language and edition you choose. If you already have the file on a drive, you can use it again on another device with a compatible reader.

[Choose an edition](#choose-an-edition) · [Set up Kiwix](#set-up-kiwix) · [Check the file](#check-the-file) · [Try it offline](#try-it-offline) · [Back up and update](#back-up-and-update)

## Choose an edition

Search for *Wikipedia* in the [Kiwix Library](https://library.kiwix.org/). Filter by language, then check the scope. A collection on a single subject can be enough for a trip or a class. For the whole language edition, look for `all` in the filename. The next word tells you what each article contains.

![Illustrative diagram of three articles. Mini keeps the introduction, nopic keeps the text, and maxi adds images.](../../../assets/diagrams/wikipedia/editions.svg)

*Illustrative comparison of the same article in three editions.*

| Edition | Choose it when… |
| --- | --- |
| `mini` | You need quick lookups. It keeps introductions and infoboxes where available. |
| `nopic` | You want to read beyond the introduction and can do without pictures. It keeps the full article text. |
| `maxi` | Illustrations matter. It includes article text and available images. Audio and video are generally omitted. |

Check the size of the **specific file** before downloading. For scale, the English `all_maxi` from August 2026 is 127.42 GB (118.67 GiB). The Italian `all_maxi` from November 2026 is 26.68 GB (24.85 GiB). These rounded figures describe those two releases. GB uses powers of ten and GiB uses powers of two. [English file metadata](https://download.kiwix.org/zim/wikipedia/wikipedia_en_all_maxi_2026-08.zim.meta4) · [Italian file metadata](https://download.kiwix.org/zim/wikipedia/wikipedia_it_all_maxi_2026-11.zim.meta4)

Allow space for the reader, the file and any extra copy made during import. A FAT32 drive cannot hold a single file of 4 GiB or more, even if it has enough space overall. For a large ZIM, choose another drive with a format your device can read, such as exFAT on a compatible device.

## Set up Kiwix

Start on the official downloads page. Under **Kiwix**, choose the reader for the device you will use. [Kiwix download options](https://get.kiwix.org/en/solutions/applications/download-options/)

| Device | Get the reader running |
| --- | --- |
| Windows 10 or 11, x64 | Download the Windows x64 ZIP. Extract the whole folder, then launch Kiwix Desktop from inside it. Keep the files together. |
| macOS | Install Kiwix from the Mac App Store, or open the official DMG and drag Kiwix into Applications. Launch the app. |
| Linux | Install Kiwix Desktop through your distribution’s software manager or Flathub. On x86-64, you can also use the official amd64 AppImage. Allow it to run as a program in the file properties, then launch it. |
| Android | Install Kiwix from Google Play, or use the standalone APK linked by Kiwix if your device permits it. |
| iPhone or iPad | Install Kiwix from the App Store and open it while you still have a connection. |

**Download directly in Kiwix.** Open its online catalog, find the edition you chose and start the download. Wait for it to finish, then open the title from your local library. Browsing an online preview leaves you dependent on the connection.

**Download once for several devices.** Use the library’s download option or find the dated filename in the official index. Save the finished `.zim` with its original name. For a large transfer on an unreliable connection, open the official torrent in a BitTorrent client and wait until the ZIM is complete. Wikimedia also publishes raw data exports. For Kiwix, choose the ready-to-read ZIM. [Wikipedia file index](https://download.kiwix.org/zim/wikipedia/) · [Wikimedia Downloads](https://dumps.wikimedia.org/)

To open a file you downloaded or received separately, follow the steps for your device.

- **Windows, macOS or Linux.** In Kiwix, choose the command to open a local file and select the `.zim` itself. Leave an external drive connected if you read from it. If you move the file later, open it again from its new location.
- **Android.** Use the file picker in Kiwix to select the transferred ZIM. The Google Play build may prompt you to move it to storage managed by Kiwix. Allow the move to finish and open the title in the local library. [Kiwix for Android file access](https://github.com/kiwix/kiwix-android/blob/main/README.md)
- **iPhone or iPad.** Save the complete ZIM under *On My iPhone* or *On My iPad* in Files. Tap the file to open it with Kiwix. If the file is in iCloud Drive, download a local copy before disconnecting. [Kiwix for Apple release notes](https://github.com/kiwix/kiwix-apple/blob/main/CHANGELOG.md)

## Check the file

For a manual download or transfer, get the **SHA-256 checksum** from the download details in the Kiwix Library. You can also copy the exact file URL from the official Wikipedia index and append `.sha256` after `.zim`. Save the published value with the filename, including its date. [Kiwix checksum instructions](https://hub.kiwix.org/weblog/2026/03/question-time-q1-2026/)

![Illustrative diagram. Compare the SHA-256 published by Kiwix with the SHA-256 calculated from your local ZIM.](../../../assets/diagrams/wikipedia/checksum.svg)

*Illustrative comparison for one dated file.*

On a computer, open a terminal in the folder containing the ZIM. Run the command for your system, replacing `archive.zim` with the actual filename. If the phone app manages its own downloads, you can do this check on the computer copy you plan to back up or transfer.

| System | Command |
| --- | --- |
| Windows PowerShell | `(Get-FileHash -Algorithm SHA256 -LiteralPath '.\archive.zim').Hash` |
| macOS | `shasum -a 256 './archive.zim'` |
| Linux | `sha256sum './archive.zim'` |

Compare all 64 hexadecimal characters, ignoring letter case. A match means the file agrees with the copy described by Kiwix. If the values differ, check the exact edition and date first. Then complete the download or repeat the transfer from a verified copy and check again. If the official value is unavailable, label your own result **local baseline**. It can reveal a later change, but cannot confirm the original download.

## Try it offline

1. Close Kiwix. Turn off Wi-Fi and mobile data, and unplug Ethernet if connected.
2. Reopen Kiwix and select the downloaded title in your local library. Search for an article you have **never opened** in the selected language. Open it and follow a link to another article within the collection.
3. For `maxi`, find an illustrated article and open an included image. For `nopic`, check that you can read past the introduction. Repeat after restarting the device if you plan to rely on it during an outage.

If a title disappears, check that the file is still local and the drive is connected. If a link fails, search for the target title in the same archive. A subject collection may omit the page, and a citation may point to a website that needs internet access. You can read the captured articles offline. Live edits, recent changes and some interactive elements require the website.

## Back up and update

Keep a second copy of the dated ZIM and its checksum on a separate drive. Save a compatible reader package where one is available, plus any required dependencies, especially for Linux. To check recovery, open the **backup file** in Kiwix from its own location, disconnecting the original drive first if it is removable. Compare its hash with your saved reference.

On Android, a saved official APK can help reinstall the reader if the device supports it and permits local installation. On iPhone and iPad, keep Kiwix installed. An offloaded app keeps its data but needs to be downloaded again before it can open. Disable automatic offloading if you depend on the reader. A ZIM backup alone cannot reinstall the app after deletion or a reset. [Apple’s storage guide](https://support.apple.com/guide/iphone/iph47c931112/ios)

When you want newer articles, download the new dated ZIM in full. Keep space for both editions, check the new file and repeat the offline reading test before retiring the old copy. If you redistribute material from an archive, retain the applicable credits and check the license of each image or other media file. [Kiwix catalog and updates](https://get.kiwix.org/en/solutions/catalog/) · [Wikimedia Terms of Use](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use)

*Sources reviewed 1 December 2026. Edition details also draw on the [openZIM Wikipedia archiving tool](https://github.com/openzim/mwoffliner). The offline checks above are for the reader to perform.*
