# Hardware and parts research

Status: research snapshot, not purchase advice. Prices and stock below were captured during prior research and must be rechecked before ordering.

## Candidate compute board

- **Radxa ZERO 3W:** Radxa lists Rockchip RK3566, quad Cortex-A55 up to 1.6 GHz, Wi-Fi 6 / Bluetooth 5.4, Micro HDMI up to 1080p60, USB-C OTG and USB-C host, 5V/2A input, 65 × 30 mm outline, and memory/storage configurations that vary by SKU.[1]
- **Android image:** Radxa's download page lists Android 11 for ZERO 3 W/E; this is not evidence of Android 14 or of Google Play certification.[2]
- **SKU discipline:** record complete manufacturer SKU, RAM, eMMC, and header configuration. Do not conflate ZERO 3W with ZERO 3E or another variant.[1]
- **Historical seller observations:** Hubtronics page showed a 4 GB/32 GB eMMC/header board, SKU RS107-D4E32H1W15, ₹6,099, and 0 in stock when captured.[5] Fab.to.Lab displayed configurable options and an option surcharge; that is not a confirmed all-in price or present availability.[6]

## Candidate display

- **Waveshare 2.8-inch HDMI LCD (H):** 480 × 640 IPS, capacitive five-point touch, HDMI display, USB-C/I2C touch options, adjustable backlight. The captured Waveshare product page showed US$48.99; this is a dated foreign-currency snapshot, not a landed India quote.[3]
- Wiki setup material provides Raspberry Pi, Jetson Nano, and PC instructions. It does not establish Radxa Android touch-driver support.[4]
- Manufacturer model/physical dimensions need to be extracted from its mechanical drawing and checked against the actual cable/adapter stack before enclosure work.

## Candidate battery listings

- Robu captured listing: NOVA 105050, 3000 mAh, 3.7 V, stated 11.1 Wh, protection PCB and 100 mm cable, ₹469, marked out of stock.[7]
- ProBots captured listing: KP-045090, 3000 mAh, 3.7 V, ₹529, marked out of stock; page warns to use a specialized Li-ion charger.[8]
- Listings do not establish cell dimensions, continuous current capability, connector polarity, quality/traceability, protection thresholds, or suitability for this application. Obtain a manufacturer datasheet and inspect the exact delivered part before design.

## Not selected

- The archive's single-cell ~3000 mAh idea is a placeholder, not a chosen cell.
- No charging board, boost converter, fuel gauge, switch, wiring, enclosure material, heatsink, or fastener has been selected.
- Do not infer current market price or availability from these snapshots.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://docs.radxa.com/en/zero/zero3/other-os/android/download
[3] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm
[4] https://www.waveshare.com/wiki/2.8inch_HDMI_LCD_(H)
[5] https://hubtronics.in/radxa-zero-3w-4gb-ram-32gb-emmc
[6] https://www.fabtolab.com/radxa-zero-3w
[7] https://robu.in/product/nova-105050-3000mah-3-7v-micro-lipo-battery-pack
[8] https://probots.co.in/lithium-ion-rechargeable-battery-3-7v-3000mah-kp-045090.html
