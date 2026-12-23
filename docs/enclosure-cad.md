# Enclosure and CAD brief

Status (2026-12-23): component STEP files and a desktop fit-check assembly exist in `cad/`; **no enclosure is designed, no part is print-ready, no physical fit test has been run**.

## Design intent

Explore a compact cap-mounted assembly with a forward-facing touch display, accessible controls/charging, serviceable electronics, and a safe separation between all electronics and the bottle's sealed/wetted volume.

## Measured component envelopes

| Component | Envelope (mm) | Notes |
|---|---|---|
| Waveshare 2.8inch HDMI LCD (H) | **66.55 × 57.8 × 15.2** | Official STEP. Glass window ≈ 57.9 × 43.6, off-centre; 4 rear bosses Ø5.5 × 8.2 tall with Ø2.0 holes on ≈ 58.1 × 48.9 pattern; HDMI + USB-C on −Y edge, 3 buttons on −X edge. |
| Radxa ZERO 3W (header SKU) | **65.02 × 31.51 × 12.98** | Official STEP incl. 8.5 mm GPIO header and 1.5 mm connector overhang. Headerless ≈ 7.6 thick. 4× Ø2.82 holes on 57.85 × 22.85 pattern. HDMI/USB-C on Y=0 long edge. |
| Battery 105050 (candidate) | **54.0 × 50.5 × 10.2** worst case | Generic datasheet tolerance envelope (nominal ≈ 50 × 48–50 × 10); NOVA listing 50 × 48, 49 g, 100 mm leads; exact cell drawing still required. |

Sources: official STEP/DXF files listed in `cad/README.md` and `compatibility-review.md`.

## Desktop fit-check result (2026-12-23)

- Assembly with the header SKU: **66.55 × 57.8 × 42.38 mm** (display 15.2 + 2 gap + Radxa 12.98 + 2 gap + battery 10.2). With the headerless Radxa: **≈ 37.0 mm** stack.
- It fits a 70 × 70 mm **footprint**, but **70 × 70 mm cannot be the outer enclosure size with 2 mm walls** (inner 66 × 66 < 66.55 display).
- Minimum outer size for 2 mm walls + 0.5 mm clearance: **≈ 72 × 63 mm**; recommended working envelope **≈ 74 × 64 × 48 mm** (incl. 2 mm front/rear walls and print tolerance).
- Layout used: display front glass at Z=0 facing −Z; Radxa 2 mm behind, connector edge on the same −Y side as the display HDMI/USB-C edge; battery 2 mm behind the board, centred. See `cad/stp/smart_bottle_cap_fit_check.stp` and `cad/fit_check_report.json`.
- The 2 mm gaps are minimum electrical/cable clearance. Final design still needs room for: connector plugs + cable bend radius, battery leads (100 mm), battery isolation/thermal barrier, screw bosses, wall thickness and the bottle-cap seal interface.

## Suggested assembly components (not designed)

1. Bottle-interface/base that preserves original seal geometry.
2. Electronics carrier for SBC, power board and battery.
3. Battery cradle with no sharp edges or compression.
4. Display bezel that loads the PCB/frame, not the active glass (window cut from the glass outline, not module centre).
5. Service cover for replacement and inspection.
6. Thermal path that keeps heat away from the cell and wetted area.

## CAD inputs still required

- Exact cell drawing plus protection board/cable dimensions (supplier datasheet).
- Switch, connector, and charging-port specifications for the power design.
- Bottle cap/interface dimensions measured from the actual bottle; seal geometry and tolerances.
- Print process, material, wall/fastener constraints, thermal expansion, intended cleaning conditions.
- Final board SKU choice (header vs headerless, RAM/eMMC, antenna option).

## Fit-check sequence

1. ~~Build a 1:1 stack-up from official models~~ — done at desktop level (see above); redo once power board/cell/bottle interface are known.
2. Check centre of mass, attachment loads, and risk of cap loosening.
3. Print an inexpensive non-electrical fit model; confirm assembly/service access and screen viewing angle.
4. Test bottle sealing and liquid isolation separately before installing electronics.
5. Only after power/thermal validation, test the integrated assembly under intended loads.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm
[3] https://dl.radxa.com/zero3/docs/hw/3w/
[4] https://www.waveshare.com/wiki/2.8inch_HDMI_LCD_(H)
