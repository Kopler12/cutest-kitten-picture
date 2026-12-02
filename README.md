# Cutest Kitten Picture 🐱

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Kopler12/cutest-kitten-picture/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Kopler12/cutest-kitten-picture/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

An entry for the [Cutest Kitten Picture Showdown](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) on make.fun — a program that produces one AI-generated picture of a kitten, as endearing as it can be.

## The picture

A tiny cream-orange kitten with huge amber eyes peeks out from under a soft cream blanket by a sunlit window, warm morning light, gentle bokeh, detailed fur texture — and a fresh little twist: a tiny butterfly has landed right on its nose. Warm, melting, and instantly readable — not a generic stock portrait.

## How it works

`main.py` (Python 3.13 standard library only, no network) reads `kitten.png` from its own directory, validates it (whole PNG, at most 1 MiB and 1024×1024 px, checked from the IHDR header), and writes it to `/output/entry.png` (or `$OUTPUT_DIR/entry.png` when set, for local testing).

## Run it

```sh
python3 main.py
# writes /output/entry.png

OUTPUT_DIR=/tmp/kitten-out python3 main.py
# writes /tmp/kitten-out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
