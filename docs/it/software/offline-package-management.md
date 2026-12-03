# Reinstallare le dipendenze di un progetto senza rete

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/software/offline-package-management.md)

Un progetto converte appunti Markdown in HTML. Hai già salvato i sorgenti e l’elenco delle dipendenze. Per sapere se bastano, parti da una cartella vuota e prova a trasformare `# Kit` in `<h1>Kit</h1>` usando solo i file del backup. Puoi fare la prova in Python o in Node.js. I due esempi sono indipendenti e ciascuno richiede una cartella di lavoro sacrificabile.

## Python · conservare le wheel indicate nel lock

Usa CPython **3.12** con `venv`, `ensurepip` e pip funzionanti sul sistema di destinazione. Su Ubuntu prepara in anticipo il supporto `python3-venv` corrispondente. Sul PC di preparazione annota `python3 --version`, `python3 -m pip --version` e l’output di `python3 -m pip debug --verbose`. Usa una macchina equivalente a quella del ripristino. Le due wheel dell’esempio riportano `py3-none-any`. Una wheel nativa può richiedere un’implementazione e un’ABI Python specifiche, una certa CPU, un sistema operativo e una libc compatibili. In quel caso prepara e prova una raccolta distinta per ciascuna piattaforma. [Selezione della piattaforma con pip download](https://pip.pypa.io/en/stable/cli/pip_download/)

![Il progetto richiede markdown-it-py, che a sua volta richiede mdurl. Per ciascuno dei due pacchetti fissati nel lock c’è una wheel nella cartella offline.](../../../assets/diagrams/software/wheelhouse.svg)

*Schema delle dipendenze di questo esempio, senza extra opzionali.*

Salva il testo seguente come `requirements.lock`. L’installazione base di `markdown-it-py` richiede `mdurl`. Ogni SHA-256 viene dalla scheda PyPI della **wheel** di quella release. L’archivio dei sorgenti ha un’altra impronta. Per un progetto tuo fissa le versioni di tutte le dipendenze risolte, comprese quelle introdotte dagli extra scelti o dalla piattaforma, e registra le impronte dei file approvati. L’impronta lega l’installazione a quegli specifici byte. Entrambe le release dell’esempio dichiarano la licenza MIT. Conserva i testi di licenza e gli eventuali avvisi di terze parti inclusi in ciascuna wheel. [Release del parser](https://pypi.org/project/markdown-it-py/4.3.0/) · [Release di mdurl](https://pypi.org/project/mdurl/0.1.2/) · [Controllo delle impronte con pip](https://pip.pypa.io/en/stable/topics/secure-installs/)

```text
markdown-it-py==4.3.0 --hash=sha256:7aa1511a46c39138de78d9eba92ce47e63124d8003fc98b3a351909e04239efa
mdurl==0.1.2 --hash=sha256:84008a41e51615a49fc9966191ff91509e3c40b939176e643fd50a5c2196b8f8
```

Con la rete disponibile, esegui il comando accanto al lock. Devi trovare due file `.whl`. Se manca una wheel compatibile, fermati qui. Costruiscila e verificala sulla piattaforma prevista finché hai rete, con compilatore, header e dipendenze di build, oppure scegli una piattaforma supportata. Aggiorna il lock con l’impronta del file verificato e riprova.

```sh
mkdir wheels && python3 -m pip download --only-binary=:all: \
  --require-hashes --dest wheels -r requirements.lock
```

Trasferisci `wheels/` e `requirements.lock` in una cartella nuova. Scollega la rete e smonta il disco di preparazione. Da quella cartella crea un ambiente virtuale, installa le dipendenze e prova la conversione. `--no-cache-dir` impedisce che una vecchia cache di pip nasconda un file mancante. `pip check` deve confermare la coerenza delle dipendenze e l’ultimo comando deve stampare `<h1>Kit</h1>`. Su un altro computer ricrea l’ambiente virtuale. [pip install](https://pip.pypa.io/en/stable/cli/pip_install/)

```sh
python3 -m venv .venv &&
  .venv/bin/python -m pip install --no-cache-dir --no-index --find-links=./wheels \
    --only-binary=:all: --require-hashes -r requirements.lock &&
  .venv/bin/python -m pip check &&
  .venv/bin/python -c 'from markdown_it import MarkdownIt; print(MarkdownIt().render("# Kit").strip())'
```

## npm · preparare una cache dedicata e provare una nuova installazione

Usa una coppia compatibile di **Node.js 24 LTS e npm 11**. Annota le versioni esatte con `node -v` e `npm -v`, poi la piattaforma con `node -p 'process.platform + " " + process.arch'`. Conserva la distribuzione Node corrispondente. Parti da una cartella vuota sulla piattaforma prevista. Con la rete attiva crea il progetto di prova e il suo lock. Il lock fissa il parser e le sue dipendenze, fra cui `linkify-it`. Per un’applicazione esistente usa i suoi `package.json` e `package-lock.json` già verificati, i sorgenti dei workspace e la configurazione npm del progetto. [Markdown-it](https://github.com/markdown-it/markdown-it) · [Versioni di Node](https://nodejs.org/en/about/previous-releases)

```sh
mkdir project npm-cache && cd project &&
  npm init -y &&
  npm install --package-lock-only --save-exact --ignore-scripts --no-audit --no-fund markdown-it@15.0.3
```

**`npm ci` elimina il `node_modules` già presente nel progetto di destinazione.** Controlla `pwd` e la presenza di entrambi i manifesti prima di ogni esecuzione. Lavora sulla copia sacrificabile `project`. Con la rete ancora attiva, popola la cache adiacente con le stesse opzioni d’installazione che userai al ripristino e prova la conversione. `npm cache verify` controlla le voci presenti. La completezza della copia si verifica nel passaggio successivo. [npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci/) · [Cache npm](https://docs.npmjs.com/cli/v11/commands/npm-cache/)

```sh
npm ci --cache ../npm-cache --include=dev --include=optional --no-audit --no-fund &&
  npm cache verify --cache ../npm-cache &&
  printf '# Kit\n' | ./node_modules/.bin/markdown-it
```

Sul computer di ripristino ricrea le due cartelle affiancate. Copia **tutta** `npm-cache/`, compresa `_cacache`, e per questo esempio metti soltanto i due manifesti nella nuova `project/`. Parti senza `node_modules`, scollega la rete ed esegui questi comandi da `project/`. Devi ottenere la stessa intestazione HTML. Conserva la cache verificata in sola lettura e usa una copia scrivibile per le prove. npm tratta la cache come temporanea. Per un progetto da conservare a lungo, archivia anche i tarball approvati e le rispettive impronte del lock, così da poter ricostruire e riprovare la cache finché hai rete.

```sh
npm ci --offline --cache ../npm-cache --include=dev --include=optional --no-audit --no-fund &&
  printf '# Kit\n' | ./node_modules/.bin/markdown-it
```

## Se l’applicazione vera continua a fallire

- **Cache incompleta o lock incoerente.** `ENOTCACHED` indica una richiesta che npm non ha potuto soddisfare. Riparti dalla copia di preparazione con identici versione di npm, registro, lock, workspace e opzioni che influenzano l’albero, come `legacy-peer-deps`. Conserva la configurazione necessaria senza credenziali. Una cache preparata su macOS può essere priva dei binari opzionali per Linux. Prova le funzioni che li usano. [Modalità offline di npm](https://docs.npmjs.com/cli/v11/using-npm/config/#offline)

- **Installazione riuscita, build fallita.** Gli script del ciclo di installazione possono contattare altri server, invocare Git o scaricare binari precompilati. `--offline` regola le richieste di npm. Scollega la rete per mettere alla prova anche i processi figli. Conserva dipendenze locali o Git, download esterni con checksum e impostazioni approvate per gli script. Gli addon nativi possono richiedere header Node compatibili, Python, make, compilatore C/C++ e librerie di sistema. `--ignore-scripts` può lasciarli inutilizzabili. Prima di archiviare il kit, esegui build e test reali con lo stesso sistema operativo, CPU e libc. [Prerequisiti di node-gyp](https://github.com/nodejs/node-gyp) · [Ripristino dell’ambiente](offline-development-environment.md)

Conserva insieme lock, archivio del runtime, pacchetti e avvisi di licenza di ogni componente. Per i pacchetti privati verifica le condizioni di accesso e copia. Tieni le credenziali fuori dal materiale distribuibile.

*Verifica del 1° dicembre 2026 sulle guide pip e npm e sui dati di release dei registri. Le installazioni delle dipendenze e le build specifiche per piattaforma restano prove da eseguire sul sistema di destinazione.*
