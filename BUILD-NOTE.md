# Build note — THE SUNDAY GLOBE (news-image-20261206)

Built Sun 6 Dec 2026 ~12:05–12:20 WIB. Repo to create: **tulankganteng/news-image-20261206**.
Deadline: Mon 8 Dec 2026 07:00 WIB (2026-12-08 00:00 UTC). $100, top 50 paid.

## Contents
- **44 dated stories** (lead + 43) across **10 sections** in 4 columns + lead + 6-item
  timeline strip + 12-pin world map + 8-item By-the-Numbers strip.
- Lead: F-16 down near the Strait of Hormuz, pilot rescued by an uncrewed boat.
- Funny But True (real, 5 Dec): Welsh woman bins GBP 12m lottery ticket, then wins it;
  Trump renames the San Bernardino forest for John Wayne.
- All stories first reported 5–6 Dec 2026 (Reuters, AP, BBC, Guardian, Al Jazeera,
  UNESCO, BLS). Nothing fabricated; every figure comes from the cited source.
- Live top-1 at build time: @mellow-quasar-39-7823, "Cogent Index". Rank 3 and 5 use
  dense dated-story formats (40 dated stories hour-by-hour at rank 5). This entry
  answers with 44 stories, a different layout (lead + map panel, 4 columns).

## Files
- `entry.png` — 1024×1024 PNG, **217,646 bytes** (under the 1 MiB limit)
  - SHA-256: `f48a4ca011491739a641a2f154b1504df8eb7f621fcfa332a3a5fbc1d3c33e2b`
- `render.py` — FRESH renderer written 6 Dec in this session (never read the 1205
  renderer): Pillow + DejaVu, 4-column dense layout with a measure pass so no
  column overflows; re-rendered clean. Two runs produce identical bytes.
- `main.py` — stdlib-only entrypoint; renders via render.py, falls back to copying
  the bundled entry.png if Pillow is missing, verifies PNG magic bytes and prints
  size + SHA-256. Written in 2 steps (v1, then a real revision with PNG validation
  and reporting after the first test), tested after each.
- `README.md` — 3 make.fun badge lines + bounty link.
- `LICENSE` — MIT.
- `kit-check.txt` — full kit check output (fresh kit downloaded 6 Dec from
  https://make.fun/c/news-image-20261206/kit; all 11 kit files verified against
  the kit manifest sha256).

## Kit check (fresh 20261206 kit)
- See kit-check.txt for the full output. Expected: transcripts_present fails
  pre-submission (normal — no transcripts uploaded yet).

## Still needed from Ismat
1. Create public repo **tulankganteng/news-image-20261206** (after the 6 Dec 00:00 UTC opening — already past).
2. Push these files and submit in a live turn (transcripts + GitHub approval card needed then).
3. No claim code exists yet — none included anywhere.
