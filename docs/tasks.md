# Tasks

Status: research/planning + desktop compatibility review and CAD fit check complete; **no bench/prototype task has passed yet**.

## 1. Evidence and requirements

- [x] 1.1 Enumerate the 17 archive sections and create a source-grounded baseline.
- [x] 1.2 Remove the unrelated school circular and avoid asserting school policy.
- [ ] 1.3 Record exact decision owner and freeze core use cases.
- [ ] 1.4 Confirm bottle model and measure cap/seal interface.

## 2. Hardware / software feasibility

- [ ] 2.1 Choose exact ZERO 3W SKU only after checking current availability and dimensions (decide header vs headerless: ≈ 5.3 mm stack-height difference; record RAM/eMMC/antenna).
- [x] 2.0 Desktop compatibility review (official docs + STEP): interface, power, mechanical findings captured in `docs/compatibility-review.md`.
- [ ] 2.1a Bench-verify the display at 480 × 640 over Micro HDMI with the Radxa Android 11 image (and Linux fallback); record whether EDID/modeline works.
- [ ] 2.1b Measure display current at min/max brightness against the 500 mA USB-C 2 host limit; verify USB-C HID touch and rotation/orientation.
- [ ] 2.2 Flash documented Android image; record image identity and update state.
- [ ] 2.3 Test HDMI display and touch on the selected image.
- [ ] 2.4 Inspect Play Protect certification and Google app status on-device.
- [ ] 2.5 Test Apple Music, YouTube Premium, audio (Bluetooth / USB), and allowed offline behavior.
- [ ] 2.6 Benchmark local-AI candidate only if core system passes.

## 3. Electrical design

- [ ] 3.1 Select traceable cell using datasheet and verified form factor (must document ≥ 2C continuous discharge or use a larger cell; current 3000 mAh 105050 candidate looks under-rated).
- [ ] 3.2 Produce reviewed charger, protection, power-path, 5 V boost (≥ 2.5 A), regulator, cutoff, and wiring design.
- [ ] 3.3 Select and calibrate fuel-gauge/telemetry approach.
- [ ] 3.4 Bench test current, transients, charging, shutdown, and fault cases.

## 4. Mechanical design

- [x] 4.1a Obtain official 3D models and dimensions for Radxa ZERO 3W and Waveshare display; verify units (STEP + DXF in `cad/stp/`).
- [ ] 4.1b Obtain exact battery cell drawing and bottle cap/seal dimensions.
- [x] 4.2a Build dimensioned fit-check assembly and stack-up; verify 70 × 70 footprint and note enclosure-wall constraint (`cad/fit_check_report.json`).
- [ ] 4.2b Design enclosure around ≥ 72 × 63 × 47 mm outer (recommended 74 × 64 × 48) with port cutouts, standoffs and battery isolation.
- [ ] 4.3 Print unpowered fit prototype and test service access.
- [ ] 4.4 Verify seal/water separation before powered assembly.

## 5. Integrated prototype

- [ ] 5.1 Measure temperatures across sustained workloads and charging states.
- [ ] 5.2 Measure repeatable runtime across defined modes.
- [ ] 5.3 Validate telemetry estimates against measured discharge.
- [ ] 5.4 Document usability, reliability, failures, and next revision.

## 6. School context

- [ ] 6.1 Ask the actual school if carrying/using this device is allowed before considering school use. If not allowed, do not bring it.

## 7. Release/readiness

- [ ] 7.1 Review all acceptance criteria in `requirements.md`.
- [ ] 7.2 Remove unsupported claims and update dated prices/availability.
- [ ] 7.3 Publish build instructions only after safety and integration gates pass.
