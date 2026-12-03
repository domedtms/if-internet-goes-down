# Conservare un’opera insieme alla sua scheda di catalogo

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/digital-archives/digital-heritage-preservation.md)

Su un disco ritrovato dopo anni, il nome `1958.39_print.jpg` dice poco. Quel numero collega l’immagine a *The Red Kerchief* di Claude Monet, conservato al Cleveland Museum of Art. Se mantieni il collegamento, chi aprirà il file potrà identificare il dipinto, citare la collezione e capire se la riproduzione è adatta al proprio lavoro.

## Scegliere la riproduzione in base al dettaglio

Apri la scheda del museo. Controlla titolo, autore, datazione **1868–73 circa**, numero d’inventario **1958.39** e provenienza indicata nella riga dei crediti, **Bequest of Leonard C. Hanna Jr.** Nei dati pubblici di quest’opera il campo `share_license_status` riporta `CC0`. Sotto `images` trovi un JPEG per il web (723 × 900), un JPEG per la stampa (2732 × 3400) e un TIFF a piena risoluzione (11652 × 14500). Per una scheda di studio da ingrandire scegli il **JPEG per la stampa**. Il TIFF occupa molto più spazio. Basta scaricare la versione adatta all’uso previsto. [Scheda del museo](https://www.clevelandart.org/art/135382) · [Metadati e formati dell’opera](https://openaccess-api.clevelandart.org/api/artworks/135382) · [JPEG per la stampa](https://openaccess-cdn.clevelandart.org/1958.39/1958.39_print.jpg)

Il museo rilascia in CC0 le immagini così contrassegnate. Il catalogo descrive anche opere prive di una riproduzione aperta. Per ogni oggetto controlla **sia i diritti sia la disponibilità del file**. Conserva il credito museale anche dove l’attribuzione è facoltativa. Se trovi solo una scheda o un visualizzatore consultabile in sede, conserva il riferimento bibliografico e annota quale materiale manca. [Politica di accesso aperto del museo](https://www.clevelandart.org/open-access)

## Affiancare all’immagine i dati che la identificano

Crea una cartella `CMA-1958.39` e mantieni il nome originale del JPEG. In una nota di testo UTF-8 raccogli identificativi e credito, museo, titolo dell’opera, URL della scheda e del file pubblico, formato, dimensioni in pixel, data del prelievo e dichiarazione sui diritti con la relativa fonte. Se ritagli l’immagine o ne correggi i colori, descrivi l’intervento e conserva il file originale. Scarica una volta la riproduzione offerta dal museo, controlla le dimensioni del file locale in pixel e ingrandisci l’indumento rosso dietro il vetro.

In Terminale su macOS, **dentro quella cartella**, esegui la prima riga una sola volta, dopo aver controllato l’originale. Copia l’intera cartella su un disco indipendente. Esegui la seconda riga dalla cartella copiata. Conserva il primo elenco di impronte insieme alla nota datata.

```sh
shasum -a 256 1958.39_print.jpg > SHA256SUMS.txt
shasum -a 256 -c SHA256SUMS.txt
```

L’esito atteso è `1958.39_print.jpg: OK`. Se il controllo fallisce, confronta il file con una copia integra prima di sostituirlo. Un’impronta uguale conferma che i byte coincidono con quelli presi come riferimento. Per risalire alla provenienza serve la scheda. L’impronta, da sola, non dimostra l’autore, i diritti o la correttezza del primo download.

## Conservare un’edizione leggibile di un libro

Per una pubblicazione conta anche **l’edizione**. Su Standard Ebooks cerca *Alice’s Adventures in Wonderland* di Lewis Carroll con le illustrazioni di John Tenniel. Leggi la nota territoriale di quell’edizione. Secondo l’editore il libro è libero da restrizioni di copyright negli Stati Uniti. A chi si trova altrove chiede di verificare la situazione nel proprio Paese prima del download o dell’uso. Conserva colophon e avvisi inclusi nell’edizione. Le condizioni del museo riguardano il materiale del museo. [Edizione Standard Ebooks e formati disponibili](https://standardebooks.org/ebooks/lewis-carroll/alices-adventures-in-wonderland/john-tenniel)

Scegli **Compatible epub** per un normale lettore EPUB. Attendi che il browser completi il download. Salvando la pagina che annuncia l’avvio dello scaricamento otterresti un documento XHTML, anche se il suo indirizzo finisce in `.epub`. In una seconda cartella annota lingua, autore, illustratore, editore, URL dell’edizione, nome del file, data, diritti e impronta SHA-256 del libro. Scollega la rete, apri il volume dal backup, raggiungi il primo capitolo dall’indice e cerca un’illustrazione di Tenniel. Annota il lettore usato e l’esito, come hai fatto per il dipinto. [Recuperare un libro e il suo lettore](../knowledge/offline-library.md)

*Verifica del 2 dicembre 2026. Sono stati controllati i metadati della scheda museale e le intestazioni della risposta JPEG. La pagina di download dell’editore ha portato a una risposta EPUB. I comandi per le impronte sono stati provati su dati sintetici. L’apertura delle due opere dal backup resta la prova da fare sul proprio dispositivo.*
