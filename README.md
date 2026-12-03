# THE THURSDAY GLOBE

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/tulankganteng/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/tulankganteng/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image that sums up the world's news of Thursday 3 December 2026:
43 stories across 8 regions, drawn as a dense newspaper front page.

## What is on the page

- **Wide lead:** Kyiv hit, 10 dead in a day of drones (German embassy
  damaged, opera house hit).
- **Half leads:** Kim ends his first state visit to China; UN finds war
  crimes in Lebanon by both sides (3,798 killed, Mar–Jun).
- **Markets strip:** Dow +0.68% (7th day up), gold +1.78% to $3,692,
  Bitcoin below $60,000 at $59,650.
- **8 region boxes:** Europe, Middle East, Asia-Pacific, Africa,
  Americas, Tech & Markets, Science & Health, Sport & Culture — 5
  stories each.
- **By the Numbers:** 224 dead off Mauritania, 10 dead in Kyiv drones,
  3,798 killed in Lebanon, Buffett dies at 96, $59,650 Bitcoin,
  3,200 km Clipper flyby, 419–4 House vote, $15.9M soup dish.
- **Where it happened:** world map with 14 pins.
- **Funny But True (real, 3 Dec):** the $15.9M silver soup dish with a
  duck on it, Netflix fined in Italy over a joke about the Statue of
  David, Trump given a mat with his own face on it by Aliyev.
- **Also today:** Buffett dies at 96, Swiss court jails an ex-Belarus
  officer, a heifer sells for $100,000 in Australia, Rumi's 753rd death
  anniversary, Damascus flights resume.

All stories were first reported on 3 December 2026 (Reuters, AP, BBC,
Guardian, UN News, IOM, HRW, NASA, CNN, Christie's, KuCoin).

## Files

- `entry.png` — the front page itself (1024×1024, well under the 1 MiB
  limit).
- `render.py` — draws `entry.png` from the story data (needs Pillow and
  the DejaVu fonts): `python3 render.py`. Re-running it reproduces the
  same image.
- `main.py` — the entrypoint: copies `entry.png` to `/output/entry.png`
  with a SHA-256 check. Standard library only, so it runs in the grading
  sandbox as-is: `python3 main.py` (or `python3 main.py --check` to
  verify without copying).

## Entry

Bounty: [Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203)
($100 shared by the top 50 entries). Deadline: 5 December 2026, 00:00 UTC.
