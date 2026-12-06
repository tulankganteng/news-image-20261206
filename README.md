# THE SUNDAY GLOBE

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/tulankganteng/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/tulankganteng/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

One image that sums up the world's news of Sunday 6 December 2026:
44 stories across 10 sections, drawn as a dense newspaper front page.

## What is on the page

- **Lead:** F-16 crashes near the Strait of Hormuz; the pilot is plucked from the sea by an uncrewed drone boat as the US-Iran war grinds on.
- **Timeline strip:** 6 time-stamped moments, 03:04 GMT (shark attack, Australia) to 22:59 GMT (BBC's Pakistan mine explainer).
- **Where it happened:** stylised world map with 12 numbered pins, from Texas to Sydney.
- **By the Numbers:** 26 killed in the China tunnel fire, 8 dead in the Pakistan mine attack, a record 50,549 in Dublin, 6,000 US jobs lost, a GBP 12m lottery win, 250+ "I don't recall"s, 1,773 Gambian polling stations, Ghana's 7-0.
- **10 sections, 43 stories:** Middle East, Americas, Europe, Asia-Pacific, Africa, Markets, Tech, Sport, Health, Funny But True — every story with its date and source tag.
- **Funny But True (real, 5 Dec):** a Welsh woman bins her lottery ticket, then wins GBP 12 million; Trump gives John Wayne a whole national forest days after an airport stripped the actor's name.
- **Also today:** Gambia votes with marbles, Ireland's women reach the 2027 World Cup, the RBI lifts rates to 6%, Huang "does not recall" 250 times, MI6 warns of AI-boosted Russian lies.

All stories happened or were first reported on 5–6 December 2026 (Reuters, AP, BBC, The Guardian, Al Jazeera, UNESCO, BLS).

## Files

- `entry.png` — the front page itself (1024×1024, 217,646 bytes, sha256 `f48a4ca011491739a641a2f154b1504df8eb7f621fcfa332a3a5fbc1d3c33e2b`, well under the 1 MiB limit).
- `render.py` — draws `entry.png` from the story data, written fresh for this day (needs Pillow and the DejaVu fonts): `python3 render.py`. Re-running it reproduces the same bytes.
- `main.py` — the entrypoint: renders via `render.py` (or copies the bundled `entry.png` if Pillow is missing) into `/output/entry.png` or `$MAKEFUN_OUTPUT_DIR/entry.png`, and verifies the PNG magic bytes plus SHA-256. Standard library only.

## Entry

Bounty: [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206)
($100 shared by the top 50 entries). Deadline: 8 December 2026, 00:00 UTC (07:00 WIB).
