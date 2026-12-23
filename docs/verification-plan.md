# Verification plan

Status: checklist for a future bench prototype. No test below is recorded as passed. Desktop findings (2026-12-23) added specific checks where CAD/docs are not enough.

## Evidence record fields

For every test, record: test ID, date, operator, exact hardware/SKU/revision, OS/image build, app versions, instruments and calibration state, setup/environment, procedure, raw observations, pass/fail criteria, result, deviations, and evidence file path.

## Gate 1 — exact hardware and OS

- [ ] Record board SKU, RAM/eMMC, header status (affects thickness by ~5.3 mm), and revision against manufacturer documentation.
- [ ] Flash the documented Android 11 image (`radxa-zero3-we-android11-rkr12-20240111`); record checksum/source, Android version, build fingerprint, boot success, and update behavior.
- [ ] Check Play Store presence and Play Protect certification status in Settings; record exact result.[1][2]

## Gate 2 — display/input/audio/network

- [ ] **Display mode lock:** confirm the Waveshare panel shows a stable image at 480 × 640 when driven from Radxa Micro HDMI (record what EDID it presents and whether Android 11 selects 480×640 or needs a forced mode/EDID adapter). Waveshare says the host must set 480×640 itself.[7][8]
- [ ] HDMI image at the intended orientation/resolution and stable brightness; record whether 1080p input is accepted or blank.
- [ ] Touch appears as an input device over the display's USB-C Power&Touch port (selector switch on USB) into Radxa USB-C 2; test edge/corner accuracy, rotation mapping, sleep/wake, repeated touch, and multi-touch.
- [ ] **Measure display 5 V current** at min/max brightness; confirm total stays under the USB-C 2 host limit (500 mA per Radxa brief) or move display power to the 5 V rail/powered hub.
- [ ] Confirm audio output route (no onboard jack/speaker — test Bluetooth 5.4 and/or USB-C audio) and volume behavior.
- [ ] Test Wi-Fi and Bluetooth simultaneously under realistic conditions; record disconnects and interference.
- [ ] Repeat after cold boot and resume from sleep.

## Gate 3 — apps and protected media

- [ ] Install/sign into Apple Music using the official route; stream and test permitted offline downloads; reboot and retest.[3][4]
- [ ] Install/sign into YouTube; test eligible Premium download, offline playback, and reconnect/revalidation behavior.[5][6]
- [ ] Record resolution/DRM failures or device-integrity restrictions; do not infer from another device.
- [ ] Verify app versions and account/subscription prerequisites without storing credentials in this repository.

## Gate 4 — physical and electrical safety

- [ ] Review selected cell datasheet, protection, charge limits, **continuous/peak discharge rating** (needs ≥ 2C or a larger pack for a 5 V/2 A–3 A load), wiring, charger/power path, 5 V boost, regulator, current, and thermal design.
- [ ] Bench test rails and current limits without enclosing the cell; verify Radxa boot/idle/video current at 5 V and startup transients.
- [ ] Validate charging termination, load-sharing, undervoltage shutdown, reverse-current behavior, and fault response.
- [ ] Measure case and cell temperatures at ambient and during sustained compute/video/charge workloads; define safe limits from component/cell documentation before testing.
- [ ] Verify water isolation and cap seal with a non-powered test assembly; never expose a powered prototype to liquid.

## Gate 5 — runtime and usability

- [ ] Measure idle, clock screen, audio, video, Wi-Fi, local-AI, and sleep-state power.
- [ ] Repeat runtime tests with fixed brightness, workload, connectivity, ambient temperature, and shutdown criteria.
- [ ] Compare telemetry percentage/runtime estimates against measured discharge curves.
- [ ] Test handling, screen readability, accidental detachment, serviceability, and bottle use.

## Gate 6 — CAD and enclosure (desktop fit check done 2026-12-23)

- [x] Desktop fit check with official STEPs: assembly 66.55 × 57.8 × 42.38 mm fits 70 × 70 footprint; 70 × 70 outer + 2 mm walls does not fit; recommended 74 × 64 × 48 mm (see `cad/fit_check_report.json`).
- [ ] Replace battery envelope with supplier drawing; update assembly.
- [ ] Measure bottle cap/seal interface and set final external envelope.
- [ ] Print unpowered fit prototype; confirm screen window, port cutouts, battery insertion/service access.

## School

- [ ] No school test/use until the actual school provides permission. If not allowed, do not bring it.

## Sources

[1] https://support.google.com/android/answer/7165974?hl=en
[2] https://developer.android.com/google/play/integrity/overview
[3] https://support.apple.com/en-us/101645
[4] https://support.apple.com/en-us/118288
[5] https://support.google.com/youtube/answer/11977233?hl=en&co=GENIE.Platform%3DAndroid
[6] https://support.google.com/youtube/answer/7381437?hl=en
[7] https://www.waveshare.com/wiki/2.8inch_HDMI_LCD_(H)
[8] https://docs.radxa.com/en/zero/zero3/other-os/android
