# Bring photos, documents, contacts and calendars home

[Project home](../../../README.md) · [Italiano](../../it/personal-data/personal-data-preservation.md)

Picture a small archive for a fictional exhibition. You want the photograph *Blue door* with its caption, the final floor plan, the venue contact and the opening time. Write those four things on a private checklist before requesting anything. It will tell you more about the export than a count of the ZIP files.

## Prepare a private destination

Choose a local encrypted volume you control, outside cloud sync, shared folders and source repositories. Set the browser’s download destination there before starting and allow space for both the archives and extracted files. Keep the means of unlocking the volume in a separate, recoverable place. A ZIP extension says nothing about confidentiality. The archives, their indexes, metadata, temporary extracts and download links can all identify people.

## Request the files from the provider you use

**Google Takeout.** From Google’s account help, follow the link to Takeout. Deselect all products, then select only what you need, for example Photos and Drive. Inspect any album, folder and format choices offered. For a cloud-native document choose an editable export if you need to revise it, or a PDF for its final layout if offered. Keep an existing original PDF as a file. Choose **Next step**, email delivery, a one-time export, ZIP and a part size your local disk can handle. Create the export. Return to Takeout to check its status and download **every part** before expiry, normally about seven days after availability. Note the request date and products. Recent changes can miss the export, and work or school administrators may restrict it. [Google’s Takeout instructions and limitations](https://support.google.com/accounts/answer/3024190)

For portable address and event files, open Google Contacts on a computer, select the required contacts, choose **Export** and select **vCard**. In Google Calendar on a computer, use **Settings → Import & export → Export**. The ZIP contains individual `.ics` calendars. Check which calendars you have permission to export. Record any shared calendar that was omitted. [Google Contacts export](https://support.google.com/contacts/answer/7199294) · [Google Calendar export and permissions](https://support.google.com/calendar/answer/37111)

**Apple Data & Privacy.** Follow the Data & Privacy link from Apple Support, sign in yourself and choose **Request a copy of your data**. Select the available iCloud categories you need and continue through the request. When Apple notifies you, return to that portal, check the list and download each part to the encrypted volume. Apple gives you **14 days** once the files are available. Categories depend on region and what Apple holds. Apple cannot supply data it cannot decrypt. Purchase records can appear without the purchased books or films. Apple documents original photo, video and document formats and portable formats including VCF and ICS. [Apple’s request procedure, formats and exclusions](https://support.apple.com/en-us/102208)

If a needed file is on a trusted Mac, use Finder to copy it out of iCloud Drive to the private volume while online. Allow the full download to finish. In Photos choose the images, then **File → Export → Export Unmodified Original**. Select the IPTC-as-XMP option if you want the supported metadata in a sidecar. A Live Photo can produce both an image and a video. If the edited look matters, export the edited version separately. In Contacts, export selected cards as vCard. In Calendar select the calendar and use **File → Export → Export** for an ICS copy. This avoids publishing a private calendar to obtain a link. [Apple’s iCloud archiving instructions](https://support.apple.com/en-us/108306) · [Photos export options](https://support.apple.com/guide/photos/export-photos-videos-slideshows-and-memories-pht6e157c5f/mac)

## Recover the four items from an independent copy

Keep the delivered archives intact and extract working copies into new private folders. Inspect filenames and available space first. Use an up-to-date archive reader, stop if entries point outside the intended folder and leave unexpected executables or macros unopened. If you consult an exported HTML index, open it offline with external content blocked. Never send it to an online viewer.

| Exhibition item | What to keep | Test with the network disconnected |
| --- | --- | --- |
| Blue door | Image at delivered resolution, associated JSON or XMP, any companion video or edited rendition | Open at full size. Find the caption in the image metadata or sidecar. Check the capture date against a known date. The filesystem date can reflect the download. |
| Floor plan | Original document or an explicitly named conversion | Open the last page in a local reader. A cloud shortcut or placeholder may display a name and thumbnail without the document bytes. |
| Venue contact | Exported `.vcf` | Read the name and phone field in a local viewer or import into an empty, unsynced address book. |
| Opening time | Exported `.ics` | Check the date, time zone and one occurrence of a recurring event in an empty local calendar. |

Google Photos can put service-added metadata such as comments in a secondary JSON file. Keep original names and folder relationships across parts. Renaming every photograph or merging all extracted folders can separate a photo from its metadata or overwrite a namesake. If the caption exists only in JSON, record that fact. Another photo app may not import it. [Google’s photo metadata notes](https://support.google.com/accounts/answer/3024190)

Copy the archives and private checklist to a second encrypted device that can be disconnected. Test the four rows **from that copy** in a fresh folder. Record missing items and request a narrower export while the account is accessible. A successful read preserves those items. Rebuilding sharing permissions, cloud edit history, album relationships or a whole account is a different test. Keep the last known-good export until its successor passes. [Preserve mail and test vault access](offline-email-identity.md)

*Provider documentation checked 2 December 2026. The exhibition is fictional. The export and recovery steps are reader exercises using the account holder’s own permissions.*
