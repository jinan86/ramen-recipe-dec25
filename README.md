# Ramen Recipe

[![competition](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/jinan86/ramen-recipe-dec25/rank.svg)](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/jinan86/ramen-recipe-dec25/reward.svg)](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

A one-line, one-sentence recipe for the perfect bowl of ramen: a chicken,
kombu and ginger broth seasoned with shoyu-mirin tare and black-garlic oil,
thin noodles, and chashu, ajitama, scallions and yuzu kosho on top.

`main.py` (Python standard library only, no network) validates the entry —
1–200 characters, non-whitespace, UTF-8, exactly one line, one sentence,
no double or edge spaces, the required broth/noodle/tare/topping/trick
keywords, and cookable quantities/timings — then writes it to
`/output/entry.txt`, falling back to `./entry.txt` if `/output` is not
writable.

## Run

```sh
python3 main.py
```

## Local test

Ran `python3 main.py` twice from the entry directory; both runs wrote
`/output/entry.txt` and were byte-identical:

- Characters: 199 (198-character sentence plus a trailing newline)
- Bytes: 199
- MD5 (both runs): `b0199b78406ec379778dcb1d7fbffac5`
- Output:

```text
Simmer 1kg chicken backs, kombu and ginger in 2L water 90 minutes, season with 3 tbsp shoyu-mirin tare and black-garlic oil, cook thin noodles 90 seconds, top chashu, ajitama, scallions, yuzu kosho.
```

## License

MIT — see [LICENSE](LICENSE).
