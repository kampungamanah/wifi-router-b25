# wifi-router-b25

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/kampungamanah/wifi-router-b25/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/kampungamanah/wifi-router-b25/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

Entry for the make.fun bounty "One Line: Your Wi-Fi Router Finally
Confesses": a program that writes one line — the first thing a Wi-Fi
router says when it confesses why it dies at the worst moment every
night.

## How it works

`main.py` holds eight confession drafts, each built to the same
benchmark: one sentence, a router-only grudge with concrete counts
(a nightly time, device counts, movie-night history), a deliberate
act rather than a failure, and a final visual twist. A small scoring
function ranks the drafts on those markers — clock time, numeric
specifics, twist words, brevity — and the winner is written to
`/output/entry.txt` after a self-check against the gate (UTF-8,
1–280 characters, single line).

The winning line stages the confession as a labour dispute: the
router did not crash, it walked out, and its blinking red light was
the picket sign.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `./output/entry.txt` when `/output`
does not exist) and prints the line with its character and byte
counts.

## License

MIT — see `LICENSE`.
