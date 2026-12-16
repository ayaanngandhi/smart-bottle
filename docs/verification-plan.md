# Verification plan

Status: checklist for a future bench prototype. No test below is recorded as passed.

## Evidence record fields

For every test, record: test ID, date, operator, exact hardware/SKU/revision, OS/image build, app versions, instruments and calibration state, setup/environment, procedure, raw observations, pass/fail criteria, result, deviations, and evidence file path.

## Gate 1 — exact hardware and OS

- [ ] Record board SKU, RAM/eMMC, header status, and revision against manufacturer documentation.
- [ ] Flash the documented image; record checksum/source, Android version, build fingerprint, boot success, and update behavior.
- [ ] Check Play Store presence and Play Protect certification status in Settings; record exact result.[1][2]

## Gate 2 — display/input/audio/network

- [ ] HDMI image at the intended orientation/resolution and stable brightness.
- [ ] Touch appears as an input device; test edge/corner accuracy, rotation mapping, sleep/wake, and repeated touch.
- [ ] Confirm audio output route and volume behavior.
- [ ] Test Wi-Fi and Bluetooth simultaneously under realistic conditions; record disconnects and interference.
- [ ] Repeat after cold boot and resume from sleep.

## Gate 3 — apps and protected media

- [ ] Install/sign into Apple Music using the official route; stream and test permitted offline downloads; reboot and retest.[3][4]
- [ ] Install/sign into YouTube; test eligible Premium download, offline playback, and reconnect/revalidation behavior.[5][6]
- [ ] Record resolution/DRM failures or device-integrity restrictions; do not infer from another device.
- [ ] Verify app versions and account/subscription prerequisites without storing credentials in this repository.

## Gate 4 — physical and electrical safety

- [ ] Review selected cell datasheet, protection, charge limits, wiring, charger/power path, regulator, current, and thermal design.
- [ ] Bench test rails and current limits without enclosing the cell; verify startup/transient behavior.
- [ ] Validate charging termination, load-sharing, undervoltage shutdown, reverse-current behavior, and fault response.
- [ ] Measure case and cell temperatures at ambient and during sustained compute/video/charge workloads; define safe limits from component/cell documentation before testing.
- [ ] Verify water isolation and cap seal with a non-powered test assembly; never expose a powered prototype to liquid.

## Gate 5 — runtime and usability

- [ ] Measure idle, clock screen, audio, video, Wi-Fi, local-AI, and sleep-state power.
- [ ] Repeat runtime tests with fixed brightness, workload, connectivity, ambient temperature, and shutdown criteria.
- [ ] Compare telemetry percentage/runtime estimates against measured discharge curves.
- [ ] Test handling, screen readability, accidental detachment, serviceability, and bottle use.

## School

- [ ] No school test/use until the actual school provides permission. If not allowed, do not bring it.

## Sources

[1] https://support.google.com/android/answer/7165974?hl=en
[2] https://developer.android.com/google/play/integrity/overview
[3] https://support.apple.com/en-us/101645
[4] https://support.apple.com/en-us/118288
[5] https://support.google.com/youtube/answer/11977233?hl=en&co=GENIE.Platform%3DAndroid
[6] https://support.google.com/youtube/answer/7381437?hl=en
