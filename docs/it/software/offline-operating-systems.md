# Preparare una chiavetta Ubuntu da avviare senza internet

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/software/offline-operating-systems.md)

Se il portatile smette di avviarsi, è tardi per scoprire che la chiavetta di recupero è per un altro processore. Preparala su un PC Ubuntu funzionante e provala **sul computer che vuoi recuperare**, finché il suo disco si avvia ancora. Dalla sessione live puoi già controllare tastiera, schermo e controller del disco. L’installazione su disco è una scelta successiva.

## Scegliere l’immagine per questo PC

L’esempio usa **Ubuntu Desktop 24.04.5.1 LTS, amd64** su un PC Intel o AMD a 64 bit con UEFI. Se il PC di destinazione usa Linux, `uname -m` deve restituire `x86_64`. Per ARM64, compresi i Mac con chip Apple, serve un percorso di avvio diverso. Annota modello, modalità di avvio e stato di Secure Boot. Usa il menu di avvio temporaneo del produttore e mantieni le impostazioni del firmware. Su un PC con solo BIOS legacy serve una prova dedicata. [File ufficiali di Ubuntu](https://releases.ubuntu.com/24.04/)

Finché hai rete, salva `ubuntu-24.04.5.1-desktop-amd64.iso`, `SHA256SUMS` e `SHA256SUMS.gpg` dalla stessa release in una cartella nuova e vuota. La ISO desktop completa contiene i file per l’installazione di base. Prepara una chiavetta sacrificabile da almeno 16 GB, l’alimentatore, un backup separato già verificato e, per la prova d’installazione, un disco di scorta con almeno 25 GB disponibili. Conserva le chiavi di recupero dei dischi cifrati in un luogo accessibile anche a PC spento. [Guida all’installazione](https://ubuntu.com/desktop/docs/en/latest/tutorial/install-ubuntu-desktop/)

## Autenticare l’elenco, poi controllare la ISO

Sul PC Ubuntu di preparazione servono GnuPG, GNU coreutils e il portachiavi fornito dalla distribuzione, su un sistema di cui ti fidi. Dalla cartella dei download esporta la sola chiave di firma delle immagini, identificata dall’impronta completa pubblicata da Ubuntu. La fiducia iniziale deriva dal portachiavi già presente sul sistema. [Verifica delle immagini e impronte ufficiali](https://documentation.ubuntu.com/security/software-integrity/image-verification/)

```sh
key=843938DF228D22F7B3742BC0D94AA3F0EFE21092
gpg --batch --no-default-keyring \
  --keyring /usr/share/keyrings/ubuntu-archive-keyring.gpg \
  --export "$key" > ubuntu-image.gpg &&
  test -s ubuntu-image.gpg &&
  gpgv --keyring ./ubuntu-image.gpg SHA256SUMS.gpg SHA256SUMS
```

Prosegui solo se la firma è valida e appartiene alla chiave attesa. Nella cartella deve esserci una sola immagine fra quelle elencate, la ISO scelta. Esegui il controllo e cerca il **nome esatto del file** seguito da `OK`. Se manca la chiave o il nome del file, oppure firma o checksum non coincidono, fermati. Verifica la provenienza e recupera una copia integra prima di scrivere sulla chiavetta.

```sh
sha256sum --check --ignore-missing SHA256SUMS
```

## Scrivere sulla chiavetta giusta

**La scrittura cancella tutto il dispositivo selezionato.** Metti al sicuro i file della chiavetta, scollega i dischi di backup, apri **Dischi** di GNOME e osserva le unità presenti. Inserisci soltanto la chiavetta scelta. Seleziona l’*unità* appena comparsa e confronta modello e capacità con il dispositivo che hai in mano. In caso di dubbio espellila e verifica quale voce scompare.

Chiudi le finestre aperte sulla chiavetta. Dal menu dell’unità scegli **Ripristina immagine disco…**, seleziona la ISO verificata e ricontrolla modello e capacità della destinazione nella conferma. Avvia la scrittura solo se entrambi corrispondono. Attendi la fine, espelli la chiavetta e scrivici sopra versione e architettura. Su un altro disco conserva la ISO originale, i due file di verifica, la chiave pubblica esportata e l’impronta di riferimento. [Procedura illustrata per Dischi](https://documentation.ubuntu.com/desktop/en/latest/how-to/create-a-bootable-usb-stick/)

## Provare l’avvio prima che serva installare

1. Scollega Ethernet, Wi-Fi e tethering. Dal menu temporaneo scegli la voce UEFI della chiavetta. Alla schermata della rete prosegui senza internet e scegli **Prova Ubuntu**. Apri un terminale, prova tastiera e schermo ed esegui `lsblk -o NAME,SIZE,MODEL,TYPE` per identificare il disco interno senza scriverci. Spegni, rimuovi la chiavetta e riavvia il sistema originale. I file creati nella normale sessione live possono andare persi allo spegnimento.

2. Se ti serve anche l’installazione offline, ripeti la prova su un **PC di scorta con un disco che puoi cancellare**. Scollega tutti gli altri dischi scrivibili che puoi rimuovere, compresi i backup. Scegli l’installazione interattiva predefinita e salta aggiornamenti online e download di terze parti. **Cancella disco elimina partizioni e dati del disco scelto.** Confronta modello e capacità nel riepilogo finale con quelli del disco di scorta. Se il disco manca o non è identificabile, annulla. Completa l’installazione solo sulla destinazione verificata, rimuovi la chiavetta quando richiesto e accedi dopo il riavvio a rete scollegata.

3. Annota quali periferiche funzionano nel sistema installato. Se dischi, grafica o Wi-Fi richiedono firmware aggiuntivo, conserva i pacchetti esatti del produttore o della distribuzione, le dipendenze, la versione del kernel supportata e le istruzioni. Tieni anche il supporto di ripristino del sistema originale. Prova i driver sul PC di scorta prima di farci affidamento. Conserva gli avvisi di copyright dei pacchetti e verifica le condizioni del produttore prima di condividere driver o supporti modificati. [Condizioni di distribuzione di Canonical](https://canonical.com/legal/intellectual-property-policy) · [Ripristinare gli strumenti di sviluppo](offline-development-environment.md)

*Verifica del 1° dicembre 2026. La firma separata del manifesto di release è stata verificata con la chiave pubblica delle immagini. Scrittura USB, avvio fisico e installazione offline restano prove da eseguire sul proprio hardware.*
