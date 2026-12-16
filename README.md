# Snowman on His First Beach Job

A snowman has taken a summer gig selling ice cream, and he is taking it very
well. Striped cap, sunglasses, striped towel knotted at the waist, one
three-scoop cone in his twig hand — coral, mint and cream — while a small
barefoot kid in a straw hat waves from the sand. Behind them: a teal ocean
band, a tiny white sailboat, and a spiky pale-yellow sun. Beneath him: a
glossy puddle, because the job is going about as expected.

Flat vector, thick brown outlines, warm cream sand against cool teal water.
One 1024x1024 PNG, drawn as a make.fun picture entry.

[![make.fun · u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)
[![rank](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/aikogansduniaakhirat/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)
[![reward](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/aikogansduniaakhirat/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` validates `art/entry.png` (PNG signature, IHDR dimensions, trailing
IEND, <= 1 MiB), writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`, then re-reads
the written file and compares byte count and SHA-256 against the source. It
requires 1024x1024 and exits non-zero with a message on stderr otherwise.
Stdlib only, no network.
