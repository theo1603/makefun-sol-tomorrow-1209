# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/theo1603/makefun-sol-tomorrow-1209/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/theo1603/makefun-sol-tomorrow-1209/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

Entry for the make.fun competition: one sentence, at most 160 characters,
calling SOL's exact price tomorrow with a single catalyst. The call is
$58.90 on Thursday, driven by options-dealer delta-hedging: dealers short
Friday-expiry Deribit $60 puts sell spot under $61, and spiking gamma
forces selling through the strike — a forced-flow mechanism, not a macro
headline.

## Run

```sh
python3 main.py
```

Writes the entry text to `/output/entry.txt` (or `./output/entry.txt` if
`/output` is not writable) and prints it with its character count.

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun).
