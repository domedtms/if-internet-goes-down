# Leggere Wikipedia offline con Kiwix

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/knowledge/wikipedia.md)

Sul dispositivo che userai senza connessione servono due cose. **Kiwix** è l’app gratuita per la lettura. Il **file ZIM** contiene una copia di Wikipedia in una lingua e in un’edizione precise, aggiornata al periodo indicato nel nome. Se hai già il file su un disco, puoi usarlo anche su un altro dispositivo dotato di un lettore compatibile.

[Quale edizione scegliere](#quale-edizione-scegliere) · [Preparare Kiwix](#preparare-kiwix) · [Verificare il file](#verificare-il-file) · [Fare una prova offline](#fare-una-prova-offline) · [Backup e aggiornamenti](#backup-e-aggiornamenti)

## Quale edizione scegliere

Cerca *Wikipedia* nella [biblioteca di Kiwix](https://library.kiwix.org/). Filtra per lingua e controlla quali voci comprende la raccolta. Per un corso o un viaggio può bastare una selezione tematica. Se vuoi l’intera edizione in una lingua, cerca `all` nel nome del file. La parola successiva indica cosa troverai nelle singole voci.

![Schema illustrativo di tre voci. Mini conserva l’introduzione, nopic conserva il testo e maxi aggiunge le immagini.](../../../assets/diagrams/wikipedia/editions.svg)

*Confronto illustrativo della stessa voce nelle tre edizioni.*

| Edizione | Quando sceglierla |
| --- | --- |
| `mini` | Per una consultazione rapida. Conserva l’introduzione e, dove presente, il riquadro riepilogativo della voce. |
| `nopic` | Per leggere le voci per esteso risparmiando spazio. Conserva il testo completo, senza immagini. |
| `maxi` | Per consultare anche fotografie e illustrazioni. Include il testo e le immagini disponibili. In genere audio e video sono esclusi. |

Prima di scaricare, controlla la dimensione del **file che hai scelto**. Per orientarti, l’edizione inglese `all_maxi` di agosto 2026 occupa 127,42 GB (118,67 GiB). Quella italiana di novembre 2026 occupa 26,68 GB (24,85 GiB). Sono valori arrotondati riferiti a quelle due edizioni. I GB usano potenze di dieci, i GiB potenze di due. [Metadati del file inglese](https://download.kiwix.org/zim/wikipedia/wikipedia_en_all_maxi_2026-08.zim.meta4) · [Metadati del file italiano](https://download.kiwix.org/zim/wikipedia/wikipedia_it_all_maxi_2026-11.zim.meta4)

Lascia spazio anche per il lettore e per un’eventuale copia creata durante l’importazione. Un disco FAT32 non può contenere un singolo file da 4 GiB o più, anche se lo spazio libero complessivo è sufficiente. Per uno ZIM di grandi dimensioni scegli un altro supporto con un formato leggibile dal dispositivo, per esempio exFAT se compatibile.

## Preparare Kiwix

Nella pagina ufficiale dei download trovi la sezione **Kiwix**. Scegli il lettore per il dispositivo su cui consulterai Wikipedia. [Download ufficiali di Kiwix](https://get.kiwix.org/en/solutions/applications/download-options/)

| Dispositivo | Come avviare il lettore |
| --- | --- |
| Windows 10 o 11, x64 | Scarica lo ZIP per Windows x64. Estrai l’intera cartella e avvia Kiwix Desktop al suo interno, lasciando insieme tutti i file. |
| macOS | Installa Kiwix dal Mac App Store oppure apri il DMG ufficiale e trascina Kiwix in Applicazioni. Avvia l’app. |
| Linux | Installa Kiwix Desktop dal gestore software della distribuzione o da Flathub. Su x86-64 puoi anche usare l’AppImage ufficiale per amd64. Nelle proprietà del file consenti l’esecuzione come programma, quindi avvialo. |
| Android | Installa Kiwix da Google Play oppure usa l’APK distribuito da Kiwix, se il dispositivo consente l’installazione locale. |
| iPhone o iPad | Installa Kiwix dall’App Store e apri l’app mentre hai ancora una connessione. |

**Per scaricare direttamente in Kiwix**, apri il catalogo online dell’app, individua l’edizione scelta e avvia il download. Attendi che finisca, poi apri il titolo dalla biblioteca locale. Se hai solo sfogliato l’anteprima online, per leggere le voci ti servirà ancora la connessione.

**Per usare lo stesso download su più dispositivi**, scegli l’opzione di download nella biblioteca online oppure cerca il file con la data nell’indice ufficiale. Conserva il `.zim` completo con il nome originale. Se il file è grande e la connessione instabile, apri il torrent ufficiale con un programma BitTorrent e attendi il completamento dello ZIM. Wikimedia pubblica anche esportazioni di dati grezzi. Per Kiwix scegli lo ZIM già pronto per la lettura. [Indice dei file di Wikipedia](https://download.kiwix.org/zim/wikipedia/) · [Download di Wikimedia](https://dumps.wikimedia.org/)

Se hai scaricato il file a parte o lo hai ricevuto su un altro supporto, aprilo così.

- **Windows, macOS o Linux.** In Kiwix scegli il comando per aprire un file locale e seleziona direttamente il `.zim`. Se leggi da un disco esterno, lascialo collegato. Se sposti il file, riaprilo dalla nuova posizione.
- **Android.** Usa il selettore di file di Kiwix per aprire lo ZIM trasferito. La versione di Google Play può chiederti di spostarlo in una cartella gestita dall’app. Attendi la fine dello spostamento e apri il titolo dalla biblioteca locale. [Accesso ai file in Kiwix per Android](https://github.com/kiwix/kiwix-android/blob/main/README.md)
- **iPhone o iPad.** Nell’app File salva lo ZIM completo in *Su iPhone* o *Su iPad*. Tocca il file per aprirlo con Kiwix. Se si trova in iCloud Drive, scaricane una copia locale prima di scollegarti. [Note di rilascio di Kiwix per Apple](https://github.com/kiwix/kiwix-apple/blob/main/CHANGELOG.md)

## Verificare il file

Per controllare un download manuale o un file trasferito, recupera il **checksum SHA-256** nei dettagli di download della biblioteca di Kiwix. Puoi anche copiare dall’indice ufficiale di Wikipedia l’URL esatto del file e aggiungere `.sha256` dopo `.zim`. Annota il valore pubblicato insieme al nome completo del file, data inclusa. [Istruzioni di Kiwix sul checksum](https://hub.kiwix.org/weblog/2026/03/question-time-q1-2026/)

![Schema illustrativo. Confronta il valore SHA-256 pubblicato da Kiwix con quello calcolato sul tuo ZIM.](../../../assets/diagrams/wikipedia/checksum.svg)

*Schema illustrativo del confronto per una singola edizione datata.*

Sul computer apri un terminale nella cartella che contiene lo ZIM. Esegui il comando per il tuo sistema, sostituendo `archive.zim` con il nome effettivo del file. Se sul telefono è l’app a gestire i download, puoi fare questa verifica sulla copia che intendi conservare o trasferire dal computer.

| Sistema | Comando |
| --- | --- |
| Windows PowerShell | `(Get-FileHash -Algorithm SHA256 -LiteralPath '.\archive.zim').Hash` |
| macOS | `shasum -a 256 './archive.zim'` |
| Linux | `sha256sum './archive.zim'` |

Confronta tutti i 64 caratteri esadecimali. Maiuscole e minuscole sono equivalenti. Se i valori coincidono, il contenuto del file corrisponde a quello per cui Kiwix ha pubblicato il checksum. Se differiscono, controlla prima edizione e data. Completa il download o ripeti il trasferimento da una copia verificata, poi ricalcola il valore. Se manca il checksum ufficiale, annota il tuo come **riferimento locale**. Potrai rilevare alterazioni successive, ma l’integrità del download iniziale resta da accertare.

## Fare una prova offline

1. Chiudi Kiwix. Disattiva Wi-Fi e dati mobili e, se presente, scollega il cavo di rete.
2. Riapri Kiwix e scegli l’edizione scaricata dalla biblioteca locale. Cerca una voce che **non hai mai aperto**, nella lingua dell’archivio. Aprila e segui un collegamento a un’altra voce della raccolta.
3. Con `maxi`, cerca una voce illustrata e apri un’immagine inclusa. Con `nopic`, verifica di poter leggere oltre l’introduzione. Se conti di usare l’archivio durante un’interruzione della rete, ripeti la prova dopo aver riavviato il dispositivo.

Se un titolo scompare, controlla che il file sia ancora sul dispositivo o che il disco esterno sia collegato. Se un link non si apre, cerca il titolo di destinazione nello stesso archivio. Una raccolta tematica può escludere quella voce e una nota bibliografica può rimandare a un sito esterno. Le voci archiviate sono consultabili offline. Per modificare Wikipedia, leggere gli aggiornamenti recenti o usare alcune funzioni interattive serve il sito.

## Backup e aggiornamenti

Conserva su un disco separato una seconda copia dello ZIM con la data nel nome e il relativo checksum. Se disponibile, salva anche un pacchetto del lettore compatibile con il dispositivo e le eventuali dipendenze, soprattutto su Linux. Per verificare il ripristino, apri in Kiwix **il file di backup** dal secondo disco. Se il disco originale è rimovibile, scollegalo prima della prova. Confronta il suo checksum con quello conservato.

Su Android puoi reinstallare il lettore da un APK ufficiale conservato in precedenza, se il dispositivo è compatibile e consente l’installazione locale. Su iPhone e iPad tieni Kiwix installato. Se il sistema rimuove l’app per liberare spazio, può conservarne i dati, ma per riaprirla dovrai scaricarla di nuovo. Se conti sul lettore offline, disattiva la rimozione automatica delle app inutilizzate. Il solo backup dello ZIM non permette di reinstallare Kiwix dopo l’eliminazione dell’app o il ripristino del dispositivo. [Guida Apple allo spazio di archiviazione](https://support.apple.com/guide/iphone/iph47c931112/ios)

Quando ti servono voci più aggiornate, scarica per intero lo ZIM con la nuova data. Prevedi spazio per entrambe le edizioni. Verifica il nuovo file e ripeti la prova offline prima di eliminare la vecchia copia. Se ridistribuisci materiale tratto dall’archivio, conserva le attribuzioni richieste e verifica la licenza delle singole immagini e degli altri file multimediali. [Catalogo Kiwix e aggiornamenti](https://get.kiwix.org/en/solutions/catalog/) · [Condizioni d’uso di Wikimedia](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use)

*Fonti consultate il 1° dicembre 2026. Per le caratteristiche delle edizioni si veda anche la [documentazione dello strumento openZIM usato per archiviare Wikipedia](https://github.com/openzim/mwoffliner). La prova offline descritta nella guida è a cura di chi prepara il dispositivo.*
