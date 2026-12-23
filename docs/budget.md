# Budget and purchase checklist

Status: planning baseline only. No part is approved to purchase; seller snapshots are stale (captured before 2026-12-23) and must be rechecked.

## Captured price/status observations

- Radxa ZERO 3W, Hubtronics 4 GB/32 GB eMMC/header configuration: ₹6,099; page showed 0 in stock when captured.[1]
- Fab.to.Lab page presented selectable RAM/eMMC options and surcharges; capture did not establish a final purchasable configured total.[2]
- Waveshare LCD H capture: US$48.99 before shipping, tax, exchange, or India import costs.[3]
- NOVA 105050 battery, Robu: ₹469; page stated 3000 mAh / 3.7 V / 11.1 Wh with protection PCB and showed out of stock.[4]
- KP-045090 battery, ProBots: ₹529; page stated 3000 mAh / 3.7 V and showed out of stock.[5]

These are observations from captured listing pages, not current quotes. The two battery listings are not proven dimensionally or electrically interchangeable.

**2026-12-23 compatibility review:** the 3000 mAh 105050 cell is probably under-rated for a 5 V/2 A (or ≥15 W recommended) Radxa load; do not purchase a cell until the power design and a datasheet with continuous discharge rating are settled. See `compatibility-review.md` §4.3 and `power-and-safety.md`.

## Costs still missing

- Shipping, GST/import costs, payment and currency conversion.
- Micro HDMI (male) → HDMI (male) cable, USB-C to USB-C cable, and any powered hub/EDID adapter needed for display/touch.
- Exact cell selected from a traceable source; protection and charger/power-path/5 V boost design.
- Fuel gauge/telemetry, switch, wiring, PCB, fuse, connectors, fasteners, enclosure materials, print iterations, tools, and measurement equipment.
- Replacement parts and failed-prototype allowance.

## Purchase gate

Before buying, recheck seller, exact SKU/revision, RAM/eMMC/header option, stock, total delivered price, return policy, and supplier documentation. Buy no battery or charging hardware until the complete power design has been reviewed. Do not use a historical total as a committed project budget.

## Source links

[1] https://hubtronics.in/radxa-zero-3w-4gb-ram-32gb-emmc
[2] https://www.fabtolab.com/radxa-zero-3w
[3] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm
[4] https://robu.in/product/nova-105050-3000mah-3-7v-micro-lipo-battery-pack
[5] https://probots.co.in/lithium-ion-rechargeable-battery-3-7v-3000mah-kp-045090.html
