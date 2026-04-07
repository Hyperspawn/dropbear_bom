# Dropbear — Bill of Materials

A complete, ready-to-purchase bill of materials for the Dropbear Humanoid Robot, organized by assembly. Quantities are per robot unless noted. All prices are approximate retail (2024–2025) in USD. See **Cost Summary** at the bottom for total build cost.

> **Target build cost: < $10,000 USD**

---

## Table of Contents

- [Cost Summary](#cost-summary)
- [Torso](#torso)
- [Arms](#arms)
- [Head & Computing](#head--computing)
- [Pelvic](#pelvic)
- [Legs](#legs)
- [Power System](#power-system)
- [Tools Needed](#tools-needed)
- [Sourcing Notes](#sourcing-notes)

---

## Cost Summary

| Subsystem | Est. Cost (USD) |
|-----------|----------------:|
| Torso (actuators + structural) | ~$1,650 |
| Arms (actuators + electronics) | ~$1,350 |
| Head & Computing (Jetson, sensors) | ~$3,050 |
| Pelvic (actuators + structural) | ~$1,800 |
| Legs (actuators + structural) | ~$1,950 |
| Power System (batteries, BMS, charger) | ~$350 |
| Fasteners & misc hardware | ~$250 |
| **Estimated Total** | **~$10,400** |

> **Note:** Cost can be reduced to ~$8,500 by sourcing actuators via LCSC/JLCPCB group orders or using the Jetson Orin NX 16GB (~$500) instead of the AGX Orin 64GB.

---

## Torso

### Torso — Actuators & Electronics

| # | Component | Specs | Qty | Unit Price | Total | DigiKey / Mouser | LCSC / JLCPCB | AliExpress | Lead Time |
|:---:|-----------|-------|:---:|:---:|:---:|---|---|---|---|
| 1 | RMD-X10 Actuator | 24–48 V, CAN, 50 Nm | 2 | $650 | $1,300 | [MyActuator direct](https://www.myactuator.com) | N/A | [AliExpress](https://www.aliexpress.com/w/wholesale-RMD-X10.html) | 2–4 weeks |
| 2 | XT30 Female Connector | 30 A rated | 2 | $0.80 | $1.60 | [DigiKey](https://www.digikey.com/en/products/filter/heavy-duty-connectors/734) | [LCSC](https://www.lcsc.com/search?q=XT30) | [AliExpress](https://www.aliexpress.com/w/wholesale-XT30-female.html) | In stock |
| 3 | XT30 Power Splitter | 1-to-2 splitter | 1 | $2.50 | $2.50 | [Amazon](https://www.amazon.com/s?k=XT30+power+splitter) | N/A | [AliExpress](https://www.aliexpress.com/w/wholesale-XT30-splitter.html) | In stock |
| 4 | Silicone Wire | 14 AWG, 1 m | 1 m | $3.00 | $3.00 | [Mouser](https://www.mouser.com/c/wire-cable/hook-up-wire/) | [LCSC](https://www.lcsc.com/search?q=silicone+wire) | [AliExpress](https://www.aliexpress.com/w/wholesale-silicone-wire-14awg.html) | In stock |

**Torso Actuators Subtotal: ~$1,307**

### Torso — Fasteners

| # | Size / Type | Qty | Unit Price | Total | Sourcing |
|:---:|-------------|:---:|:---:|:---:|---|
| 1 | Allen Socket Head M4 × 16 | 45 | $0.05 | $2.25 | [DigiKey](https://www.digikey.com) / [McMaster-Carr](https://www.mcmaster.com) / [LCSC](https://www.lcsc.com) |
| 2 | Allen Socket Head M4 × 45 | 4 | $0.08 | $0.32 | Same as above |
| 3 | Allen Socket Head M4 × 25 | 4 | $0.06 | $0.24 | Same as above |
| 4 | Allen Socket Head M4 × 80 | 2 | $0.12 | $0.24 | Same as above |
| 5 | Allen Socket Head M4 × 10 | 1 | $0.05 | $0.05 | Same as above |
| 6 | Allen Socket Head M4 × 20 | 18 | $0.05 | $0.90 | Same as above |
| 7 | Allen Countersunk M4 × 16 | 86 | $0.05 | $4.30 | Same as above |
| 8 | Plain Hex Nuts M4 | 5 | $0.05 | $0.25 | Same as above |
| 9 | Extruded T-Nuts M4 (slot 6) | 155 | $0.15 | $23.25 | [T-Nuts AliExpress](https://www.aliexpress.com/w/wholesale-t-nut-m4-slot6.html) |

**Torso Fasteners Subtotal: ~$32**

### Torso — Extrusion Profiles (20 × 20 mm, slot 6)

| # | Length | Qty | Unit Price | Total | Sourcing |
|:---:|--------|:---:|:---:|:---:|---|
| 1 | 100 mm | 6 | $1.20 | $7.20 | [Misumi](https://us.misumi-ec.com) / [OpenBuilds](https://openbuildspartstore.com) / [AliExpress](https://www.aliexpress.com/w/wholesale-2020-aluminum-extrusion.html) |
| 2 | 150 mm | 8 | $1.80 | $14.40 | Same as above |
| 3 | 200 mm | 10 | $2.40 | $24.00 | Same as above |
| 4 | 300 mm | 1 | $3.60 | $3.60 | Same as above |
| 5 | 350 mm | 1 | $4.20 | $4.20 | Same as above |

**Torso Extrusions Subtotal: ~$53**

---

## Arms

### Arms — Actuators & Electronics

| # | Component | Specs | Qty | Unit Price | Total | DigiKey / Mouser | LCSC / JLCPCB | AliExpress | Lead Time |
|:---:|-----------|-------|:---:|:---:|:---:|---|---|---|---|
| 1 | RMD-X6 Actuator | 24 V, CAN, 8 Nm | 4 | $280 | $1,120 | [MyActuator direct](https://www.myactuator.com) | N/A | [AliExpress](https://www.aliexpress.com/w/wholesale-RMD-X6.html) | 2–4 weeks |
| 2 | MCP2515 CAN Module | SPI CAN 2.0B, 1 Mbps | 2 | $4.50 | $9.00 | [DigiKey MCP2515](https://www.digikey.com/en/products/detail/microchip-technology/MCP2515-I-P/1184012) | [LCSC MCP2515](https://www.lcsc.com/search?q=MCP2515) | [AliExpress](https://www.aliexpress.com/w/wholesale-MCP2515-module.html) | In stock |
| 3 | ESP32 Module (38-pin) | 240 MHz dual-core, WiFi/BT | 2 | $7.00 | $14.00 | [DigiKey ESP32](https://www.digikey.com/en/products/filter/rf-transceiver-modules/872) | [LCSC ESP32](https://www.lcsc.com/search?q=ESP32-WROOM) | [AliExpress](https://www.aliexpress.com/w/wholesale-ESP32-development-board.html) | In stock |
| 4 | XT30 Female Connector | 30 A | 4 | $0.80 | $3.20 | [DigiKey](https://www.digikey.com) | [LCSC](https://www.lcsc.com/search?q=XT30) | [AliExpress](https://www.aliexpress.com/w/wholesale-XT30-female.html) | In stock |
| 5 | XT30 Power Splitter | 1-to-2 | 1 | $2.50 | $2.50 | [Amazon](https://www.amazon.com/s?k=XT30+power+splitter) | N/A | [AliExpress](https://www.aliexpress.com/w/wholesale-XT30-splitter.html) | In stock |
| 6 | Silicone Wire | 14 AWG, 1 m | 1 m | $3.00 | $3.00 | [Mouser](https://www.mouser.com) | [LCSC](https://www.lcsc.com) | [AliExpress](https://www.aliexpress.com/w/wholesale-silicone-wire-14awg.html) | In stock |

**Arms Electronics Subtotal: ~$1,152**

### Arms — Fasteners

| # | Size / Type | Qty | Unit Price | Total |
|:---:|-------------|:---:|:---:|:---:|
| 1 | Allen Socket Head M4 × 10 | 42 | $0.05 | $2.10 |
| 2 | Allen Socket Head M4 × 12 | 18 | $0.05 | $0.90 |
| 3 | Allen Socket Head M4 × 16 | 30 | $0.05 | $1.50 |
| 4 | Allen Socket Head M4 × 20 | 44 | $0.05 | $2.20 |
| 5 | Allen Socket Head M4 × 25 | 10 | $0.06 | $0.60 |
| 6 | Allen Socket Head M4 × 30 | 4 | $0.06 | $0.24 |
| 7 | Allen Socket Head M4 × 35 | 14 | $0.07 | $0.98 |
| 8 | Allen Socket Head M4 × 40 | 8 | $0.07 | $0.56 |
| 9 | Allen Socket Head M5 × 35 | 8 | $0.08 | $0.64 |
| 10 | Allen Socket Head M5 × 40 | 8 | $0.08 | $0.64 |
| 11 | Allen Socket Head M5 × 45 | 8 | $0.08 | $0.64 |
| 12 | Allen Socket Head M5 × 55 | 8 | $0.10 | $0.80 |
| 13 | Allen Socket Head M6 × 20 | 2 | $0.08 | $0.16 |
| 14 | Allen Socket Head M6 × 25 | 2 | $0.08 | $0.16 |
| 15 | Allen Socket Head M6 × 50 | 8 | $0.10 | $0.80 |
| 16 | Hex Lock Nuts M4 | 36 | $0.06 | $2.16 |
| 17 | Plain Hex Nuts M5 | 24 | $0.06 | $1.44 |
| 18 | Hex Lock Nuts M6 | 12 | $0.08 | $0.96 |
| 19 | Extruded T-Nuts M4 | 64 | $0.15 | $9.60 |

> Sourcing: [McMaster-Carr](https://www.mcmaster.com) (US), [Würth Elektronik](https://www.wuerth.com) (EU), [LCSC Hardware](https://www.lcsc.com) (Asia), [AliExpress Fasteners](https://www.aliexpress.com/w/wholesale-m4-socket-head-cap-screw.html)

**Arms Fasteners Subtotal: ~$27**

### Arms — Extrusion Profiles (20 × 20 mm)

| # | Length | Qty | Unit Price | Total |
|:---:|--------|:---:|:---:|:---:|
| 1 | 100 mm | 4 | $1.20 | $4.80 |
| 2 | 150 mm | 2 | $1.80 | $3.60 |

**Arms Extrusions Subtotal: ~$8**

---

## Head & Computing

### Head — Computing & Sensing

| # | Component | Specs | Qty | Unit Price | Total | Primary Source | Alternative | Lead Time |
|:---:|-----------|-------|:---:|:---:|:---:|---|---|---|
| 1 | NVIDIA Jetson AGX Orin 64GB Dev Kit | 275 TOPS, 64 GB LPDDR5 | 1 | $1,999 | $1,999 | [NVIDIA Store](https://store.nvidia.com/en-us/jetson/) / [DigiKey](https://www.digikey.com/en/products/detail/nvidia/945-13730-0050-000/18477380) | [Mouser](https://www.mouser.com/c/embedded-solutions/computing/embedded-computers/jetson/) | 4–8 weeks |
| 2 | Intel RealSense D455f Depth Camera | 1280×800, 90fps, IP52 | 1 | $399 | $399 | [Intel ARK](https://www.intelrealsense.com/depth-camera-d455/) / [Amazon](https://www.amazon.com/s?k=realsense+d455f) | [AliExpress D455](https://www.aliexpress.com/w/wholesale-realsense-d455.html) | 1–2 weeks |
| 3 | 4G LTE WiFi Router (WE826-Q) | Verizon/LTE, 802.11ac | 1 | $89 | $89 | [Amazon WE826-Q](https://www.amazon.com/s?k=WE826-Q+router) | [AliExpress](https://www.aliexpress.com/w/wholesale-WE826-Q.html) | In stock |
| 4 | FPV WiFi Antenna 2.4 GHz RP-SMA Male | 2 dBi, cable | 2 | $8 | $16 | [Amazon](https://www.amazon.com/s?k=fpv+antenna+rp-sma+2.4ghz) | [AliExpress](https://www.aliexpress.com/w/wholesale-fpv-antenna-rpsma.html) | In stock |
| 5 | Easycargo 30 mm Fan | 5 V / 3.3 V DC, ~5 CFM | 2 | $7 | $14 | [Amazon Easycargo 30mm](https://www.amazon.com/s?k=easycargo+30mm+fan) | [AliExpress](https://www.aliexpress.com/w/wholesale-30mm-5v-fan.html) | In stock |
| 6 | NEMA 17 Stepper Motor | 1.8°/step, 42 × 40 mm, 0.4 Nm | 6 | $15 | $90 | [DigiKey NEMA17](https://www.digikey.com/en/products/filter/stepper-motors/79) | [LCSC Stepper](https://www.lcsc.com/search?q=nema17+stepper) / [Amazon](https://www.amazon.com/s?k=nema+17+stepper) | In stock |
| 7 | A4988 Stepper Driver | 8-35 V, 2 A | 6 | $5 | $30 | [DigiKey A4988](https://www.digikey.com/en/products/detail/allegro-microsystems/A4988SETTR-T/2021745) | [LCSC A4988](https://www.lcsc.com/search?q=A4988) / [AliExpress](https://www.aliexpress.com/w/wholesale-A4988-driver.html) | In stock |
| 8 | A4988 Shield Board 24–48V | CNC shield breakout | 6 | $6 | $36 | [Amazon CNC Shield](https://www.amazon.com/s?k=A4988+driver+shield+board) | [AliExpress](https://www.aliexpress.com/w/wholesale-A4988-shield.html) | In stock |
| 9 | ESP32 Module (38-pin) | 240 MHz, WiFi/BT | 1 | $7 | $7 | [DigiKey](https://www.digikey.com) | [LCSC](https://www.lcsc.com/search?q=ESP32-WROOM) / [AliExpress](https://www.aliexpress.com/w/wholesale-ESP32-development-board.html) | In stock |
| 10 | Jumper Wires F–F 20 cm | 2.54 mm pitch | 40 pcs | $3 | $3 | [Amazon](https://www.amazon.com/s?k=jumper+wires+female+female) | [LCSC](https://www.lcsc.com/search?q=jumper+wires) / [AliExpress](https://www.aliexpress.com/w/wholesale-female-jumper-wire.html) | In stock |

**Head Computing Subtotal: ~$2,683**

> **Cost Reduction Tip:** Replace Jetson AGX Orin 64GB ($1,999) with Jetson Orin NX 16GB (~$499) to save ~$1,500. Suitable for initial dev/testing.

### Head — Fasteners

| # | Size / Type | Qty | Unit Price | Total |
|:---:|-------------|:---:|:---:|:---:|
| 1 | Allen Socket Head M3 × 10 | 24 | $0.04 | $0.96 |
| 2 | Allen Socket Head M4 × 12 | 4 | $0.05 | $0.20 |
| 3 | Allen Socket Head M4 × 16 | 2 | $0.05 | $0.10 |
| 4 | Allen Socket Head M4 × 20 | 9 | $0.05 | $0.45 |
| 5 | Allen Socket Head M4 × 25 | 6 | $0.06 | $0.36 |
| 6 | Allen Socket Head M4 × 30 | 15 | $0.06 | $0.90 |
| 7 | Allen Socket Head M4 × 40 | 2 | $0.07 | $0.14 |
| 8 | Allen Socket Head M4 × 45 | 6 | $0.08 | $0.48 |
| 9 | Allen Socket Head M4 × 50 | 2 | $0.08 | $0.16 |
| 10 | Allen Socket Head M6 × 65 | 6 | $0.12 | $0.72 |
| 11 | Allen Countersunk M3 × 10 | 24 | $0.04 | $0.96 |
| 12 | Hex Lock Nuts M4 | 47 | $0.06 | $2.82 |

**Head Fasteners Subtotal: ~$8**

### Head — Mechanical Components

| # | Component | Specs | Qty | Unit Price | Total | Sourcing |
|:---:|-----------|-------|:---:|:---:|:---:|---|
| 1 | Universal Joint 5 × 8 mm | Stainless steel | 6 | $3.50 | $21 | [Amazon](https://www.amazon.com/s?k=universal+joint+5x8mm) / [AliExpress](https://www.aliexpress.com/w/wholesale-universal-joint-5x8.html) |
| 2 | Universal Joint 8 × 8 mm | Stainless steel | 6 | $4.00 | $24 | [Amazon](https://www.amazon.com/s?k=universal+joint+8x8mm) / [AliExpress](https://www.aliexpress.com/w/wholesale-universal-joint-8x8.html) |
| 3 | Lead Screw Nut (4-start T8) | Brass, anti-backlash | 6 | $3.00 | $18 | [Amazon T8 nut](https://www.amazon.com/s?k=t8+lead+screw+nut+4+start) / [AliExpress](https://www.aliexpress.com/w/wholesale-t8-lead-screw-nut.html) |

**Head Mechanical Subtotal: ~$63**

---

## Pelvic

### Pelvic — Actuators & Electronics

| # | Component | Specs | Qty | Unit Price | Total | Primary Source | Alternative | Lead Time |
|:---:|-----------|-------|:---:|:---:|:---:|---|---|---|
| 1 | RMD-X10 Actuator | 24–48 V, CAN, 50 Nm | 2 | $650 | $1,300 | [MyActuator](https://www.myactuator.com) | [AliExpress](https://www.aliexpress.com/w/wholesale-RMD-X10.html) | 2–4 weeks |
| 2 | CEM-60 Actuator | 48 V, CAN, 20 Nm | 2 | $190 | $380 | [MyActuator](https://www.myactuator.com) | [AliExpress](https://www.aliexpress.com/w/wholesale-CEM-60-actuator.html) | 2–4 weeks |
| 3 | MCP2515 CAN Module | SPI CAN 2.0B | 1 | $4.50 | $4.50 | [DigiKey](https://www.digikey.com/en/products/detail/microchip-technology/MCP2515-I-P/1184012) | [LCSC](https://www.lcsc.com/search?q=MCP2515) | In stock |
| 4 | ESP32 Module (38-pin) | 240 MHz, WiFi/BT | 1 | $7.00 | $7.00 | [DigiKey](https://www.digikey.com) | [LCSC](https://www.lcsc.com/search?q=ESP32-WROOM) | In stock |
| 5 | XT30 Female Connector | 30 A | 1 | $0.80 | $0.80 | [DigiKey](https://www.digikey.com) | [AliExpress](https://www.aliexpress.com/w/wholesale-XT30-female.html) | In stock |
| 6 | XT60 Female Connector | 60 A | 1 | $1.20 | $1.20 | [DigiKey](https://www.digikey.com) | [LCSC](https://www.lcsc.com/search?q=XT60) / [AliExpress](https://www.aliexpress.com/w/wholesale-XT60-female.html) | In stock |
| 7 | XT30 Power Splitter | 1-to-2 | 1 | $2.50 | $2.50 | [Amazon](https://www.amazon.com/s?k=XT30+power+splitter) | [AliExpress](https://www.aliexpress.com/w/wholesale-XT30-splitter.html) | In stock |
| 8 | XT60 Power Splitter | 1-to-2 | 1 | $3.50 | $3.50 | [Amazon](https://www.amazon.com/s?k=XT60+power+splitter) | [AliExpress](https://www.aliexpress.com/w/wholesale-XT60-splitter.html) | In stock |
| 9 | Silicone Wire | 12 AWG, 1 m | 1 m | $4.00 | $4.00 | [Mouser](https://www.mouser.com) | [LCSC](https://www.lcsc.com) / [AliExpress](https://www.aliexpress.com/w/wholesale-silicone-wire-12awg.html) | In stock |

**Pelvic Electronics Subtotal: ~$1,703**

### Pelvic — Fasteners

| # | Size / Type | Qty | Unit Price | Total |
|:---:|-------------|:---:|:---:|:---:|
| 1 | Allen Socket Head M4 × 10 | 12 | $0.05 | $0.60 |
| 2 | Allen Socket Head M4 × 12 | 28 | $0.05 | $1.40 |
| 3 | Allen Socket Head M4 × 16 | 26 | $0.05 | $1.30 |
| 4 | Allen Socket Head M4 × 20 | 12 | $0.05 | $0.60 |
| 5 | Allen Socket Head M4 × 35 | 2 | $0.07 | $0.14 |
| 6 | Allen Socket Head M4 × 45 | 2 | $0.08 | $0.16 |
| 7 | Allen Socket Head M4 × 55 | 8 | $0.10 | $0.80 |
| 8 | Allen Socket Head M4 × 60 | 4 | $0.11 | $0.44 |
| 9 | Allen Socket Head M4 × 70 | 12 | $0.12 | $1.44 |
| 10 | Allen Socket Head M4 × 85 | 4 | $0.14 | $0.56 |
| 11 | Allen Socket Head M4 × 90 | 3 | $0.14 | $0.42 |
| 12 | Allen Socket Head M8 × 40 | 3 | $0.15 | $0.45 |
| 13 | Allen Socket Head M8 × 55 | 2 | $0.18 | $0.36 |
| 14 | Allen Socket Head M8 × 170 | 1 | $0.40 | $0.40 |
| 15 | Extruded T-Nuts M4 | 28 | $0.15 | $4.20 |
| 16 | Hex Lock Nuts M4 | 15 | $0.06 | $0.90 |
| 17 | Hex Lock Nuts M8 | 5 | $0.10 | $0.50 |

**Pelvic Fasteners Subtotal: ~$14**

### Pelvic — Extrusion Profiles (20 × 20 mm)

| # | Length | Qty | Unit Price | Total |
|:---:|--------|:---:|:---:|:---:|
| 1 | 150 mm | 2 | $1.80 | $3.60 |
| 2 | 200 mm | 1 | $2.40 | $2.40 |
| 3 | 85 mm | 1 | $1.10 | $1.10 |

**Pelvic Extrusions Subtotal: ~$7**

### Pelvic — Ball Bearings

| # | Size | Qty | Unit Price | Total | Sourcing |
|:---:|------|:---:|:---:|:---:|---|
| 1 | 8 × 22 × 7 mm (608ZZ) | 12 | $0.50 | $6.00 | [DigiKey Bearings](https://www.digikey.com/en/products/filter/bearings/472) / [Amazon](https://www.amazon.com/s?k=608zz+bearing) / [AliExpress](https://www.aliexpress.com/w/wholesale-608zz-bearing.html) |

---

## Legs

### Legs — Actuators & Electronics

| # | Component | Specs | Qty | Unit Price | Total | Primary Source | Alternative | Lead Time |
|:---:|-----------|-------|:---:|:---:|:---:|---|---|---|
| 1 | RMD-X8 Actuator | 24–48 V, CAN, 24 Nm | 4 | $420 | $1,680 | [MyActuator](https://www.myactuator.com) | [AliExpress](https://www.aliexpress.com/w/wholesale-RMD-X8.html) | 2–4 weeks |
| 2 | CEM-60 Actuator | 48 V, CAN, 20 Nm | 4 | $190 | $760 | [MyActuator](https://www.myactuator.com) | [AliExpress](https://www.aliexpress.com/w/wholesale-CEM-60-actuator.html) | 2–4 weeks |
| 3 | MCP2515 CAN Module | SPI CAN 2.0B | 1 | $4.50 | $4.50 | [DigiKey](https://www.digikey.com/en/products/detail/microchip-technology/MCP2515-I-P/1184012) | [LCSC](https://www.lcsc.com/search?q=MCP2515) | In stock |
| 4 | ESP32 Module (38-pin) | 240 MHz, WiFi/BT | 1 | $7.00 | $7.00 | [DigiKey](https://www.digikey.com) | [LCSC](https://www.lcsc.com/search?q=ESP32-WROOM) | In stock |
| 5 | XT30 Female Connector | 30 A | 1 | $0.80 | $0.80 | [DigiKey](https://www.digikey.com) | [AliExpress](https://www.aliexpress.com/w/wholesale-XT30-female.html) | In stock |
| 6 | XT60 Female Connector | 60 A | 1 | $1.20 | $1.20 | [DigiKey](https://www.digikey.com) | [AliExpress](https://www.aliexpress.com/w/wholesale-XT60-female.html) | In stock |
| 7 | XT30 Power Splitter | 1-to-2 | 1 | $2.50 | $2.50 | [Amazon](https://www.amazon.com/s?k=XT30+power+splitter) | [AliExpress](https://www.aliexpress.com/w/wholesale-XT30-splitter.html) | In stock |
| 8 | XT60 Power Splitter | 1-to-2 | 1 | $3.50 | $3.50 | [Amazon](https://www.amazon.com/s?k=XT60+power+splitter) | [AliExpress](https://www.aliexpress.com/w/wholesale-XT60-splitter.html) | In stock |
| 9 | Silicone Wire | 12 AWG, 2 m | 2 m | $4.00 | $8.00 | [Mouser](https://www.mouser.com) | [LCSC](https://www.lcsc.com) / [AliExpress](https://www.aliexpress.com/w/wholesale-silicone-wire-12awg.html) | In stock |

**Legs Electronics Subtotal: ~$2,467**

### Legs — Fasteners

| # | Size / Type | Qty | Unit Price | Total |
|:---:|-------------|:---:|:---:|:---:|
| 1 | Allen Socket Head M4 × 10 | 64 | $0.05 | $3.20 |
| 2 | Allen Socket Head M4 × 12 | 8 | $0.05 | $0.40 |
| 3 | Allen Socket Head M4 × 16 | 54 | $0.05 | $2.70 |
| 4 | Allen Socket Head M4 × 20 | 56 | $0.05 | $2.80 |
| 5 | Allen Socket Head M4 × 25 | 2 | $0.06 | $0.12 |
| 6 | Allen Socket Head M4 × 30 | 2 | $0.06 | $0.12 |
| 7 | Allen Socket Head M4 × 35 | 30 | $0.07 | $2.10 |
| 8 | Allen Socket Head M4 × 45 | 2 | $0.08 | $0.16 |
| 9 | Allen Socket Head M4 × 50 | 2 | $0.08 | $0.16 |
| 10 | Allen Socket Head M4 × 60 | 4 | $0.11 | $0.44 |
| 11 | Allen Socket Head M4 × 80 | 10 | $0.13 | $1.30 |
| 12 | Allen Socket Head M4 × 85 | 4 | $0.14 | $0.56 |
| 13 | Allen Socket Head M5 × 45 | 8 | $0.08 | $0.64 |
| 14 | Allen Socket Head M5 × 50 | 8 | $0.09 | $0.72 |
| 15 | Allen Socket Head M8 × 30 | 4 | $0.14 | $0.56 |
| 16 | Allen Socket Head M8 × 35 | 4 | $0.15 | $0.60 |
| 17 | Allen Socket Head M8 × 45 | 6 | $0.16 | $0.96 |
| 18 | Allen Socket Head M8 × 55 | 4 | $0.18 | $0.72 |
| 19 | Allen Socket Head M8 × 60 | 6 | $0.19 | $1.14 |
| 20 | Allen Socket Head M8 × 90 | 2 | $0.22 | $0.44 |
| 21 | Allen Socket Head M8 × 120 | 2 | $0.28 | $0.56 |
| 22 | Allen Countersunk M4 × 10 | 16 | $0.05 | $0.80 |
| 23 | Allen Countersunk M4 × 16 | 16 | $0.05 | $0.80 |

> Sourcing: [McMaster-Carr](https://www.mcmaster.com) (US), [Würth Elektronik](https://www.wuerth.com) (EU), [LCSC Hardware](https://www.lcsc.com) / [Taobao](https://www.taobao.com) (Asia), [AliExpress Fasteners](https://www.aliexpress.com/w/wholesale-m4-socket-head-cap-screw.html) (global)

**Legs Fasteners Subtotal: ~$23**

### Legs — Extrusion Profiles (20 × 20 mm)

| # | Length | Qty | Unit Price | Total |
|:---:|--------|:---:|:---:|:---:|
| 1 | 100 mm | 2 | $1.20 | $2.40 |
| 2 | 150 mm | 4 | $1.80 | $7.20 |
| 3 | 250 mm | 2 | $3.00 | $6.00 |
| 4 | 300 mm | 2 | $3.60 | $7.20 |
| 5 | 400 mm | 2 | $4.80 | $9.60 |

**Legs Extrusions Subtotal: ~$32**

### Legs — Ball Bearings

| # | Size | Qty | Unit Price | Total | Sourcing |
|:---:|------|:---:|:---:|:---:|---|
| 1 | 8 × 22 × 7 mm (608ZZ) | 36 | $0.50 | $18.00 | [Amazon](https://www.amazon.com/s?k=608zz+bearing) / [DigiKey](https://www.digikey.com) / [AliExpress](https://www.aliexpress.com/w/wholesale-608zz-bearing.html) |

### Legs — Mechanical Components

| # | Component | Specs | Qty | Unit Price | Total | Sourcing |
|:---:|-----------|-------|:---:|:---:|:---:|---|
| 1 | Tie Rod 8 mm × 210 mm | Steel, M8 thread ends | 2 | $6.00 | $12.00 | [Amazon](https://www.amazon.com/s?k=tie+rod+8mm+210mm) / [AliExpress](https://www.aliexpress.com/w/wholesale-tie-rod-8mm.html) |
| 2 | Tie Rod 8 mm × 290 mm | Steel, M8 thread ends | 2 | $7.00 | $14.00 | [Amazon](https://www.amazon.com/s?k=tie+rod+8mm+290mm) / [AliExpress](https://www.aliexpress.com/w/wholesale-tie-rod-8mm.html) |
| 3 | Rod End Bearing Female M8 | FK8 / M8 × 1.25 | 8 | $3.00 | $24.00 | [Amazon](https://www.amazon.com/s?k=rod+end+bearing+M8+female) / [AliExpress](https://www.aliexpress.com/w/wholesale-rod-end-bearing-m8.html) |

**Legs Mechanical Subtotal: ~$68**

---

## Power System

| # | Component | Specs | Qty | Unit Price | Total | Primary Source | Alternative | Lead Time |
|:---:|-----------|-------|:---:|:---:|:---:|---|---|---|
| 1 | Li-ion / LiPo Pack | 48 V, 20 Ah (960 Wh), pack | 1 | $180 | $180 | [Alibaba packs](https://www.alibaba.com/trade/search?q=48V+20Ah+lithium+pack) | [AliExpress](https://www.aliexpress.com/w/wholesale-48v-20ah-lithium-battery.html) | 2–4 weeks |
| 2 | BMS 48 V 40 A | Balancing BMS, NTC temp | 1 | $35 | $35 | [AliExpress BMS](https://www.aliexpress.com/w/wholesale-48v-40a-bms.html) | [LCSC BMS](https://www.lcsc.com/search?q=BMS+48V) | 1–2 weeks |
| 3 | 48 V Smart Charger | 54.6 V output, 10 A | 1 | $55 | $55 | [Amazon](https://www.amazon.com/s?k=48v+lithium+charger+10a) | [AliExpress](https://www.aliexpress.com/w/wholesale-48v-lithium-charger-10a.html) | In stock |
| 4 | Emergency Stop Button | 22 mm, NC, panel mount | 1 | $8 | $8 | [DigiKey E-stop](https://www.digikey.com/en/products/filter/pushbutton-switches/197) | [Amazon](https://www.amazon.com/s?k=emergency+stop+button+22mm) | In stock |
| 5 | Fuse Holder + 40 A Blade Fuse | Inline, 12–48 V | 2 | $5 | $10 | [DigiKey Fuse Holders](https://www.digikey.com/en/products/filter/fuse-holders/182) | [Amazon](https://www.amazon.com/s?k=inline+fuse+holder+40a) | In stock |
| 6 | Voltage Display Module | 48 V range, 3-wire | 1 | $5 | $5 | [Amazon](https://www.amazon.com/s?k=48v+voltage+display) | [AliExpress](https://www.aliexpress.com/w/wholesale-48v-voltage-display.html) | In stock |

**Power System Subtotal: ~$293**

---

## Tools Needed

| Tool | Est. Cost | Source |
|------|:---:|---|
| Allen key set (M3–M8) | $15 | [Amazon](https://www.amazon.com/s?k=allen+key+set+metric) |
| Spanner / wrench set (metric) | $20 | [Amazon](https://www.amazon.com/s?k=metric+wrench+set) |
| Rubber mallet / soft hammer | $10 | [Amazon](https://www.amazon.com/s?k=rubber+mallet) |
| Drill + bits | $50+ | Any hardware store |
| Soldering iron + solder + flux | $30 | [Amazon](https://www.amazon.com/s?k=soldering+iron+kit) |
| Needle-nose pliers + wire stripper | $15 | [Amazon](https://www.amazon.com/s?k=needle+nose+pliers+wire+stripper) |
| Digital multimeter | $20 | [Amazon](https://www.amazon.com/s?k=digital+multimeter) |
| Precision screwdriver set | $15 | [Amazon](https://www.amazon.com/s?k=precision+screwdriver+set) |
| Crimping tool (XT30/XT60) | $15 | [Amazon](https://www.amazon.com/s?k=xt30+crimping+tool) |

---

## Sourcing Notes

### Regional Suppliers

| Region | Supplier | Best For | URL |
|--------|----------|----------|-----|
| US | DigiKey | ICs, connectors, passives | https://www.digikey.com |
| US | Mouser | Same as DigiKey, broader ICs | https://www.mouser.com |
| US | McMaster-Carr | Fasteners, structural, bearings | https://www.mcmaster.com |
| US / Global | Amazon | Quick local delivery, misc | https://www.amazon.com |
| EU | DigiKey EU | Same as US DigiKey | https://www.digikey.de |
| EU | Würth Elektronik | Fasteners, connectors | https://www.wuerth.com |
| EU | RS Components | Industrial parts | https://www.rs-online.com |
| Asia | LCSC | SMD components, modules | https://www.lcsc.com |
| Asia | JLCPCB | PCB fab + PCBA + BOM | https://www.jlcpcb.com |
| Global | AliExpress | Cheap alternative parts, >2 wk | https://www.aliexpress.com |
| Global | Alibaba | Bulk actuators, battery packs | https://www.alibaba.com |
| Global | MyActuator | Brushless servo actuators | https://www.myactuator.com |
| Global | OpenBuilds | Aluminum extrusion, v-slot | https://openbuildspartstore.com |
| Global | Misumi | Precision extrusion + hardware | https://us.misumi-ec.com |

### Custom / Long Lead-Time Parts

| Part | Lead Time | Notes |
|------|-----------|-------|
| RMD-X10, X8, X6 Actuators | 2–4 weeks | Order early; group orders reduce cost |
| CEM-60 Actuators | 2–4 weeks | Same as above |
| Jetson AGX Orin 64GB Dev Kit | 4–8 weeks | Check NVIDIA/DigiKey stock, often on backorder |
| 48 V Li-ion Battery Pack | 2–4 weeks | Custom packs from Alibaba; verify UN38.3 cert for shipping |
| Custom PCBs (via JLCPCB) | 5–10 business days | Use JLCPCB SMT assembly to reduce hand-soldering |
| 20×20 Aluminum Extrusion (cut) | 1–2 weeks | Order pre-cut to length from Misumi for best fit |

### Cost Reduction Tips

1. **Jetson Orin NX 16GB** (~$499) instead of AGX Orin 64GB ($1,999) → saves ~$1,500 during prototyping
2. **Group-buy actuators** from Alibaba ($50–100 off per actuator on 10+ unit orders)
3. **JLCPCB PCBA** for CAN interface boards instead of hand-wiring MCP2515 modules → ~$30 total for all boards
4. **AliExpress fastener kits** (M4/M5/M6/M8 hex cap sets, ~$25 each) replace individual fastener sourcing
5. **Generic 20×20 extrusion** from AliExpress at ~$0.80/100mm vs Misumi at ~$1.20/100mm

---

*BOM version: 2025-Q2 | Maintainer: Hyperspawn | License: CC BY 4.0*
