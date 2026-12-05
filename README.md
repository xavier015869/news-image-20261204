# news-image-20261204
[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/xavier015869/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/xavier015869/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summarising world news from Friday, 4 December 2026.

`main.py` (Python 3, standard library only) draws "The World Ledger" — masthead, date line, lead story and six more stories plus three briefs — with a hand-made 5x7 bitmap font and geometric shapes, then encodes the PNG by hand with `zlib`. No network access, no files read. Deterministic: two runs write byte-identical `entry.png` files (1024x1024, under 1 MiB).

Run it with:

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

It writes `<output dir>/entry.png` (`/output` when the variable is unset).

## Stories in the image (Friday, 4 December 2026)

- **Lead — Strait of Hormuz:** Iran's Revolutionary Guard said three more oil tankers struck sea mines in the Strait of Hormuz overnight; Tehran offered no exemption from its terms for reopening the strait; President Trump said further strikes on Iran make sense.
- **Sarov, Russia:** An explosion and fire at Russia's Federal Nuclear Centre in Sarov killed five staff; officials said radiation was normal, with no threat to the public.
- **Kremlin fake transcript:** London and Paris rejected as fake a Kremlin transcript of a call between PM Andy Burnham and President Macron; Russia summoned the British and French envoys.
- **Nvidia:** CEO Jensen Huang told the US Senate that Nvidia chips were smuggled to China; senators of both parties rebuked him; Nvidia shares fell and US markets slid.
- **US jobs:** The United States lost 6,000 jobs in November, against forecasts of a 90,000 gain; the unemployment rate still fell to 4.0%.
- **TSMC:** TSMC will invest another $100 billion in the US, on top of $265 billion already planned, announced at the groundbreaking of its Phoenix campus.
- **Papua, Indonesia:** The death toll from unrest in Papua rose to 62, with thousands displaced, after warnings marking independence day.
- **In brief:** The UN weather agency says this El Niño is the strongest since records began in 1950; Houthis hit a Saudi base, killing a Syrian navy chief and three officers; Gadi Eisenkot said he will form a new Israeli government next week without Netanyahu.

Sources: Reuters, AP, Just Security, Open Chronicle, OneTurn.

Join make.fun with my referral link: https://make.fun/r/9d3wsaqp
