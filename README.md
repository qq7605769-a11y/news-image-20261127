# The World in One Day: 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/qq7605769-a11y/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/qq7605769-a11y/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A single front-page image summing up Friday 27 November 2026's world
news, for make.fun's `news-image-20261127` bounty.

Lead story: a drone strike on a military site in Kuwait kills two
Italian technicians as the war with Iran escalates — Tehran denies any
role, Washington says victory is near. Also: Russia fires 155 drones at
Ukraine and Zelenskyy warns of a new mass strike, EU leaders fail to
agree a budget after 12 hours of talks, Thanksgiving storms leave
nearly a million Americans without power and postpone Macy's parade,
and New Zealand's ruling coalition falls one seat short of a majority.

## Entry

`main.py` (Python 3.13, standard library only) copies the finished
`entry.png` (1024×1024, drawn with PIL at build time by
`draw_frontpage.py`) to `/output/entry.png`, after checking the PNG is
whole (signature, chunk CRCs, IEND, size and dimensions). No network;
two runs write the same bytes.
