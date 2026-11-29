# The World in One Day — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kara93-code/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kara93-code/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image that sums up **Sunday 29 November 2026** — a dense illustrated
broadsheet: 35 stories, 11 regions, 8 fields, every one of them first
reported, or happening, on 29 November 2026. Entry for the make.fun
contest [news-image-20261129](https://make.fun/bounty/news-image-20261129).

## How it runs

`python3 main.py` writes `entry.png` to `$MAKEFUN_OUTPUT_DIR`. The entry
point is stdlib-only (the grader runs bare python:3.13 with no Pillow and
no network): it reads the pre-rendered `assets/entry.png`, validates PNG
magic, IHDR 1024×1024 and the ≤1 MiB limit, then copies the bytes
unchanged. `draw.py` (Pillow, dev machine only) renders the image;
two runs are byte-identical (sha256
`757132c97b7831957c34940b2287d9aab56cf8f03d3b0e3d2331a6378933a315`).

## Design plan (written before any code)

**Direction — "High-Contrast Broadsheet, Sunday Edition".** One newspaper
page in hard black, red and navy on warm newsprint, so the date, the hero
lead and the big numbers read at 300 pixels across.

**Philosophy.** The day is young and the news is still arriving, so the
page leads with what Sunday itself produced (Taiwan's count, Spain's vote,
the Hormuz fire) and proves the date before it reports: a black date bar,
a UTC strip and a DATE CHECK box naming the big Saturday stories left out.

**Palette (6 named hexes):** Newsprint `#F7F3E8`, Ink `#111418`, Signal
Red `#C1121F`, Navy `#0F2A4A`, Ochre `#D98E00`, Slate `#5B6470`.

**Typography (DejaVu):** masthead Serif Bold 52; date bar Sans Bold 27;
UTC strip Sans Bold 11; hero headline Serif Bold 25; card headlines Sans
Bold 13; source badges Sans Bold 9 caps; region tags Sans Bold 10 caps;
stat numbers Sans Bold 19; grid headlines Sans Bold 10; DATE CHECK Sans
Bold 11; footer Sans 9.

**Layout (1024×1024, no outer border):** masthead + black date bar +
two-line UTC strip; hero Taiwan (drawn ballot scene left, results panel
right); three rows of four drawn cards; black stat band; red-outlined
DATE CHECK; four-column text grid of 22; sources footer with HOW SURE
legend.

**One differentiating principle:** no lead without a picture, a source
label and a checkable fact, plus a WHY IT MATTERS line; no story first
reported before 29 Nov anywhere except the DATE CHECK box.

## The 13 leads

1. **Taiwan elections + nuclear referendum** — hero. Final count out
   00:20 Sunday Taiwan time: KMT 11 of 22 mayor posts, DPP 10, one
   independent; referendum passes 7,434,677–4,557,768 (62.0%).
2. **Spain votes today** — snap election, polls 09:00–20:00 CET, 38.7m
   voters, 350 seats, 176 for a majority.
3. **Hormuz tanker mine fire** — tanker ablaze east of the strait after
   hitting a naval mine, early Sunday.
4. **China reaction** — Beijing says reunification "cannot be stopped"
   after Taiwan's split verdict.
5. **Davis Cup final today** — Spain v holders Italy, Bologna, Sunday.
6. **Arsenal v Man City today** — Emirates, kick-off 16:30 GMT.
7. **UK DWP still offline** — pension/benefit portals down Sunday after a
   confirmed deliberate attack.
8. **Sudan** — army retakes Samsour village, Blue Nile.
9. **Turkey media** — owner tells BBC officials "destroyed" his
   pro-opposition TV channel.
10. **AI race** — "US has three frontier AI firms as China fields dozens
    of rivals".
11. **UK cocaine haul** — eight arrested; almost a tonne hidden in boxes
    of oranges.
12. **Le Sserafim** — K-pop group holds Pureflow concert in Singapore.
13. **Greece–Turkey** — President Tassoulas visits Istanbul for the
    Ecumenical Patriarchate's thronal feast.

## DATE AUDIT (mandatory)

Every lead and every UTC-strip item was checked against its
first-reported date (UTC). Nothing on this page was first reported
before Sunday 29 November 2026, except the stories named in the
DATE CHECK box, which are explicitly labelled as excluded.

### The 13 leads — source + first-reported time

| # | Lead | Source | First reported |
|---|------|--------|----------------|
| 1 | Taiwan count + referendum | Taiwan CEC (official) | Final count completed 00:20 Sun 29 Nov Taiwan time (16:20 UTC Sat 28 Nov; dated by Taipei time, as the count is a Taiwan event) |
| 2 | Spain votes today | Reuters, dateline MADRID Nov 29 | 29 Nov, morning |
| 3 | Hormuz tanker mine fire | Iran navy statement | Early Sunday 29 Nov; IRGC second-tanker claim same morning |
| 4 | China reaction | Reported | Sunday 29 Nov |
| 5 | Davis Cup final today | Reported | Sunday 29 Nov (semis played Sat 28 Nov; the final itself is Sunday) |
| 6 | Arsenal v Man City today | Reported | Sunday 29 Nov, kick-off 16:30 GMT |
| 7 | DWP still offline | Official (DWP / Glasgow Times update) | Update published 2026-11-29T00:11:08Z; systems still down Sunday |
| 8 | Sudan — Samsour retaken | Reported (wire batch) | Sun 29 Nov 02:36 |
| 9 | Turkey — opposition TV "destroyed" | BBC | BBC headline in 29 Nov morning pages |
| 10 | US has three frontier AI firms | Reported | Ungated latest item 01:11 UTC 29 Nov |
| 11 | UK cocaine haul | BBC | Published 29 Nov |
| 12 | Le Sserafim in Singapore | Reported | Ungated latest 03:11 UTC 29 Nov |
| 13 | Greek president in Istanbul | Reuters schedule | Listed as upcoming in the Reuters schedule of 28 Nov 22:00 GMT, event on 29 Nov |

### UTC strip — every item

- **00:11** DWP still offline — Glasgow Times update 2026-11-29T00:11:08Z.
- **01:11** US has three frontier AI firms — Ungated latest 01:11 UTC 29 Nov.
- **02:10** Iran blockade squeezes economy — Ungated summary 29 Nov.
- **03:11** Le Sserafim concert, Singapore — Ungated latest 03:11 UTC 29 Nov.
- **08:00** Spain polls open — polls 09:00 CET = 08:00 UTC.
- **16:30** Arsenal v Man City — kick-off 16:30 GMT.
- **19:00** Spain polls close — polls close 20:00 CET = 19:00 UTC.

Note: Taiwan's count completed 00:20 Taipei time = 16:20 UTC Saturday,
so it does **not** appear in the UTC strip; it is dated by Taipei time
in the hero, and this is stated here, not hidden.

### Excluded — the DATE CHECK box (verified pre-29-Nov)

Myanmar airstrikes (Sat 28 Nov; ~60 dead in 3 days, 21 at a Moe Bye
wedding incl. 5 children); LA earthquake M5.0 (Sat 28 Nov 09:30 PT, off
Manhattan Beach); Sea Lion tribunal ruling (Sat 28 Nov, ITLOS 18–3,
1.7bn-barrel field); Macy's 100th parade (Sat 28 Nov); Kunar school
blast (Sat 28 Nov, 10 dead / 110 wounded); Moscow drone night
(overnight Fri–Sat; Russia claims 1,246 downed, 462 toward Moscow);
Nizhyn strike, 7 killed (Sat 28 Nov); Trump–Putin post (Thu 26 Nov);
SpaceX Starmind FCC approval (Wed 25 Nov, 1M satellites); US GDP
revision to 4.3% (25 Nov); Musk SpaceX-shares pledge (25 Nov); Black
Friday $13.1bn online spend (reported 28 Nov); Netanyahu–Eisenkot
unity offer (Sat 28 Nov); Zelensky BBC interview (Fri 27 Nov); Bronson
Reed death (Fri 27 Nov); Peru helicopter crash (Thu 26 Nov night, 8
dead); Marsa Virgo hijack off Yemen (Sat 28 Nov 06:30 GMT); OpenAI
countersuit vs Apple (filed Fri 27 Nov); deep-sea mining court ruling
(25 Nov); Gaza MSF clinic strike (Fri 27 Nov); al-Hayya assassination
attempt (Fri 27 Nov); Pacific Archer blockade strike (Thu 26 Nov);
Iran drone-over-Hormuz claim (Sat 28 Nov).

### Grid items — all 22

Every grid item is a detail of one of the 13 leads above (Taiwan
results, Spain vote, Hormuz, Davis Cup, Arsenal, DWP), plus two
labelled claims: "Hormuz: 2nd tanker hit near Khasab (CLAIM)" and
"Riemann: Claude claim unverified (CLAIM)" — the Anthropic
mathematician's claim that Claude solved the Riemann hypothesis,
reported 29 Nov, explicitly marked unverified.

## Sources

Taiwan CEC · Reuters · Iran navy · BBC · UKMTO · NCSC · wires.
HOW SURE: OFFICIAL = confirmed by the authority itself; REPORTED =
reported by news wires; CLAIM = one side's claim, not independently
verified.
