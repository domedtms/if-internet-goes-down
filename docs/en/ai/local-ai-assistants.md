# Run a writing assistant without internet

[Project home](../../../README.md) · [Italiano](../../it/ai/local-ai-assistants.md) · [Back up the model and runtime](ai-model-preservation.md)

Give the assistant a short handover note and ask it to turn the note into a checklist. You can judge the result even during an outage because every name, time and instruction should be traceable to a sentence you supplied. The setup below runs Qwen2.5-1.5B-Instruct with **llama.cpp b12774** from a terminal on macOS or Linux.

## Prepare the computer while connected

1. Open a terminal in a fresh local folder named `offline-ai` outside cloud-synced storage. All relative paths start here. Release v1.1.0 points to the b12774 archives. Choose the Apple silicon build (macOS deployment target 13.3) or the x86-64 Ubuntu build (built on 22.04) to match your machine. [Stable release](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.0) · [Archives and SHA-256](https://github.com/ggml-org/llama.cpp/releases/tag/b12774)

   Before extracting, run `shasum -a 256 ARCHIVE` on macOS or `sha256sum ARCHIVE` on Linux, substituting the downloaded filename. Compare the result with its published SHA-256 below.

   ```text
   llama-b12774-bin-macos-arm64.tar.gz
   70311c4751ed3221e63f47769327dd088d7400f76dcfb81c66ec843db165814d
   llama-b12774-bin-ubuntu-x64.tar.gz
   ab5837cca2317cfb7ecb5f85b550934e7355cd9df74cdde6e106581457034dbb
   ```

   If you already use GitHub CLI, you can also verify the publisher’s attestation while connected with `gh attestation verify ARCHIVE --repo ggml-org/llama.cpp`. After a successful checksum check, extract the complete archive here. Keep the libraries beside the executables in `llama-b12774/`. Run `./llama-b12774/llama-cli --version` and record the result. If upgrading a kit, keep its verified weights and repeat the restore test with the new runtime.

2. In `models/` save **one** file from Qwen’s pinned revision, `qwen2.5-1.5b-instruct-q4_k_m.gguf`. On the linked file page choose the download action. The filename matters on a case-sensitive filesystem. Verify it against the publisher’s SHA-256 using the [model preservation guide](ai-model-preservation.md#verify-the-download). The model is Apache-2.0 and publicly downloadable. The runtime has its own MIT license. [Qwen file and hash](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf) · [Model license](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/LICENSE) · [Runtime license](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/LICENSE)

Use model files from a known publisher and verify their digest before loading them. This build includes an upstream fix for a memory-safety flaw in the GGUF reader. [GGUF security advisory](https://github.com/ggml-org/llama.cpp/security/advisories/GHSA-3p4r-fq3f-q74v)

**Budget for the conversation as well as the weights.** Q4_K_M uses mixed quantization to reduce the number of bits used for many weights. Qwen lists 1.12 GB for this edition and 3.56 GB for FP16. Both consume additional working memory for computation and for the conversation’s key/value cache. As a planning estimate, start with an 8 GB computer, several GB free and a short context. This is neither a measured minimum nor a speed estimate. The command keeps model layers on the CPU, so it requires no dedicated VRAM. Offloading layers to a discrete GPU uses its VRAM. On Apple silicon the CPU and GPU share physical memory. [Published file sizes](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/tree/91cad51170dc346986eccefdc2dd33a9da36ead9) · [Context and GPU options](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/common/arg.cpp)

## Try a conversation with the network disconnected

Close any previous session, unplug Ethernet and turn off Wi-Fi and tethering. Run the following in `offline-ai`. The local filename selects the weights, `--offline` disables remote model fetching, and `-c 2048` sets the token budget shared by the conversation and reply. With a local model, the terminal client starts its own HTTP server on a temporary loopback port by default. Local programs can reach it until you exit. [llama.cpp options](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/common/arg.cpp) · [Local server used by the CLI](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/tools/cli/cli-server.h) · [Qwen model card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/README.md)

```sh
./llama-b12774/llama-cli --offline -m models/qwen2.5-1.5b-instruct-q4_k_m.gguf \
  -ngl 0 -c 2048 -n 192
```

At the prompt, enter this sample in one line.

> Handover note: Mira collects the spare key from cabinet C at 16:40. The caretaker locks the side door at 17:00. Give me a two-item checklist and preserve the names and times.

Check both times and who locks the door. Now ask **“What is the cabinet combination?”** The note supplies none. A plausible number is an invented answer. Change the cabinet and time in a **fresh** session and repeat. This checks a new prompt after a cold start and gives you a small accuracy check you can repeat after moving the kit. Exit with `/exit`. For questions that depend on a manual, use [local document search](offline-document-intelligence.md) and open the cited passage.

## When the session fails

| What you see | What to check |
| --- | --- |
| The loader reports a missing library or an incompatible executable | Confirm the OS and CPU architecture, restore the entire extracted release, then check `--version` again. A model download cannot fix a loader error. |
| The model will not load or the computer starts swapping | Verify the file digest. Close memory-heavy programs, keep `-ngl 0` and try `-c 1024`. Shorten the note to leave room for the reply. If it still fails, record the loader message before choosing another model. |
| The answer invents details or loses earlier instructions | Start a new session, give a shorter source passage, and compare the output sentence by sentence. An offline model has no live timetable, current forecast or independent way to check a claim. |

Use an ordinary local terminal for private notes. Third-party interfaces, cloud models, telemetry in a wrapper, terminal recording and folder sync have their own settings. For the disconnected check, close those programs and use local storage. The separate embedding service in the document guide listens on loopback only. Keep the complete working kit for a [disconnected restore](ai-model-preservation.md#restore-on-another-computer).

*Sources checked on 1 December 2026. Runtime references reviewed on 3 December 2026. Commands and file records were reviewed without installing software or running the models. The offline checks are for your machine.*
