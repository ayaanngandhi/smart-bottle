# Enclosure and CAD brief

Status: design brief only. No finished CAD, print-ready parts, or fit test exists.

## Design intent

Explore a compact cap-mounted assembly with a forward-facing touch display, accessible controls/charging, serviceable electronics, and a safe separation between all electronics and the bottle's sealed/wetted volume. The approximate 70 × 70 mm envelope is a hypothesis only.

## Candidate component envelopes

- Radxa ZERO 3W: board outline 65 × 30 mm; connector clearance and cables add to the envelope.[1]
- Waveshare LCD H: 2.8-inch, 480 × 640, touch/HDMI display. Obtain its mechanical drawing and verify external dimensions, mounting points, buttons, adapters, and touch cable before CAD.[2]
- Battery: not selected. Do not use the seller's model name or nominal capacity as a dimension. Require a dimensioned drawing for the exact cell and protection assembly.

## Suggested assembly components (not designed)

1. Bottle-interface/base that preserves original seal geometry.
2. Electronics carrier for SBC and power PCB.
3. Battery cradle with no sharp edges or compression.
4. Display bezel that loads the frame, not the active glass.
5. Service cover for replacement and inspection.
6. Thermal path that keeps heat away from the cell and wetted area.

## CAD inputs required

- Exact board SKU and mechanical drawing, including connector positions/heights.
- Exact display drawing and cable/adapter geometry.
- Exact cell drawing plus protection board/cable dimensions.
- Switch, connector, and charging-port specifications.
- Bottle cap/interface dimensions measured from the actual bottle; seal geometry and tolerances.
- Print process, material, wall/fastener constraints, thermal expansion, and intended cleaning conditions.

## Fit-check sequence

1. Build a 1:1 stack-up with connector, cable-bend, screw, display-frame, and battery clearances.
2. Check center of mass, attachment loads, and risk of cap loosening.
3. Print an inexpensive non-electrical fit model; confirm assembly/service access and screen viewing angle.
4. Test bottle sealing and liquid isolation separately before installing electronics.
5. Only after power/thermal validation, test the integrated assembly under intended loads.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm
