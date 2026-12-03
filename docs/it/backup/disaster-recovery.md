# Rimettere in servizio il laboratorio su un disco di riserva

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/backup/disaster-recovery.md)

Fai partire il cronometro quando il laboratorio perde il server. Fermalo quando un secondo dispositivo riesce a leggere una pagina nuova, recuperare la distinta giusta e salvare un nuovo file. La prova riprende `shelf` dalle guide all’infrastruttura e richiede un PC x86-64 sostitutivo o un disco di avvio di riserva, più una LAN isolata. Durante la ricostruzione il vecchio server resta spento.

## Preparare un insieme recuperabile prima del guasto

La [prova con restic](encrypted-incremental-backups.md) serve a scegliere la revisione giusta. Per il server occorre uno snapshot più ampio. Alla console locale raccogli entrambi gli inventari dei pacchetti della [guida alla base e al kit offline](../infrastructure/offline-home-server.md), modalità di avvio, schema dei dischi, interfaccia cablata e MAC, prenotazione DHCP, percorsi delle unità, permessi della condivisione e un articolo noto dello ZIM datato. Custodisci a parte credenziali e istruzioni di recupero. Annota fuori dal repository l’hash della distinta approvata.

```sh
systemctl cat smbd.service
systemctl cat shelf-library.service
id bench
stat -c '%u:%g %a %n' /srv/samba/workshop /srv/kiwix /srv/kiwix/library.xml
```

Se per l’esercitazione ti serve la distinta da 32 mm, mettila in una **nuova** sottocartella della condivisione di prova. Registrane percorso e hash prima del backup. Conserva la distinta di lavoro al suo posto.

Chiudi i file sui client, scollega chi ha accesso in scrittura e sospendi il servizio della biblioteca durante le modifiche al catalogo. Acquisisci una revisione coerente e approvata delle due directory e delle loro configurazioni. Su questa macchina il file di configurazione aggiuntivo di Samba si trova in `/etc/systemd/system/smbd.service.d/`. Controlla i percorsi con `systemctl cat` e includi gli eventuali altri file richiamati dalle unità o dalla configurazione di rete. Per esempio, sul **tuo server predisposto**, dalla console di root usa l’eseguibile restic verificato e un disco di backup montato con un repository già inizializzato per il server. Assegna a `tool` e `repo` i percorsi assoluti effettivi in quella shell. Controlla dispositivo e mount a ogni sessione.

```sh
"$tool" -r "$repo" backup /srv/samba/workshop /srv/kiwix \
  /etc/network/interfaces /etc/nftables.conf /etc/samba/smb.conf \
  /etc/systemd/system/smbd.service.d /etc/systemd/system/shelf-library.service
```

Annota l’ID restituito dal backup riuscito, verifica il repository con una lettura completa e ispeziona il contenuto dello snapshot. I percorsi assoluti collocano `/etc/…` e `/srv/…` all’interno dello snapshot. Cerca XML, ZIM con la data effettiva, unità, configurazione aggiuntiva e file del laboratorio. ISO, kit completo dei pacchetti, eseguibile, manifest e istruzioni di sblocco devono essere disponibili con entrambi i servizi spenti. Aggiorna il repository indipendente fuori sede secondo la sua cadenza e annota il suo ID.

## Avviare il kit tenendo al sicuro il vecchio disco

1. **Isola la LAN.** Stacca la WAN e spegni il vecchio `shelf`. Avvia prima il router. Dal pannello locale prenota `192.168.50.10` per l’interfaccia cablata della macchina sostitutiva nella rete `192.168.50.0/24`. Annota la vecchia associazione per poterla ripristinare. Durante l’installazione lascia scollegata l’Ethernet del nuovo server e spento il Wi-Fi. [Scheda di rete del laboratorio](../infrastructure/offline-local-network.md)
2. **Installa la base registrata.** Prima di partizionare scollega il vecchio disco e tutti i supporti di backup. Identifica la destinazione vuota per modello e capacità. Usa il **DVD-1 Debian 13.8 trixie amd64** autenticato del kit, la modalità firmware annotata e la selezione originale delle sole *utilità di sistema standard*, senza mirror di rete. Verifica l’avvio dal disco interno con ext4. Questa procedura dipende da quel DVD e dal relativo inventario di base. [Release Debian 13.8](https://www.debian.org/News/2026/20261121) · [Guida d’installazione amd64](https://www.debian.org/releases/trixie/amd64/) · [Firme delle immagini](https://www.debian.org/CD/verify)
3. **Installa offline i pacchetti compatibili.** Confronta `dpkg-query -W` con l’inventario di base. Usa `/media/kit/base-packages.txt` e confronta `packages/SHA256SUMS` con la copia custodita separatamente. Controlla l’elenco completo, comprese dipendenze, aggiornamenti e firmware richiesto dal nuovo hardware. Segui l’[installazione offline dei pacchetti](../infrastructure/offline-home-server.md#raccogliere-le-dipendenze-finché-cè-internet) per ifupdown, client DHCP, nftables, strumenti Samba e Kiwix. Fermati se APT chiede un mirror, una rimozione o una dipendenza mancante. L’installazione può avviare i demoni. Lascia scollegata l’Ethernet ed esegui `systemctl disable --now nmbd smbd` prima di connetterla.

## Ripristinare in una directory vuota e controllare i dati

Con `df -h /var/tmp /srv` verifica che sul disco nuovo ci sia spazio sia per l’area temporanea sia per i dati definitivi. Se necessario, scegli un volume ext4 privato abbastanza capiente. Alla console di root del sostituto assegna a `tool` il percorso dell’eseguibile offline verificato, a `repo` quello del repository montato e a `snapshot` il relativo ID del backup del server. Prima del ripristino esamina `"$tool" -r "$repo" ls "$snapshot"`. Lascia scollegato l’altro supporto di recupero.

```sh
stage=$(mktemp -d /var/tmp/shelf-restore.XXXXXXXX) &&
"$tool" -r "$repo" restore "$snapshot" --target "$stage" &&
ls -ld "$stage/srv/samba/workshop" "$stage/srv/kiwix"
```

Prima di copiare i dati nelle destinazioni definitive, confronta la distinta estratta con lo SHA-256 registrato separatamente e lo ZIM estratto con l’hash dell’editore. Leggi entrambi dai percorsi sotto `$stage`. Confronta proprietario numerico e permessi della condivisione con l’inventario. Lascia i servizi fermi. Se un controllo fallisce, conservali e ripristina un altro snapshot affidabile in una **seconda directory vuota**. Tieni integri sia il disco sospetto sia l’ultima copia verificata.

1. Ricrea utente e gruppo locali `bench` con UID e GID annotati, senza shell di login né home. Prima controlla che gli identificativi siano liberi. Se sono già assegnati, rimappa esplicitamente la proprietà dei file ripristinati della condivisione. Kiwix usa `DynamicUser=yes` e deve poter leggere i contenuti senza un account di login permanente. [Procedura per account e condivisione](../infrastructure/local-storage-synchronization.md)
2. **Solo sul sostituto**, conserva una copia separata delle configurazioni predefinite dei pacchetti. Controlla `interfaces`, `nftables.conf`, `smb.conf`, il file aggiuntivo di Samba e `shelf-library.service` estratti prima di collocarli ai percorsi annotati. Sostituisci il nome dell’interfaccia Ethernet nella configurazione di rete e nel firewall. Mantieni loopback, DHCP cablato, SMB3 con cifratura obbligatoria, accesso ospite negato e avvio delle due unità dopo nftables. Ricrea la credenziale SMB con `smbpasswd -a bench` al prompt. Lascia fermi i servizi. [Direttive Samba 4.22](https://www.samba.org/samba/docs/4.22/man-html/smb.conf.5.html)
3. Copia le directory verificate nelle destinazioni definitive **ancora libere** sul sostituto, conservando proprietari e permessi Unix (per esempio con `cp -a` da root su ext4). La directory `/srv/samba` deve appartenere a root e `/srv/samba/workshop` a `bench` con modo 0700. Il catalogo `/srv/kiwix/library.xml` e i file datati in `/srv/kiwix/zim/` devono appartenere a root ed essere leggibili da Kiwix. Confronta lo ZIM definitivo con l’hash dell’editore, la distinta con l’hash approvato e i permessi con quelli annotati. Se una destinazione dati è occupata, fermati e usa una destinazione libera. [Struttura e unità della biblioteca](../infrastructure/shared-knowledge-server.md)
4. Controlla l’output dei tre comandi sotto. Verifica che sia pubblicata solo la condivisione disco prevista, che edizione e percorso dello ZIM siano corretti e che il firewall superi il controllo di sintassi. Con l’host ancora isolato, carica e abilita il firewall verificato come nella [guida alla base](../infrastructure/offline-home-server.md#abilitare-una-scheda-cablata-e-due-porte-di-servizio). Controlla nelle regole attive di `inet shelf` interfaccia cablata, sottorete fidata e porte TCP 445/8080. Solo allora collega la LAN fidata, verifica l’indirizzo DHCP ed esegui `systemctl daemon-reload` e `systemctl enable --now shelf-library.service smbd.service`. Lascia `nmbd` disabilitato.

```sh
testparm -s
kiwix-manage /srv/kiwix/library.xml show
nft -c -f /etc/nftables.conf
```

## Collaudare dal lato del lettore

Espelli il disco di backup e arresta il sistema regolarmente. Riparti a freddo, prima il router e poi il server. Lascia la WAN scollegata e disabilita i dati mobili sul secondo dispositivo. Alla console cerca `192.168.50.10` sull’interfaccia cablata, tre righe con `active`, le regole del firewall che limitano i servizi alla LAN e le porte in ascolto indicate sotto.

```sh
ip -br -4 address
systemctl is-active nftables smbd shelf-library
nft list table inet shelf
ss -ltn 'sport = :445 or sport = :8080'
```

- **Biblioteca.** Kiwix deve ascoltare su `192.168.50.10:8080`. In una nuova finestra privata apri `http://192.168.50.10:8080/`, scegli l’edizione annotata, leggi l’articolo previsto e segui il collegamento interno. Confronta una frase della pagina di arrivo con la tua edizione conservata. [Manuale Kiwix per trixie](https://manpages.debian.org/trixie/kiwix-tools/kiwix-serve.1.en.html)
- **Laboratorio.** SMB deve ascoltare sulla porta TCP 445 sull’IP prenotato e sul loopback. Da una sessione client nuova verifica il rifiuto dell’ospite, poi collegati a `smb://192.168.50.10/workshop` come `bench`. Preleva la distinta annotata in una cartella locale vuota e controllane l’hash. Scrivi sulla condivisione una nota innocua con un nome libero, espelli la condivisione, ricollegati e rileggi la nota in un’altra cartella locale vuota. Confronta il suo SHA-256 con quello dell’originale sul client. La lettura accerta il recupero della revisione. Scrittura e riconnessione provano i permessi e la persistenza dei dati.
- **Esito.** Annota sulla [scheda di recupero](offline-backup-strategy.md) data dello snapshot, ultima modifica inclusa, dati effettivamente persi, tempo impiegato ed esiti dal client. Consenti le normali scritture solo dopo il collaudo. Se fallisce, isola e spegni il sostituto prima di ripristinare la prenotazione precedente. Riaccendi il vecchio host solo se sai che è integro. Se è guasto o sospetto, mantieni l’isolamento e riprova con un’altra copia verificata. Conserva separatamente le scritture dell’esercitazione.

Se l’inventario comprende [modello e runtime](../ai/ai-model-preservation.md), [bundle Git e kit software](../software/offline-development-environment.md), [esportazioni private](../personal-data/personal-data-preservation.md) o un [archivio web acquisito](../digital-archives/offline-web-archiving.md), esegui la relativa prova offline sulla macchina privata appropriata. Tieni questi dati fuori dalla biblioteca Kiwix pubblica.

*Riferimenti controllati il 2 dicembre 2026. Installazione dei pacchetti, sostituzione dell’hardware e collaudo tra due dispositivi senza WAN sono prove da eseguire sul proprio impianto.*
