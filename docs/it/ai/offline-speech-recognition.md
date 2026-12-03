# Trascrivere una registrazione senza internet

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/ai/offline-speech-recognition.md) · [Conservare modelli e programmi](ai-model-preservation.md)

Registra un breve promemoria in cui pronunci un nome, il numero di una stanza e un orario. Alla fine lascia qualche secondo di silenzio. Userai il testo per controllare le parole e i sottotitoli per tornare al punto preciso della registrazione. Conserva l’audio originale come riferimento.

## Preparare il programma, il convertitore e il modello

Apri il terminale in una cartella locale chiamata `offline-ai`. Prepara le directory per audio originale, pesi, programma e risultati. Dopo la compilazione torna qui.

```sh
mkdir -p audio models speech work output
```

1. **Procurati il programma.** L’esempio usa **whisper.cpp v1.8.2**, un’implementazione locale di Whisper. Su macOS o Linux scarica l’archivio dei sorgenti della release finché sei connesso. Con CMake, un compilatore C/C++ e uno strumento di build compatibile già disponibili, esegui i comandi sotto dalla directory dei sorgenti estratti. Usa una cartella di build nuova. I comandi preparano una versione per CPU e chiedono a CMake di collegare staticamente le librerie del progetto. Copia `build-cpu/bin/whisper-cli` in `speech/` nella tua cartella `offline-ai`. Da lì verifica `./speech/whisper-cli --help`. La release offre anche un archivio di eseguibili Windows x64. I comandi della guida sono per macOS e Linux. [Sorgenti e archivi Windows della release](https://github.com/ggml-org/whisper.cpp/releases/tag/v1.8.2) · [Compilazione e memoria indicata](https://github.com/ggml-org/whisper.cpp/blob/v1.8.2/README.md)

```sh
cmake -S . -B build-cpu -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF \
  -DGGML_NATIVE=OFF -DGGML_METAL=OFF -DGGML_OPENMP=OFF -DWHISPER_BUILD_TESTS=OFF
cmake --build build-cpu --config Release --target whisper-cli
```

2. **Scarica i pesi multilingue.** Dalla pagina della revisione indicata salva `ggml-base.bin` in `models/`. Il file da 147.951.465 byte è la conversione per whisper.cpp del modello multilingue **base**. Per base il progetto indica circa 388 MB di memoria, una stima del progetto che esclude il resto del sistema. La variante `base.en` è solo per l’inglese. Usa base multilingue per una registrazione italiana o per una copia destinata a chi usa entrambe le lingue. Questi pesi GGML si aprono con whisper.cpp. La chat usa un modello e un programma diversi. Conserva la scheda del modello, la licenza MIT dei pesi OpenAI e l’avviso MIT separato di whisper.cpp. Il file convertito è disponibile senza approvazione preventiva. [Modello convertito e impronta](https://huggingface.co/ggerganov/whisper.cpp/blob/5359861c739e955e79d9a303bcbc70fb988958b1/ggml-base.bin) · [Scheda della conversione](https://huggingface.co/ggerganov/whisper.cpp/blob/5359861c739e955e79d9a303bcbc70fb988958b1/README.md) · [Licenza OpenAI](https://github.com/openai/whisper/blob/main/LICENSE) · [Licenza di whisper.cpp](https://github.com/ggml-org/whisper.cpp/blob/v1.8.2/LICENSE)

```sh
shasum -a 256 -c <<'SUM'
60ed5bc3dd14eea856493d334349b405782ddcaf0028d4b5df4088345fba2efe  models/ggml-base.bin
SUM
```

3. **Prepara il convertitore audio.** Serve una versione locale di FFmpeg capace di decodificare il formato del registratore e produrre `pcm_s16le`. Le opzioni dell’esempio sono documentate per **FFmpeg 8.0.1**. Annota l’output di `ffmpeg -version`, la configurazione di compilazione e il percorso restituito da `command -v ffmpeg`. Per il ripristino conserva il pacchetto completo compatibile con la macchina e le librerie dei codec da cui dipende. Il sito di FFmpeg rimanda ai download per le diverse piattaforme. La licenza dipende dalla build e dall’eventuale inclusione di componenti GPL. Se hai già un WAV PCM mono a 16 kHz con campioni a 16 bit con segno, copialo in `work/memo.wav` e passa alla trascrizione. [Download di FFmpeg](https://ffmpeg.org/download.html) · [Opzioni della versione indicata](https://github.com/FFmpeg/FFmpeg/blob/n8.0.1/doc/ffmpeg.texi) · [Licenze delle build](https://ffmpeg.org/legal.html)

## Convertire e trascrivere una nuova registrazione senza rete

Disattiva Wi-Fi e tethering e scollega Ethernet. Esporta una registrazione effettivamente presente sul dispositivo. Ascoltala in locale e salvala in `audio/` con il nome `memo.m4a`, oppure usa il suo percorso reale. Da `offline-ai` converti la prima traccia audio nel formato WAV previsto. `-n` protegge un WAV già esistente. Per un’altra registrazione cambia il nome di base in tutti i passaggi, compreso il prefisso dei risultati.

```sh
ffmpeg -n -i audio/memo.m4a -map 0:a:0 -ac 1 -ar 16000 \
  -c:a pcm_s16le work/memo.wav
```

Ascolta `work/memo.wav` e controllane lingua e durata. Esegui il riconoscimento nella lingua parlata. Usa `-l it` per l’italiano o `-l en` per l’inglese. Il modello multilingue accetta anche `-l auto` per il rilevamento automatico, meno affidabile su un frammento molto breve. Lascia disattivata la traduzione per ottenere il testo nella lingua originale. La modalità di traduzione di Whisper ha come lingua di arrivo l’inglese. [Opzioni di whisper-cli](https://github.com/ggml-org/whisper.cpp/blob/v1.8.2/examples/cli/cli.cpp) · [Scheda di Whisper](https://github.com/openai/whisper/blob/main/model-card.md)

```sh
./speech/whisper-cli -ng -m models/ggml-base.bin -f work/memo.wav \
  -l it -otxt -osrt -of output/memo
```

Apri **`output/memo.txt`** per leggere il testo e **`output/memo.srt`** per i segmenti numerati con i relativi intervalli di tempo. A `-of` si passa il prefisso senza estensione. In un lettore che supporta i sottotitoli apri il WAV, carica l’SRT e riascolta il segmento con il numero della stanza. I tempi indicano dove cercare, con una precisione limitata al segmento. Questa procedura non identifica chi sta parlando.

![Forma d’onda di quattro secondi con due tratti di parlato. Due segmenti SRT condividono la stessa scala temporale, con silenzio tra le frasi e alla fine.](../../../assets/diagrams/ai/subtitle-timing.svg)

*Tempi illustrativi. Riascolta la fine di ogni segmento e la pausa prima del successivo.*

## Scegliere che cosa conservare

Verifica nome, numero della stanza e orario sulla registrazione. Riascolta anche il silenzio finale. Se nei sottotitoli compaiono parole che non senti, segnalale come incerte o rimuovile da una copia corretta. Whisper può produrre frasi plausibili anche in presenza di rumore o silenzio. La precisione varia con lingua, accento, microfono e sovrapposizione delle voci. Conserva originale, trascrizione grezza e correzioni in file distinti. Per un audio privato scegli cartelle senza sincronizzazione cloud. Il programma da terminale elabora il file senza account di trascrizione e senza aprire un servizio di rete. [Limiti di Whisper](https://github.com/openai/whisper/blob/main/model-card.md)

**Per il ripristino**, conserva eseguibile, modello, avvisi di licenza, FFmpeg con le sue dipendenze, breve registrazione originale, comandi e testo verificato. Su un secondo computer controlla le impronte e il percorso del convertitore ripristinato, converti di nuovo l’originale con un altro nome e trascrivilo senza rete. Se il WAV non si sente, parti dalla traccia di ingresso e dal convertitore. Se si sente ma il riconoscimento fallisce, verifica pesi, memoria e librerie. Se l’italiano è scorrevole ma il contenuto è sbagliato, torna all’audio prima di correggere il testo. [Ripristinare la copia completa](ai-model-preservation.md#ripristinare-su-un-altro-computer)

*Fonti consultate il 1° dicembre 2026. Comandi e dati dei file verificati sulla documentazione, senza installazioni o esecuzione dei modelli. Le prove senza rete sono da eseguire sul proprio computer.*
