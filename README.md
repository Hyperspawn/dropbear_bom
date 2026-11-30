# dropbear_bom

Bill of materials for each Dropbear version, with cost and sourcing.

[Dropbear](https://github.com/Hyperspawn/Dropbear) › [Hardware](https://github.com/Hyperspawn/dropbear_hardware) › **dropbear_bom**

[![code: PolyForm Noncommercial](https://img.shields.io/badge/code-PolyForm%20Noncommercial%201.0-1f6feb)](LICENSE) [![assets: CC BY-NC-SA 4.0](https://img.shields.io/badge/assets-CC%20BY--NC--SA%204.0-8250df)](LICENSE-ASSETS)
 ![Dropbear v2](https://img.shields.io/badge/Dropbear-v2-0d1117)

What it takes to build Dropbear, for each hardware version: motors, fasteners, parts to print and machine,
bearings, electronics, with public prices and a cost calculator.

| Version | Motors | Motors to buy | Bill of materials |
|---|---|---|---|
| **v2** (Nov 2026, current) | 10 X8-120, 4 X10-200, 4 X6-60, 4 X8 Pro kept | 18, **$12,006** at public prices | **[versions/v2](versions/v2/BOM.md)** · [bom.csv](versions/v2/bom.csv) |
| v1.1 (the robot as built) | 4 CEM-60, 4 X10 1:7, 12 X8 Pro; hip roll not installed | bought in 2024 | [versions/v1.1](versions/v1.1/BOM.md) · [per assembly](versions/v1.1/assemblies) · [priced, with sourcing](bom.md) (~$10,400 estimate, April 2026) |
| v1 (the 2025 CAD) | 6 X10-S2 1:35, 4 X10 1:7, 12 X8 Pro | the X10-S2 is no longer offered | as v1.1, with the CAD's motors |

## Quick start

```bash
git clone https://github.com/Hyperspawn/dropbear_bom && cd dropbear_bom
python tools/cost.py                                  # v2 at public listing prices
python tools/cost.py --prices my_prices.csv           # your own prices (item,unit_usd); keep that file out of git
```

## v1.1 → v2

| | v1.1 | v2 | Change |
|---|---|---|---|
| Hip roll (2) | not installed | X8-120 | buy 2 |
| Hip yaw (2) | X10 1:7 | X8-120 | buy 2, free 2 X10 1:7 |
| Hip pitch (2) | CEM-60 | X8-120 | buy 2, free 2 CEM-60 |
| Knee (2) | CEM-60 | X10-200 | buy 2, free 2 CEM-60 |
| Ankles (4) | X8 Pro | X6-60 | buy 4, free 4 X8 Pro |
| Shoulder pitch (2) | X10 1:7 | X10-200 | buy 2, free 2 X10 1:7 |
| Shoulder roll (2) | X8 Pro | X8-120 | buy 2, free 2 X8 Pro |
| Elbow (2) | X8 Pro | X8-120 | buy 2, free 2 X8 Pro |
| Twist, wrist (4) | X8 Pro | X8 Pro | keep |
| Parts | | 56 printed, 8 in 7075, 16 re-machined | [dropbear_printables v2](https://github.com/Hyperspawn/dropbear_printables/tree/main/v2) |
| Bearings | | +2 608 at the feet, 4 higher-load at the knees | |

Why each motor: Dropbear [versions/v2](https://github.com/Hyperspawn/Dropbear/blob/main/versions/v2/README.md) and
[dropbear_actuators](https://github.com/Hyperspawn/dropbear_actuators).

## Prices

v2 prices are public store listings with their source and date (`bom.csv`). [bom.md](bom.md) prices every
v1.1 line with DigiKey / Mouser, LCSC and AliExpress sourcing and lead times. Quotes from suppliers are lower and
are not published; pass your own with `--prices`.

## How it fits

Part of **Hardware** (CAD, printed parts, BOM, electronics and firmware). Hub: [dropbear_hardware](https://github.com/Hyperspawn/dropbear_hardware). Neighbours: [dropbear_hardware](https://github.com/Hyperspawn/dropbear_hardware), [dropbear_cad](https://github.com/Hyperspawn/dropbear_cad), [dropbear_carapace](https://github.com/Hyperspawn/dropbear_carapace), [dropbear_printables](https://github.com/Hyperspawn/dropbear_printables), [dropbear_electronics](https://github.com/Hyperspawn/dropbear_electronics), [dropbear_firmware](https://github.com/Hyperspawn/dropbear_firmware), [Dropbear-Neck-Assembly](https://github.com/Hyperspawn/Dropbear-Neck-Assembly), [dropbear-feet](https://github.com/Hyperspawn/dropbear-feet).
The whole ecosystem: [Dropbear](https://github.com/Hyperspawn/Dropbear) (start there) · docs: [dropbear_docs](https://github.com/Hyperspawn/dropbear_docs).

## Licence

Code: [PolyForm Noncommercial 1.0.0](LICENSE). Everything else (CAD, models, docs, images, video, data, weights): [CC BY-NC-SA 4.0](LICENSE-ASSETS). Noncommercial use, sharing and remixing are welcome; commercial use needs a license from [Hyperspawn](https://hyperspawn.co) (priyanshu@hyperspawn.co). Files published here before 2026-11-30 keep the MIT licence they were published under (LICENSE-2025). "Dropbear" and "Hyperspawn" are trademarks: see [TRADEMARKS.md](TRADEMARKS.md).
