# Salvare una pagina web e ritrovarla leggibile offline

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/digital-archives/offline-web-archiving.md)

Immagina il catalogo pubblico di un laboratorio. Nell’elenco degli scaffali compare **Drawer 4**. La scheda collegata mostra una cerniera di ottone con la dicitura **Tray B**. Per riconoscere il pezzo ti bastano foto e dicitura. Per ritrovarlo partendo dall’elenco devi conservare anche la pagina di partenza e il collegamento. Puoi ripetere questo esempio di fantasia con due pagine di un tuo sito o di un sito che hai il permesso di archiviare.

## Salvare la pagina con SingleFile

1. Con la rete attiva, apri la scheda in un profilo del browser pulito, con SingleFile disponibile e senza accedere ad alcun account. Scegli una pagina pubblica le cui condizioni consentano la copia per l’uso previsto. Rispetta le restrizioni dell’editore e la riservatezza delle persone. Fermati davanti a un accesso riservato, a un paywall o a un flusso protetto.
2. Espandi la sezione che ti interessa, scorri fino alla fotografia e aspetta che sia nitida. Premi il pulsante **SingleFile** nella barra del browser. Con il normale formato HTML selezionato, attendi il completamento del salvataggio e individua il file `.html` nei download. Dagli un nome riconoscibile, per esempio `hinge-detail.html`.
3. Accanto al file annota indirizzo pubblico, data della cattura, strumento e contenuto visibile. SingleFile incorpora risorse come immagini e fogli di stile e normalmente rimuove gli script. Un collegamento può ancora portare al sito online. Una ricerca, un video in streaming o una seconda foto caricata alla pressione di un pulsante possono risultare inutilizzabili offline. [Dimostrazione di SingleFile](https://www.getsinglefile.com/) · [FAQ di SingleFile](https://github.com/gildas-lormeau/SingleFile/blob/main/faq.md)

![Copertura illustrativa. L’HTML contiene la scheda della cerniera. Nel WACZ l’elenco conduce alla scheda. Una terza pagina rimane fuori da entrambe le copie.](../../../assets/diagrams/digital-archives/capture-coverage.svg)

*Esempio illustrativo con l’elenco (A), la scheda della cerniera (B) e una pagina mai visitata (C). Le lettere identificano le pagine, indipendentemente dal peso dei file.*

## Registrare anche il percorso

Usa **ArchiveWeb.page** quando per consultare il contenuto serve passare da una pagina all’altra o azionare un controllo che carica nuovi dati. Crea una raccolta per lo scaffale. Dall’estensione avvia la cattura sulla pagina pubblica dell’elenco, segui **Drawer 4**, apri il dettaglio che ti serve e attendi che le richieste in corso terminino. Ferma la registrazione prima di uscire dall’esempio. Nell’elenco delle raccolte usa il pulsante di download sotto **Actions** per salvare la raccolta in formato WACZ. Conserva il file fuori dal profilo del browser. [Avviare e fermare la cattura](https://archiveweb.page/en/usage/) · [Esportare una raccolta](https://archiveweb.page/en/download/)

Un WARC conserva record come le risposte HTTP acquisite. Un WACZ raccoglie i dati WARC, un indice e i metadati che servono al lettore. Ripercorrendo lo stesso collegamento, il lettore può restituire la risposta registrata. Una nuova ricerca, una pagina mai aperta o un’operazione che richiede il server potrebbero fallire. Nella registrazione possono finire indirizzi privati, campi compilati, contenuti personalizzati e dati di sessione, compresi eventuali cookie presenti negli scambi acquisiti. Se registri per errore materiale riservato, tienilo fuori dalle cartelle condivise e dal repository. Ripeti la cattura da una sessione pubblica prima di condividere qualcosa.

## Fare la prova partendo dalla copia

Chiudi le schede del sito. Usa un altro profilo che non abbia in cache le pagine originali, oppure un secondo dispositivo. Prepara **ReplayWeb.page** prima di scollegarti. Il lettore desktop apre archivi locali. La versione web predisposta per l’uso offline dipende anche dai dati conservati nel browser. Per la prova disattiva tutte le connessioni a Internet. [Opzioni per l’uso offline](https://replayweb.page/docs/user-guide/offline-use/) · [Aprire un archivio locale](https://replayweb.page/docs/user-guide/loading/)

- Apri il **file HTML locale** nel browser. Cerca *Tray B* e osserva la fotografia. Lavora a rete scollegata, soprattutto con HTML di provenienza incerta. Mantieni bloccate le risorse esterne e non inserire credenziali in una pagina salvata.
- Apri il **WACZ locale** nel lettore, scegli la cattura dell’elenco e segui *Drawer 4* al suo interno. Verifica che nella pagina di arrivo si legga *Tray B*. Aprire le due voci separatamente lascerebbe passare inosservato un collegamento rotto.
- Annota cosa sei riuscito a leggere. Se manca la foto, torna alla fonte autorizzata, attendi che l’immagine sia caricata e crea una cattura con una nuova data. Se il passaggio continua a fallire, conserva le due viste leggibili e documenta il limite. Tieni la copia funzionante finché la nuova non supera la stessa prova.

Se il sito offre il file di un’opera o di un libro, conserva anche quel file e le condizioni d’uso. [Archiviare un’opera con la sua provenienza](digital-heritage-preservation.md)

*Verifica del 2 dicembre 2026. Sono stati provati un HTML sintetico e un WACZ sintetico di due pagine in un profilo del browser nuovo. Una volta caricati il lettore web e l’indice, la rete è stata disattivata prima di aprire le pagine archiviate. Dall’elenco si è raggiunta la scheda con testo e immagine incorporata. Anche l’HTML locale ha mostrato la sua immagine, mentre il collegamento esterno è fallito offline. La cattura di un sito reale con le estensioni e l’avvio del lettore da chiuso restano prove per il lettore.*
