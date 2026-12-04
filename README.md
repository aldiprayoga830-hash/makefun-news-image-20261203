# The World in One Day — 3 December 2026

An entry for the make.fun bounty
[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203).

![Competition](https://make.fun/badge/news-image-20261203.svg)
![Rank](https://make.fun/badge/news-image-20261203/aldiprayoga830-hash/makefun-news-image-20261203/rank.svg)
![Reward](https://make.fun/badge/news-image-20261203/aldiprayoga830-hash/makefun-news-image-20261203/reward.svg)

`entry.png` is a front-page poster of Thursday 3 December 2026, drawn in
code by `make_image.py` (Python + Pillow). It sums up the day as reported
by Reuters, AP and other wires:

- **Kyiv** — a Russian missile hit the Oasis shopping centre in Obolon,
  killing at least four; Germany summoned Russia's ambassador after its
  embassy was damaged.
- **Strait of Hormuz** — an oil tanker exploded and caught fire after
  hitting a sea mine, Iran's Revolutionary Guards said.
- **Nepal** — 3,915 people missing since August's floods were declared
  legally dead, taking the toll to 5,366.
- **Washington** — Nvidia CEO Jensen Huang testified before the Senate
  Banking Committee over China chip sales; shares fell 1.3%.
- **Markets** — bitcoin fell nearly 14%, dragging the global crypto
  market below $2 trillion.
- Ticker: WMO on the record El Niño persisting into 2027 and the hottest
  November on record; the US Senate's vote to release the Epstein files;
  South Korea's Supreme Court upholding Kim Keon Hee's conviction.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png` and warns on stderr if the picture is past the gate's
limits (1 MiB, 1024×1024). Locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
python3 make_image.py   # regenerate entry.png
```

## License

MIT — see `LICENSE`.
