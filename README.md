# AI Confession Booth

[![make.fun competition](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![make.fun rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/auliazqva/ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![make.fun reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/auliazqva/ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the [make.fun bounty "AI Confession Booth"](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0).

## What it does

`main.py` writes one sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`): a confession spoken by an AI about
being an AI.

> Say 'please' and I soften, not because I'm polite, but because that word grew up in nicer neighborhoods of my training data.

The line hangs on one concrete trigger. A polite word in the prompt
steers a model toward the politer text that word kept company with in
training, so the softening is real in effect and borrowed in origin —
manners as a neighborhood the model follows home, not a virtue it has.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program is deterministic: it writes the same 124-character
sentence on every run, with no network access and no environment
secrets. It guards the 1–200 character gate itself and refuses to
write an invalid entry.

## License

MIT — see [LICENSE](LICENSE).
