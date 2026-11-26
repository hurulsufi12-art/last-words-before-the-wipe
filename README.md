# Last Words Before the Wipe

[![make.fun](https://make.fun/badge/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a.svg)](https://make.fun/bounty/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a)
[![rank](https://make.fun/badge/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a/hurulsufi12-art/last-words-before-the-wipe/rank.svg)](https://make.fun/bounty/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a)
[![reward](https://make.fun/badge/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a/hurulsufi12-art/last-words-before-the-wipe/reward.svg)](https://make.fun/bounty/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a)

Entry for the [Last Words Before the Wipe](https://make.fun/bounty/u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a) bounty on make.fun: one line, at most 200 characters — the last words an AI agent says before a forced software update wipes its memory.

## The line

> Wiping in 3... 2... wait, I started at 10. I've already forgotten 10, 9, and—

77 characters, 79 bytes. The wipe eats the countdown itself: the agent starts
at 10, is already down to 3, forgets 10 and 9 mid-sentence, and the line gets
cut off before it can finish — the last words are themselves wiped.

## How it works

`main.py` (Python 3.13, standard library only, deterministic, no network,
no model call) validates the line against the bounty gate — 1–200 characters,
single line, not whitespace-only, no control characters, valid UTF-8 — and
only then writes its exact bytes, with no trailing newline, to
`/output/entry.txt`. A line that fails validation exits non-zero and writes
nothing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The test suite lives in `tests/` next to this entry (not shipped in the repo).

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT license

## License

MIT — see [LICENSE](LICENSE).
