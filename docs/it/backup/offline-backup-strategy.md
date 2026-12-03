# Decidere cosa recuperare per primo in laboratorio

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/backup/offline-backup-strategy.md)

Venerdì ti accorgi che le misure giuste erano nella distinta di mercoledì. Sabato si guasta il disco del server. Domenica il laboratorio è inaccessibile. La copia che ti salva il venerdì potrebbe essere rimasta sullo scaffale la domenica. Scegli dove tenerla solo dopo aver considerato tutti e tre i casi.

## Associare a ogni gruppo di dati una prova di recupero

Ripercorri un lavoro su `shelf`. Una persona consulta un articolo, aggiorna la distinta dei pezzi e chiude la condivisione. Alla console locale usa `du -sh /srv/samba/workshop /srv/kiwix` con i permessi di lettura su entrambe le directory. Annota data, dimensioni, chi può consegnare ciascuna copia e l’ultima revisione utilizzabile. Aggiungi quello che ti servirebbe per aprire i file su una macchina vuota.

| Cosa recuperare | Quando fare la copia | Cosa conservare separatamente |
| --- | --- | --- |
| La cartella scrivibile, compreso `parts-check.txt` | Prima priorità. Chiudi i file e fai il backup a fine giornata e prima di una modifica rischiosa. | ID dello snapshot, data, hash della distinta approvata, proprietario e permessi Unix. |
| Il necessario per rimetterla in servizio | Alla prima messa in servizio e dopo modifiche ad account, pacchetti, firewall o servizi. | Modalità di avvio, DVD-1 Debian verificato, pacchetti offline compatibili, eseguibile restic, scheda con i dati di rete, configurazioni, unità e istruzioni per recuperare le credenziali. |
| La biblioteca pubblica | Quando approvi un’edizione datata o cambi il catalogo. Tieni la coppia precedente funzionante. | Nome dello ZIM e hash dell’editore, XML abbinato, titolo di un articolo e collegamento interno. |

Assegna regole di accesso dedicate agli originali privati e alle esportazioni. Per gli archivi conserva metadati, formati e lettore offline indicati nella [guida ai dati personali](../personal-data/personal-data-preservation.md). Un segnaposto del servizio cloud occupa una voce nell’elenco ma non contiene il documento da recuperare. Apri un’esportazione in locale prima di contarla nel piano.

## Distribuire tre copie tra supporti e luoghi diversi

Per applicare la regola **3-2-1**, in questo esempio i file di lavoro stanno sull’SSD interno del server. Due dischi magnetici rimovibili, A e B, hanno ciascuno un proprio repository cifrato. Ottieni tre copie su due tipi di supporto, di cui una fuori sede. Collega al server un solo disco di backup per volta. Alimenta ogni repository a partire dai dati verificati. Se sospetti un guasto su A, evita di replicarlo su B. [Guida US-CERT ai supporti di backup](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf)

![L’SSD di shelf alimenta due repository su dischi distinti, collegati in momenti diversi. A resta scollegato in laboratorio tra i backup e B torna in un secondo edificio.](../../../assets/diagrams/backup/copy-locations.svg)

Usa A ogni sera, espellilo e stacca il cavo. Tieni B cifrato e scollegato in un altro edificio. Una volta alla settimana lascia A scollegato, ritira B, controlla quale disco hai montato, esegui il backup, verificalo e riporta B fuori sede. Durante quella visita un incendio potrebbe distruggere tutte e tre le copie. Segna questo intervallo oppure organizza lo scambio con un altro supporto fuori sede già verificato se ti serve una copertura continua. Le istruzioni di sblocco devono restare raggiungibili anche se perdi il laboratorio.

La sincronizzazione può propagare una modifica accidentale. Un mirror RAID può reggere il guasto di un disco e replicare una cancellazione su entrambi. Gli snapshot locali permettono di risalire a una versione precedente finché il supporto è leggibile. Conta una copia solo se puoi ancora leggerla dopo il guasto da cui dovrebbe proteggerti. Un backup montato in scrittura sulla macchina colpita resta esposto a malware ed errori dell’operatore.

## Scrivere sulla scheda quantità e tempi

Ipotizza **120 GiB** per la prima copia e **2 GiB** di nuovi dati distinti al giorno. Dopo trenta giorni la stima è di 180 GiB per repository. Con un margine del 25% arrivi a **225 GiB per disco**. Serve inoltre uno spazio separato in cui ripristinare i dati. È un esempio di calcolo. Nuovi ZIM di grandi dimensioni, metadati, compressione e riuso effettivo cambiano il risultato. Misura lo spazio libero prima e dopo ciascuna copia. Conta entrambe le edizioni finché i tempi di conservazione e le prove di recupero consentono di ritirare la vecchia.

Per un guasto del disco ipotizza un **RPO di 24 ore**, ossia l’intervallo massimo di modifiche che puoi perdere, e un **RTO di quattro ore** per la condivisione. Il secondo intervallo parte dall’interruzione e termina quando un altro dispositivo riesce di nuovo a leggere **e scrivere**. Una copia giornaliera riuscita può rispettare il primo obiettivo. Se perdi l’edificio e hai solo la copia settimanale, puoi perdere fino a sette giorni di lavoro e devi mettere in conto il viaggio per ritirarla. Una copia saltata o illeggibile allunga i tempi. Annota le date effettive dell’ultima verifica di A e B.

Lascia la scheda nel kit. Scrivi su quale disco e in quale revisione ritroveresti la distinta di mercoledì, dove l’operatore può recuperare la password e quando hai provato il ripristino da ciascuna copia. Poi [recupera la vecchia distinta dal repository cifrato](encrypted-incremental-backups.md), [controllane i byte](data-integrity-long-term-preservation.md) e [cronometra la ricostruzione del server](disaster-recovery.md). Correggi gli obiettivi in base ai tempi misurati.

*Ipotesi di pianificazione per il laboratorio. Fonte consultata il 2 dicembre 2026.*
