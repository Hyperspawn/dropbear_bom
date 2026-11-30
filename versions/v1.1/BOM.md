> **v1.1: the robot as built (written August 2025, kept as written).** The actuator lines here were the plan at the time; what was bought in 2024 is 4 CEM-60, 4 X10 1:7 and 12 X8 Pro (see the [version table](../../README.md)). v2 replaces the motors: [versions/v2](../v2/BOM.md).

## Dropbear Humonoid Robot — Bill of Materials

A clear, ready-to-purchase bill of materials for a Dropbear Build.

### Quick Procurement Summary

High-value items consolidated across all assemblies.

| Category | Item | Total |
|:--|:--|--:|
| Actuators | RMD X10 (Myactuator) | 2 |
| Actuators | RMD 10 (Myactuator) | 2 |
| Actuators | RMD X8 (Myactuator) | 4 |
| Actuators | RMD 8 (Myactuator) | 4 |
| Actuators | CEM 60 (Myactuator) | 6 |
| Control & Comms | ESP32 Module | 5 |
| Control & Comms | MCP2515 CAN Module | 4 |
| Compute | NVIDIA Jetson AGX Orin 64GB Dev Kit | 1 |
| Motion | NEMA 17 Stepper Motors | 6 |
| Motion | A4988 Stepper Drivers | 6 |
| Motion | A4988 Shield 24–48 V | 6 |
| Sensors | RealSense D455f Depth Camera | 1 |
| Networking | 4G LTE WiFi Router (WE826-Q) | 1 |
| Antennas | FPV 2.4 GHz RP‑SMA Antenna | 2 |
| Power | XT30 (Female) Connector | 8 |
| Power | XT60 (Female) Connector | 2 |
| Power | Power Splitter XT30 | 4 |
| Power | Power Splitter XT60 | 2 |
| Wiring | Silicon Wires | 5 m |
| Cooling | Easycargo 30 mm Fan (5 V / 3.3 V DC) | — |
| Wiring | Jumper Wires F–F | — |

#### Actuators
| Company | Item | Total |
|:--|:--|--:|
| Myactuator | RMD X10 S2 | 4 |
| Myactuator | RMD X8 Pro| 12 |
| Myactuator | CEM 60 | 6 |


3D printer recommended. or use the prepared files to give to your local 3d print shop and get printed parts to assemble with the rest of the parts.

#### Control & Comms
| Company | Item | Total |
|:--|:--|--:|
| Espressif | ESP32 Module | 5 |
| Generic | MCP2515 CAN Module | 4 |




### Total Roll-Up

Consolidated quantities across all assemblies.

#### Screws — Total

| Type | Size | Total |
|:--|:--|--:|
| Allen Socket Head | M3 × 10 | 24 |
| Allen Countersunk | M3 × 10 | 24 |
| Allen Socket Head | M4 × 10 | 119 |
| Allen Socket Head | M4 × 12 | 58 |
| Allen Socket Head | M4 × 16 | 157 |
| Allen Socket Head | M4 × 20 | 139 |
| Allen Socket Head | M4 × 25 | 22 |
| Allen Socket Head | M4 × 30 | 21 |
| Allen Socket Head | M4 × 35 | 46 |
| Allen Socket Head | M4 × 40 | 10 |
| Allen Socket Head | M4 × 45 | 14 |
| Allen Socket Head | M4 × 50 | 4 |
| Allen Socket Head | M4 × 55 | 8 |
| Allen Socket Head | M4 × 60 | 8 |
| Allen Socket Head | M4 × 70 | 12 |
| Allen Socket Head | M4 × 80 | 12 |
| Allen Socket Head | M4 × 85 | 8 |
| Allen Socket Head | M4 × 90 | 3 |
| Allen Countersunk | M4 × 10 | 16 |
| Allen Countersunk | M4 × 16 | 102 |
| Allen Socket Head | M5 × 35 | 8 |
| Allen Socket Head | M5 × 40 | 8 |
| Allen Socket Head | M5 × 45 | 8 |
| Allen Socket Head | M5 × 50 | 8 |
| Allen Socket Head | M6 × 20 | 2 |
| Allen Socket Head | M6 × 25 | 2 |
| Allen Socket Head | M6 × 50 | 8 |
| Allen Socket Head | M6 × 65 | 6 |
| Allen Socket Head | M8 × 30 | 4 |
| Allen Socket Head | M8 × 35 | 4 |
| Allen Socket Head | M8 × 40 | 3 |
| Allen Socket Head | M8 × 45 | 6 |
| Allen Socket Head | M8 × 55 | 6 |
| Allen Socket Head | M8 × 60 | 6 |
| Allen Socket Head | M8 × 90 | 2 |
| Allen Socket Head | M8 × 120 | 2 |
| Allen Socket Head | M8 × 170 | 1 |

#### Nuts & T‑Nuts — Total

| Type | Size | Total |
|:--|:--|--:|
| Hex‑Lock‑Nuts | M4 | 98 |
| Plain Hex‑Nuts | M5 | 24 |
| Hex‑Lock‑Nuts | M6 | 12 |
| Hex‑Lock‑Nuts | M8 | 5 |
| Extruded T‑Nuts | M4 | 92 |
| Extruded T‑Nuts | (unspecified, likely M4) | 155 |
| Plain Hex‑Nuts | (unspecified) | 5 |

#### Extrusion Profile Links (20×20 mm) — Total

| Length | Total |
|:--|--:|
| 85 mm | 1 |
| 100 mm | 12 |
| 150 mm | 16 |
| 200 mm | 11 |
| 250 mm | 2 |
| 300 mm | 3 |
| 350 mm | 1 |
| 400 mm | 2 |

### Table of Contents
- [Quick Procurement Summary](#quick-procurement-summary)
- [Actuators](#actuators)
- [Control & Comms](#control--comms)
- [Total Roll-Up](#total-roll-up)
- [Assembly Files](#assembly-files)
- [Torso](#torso)
  - [Fasteners](#torso-fasteners)
  - [Extrusion Profile Links (20×20 mm)](#torso-extrusion-profile-links-2020-mm)
  - [Hardware](#torso-hardware)
- [Arms](#arms)
  - [Fasteners](#arms-fasteners)
  - [Extrusion Profile Links (20×20 mm)](#arms-extrusion-profile-links-2020-mm)
  - [Hardware](#arms-hardware)
- [Head](#head)
  - [Fasteners](#head-fasteners)
  - [Mechanical Components](#head-mechanical-components)
  - [Hardware](#head-hardware)
- [Pelvic](#pelvic)
  - [Fasteners](#pelvic-fasteners)
  - [Extrusion Profile Links (20×20 mm)](#pelvic-extrusion-profile-links-2020-mm)
  - [Ball Bearings](#pelvic-ball-bearings)
  - [Hardware](#pelvic-hardware)
- [Legs](#legs)
  - [Fasteners](#legs-fasteners)
  - [Extrusion Profile Links (20×20 mm)](#legs-extrusion-profile-links-2020-mm)
  - [Ball Bearings](#legs-ball-bearings)
  - [Mechanical Components](#legs-mechanical-components)
  - [Hardware](#legs-hardware)
- [Tools Needed](#tools-needed)

---

## Assembly Files

- Torso: [assemblies/torso.md](assemblies/torso.md)
- Arms: [assemblies/arms.md](assemblies/arms.md)
- Head: [assemblies/head.md](assemblies/head.md)
- Pelvic: [assemblies/pelvic.md](assemblies/pelvic.md)
- Legs: [assemblies/legs.md](assemblies/legs.md)

---

## Torso

#### Torso — Fasteners {#torso-fasteners}

| Sr. No. | Size / Type              | Qty |
|:-------:|---------------------------|----:|
| 1 | Allen Socket Head M4 × 16 | 45 |
| 2 | Allen Socket Head M4 × 45 | 4 |
| 3 | Allen Socket Head M4 × 25 | 4 |
| 4 | Allen Socket Head M4 × 80 | 2 |
| 5 | Allen Socket Head M4 × 10 | 1 |
| 6 | Allen Socket Head M4 × 20 | 18 |
| 7 | Allen Countersunk M4 × 16 | 86 |
| 8 | Plain Hex-Nuts            | 5 |
| 9 | Extruded T-Nuts           | 155 |

#### Torso — Extrusion Profile Links (20×20 mm) {#torso-extrusion-profile-links-2020-mm}

| Sr. No. | Size (Length) | Qty |
|:-------:|----------------|----:|
| 1 | 100 mm | 6 |
| 2 | 150 mm | 8 |
| 3 | 200 mm | 10 |
| 4 | 300 mm | 1 |
| 5 | 350 mm | 1 |

#### Torso — Hardware {#torso-hardware}

| Sr. No. | Component                  | Qty |
|:-------:|----------------------------|----:|
| 1 | RMD X10 Actuator (Myactuator) | 2 |
| 2 | XT30 (Female) Connector       | 2 |
| 3 | Power Splitter XT30           | 1 |
| 4 | Silicon Wires                 | 1 m |

---

## Arms

#### Arms — Fasteners {#arms-fasteners}

| Sr. No. | Size / Type              | Qty |
|:-------:|---------------------------|----:|
| 1 | Allen Socket Head M4 × 10 | 42 |
| 2 | Allen Socket Head M4 × 12 | 18 |
| 3 | Allen Socket Head M4 × 16 | 30 |
| 4 | Allen Socket Head M4 × 20 | 44 |
| 5 | Allen Socket Head M4 × 25 | 10 |
| 6 | Allen Socket Head M4 × 30 | 4 |
| 7 | Allen Socket Head M4 × 35 | 14 |
| 8 | Allen Socket Head M4 × 40 | 8 |
| 9 | Allen Socket Head M5 × 35 | 8 |
| 10 | Allen Socket Head M5 × 40 | 8 |
| 11 | Allen Socket Head M5 × 45 | 8 |
| 12 | Allen Socket Head M5 × 55 | 8 |
| 13 | Allen Socket Head M6 × 20 | 2 |
| 14 | Allen Socket Head M6 × 25 | 2 |
| 15 | Allen Socket Head M6 × 50 | 8 |
| 16 | Hex-Lock-Nuts M4 | 36 |
| 17 | Plain Hex-Nuts M5 | 24 |
| 18 | Hex-Lock-Nuts M6 | 12 |
| 19 | Extruded T-Nuts M4 | 64 |

#### Arms — Extrusion Profile Links (20×20 mm) {#arms-extrusion-profile-links-2020-mm}

| Sr. No. | Size (Length) | Qty |
|:-------:|----------------|----:|
| 1 | 100 mm | 4 |
| 2 | 150 mm | 2 |

#### Arms — Hardware {#arms-hardware}

| Sr. No. | Component                  | Qty |
|:-------:|----------------------------|----:|
| 1 | RMD 8 Actuator (Myactuator)  | 4 |
| 2 | MCP2515 CAN Module           | 2 |
| 3 | ESP32 Module                 | 2 |
| 4 | XT30 (Female) Connector      | 4 |
| 5 | Power Splitter XT30          | 1 |
| 6 | Silicon Wires                | 1 m |

---

## Head

#### Head — Fasteners {#head-fasteners}

| Sr. No. | Size / Type              | Qty |
|:-------:|---------------------------|----:|
| 1 | Allen Socket Head M3 × 10 | 24 |
| 2 | Allen Socket Head M4 × 12 | 4 |
| 3 | Allen Socket Head M4 × 16 | 2 |
| 4 | Allen Socket Head M4 × 20 | 9 |
| 5 | Allen Socket Head M4 × 25 | 6 |
| 6 | Allen Socket Head M4 × 30 | 15 |
| 7 | Allen Socket Head M4 × 40 | 2 |
| 8 | Allen Socket Head M4 × 45 | 6 |
| 9 | Allen Socket Head M4 × 50 | 2 |
| 10 | Allen Socket Head M6 × 65 | 6 |
| 11 | Allen Countersunk M3 × 10 | 24 |
| 12 | Hex-Lock-Nuts M4 | 47 |

#### Head — Mechanical Components {#head-mechanical-components}

| Sr. No. | Component                         | Qty |
|:-------:|-----------------------------------|----:|
| 1 | Universal Joints (5×8 mm) | 6 |
| 2 | Universal Joints (8×8 mm) | 6 |
| 3 | Lead Screws — Nuts (4 starts) | 6 |

#### Head — Hardware {#head-hardware}

| Sr. No. | Component                                  | Notes / Vendor                                          | Qty |
|:-------:|--------------------------------------------|----------------------------------------------------------|----:|
| 1 | NEMA 17 Stepper Motors |  | 6 |
| 2 | A4988 Stepper Drivers |  | 6 |
| 3 | A4988 Shield 24–48 V |  | 6 |
| 4 | ESP32 Module |  | 1 |
| 5 | Jumper Wires F–F |  | — |
| 6 | NVIDIA Jetson AGX Orin 64GB Developer Kit | Amazon (product page) | 1 |
| 7 | 4G LTE Wireless WiFi Verizon Router (WE826-Q) | Amazon (product page) | 1 |
| 8 | RealSense Depth Camera D455f | Manufacturer product page | 1 |
| 9 | FPV Small WiFi Antenna 2.4 GHz (RP-SMA Male) | Note: RP pin — 2 with cable, 4 without (match router ports) | 2 |
| 10 | Easycargo 30 mm Fan (5 V / 3.3 V DC) | Amazon (product page) | — |

---

## Pelvic

#### Pelvic — Fasteners {#pelvic-fasteners}

| Sr. No. | Size / Type              | Qty |
|:-------:|---------------------------|----:|
| 1 | Allen Socket Head M4 × 10 | 12 |
| 2 | Allen Socket Head M4 × 12 | 28 |
| 3 | Allen Socket Head M4 × 16 | 26 |
| 4 | Allen Socket Head M4 × 20 | 12 |
| 5 | Allen Socket Head M4 × 35 | 2 |
| 6 | Allen Socket Head M4 × 45 | 2 |
| 7 | Allen Socket Head M4 × 55 | 8 |
| 8 | Allen Socket Head M4 × 60 | 4 |
| 9 | Allen Socket Head M4 × 70 | 12 |
| 10 | Allen Socket Head M4 × 85 | 4 |
| 11 | Allen Socket Head M4 × 90 | 3 |
| 12 | Allen Socket Head M8 × 40 | 3 |
| 13 | Allen Socket Head M8 × 55 | 2 |
| 14 | Allen Socket Head M8 × 170 | 1 |
| 15 | Extruded T-Nuts M4 | 28 |
| 16 | Hex-Lock-Nuts M4 | 15 |
| 17 | Hex-Lock-Nuts M8 | 5 |

#### Pelvic — Extrusion Profile Links (20×20 mm) {#pelvic-extrusion-profile-links-2020-mm}

| Sr. No. | Size (Length) | Qty |
|:-------:|----------------|----:|
| 1 | 150 mm | 2 |
| 2 | 200 mm | 1 |
| 3 | 85 mm | 1 |

#### Pelvic — Ball Bearings {#pelvic-ball-bearings}

| Sr. No. | Size  | Qty |
|:-------:|-------|----:|
| 1 | 8×22 mm | 12 |

#### Pelvic — Hardware {#pelvic-hardware}

| Sr. No. | Component                  | Qty |
|:-------:|----------------------------|----:|
| 1 | RMD 10 Actuator (Myactuator) | 2 |
| 2 | CEM 60 Actuator (Myactuator) | 2 |
| 3 | MCP2515 CAN Module           | 1 |
| 4 | ESP32 Module                 | 1 |
| 5 | XT30 (Female) Connector      | 1 |
| 6 | XT60 (Female) Connector      | 1 |
| 7 | Power Splitter XT30          | 1 |
| 8 | Power Splitter XT60          | 1 |
| 9 | Silicon Wires                | 1 m |

---

## Legs

#### Legs — Fasteners {#legs-fasteners}

| Sr. No. | Size / Type              | Qty |
|:-------:|---------------------------|----:|
| 1 | Allen Socket Head M4 × 10 | 64 |
| 2 | Allen Socket Head M4 × 12 | 8 |
| 3 | Allen Socket Head M4 × 16 | 54 |
| 4 | Allen Socket Head M4 × 20 | 56 |
| 5 | Allen Socket Head M4 × 25 | 2 |
| 6 | Allen Socket Head M4 × 30 | 2 |
| 7 | Allen Socket Head M4 × 35 | 30 |
| 8 | Allen Socket Head M4 × 45 | 2 |
| 9 | Allen Socket Head M4 × 50 | 2 |
| 10 | Allen Socket Head M4 × 60 | 4 |
| 11 | Allen Socket Head M4 × 80 | 10 |
| 12 | Allen Socket Head M4 × 85 | 4 |
| 13 | Allen Socket Head M5 × 45 | 8 |
| 14 | Allen Socket Head M5 × 50 | 8 |
| 15 | Allen Socket Head M8 × 30 | 4 |
| 16 | Allen Socket Head M8 × 35 | 4 |
| 17 | Allen Socket Head M8 × 45 | 6 |
| 18 | Allen Socket Head M8 × 55 | 4 |
| 19 | Allen Socket Head M8 × 60 | 6 |
| 20 | Allen Socket Head M8 × 90 | 2 |
| 21 | Allen Socket Head M8 × 120 | 2 |
| 22 | Allen Countersunk M4 × 10 | 16 |
| 23 | Allen Countersunk M4 × 16 | 16 |

#### Legs — Extrusion Profile Links (20×20 mm) {#legs-extrusion-profile-links-2020-mm}

| Sr. No. | Size (Length) | Qty |
|:-------:|----------------|----:|
| 1 | 100 mm | 2 |
| 2 | 150 mm | 4 |
| 3 | 400 mm | 2 |
| 4 | 300 mm | 2 |
| 5 | 250 mm | 2 |

#### Legs — Ball Bearings {#legs-ball-bearings}

| Sr. No. | Size  | Qty |
|:-------:|-------|----:|
| 1 | 8×22 mm | 36 |

#### Legs — Mechanical Components {#legs-mechanical-components}

| Sr. No. | Component                                   | Qty |
|:-------:|---------------------------------------------|----:|
| 1 | Tie Rods (8 mm × 210 mm) | 2 |
| 2 | Tie Rods (8 mm × 290 mm) | 2 |
| 3 | Rod End Bearings (Female if not equipped with tie rods) | 8 |

#### Legs — Hardware {#legs-hardware}

| Sr. No. | Component                  | Qty |
|:-------:|----------------------------|----:|
| 1 | RMD X8 Actuator (Myactuator) | 4 |
| 2 | CEM 60 Actuator (Myactuator) | 4 |
| 3 | MCP2515 CAN Module           | 1 |
| 4 | ESP32 Module                 | 1 |
| 5 | XT30 (Female) Connector      | 1 |
| 6 | XT60 (Female) Connector      | 1 |
| 7 | Power Splitter XT30          | 1 |
| 8 | Power Splitter XT60          | 1 |
| 9 | Silicon Wires                | 2 m |

---

## Tools Needed

- Allen keys: M3, M4, M5, M6, M8
- Spanner set
- Soft hammer / rubber mallet
- Drill machine
- Soldering iron set
- Plier
- Digital multimeter
- Screwdriver set


