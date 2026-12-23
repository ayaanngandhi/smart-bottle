# Hardware and parts research

Status: desktop research + official CAD measurement, 2026-12-23. Nothing has been purchased or bench-tested. Prices/stock captured earlier remain stale snapshots; recheck before ordering. Full interface analysis is in `compatibility-review.md`.

## Candidate compute board — Radxa ZERO 3W

- **Board:** Rockchip RK3566, quad Cortex-A55 up to 1.6 GHz, 1/2/4/8 GB LPDDR4, optional eMMC 0/8/16/32/64 GB + microSD, Wi-Fi 6 / Bluetooth 5.4 with BLE, 40-pin GPIO header (may or may not be pre-soldered depending on SKU).[1][3]
- **Size:** 65 × 30 mm. Official 3D STEP bounding box is **65.02 × 31.51 × 12.98 mm** with the 40-pin header fitted and connector overhang included; removing the header leaves ≈ 7.6 mm thickness (z −4.48 to +3.16 mm in the model).[2]
- **Video:** 1× Micro HDMI (HDMI 2.0, CEC), up to 1080p60.[1][3]
- **USB:** USB-C 1 = USB 2.0 OTG and 5 V power input; USB-C 2 = USB 3.2 Gen 1 host (brief states max 500 mA on this host port).[3]
- **Power:** 5 V only, 5 V/2 A adapter on USB-C 1; FAQ recommends a ≥15 W supply for stable operation; 5 V also available on GPIO pins 2 & 4.[1][3][10]
- **Thermals:** 0–50 °C ambient operating range, SoC throttles at 85 °C; sustained loads may need supplementary cooling.[3]
- **Mounting:** 4× Ø2.82 mm holes at (3.55, 3.60), (3.60, 26.45), (61.40, 3.60), (61.40, 26.50) mm from the board corner → 57.85 × 22.85 mm pattern (official 2D DXF).[2]
- **Connector layout (official STEP):** all three external connectors are on the Y = 0 long edge and overhang it by 1.25–1.5 mm: Micro HDMI X ≈ 9.2–15.7 mm, USB-C 1 X ≈ 37.1–46.0 mm, USB-C 2 X ≈ 49.6–58.5 mm. The 40-pin header is on the opposite long edge; microSD mouth is on the X = 0 short edge (underside).[2]
- **Android image:** Radxa lists **Radxa Zero 3 W/E Android 11** only, linked to release `radxa-zero3-we-android11-rkr12-20240111` (zip ≈ 797 MB). Android 14, Google Play and Play Protect certification are not established.[11]
- **SKU discipline:** the documented 4 GB/32 GB/header SKU from earlier research was Hubtronics `RS107-D4E32H1W15` (₹6,099, 0 in stock when captured). "H1" means header fitted; the headerless equivalent is ≈ 5.3 mm thinner, relevant to cap height. Record exact SKU, RAM/eMMC, header and antenna option; do not conflate ZERO 3W with 3E.[1]

## Candidate display — Waveshare 2.8inch HDMI LCD (H), SKU 21316

- **Panel:** 2.8-inch IPS, 480 × 640 native (portrait default), 5-point capacitive touch, 6H toughened glass, optical bonding, adjustable backlight. Three hardware buttons on one edge control backlight power/brightness.[4][5]
- **Official 3D dimensions:** overall **66.55 × 57.8 × 15.2 mm** (STEP bbox, includes rear connectors/standoffs). Front glass face to rear PCB ≈ 6.95 mm; glass/display window ≈ 57.9 × 43.6 mm, offset within the module (≈ 7.1 mm margin on the −X button edge, ≈ 10.3 mm on +Y).[6]
- **Mounting:** 4× rear bosses Ø5.5 × 8.2 mm tall with Ø2.0 mm holes at ≈ (−29.9, 25.0), (−29.7, −24.0), (28.3, −23.9), (28.3, 25.0) mm → ≈ 58.1 × 48.9 mm pattern.[6]
- **Connectors (STEP):** on the −Y edge: HDMI body X ≈ −8.5..5.5, Y ≈ −29.2..−18.2; USB-C Power&Touch X ≈ −25.1..−18.9, Y ≈ −28.7..−21.4; touch interface selector switch X ≈ 17.7..19.2; three backlight buttons on the −X edge.[6]
- **Touch:** dual-touch circuitry, selector switch USB (USB-C HID) or I²C (pogo/GPIO). Waveshare documents Raspberry Pi, Jetson Nano and Windows — **not Android/Radxa**.[4][5]
- **Resolution / power:** host must be set to 480 × 640 (RPi config uses custom 480×640@60 HDMI timings; "otherwise the LCD screen will not work"). Waveshare publishes no current draw for this SKU; sibling 2.8inch DPI LCD is listed at 5 V / 160 mA (≈ 0.8 W) as a rough reference only.[5]
- **Price snapshot:** Waveshare product page showed US$48.99 (before shipping/tax/India import); recheck. Captured seller data did not establish an India landed quote.[4]

## Candidate battery — 105050 3000 mAh 3.7 V LiPo

- **Listing snapshots:** Robu NOVA 105050, 3000 mAh / 3.7 V / 11.1 Wh, protection PCB + 100 mm cable, ₹469, out of stock when captured; listing gives length 50 mm, width 48 mm, weight 49 g. ProBots KP-045090: ₹529, out of stock.[7][9]
- **Generic 105050 datasheet envelope:** 10 ±0.2 × 50 ±0.5 × 50 ±4 mm → worst case **54 × 50.5 × 10.2 mm**; 3000 mAh, 3.7 V, ~49–54 g; charging 0.2C standard / 1C rapid.[8][9]
- **Not documented:** continuous discharge rating, protection thresholds, connector polarity and quality for the exact NOVA part. A generic 105050 is typically 0.5C–1C; the project needs ≈ 3.4–5.0 A at 3.7 V for a full 5 V/2 A Radxa load → this candidate is likely under-rated. See `compatibility-review.md` §4.3 and `power-and-safety.md`.
- **CAD note:** the battery STP in `cad/stp/` is a worst-case envelope only — replace it with a supplier drawing once a cell is chosen.

## Not selected

- No charger, boost converter, power-path/load-share, fuel gauge, switch, fuse, wiring or connectors.
- No heatsink/vent, enclosure material, fastener, seal design or bottle-interface dimensions.
- No exact SKU chosen yet; no order placement.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://dl.radxa.com/zero3/docs/hw/3w/ (official STEP, DXF, schematic, brief downloads)
[3] https://dl.radxa.com/zero3/docs/hw/3w/radxa_zero_3w_product_brief.pdf (Revision 1.12, 2026-09-20)
[4] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm
[5] https://www.waveshare.com/wiki/2.8inch_HDMI_LCD_(H)
[6] https://files.waveshare.com/upload/9/91/2.8inch_HDMI_LCD_%28H%29.zip
[7] https://robu.in/product/nova-105050-3000mah-3-7v-micro-lipo-battery-pack
[8] https://lithotop.com/ (105050 tolerance data)
[9] https://ecocell.com.au/product/lipo-3000-105050
[10] https://docs.radxa.com/en/zero/zero3/faq
[11] https://docs.radxa.com/en/zero/zero3/other-os/android/download
