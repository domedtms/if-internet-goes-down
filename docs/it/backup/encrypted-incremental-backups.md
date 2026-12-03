# Recuperare la distinta precedente con restic

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/backup/encrypted-incremental-backups.md)

Una staffa è passata da 32 a 36 mm. Lascia aperto il disegno di oggi e recupera la distinta usata per l’ordine di ieri. Per la prova bastano due file di testo inventati, due snapshot, un disco rimovibile e una directory nuova in cui ripristinare i dati su Debian amd64. Lavora in una directory locale privata, fuori da condivisioni e cartelle sincronizzate. Usa la stessa shell dall’inizio alla fine e fermati se un risultato è inatteso.

## Mettere nel kit offline un eseguibile verificato

Su un computer Linux amd64 fidato, apri la release **0.20.0**. Salva in una directory nuova `restic_0.20.0_linux_amd64.bz2`, `SHA256SUMS`, `SHA256SUMS.asc` e la chiave pubblica del progetto con il nome `gpg-key-alex.asc`. Apri la shell in quella directory. Conserva con l’eseguibile il manuale corrispondente e l’avviso di licenza BSD 2-Clause. L’hash del manifest ufficiale si riferisce al file **compresso**. [File della release](https://github.com/restic/restic/releases/tag/v0.20.0) · [Istruzioni di verifica](https://github.com/restic/restic/blob/v0.20.0/doc/020_installation.rst) · [Chiave pubblica](https://restic.net/gpg-key-alex.asc) · [Licenza](https://github.com/restic/restic/blob/v0.20.0/LICENSE)

```sh
archive=restic_0.20.0_linux_amd64.bz2
gpg --show-keys --with-fingerprint gpg-key-alex.asc
gpg --dearmor --output release-key.gpg gpg-key-alex.asc
gpgv --keyring "$PWD/release-key.gpg" SHA256SUMS.asc SHA256SUMS
```

Confronta l’impronta completa della chiave firmataria con quella delle istruzioni per questa versione, **CF8F 18F2 8445 7597 3F79 D4E1 91A6 868B D3F7 A907**. Il file scaricato contiene anche una vecchia chiave revocata. Prosegui solo con una firma valida prodotta dalla chiave indicata. Il comando seguente seleziona la voce esatta dell’archivio nell’elenco firmato. L’estrazione parte solo se il checksum coincide.

```sh
awk -v file="$archive" '$2 == file' SHA256SUMS > selected.sha256 &&
sha256sum --strict -c selected.sha256 &&
bzip2 -dc "$archive" > restic &&
chmod 0755 restic && ./restic version &&
sha256sum restic > restic.sha256 &&
tool="$PWD/restic"
```

L’output deve contenere `restic 0.20.0` e `linux/amd64`. Tieni sia l’archivio sia l’eseguibile pronto all’uso. Conserva separatamente un hash fidato dell’eseguibile estratto e ricontrollalo sul computer di recupero prima di avviarlo. Se il kit è montato con l’esecuzione disabilitata, copia l’eseguibile verificato in una directory privata che ne consenta l’avvio e assegna a `tool` il suo percorso assoluto. Se nella base di ripristino mancano gli strumenti di verifica, conserva anche quelli con le relative dipendenze.

## Salvare la prima revisione

Spostati in una directory di lavoro vuota e scrivibile sul **disco sorgente**. Questi comandi creano una cartella privata per la prova e un manifest di due voci esterno all’albero dei dati. Mettine da parte una copia indipendente prima di modificare la distinta.

```sh
umask 077
lab=$(mktemp -d "$PWD/shelf-drill.XXXXXXXX") &&
mkdir "$lab/workshop" "$lab/reference" &&
cd "$lab" &&
printf '%s\n' 'Bracket: 32 mm' > workshop/parts-check.txt &&
printf '%s\n' 'Shelf A' > 'workshop/bench note.txt' &&
(cd workshop && sha256sum -- parts-check.txt 'bench note.txt') > reference/v1.sha256
```

Usa un volume di backup Linux già montato e scrivibile dal tuo account. Sostituisci il punto di mount con quello effettivo, confronta il dispositivo con l’etichetta o l’UUID annotato (`lsblk -f`) e verifica che sia distinto dal disco sorgente. Se il controllo del mount fallisce, fermati. La directory può esistere anche dopo aver rimosso il disco.

```sh
disk=/media/backup-a
mountpoint "$disk" && findmnt --mountpoint "$disk" &&
df -h "$disk"
```

```sh
repo="$disk/shelf-restic-drill"
mountpoint -q "$disk" && mkdir -m 0700 "$repo" && "$tool" -r "$repo" init
```

Il semplice `mkdir` interrompe la sequenza se la directory del repository esiste già. Quando torni sullo **stesso** repository, ricontrolla il dispositivo e salta l’inizializzazione. Inserisci una password univoca solo quando restic la chiede. Custodiscine una copia recuperabile separatamente dal disco e dal computer. Conserva il repository completo, inclusi i file in `keys/`. Per accedere serve almeno un file di chiave integro con la password corrispondente. Se perdi tutte le coppie utilizzabili, i dati diventano irrecuperabili. [Repository locali](https://github.com/restic/restic/blob/v0.20.0/doc/030_preparing_a_new_repo.rst) · [Chiavi del repository](https://github.com/restic/restic/blob/v0.20.0/doc/070_encryption.rst)

Dalla directory della prova passa a restic il nome **relativo** della cartella. In questo modo nel ripristino ritroverai `workshop/`. Annota l’ID del primo snapshot dopo aver verificato che il comando sia terminato con successo. File illeggibili o una copia parziale richiedono un nuovo tentativo.

```sh
"$tool" -r "$repo" backup workshop
```

## Cambiare un file e rileggere il repository

```sh
printf '%s\n' 'Bracket: 36 mm' > workshop/parts-check.txt &&
"$tool" -r "$repo" backup workshop &&
"$tool" -r "$repo" snapshots
```

Annota il secondo ID. Ogni snapshot descrive l’intero contenuto a quella data. Restic può riutilizzare i blocchi di dati già presenti, compresi quelli del promemoria rimasto identico. Entrambe le revisioni possono quindi dipendere dagli stessi blocchi. Due snapshot sullo stesso disco si perdono insieme se il disco si guasta. La cifratura protegge il contenuto memorizzato. Chi ha accesso in scrittura può comunque cancellarlo. I file sul disco sorgente e su quello di ripristino restano in chiaro se quei volumi non sono cifrati. [Percorsi e rilevamento delle modifiche](https://github.com/restic/restic/blob/v0.20.0/doc/040_backup.rst)

```sh
"$tool" -r "$repo" check && "$tool" -r "$repo" check --read-data
```

Il primo controllo esamina struttura e riferimenti del repository. Il secondo legge e verifica tutti i file che contengono i blocchi, chiamati *pack*. Per questo esempio usa la lettura completa. Per un archivio grande, riserva il tempo necessario oppure suddividi la lettura in parti numerate, da `--read-data-subset=1/4` a `4/4`, registrando ogni passaggio. La copertura vale per i pack presenti al momento del controllo. Una sola percentuale casuale lascia parte del contenuto senza verifica. Se emerge un errore, conserva i risultati e prova l’altro repository indipendente. [Modalità di verifica](https://github.com/restic/restic/blob/v0.20.0/doc/045_working_with_repos.rst)

## Leggere la misura di ieri accanto a quella di oggi

Dopo `read`, sulla riga vuota, incolla l’**ID del primo snapshot** e premi Invio. Nell’elenco cerca entrambi i file sotto `/workshop` prima di continuare. Per questa parte usa la password recuperata dal luogo in cui l’hai custodita.

```sh
read -r first && "$tool" -r "$repo" ls "$first"
```

```sh
out=$(mktemp -d "$lab/restore.XXXXXXXX") &&
"$tool" -r "$repo" restore "$first" --target "$out" &&
(cd "$out/workshop" && sha256sum -c "$lab/reference/v1.sha256") &&
cat "$out/workshop/parts-check.txt" "$lab/workshop/parts-check.txt"
```

Entrambe le voci del manifest devono dare `OK`. Nelle ultime due righe devi leggere prima **32 mm**, poi **36 mm**. Registra ID, tempo impiegato ed esito. Quando il disco ha terminato le operazioni, espellilo e scollegalo. Per provare B, riparti dal file da 32 mm, salva entrambe le revisioni nel repository di B e ripristina usando il suo primo ID. Conserva uno storico abbastanza lungo da coprire il tempo che impieghi ad accorgerti di una modifica sbagliata. [Ripristino da snapshot](https://github.com/restic/restic/blob/v0.20.0/doc/050_restore.rst) · [Controllare una copia trasferita o danneggiata](data-integrity-long-term-preservation.md)

*Firma del manifest della release verificata il 2 dicembre 2026. Comandi riscontrati sul manuale 0.20.0. Creazione del repository e ripristino sono prove da eseguire sul proprio kit.*
