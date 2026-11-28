# World in One Day — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/arf93/world-in-one-day-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/arf93/world-in-one-day-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

**make.fun `news-image-20261127`**: *Sum up 27 November 2026's world news in one image.*

Entry for this [make.fun](https://make.fun) bounty — a 1024×1024 PNG that sums
up the whole world's news for **Friday, 27 November 2026** in a single glance.

## What's inside

- **Giant date** — `FRIDAY 27 NOVEMBER 2026` + count line (43 stories · 10 regions).
- **THE DAY IN NUMBERS** — 6 verified headline figures of the day:
  **12,021** DRC Ebola cases · **800,000** US homes without power (Thanksgiving storm) ·
  **74,609** Gaza war deaths · **2,100** US flights delayed ·
  **€45bn** Ukraine loan not agreed at the EU summit · **3%** Hormuz transits vs pre-war.
- **3 hero picture cards** (US East Coast blackout, Strait of Hormuz siege,
  DRC Ebola) — all icons are original flat-vector art drawn in code.
- **10 minor region cards** (NA · LA · WE · EE · ME · AF · SA · EA · SE · OC),
  each with its own hand-drawn vector icon.
- **Dot-matrix world map** with 10 numbered region pins.
- **Numbered story index (43 items)** covering all 10 regions.
- **DATE CHECK box** flagging non-27-Nov events (with their real dates).
- **Full source footer** — Reuters, AP, BBC, AFP, Al Jazeera, DW, Euronews,
  Anadolu, Xinhua, UN News, WHO/ECDC, WAFA, SANA, Yonhap, CNA, The Star, RNZ,
  SBS, PM of Australia, FT, WSJ, NYT, Kpler, UKMTO, PowerOutage.us, FlightAware.

## Files

| File            | Purpose                                                        |
|-----------------|----------------------------------------------------------------|
| `entry.png`     | The 1024×1024 submission image (139 KB PNG, < 1 MiB).          |
| `generate.py`   | Renders `entry.png` from scratch (Pillow, flat-vector art).    |
| `main.py`       | Stdlib-only entrypoint: copies `entry.png` to `MAKEFUN_OUTPUT_DIR`. |

## Run

```bash
python3 generate.py          # renders entry.png (needs Pillow)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # stdlib-only, byte-identical copy
```

All news items are as reported on **Friday 27 Nov 2026 (UTC/local)**; events
from other dates are confined to the DATE CHECK box with their real dates.

## Verification

- `sha256sum entry.png` → `65e474f39882f8bdc2e3ab02b25b61663b438e4c09b60e6ca90105264b3a99c5`
- 1024×1024 PNG, 135,444 bytes (well under the 1 MiB limit)
- `MAKEFUN_OUTPUT_DIR=out1|out2 python3 main.py` produce byte-identical copies
- Tesseract OCR at 300 px reads `FRIDAY 27 NOVEMBER 2026` plus the six
  headline numbers (12,021 · 800,000 · 74,609 · 2,100 · €45bn · 3%).