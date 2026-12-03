# Tenere in funzione la rete del laboratorio senza Internet

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/infrastructure/offline-local-network.md)

Il telefono segnala «Internet non disponibile» proprio mentre serve una pagina della biblioteca del laboratorio. Lascialo sul Wi-Fi. La pagina si trova su un mini PC collegato via cavo al router, a due metri di distanza. La prova decisiva è riuscire ad aprirla **dopo aver acceso tutti gli apparecchi con la WAN già scollegata**.

![Rete di esempio del laboratorio. Il client Wi-Fi con indirizzo finale .101 raggiunge il server cablato .10 attraverso il router .1. Solo il ramo WAN è interrotto.](../../../assets/diagrams/infrastructure/workshop-lan.svg)

## Assegnare al server un indirizzo da tenere a portata di mano

Serve un router che puoi amministrare, con porte Ethernet, access point Wi-Fi e server DHCP. Collega il mini PC a una porta **LAN**. Se hai già un access point separato, collegalo in modalità bridge alla stessa LAN e lascia al router l’assegnazione degli indirizzi. Un access point da solo può offrire il Wi-Fi senza assegnare alcun indirizzo. Verifica sul manuale la gestione in locale, le bande e le modalità di sicurezza supportate dai client e la possibilità di ripartire senza accedere a un account online.

| Promemoria del laboratorio | Valore di esempio |
| --- | --- |
| LAN fidata / maschera di sottorete | `192.168.50.0/24` / `255.255.255.0` |
| Router e gateway predefinito | `192.168.50.1` |
| Server cablato, nome host `shelf` | `192.168.50.10` con prenotazione DHCP |
| Indirizzi temporanei dei client | da `.100` a `.199`, per esempio `192.168.50.101` |
| Biblioteca / cartella condivisa | `http://192.168.50.10:8080/` / `smb://192.168.50.10/workshop` |

Gli indirizzi sono esempi privati secondo RFC 1918. Mantieni la tua sottorete e sostituisci i suoi valori in tutte e quattro le guide. Nelle impostazioni **locali** del router individua il lease della scheda Ethernet del server. Prendi il MAC o l’identificativo client e prenotagli un indirizzo libero. Escludilo dalle assegnazioni ordinarie. Alcuni router accettano prenotazioni solo dentro l’intervallo DHCP e gestiscono da soli l’esclusione. Segui la regola del tuo modello, ricollega il server e verifica da entrambe le parti l’indirizzo ottenuto. Il lease ha una scadenza e si può rinnovare. La prenotazione dice al DHCP quale indirizzo offrire a quel client anche in futuro. [Indirizzi privati](https://www.rfc-editor.org/rfc/rfc1918) · [Lease DHCP](https://www.rfc-editor.org/rfc/rfc2131)

Il gateway inoltra il traffico diretto ad altre reti. Due dispositivi su questa `/24` si scambiano dati attraverso lo switch o l’access point anche quando al gateway manca il collegamento a monte. Per usare un nome serve un passaggio in più. `shelf.home.arpa` funziona se il DNS locale contiene il record e il client lo interroga. Per `shelf.local` servono un risponditore mDNS sul server e il multicast sullo stesso collegamento. L’indirizzo numerico resta il riferimento anche sui client il cui DNS cifrato o la cui VPN escludono il resolver del router. [Nomi DNS domestici](https://www.rfc-editor.org/rfc/rfc8375) · [Multicast DNS](https://www.rfc-editor.org/rfc/rfc6762)

## Accendere la rete a WAN scollegata

1. Finché sei online salva il promemoria, il manuale del router e la [guida al server](offline-home-server.md). Controlla che i client accedano al Wi-Fi principale protetto e mantieni isolata la rete ospiti. Lascia disattivati la gestione dalla WAN, l’inoltro delle porte, l’host esposto/DMZ e l’apertura automatica delle porte per questi servizi. Mantieni attivo anche il firewall IPv6 in ingresso del router.
2. Preparata la [biblioteca](shared-knowledge-server.md), arresta il server correttamente. Sulla rete di prova scollega la **WAN** del router lasciando inserito il cavo LAN. Accendi router, eventuale switch e access point. Attendi che il DHCP sia disponibile, avvia `shelf` e collega un secondo dispositivo al Wi-Fi. Sul telefono spegni i dati mobili e, se compare un avviso, scegli di restare connesso.
3. Leggi i dettagli Wi-Fi sul telefono e l’output di `ip -br -4 address` sul server. Gli indirizzi devono essere diversi e appartenere alla sottorete annotata. In una nuova finestra privata digita `http://192.168.50.10:8080/`, apri una voce mai visitata e segui un collegamento interno. Annota titolo e IP del client. Se devi ancora preparare la biblioteca, prova uno [scambio con LocalSend](../communication/local-file-sharing.md) fra due client già pronti. Verifica poi l’accesso alla biblioteca con il server in funzione.

## Risalire al guasto dal sintomo

- **Il Wi-Fi si vede ma il client ha solo un IPv4 `169.254.x.x`.** Controlla alimentazione del router DHCP, cavo LAN dell’access point e disponibilità di indirizzi. Un nome Wi-Fi già memorizzato dice poco sullo stato della rete.
- **Il client ottiene un lease ma il server non si apre via IP.** Dalla console controlla l’indirizzo assegnato al server, il servizio e la relativa regola del firewall. Verifica isolamento ospiti, restrizioni fra Wi-Fi ed Ethernet e impostazioni VPN. Se la rete separa i client per scelta, usa una LAN fidata dove lo scambio è consentito. Aprire la pagina del router dimostra solo che il router è raggiungibile.
- **L’IP funziona, il nome no.** Usa l’URL annotato e verifica a parte il record DNS locale o il supporto mDNS. Se il telefono abbandona il Wi-Fi, disattiva per la prova il passaggio automatico alla rete mobile.
- **Quando manca corrente sparisce tutto.** Segui l’alimentazione fino al server, al router e agli eventuali switch e access point separati. Un gruppo di continuità alimenta solo gli apparecchi collegati. L’autonomia dipende dal carico e dallo stato della batteria. Prova lo spegnimento ordinato del server mentre hai ancora corrente.

*Fonti verificate il 2 dicembre 2026. La rete è illustrativa. L’avvio scollegato e le prove dai client sono verifiche da svolgere sul posto.*
