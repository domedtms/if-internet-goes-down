# Ricostruire il server del laboratorio con un kit offline

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/infrastructure/offline-home-server.md)

Se il mini PC si guasta, cosa puoi portare sul tavolo per rimetterlo in servizio? Per questo allestimento bastano un **PC Intel/AMD x86-64** già disponibile, Ethernet, tastiera e schermo locali e un disco interno che puoi dedicargli. Debian si avvia da quel disco. La biblioteca e la cartella scrivibile risiedono sotto `/srv` sul filesystem ext4. La copia per il ripristino sta su un altro supporto, scollegabile.

![Kit di ripristino illustrativo. La stessa base DVD-1 e i pacchetti Debian conservati ricostruiscono il sistema. Le copie di configurazione e dati ripristinano biblioteca e cartella del laboratorio.](../../../assets/diagrams/infrastructure/rebuild.svg)

## Preparare un’installazione ripetibile

1. Finché hai Internet, procurati **Debian 13.8 «trixie», amd64 DVD-1**, `SHA512SUMS` e `SHA512SUMS.sign` dalla stessa directory delle immagini Debian. Conserva quella ISO. Da un computer fidato verifica la firma distaccata con la **chiave di firma delle immagini** indicata da Debian, confrontando l’impronta. Confronta poi lo SHA-512 della ISO con la sua voce nell’elenco firmato. In caso di discordanza fermati. Il primo DVD contiene quanto serve per installare questa base senza mirror. [Versione](https://www.debian.org/releases/trixie/) · [Immagini DVD](https://www.debian.org/distrib/) · [Verifica dell’immagine](https://www.debian.org/CD/verify)
2. Scrivi l’immagine verificata su una chiavetta sacrificabile con un programma per scrivere immagini disco. Verifica modello e capacità prima di confermare la cancellazione. Avvia il PC dalla chiavetta nella modalità firmware che annoterai. Scollega i backup e gli altri dischi scrivibili. **Il partizionamento cancella il disco scelto.** Procedi solo su un disco vuoto o sacrificabile identificato con certezza. Scegli il partizionamento guidato, tutti i file in una partizione, con `/` su ext4. Chiama la macchina `shelf`, imposta una password amministrativa locale e crea un utente ordinario. I comandi della guida si eseguono dalla console fisica in una shell di root (`su -`).
3. Installa dal DVD **senza mirror di rete**. Alla selezione del software lascia solo le *utilità di sistema standard*. Deseleziona desktop, SSH e server web. Annota nome della ISO, modalità firmware, partizionamento e selezione del software. Rimuovi il supporto e avvia dal disco. Verifica che `dpkg --print-architecture` dia `amd64`, controlla lo spazio per entrambi i servizi con `df -h /srv` e individua la scheda Ethernet con `ip -br link`. Se disco o scheda richiedono firmware aggiuntivo, conserva il pacchetto compatibile e provalo sull’hardware. [Manuale d’installazione Debian](https://www.debian.org/releases/trixie/amd64/)

## Raccogliere le dipendenze finché c’è Internet

Parti da una **copia appena installata della stessa base**, prima di aggiungere servizi o aggiornamenti. Va bene anche una VM amd64 con le stesse selezioni e versioni dei pacchetti di base. APT omette le dipendenze già presenti sulla macchina di preparazione. Su un desktop Debian in uso da tempo rischi quindi di raccogliere un insieme incompleto. Registra l’inventario prima di collegarti. Per il download abilita i repository firmati Debian `trixie`, `trixie-updates` e `trixie-security` (componente `main`), disabilita la sorgente DVD e mantieni attiva la verifica delle firme. [Sorgenti APT](https://manpages.debian.org/trixie/apt/sources.list.5.en.html) · [Opzioni di APT](https://manpages.debian.org/trixie/apt/apt-get.8.en.html)

Se la macchina di preparazione è stata installata senza mirror, puoi inserire le righe seguenti in un nuovo file `/etc/apt/sources.list.d/shelf.list`. Usale solo se mancano sorgenti equivalenti. Collega questa macchina a Internet per il download.

```text
deb https://deb.debian.org/debian trixie main
deb https://deb.debian.org/debian trixie-updates main
deb https://security.debian.org/debian-security trixie-security main
```

Monta un supporto separato e scrivibile in `/media/kit` o sostituisci il percorso con quello reale. Usa una cartella `packages` nuova e vuota e una cache nuova. Procedi solo se il passaggio precedente è riuscito. I file `.deb` comprendono le dipendenze selezionate da APT e gli aggiornamenti necessari partendo da questa specifica base.

```sh
mountpoint /media/kit
mkdir /media/kit/packages
dpkg-query -W > /media/kit/base-packages.txt
cache=$(mktemp -d /var/tmp/shelf-apt.XXXXXXXX)
chmod 0755 "$cache"
apt-get update
apt-get -o Dir::Cache::archives="$cache" --download-only --no-install-recommends install \
  ifupdown dhcpcd-base nftables samba samba-common-bin kiwix-tools
cp "$cache"/*.deb /media/kit/packages/
cd /media/kit/packages
sha256sum ./*.deb > SHA256SUMS
```

Tieni una copia fidata del manifesto separata dal kit. Fai la prova dalla console di un’installazione pulita ottenuta dallo stesso DVD, **con tutte le schede di rete scollegate**. Confronta `dpkg-query -W` con la base salvata e verifica le differenze dovute all’hardware. Confronta il manifesto con la copia fidata e accertati che nella cartella non siano comparsi altri file `.deb`. Dalla directory `packages` del kit esegui i comandi seguenti. Fermati se APT propone rimozioni, segnala una dipendenza mancante o richiede un mirror. Integra i pacchetti da una base pulita equivalente e ripeti l’installazione offline.

```sh
sha256sum -c SHA256SUMS && apt-get --no-install-recommends install ./*.deb
```

## Abilitare una scheda cablata e due porte di servizio

L’installazione dei pacchetti può avviarne i servizi. Mantieni Ethernet scollegata e Wi-Fi spento. Dalla console ferma la condivisione fino a quando sarà configurata con `systemctl disable --now nmbd smbd`. Su questa installazione minimale gestita da ifupdown mantieni le voci di loopback in `/etc/network/interfaces`. Per la scheda cablata serve una sola definizione DHCP IPv4, come sotto. Sostituisci ovunque `enp2s0` con il nome letto in `ip -br link`. Per `.10` usa la [prenotazione sul router](offline-local-network.md). [Configurazione delle interfacce Debian](https://manpages.debian.org/trixie/ifupdown/interfaces.5.en.html)

```text
auto enp2s0
iface enp2s0 inet dhcp
```

Solo su questo **nuovo host dedicato**, controlla `nft list ruleset`. Se esiste già un firewall gestito, conserva le sue regole e concorda limiti equivalenti con chi lo amministra. Su un host nuovo senza altre regole salva quanto segue in `/etc/nftables.conf`, adattando interfaccia e sottorete. La politica in ingresso della famiglia `inet` copre IPv4 e IPv6. Solo alla LAN IPv4 fidata sono consentite le due porte applicative. La scheda Ethernet può ricevere le risposte DHCP. Restano disponibili loopback e traffico di controllo della rete. [Sintassi di nft](https://manpages.debian.org/trixie/nftables/nft.8.en.html)

```nftables
flush ruleset
table inet shelf {
    chain input {
        type filter hook input priority filter; policy drop;
        iifname "lo" accept
        ct state established,related accept
        iifname "enp2s0" udp sport 67 udp dport 68 accept
        meta l4proto { icmp, ipv6-icmp } accept
        iifname "enp2s0" ip saddr 192.168.50.0/24 tcp dport { 445, 8080 } accept
    }
    chain forward {
        type filter hook forward priority filter; policy drop;
    }
}
```

Verifica e carica le regole prima di inserire il cavo. Nell’elenco attivo controlla `policy drop`, interfaccia, sottorete e porte. Lascia disattivati inoltro di porte e gestione dalla WAN sul router. Collega solo la LAN fidata e riavvia dal disco interno con la WAN scollegata. Prima di abilitare i servizi verifica dalla console `systemctl is-active nftables`, `nft list table inet shelf` e `ip -br -4 address`.

```sh
nft -c -f /etc/nftables.conf && nft -f /etc/nftables.conf
systemctl enable nftables
nft list table inet shelf
```

## Cosa riportare sul server sostitutivo

Configura la [biblioteca in sola lettura](shared-knowledge-server.md) e la [cartella autenticata](local-storage-synchronization.md). Conserva ISO, somme firmate, pacchetti e un promemoria cartaceo della rete. Salva a parte i dati dei servizi, l’unità systemd, la definizione della cartella, i file di rete e firewall, proprietari e permessi. A configurazione finita registra `dpkg-query -W`. Mantieni una copia verificata e scollegata. Custodisci eventuali segreti di recupero fuori dalla condivisione, accessibili a chi deve intervenire. Al ritorno di Internet pianifica gli aggiornamenti di sicurezza Debian e collauda un nuovo kit datato prima di ritirare il precedente.

Per la prova spegni il vecchio server. Installa la stessa base su un disco di ricambio, reinstalla i pacchetti offline e riapplica il firewall **con il nome della nuova interfaccia**. Assegna la prenotazione del router alla nuova scheda Ethernet. Ricrea gli account di servizio, ripristina i dati negli stessi percorsi e verifica impronte e permessi prima di abilitare le unità. Accendi prima il router e poi il server. Da un altro client leggi una voce e prova a scrivere e recuperare un file innocuo. Conserva il vecchio disco e la copia di ripristino finché entrambe le prove riescono.

*Fonti verificate il 2 dicembre 2026. Installazione dei pacchetti, caricamento delle regole e ripristino sull’hardware sono prove da eseguire sul posto.*
