# Power, battery, and thermal safety

Status: **no approved electrical design**. Do not assemble or charge a loose cell using this document.

## Desktop power budget (2026-12-23)

- **Radxa ZERO 3W load:** 5 V / 2 A (10 W) specified on USB-C 1; Radxa FAQ recommends a ≥15 W supply for stable operation.[1][2]
- **Display load:** 5 V via USB-C Power&Touch; Waveshare publishes no current for this SKU. Sibling 2.8inch DPI LCD listing: 5 V / 160 mA (≈ 0.8 W) — reference only.[3]
- **Estimated total at the 5 V rail:** ≈ 11–17 W (10–15 W board + 0.8–2 W display).
- **Candidate cell (105050, 3000 mAh, 3.7 V):** 11.1 Wh nominal. With ≈ 85 % boost efficiency, usable ≈ 9.4 Wh → **≈ 0.55–0.85 h at full load** before cutoff margin (idle/clock runtime unmeasured).
- **Discharge current:** 11–17 W at 5 V from a 3.7 V cell through a boost converter ≈ **3.4–5.0 A** (1.1–1.7C). Generic 105050 cells are typically rated 0.5C–1C continuous; the exact NOVA part has no datasheet. **This cell is likely undersized for full load** — risk of voltage sag, protection trip beyond published rating, or excess heat.
- **Action:** do not purchase/charge this cell until (a) a datasheet confirms continuous discharge ≥ 2C or a larger/2C pack is chosen (e.g. 5000 mAh class), and (b) a reviewed 5 V boost + charger + power-path + protection design exists. A lower-current board/OS might reduce the load, but that trade is unmeasured.
- **USB-C 2 host limit:** the Radxa brief caps USB-C 2 at 500 mA. If the display is powered from USB-C 2, measure its current at full brightness; if > 500 mA, power the display from the 5 V rail separately while keeping USB data to the host.

## Requirements before a power design can be reviewed

- Select an exact cell from a traceable manufacturer with dimensions, chemistry, charge limits, continuous/peak discharge ratings, protection details, and operating-temperature limits.
- Define every load and rail: SBC, display, touch, audio, storage, and indicators; capture startup/current transients as well as steady-state draw.
- Design and review cell protection, charger termination voltage/current, input-source limits, power-path behavior, regulated outputs, undervoltage cutoff, reverse-current protection, wiring/connectors, fuse strategy, and thermal management.
- Decide whether use while charging is allowed and design/test that exact mode.
- Keep the cell mechanically retained without puncture, crush, flex, or pressure from fasteners; isolate it from liquid and hot components.
- Use a qualified reviewer and appropriate test equipment before any enclosure or unattended charging.

## Charger reference

Microchip describes MCP73871 as a single-cell Li-ion/Li-polymer charger with system load sharing/power-path management, selectable 4.10/4.20/4.35/4.40 V options, current control, temperature monitoring, safety timer, and status outputs.[9][10] This describes an IC, **not a completed circuit or a recommendation for this project's cell**. The cell-specific limits, external components, PCB layout, thermal dissipation, input supply, and fault handling must be engineered from the datasheet and reviewed.

## Battery telemetry

- A charger status pin is not necessarily a state-of-charge gauge.
- A credible percentage/runtime feature needs a selected fuel gauge or a justified model, measured current/load profile, calibration, low-battery policy, and OS integration.
- Runtime estimates remain unverified until measured on the complete prototype across repeatable workloads.

## Thermal and liquid isolation

- No measured temperatures exist for the proposed enclosure. A heatsink/shim idea is not thermal validation.
- Radxa's ambient range is 0–50 °C and it throttles at 85 °C; a sealed cap around a LiPo cell is a thermal concentration risk.[1]
- Test sustained compute, video playback, charging, and simultaneous operation; record ambient and internal/cell temperatures and throttling.
- Keep all electronics and battery outside any wetted path. Verify the cap seal remains functional and design a drainage/containment strategy that cannot direct liquid toward the electronics.
- Do not describe the assembly as waterproof or water-resistant without a defined test method and pass criteria.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://docs.radxa.com/en/zero/zero3/faq
[3] https://www.waveshare.com/wiki/2.8inch_HDMI_LCD_(H)
[9] https://www.microchip.com/en-us/product/mcp73871
[10] https://ww1.microchip.com/downloads/en/DeviceDoc/MCP73871-Data-Sheet-DS20002090F.pdf
