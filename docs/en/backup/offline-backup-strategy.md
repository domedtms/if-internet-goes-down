# Decide what the workshop needs back first

[Project home](../../../README.md) · [Italiano](../../it/backup/offline-backup-strategy.md)

On Friday someone notices that Wednesday’s parts list had the right dimensions. On Saturday the server disk fails. On Sunday the whole workshop is inaccessible. A copy that solves Friday’s problem can be useless on Sunday. Plan for all three before choosing a backup destination.

## Give each dataset a recovery test

Walk through one job on `shelf`. Someone reads an article, edits a parts list and closes the share. At the local console, use `du -sh /srv/samba/workshop /srv/kiwix` with permission to read both trees. Record the date, sizes, who can release each copy and the last usable revision. Add the things you would need to open the files on a blank machine.

| What to recover | When to capture it | Evidence to keep separately |
| --- | --- | --- |
| The writable share, including `parts-check.txt` | First priority. Close open files and back up after each working day and before a risky edit. | Snapshot ID, date, hash of the accepted parts list, Unix owner and mode. |
| The means to serve it | At commissioning and after changes to accounts, packages, firewall or services. | Boot mode, verified Debian DVD-1, matching offline packages, restic executable, network card, configuration, units and a route to the credentials. |
| The public library | When accepting a dated edition or changing the catalogue. Keep the previous working pair. | ZIM filename and publisher digest, matching XML, article title and an internal link. |

Give private originals and exports their own access rules. If the inventory includes an archive, retain the metadata, formats and offline reader from the [personal data guide](../personal-data/personal-data-preservation.md). A file still represented by a cloud placeholder contributes no recoverable content. Test one export locally before adding its size to the plan.

## Place three copies where different failures can reach them

One workable **3-2-1** arrangement uses the server’s internal SSD for the working files and two removable magnetic hard drives, A and B, each with its own encrypted repository. That gives three copies, two medium types and one off-site location. Bring only one backup drive to the server at a time. Back up from the accepted source to each independent repository. Never build B by mirroring a suspect A. [US-CERT guide to backup media](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf)

![The working SSD on shelf feeds two separate hard-drive repositories on different visits. A stays detached locally between backups and B returns to a second building.](../../../assets/diagrams/backup/copy-locations.svg)

Use A each evening, eject it and disconnect its cable. Keep B encrypted and disconnected in another building. For a weekly update, leave A detached, retrieve B, verify the mounted drive’s identity, back up, check it and return it promptly. While B is on site, a fire could take all three. Record that exposure or arrange an exchange with another verified off-site medium if continuous coverage matters. Keep unlock instructions accessible if the workshop is lost.

Sync can quickly replicate an accidental edit. A RAID mirror can carry on after one disk fails and replicate the same deletion. Local filesystem snapshots can recover an older version while their storage survives. Count a copy in this plan only if you can still read it after the failure it is meant to cover. A mounted backup writable by the affected host is exposed to malware and operator error.

## Put numbers on the recovery card

Suppose the first backup covers **120 GiB** and each day adds **2 GiB** of distinct changed data. Thirty such days give an estimated 180 GiB per repository. Allowing another 25% gives **225 GiB per drive**, plus separate room to restore the desired dataset. This is a planning example. Large replacement ZIMs, metadata, compression and actual reuse change the figure. Measure free space before and after each run. Keep the new and previous editions in the estimate until both retention and recovery tests allow a change.

For a disk failure, assume a **24-hour recovery point objective (RPO)** and a **four-hour recovery time objective (RTO)** for the share. The first is the maximum tolerable span of lost edits. The second runs from loss of service until a second client can read **and write** again. A successful daily copy can meet the first target. A weekly off-site copy alone leaves up to seven days of exposure after a building loss, plus travel time. A missed or unreadable copy extends either window. Enter the actual last verified times for A and B.

Keep the card with the kit. Write down which drive and dated revision would recover Wednesday’s list, where the operator gets the password, and when each copy last passed a restore. Then [recover the older list from an encrypted repository](encrypted-incremental-backups.md), [check its bytes](data-integrity-long-term-preservation.md) and [time the replacement server](disaster-recovery.md). Use the measured result to revise the targets.

*Planning assumptions for the workshop example. Source reviewed 2 December 2026.*
