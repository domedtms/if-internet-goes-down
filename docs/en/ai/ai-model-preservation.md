# Keep a model you can restore offline

[Project home](../../../README.md) · [Italiano](../../it/ai/ai-model-preservation.md) · [Run the local assistant](local-ai-assistants.md)

Imagine replacing the laptop after the model’s download page has moved. You need to answer three questions from the backup alone. Which edition did you save? Can your replacement machine open it? Can you trace its license and the files used to produce an answer? Build the kit around one working command, then rehearse that command from a separate copy.

## Select one immutable edition

On Hugging Face, open **Files and versions** and its commit history. Select a commit and the specific weight file at that commit. Save the repository ID, full commit hash, exact filename, byte count, SHA-256, license and download date. A URL containing `main` follows later edits. The example uses Qwen’s own GGUF distribution and its 40-character revision. That revision contains several quantizations. Only Q4_K_M is needed for the chat example. [Pinned file list](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/tree/91cad51170dc346986eccefdc2dd33a9da36ead9) · [Hugging Face download guide](https://huggingface.co/docs/huggingface_hub/guides/download)

Starting in a fresh `offline-ai` directory, this **connected preparation step** downloads about 1.12 GB plus two small text files. If you already saved the exact GGUF in the assistant guide, keep it, save the model card and license beside your records and skip to the checksum.

```sh
revision=91cad51170dc346986eccefdc2dd33a9da36ead9
base="https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/$revision"
model=qwen2.5-1.5b-instruct-q4_k_m.gguf
mkdir -p models records/qwen-chat
curl -fL "$base/$model" -o "models/$model" &&
  curl -fL "$base/README.md" -o records/qwen-chat/README.md &&
  curl -fL "$base/LICENSE" -o records/qwen-chat/LICENSE
```

## Verify the download

Qwen’s file page identifies the object as **1,117,320,736 bytes** and publishes its SHA-256. From the same directory, run the check below. On Linux, `sha256sum` can replace `shasum -a 256` in all the commands on this page. Expect the model filename followed by `OK`. If it differs, check for a partial download, another quantization or a tiny Git LFS pointer in place of the weights. Keep the suspect file apart from your verified copy. [Publisher’s file record](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf)

```sh
shasum -a 256 -c <<'SUM'
6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e  models/qwen2.5-1.5b-instruct-q4_k_m.gguf
SUM
```

## Complete the kit

| Item | What to keep and why |
| --- | --- |
| Model and interpretation | For this llama.cpp chat workflow, keep the selected GGUF, the model card and the license. The runtime reads the supported architecture, tensors and tokenizer metadata and uses a chat template to format turns. Save any template override or adapter you actually use. GGUF is a container with variable metadata. Compatibility depends on the architecture, tensor types and runtime build. [GGUF format](https://huggingface.co/docs/hub/gguf) · [Qwen model card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/README.md) |
| A model in its original format | If you plan to use a Transformers checkpoint later, preserve a complete pinned snapshot for **that** loader. Inspect its file list for configuration, every weight shard and its index, tokenizer data and special tokens, chat template, generation configuration and any required processor or reviewed custom code. Keep the matching software environment. A GGUF conversion alone cannot recreate that source snapshot. [Original Qwen checkpoint files](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/main) |
| Runtime and dependencies | Keep the downloaded llama.cpp release archive, its published digest, license notices and complete extracted tree. Record OS version, CPU architecture, backend, runtime version and exact startup command. On macOS inspect non-system libraries with `otool -L ./llama-b12774/llama-cli`. On Linux use `ldd ./llama-b12774/llama-cli` on the trusted release. Check backend libraries too. Preserve compatible offline packages for missing libraries or drivers, with their own dependencies. A package-manager command written on paper will not supply those files. [llama.cpp release](https://github.com/ggml-org/llama.cpp/releases/tag/b12774) · [MIT runtime license](https://github.com/ggml-org/llama.cpp/blob/171527522610996f5f0acf12334e185156ca8f44/LICENSE) |
| Task-specific files | For [document search](offline-document-intelligence.md), include both models, originals, text extracts, index, search script and a usable Python 3 interpreter. For [transcription](offline-speech-recognition.md), include the Whisper model, executable, audio converter and a short recording you can check. Save local copies of these instructions and a sample with a known answer. |

The example model carries **Apache-2.0**. Keep the license and any applicable notices with copies. Other publishers may require individual approval before download or set different redistribution terms. Secure access while connected and check the actual revision’s terms before sharing. Leave account tokens and credentials out of the kit. [Qwen license](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/91cad51170dc346986eccefdc2dd33a9da36ead9/LICENSE) · [Hugging Face gated access](https://huggingface.co/docs/hub/models-gated)

## Restore on another computer

1. Close the programs using the kit. From the **parent** of `offline-ai`, create a versioned archive and a checksum for the whole archive. Use a fresh name for each edition. Include the runtime tree with its executable permissions and internal symlinks. Replace links pointing outside the kit with the actual required files or packages before packing. Store a copy on a separate drive and keep the expected archive digest in another trusted location.

```sh
tar -czf offline-ai-01.tar.gz offline-ai &&
  shasum -a 256 offline-ai-01.tar.gz > offline-ai-01.tar.gz.sha256
```

2. On the replacement computer, create a new empty directory and place the archive and checksum there. Disconnect all network interfaces. Compare the digest in the checksum file with your trusted record, then run these commands from that directory. A match verifies the transferred bytes relative to the record you kept.

```sh
shasum -a 256 -c offline-ai-01.tar.gz.sha256 &&
  tar -xzf offline-ai-01.tar.gz
```

3. Enter the restored `offline-ai` folder, repeat the model checksum check, run the **restored** executable by its relative path and try the [handover note](local-ai-assistants.md#try-a-conversation-with-the-network-disconnected) with a new time. Unmount the original drive first so a missing dependency cannot be borrowed from it. A spare machine with the intended OS and architecture is the strongest rehearsal. A fresh folder on the original laptop only verifies relocation with the existing system libraries. If launch fails, record the missing component, add it while connected and rehearse a new archive before retiring the old one.

*Sources checked on 1 December 2026. Runtime references reviewed on 3 December 2026. Commands and file records were reviewed without installing software or running the models. The offline checks are for your machine.*
