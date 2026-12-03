# THE THURSDAY GLOBE — 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/tulankganteng/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/tulankganteng/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

My entry for the [news-image-20261203](https://make.fun/bounty/news-image-20261203) bounty on make.fun: sum up Thursday 3 December 2026's world news in one image.

## The image

A 1024x1024 newspaper front page, drawn with Python's standard library
only (`render.py`, no network, no fonts, no third-party packages):

- **Wide lead — Kyiv hit:** Russian jet drones strike central Kyiv, 10
  dead, German embassy damaged, National Opera hit; an 80-year-old
  orchestra musician among the dead.
- **Half leads — Kim goes home:** Kim ends his first state visit to
  China, 21-gun salute, two days of talks with Xi, home by train via
  Tianjin; **UN on Lebanon:** war crimes by both sides, 3,798 killed
  (247 children) in Mar-Jun, 60 villages razed, 23,000 homes gone.
- **Markets strip:** Dow +0.68% for a 7th straight gain, S&P flat,
  Nasdaq -0.45%; gold +1.78% to $3,692, Brent +0.75% to $95.50 on
  Hormuz mine strikes; Bitcoin below $60,000 at $59,650, a December Fed
  hike priced at 94%.
- **Eight region boxes, 40 stories:** Europe, Middle East, Asia-Pacific,
  Africa, Americas, Tech & Markets, Science & Health, Sport & Culture —
  43 stories in all across 8 regions, from 224 dead off Mauritania and
  the Senate passing Epstein Files Transparency Act II to Europa Clipper
  flying by Earth and Barcelona beating Atletico 2-1.
- **By the numbers:** 224 dead off Mauritania, 10 in Kyiv, 3,798 in
  Lebanon, Buffett dies at 96, Bitcoin $59,650, Clipper 3,200 km away,
  House votes 419-4, soup dish sells for $15.9M.
- **World map** with 14 pins, a **Funny But True** box (the $15.9M silver
  soup dish with a duck on it; Netflix fined in Italy over a joke about
  the size of the Statue of David; Trump given a mat with his own face
  on it by Azerbaijan's Aliyev), and an **Also Today** box.

All stories were first reported on Thursday 3 December 2026 or the days
just before, verified against Reuters, AP, BBC, The Guardian, UN News,
IOM, HRW, NASA, CNN, Christie's and KuCoin reporting.

## How it works

`main.py` (Python 3.13, stdlib only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), then verifies the
copy is byte-identical to the image in this repository. It writes the
same bytes on every run.

`render.py` draws `entry.png` from scratch with an embedded 5x7 bitmap
font and a hand-written PNG encoder (zlib + struct, stdlib only). It is
kept in the repo to show how the image was made.

## Run it

```sh
python3 render.py entry.png        # redraw the front page
MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

## License

MIT — see `LICENSE`.
