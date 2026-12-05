# The World Today — 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/asfel307/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/asfel307/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

A newspaper front page, "The World Today", summing up 5 December 2026's world news in one image: one lead story and five more stories, with large, high-contrast type on a bright paper background.

All six events happened, or were first reported, on Saturday 5 December 2026.

## The six stories

1. **F-16 down near Hormuz, pilot rescued by drone boat** — A U.S. F-16 fighter jet crashed near the Strait of Hormuz on Friday; the pilot survived and was rescued by a drone boat (the Saronic Corsair); President Trump said the pilot is in good condition; the cause of the crash is still unclear. Sources: Reuters, AP.
2. **Gambia votes as Barrow seeks third term** — Gambia holds a presidential election today, Saturday 5 December; President Adama Barrow seeks a third term; about 1.15 million voters are registered; voting uses marbles and drums. Sources: Reuters, The Point.
3. **Bolton jailed for six months** — Former U.S. national security adviser John Bolton was sentenced to six months in prison for keeping classified information; he was fined $2.25 million. Sources: Reuters, NPR.
4. **23 migrants die as boat sinks off Tunisia** — At least 23 African migrants, including four children, died after their boat sank off Tunisia near Mahdia; 14-15 people were rescued. Source: Reuters.
5. **Allies vow tougher shadow-fleet crackdown** — About 40 countries met in Paris and agreed to tighten action against Russia's shadow fleet evading oil sanctions. Sources: GOV.UK, Reuters.
6. **Madagascar warrant for ex-president** — Madagascar's Anti-Corruption Court issued an international arrest warrant for former President Andry Rajoelina on terrorism financing charges. Source: Reuters.

## How to run

Render the entry image (build time only, needs Pillow):

```sh
python3 render.py
```

This writes `entry.png` (1024x1024, under 1 MiB) next to `render.py`.

Run the entry point (what the grader runs; standard library only, no network):

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 -P -s main.py
```

This copies the pre-rendered `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.
