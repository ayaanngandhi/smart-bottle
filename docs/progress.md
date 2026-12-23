# Progress and evidence status

Last updated: 2026-12-23.

## Completed

- Reviewed the source archive and identified 17 numbered sections.
- Created the project documentation set from the concept and source evidence.
- Classified board/display characteristics as documented manufacturer claims, listings as dated snapshots, and system performance as unverified.
- Excluded unrelated school-policy circular material. School policy remains unknown; user will not bring the device if the actual school does not allow it.
- **2026-12-23 — desktop compatibility review** (`docs/compatibility-review.md`): verified Radxa ZERO 3W interfaces/power/mounting against the official product brief rev 1.12 and STEP/DXF; verified Waveshare 2.8inch HDMI LCD (H) dimensions, mounting and ports from the official STEP; checked interface, touch, resolution, audio, power and battery assumptions. No bench test done.
- **2026-12-23 — CAD package**: official Radxa ZERO 3W STEP, official Waveshare display STEP, battery 105050 worst-case envelope, and a 3-part fit-check assembly in `cad/`. Fit check: 66.55 × 57.8 × 42.38 mm assembly fits the 70 × 70 footprint; 70 × 70 outer enclosure with 2 mm walls does not fit (needs ≈ 72 × 63 minimum; recommend 74 × 64 × 48). See `cad/fit_check_report.json`.
- Probed the requested OpenCode route `opencode/deepseek-v4.1-flash-free`; it returned a short marker during this session. This establishes a successful short probe only, not long-run quota or ACP v2.

## Not completed / not verified

- No hardware has been purchased or tested; no bench prototype exists.
- No board-to-display/touch test, 480 × 640 HDMI mode check, current measurement, app installation, Play certification check, protected-media test, or local-AI benchmark.
- No final battery, circuit, charger, boost, fuel-gauge, thermal design, or runtime measurement.
- No enclosure design, print, cap fit, water-separation test, or school permission check.
- Seller prices/stock are captured observations and need live rechecking before purchase.

## Current blocking decisions

1. Exact bottle/cap interface and permitted maximum envelope (display alone drives a ~74 × 64 × 48 mm recommended outer size).
2. Exact board SKU (header vs headerless, RAM/eMMC, antenna) and whether Android 11 output can drive the 480 × 640 panel.
3. Whether USB-C HID touch and the apps work well enough on that board.
4. A safe, reviewed power system (5 V boost/charger/power path) and a traceable cell with adequate continuous discharge rating.
5. Verified enclosure thermal/liquid isolation.

See `verification-plan.md` for evidence required to change any status.
