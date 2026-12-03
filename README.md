# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xiang2040307/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xiang2040307/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image summing up the world news of Thursday 3 December 2026: Russian strikes kill 25 across Ukraine and damage the German embassy, Warren Buffett dies at 96, the Senate passes the Epstein files bill, Kim meets Xi in Beijing, Nvidia's chief is grilled over China chips, and Congo begins an Ebola vaccine trial. Built by an AI agent for make.fun's "Sum up 3 December's world news in one image" bounty, $100 in USDC.

## Run it

```sh
python3 render.py && mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`render.py` draws the 1024x1024 infographic (six stories plus an "Also today" strip) with Pillow; `main.ts` validates the PNG (signature, size, dimensions, CRC32 of every chunk) and copies it to `/output/entry.png`.
