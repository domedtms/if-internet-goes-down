# Keep a cultural work with its catalogue record

[Project home](../../../README.md) · [Italiano](../../it/digital-archives/digital-heritage-preservation.md)

A JPEG named `1958.39_print.jpg` tells you very little when you find it on a spare drive. Its number connects the image to Claude Monet’s *The Red Kerchief* at the Cleveland Museum of Art. Keep that connection intact and a future reader can identify the object, credit the collection and decide whether the copy suits their purpose.

## Choose a reproduction by the detail you need

Open the museum’s record. Match the title, artist, approximate date **c. 1868–73**, accession **1958.39** and credit **Bequest of Leonard C. Hanna Jr.** In the museum’s public data for this item, `share_license_status` is `CC0`. Under `images` the museum lists a web JPEG (723 × 900), a print JPEG (2732 × 3400) and a full TIFF (11652 × 14500). For a study sheet you can zoom into, select the **print JPEG**. The TIFF adds considerable storage cost. Keep one rendition you can justify. [Museum record](https://www.clevelandart.org/art/135382) · [Item metadata and image choices](https://openaccess-api.clevelandart.org/api/artworks/135382) · [Print JPEG](https://openaccess-cdn.clevelandart.org/1958.39/1958.39_print.jpg)

The museum releases designated images under CC0. Its catalogue also describes works without an open image. Check the rights field **and** the actual downloadable file on each item. Preserve the museum credit even where attribution is optional. When an institution offers only a catalogue entry or an in-gallery viewer, keep the citation and record what is unavailable. [Cleveland’s open-access policy](https://www.clevelandart.org/open-access)

## File the evidence beside the image

In a folder named `CMA-1958.39`, keep the downloaded JPEG under its supplied name. Add a UTF-8 text note with the identifiers and credit above, museum and object title, catalogue URL, exact public file URL, format, dimensions, retrieval date and rights statement with its source. Describe any crop or colour adjustment in a separate note and keep the original bytes. Retrieve the image once through the museum’s offered download, then inspect the local image dimensions and zoom in on the red garment behind the glass.

In Terminal on macOS, **inside that folder**, run the first line once when you accept the original. Copy the whole folder to an independent drive. From the copied folder, run the second line. Retain the first manifest with the dated acquisition.

```sh
shasum -a 256 1958.39_print.jpg > SHA256SUMS.txt
shasum -a 256 -c SHA256SUMS.txt
```

Look for `1958.39_print.jpg: OK`. A mismatch calls for comparison with a known-good copy before you replace anything. A matching digest shows the checked bytes agree with your baseline. The catalogue record supplies provenance. The digest alone cannot establish authorship, rights or whether the first download was the intended picture.

## Keep a readable edition of a book

For a publication, the **edition** is part of the object. On Standard Ebooks, find *Alice’s Adventures in Wonderland*, by Lewis Carroll, illustrated by John Tenniel. Read the territorial rights notice for this edition. The publisher believes the book is free of copyright restrictions in the US and asks readers elsewhere to verify local status before downloading or using it. Keep the edition’s own notices and colophon. The museum’s image terms apply only to its material. [Standard Ebooks edition and download choices](https://standardebooks.org/ebooks/lewis-carroll/alices-adventures-in-wonderland/john-tenniel)

Choose **Compatible epub** for an ordinary EPUB reader. Wait for the browser download to finish. Saving the “download has started” page would give you XHTML even though the address ends in `.epub`. In a second folder record language, author, illustrator, publisher, edition URL, filename, retrieval date, rights note and a SHA-256 digest for that file. Disconnect, open the book from the backup, navigate to the first chapter via the contents and find a Tenniel illustration. Record the reader and result alongside the image check. [Recover a book and its reader](../knowledge/offline-library.md)

*Source check, 2 December 2026. The museum’s item metadata and JPEG response headers were checked. The publisher’s download page led to an EPUB response. The checksum commands were exercised on synthetic data. Opening these two cultural files from a backup is the reader’s test.*
