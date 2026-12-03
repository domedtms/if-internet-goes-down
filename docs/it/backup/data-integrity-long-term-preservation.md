# Verificare una distinta dopo il trasferimento

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/backup/data-integrity-long-term-preservation.md)

Sul nuovo disco c’è un file chiamato `parts-check.txt`. Si apre e le misure sembrano plausibili. Quale revisione è arrivata? Confronta i byte con il riferimento preparato quando è stato approvato il disegno da 32 mm. Tieni quel riferimento fuori dalla cartella da verificare.

## Creare il riferimento quando conosci l’origine dei dati

Usa file regolari su Linux con GNU `find` e GNU `sha256sum`. Inizia da una directory di lavoro privata e nuova.

```sh
audit=$(mktemp -d /tmp/shelf-audit.XXXXXXXX)
```

Per svolgere la prova in autonomia, ricrea i due file approvati.

```sh
data="$audit/accepted"
mkdir "$data" &&
printf '%s\n' 'Bracket: 32 mm' > "$data/parts-check.txt" &&
printf '%s\n' 'Shelf A' > "$data/bench note.txt"
```

Se nella stessa shell hai già [ripristinato lo snapshot precedente](encrypted-incremental-backups.md), puoi saltare la creazione dei due file. Imposta `data="$out/workshop"` e verifica i file recuperati con `(cd "$data" && sha256sum -c "$lab/reference/v1.sha256")` usando il riferimento conservato al momento del backup. In entrambi i casi prosegui con i file approvati.

```sh
manifest="$audit/workshop-v1.sha256"
(cd "$data" && find . -type f -exec sha256sum -- {} +) > "$manifest" &&
(cd "$data" && sha256sum -c "$manifest")
```

Lavora a file chiusi e senza modifiche in corso. `find .` parte dalla stessa radice logica sui due dischi. Ogni voce comincia con `./`, quindi puoi spostare l’intera raccolta e continuare a usare il riferimento. Con `-exec … {} +` i nomi arrivano al comando senza essere spezzati sugli spazi. Sono inclusi anche i file regolari nascosti. Il manifest resta **fuori** dalla directory dei dati. Verifica che il comando sia terminato con successo e che entrambe le voci previste diano `OK`. Se la lettura fallisce, scarta il manifest parziale e controlla la sorgente prima di riprovare. [Manuale SHA-256 di Debian trixie](https://manpages.debian.org/trixie/coreutils/sha256sum.1.en.html) · [GNU find per trixie](https://manpages.debian.org/trixie/findutils/find.1.en.html)

Conserva una copia datata del manifest approvato in un luogo indipendente, con accesso in scrittura controllato. Nella prova è comodo averlo nella directory vicina. Sullo stesso disco potrebbe andare perso o essere alterato insieme ai dati. Un hash SHA-256 coincidente indica che i byte corrispondono al riferimento. Chi può sostituire sia il riferimento sia i dati può far superare la verifica anche a un file alterato. Per un file pubblicato autentica il manifest firmato dall’editore o conferma l’hash tramite un canale fidato. Per i file del laboratorio annota chi ha approvato la revisione e in quale data.

## Osservare cosa rileva il controllo

Usa una destinazione nuova nella directory della prova. Dopo il primo controllo introduci due difetti **solo su questa copia sacrificabile**. Esegui i blocchi uno alla volta.

```sh
cp -R "$data" "$audit/trial" &&
(cd "$audit/trial" && sha256sum -c "$manifest")
```

```sh
printf '%s\n' 'extra line' >> "$audit/trial/parts-check.txt" &&
mv "$audit/trial/bench note.txt" "$audit/withheld-note.txt" &&
(cd "$audit/trial" && sha256sum -c "$manifest")
```

Il primo controllo deve confermare entrambe le corrispondenze. Il secondo deve terminare con errore, indicando un hash diverso per la distinta modificata e il file `./bench note.txt` assente o illeggibile. Se falliscono **tutte** le voci, potresti essere partito dalla directory superiore. Controlla la radice e il punto di mount prima di attribuire il problema al disco. L’opzione `-c` non segnala file aggiunti. Se contano anche le aggiunte inattese, confronta separatamente l’inventario. Il manifest copre il contenuto dei file regolari. Per ricostruire un servizio documenta a parte directory vuote, link simbolici, proprietari, permessi e attributi estesi.

![Entrambe le letture usano lo stesso riferimento SHA-256 approvato. Alla prima verifica i due file corrispondono. Alla seconda la distinta è diversa e manca il promemoria.](../../../assets/diagrams/backup/manifest-check.svg)

Per recuperare i dati lascia intatta la cartella sospetta. Nella prova la sorgente approvata fa le veci di una copia indipendente integra. In un recupero reale preleva la stessa revisione dall’altro supporto o da uno snapshot verificato e usa il manifest custodito separatamente.

```sh
mkdir "$audit/recovered" &&
cp "$data/parts-check.txt" "$data/bench note.txt" "$audit/recovered/" &&
(cd "$audit/recovered" && sha256sum -c "$manifest")
```

Verifica entrambe le corrispondenze e apri la distinta recuperata. Controlla che l’ordine indichi **32 mm**. L’hash rileva i byte cambiati. È la copia indipendente a fornire quelli necessari per il recupero. Usa un filesystem Linux che possa rappresentare i nomi originali. Nel manifest GNU alcuni caratteri insoliti, tra cui ritorni a capo e barre inverse, sono codificati con sequenze di escape. Tieni nel kit lo stesso strumento. Su macOS `shasum` e in PowerShell `Get-FileHash` permettono di verificare un singolo file dal nome semplice confrontando l’hash. I formati di output e le regole dei filesystem per i nomi differiscono. Due nomi distinti solo per maiuscole possono collidere e un trasferimento in modalità testo può cambiare i fine riga. Copia i byte originali.

## Cambiare supporto conservando l’ultima copia leggibile

Fissa la prossima verifica considerando frequenza delle modifiche, durata di una lettura completa e difficoltà di sostituzione. Controlla il supporto anche dopo un trasporto, errori di lettura o un cambio di lettore. Registra identificativo del supporto, revisione dei dati, manifest, data ed eventuali errori. Se il connettore sta diventando difficile da reperire, migra mentre hai ancora un lettore funzionante. Nessuna scadenza fissa garantisce la leggibilità del disco. [Digital Preservation Coalition sulla verifica d’integrità](https://www.dpconline.org/handbook/technical-solutions-and-tools/fixity-and-checksums)

Leggi la copia fidata e trasferiscila in una destinazione **nuova e vuota**. Espelli il supporto, rimontalo e verifica i dati dalla loro radice con il riferimento indipendente. Controlla i nomi previsti e apri un file rappresentativo con il lettore conservato nel kit. Per un’esportazione o una raccolta culturale tieni accanto all’opera la [scheda di catalogo con i diritti d’uso](../digital-archives/digital-heritage-preservation.md). Annota identificativo ed esito del nuovo supporto. Tieni la copia precedente finché il nuovo disco supera la prova e disponi di un’altra copia indipendente. Se la lettura fallisce, interrompi le scritture sul disco sospetto e riparti dall’altra copia. Nella prova successiva userai questi riscontri per [rimettere in servizio il server](disaster-recovery.md).

*Prova con file sintetici eseguita su macOS il 3 dicembre 2026. Comandi Linux verificati anche sui manuali di trixie.*
