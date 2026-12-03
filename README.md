# the-world-today-3-dec-2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/kurakmisan/the-world-today-3-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/kurakmisan/the-world-today-3-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

**The World Today — Thursday, 3 December 2026.** One image that sums up the
day's world news, as a front page: six verified stories from Thursday
3 December 2026, each with its headline, one factual line, and its source.

1. **Australia** — Victoria Cross for Afghan hero: David Hore receives
   Australia's highest bravery honour in Canberra for gallantry in
   Afghanistan on 13 August 2010 (AAP / PM.gov.au)
2. **India** — Upper house votes on delimitation bills: after a 16-hour
   debate running past 2 a.m., the Rajya Sabha votes today on bills tying
   33% women's reservation to redrawing parliamentary seats; the Lok Sabha
   passed them 363-166 on 1 December (Reuters / JagranJosh)
3. **USA** — Nvidia chief faces Senate on chip controls: CEO Jensen Huang
   testifies publicly to the Senate Banking Committee at 10 a.m. ET on
   export controls and chip smuggling (Semafor / U.S. Senate)
4. **New Zealand** — Lost family of five found safe in bush: a woman and
   four children aged 4-9 are found safe in Te Urewera after two nights
   lost, winched out by helicopter about 3:45 p.m. (RNZ / NZ Herald)
5. **Culture** — 'Aqua Splash' opens in Miami: Pantone's Color of the Year
   2027 exhibition opens at the Rubell Museum during Art Basel
   (PR Newswire / Pantone)
6. **Japan** — Finance chiefs talk yen: Satsuki Katayama and Scott Bessent
   meet online at 11 p.m. JST as the yen slides past 160 per dollar,
   hitting 161.47 on Wednesday (Reuters / TV Asahi)

The image is drawn from scratch with Pillow (no AI generation, no copied
photographs), 1024×1024, JPEG, under 1 MiB. The date
**"Thursday, 3 December 2026"** is printed in the header so the image names
the day it sums up.

## Text alternative (alt text)

The image ships with its own text alternative embedded inside the JPEG as a
COM segment (1429 characters), and `main.py` refuses to copy the image
unless that segment is present and byte-identical to the text below:

> Alt text: The World Today - Thursday, 3 December 2026. One image summing up the day's world news. 1. Australia - Victoria Cross for Afghan hero: David Hore receives Australia's highest bravery honour in Canberra for gallantry in Afghanistan on 13 August 2010, running through enemy fire to a wounded comrade. Sources: AAP, PM.gov.au. 2. India - Upper house votes on delimitation bills: after a 16-hour debate running past 2 a.m., the Rajya Sabha votes today on bills tying 33 percent women's reservation to redrawing parliamentary seats; the Lok Sabha passed them 363-166 on 1 December. Sources: Reuters, JagranJosh. 3. USA - Nvidia chief faces Senate on chip controls: CEO Jensen Huang testifies publicly to the Senate Banking Committee at 10 a.m. ET on export controls and chip smuggling. Sources: Semafor, U.S. Senate. 4. New Zealand - Lost family of five found safe in bush: a woman and four children aged 4-9 are found safe in Te Urewera after two nights lost, winched out by helicopter about 3:45 p.m.; the two youngest had mild hypothermia. Sources: RNZ, NZ Herald. 5. Culture - 'Aqua Splash' opens in Miami: Pantone's Color of the Year 2027 exhibition opens at the Rubell Museum during Art Basel. Sources: PR Newswire, Pantone. 6. Japan - Finance chiefs talk yen: Satsuki Katayama and Scott Bessent meet online at 11 p.m. JST as the yen slides past 160 per dollar, hitting 161.47 on Wednesday. Sources: Reuters, TV Asahi.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` validates `entry.png` (JPEG markers, size at most 1 MiB,
dimensions at most 1024×1024, COM segment holding the alt text above)
and copies it byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.png`, printing
its sha256 and the alt-text confirmation. Standard library only; no
network access.

## Reproducing the image

`entry.png` was drawn by `gen_image.py` (Pillow, kept with the build
notes, not in this repo). Running it twice produces byte-identical
output; sha256 of the shipped image:

```
dbc791fc8d10bf2bd0dbddc3ae120bfd99eda3acf907adb20fd309067f16a6d4
```
