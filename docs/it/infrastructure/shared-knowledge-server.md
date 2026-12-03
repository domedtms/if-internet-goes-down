# Leggere la stessa biblioteca offline da più dispositivi

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/infrastructure/shared-knowledge-server.md)

Basta una copia dell’enciclopedia per tutti i posti del laboratorio. Il file ZIM con la sua data resta su `shelf`. A chi usa un telefono o un portatile sulla [LAN del laboratorio](offline-local-network.md) servono solo il browser e l’indirizzo annotato. Scegli una voce presente nell’edizione e un collegamento interno che una seconda persona possa seguire.

![Schema dei servizi. Il browser sulla porta 8080 legge catalogo e ZIM tramite Kiwix. Una connessione SMB autenticata e distinta sulla 445 accede solo alla cartella workshop.](../../../assets/diagrams/infrastructure/service-paths.svg)

## Portare un’edizione verificata nella posizione definitiva

Parti dal [server Debian con i pacchetti offline](offline-home-server.md). Per amd64 Debian 13 distribuisce `kiwix-tools` 3.7.0-1.1. Dalla console locale esegui `kiwix-serve --version` e `kiwix-serve --help`. Controlla che l’aiuto riporti `--address`, `--port`, `--library` e `--blockexternal`. La procedura usa il catalogo XML gestito da questa versione. [Pacchetto Debian](https://packages.debian.org/trixie/kiwix-tools) · [Manuale della versione distribuita](https://manpages.debian.org/trixie/kiwix-tools/kiwix-serve.1.en.html) · [Documentazione di Kiwix Serve](https://kiwix-tools.readthedocs.io/en/latest/kiwix-serve.html)

Riutilizza lo ZIM e l’impronta ufficiale conservati con la [guida a Wikipedia offline](../knowledge/wikipedia.md). Scegli materiale adatto a chiunque abbia accesso a questa LAN. Per un corso che richiede account o tracciamento dei progressi segui la [procedura per un’aula Kolibri](../knowledge/offline-courses.md#condividere-lezioni-con-kolibri). Mantieni le attribuzioni e controlla le condizioni di riuso del contenuto e dei singoli media prima di metterli a disposizione. [Condizioni di Wikimedia](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use)

Dalla console del server, come root, sostituisci percorso e nome di esempio con quelli effettivi del file datato. Controlla lo spazio disponibile. Al primo import usa una destinazione vuota. Confronta l’impronta visualizzata con quella dell’editore **prima** di aggiungere il titolo al catalogo. Conserva l’originale sul supporto rimovibile.

```sh
src=/media/kit/edition_YYYY-MM.zim
install -d -m 0755 /srv/kiwix/zim
zim="/srv/kiwix/zim/$(basename "$src")"
install -m 0644 "$src" "$zim"
sha256sum "$zim"
```

```sh
kiwix-manage /srv/kiwix/library.xml add "$zim"
chmod 0644 /srv/kiwix/library.xml
kiwix-manage /srv/kiwix/library.xml show
```

Nell’elenco verifica titolo e percorso. `library.xml` indica al server quali archivi aprire. Le voci e l’eventuale indice per la ricerca nel testo sono dentro lo ZIM. La disponibilità della ricerca dipende dall’edizione. Se sposti la raccolta, tieni il catalogo XML e la directory `zim/` sotto la stessa radice. [Gestione del catalogo](https://manpages.debian.org/trixie/kiwix-tools/kiwix-manage.1.en.html)

## Avviare la biblioteca in sola lettura all’accensione

Verifica che la scheda Ethernet abbia già ottenuto `192.168.50.10` e che il firewall del server consenta TCP 8080 solo dalla LAN fidata. Inserisci l’indirizzo realmente prenotato sia nell’unità sia nell’URL. Salva il testo seguente in `/etc/systemd/system/shelf-library.service`. Con `DynamicUser=yes` systemd assegna al processo in primo piano un’identità senza privilegi. Catalogo e archivi appartengono a root. La porta 8080 si può usare senza privilegi speciali. [Identità del servizio e protezione del filesystem](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html)

```ini
[Unit]
Description=Workshop Kiwix library
Wants=network-online.target
Requires=nftables.service
After=network-online.target nftables.service

[Service]
DynamicUser=yes
ExecStart=/usr/bin/kiwix-serve --address=192.168.50.10 --port=8080 --blockexternal --library /srv/kiwix/library.xml
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
NoNewPrivileges=yes
Restart=on-failure
RestartSec=10s

[Install]
WantedBy=multi-user.target
```

```sh
systemctl daemon-reload
systemctl enable --now shelf-library.service
systemctl status --no-pager shelf-library.service
ss -ltn 'sport = :8080'
```

Nella colonna dell’indirizzo locale devi trovare `192.168.50.10:8080`. Con `127.0.0.1` risponderebbe solo sul server stesso. Un indirizzo generico (`0.0.0.0`, `*` o `[::]`) amplia l’ascolto. Se il valore differisce dall’IP LAN previsto, arresta il servizio e correggi la configurazione. L’URL del laboratorio usa **HTTP** in chiaro perché questa istanza di Kiwix distribuisce materiale di consultazione pubblico su una LAN fidata e isolata. Può leggerlo chiunque superi il firewall. Tieni altrove moduli, credenziali e documenti privati.

## Verificare che un secondo lettore riceva davvero la pagina

1. Lascia la WAN scollegata. Arresta correttamente il PC, accendi il router da spento e avvia `shelf`. Lascia la console alla schermata di login. Da un secondo dispositivo entra nel Wi-Fi fidato, disabilita il passaggio ai dati mobili e apri `http://192.168.50.10:8080/` in una nuova finestra privata. Su quel dispositivo basta il browser.
2. Scegli l’edizione prevista. Leggi una frase da una voce mai aperta su quel client e segui un collegamento interno. Confronta la frase con la stessa edizione sul lettore preparato in precedenza. Annota voce, data dell’edizione e URL. La sola pagina iniziale potrebbe essere in cache.
3. Se il catalogo è vuoto, controlla `kiwix-manage /srv/kiwix/library.xml show`, i percorsi e i permessi di lettura. Se la connessione viene rifiutata, controlla `journalctl -b -u shelf-library.service`, l’indirizzo prenotato e la porta in ascolto. Se il server risponde al proprio IP LAN e dal Wi-Fi la richiesta scade, verifica rete ospiti e firewall. Un collegamento esterno può richiedere Internet anche se la voce è completa.

Sul [server sostitutivo](offline-home-server.md) ripristina lo ZIM datato e verificato, l’XML e l’unità nei percorsi originari. Se hai perso l’XML, ricrealo con `kiwix-manage … add` per ogni ZIM ripristinato. Ricontrolla proprietari e permessi, esegui `daemon-reload`, abilita il servizio e ripeti la prova dal secondo dispositivo. Quando cambi edizione, conserva i vecchi file finché la nuova voce si apre dal client dopo un riavvio.

*Fonti verificate il 2 dicembre 2026 per gli strumenti di trixie. L’avvio con uno ZIM e la lettura attraverso la LAN scollegata sono prove da eseguire sul posto.*
