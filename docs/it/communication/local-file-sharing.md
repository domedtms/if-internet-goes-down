# Passare un file quando il router ha perso la connessione a Internet

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/communication/local-file-sharing.md)

In laboratorio ci sono due Mac, un router Wi-Fi acceso e un elenco degli scaffali appena aggiornato. Internet è fuori uso. Sul secondo Mac serve una copia leggibile di `shelf-list.txt`, identica all'originale byte per byte. Per usare LocalSend basta che i due computer si raggiungano sulla rete locale (LAN). Il collegamento del router verso Internet (WAN) può restare scollegato.

![Schema illustrativo. I computer A e B si scambiano il file attraverso il punto di accesso Wi-Fi locale. Il ramo separato verso la WAN è interrotto.](../../../assets/diagrams/communication/lan-without-wan.svg)

*La linea continua indica il percorso del file. Se anche il punto di accesso rimanesse senza corrente, si interromperebbe quel percorso.*

## Preparare chi invia e chi riceve

Finché hai Internet, procurati l'app nativa per ciascun dispositivo dalla pagina di LocalSend. Sono disponibili versioni per Windows, macOS, Linux, Android e iOS. Scegli il pacchetto adatto al sistema e al processore. Apri entrambe le app e, quando richiesto, consenti l'accesso alla rete locale. Sul dispositivo di arrivo scegli una cartella scrivibile con spazio sufficiente, lascia attiva la cifratura e richiedi la conferma per ricevere file. Per la prova disattiva l'accettazione automatica anche per i preferiti. Chiedi a chi riceve di leggerti il nome del dispositivo visualizzato nell'app. [Download ufficiali](https://localsend.org/download) · [Documentazione del progetto](https://github.com/localsend/localsend) · [Modifiche alle impostazioni di ricezione](https://localsend.org/changelog)

## Trasferire una copia a Internet scollegato

1. Su A salva l'elenco come piccolo file di testo. Inserisci una voce riconoscibile, per esempio **Vassoio 4 — rondelle**, e conserva l'originale. Sul tuo router scollega l'accesso a Internet lasciando attivi il Wi-Fi e l'assegnazione degli indirizzi locali. Verifica che i Mac restino sulla LAN. Puoi anche collegarli a un tuo hotspot protetto da password, purché funzioni a dati mobili spenti e consenta ai dispositivi collegati di comunicare tra loro.
2. Apri LocalSend su B e tienilo in primo piano. Nella sezione di invio di A seleziona il file, poi B tra i dispositivi vicini. Confronta il nome con quello che vede chi ha davanti B. Su B controlla mittente e file prima di accettare. Se la copia arriva senza la conferma prevista, ricontrolla le impostazioni di accettazione automatica prima di passare a un documento riservato. [Come funziona LocalSend](https://localsend.org/)
3. Su B apri il file ricevuto e leggi ad alta voce la voce scelta per la prova. Se nella cartella di arrivo c'è già un file con lo stesso nome, ricevi in una cartella vuota per verificare la copia giusta.
4. Su ciascun Mac apri il Terminale nella cartella che contiene la rispettiva copia ed esegui il comando qui sotto. Confronta tutti i 64 caratteri esadecimali che precedono il nome del file, di persona o tramite un canale indipendente e fidato. Due impronte SHA-256 uguali confermano che i contenuti coincidono. L'identità dell'autore dell'originale richiede una verifica a parte. Se le impronte differiscono, conserva l'originale su A, metti da parte la copia su B e ripeti in una cartella nuova.

```sh
shasum -a 256 shelf-list.txt
```

## Se il destinatario non compare

Controlla che entrambe le app siano aperte e i Mac ancora sulla stessa rete locale. Una rete ospiti può assegnare un indirizzo a entrambi e impedire loro di comunicare. Spostati su una LAN fidata o su un tuo hotspot che permetta lo scambio tra dispositivi. Sulle reti frequentate da altre persone lascia attivo l'isolamento degli ospiti.

Di norma LocalSend scopre i dispositivi via multicast UDP. Le app concordano poi il trasferimento e usano una connessione separata per il file. Se il nome compare ma il trasferimento fallisce, controlla la richiesta di conferma su B, lo spazio libero e il firewall. Con le impostazioni predefinite, consenti all'app il traffico TCP e UDP in ingresso sulla porta **53317**, limitando il permesso alla LAN fidata. Lascia attivo il firewall. Se le regole della rete impediscono lo scambio diretto, usa un supporto rimovibile autorizzato e ripeti il confronto delle impronte. [Firewall e isolamento dei dispositivi](https://github.com/localsend/localsend) · [Protocollo di scoperta e trasferimento](https://github.com/localsend/protocol)

## Ripartire da un dispositivo vuoto

Conserva una copia separata dell'elenco e, se disponibile, il pacchetto ufficiale per quel sistema desktop con le eventuali dipendenze. Proteggi i supporti che contengono file riservati. La pagina dello store, la cronologia dei trasferimenti o l'app installata su un altro telefono non bastano per ripristinare un dispositivo vuoto. Su mobile possono servire lo store online, verifiche della firma o permessi di installazione. Considera pronto un dispositivo di scorta solo dopo aver installato e avviato l'app offline, ricevuto un nuovo file e verificato l'impronta. Per un breve messaggio puoi anche usare [Briar tra due telefoni vicini](offline-messaging.md).

*Fonti verificate il 2 dicembre 2026. Il comando per l'impronta è stato provato su file sintetici locali. Il trasferimento fra due Mac e la prova con hotspot sono esercizi per il lettore.*
