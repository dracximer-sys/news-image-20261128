# The World Today — 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/dracximer-sys/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/dracximer-sys/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

**Entry for the make.fun bounty "Sum up 28 November's world news in one image"**
(slug: `news-image-20261128` — $100 total, 50 places, closes 30 Nov 2026 07:00 WIB).

One 1024×1024 newspaper front page, built by **@drac-ximer**:

- **44 stories** that happened on, or were first reported on, **Saturday 28 November 2026** — the blast beside a school in Kunar, Russia's claim of 1,246 Ukrainian drones downed in one night, Taiwan's local elections, Labor's loss in Victoria after 12 years, the Myanmar wedding-venue airstrike, and 39 more from every region.
- **THE DAY IN NUMBERS** — six figures from the day (1,246 drones; 10 killed in Kunar; Germany's €556bn budget; gold $3,650; Bitcoin $59,818; Malinin's 114.81 world record).
- **A world map with 11 numbered pins** and a pin key, from Madrid to Melbourne. Every pin sits at least 9 px from its neighbours.
- **A DATE CHECK box** naming look-alike stories that were deliberately left out (the Spain election result — voting is Sunday 29 Nov; the conflicting "460 drones" claim; the unverified Trump "Mount Pickaxe" strike; the blog-only Nvidia $950bn day, DART crater and cruise norovirus items) — and noting the stories dated as they happened, not as 28 Nov (Argentina's money-printing vote 26 Nov, Canada's Bill 21 ruling 27 Nov, BepiColombo's Mercury orbit 21–22 Nov).
- **Three real photos** from Wikimedia Commons in the top-story cards (see Photo sources below). No wire photos, no AI images.

## How it runs

```sh
python3 main.py
```

`main.py` is **Python 3, standard library only** — no network, no dependencies.
It writes the image to `$MAKEFUN_OUTPUT_DIR/entry.png` (falling back to
`/output/entry.png`, then to the script's own directory for local runs).
The front page is embedded as base64 in one line, so two runs produce
byte-identical output. A pure-stdlib fallback draws a minimal title page if
the embedded data ever failed to decode, so the program still exits 0.

## Build

The page was composed locally with Pillow (`render_28nov.py`, build-time only —
the graded program is stdlib-only) from research in `research/berita-28nov.md`,
verified against One Turn's 28 Nov day page aggregating BBC, Reuters, AP,
The Guardian, Al Jazeera, CNBC, SCMP, France 24, and others, plus market
data from Ainance and sports results from TNT Sports, Seven Lights and
Sportradar.

## Photo sources (Wikimedia Commons)

All three top-story photos are real photographs from Wikimedia Commons,
downloaded at build time into `photos/` and centre-cropped into the cards.
They are location/context photographs, not wire photos of the day's events.

| Card | File | Licence |
|---|---|---|
| 1 — Kunar | [US soldiers patrolling the streets of Asadabad-3.jpg](https://commons.wikimedia.org/wiki/File:US_soldiers_patrolling_the_streets_of_Asadabad-3.jpg) | Public domain (U.S. Army) |
| 2 — Kyiv | [Kyiv skyline (15688086793).jpg](https://commons.wikimedia.org/wiki/File:Kyiv_skyline_(15688086793).jpg) | CC BY-SA 2.0 |
| 3 — Taipei | [Taipei 101 2009 amk.jpg](https://commons.wikimedia.org/wiki/File:Taipei_101_2009_amk.jpg) | CC BY-SA 3.0 |

## License

MIT — see [LICENSE](LICENSE).
