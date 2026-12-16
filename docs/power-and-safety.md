# Power, battery, and thermal safety

Status: **no approved electrical design**. Do not assemble or charge a loose cell using this document.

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
- Test sustained compute, video playback, charging, and simultaneous operation; record ambient and internal/cell temperatures and throttling.
- Keep all electronics and battery outside any wetted path. Verify the cap seal remains functional and design a drainage/containment strategy that cannot direct liquid toward the electronics.
- Do not describe the assembly as waterproof or water-resistant without a defined test method and pass criteria.

## Sources

[9] https://www.microchip.com/en-us/product/mcp73871
[10] https://ww1.microchip.com/downloads/en/DeviceDoc/MCP73871-Data-Sheet-DS20002090F.pdf
