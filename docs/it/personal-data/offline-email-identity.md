# Recuperare un messaggio, il suo allegato e un database cifrato

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/personal-data/offline-email-identity.md)

Immagina una conferma di prenotazione. Ricordi l’oggetto del messaggio, ma il numero della sala è nel secondo paragrafo e la piantina è allegata. Trovare l’oggetto nella posta serve a poco. Leggere il numero e aprire la piantina dal backup, a rete scollegata, ti dice che cosa hai davvero conservato.

## Rendere il messaggio indipendente dalla casella

1. In Thunderbird apri **Impostazioni account → Sincronizzazione e archiviazione** per l’account IMAP. Attiva la conservazione dei messaggi sul computer e controlla le opzioni **Avanzate**. Seleziona tutte le cartelle necessarie, comprese le sottocartelle e, se serve, la posta inviata. Verifica eventuali limiti di età e dimensione. Attendi il termine della sincronizzazione. L’intestazione può arrivare molto prima del testo. IMAP propaga anche le eliminazioni. [Guida Mozilla alla sincronizzazione IMAP](https://support.mozilla.org/en-US/kb/imap-synchronization)
2. Sotto **Cartelle locali** crea una cartella con la data. Seleziona i messaggi nella cartella di origine e usa **Copia in** per copiarli nella destinazione locale lasciando gli originali al loro posto. Passa alla modalità non in linea e apri un messaggio meno recente *dalle Cartelle locali*. Leggi il secondo paragrafo e apri un allegato noto e sicuro. Una foto remota o un link a un disco condiviso possono richiedere un download autorizzato a parte. Mantieni bloccate le immagini remote.
3. Per un singolo messaggio scegli **File → Salva come → File** e conserva il `.eml` su un volume cifrato. Un EML può contenere testo e allegati incorporati. Nell’archiviazione MBOX predefinita Thunderbird raggruppa i messaggi per cartella. L’opzione Maildir usa file individuali. Il solo indice `.msf` non contiene i messaggi necessari. Per il backup del profilo mantieni il formato di archiviazione in uso. [Mozilla su MBOX e Maildir](https://support.mozilla.org/en-US/kb/maildir-thunderbird)

## Copiare il profilo e provare il ripristino

Da **≡ → Strumenti → Esporta** salva lo ZIP del profilo direttamente su uno spazio cifrato. Mozilla documenta un limite di **2 GB** per lo ZIP. Per un profilo più grande, apri la cartella del profilo dal collegamento nella schermata di esportazione, chiudi completamente Thunderbird e copia l’intera cartella in una nuova destinazione cifrata. Se nelle impostazioni hai indicato una cartella di posta esterna al profilo, copiala separatamente. Il profilo comprende rubriche e impostazioni e può contenere credenziali salvate o token. Proteggi tutto il backup come materiale riservato. [Esportazione del profilo e procedura per profili grandi](https://support.mozilla.org/en-US/kb/thunderbird-export)

Conserva una seconda copia datata su un supporto cifrato indipendente. Scollega la rete e prova **Strumenti → Importa** in un profilo Thunderbird vuoto, riservato alla prova. Scegli come origine lo ZIP o la cartella del profilo, secondo il backup che hai eseguito. Mantieni offline quel profilo. Apri il messaggio dalla cartella locale, leggi il numero della sala, apri la piantina incorporata e cerca un contatto in rubrica. Se hai salvato soltanto un EML, apri direttamente quel file e controlla testo e allegato. La prova copre quel messaggio. Struttura delle cartelle, impostazioni e rubriche richiedono controlli distinti. [Opzioni di importazione di Thunderbird](https://support.mozilla.org/en-US/kb/thunderbird-import)

## Provare l’apertura del database senza rete

Per la prima prova usa un database KeePassXC **di fantasia**. Crea un database, scegli una passphrase principale univoca e aggiungi una sola voce, *Prenotazione mostra*, con una nota innocua. Salva il file cifrato `.kdbx`, bloccalo e copialo su un altro dispositivo o supporto indipendente. A rete scollegata apri **la copia** con KeePassXC e leggi la nota. Quando conservi un database reale, copia direttamente il KDBX. L’esportazione delle credenziali in CSV o HTML lascia le voci in chiaro. [Manuale di KeePassXC](https://keepassxc.org/docs/KeePassXC_UserGuide)

![Percorsi di recupero illustrativi. Il KDBX e i fattori di sblocco richiesti danno accesso al database locale. Il recupero dell’account passa dal servizio online e richiede una connessione.](../../../assets/diagrams/personal-data/vault-recovery.svg)

*Schema illustrativo. La riga A arriva alla voce conservata in locale. La riga B raggiunge il servizio online, che decide quali fattori accettare.*

Se hai configurato un **file chiave**, per aprire il KDBX occorrono il file esatto e la passphrase prevista. Fai una copia indipendente del file chiave e custodiscila separatamente dal database. Se richiedi anche una chiave hardware con funzione challenge-response, prova quella di riserva predisposta per il database. Verifica come recupereresti ciascun fattore dopo la perdita del dispositivo principale. Tenere l’unico database e l’unico mezzo per sbloccare il disco dentro lo stesso disco cifrato rende impossibile partire da zero. KeePassXC non può reimpostare una password del database dimenticata. [File chiave e recupero secondo KeePassXC](https://keepassxc.org/docs/)

## Conservare a parte i mezzi di recupero dell’account

Per ogni servizio importante annota quali secondi fattori accetta. Una password nel KDBX non ricrea una passkey legata a un dispositivo, non sostituisce una chiave di sicurezza smarrita e non aggiunge un secondo fattore mai registrato. Una passkey sincronizzata dipende dal gestore di credenziali e dalle sue regole di recupero. Un’app di autenticazione già configurata può generare codici temporanei offline, ma per convalidare l’accesso il servizio deve essere raggiungibile. [Passkey e dispositivi supportati](https://support.google.com/accounts/answer/13548313)

Se il servizio offre codici di recupero, conserva la serie corrente in un archivio protetto separato dal database di uso quotidiano, con un mezzo di sblocco indipendente. Evita file di testo in chiaro, schermate, bozze email e cartelle Download sincronizzate. Per Google ogni codice è monouso. Generare una nuova serie invalida la precedente. Prova a ritrovare la copia protetta senza mostrare, digitare o consumare un codice reale. L’apertura del database dimostra che sai leggere la voce locale. Il recupero online dell’account dipende dal servizio. [Regole di Google per i codici di backup](https://support.google.com/accounts/answer/1187538)

*Documentazione verificata il 2 dicembre 2026. La prenotazione e la voce del database sono esempi di fantasia. Sincronizzazione della posta, importazione del profilo, sblocco del KDBX e recupero presso il servizio sono prove per il lettore. Conserva profili, messaggi, database, file chiave, codici ed eventuali schermate fuori dal repository.*
