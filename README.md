# Smart Bottle Cap Computer

Android-first concept for turning a bottle cap into a compact, portable computer/display. This repository organizes the requirements, research, and verification plan. It is **not** a completed build guide: candidate parts and capabilities remain untested.

## Current direction

- Target form: portable cap-mounted display/computer. The display alone is 66.55 × 57.8 × 15.2 mm, so a 70 × 70 mm outer enclosure cannot also hold 2 mm walls; the desktop fit review recommends a ≈ 74 × 64 × 48 mm envelope for a printed enclosure (stack height ≈ 42.4 mm with the header SKU, ≈ 37.0 mm headerless).
- Software direction: native Android is preferred, but the documented Radxa ZERO 3W download currently lists Android 11 (release 2024-01-11); Android 14 and Play Protect certification are not established.[1][2]
- Hardware candidates: Radxa ZERO 3W and Waveshare 2.8-inch HDMI LCD (H). Desktop compatibility review (2026-12-23) and an official-STEP fit check are complete; **no bench test has been run yet**. Key open risks: display requires a 480 × 640 HDMI mode, USB touch is undocumented on Android, and the 3000 mAh 105050 cell is undersized for a full 5 V/2 A load.[1][3]
- Desired features: touch interaction, Apple Music and YouTube with offline access where supported, optional terminal/programming, local-AI experiments, clock mode, battery percentage/runtime estimate.
- School: do not bring or use it at school unless the actual school permits it. No school policy is asserted here.

## CAD files

`cad/stp/` holds the official Radxa ZERO 3W STEP, the official Waveshare display STEP, a battery envelope model and a fit-check assembly. See [CAD README](cad/README.md) and [fit-check report](cad/fit_check_report.json).

## Project documents

- [Requirements](docs/requirements.md)
- [Architecture and options](docs/architecture.md)
- [Hardware and parts research](docs/hardware-research.md)
- [Component compatibility and fit review](docs/compatibility-review.md)
- [Power, battery, and thermal safety](docs/power-and-safety.md)
- [Software and media compatibility](docs/software-and-media.md)
- [Enclosure and CAD brief](docs/enclosure-cad.md)
- [Verification plan](docs/verification-plan.md)
- [Budget and purchase checklist](docs/budget.md)
- [Tasks](docs/tasks.md)
- [Progress and evidence status](docs/progress.md)
- [Data and telemetry model](docs/data.md)
- [Project structure](docs/project-structure.md)
- [AI and offline experiments](docs/ai-experiments.md)

## Evidence labels

- **Documented**: a manufacturer/platform source states it; this does not prove this project's exact setup works.
- **Listing snapshot**: seller page as captured during research; stock and price may change.
- **Estimate**: arithmetic or planning assumption, not measurement.
- **Proposal**: a candidate or design idea, not selected or tested.
- **Unknown / test required**: no adequate evidence yet.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://docs.radxa.com/en/zero/zero3/other-os/android/download
[3] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm
