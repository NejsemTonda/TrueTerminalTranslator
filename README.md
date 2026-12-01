# translator

Offline Czech ⇄ English dictionary for the terminal, with fish tab-completion.
Single words are looked up in a local dictionary; multi-word input is translated
as a sentence with [Argos Translate](https://github.com/argosopentech/argos-translate).

## Usage

```sh
./main -f cs -t en účet          # dictionary lookup
./main -f en -t cs account
./main -f en -t cs good morning  # several words → sentence translation (Argos)
./main --pairs                   # list available language pairs
```

Output is colored on a TTY; set `NO_COLOR` or pipe it for plain text.

## Setup

### 1. Build the dictionary

The dictionary data comes from the Android app *Czech-English offline dict*
(dic-o.com). Put the APK in the project root and run:

```sh
python3 build_dict.py [path/to/app.apk]
```

This writes `data/cs-en.tsv` and `data/en-cs.tsv` (`word<TAB>trans1|trans2|...`).
Any other `data/<from>-<to>.tsv` file in the same format adds a new language pair.

### 2. Sentence translation (optional)

```sh
python3 -m venv venv
venv/bin/pip install argostranslate
venv/bin/argospm update
venv/bin/argospm install translate-cs_en
venv/bin/argospm install translate-en_cs
```

`main` re-executes itself inside `./venv` automatically when argostranslate
isn't importable from the current Python.

### 3. Fish completion (optional)

```sh
ln -s $PWD/main.fish ~/.config/fish/conf.d/translator.fish
```

Completes `-f`/`-t` languages and dictionary words (with a translation preview).

## Files

| File            | Purpose                                         |
|-----------------|-------------------------------------------------|
| `main`          | CLI: lookup, sentence translation, completions  |
| `build_dict.py` | Extracts the dictionary from the APK into `data/` |
| `main.fish`     | Fish shell completion                           |
| `data/`         | Generated dictionary TSVs (not committed)       |
