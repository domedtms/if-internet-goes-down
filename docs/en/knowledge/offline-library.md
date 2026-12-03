# Build an offline library

[Project home](../../../README.md) · [Italiano](../../it/knowledge/offline-library.md) · [Offline courses](offline-courses.md)

Start with something you plan to read. A novel for the train, a physics chapter for class and a shelf of historical texts call for different downloads. Choose one row below and open the result on the device you will actually carry.

| What you want to read | What to take with you |
| --- | --- |
| [One book from Project Gutenberg](#one-book-from-project-gutenberg) | An EPUB for a reading app, plain text for a text editor, or an HTML package for a browser. |
| [An OpenStax textbook](#a-textbook-from-openstax) | The PDF of the assigned edition, plus any separate study materials you need. |
| [Wikibooks or Wikisource](#wikibooks-and-wikisource-in-kiwix) | Kiwix and a dated ZIM for each project and language you want to browse. |

## One book from Project Gutenberg

1. Open a book’s catalog record. For example, Gutenberg lists Carlo Collodi’s *Le avventure di Pinocchio* in Italian, with illustrations by Carlo Chiostri, as eBook **52484**. Check the language, illustrator or translator, and copyright field before choosing a file. Gutenberg assesses public-domain status under US law. If you are elsewhere, check the status of that edition in your country before downloading or sharing it. Some books are supplied with permission and have their own terms. [Pinocchio catalog record](https://www.gutenberg.org/ebooks/52484) · [Gutenberg permissions](https://www.gutenberg.org/policy/permission.html)
2. For adjustable type, download **EPUB3**. On a computer, open the saved file in an EPUB reader such as Thorium (Windows, macOS or Linux). On iPhone or iPad, open the local file in Books. On Android, choose an installed app that opens local EPUBs. Keep the downloaded file even after importing it into the app. If you only need the words, choose **Plain Text UTF-8** and save the text file. [Gutenberg’s device guide](https://www.gutenberg.org/help/reading_options.html)
3. For an illustrated book on a computer with a browser, choose **Download HTML (zip)** where offered. Extract the entire ZIP into its own folder and open the HTML file inside. When copying the book, take the ZIP or the whole folder. If the words appear but the pictures disappear, extract the original ZIP again and leave the images in their original positions. [Gutenberg’s format guide](https://www.gutenberg.org/help/bibliographic_record.html)

![An EPUB travels as one file. An illustrated HTML download unpacks into a folder whose page and images travel together.](../../../assets/diagrams/gutenberg/book-files.svg)

*Illustrative file layout for an illustrated book. The actual filenames vary by title.*

**Try a later chapter.** Close the reader or browser, disconnect from the internet, then reopen the book from local storage. Jump to a chapter you have never opened. If you chose an illustrated edition, find a picture beyond the cover. Keep Gutenberg’s credits and license notice with the file you back up or pass on.

## A textbook from OpenStax

Take *College Physics 2e* as an example. Check the title, edition and language against your syllabus. On the book’s details page, choose the PDF download, save it locally and open the file in a PDF reader. Go to the chapter you were assigned and find a worked example. Compare its section number with the syllabus before saving a second copy. [College Physics 2e](https://openstax.org/details/books/college-physics-2e)

Build the rest of the lesson around what you will actually use. The preface points to a student solution guide with selected answers. Instructor materials require a verified instructor account. If an exercise needs a linked simulation, the PDF gives you the link. Treat the simulation as a separate dependency and plan a paper exercise if you have no offline copy. With the network off, reopen the PDF, enlarge a labelled figure and read the exercise you intend to solve. [Formats, simulations and study resources](https://openstax.org/books/college-physics-2e/pages/preface)

Save the edition’s copyright page and keep any figure credits. The current preface for *College Physics 2e* specifies **CC BY-NC-SA 4.0**. For sharing or adapting it, follow the edition’s attribution instructions, noncommercial restriction and share-alike terms for adaptations. Check each book and any separately credited illustration before reuse. When refreshing your copy, look at the book’s errata before replacing the PDF your class uses. [Edition and artwork notices](https://openstax.org/books/college-physics-2e/pages/preface) · [Attribution instructions](https://openstax.org/books/college-physics-2e/pages/index)

## Wikibooks and Wikisource in Kiwix

Choose **Wikibooks** to learn a subject from collaboratively written manuals. Choose **Wikisource** to read source texts, such as a published work or a historical document, in a particular edition. Kiwix packages each project separately. English and Italian are separate collections with their own contents and release dates. [Wikibooks and its sister projects](https://en.wikibooks.org/wiki/Wikibooks:Welcome) · [Wikisource on editions and translations](https://en.wikisource.org/wiki/Wikisource:Translations)

1. While online, search for the project in the Kiwix Library and filter by language. Check the date, size and image coverage. For example, the official indexes list `wikibooks_en_all_maxi_2026-10.zim` and `wikisource_it_all_maxi_2026-09.zim`. Choose an edition with images if diagrams matter. Even then, check the particular illustration or scan you need. [Kiwix Library](https://library.kiwix.org/) · [Wikibooks files](https://download.kiwix.org/zim/wikibooks/) · [Wikisource files](https://download.kiwix.org/zim/wikisource/)
2. Download the chosen title inside Kiwix, or save the complete ZIM on a computer and open it as a local file in Kiwix. For a manual transfer, save the published SHA-256 for that exact filename and compare it with your copy. The Wikipedia guide covers the shared reader and verification steps. Use the index for **your** project when looking up the checksum. [Set up Kiwix](wikipedia.md#set-up-kiwix) · [Compare the checksum](wikipedia.md#check-the-file)
3. Disconnect and select the collection from the local library. In Wikibooks, start at a manual’s contents and follow a link to a later chapter. In Wikisource, search for the work, check the edition or translator, then open a section of the text. If a link takes you outside the ZIM, look up the title inside the archive. Record any missing scan or chapter before relying on the collection.

When reusing material, keep the page address, credits, license and any changes you made. A Wikibooks illustration can carry different terms from the surrounding text. On Wikisource, the original and a later translation can have different copyright status. Check the work’s notice and the rules where you will use it. [Wikimedia terms](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use) · [Wikisource translation policy](https://en.wikisource.org/wiki/Wikisource:Translations)

## Recover the library from a second copy

Keep the original EPUB, PDF, HTML ZIP or dated ZIM on a separate drive. Next to each title, record its source URL, language, edition or download date, license and the app that opens it. Save the publisher’s checksum where available. If your copy lives in cloud storage, make it available on the device before disconnecting.

To check the backup, copy one title **from the backup** to an empty local folder. Disconnect the backup drive and the internet. Open the copied title directly, extract it first if it is zipped, and repeat the chapter or exercise check. This demonstrates that the content can be read with the software already installed. To recover after losing the device, you also need a compatible reader and any installer dependencies available offline. Keep a plain-text or HTML edition where offered if installing an EPUB reader may be difficult. For Kiwix, the recovery guide covers desktop packages, Android APKs and App Store limits on iPhone and iPad. [Recover Kiwix and its archives](wikipedia.md#back-up-and-update)

*Based on official sources reviewed 1 December 2026. The project did not independently test downloads, devices or recovery. The offline checks are for the reader to perform.*
