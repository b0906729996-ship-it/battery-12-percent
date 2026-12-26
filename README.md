# Battery at 12 Percent: The Funniest One-Line Excuse

[![Competition badge](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![Rank badge](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/b0906729996-ship-it/battery-12-percent/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![Reward badge](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/b0906729996-ship-it/battery-12-percent/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

Entry for the make.fun Mini contest [Battery at 12 Percent: The Funniest One-Line Excuse](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d).

## Entry

> 12% was my emergency fund; you blew it on max brightness and a video you never even watched.

One line, 92 characters, plain ASCII. The exact text also lives in [ENTRY.txt](ENTRY.txt).

## Why it works

- **Wit:** the last 12% is reframed as an emergency fund, so dying at 12% becomes the owner blowing the reserve that was meant for exactly this moment.
- **Punch:** the line turns fast after the semicolon and ends on "never even watched", so the last clause does the work with no run-up.
- **Battery voice:** the battery speaks in first person and blames the owner directly, smug and aggrieved rather than narrating from outside.
- **Specificity:** max brightness and an unwatched video are concrete, recognisable phone habits instead of a stock low-battery joke.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It writes the entry to `/output/entry.txt` and prints it. If `/output` cannot be created or written (for example on a local machine without permission for the root path), it falls back to an `output/entry.txt` beside `main.py` instead of crashing.

## License

MIT. See [LICENSE](LICENSE).
