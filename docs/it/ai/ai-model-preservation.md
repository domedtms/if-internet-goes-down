# Conservare un modello per ripristinarlo senza rete

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/ai/ai-model-preservation.md) · [Avviare l’assistente locale](local-ai-assistants.md)

Dopo la sostituzione del portatile, la pagina da cui avevi scaricato il modello potrebbe essere cambiata. Dalla copia di riserva devi poter risalire all’edizione, al programma che la apre e alle condizioni d’uso. Parti da un comando che funziona sul tuo computer. La prova decisiva sarà riuscire a eseguirlo da una seconda copia, senza consultare il sito dell’editore.

## Scegliere una revisione immutabile

Su Hugging Face apri **Files and versions** e la cronologia dei commit. Seleziona un commit e, al suo interno, il file dei pesi che ti interessa. Annota l’identificativo del repository, l’hash completo del commit, il nome esatto del file, i byte, lo SHA-256, la licenza e la data del download. Un URL che contiene `main` seguirà le modifiche future. L’esempio usa la distribuzione GGUF di Qwen e una revisione identificata da 40 caratteri. Fra le diverse quantizzazioni presenti basta la Q4_K_M per la chat. [File della revisione](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/tree/91cad51170dc346986eccefdc2dd33a9da36ead9) · [Guida di Hugging Face al download](https://huggingface.co/docs/huggingface_hub/guides/download)

Apri il terminale in una cartella `offline-ai` appena creata. Questo passaggio **richiede internet** e scarica circa 1,12 GB più due file di testo. Se hai già ottenuto lo stesso GGUF con la guida all’assistente, conserva quello, salva la scheda del modello e la licenza fra i tuoi appunti e passa alla verifica.

```sh
revision=91cad51170dc346986eccefdc2dd33a9da36ead9
base="https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/$revision"
model=qwen2.5-1.5b-instruct-q4_k_m.gguf
mkdir -p models records/qwen-chat
curl -fL "$base/$model" -o "models/$model" &&
  curl -fL "$base/README.md" -o records/qwen-chat/README.md &&
  curl -fL "$base/LICENSE" -o records/qwen-chat/LICENSE
```

## Verificare il download

La pagina di Qwen riporta **1.117.320.736 byte** e l’impronta SHA-256 del file. Esegui il controllo dalla stessa cartella. Su Linux puoi sostituire `shasum -a 256` con `sha256sum` in tutti i comandi della guida. Accanto al nome del file deve comparire `OK`. Se la verifica fallisce, controlla di aver completato il download e scelto la quantizzazione giusta. Un file di pochi byte potrebbe essere un puntatore Git LFS. Tieni il file sospetto separato dalla copia verificata. [Scheda del file e impronta pubblicata](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf)

```sh
shasum -a 256 -c <<'SUM'
6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e  models/qwen2.5-1.5b-instruct-q4_k_m.gguf
SUM
```

## Completare la copia

| Elemento | Che cosa conservare e perché |
| --- | --- |
| Modello e istruzioni per interpretarlo | Per questa chat con llama.cpp conserva il GGUF scelto, la scheda e la licenza. Il programma legge architettura, tensori e metadati del tokenizer e usa un template per formattare i turni della chat. Salva eventuali template personalizzati o adattatori in uso. Il formato GGUF ammette metadati diversi. La compatibilità dipende dall’architettura, dai tipi dei tensori e dalla versione del programma. [Formato GGUF](https://huggingface.co/docs/hub/gguf) · [Scheda Qwen](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/README.md) |
| Modello nel formato di origine | Se vuoi usare anche il checkpoint Transformers, conserva una copia completa di una revisione fissata per **quel** programma. Cerca la configurazione, tutte le parti dei pesi e il relativo indice, il tokenizer e i token speciali, il template di chat, la configurazione di generazione e gli eventuali preprocessori o file di codice personalizzato che hai esaminato. Conserva anche l’ambiente software compatibile. Dal solo GGUF non puoi ricostruire la distribuzione originale. [File del checkpoint Qwen](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/main) |
| Programma e dipendenze | Conserva l’archivio della release di llama.cpp, la sua impronta pubblicata, gli avvisi di licenza e la cartella estratta completa. Annota sistema operativo, architettura, backend di calcolo, versione del programma e comando di avvio. Su macOS esamina le librerie con `otool -L ./llama-b12774/llama-cli`. Su Linux usa `ldd ./llama-b12774/llama-cli` sulla release di provenienza verificata. Controlla anche le librerie dei backend. Per librerie o driver mancanti conserva i pacchetti compatibili da installare offline, incluse le loro dipendenze. Durante un’interruzione il solo comando del gestore di pacchetti non basta. [Release di llama.cpp](https://github.com/ggml-org/llama.cpp/releases/tag/b12774) · [Licenza MIT del programma](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/LICENSE) |
| File necessari per il tuo lavoro | Per la [ricerca nei documenti](offline-document-intelligence.md) servono entrambi i modelli, gli originali, gli estratti, l’indice, lo script e un interprete Python 3 funzionante. Per la [trascrizione](offline-speech-recognition.md) conserva modello Whisper, eseguibile, convertitore audio e una registrazione breve che sai controllare. Salva anche queste istruzioni in locale e un esempio di cui conosci la risposta. |

Il modello dell’esempio ha licenza **Apache-2.0**. Conserva il testo della licenza e gli eventuali avvisi applicabili insieme alle copie. Altri editori richiedono l’approvazione del singolo utente prima del download o applicano condizioni diverse alla redistribuzione. Ottieni l’accesso finché sei connesso e controlla i termini della revisione prima di condividerla. Tieni credenziali e token di accesso fuori dall’archivio. [Licenza Qwen](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/LICENSE) · [Accesso ai modelli soggetti ad approvazione](https://huggingface.co/docs/hub/models-gated)

## Ripristinare su un altro computer

1. Chiudi i programmi che stanno usando i file. Dalla cartella che **contiene** `offline-ai` crea un archivio e calcola l’impronta dell’intero contenuto compresso. Usa un nome nuovo per ogni edizione. Il formato tar conserva i permessi di esecuzione e i collegamenti simbolici interni. Se un collegamento punta fuori dalla cartella, procurati prima i file o i pacchetti a cui rimanda. Metti una copia su un disco separato e conserva l’impronta attesa anche in un secondo luogo fidato.

```sh
tar -czf offline-ai-01.tar.gz offline-ai &&
  shasum -a 256 offline-ai-01.tar.gz > offline-ai-01.tar.gz.sha256
```

2. Sul computer di destinazione crea una cartella vuota e copiaci archivio e file di checksum. Scollega tutte le connessioni di rete. Confronta l’impronta nel file di checksum con la tua annotazione fidata, quindi esegui questi comandi dalla nuova cartella. La corrispondenza conferma che i byte trasferiti sono quelli registrati.

```sh
shasum -a 256 -c offline-ai-01.tar.gz.sha256 &&
  tar -xzf offline-ai-01.tar.gz
```

3. Entra nella cartella `offline-ai` appena estratta, ripeti il controllo dei pesi, avvia l’eseguibile **ripristinato** dal suo percorso relativo e prova l’[appunto per il cambio turno](local-ai-assistants.md#provare-una-conversazione-a-rete-scollegata) con un orario diverso. Scollega prima il disco di origine per evitare che fornisca una dipendenza mancante. La prova più significativa si fa su una seconda macchina con il sistema e il processore previsti. Una cartella nuova sullo stesso portatile verifica lo spostamento con le librerie di sistema già disponibili. Se manca un componente, annotalo, recuperalo quando torna la rete e prova il nuovo archivio prima di ritirare il precedente.

*Fonti consultate il 1° dicembre 2026. Riferimenti al runtime ricontrollati il 3 dicembre 2026. Comandi e dati dei file verificati sulla documentazione, senza installazioni o esecuzione dei modelli. Le prove senza rete sono da eseguire sul proprio computer.*
