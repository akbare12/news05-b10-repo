# Saturday 5 December 2026 — the world in one page

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b10-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b10-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image summing up the world news of Saturday 5 December 2026:
29 numbered stories, 13 pictured, a pinned world map, status labels
(CONFIRMED / REPORTED / CLAIM) on every story, and a date-check footer.

`gen.py` renders `entry.png` at build time (PIL). `main.py` is
standard-library only and copies `entry.png` to `MAKEFUN_OUTPUT_DIR`,
so both grader runs write identical bytes with no network.
