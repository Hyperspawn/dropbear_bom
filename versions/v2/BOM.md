# Dropbear v2: bill of materials (the final actuators, November 2026)

v2 is v1.1 with new motors and the parts they changed. Everything not listed here (extrusions, the frame, the
fasteners of unchanged assemblies, electronics) is as in [v1.1](../v1.1/BOM.md). Machine-readable:
[bom.csv](bom.csv). Total it with `python tools/cost.py`.

## Motors

| Motor | Qty | Joints | Unit (public listing) | Line |
|---|---:|---|---:|---:|
| MyActuator X8-120 V4 | 10 | hip roll, hip yaw, hip pitch, shoulder roll, elbow (2 each) | $645 | $6,450 |
| MyActuator X10-200 V4.1 | 4 | knee, shoulder pitch (2 each) | ~$899 | $3,596 |
| MyActuator X6-60 V4 | 4 | ankle A and B (2 each) | $490 | $1,960 |
| MyActuator X8 Pro 1:9 V2 | 4 | upper-arm twist, wrist roll | kept | |
| NEMA 17 + lead screw | 6 | neck | kept | |
| **To buy** | **18** | | | **$12,006** |

Prices are public store listings (October 2026); quotes from MyActuator are lower and not published here. Freed from
v1.1: 4 CEM-60, 4 X10 1:7 and 8 of the 12 X8 Pros.

## Motor mounting (counted from the CAD)

| Item | Qty | Where |
|---|---:|---|
| M3 socket head cap screw | 140 | housing face: 10 per X8-120 and per X6-60, 4 mm of thread under the head |
| M4 socket head cap screw | 48 | X10-200 housing: 16 per knee motor, 8 per shoulder-pitch motor (into its back face) |
| M4 socket head cap screw | 168 | output flanges: 12 per X8-120 (PCD 55) and per X6-60 (PCD 44) |
| M5 socket head cap screw | 48 | output flanges: 12 per X10-200 (PCD 72) |
| 4 mm dowel pin | 32 | output flanges: 2 per X8-120, 3 per X10-200 |

Lengths depend on each part's thickness: take them from the STLs in dropbear_printables `v2/`.

## Parts to make

| Item | Qty | How |
|---|---:|---|
| Changed printed parts | 56 | print solid, about 2.1 kg of PLA (or PETG / PA-CF): dropbear_printables `v2/printed/` |
| Ankle cranks, 7075-T6 | 4 | machined, same shape as the printed v1 part: `v2/machined_7075/` |
| Hip hubs (hip roll, hip pitch), 7075-T6 | 4 | machined: `v2/machined_7075/` |
| Existing aluminium parts to re-machine | 16 | new bolt circles and reliefs: `v2/remachine_aluminium/` |

## Bearings

Three leg pivots on each side go past one 608's static rating (1.37 kN) in a lunge (dropbear_cad
`tools/bearing_check.py`):

| Item | Qty | Where |
|---|---:|---|
| 608 bearing (8 × 22 × 7) | +2 | a second one at each foot pivot (its boss grows 7 mm) |
| Higher-load bearing in the 8 × 22 × 7 envelope | 4 | the knee four-bar pins: no room for a second 608 (or a bigger pin and bearing) |

Give these pivots metal sleeves or PETG / PA-CF seats: printed seats under constant load creep.

Sources: Dropbear [versions/v2](https://github.com/Hyperspawn/Dropbear/blob/main/versions/v2/README.md) (why each
motor), [dropbear_cad](https://github.com/Hyperspawn/dropbear_cad) (fasteners, parts and bearings from the CAD).
