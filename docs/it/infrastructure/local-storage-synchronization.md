# Tenere un file di laboratorio su una cartella condivisa con accesso autenticato

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/infrastructure/local-storage-synchronization.md)

Domani l’elenco aggiornato dei ricambi deve trovarsi nello stesso posto, qualunque sia il portatile sul banco. Metti a disposizione di un operatore una cartella scrivibile su `shelf`. Il file rimarrà sul server quando il portatile si scollegherà. Per consegnare una copia una tantum basta la [guida al trasferimento locale](../communication/local-file-sharing.md).

![Percorsi di esempio. SMB sulla porta 445 dà accesso autenticato in lettura e scrittura a workshop. Il catalogo pubblico Kiwix usa un’altra porta e un’altra directory.](../../../assets/diagrams/infrastructure/service-paths.svg)

## Assegnare una sola directory a un account

Parti dal [server Debian 13 amd64](offline-home-server.md), con indirizzo prenotato `192.168.50.10` e firewall già attivo. Il kit comprende Samba della serie 4.22 distribuita da Debian e `samba-common-bin`. Annota dalla console la versione installata con `smbd --version`. La configurazione è autonoma e richiede un client moderno compatibile con SMB3 e la sua cifratura, il disco interno ext4 del server e un supporto indipendente per il recupero. [Pacchetto Debian](https://packages.debian.org/trixie/samba) · [Parametri di Samba 4.22](https://www.samba.org/samba/docs/4.22/man-html/smb.conf.5.html)

Opera dalla console di root del server appena preparato. `bench` è un account di esempio per un solo operatore. Verifica che il nome e la destinazione siano liberi. Crea un’identità Unix senza shell di accesso né directory personale e una cartella che solo quell’utente può attraversare e modificare. La directory superiore resta di root. Tieni fuori dalla condivisione archivi personali, cartelle home, supporto di recupero e `/srv/kiwix`.

```sh
useradd --no-create-home --user-group --shell /usr/sbin/nologin bench
install -d -o root -g root -m 0755 /srv/samba
install -d -o bench -g bench -m 0700 /srv/samba/workshop
```

## Rendere disponibile la cartella sulla porta TCP 445

Con `smbd` e `nmbd` fermi, conserva a parte il file `/etc/samba/smb.conf` fornito dal pacchetto. Su questo host dedicato sostituiscilo con la configurazione completa qui sotto. In `interfaces` indica il tuo IP LAN prenotato e mantieni il loopback per gli strumenti locali di gestione account. Per collegarsi direttamente via IP basta TCP 445. Lascia disabilitato `nmbd`. Il [firewall del server](offline-home-server.md) limita le connessioni per interfaccia e sottorete di origine. Sul router lascia chiuse le porte dalla WAN.

```ini
[global]
    server role = standalone server
    security = user
    map to guest = Never
    interfaces = 127.0.0.1 192.168.50.10
    bind interfaces only = yes
    smb ports = 445
    server min protocol = SMB3_00
    server smb encrypt = required
    load printers = no
    disable spoolss = yes

[workshop]
    path = /srv/samba/workshop
    valid users = bench
    guest ok = no
    read only = no
    create mask = 0600
    directory mask = 0700
```

`valid users` stabilisce chi entra. Proprietario e permessi Unix determinano poi cosa può fare quell’identità nella cartella. Le maschere limitano i permessi dei nuovi elementi. Il servizio `smbd` si avvia con i privilegi previsti dal pacchetto per aprire la porta 445 ed esegue le operazioni sui file con l’identità Unix autenticata. L’operatore non ottiene accesso alla console. Esegui `testparm -s` e controlla che nell’elenco non compaiano condivisioni indesiderate. Poi, come root, esegui `smbpasswd -a bench` e inserisci una password SMB dedicata quando richiesta. Custodiscila fuori dagli script e dalla cartella condivisa. [Controllo della configurazione](https://www.samba.org/samba/docs/4.22/man-html/testparm.1.html) · [Account SMB](https://www.samba.org/samba/docs/4.22/man-html/smbpasswd.8.html)

Per avviare la condivisione dopo il firewall e la rete, esegui `systemctl edit smbd.service` e inserisci le righe seguenti nella sezione modificabile. Conserva questa integrazione nel kit di recupero. Prima di avviare il servizio controlla con `ip -br -4 address` che sia presente l’IP prenotato.

```ini
[Unit]
Requires=nftables.service
Wants=network-online.target
After=nftables.service network-online.target
```

```sh
systemctl enable --now smbd.service
systemctl status --no-pager smbd.service
ss -ltn 'sport = :445'
```

Devono comparire l’IPv4 prenotato e il loopback. Se trovi un indirizzo generico o un’interfaccia imprevista, ferma `smbd` e correggi la configurazione. Se un vecchio client non negozia protocollo o cifratura richiesti, usa un client compatibile e lascia disattivati SMB1 e accesso ospite. [Indirizzi di ascolto e cifratura](https://www.samba.org/samba/docs/4.22/man-html/smb.conf.5.html)

## Scrivere, scollegarsi e rileggere il file

1. Sul Mac crea una **cartella locale nuova e vuota**. Salvaci `parts-check.txt` con una riga riconoscibile. Tieni l’originale e, in quella cartella, esegui `shasum -a 256 parts-check.txt`. Annota i 64 caratteri dell’impronta fuori dalla condivisione.
2. Con la WAN scollegata, nel Finder scegli **Vai → Connessione al server** e inserisci `smb://192.168.50.10/workshop`. Su Windows usa la barra degli indirizzi di Esplora file con `\\192.168.50.10\workshop`. Da una sessione nuova, senza credenziali memorizzate, verifica che un ospite o un utente sconosciuto non possa aprire la cartella. Collegati poi come utente registrato `bench` con la password SMB. Copia il file nella cartella condivisa con un nome ancora libero.
3. Chiudi il file ed espelli la condivisione. Arresta correttamente il server. Con la WAN ancora scollegata, avvia da spenti prima il router e poi il server. Ricollegati dal client e copia il file in **un’altra cartella locale vuota**. Espelli di nuovo la condivisione. Apri la copia recuperata ed esegui da lì lo stesso comando. Devono coincidere tutti i 64 caratteri dell’impronta. In PowerShell su Windows puoi usare `Get-FileHash -Algorithm SHA256 .\parts-check.txt` per entrambe le copie. Maiuscole e minuscole dell’impronta sono equivalenti.
4. Se l’autenticazione fallisce, chiudi le sessioni già aperte verso quell’IP e verifica nome utente salvato, password SMB e `valid users`. Se entri ma non riesci a scrivere, controlla `ls -ld /srv/samba/workshop`, `df -h /srv/samba/workshop` e `read only`. Dopo un riavvio verifica lease e porta in ascolto prima di toccare i permessi. Mantieni attivo il firewall.

## Recuperare il file di ieri senza toccare quello di oggi

La copia di lavoro risiede sul server. Per lavorare fuori dalla LAN bisogna portarne esplicitamente una sul portatile. La sincronizzazione può mantenere più copie su dispositivi diversi e propagare anche una cancellazione o una modifica sbagliata. Un mirror RAID può mantenere attivo il server dopo alcuni guasti ai dischi e replica anche le cancellazioni. Per questa cartella conserva una copia datata **indipendente e normalmente scollegata**, su un altro dispositivo.

Per la prova chiudi i file aperti dai client, copia il file di esempio sul supporto indipendente e confronta l’impronta con il valore annotato per l’originale. Scollega il supporto. In un secondo momento recupera il file da quel supporto in una cartella locale vuota, a condivisione espulsa. Verifica l’impronta e aprilo. Se i valori differiscono, conserva entrambe le copie e risali all’ultima versione verificata. Per rimettere una copia buona sulla condivisione usa un nome nuovo e confrontala prima di sostituire alcunché.

Per sostituire il server conserva l’albero della cartella con proprietari e permessi Unix, su un supporto adatto o in un archivio che li preservi. Salva anche `smb.conf`, l’integrazione dell’unità systemd e l’output di `id bench`. A vecchio host spento e client scollegati, [ripristina la base](offline-home-server.md). Ricrea l’account Unix con UID/GID annotati o assegna i file al nuovo `bench`, poi reimposta la password SMB al prompt. Ripristina i file prima di abilitare `smbd`. Da un secondo dispositivo ripeti il controllo di rifiuto dell’ospite e la prova di scrittura e rilettura. Tieni la copia di ripristino scollegata finché entrambi riescono.

*Fonti verificate il 2 dicembre 2026. Il confronto SHA-256 è stato provato su file sintetici locali. L’autenticazione SMB, la scrittura dal client e il riavvio scollegato sono prove da eseguire sul posto.*
