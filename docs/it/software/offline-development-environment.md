# Ricostruire uno strumento da riga di comando da un backup Git

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/software/offline-development-environment.md)

Se domani perdi il portatile, quale parte del progetto riesci ancora a costruire? Puoi provarlo con un file di questo repository. Ripristinerai `main` da un bundle Git, creerai un’applicazione Python a partire dallo script di ricerca negli appunti e ne avvierai l’interfaccia da terminale. Servono Git, CPython **3.12** con la libreria standard e una shell POSIX. La prova entra su una chiavetta e non richiede i pesi di un modello.

## Scegliere la revisione da conservare

Parti da un clone locale completo con lo [script di ricerca](../../examples/ai/search_notes.py) sul ramo locale `main`. Finché hai rete, recupera il ramo che vuoi conservare e confronta il suo commit con quello del tuo `main` locale. Se il clone è superficiale o parziale, procurati prima un clone completo della revisione scelta. Dalla radice del repository esamina l’output seguente. Annota l’identificativo completo del commit di `main`, il nome del ramo, la versione di Git e l’indirizzo del remote originale, togliendo eventuali credenziali incorporate.

```sh
git status --short --branch --untracked-files=all
git rev-parse --is-shallow-repository
git rev-parse refs/heads/main
git submodule status --recursive
```

Dalla stessa radice crea una **nuova cartella accanto al repository**. Il comando si interrompe se esiste già un kit con quel nome. Specificando il ramo salvi tutta la cronologia raggiungibile da quel ramo. Per includere altri rami o tag, aggiungi i rispettivi riferimenti dopo `main`. Per una copia autonoma evita gli intervalli di revisioni. Un bundle incrementale può richiedere un commit già presente sul computer di destinazione. [Formato e prerequisiti del bundle](https://git-scm.com/docs/git-bundle)

```sh
mkdir ../recovery-kit &&
  git bundle create ../recovery-kit/project.bundle refs/heads/main &&
  git bundle verify ../recovery-kit/project.bundle &&
  git bundle list-heads ../recovery-kit/project.bundle
```

![Il bundle segue main lungo tre commit collegati. Le modifiche nella cartella di lavoro, il repository di un sottomodulo e gli oggetti Git LFS richiedono copie separate.](../../../assets/diagrams/software/bundle-boundary.svg)

*Cronologia illustrativa. Confronta l’identificativo accanto a `refs/heads/main` con quello che hai annotato.*

| Dove si trova il materiale da recuperare | Cosa portare |
| --- | --- |
| Cartella di lavoro e indice | Modifiche non registrate, file in staging, file ignorati e dati di prova non tracciati richiedono una copia a parte. Esamina `git diff` e `git diff --cached`. Conserva i file che servono con i permessi e, se conta, annota quali modifiche erano in staging. Controlla a parte gli input di build ignorati da Git. Escludi le credenziali. |
| Sottomoduli | Il repository principale conserva un identificativo di commit e `.gitmodules`. Per ogni sottomodulo necessario, anche annidato, crea un bundle autonomo da un riferimento che raggiunga il commit registrato. Annota percorso e bundle corrispondente. Nel repository principale ripristinato esegui `git submodule init`, clona i bundle locali nei percorsi vuoti previsti e passa in ciascuno al commit annotato. Per i moduli annidati ripeti dal rispettivo repository padre e confronta `git submodule status --recursive` con i tuoi appunti. [Sottomoduli Git](https://git-scm.com/docs/gitsubmodules) |
| Git LFS | Il puntatore basta per ricostruire l’albero Git. Per aprire il file serve anche il contenuto. Finché hai rete, recupera con Git LFS i file della revisione esatta. Conserva file, percorsi e checksum separati, oppure archivia gli oggetti LFS con gli strumenti necessari. Se il bundle contiene puntatori LFS, clona con `GIT_LFS_SKIP_SMUDGE=1` e ripristina i contenuti corrispondenti prima di aprire un file di prova. [Git LFS](https://git-lfs.com/) |
| Remote e impostazioni locali | L’`origin` del nuovo clone punta al bundle. Conserva l’indirizzo originale per quando tornerà la rete. Salva esplicitamente gli hook necessari e la configurazione locale verificata. Il bundle lascia fuori il `.git/config` originale, gli hook e i reflog. |

## Preparare strumenti che si avviino sul computer di ricambio

Per questa build Python su Ubuntu 24.04 amd64, avvia prima il computer di scorta dal [supporto verificato](offline-operating-systems.md). Annota sistema operativo, architettura, `git --version` e `python3 --version`, poi prova `python3 -m zipapp --help`. Conserva i supporti originali e i pacchetti d’installazione offline degli strumenti mancanti, con tutte le dipendenze assenti dal sistema di base. Il solo `/usr/bin/python3` dipende dalle librerie di sistema e dalla libreria standard Python. Esegui le prove sul sistema ripristinato prima di mettere via i supporti.

Per l’editor, l’archivio Linux **`.tar.gz` di VS Code** supporta la modalità portatile. Conserva archivio originale, identificativo della build, architettura, licenza e un’impronta affidabile per i trasferimenti. Estrai in una cartella nuova e crea `data/` accanto all’eseguibile `code`. Verifica i requisiti Linux indicati dal produttore per la sandbox su quel sistema e filesystem. Da lì avvia `./code` e apri un sorgente ripristinato. Porta i `.vsix` delle versioni richieste, forniti dagli editori, con le estensioni da cui dipendono e gli eventuali language server, debugger o SDK scaricati al primo uso. Nella nuova copia scegli **Estensioni → … → Installa da VSIX…** e prova offline la funzione che ti serve. Per l’esercizio seguente basta un editor di testo locale. Prima di condividere verifica le condizioni del binario Microsoft e di ogni estensione. [Modalità portatile](https://code.visualstudio.com/docs/setup/portable) · [Installazione da VSIX](https://code.visualstudio.com/docs/configure/extensions/extension-marketplace) · [Licenza di VS Code](https://code.visualstudio.com/license)

Per la [prova con npm](offline-package-management.md), un runtime concreto è `node-v24.23.0-linux-x64.tar.xz`, per Linux x64 con glibc compatibile. Conserva l’archivio e l’elenco firmato dei checksum dalla cartella della versione. Verifica la firma con le chiavi di rilascio fidate di Node, poi confronta lo SHA-256 dell’archivio con l’elenco autenticato. Estrai in una cartella nuova, metti la sua `bin/` in testa al `PATH` della shell corrente e controlla `command -v node`, `node -v` e `npm -v`. Per un progetto con codice nativo conserva anche compilatore, linker, make, header, SDK e librerie di sistema nelle versioni richieste e in pacchetti installabili sulla destinazione. Su quella macchina compila ed esegui uno dei target nativi del progetto. La build Python qui sotto non richiede un compilatore C. [File di Node 24.23.0](https://nodejs.org/dist/v24.23.0/) · [Chiavi e verifica delle release Node](https://github.com/nodejs/release-keys)

### Se al progetto serve un compilatore portatile

Per un piccolo progetto Go sullo stesso PC Linux x86-64 conserva l’archivio ufficiale `go1.27.3.linux-amd64.tar.gz`. Parti da una cartella nuova che contenga il solo archivio. Confronta l’impronta indicata qui sotto con la pagina dei download e poi estrai nella destinazione vuota. Troverai il compilatore e la libreria standard sotto la cartella locale `go/`. Conserva la licenza della distribuzione. [Download Go e impronte SHA-256](https://go.dev/dl/) · [Selezione del compilatore Go](https://go.dev/doc/toolchain)

```sh
sha256sum -c <<'SUM' && tar -xzf go1.27.3.linux-amd64.tar.gz
65efbc80fdc1fa2cd2631cad5b481777a68e8725f34e89f50fc6ac714e379b40  go1.27.3.linux-amd64.tar.gz
SUM
```

A rete scollegata, questi comandi compilano ed eseguono un programma che usa soltanto la libreria standard. L’output atteso è `kit OK`. `GOTOOLCHAIN=local` mantiene il compilatore scelto e `GOPROXY=off` disabilita il download dei moduli. Per un progetto reale conserva `go.mod`, `go.sum` e la cartella vendor completa, poi prova la sua build con `-mod=vendor`. Se il progetto usa cgo servono anche un compilatore C compatibile e le librerie native.

```sh
mkdir smoke && cd smoke &&
  printf '%s\n' 'package main' 'import "fmt"' 'func main() { fmt.Println("kit OK") }' > main.go &&
  GOTOOLCHAIN=local GOPROXY=off ../go/bin/go build -o kit-check main.go &&
  ./kit-check
```

## Ripristinare, costruire ed eseguire

Copia il bundle e l’identificativo del commit su un altro supporto. Registra separatamente lo SHA-256 del bundle e confrontalo dopo il trasferimento. In una nuova cartella con il solo `project.bundle` ripristinato, scollega la rete e smonta il disco originale. Clona esplicitamente il ramo conservato. Confronta il commit stampato con quello annotato prima di procedere.

```sh
git clone --branch main ./project.bundle restored &&
  git -C restored rev-parse HEAD &&
  git -C restored fsck --full
```

Dalla stessa cartella crea un `.pyz` usando il solo sorgente ripristinato. Quando apre l’archivio, Python esegue `__main__.py`. La cartella di build e il risultato si trovano accanto al clone, così il sorgente ripristinato rimane pulito. [Modulo zipapp di Python](https://docs.python.org/3.12/library/zipapp.html)

```sh
mkdir app &&
  cp restored/docs/examples/ai/search_notes.py app/__main__.py &&
  python3 -m zipapp app -o search-notes.pyz &&
  python3 search-notes.pyz --help
```

L’aiuto deve elencare `build` e `find`. In questa nuova cartella, senza `notes/`, esegui `python3 search-notes.pyz build`. L’errore atteso è `Place UTF-8 .txt files in notes/ first.` Hai così verificato l’avvio e un percorso applicativo dal risultato noto. Per la [ricerca completa nei documenti](../ai/offline-document-intelligence.md) servono anche testi, modelli e servizio locale. Per un progetto tuo conserva un piccolo input reale e il risultato atteso, ricostruisci dai sorgenti recuperati e confronta l’output. Se manca un eseguibile, controlla gli strumenti. Se fallisce un import, controlla le dipendenze. Se il clone è integro ma mancano i dati, torna al materiale esterno al bundle.

*Verifica del 1° dicembre 2026. Un bundle locale del progetto già integrato è stato clonato in una cartella nuova, dove è stato costruito ed eseguito l’archivio Python. Editor, compilatore nativo e installazione sul computer di ricambio restano prove separate da eseguire sul posto.*
