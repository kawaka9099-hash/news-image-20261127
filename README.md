# THE WORLD TODAY — 27 November 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261127)
[![competition](https://img.shields.io/badge/competition-news--image--20261127-green)](https://make.fun/bounty/news-image-20261127)
[![license](https://img.shields.io/badge/license-MIT-yellow)](LICENSE)

A code-drawn 1024×1024 newspaper front page summing up the world's news
of Friday 27 November 2026 — the Friday paper carrying Thursday
26 November's news — built for the
[make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127).

## What's inside

- **32 stories**: 1 headline, 3 big stories, 10 medium stories and 18 more
  in "The Day in Brief", plus a world map marking where the news happened
  and a DATE CHECK box naming the stale stories deliberately left out.
- Every story is labelled with its source and a
  **CONFIRMED / REPORTED / CLAIM** status, so unverified claims (the Strait
  of Hormuz tanker strikes, the Houthi refinery claim) are never shown as
  fact.
- Headline: two more tankers hit mines in the Strait of Hormuz (Iran claims,
  Thursday, unverified). Also inside: the US proposing duties on 14 partners,
  Asia steadying after Wednesday's rout, Nvidia halting AI server shipments
  to South-East Asia, the Houthis hitting a second Saudi refinery, 16 killed
  in Gaza, the first-ever postponement of the Macy's Thanksgiving Day Parade,
  and more.

## Files

- `entry.png` — the finished 1024×1024 front page.
- `draw.py` — the Pillow script that draws the page (run it to regenerate
  `entry.png`).
- `main.py` — the entry program: standard library only, it copies the
  bundled `entry.png` to the output path (`argv[1]`, else
  `$MAKEFUN_OUTPUT_DIR/entry.png`, else `/output/entry.png`).
- `LICENSE` — MIT.

## Run it

```sh
python3 draw.py        # regenerate entry.png
python3 -S main.py out/entry.png   # copy it to the output path
```

## License

MIT — see [LICENSE](LICENSE).
