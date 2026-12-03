# Portare il manuale Python su un altro computer

[Pagina del progetto](../../../translations/README.it.md) · [English](../../en/software/offline-developer-documentation.md)

Un collega apre un file UTF-8 da uno script e ottiene un errore di decodifica. Sul suo portatile, senza rete, sapresti ritrovare il parametro giusto? Una copia estratta del manuale Python permette di fare la prova anche con un browser che non ha mai visitato python.org.

## Conservare un’edizione completa

Sul computer di destinazione esegui `python3 --version`. L’esempio usa CPython **3.12** su Ubuntu e il manuale inglese **3.12.16**. Fai corrispondere la serie minore e annota eventuali differenze di patch. Nella pagina di download della documentazione 3.12 scegli **HTML → .zip** e salva `python-3.12-docs-html.zip` in una cartella nuova. Il nome identifica la serie e può essere riutilizzato per un’edizione successiva. Accanto allo ZIP annota versione completa indicata in `index.html`, indirizzo di origine e data. [Download ufficiali](https://docs.python.org/3.12/download.html)

Dalla cartella del download calcola un’impronta per i trasferimenti e conservala anche in un posto fidato, separato dall’archivio. Estrai in una cartella nuova, mantenendo `_static`, gli indici e le pagine dei moduli. L’impronta permette di riconoscere quella copia dopo uno spostamento. L’affidabilità del riferimento dipende da come hai ottenuto la prima copia.

```sh
sha256sum python-3.12-docs-html.zip > docs.sha256
mkdir manual && unzip -q python-3.12-docs-html.zip -d manual
```

## Trovare una risposta nei file

Scollega la rete e apri `manual/python-3.12-docs-html/index.html` dal gestore dei file. Segui **Global module index → pathlib** e cerca `Path.read_text` nella pagina con il comando Trova del browser. Il metodo accetta `encoding`. Prova la risposta da una cartella vuota con Python 3.12. `TemporaryDirectory` tiene il file di prova separato dai tuoi appunti. Il risultato atteso è `caffè`. [Riferimento ufficiale di pathlib](https://docs.python.org/3.12/library/pathlib.html#pathlib.Path.read_text)

```sh
python3 - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as work:
    note = Path(work) / "note.txt"
    note.write_text("caffè", encoding="utf-8")
    print(note.read_text(encoding="utf-8"))
PY
```

Se la ricerca a testo libero resta vuota sotto `file://`, apri direttamente `genindex.html` o `library/pathlib.html` nella cartella estratta. Sono normali file HTML. Un segnalibro conserva l’indirizzo. La cache del browser e i dati offline di un’app web dipendono dal profilo e possono essere eliminati. Per provare la portabilità apri i file in un altro profilo o su un secondo computer.

## Conservare anche il manuale del comando installato

Per la [prova di recupero con Git](offline-development-environment.md), esegui `git --version`, poi `man -w 1 git-bundle` sul PC Ubuntu. Il percorso restituito identifica il manuale installato. Aprilo con `man 1 git-bundle`, digita `/verify`, premi Invio ed esci con `q`. Se la pagina manca, procurati finché hai rete il pacchetto della documentazione per quella versione di Git e una copia leggibile. Se hai `man`, `col` e la pagina installata, il comando seguente crea una copia di testo nella nuova cartella del kit. Aprila e cerca `verify` prima di archiviarla. Conserva con il testo la versione di Git e gli avvisi di copyright del manuale. [Manuale di git bundle](https://git-scm.com/docs/git-bundle)

```sh
MANWIDTH=80 man -P cat 1 git-bundle | col -b > git-bundle.txt
```

## Ripartire dal solo archivio

Copia su un altro supporto lo ZIP originale, `docs.sha256`, la nota sulla versione e `git-bundle.txt`. Su un secondo computer con browser e lettore ZIP, copiali in una **cartella nuova e vuota**. Smonta il primo supporto. Confronta `docs.sha256` con il riferimento indipendente. Su Linux esegui `sha256sum -c docs.sha256` in quella cartella e ripeti l’estrazione solo dopo `OK`. A rete scollegata ritrova il parametro `encoding` e la voce `verify` di Git. Se mancano gli stili, controlla `_static`. Un collegamento interrotto verso un modulo spesso indica una copia parziale.

Il manuale Python include la propria pagina di licenza. Conservala insieme agli avvisi presenti nello ZIP. La documentazione è distribuita con la PSF License Version 2. Per gli esempi di codice vale anche la Zero-Clause BSD, mentre i materiali incorporati possono avere avvisi specifici. [Licenze Python](https://docs.python.org/3.12/license.html)

*Verifica del 1° dicembre 2026. Lo ZIP ufficiale è stato copiato, controllato tramite checksum ed estratto in una nuova cartella. Su quella copia sono state verificate l’edizione e la voce locale `Path.read_text`.*
