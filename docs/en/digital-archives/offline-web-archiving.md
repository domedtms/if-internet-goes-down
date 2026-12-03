# Save a web page you can still use offline

[Project home](../../../README.md) · [Italiano](../../it/digital-archives/offline-web-archiving.md)

Imagine a public workshop catalogue with two pages. The shelf list says **Drawer 4**. The detail page shows a brass hinge and the words **Tray B**. If all you need is the label and picture, one HTML file can do the job. If you need to follow the shelf list to the part, you have two pages and a link to preserve. This fictional catalogue gives you a small test you can repeat on a site you own or have permission to archive.

## Save the view with SingleFile

1. While online, open the detail page in a clean browser profile with SingleFile available. Stay signed out. Choose a public page whose terms allow the intended copy. Respect access controls, publisher restrictions and other people’s privacy. If a login, paywall or protected stream intervenes, stop there.
2. Expand the section you want to read, scroll far enough to load the photograph and wait for it to sharpen. Click the **SingleFile** toolbar button. With the ordinary HTML output selected, wait for the save to finish and locate the resulting `.html` in Downloads. Give it a descriptive name such as `hinge-detail.html`.
3. Beside it, note the public source address, capture date, tool and what you could see. SingleFile embeds resources such as images and styles in the HTML and normally removes scripts. A link can still point to the live site. A search box, a stream or a second image behind a button may have no usable offline equivalent. [SingleFile demonstration](https://www.getsinglefile.com/) · [SingleFile FAQ](https://github.com/gildas-lormeau/SingleFile/blob/main/faq.md)

![Illustrative coverage. The HTML holds the hinge detail. The WACZ holds the shelf and detail connected by the recorded link. A third page lies outside both copies.](../../../assets/diagrams/digital-archives/capture-coverage.svg)

*Illustrative capture of the shelf (A), hinge detail (B) and an unvisited page (C). The letters identify pages, irrespective of how much each file weighs.*

## Record a path when the link matters

Use **ArchiveWeb.page** when the reading task spans pages or a control loads a separate response. Start a new collection for the shelf. From the extension, start capture at the public shelf page, follow **Drawer 4**, open the detail you need and wait for pending requests to settle. Stop recording before leaving the example. In the collection list use the download control under **Actions** to save that collection as a WACZ. Store the file outside the browser profile. [Start and stop a capture](https://archiveweb.page/en/usage/) · [Export a collection](https://archiveweb.page/en/download/)

A WARC stores records such as captured HTTP responses. A WACZ packages WARC data with an index and metadata for a replay tool. The replay can supply a recorded response when you follow the same path. A new search, an unvisited page or a server action may still fail. A recording can also retain private URLs, form values, personalized content or session data such as cookies in recorded exchanges. Treat any accidental private capture as sensitive, keep it out of shared folders and the repository, and make a fresh public capture before sharing anything.

## Test from the copy

Close the live tabs. Use a separate profile with no cache from the source site, or a second device. Have an offline-capable copy of **ReplayWeb.page** ready before disconnecting. Its desktop reader opens local archives. A web app prepared for offline use also depends on the browser retaining its local data. Disable all Internet connections for the test. [Offline reader options](https://replayweb.page/docs/user-guide/offline-use/) · [Load a local archive](https://replayweb.page/docs/user-guide/loading/)

- Open the **local HTML file** in a browser. Find *Tray B* and inspect the picture. Do this offline, particularly with unfamiliar HTML. Leave external content blocked and never enter credentials into a saved page.
- Open the **local WACZ** in the reader, choose the shelf capture and follow *Drawer 4* inside the replay. Read *Tray B* on the destination page. Opening two entries independently would miss a broken link between them.
- Record exactly what passed. If the picture is missing, return online to the permitted source, load it fully and save a new dated capture. If the interaction still fails, preserve the two readable views and describe the gap. Keep the last working copy until its replacement passes the same test.

For an artwork or book offered as a downloadable file, preserve that file and its rights record as well. [Keep a cultural item with its provenance](digital-heritage-preservation.md)

*Source check, 2 December 2026. A synthetic HTML file and a two-page synthetic WACZ were tested in a fresh browser profile. With the web reader and its index already loaded, the browser was taken offline before either archived page was opened. The shelf link reached the detail, text and embedded image. The local HTML also displayed its image. Its live link failed offline. Capturing a real site with the extensions and launching the reader from cold are separate reader tests.*
