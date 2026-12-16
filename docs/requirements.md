# Product requirements

Status: concept / Phase 0 baseline; not a build specification.

## Purpose

Explore a portable, bottle-cap-mounted touch computer/display for personal use, with a small screen, local Android app environment, and battery operation. The bottle must remain a safe, usable bottle; electronics must be mechanically and electrically isolated from liquid and the drinking path.

## User goals

- Use a compact touch interface for music, video, a clock, and general experimentation.
- Prefer a native Android environment if the exact board image and apps work.
- Use Apple Music and YouTube with the user's subscriptions where official apps, services, and device support permit.
- Explore terminal/programming and local AI as optional experiments, not guaranteed core functions.
- Show battery state and a runtime estimate only if the design includes reliable telemetry and measured calibration.
- Be portable and useful with limited connectivity; offline media must follow each service's official offline rules.

## Candidate scope

- Candidate SBC: Radxa ZERO 3W. Candidate display: Waveshare 2.8-inch HDMI LCD (H). Both remain unselected pending bench tests and mechanical validation.[1][3]
- Approximate 70 × 70 mm cap envelope is a target for exploration, not a verified available volume.
- Native Android preferred; Radxa currently documents an Android 11 image. Android 14, Google Play availability, Play Protect certification, DRM, and ongoing update support remain unknown for the proposed installation.[2][10][11]

## Non-goals until explicitly approved

- No claim that the device is school-approved. Do not bring or use at school unless the actual school permits it.
- No purchase commitment, final BOM, custom PCB, CAD dimensions, or build instructions until component interfaces, battery/power design, and fit are verified.
- No promise of protected-video playback, Play Store access, offline downloads, local-AI performance, runtime, waterproofing, or thermal safety before testing.

## Acceptance criteria for a future prototype

1. Actual board/SKU and OS image are recorded; boot, display output, touch, Wi-Fi, Bluetooth, and audio are tested.
2. App install/login/playback and permitted offline behavior are tested on the exact image; record pass/fail and limitations.
3. CAD assembly uses verified manufacturer drawings and measured components; physical fit and service access are confirmed.
4. A qualified, documented power design covers cell selection/protection, charging, power path, regulation, current, cutoff, and telemetry.
5. Charging, sustained load, shutdown, runtime, and enclosure temperatures are measured under defined conditions.
6. Liquid ingress path and bottle seal remain unaffected; validate mechanically and keep all electronics isolated from water.
7. School use remains off by default unless the actual school authorizes it.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://docs.radxa.com/en/zero/zero3/other-os/android/download
[3] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm
[10] https://developer.android.com/google/play/integrity/overview
[11] https://www.android.com/certified
