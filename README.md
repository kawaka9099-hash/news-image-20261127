# THE WORLD TODAY — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kawaka9099-hash/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kawaka9099-hash/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A front page drawn entirely in code: a 1024×1024 newspaper, "THE WORLD
TODAY", summing up the world news of Friday 27 November 2026. It was
built for the
[make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127).

## What the page carries

- **32 stories in all** — one lead story, three large stories, ten
  medium-length stories, and eighteen further items in a "The Day in
  Brief" column. A small world map marks where the news happened, and a
  DATE CHECK box lists the stale stories that were deliberately left out.
- Every story names its source and carries a status label —
  **CONFIRMED**, **REPORTED**, or **CLAIM** — so claims that nobody has
  verified, such as the reported tanker strikes in the Strait of Hormuz
  or the Houthi refinery claim, are never presented as established fact.
- The lead story: two more tankers reported hit by mines in the Strait
  of Hormuz, on a claim from Iran, still unverified. Elsewhere on the
  page: the United States proposing duties on fourteen trading partners,
  Asian markets steadying after Wednesday's rout, Nvidia halting AI
  server shipments to South-East Asia, a second Saudi refinery said to
  have been hit by the Houthis, sixteen people killed in Gaza, and the
  first-ever postponement of the Macy's Thanksgiving Day Parade.

## Files in this repo

- `entry.png` — the finished 1024×1024 front page.
- `draw.py` — the Pillow script that draws the page; run it to
  regenerate `entry.png` from scratch.
- `main.py` — the entry point. It uses only the standard library and
  copies the bundled `entry.png` to the output path: the first
  argument if given, otherwise `$MAKEFUN_OUTPUT_DIR/entry.png`, otherwise
  `/output/entry.png`.
- `LICENSE` — the MIT license text.

## How to run it

```sh
python3 draw.py                     # redraw entry.png
python3 -S main.py out/entry.png    # copy it to an output path
```

## License

MIT — see [LICENSE](LICENSE).
