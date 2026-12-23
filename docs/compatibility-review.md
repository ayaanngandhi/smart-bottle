# Component compatibility and fit review

Status: desktop review of manufacturer documentation and official 3D models, 2026-12-23. **No bench test has been run.** This document resolves interface/mechanical questions that can be answered from drawings and datasheets, and flags what only a physical test can settle.

Evidence labels follow the README: **Documented** (manufacturer states it), **Measured from CAD** (official STEP file measured in this review), **Estimate**, **Unknown / test required**.

## Components reviewed

- Radxa ZERO 3W (board candidate; includes the official v1.x 3D STEP with the 40-pin header fitted)[1][2][3]
- Waveshare 2.8inch HDMI LCD (H), SKU 21316 (display candidate; official 3D STEP)[4][5][6]
- Generic 105050 3000 mAh 3.7 V LiPo pack (battery candidate; no exact-manufacturer drawing)[7][8][9]

The repository now carries the component STEP files plus a fit-check assembly in `cad/stp/`. See `cad/README.md` and `cad/fit_check_report.json` for the machine-readable numbers.

## 1. Radxa ZERO 3W — verified facts

| Item | Finding | Label |
|---|---|---|
| Board size | 65 × 30 mm; official STEP bbox 65.02 × 31.51 × 12.98 mm including connector overhang and fitted 40-pin header | Documented / Measured from CAD |
| Height without header | ≈ 7.6 mm (z −4.48 to +3.16 mm in the official model once the 8.5 mm header is removed) | Measured from CAD |
| SoC / RAM / storage | RK3566 quad Cortex-A55, 1–8 GB LPDDR4, eMMC 0–64 GB + microSD | Documented |
| Video | 1× Micro HDMI (HDMI 2.0, CEC), up to 1080p60 | Documented |
| USB | USB-C 1 = USB 2.0 OTG **and** 5 V power input; USB-C 2 = USB 3.2 Gen 1 host | Documented |
| USB-C 2 current cap | Manufacturer brief states the USB 3.0 host Type-C is limited to 500 mA | Documented |
| Power input | 5 V only, 5 V/2 A on USB-C 1; FAQ recommends a ≥15 W supply for stable operation; 5 V also available on GPIO pins 2 & 4 | Documented[1][10] |
| Wireless | Wi-Fi 6 + Bluetooth 5.4 with BLE; onboard or external antenna selected in software | Documented |
| Ambient / thermals | 0–50 °C ambient operating range; SoC throttles at 85 °C; sustained high load may need extra cooling | Documented |
| Mounting holes | 4× Ø2.82 mm at (3.55, 3.60), (3.60, 26.45), (61.40, 3.60), (61.40, 26.50) mm from the board corner (57.85 × 22.85 mm pattern) | Measured from CAD (official DXF) |
| Connector edge | Micro HDMI at X 9.2–15.7 mm, USB-C 1 at 37.1–46.0 mm, USB-C 2 at 49.6–58.5 mm — all on the Y = 0 long edge, top side, 3.0–3.2 mm tall, overhanging the edge by 1.25–1.5 mm | Measured from CAD |
| 40-pin header | On the opposite long edge (Y 24.1–29.2 mm), up to 8.5 mm above the board plane in the official model | Measured from CAD |
| microSD | Underside, mouth at the X = 0 short edge | Measured from CAD |
| Audio | No 3.5 mm jack and no speaker driver onboard (RK817 codec is on-module only; no external audio connector in the brief) | Documented |

## 2. Waveshare 2.8inch HDMI LCD (H) — verified facts

| Item | Finding | Label |
|---|---|---|
| Panel | 2.8-inch IPS, 480 × 640 native (portrait default), 5-point capacitive touch, 6H toughened glass, optical bonding, adjustable backlight | Documented[4][5] |
| Overall size | **66.55 × 57.8 × 15.2 mm** (official STEP bounding box) | Measured from CAD |
| Glass/display window | ≈ 57.9 × 43.6 mm, offset toward the +X/−Y side of the module; margins ≈ 7.1 mm on the button (−X) edge and ≈ 10.3 mm on the +Y edge | Measured from CAD |
| Depth | Front glass face to rear PCB ≈ 6.95 mm; rear components extend to 15.2 mm total | Measured from CAD |
| Rear standoffs | 4× Ø5.5 mm bosses, 8.2 mm tall above the PCB, Ø2.0 mm holes at ≈ (−29.9, 25.0), (−29.7, −24.0), (28.3, −23.9), (28.3, 25.0) mm → ≈ 58.1 × 48.9 mm pattern | Measured from CAD |
| Ports on −Y edge | HDMI body ≈ X −8.5..5.5, Y −29.2..−18.2, Z 2.7..7.7; USB-C Power&Touch ≈ X −25.1..−18.9, Y −28.7..−21.4, Z 2.0..4.9; touch-selector switch ≈ X 17.7..19.2, Y −26.9..−24.9 | Measured from CAD |
| Edge buttons | 3 buttons on the −X edge (Y ≈ −17.6..−11.6, −8.9..−2.9, −0.2..5.8 mm) for backlight power/brightness | Measured from CAD |
| Touch | Onboard dual-touch circuitry; hardware selector switch: **USB** (USB-C Power&Touch port, HID) or **I²C** (pogo/GPIO) | Documented[4][5] |
| Power | 5 V through the USB-C Power&Touch port; Waveshare publishes no current figure for this exact SKU. Sibling 2.8inch DPI LCD is listed at 5 V / 160 mA (≈ 0.8 W) as a rough reference only | Documented / Estimate |
| Supported hosts | Documented for Raspberry Pi, Jetson Nano and Windows PCs; **Android/Radxa is not listed** | Documented[4][5] |
| Resolution requirement | Wiki says the host must be set to 480 × 640 yourself; Raspberry Pi config uses custom 480×640@60 HDMI timings, "otherwise the LCD screen will not work". No 1080p input or hardware scaler is documented | Documented[5] |

## 3. Battery candidate (generic 105050 3000 mAh)

| Item | Finding | Label |
|---|---|---|
| Model naming | 105050 = ≈ 10 mm thick × 50 mm × 50 mm face | Documented[7][9] |
| Dimensions / tolerance | 10 ± 0.2 × 50 ± 0.5 × 50 ± 4 mm (worst case 10.2 × 50.5 × 54.0 mm) | Documented (generic 105050 datasheet)[8] |
| Capacity / energy | 3000 mAh, 3.7 V nominal → 11.1 Wh; 49–54 g; 100 mm cable + protection PCB on the NOVA listing | Documented / listing snapshot[7][9] |
| Charging | 0.2C standard charge ≈ 600 mA; rapid 1C ≈ 3 A (generic 105050 data) | Documented (generic)[8] |
| Continuous discharge | **Not documented for the exact NOVA part.** Generic 105050 cells are typically 0.5C–1C; must obtain a datasheet before design | Unknown / test required |
| Charger / 5 V boost / power path | **Not selected.** No charger, boost converter, protection review, switch or fuel gauge exists yet | Unknown |

## 4. Compatibility findings

### 4.1 Display ↔ Radxa video: needs a bench check; 480×640 mode is the risk

- Radxa has a Micro HDMI output (up to 1080p60) and the display has a standard HDMI input. A **Micro HDMI (male) → HDMI (male) cable** is required.[1][4]
- Radxa's older ZERO Android preparation page says HDMI resolution depends on the monitor (the board adapts to the monitor's reported mode); the ZERO 3 Android preparation page does not document a resolution selector. Waveshare's wiki, however, requires the host to set **480 × 640** explicitly (Raspberry Pi: custom `hdmi_timings=480 … 640 … 60 … 42000000 6`), and Waveshare documents support only for Raspberry Pi / Jetson Nano / Windows. It does **not** document 1080p input support or an internal scaler.[1][4][5][13]
- **Risk:** if the display does not present a 480×640 EDID that Radxa Android accepts, the board may output 1080p and the panel may stay blank or show an unsupported-mode message. This is the single biggest functional unknown; it must be resolved on the bench (or with an EDID emulator/forced modeline) before freezing the enclosure.

### 4.2 Touch: USB-C host path is the low-risk route

- Set the display's touch selector switch to **USB** and connect the display's USB-C Power&Touch port to Radxa **USB-C 2 (host)** with a USB-C to USB-C cable. USB HID multi-touch has a good chance of working with Android's generic input stack, but Waveshare does not document Android support.[4][5]
- **Power limit:** Radxa's brief caps the USB-C 2 host port at **500 mA**. The display draws its power through this same port. 500 mA must cover backlight + HDMI board + touch. The exact current is unmeasured (sibling DPI panel reference 160 mA at 5 V); measure it at intended brightness. If it exceeds 500 mA, power the display from the 5 V rail through a powered hub/splitter while keeping USB data to the host.
- The I²C touch alternative needs wiring to the Radxa 40-pin header and a Linux/Android touch driver — not documented for Android, so treat as fallback only.[4][5]

### 4.3 Power: the current single-cell 3000 mAh candidate is undersized

- Radxa spec: 5 V/2 A (10 W) on USB-C 1; Radxa FAQ recommends **≥15 W**. Display adds ≈ 0.8–2 W. Realistic load at the 5 V rail: ≈ 11–17 W.[1][10]
- 11.1 Wh pack, 85 % converter efficiency → usable ≈ 9.4 Wh → **≈ 0.55–0.85 h** (33–51 min) at full load, before cutoff margin. Idle/clock-only runtime will be longer but is unmeasured.
- Current at 3.7 V for 11–17 W through a boost converter: ≈ **3.4–5.0 A** (1.1–1.7C). A generic 105050 is typically rated 0.5C–1C continuous, so the candidate cell likely cannot sustain full load safely — risk of sag, protection trip, or over-discharge.
- **Conclusion:** the battery, charger, boost converter, power-path and fuel gauge form an unresolved block. Do not build or charge a cell until a reviewed design exists. Prefer a higher-capacity or ≥2C-rated pack (or lower-power load), plus a 5 V/≥2.5 A boost with proper charge management; recheck cell datasheet and dimensions before ordering.[7][8]

### 4.4 Audio

- The Radxa board has no 3.5 mm jack and the display has no speakers. Audio path is **Bluetooth 5.4** (works with Android) or a USB-C audio dongle. Plan for Bluetooth headphones/speaker; do not assume HDMI audio has an output.[1]

### 4.5 Software

- Radxa's Android download page lists one image: **Radxa Zero 3 W/E Android 11**, linked to release `radxa-zero3-we-android11-rkr12-20240111` (zip ≈ 797 MB). No Android 14 image is listed; GMS/Play Store presence and Play Protect certification are unverified.[11]
- Apple Music and YouTube Premium require on-device install/login/DRM testing; do not promise protected playback or offline downloads from another device's behaviour. Linux (Radxa OS/Debian) remains the documented fallback OS.[4][12]

### 4.6 Mechanical fit

- All three parts fit in a **70 × 70 mm XY footprint**: the official-part assembly measures **66.55 × 57.8 × 42.38 mm** with 2 mm gaps between display, Radxa board and battery (worst-case 54 × 50.5 × 10.2 mm battery envelope).
- Height breakdown (header SKU): display 15.2 + 2 gap + Radxa 12.98 + 2 gap + battery 10.2 = **42.38 mm**. Using the **headerless Radxa SKU** removes ~5.3 mm (board ≈ 7.6 mm thick), giving **≈ 37.0 mm**.
- **70 × 70 mm is not viable as the outer enclosure size with 2 mm walls**: inner space would be 66 × 66 mm, smaller than the 66.55 mm display. Minimum outer footprint with 2 mm walls and 0.5 mm clearance is ≈ **72 × 63 mm**; recommended working envelope **≈ 74 × 64 × 48 mm** (adds print tolerance + 2 mm front/rear walls). 70 × 70 only works as an outer size with ≤ 1.4 mm walls and near-zero clearance.
- Mounting patterns differ: display 4× Ø2.0 at ≈ 58.1 × 48.9 mm; Radxa 4× Ø2.82 at 57.85 × 22.85 mm. Both need their own standoffs/bosses.
- Ports live on edges: display HDMI/USB-C/switch/buttons on its −Y and −X edges; Radxa's HDMI/USB-C connectors on its Y = 0 long edge (and header/microSD on the other edges). Keep the Radxa connector edge on the same side as the display's port edge and leave plug + cable bend clearance in the wall design.
- The fit-check assembly is in `cad/stp/smart_bottle_cap_fit_check.stp` (packaging layout only — not an enclosure or print-ready design). The 2 mm gaps are minimum electrical/cable clearances; real wiring, battery isolation and connector overmolds need more.

### 4.7 Thermal and safety notes for the enclosure

- The Radxa ambient range is 0–50 °C and it throttles at 85 °C; a sealed cap also holds the LiPo cell. Keep the cell away from the SoC/PMIC, add a thermal path/vent path where possible, and measure cell + board temperatures under sustained video/charge load before trusting the design (see `power-and-safety.md`).[1]
- Keep the battery and all electronics outside the wetted bottle path; seal geometry is still unmeasured (task 1.4).

## 5. What still needs a physical test (ordered)

1. Flash the Android 11 image, connect Micro HDMI + USB-C touch; confirm 480×640 display lock, touch mapping/orientation and audio path.[11]
2. Measure display 5 V current at min/max brightness to check the 500 mA USB-C 2 budget.
3. Measure Radxa boot/idle/video current at 5 V; pick cell + boost/charger accordingly.
4. Confirm battery datasheet continuous-discharge rating and protection thresholds.
5. Measure the actual bottle cap/seal interface and decide whether a ~74 × 64 × 48 mm outer envelope is acceptable.
6. Print a non-powered fit model against the CAD assembly before fitting electronics.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://dl.radxa.com/zero3/docs/hw/3w/ (official 3D STEP, 2D DXF, schematic, product brief downloads)
[3] https://dl.radxa.com/zero3/docs/hw/3w/radxa_zero_3w_product_brief.pdf (Revision 1.12, 2026-09-20)
[4] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm (SKU 21316)
[5] https://www.waveshare.com/wiki/2.8inch_HDMI_LCD_(H)
[6] https://files.waveshare.com/upload/9/91/2.8inch_HDMI_LCD_%28H%29.zip (3D Drawing)
[7] https://robu.in/product/nova-105050-3000mah-3-7v-micro-lipo-battery-pack (listing snapshot)
[8] https://lithotop.com/ (105050 3000 mAh tolerance data: 10 ±0.2 × 50 ±0.5 × 50 ±4 mm)
[9] https://ecocell.com.au/product/lipo-3000-105050 (50 × 50 mm × 10 mm, 3000 mAh, 54 g)
[10] https://docs.radxa.com/en/zero/zero3/faq
[11] https://docs.radxa.com/en/zero/zero3/other-os/android/download
[12] https://docs.radxa.com/en/zero/zero3/other-os
[13] https://docs.radxa.com/en/zero/zero/other-os/android/preparation
