# Transcribe a recording without internet

[Project home](../../../README.md) · [Italiano](../../it/ai/offline-speech-recognition.md) · [Back up models and runtimes](ai-model-preservation.md)

Record a short voice memo in which you say a name, a room number and a time. Leave a few seconds of silence at the end. You will use the plain-text transcript to check what was said and a subtitle file to jump to the right part of the recording. Keep the original audio as your reference.

## Prepare the recorder, converter and model

Open a terminal in a local folder named `offline-ai`. Create the folders for the original audio, weights, executable and results. Return here after the build step.

```sh
mkdir -p audio models speech work output
```

1. **Get the runtime.** The example uses whisper.cpp **v1.8.2**, a local implementation of Whisper. On macOS or Linux, obtain the source archive from the tagged release while connected. With CMake, a C/C++ toolchain and a supported build tool already available, run the commands below from the extracted source directory. Use a fresh build directory. This selects a CPU build and asks CMake to link the project libraries statically. Copy `build-cpu/bin/whisper-cli` into `speech/` in your `offline-ai` kit. Verify `./speech/whisper-cli --help` from the kit. A Windows x64 binary archive is also listed on the release page. The shell commands here target macOS and Linux. [Tagged source and Windows archives](https://github.com/ggml-org/whisper.cpp/releases/tag/v1.8.2) · [Build guide and memory table](https://github.com/ggml-org/whisper.cpp/blob/v1.8.2/README.md)

```sh
cmake -S . -B build-cpu -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF \
  -DGGML_NATIVE=OFF -DGGML_METAL=OFF -DGGML_OPENMP=OFF -DWHISPER_BUILD_TESTS=OFF
cmake --build build-cpu --config Release --target whisper-cli
```

2. **Get the multilingual weights.** From the pinned file page download `ggml-base.bin` into `models/`. At 147,951,465 bytes, this is a whisper.cpp conversion of the multilingual **base** model. The project lists about 388 MB of memory for base, an upstream estimate rather than a measurement of your whole machine. The `base.en` variant is English-only. Use multilingual base for Italian or for a kit shared by speakers of both languages. These GGML weights go with whisper.cpp. The chat assistant uses a different model and loader. Keep the model card and the MIT license for OpenAI’s weights as well as the separate MIT notice for whisper.cpp. The pinned conversion is publicly downloadable without approval. [Converted model and checksum](https://huggingface.co/ggerganov/whisper.cpp/blob/5359861c739e955e79d9a303bcbc70fb988958b1/ggml-base.bin) · [Conversion card](https://huggingface.co/ggerganov/whisper.cpp/blob/5359861c739e955e79d9a303bcbc70fb988958b1/README.md) · [OpenAI’s license](https://github.com/openai/whisper/blob/main/LICENSE) · [whisper.cpp license](https://github.com/ggml-org/whisper.cpp/blob/v1.8.2/LICENSE)

```sh
shasum -a 256 -c <<'SUM'
60ed5bc3dd14eea856493d334349b405782ddcaf0028d4b5df4088345fba2efe  models/ggml-base.bin
SUM
```

3. **Prepare the audio converter.** Use a local FFmpeg build that can decode your recorder’s format and encode `pcm_s16le`. The example uses options documented for **FFmpeg 8.0.1**. Record `ffmpeg -version`, its build configuration and the path reported by `command -v ffmpeg`. Keep the complete compatible package and dependent codec libraries for recovery. FFmpeg links platform downloads from its site. Licensing depends on the build, including whether GPL components were enabled. A recording already in 16 kHz, mono, signed 16-bit PCM WAV can be copied to `work/memo.wav` for direct transcription. [FFmpeg downloads](https://ffmpeg.org/download.html) · [Versioned command reference](https://github.com/FFmpeg/FFmpeg/blob/n8.0.1/doc/ffmpeg.texi) · [Build licensing](https://ffmpeg.org/legal.html)

## Convert and transcribe a fresh recording offline

Disconnect Wi-Fi, Ethernet and tethering. Export a recording that is actually stored on the device. Play it from local storage and place it in `audio/` as `memo.m4a`, or substitute its real path. From `offline-ai` convert the first audio stream to the WAV format used by this workflow. `-n` protects an existing WAV. For another take use a fresh basename throughout, including the output prefix.

```sh
ffmpeg -n -i audio/memo.m4a -map 0:a:0 -ac 1 -ar 16000 \
  -c:a pcm_s16le work/memo.wav
```

Listen to `work/memo.wav` and check the language and duration. Run the recognizer in the source language. Use `-l en` for spoken English or `-l it` for spoken Italian. The multilingual model also accepts `-l auto` for detection, which can be unreliable on a short clip. Leave translation off to keep the transcription in the language spoken. Whisper’s translation task targets English. [whisper-cli options](https://github.com/ggml-org/whisper.cpp/blob/v1.8.2/examples/cli/cli.cpp) · [Whisper model card](https://github.com/openai/whisper/blob/main/model-card.md)

```sh
./speech/whisper-cli -ng -m models/ggml-base.bin -f work/memo.wav \
  -l en -otxt -osrt -of output/memo
```

Open **`output/memo.txt`** for the words and **`output/memo.srt`** for numbered, timed segments. `-of` takes a prefix without an extension. In a subtitle-capable player, open the WAV, load the SRT and replay the cue containing the room number. Segment times help locate speech but are too coarse for exact word alignment. This run does not identify speakers.

![A four-second waveform with two groups of speech. Two SRT cues share its time axis, with silence between and after them.](../../../assets/diagrams/ai/subtitle-timing.svg)

*Illustrative timing. Replay the end of each cue and the quiet interval before the next one.*

## Decide what to keep

Check the name, room number and time against the recording. Listen through the silence at the end as well. If a cue contains words you cannot hear, mark it as uncertain or remove it from an edited copy. Whisper can produce plausible text over noise or silence. Accuracy varies with the language, accent, microphone and overlapping speech. Preserve the original, the raw transcript and a separate corrected copy so edits can be traced. Keep private audio and transcripts out of cloud-synced folders. The file-based CLI needs no transcription account or network listener. [Whisper limitations](https://github.com/openai/whisper/blob/main/model-card.md)

**For recovery**, pack the executable, model, notices, FFmpeg and its dependencies, the original short memo, the commands and your checked reference. On a replacement machine, verify the hashes, check the restored converter’s path, convert the original with a new filename and transcribe offline. If the WAV fails to play, investigate the input stream and converter first. If it plays but transcription fails, check the model digest, memory and runtime libraries. If the output is fluent but wrong, replay the audio before changing the transcript. [Restore the full kit](ai-model-preservation.md#restore-on-another-computer)

*Sources checked on 1 December 2026. Commands and file records were reviewed without installing software or running the models. The offline checks are for your machine.*
