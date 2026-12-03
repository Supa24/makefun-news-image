[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Supa24/makefun-news-image/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Supa24/makefun-news-image/reward.svg)](https://make.fun/bounty/news-image-20261203)

# 3 December 2026 World News in One Image

A make.fun entry for **"Sum up 3 December's world news in one image"**
([news-image-20261203](https://make.fun/bounty/news-image-20261203)).

A newspaper front-page infographic, 1024×1024, summing up Thursday
3 December 2026 in one picture: the masthead names the day, and nine
stories are covered — Russia's strikes on Ukraine (24 killed, German
embassy in Kyiv damaged), NATO's split over intercepting Russian
missiles, 20,000+ flooded refugee tents in Gaza, Nepal declaring ~4,000
missing since the August floods dead, UN famine warnings for Sudan,
South Sudan and Somalia, Nvidia chief Jensen Huang testifying to the US
Senate, Houthi missile debris injuring 4 in Riyadh, the strongest
El Niño on record peaking, and Oxford's Word of the Year, "slopaganda".

## How it works

- `gen_image.py` draws the infographic with PIL (DejaVu fonts) at build
  time and writes `entry.png`. It is fully deterministic: fixed layout,
  fonts, palette and text — no timestamps, no randomness, no network.
- `main.py` (Python 3.13, standard library only) copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` outside the
  grader) and checks the gate limits (≤1 MiB, ≤1024×1024).

## Check it

```sh
python3 gen_image.py        # regenerate entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
