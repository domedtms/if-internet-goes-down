<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-dark.svg">
    <img src="assets/brand/banner-light.svg" alt="If Internet Goes Down" width="100%">
  </picture>
</h1>

<p align="center"><strong>English</strong> · <a href="translations/README.it.md">Italiano</a></p>
<p align="center"><em>The Internet can disappear. Knowledge shouldn't.</em></p>

Read a book, find your way home or recover yesterday’s work when your connection fails. These 32 guides show how to prepare the files and tools you need while online, then check that they still work offline.

[Where to start](#where-to-start) · [Guide index](#guide-index) · [How the guides are checked](#how-the-guides-are-checked) · [Support the project](#support-the-project)

## Where to start

- **Taking a trip?** Open the [phone navigation guide](docs/en/maps/offline-navigation.md). With mobile data and Wi-Fi off, find your arrival station and calculate the return route.
- **Studying away from a connection?** Start with [one book or textbook](docs/en/knowledge/offline-library.md). Open the chapter you need on the device you will carry.
- **Sharing a library in a classroom or workshop?** Start with the [local network](docs/en/infrastructure/offline-local-network.md), then open the library from a second device with the router’s internet cable unplugged.
- **Trying to protect your files?** Use the [backup plan](docs/en/backup/offline-backup-strategy.md) to choose one file and a recovery deadline. Restore a previous version into an empty folder while the current copy stays in place.

Save a local copy of this repository while connected so the instructions travel with you. It contains guides, original diagrams and a small Python example. Get readers, installers, models and datasets from their publishers, and keep private exports on storage you control. Check each publisher’s terms before sharing a copy.

## Guide index

### Knowledge and education

- [Wikipedia with Kiwix](docs/en/knowledge/wikipedia.md) — Choose a dated edition and look up an article you have never opened.
- [Books and textbooks](docs/en/knowledge/offline-library.md) — Pick a format for your reader and reopen the book from a second copy.
- [Courses and lessons](docs/en/knowledge/offline-courses.md) — Carry an MIT course on a drive or share lessons over a local network with Kolibri.

### Maps and navigation

- [Phone navigation](docs/en/maps/offline-navigation.md) — Download the regions for a trip, find your destination and try a different route back.
- [Map data and GPX tracks](docs/en/maps/offline-map-data.md) — Keep a dated regional map alongside a track you can reopen in QGIS.

### Personal records

- [Cloud exports](docs/en/personal-data/personal-data-preservation.md) — Recover a photo with its caption, a document, a contact and a calendar event.
- [Email and password vaults](docs/en/personal-data/offline-email-identity.md) — Open a saved attachment and unlock a backup of your encrypted vault.

### Digital archives

- [Web pages and linked captures](docs/en/digital-archives/offline-web-archiving.md) — Save a single page or record a browsing session, then follow a link from the saved copy.
- [Artworks and digital editions](docs/en/digital-archives/digital-heritage-preservation.md) — Keep a reproduction or ebook with its catalogue record, credits and reuse terms.

### Practical references

- [First-aid references](docs/en/practical-knowledge/offline-health-first-aid.md) — Match the edition cited in your course to its publisher and intended audience.
- [Repair manuals](docs/en/practical-knowledge/offline-repair-engineering.md) — Match the model and market on a machine’s label to the correct manual and parts index.
- [Food, water and gardening references](docs/en/practical-knowledge/offline-food-water-agriculture.md) — File a hygiene manual, the water report for your area and a growing guide suited to the site.
- [Household emergency plans](docs/en/practical-knowledge/offline-emergency-preparedness.md) — Keep public guidance easy to share and private contact details accessible to the household.

### Software and development

- [Bootable Ubuntu USB](docs/en/software/offline-operating-systems.md) — Authenticate the installation image and rehearse a live boot on the intended PC.
- [Searchable Python manuals](docs/en/software/offline-developer-documentation.md) — Save the documentation for your Python version and look up a method in a fresh browser session.
- [Python and npm packages](docs/en/software/offline-package-management.md) — Collect the dependencies and rehearse an installation in an empty project directory.
- [Rebuild a tool from Git](docs/en/software/offline-development-environment.md) — Restore a branch from a Git bundle and build the note-search example from that copy.

### Local AI

- [Local writing assistant](docs/en/ai/local-ai-assistants.md) — Run a language model on your computer and compare the checklist it produces with the original note.
- [Search your own notes](docs/en/ai/offline-document-intelligence.md) — Retrieve a relevant passage and check the answer against the cited paragraph.
- [Speech transcription](docs/en/ai/offline-speech-recognition.md) — Turn a voice memo into text and timed subtitles, then check names and times against the recording.
- [Model recovery kit](docs/en/ai/ai-model-preservation.md) — Keep the exact model revision, compatible software, checksums and licence together.

### Local communication

- [File transfer on a LAN](docs/en/communication/local-file-sharing.md) — Send a file between two Macs with LocalSend and compare the hashes of the two copies.
- [Nearby messaging with Briar](docs/en/communication/offline-messaging.md) — Pair two Android phones in person and distinguish a queued note from one that reached its recipient.
- [Short messages by radio](docs/en/communication/radio-mesh-communication.md) — Check the local operating rules before trying a two-way exchange with Meshtastic radios.

### Local infrastructure

- [A LAN without an internet uplink](docs/en/infrastructure/offline-local-network.md) — Give the server a stable address and check that a client can reach it after a cold start.
- [A rebuildable Debian server](docs/en/infrastructure/offline-home-server.md) — Assemble the installer, matching packages and configuration for a spare x86-64 PC.
- [A shared Kiwix library](docs/en/infrastructure/shared-knowledge-server.md) — Serve a dated encyclopedia and open a fresh article from a second device.
- [A private file share](docs/en/infrastructure/local-storage-synchronization.md) — Restrict write access with Samba and retrieve the same file after a restart.

### Backup and recovery

- [A 3-2-1 backup plan](docs/en/backup/offline-backup-strategy.md) — Place independent copies, choose what to recover first and estimate how long it will take.
- [Encrypted snapshots with restic](docs/en/backup/encrypted-incremental-backups.md) — Recover yesterday’s 32 mm parts list beside today’s 36 mm revision.
- [File integrity over time](docs/en/backup/data-integrity-long-term-preservation.md) — Use a saved SHA-256 manifest to spot a changed file and a missing one after a transfer.
- [Workshop server recovery](docs/en/backup/disaster-recovery.md) — Rebuild on a spare disk and use a second device to check the library and the writable share.

## How the guides are checked

The guides cite publisher documentation and identify the edition or software version where it matters. Each guide closes with the scope of its checks. Examples include finding a glossary in a downloaded manual and detecting changed bytes in a synthetic parts list. Starting a server with its internet uplink disconnected and reading from a second device is a rehearsal for you to run on your own equipment.

Before relying on a kit, close the application, disconnect from the internet and open something you have never viewed on that device. For recovery, repeat from a separate copy with the original out of reach. Allow for power, free space and compatible software. Live updates and account recovery with an online provider still need a connection.

## Support the project

All project resources are freely accessible. If you find them useful, you can help maintain the guides, translations and diagrams through [GitHub Sponsors](https://github.com/sponsors/domedtms). Contributions are entirely voluntary and do not grant exclusive content, services or influence over editorial decisions.

Feedback and contributions are welcome. To [report a documentation error or suggest a correction](https://github.com/domedtms/if-internet-goes-down/issues), include the guide title and the passage you tried. For a software issue, include the version you used.

## Licensing and governance

The [MIT License](LICENSE) covers original runnable code and configuration examples. [CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers original guides, README and governance prose, and technical diagrams. Third-party terms still apply. See the [scope and attribution guide](LICENSES/README.md) for credit requirements and brand exclusions.

[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Reporting a security concern](SECURITY.md)
