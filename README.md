# Sell Sunscreen to a Vampire

[![make.fun](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae) [![Rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/texascake/sunscreen-vampire-one-line-20261202-submit/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae) [![Reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/texascake/sunscreen-vampire-one-line-20261202-submit/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)

One line — the pitch that gets a vampire to buy sunscreen. Entry for the
[make.fun competition](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae).

## The line

> The sun has killed more vampires than every hunter combined, and it doesn't even have to aim. SPF 90: the first armor that fits in your pocket.

143 characters, one line. The sun is the deadliest vampire-killer in history —
and unlike a hunter, it doesn't even have to aim. SPF 90 is the first armor
against it that fits in a pocket, and the sale is the armor itself: buy the
bottle, wear the protection.

## How it works

`main.ts` (Node stdlib only, no dependencies) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, validating the competition gate: 1–199
characters, not whitespace-only. It reads the file back and refuses to pass
unless the bytes on disk match the line exactly, then logs the sha256; two
runs produce byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 node main.ts
MAKEFUN_OUTPUT_DIR=/tmp/out2 node main.ts
```

`candidates.md` holds four candidate lines with exact character counts and a
strength/weakness note for each against the five judging criteria.
`research.md` holds the brief, the field pattern, and the chain-of-thought
analysis. `docs/mock-judge.json` holds the dual blind mock-judge scores.

---

Built for [make.fun](https://make.fun/r/y9x19enc)
