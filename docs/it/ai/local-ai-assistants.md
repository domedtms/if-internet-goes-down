# Usare un assistente di scrittura senza internet

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/ai/local-ai-assistants.md) · [Conservare il modello e il programma](ai-model-preservation.md)

Hai un appunto per il cambio turno e vuoi ricavarne una lista di cose da fare. Puoi controllare il risultato anche a rete scollegata, perché ogni nome, orario e incarico deve risalire a una frase dell’appunto. Per questa prova bastano un terminale su macOS o Linux, **llama.cpp b12774** e il modello Qwen2.5-1.5B-Instruct.

## Preparare il computer finché c’è rete

1. Apri un terminale in una nuova cartella locale `offline-ai`, fuori dalle cartelle sincronizzate con il cloud. Tutti i percorsi relativi partono da qui. La release v1.1.0 rimanda agli archivi del build b12774. Scegli quello per Mac con chip Apple (target di compilazione macOS 13.3) o per Ubuntu x86-64 (compilato su 22.04) in base alla macchina. [Release stabile](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.0) · [Archivi e SHA-256](https://github.com/ggml-org/llama.cpp/releases/tag/b12774)

   Prima di estrarre i file, esegui `shasum -a 256 ARCHIVIO` su macOS o `sha256sum ARCHIVIO` su Linux, sostituendo il nome del file scaricato. Confronta il risultato con lo SHA-256 pubblicato per quell’archivio.

   ```text
   llama-b12774-bin-macos-arm64.tar.gz
   70311c4751ed3221e63f47769327dd088d7400f76dcfb81c66ec843db165814d
   llama-b12774-bin-ubuntu-x64.tar.gz
   ab5837cca2317cfb7ecb5f85b550934e7355cd9df74cdde6e106581457034dbb
   ```

   Se usi già GitHub CLI, puoi anche verificare l’attestazione del progetto mentre sei connesso con `gh attestation verify ARCHIVIO --repo ggml-org/llama.cpp`. Se l’impronta coincide, estrai qui l’intero archivio. Lascia le librerie accanto agli eseguibili in `llama-b12774/`. Esegui `./llama-b12774/llama-cli --version` e annota il risultato. Se aggiorni un kit, conserva i pesi verificati e ripeti la prova di ripristino con il nuovo runtime.

2. In `models/` salva **un solo file** dalla revisione indicata di Qwen, `qwen2.5-1.5b-instruct-q4_k_m.gguf`. Apri la pagina del file e usa il comando di download. Rispetta maiuscole e minuscole. Confronta la sua impronta SHA-256 con quella dell’editore seguendo la [guida alla conservazione](ai-model-preservation.md#verificare-il-download). Il modello è scaricabile senza autorizzazione preventiva ed è distribuito con licenza Apache-2.0. Il programma ha licenza MIT. [File Qwen e impronta](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf) · [Licenza del modello](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/LICENSE) · [Licenza del programma](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/LICENSE)

Usa modelli di provenienza nota e verifica l’impronta prima di caricarli. Questo build include la correzione di un errore nella gestione della memoria durante la lettura dei GGUF. [Avviso di sicurezza GGUF](https://github.com/ggml-org/llama.cpp/security/advisories/GHSA-3p4r-fq3f-q74v)

**Lascia memoria libera anche per la conversazione.** La quantizzazione mista Q4_K_M riduce i bit usati per rappresentare molti dei pesi del modello. Qwen indica 1,12 GB per questa edizione e 3,56 GB per la FP16. Durante l’uso servono altra memoria per il calcolo e una cache per le chiavi e i valori della conversazione. Come stima iniziale considera un computer con 8 GB di RAM, diversi GB liberi e un testo breve. Il minimo effettivo e la velocità dipendono dalla macchina. Il comando usa la CPU per i livelli del modello e funziona senza VRAM dedicata. Se trasferisci livelli su una GPU discreta, occuperanno la sua VRAM. Sui Mac con chip Apple CPU e GPU condividono la memoria fisica. [Dimensioni pubblicate](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/tree/91cad51170dc346986eccefdc2dd33a9da36ead9) · [Opzioni per contesto e GPU](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/common/arg.cpp)

## Provare una conversazione a rete scollegata

Chiudi eventuali sessioni, scollega il cavo Ethernet e disattiva Wi-Fi e tethering. Da `offline-ai` esegui il comando qui sotto. Il percorso seleziona i pesi locali, `--offline` disattiva il recupero dei modelli da internet e `-c 2048` assegna 2048 token alla conversazione, risposta inclusa. Con un modello locale il client avvia un proprio server HTTP, per impostazione predefinita su una porta temporanea di loopback. Anche altri programmi sul computer possono raggiungerlo finché il client è aperto. [Opzioni di llama.cpp](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/common/arg.cpp) · [Server locale del client](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/tools/cli/cli-server.h) · [Scheda del modello Qwen](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/README.md)

```sh
./llama-b12774/llama-cli --offline -m models/qwen2.5-1.5b-instruct-q4_k_m.gguf \
  -ngl 0 -c 2048 -n 192
```

Scrivi questo esempio su una sola riga.

> Cambio turno: Mira ritira la chiave di scorta dall’armadio C alle 16:40. Il custode chiude la porta laterale alle 17:00. Ricava due cose da fare indicando chi se ne occupa e a che ora.

Controlla i due orari e chi deve chiudere la porta. Chiedi poi **«Qual è la combinazione dell’armadio?»**. Nell’appunto manca. Se esce un numero, l’assistente l’ha inventato. Apri una **nuova sessione**, cambia l’armadio e l’orario e riprova. La stessa prova ti servirà dopo il trasferimento su un altro computer. Per uscire digita `/exit`. Se la risposta deve venire da un manuale, usa la [ricerca nei documenti](offline-document-intelligence.md) e apri il passaggio citato.

## Interpretare i problemi più comuni

| Cosa succede | Cosa controllare |
| --- | --- |
| Manca una libreria o l’eseguibile risulta incompatibile | Verifica sistema operativo e architettura del processore, ripristina la release estratta per intero e riprova `--version`. Riscaricare i pesi lascia irrisolto un errore del caricatore. |
| Il modello non si apre o la memoria su disco rallenta tutto | Verifica l’impronta del file. Chiudi i programmi che occupano RAM, mantieni `-ngl 0` e prova `-c 1024`. Accorcia l’appunto per lasciare spazio alla risposta. Se il problema persiste, prendi nota del messaggio di errore prima di scegliere un altro modello. |
| La risposta aggiunge dettagli o perde un’istruzione | Apri una nuova sessione, fornisci un passaggio più breve e confronta le frasi con la fonte. Il modello offline non può consultare gli orari aggiornati, le previsioni di oggi o una fonte indipendente. |

Per gli appunti privati usa un terminale locale. Interfacce di terzi, modelli cloud, telemetria di un’app, registrazione del terminale e sincronizzazione dei file dipendono dai rispettivi programmi. Per la prova scollegata chiudili e usa una cartella locale. La guida ai documenti avvia un servizio separato, raggiungibile solo dallo stesso computer. Conserva l’occorrente per [ripristinare la sessione senza rete](ai-model-preservation.md#ripristinare-su-un-altro-computer).

*Fonti consultate il 1° dicembre 2026. Riferimenti al runtime ricontrollati il 3 dicembre 2026. Comandi e dati dei file verificati sulla documentazione, senza installazioni o esecuzione dei modelli. Le prove senza rete sono da eseguire sul proprio computer.*
