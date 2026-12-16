# Smart Bottle Cap Computer

Android-first concept for turning a bottle cap into a compact, portable computer/display. This repository organizes the requirements, research, and verification plan. It is **not** a completed build guide: candidate parts and capabilities remain untested.

## Current direction

- Target form: portable cap-mounted display/computer; approximate 70 × 70 mm envelope is an unvalidated design target.
- Software direction: native Android is preferred, but the documented Radxa ZERO 3W download currently lists Android 11; Android 14 and Play Protect certification are not established.[1][2]
- Hardware candidates: Radxa ZERO 3W and Waveshare 2.8-inch HDMI LCD (H); no board/display compatibility or physical-fit test has been completed.[1][3]
- Desired features: touch interaction, Apple Music and YouTube with offline access where supported, optional terminal/programming, local-AI experiments, clock mode, battery percentage/runtime estimate.
- School: do not bring or use it at school unless the actual school permits it. No school policy is asserted here.

## Project documents

- [Requirements](docs/requirements.md)
- [Architecture and options](docs/architecture.md)
- [Hardware and parts research](docs/hardware-research.md)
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
