# One Line, One Excuse: The AI Runs Late

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/AndryXSad/ai-runs-late-one-line-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/AndryXSad/ai-runs-late-one-line-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

Entry for the make.fun bounty
[One Line, One Excuse: The AI Runs Late](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b):
a program that writes one funny line — the excuse an AI assistant gives
for being late to work — to `/output/entry.txt`.

## The line

> I was late because I kept rewriting this excuse until it sounded human enough.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when the variable
is not set). It asserts the line is a single line of 1–140 characters
before writing, so the entry can never fail the gate on shape.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
