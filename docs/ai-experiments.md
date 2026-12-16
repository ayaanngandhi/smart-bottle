# AI and offline experiments

Status: optional research track; no model or runtime is selected or tested.

## Goal

Explore small local models on the eventual board for learning and offline experimentation. This is not a required MVP capability and must not drive the safety-critical power or enclosure design until measured.

## Benchmark protocol

For every candidate, record:

- Model name/revision, source/license, quantization, file size, runtime and configuration.
- Prompt/test case, input/output token counts, time-to-first-token, sustained tokens/second, peak memory, crashes, and output quality notes.
- Board SKU, OS/image, storage state, ambient temperature, enclosure state, and cooling configuration.
- Power draw and temperature under the same workload; repeat runs after thermal stabilization.

## Constraints

- Board documentation lists the hardware platform and graphics capabilities but does not establish local-LLM speed or memory headroom for any model.[1]
- Begin with a small, licensed model and a short reproducible workload only after the Android/display and power gates pass.
- Do not claim private/offline processing without verifying the model path makes no network calls and the app/runtime does not upload prompts or telemetry.
- Preserve thermal margin and safe battery behavior; stop tests on unexpected heat, instability, or power faults.

## Source

[1] https://docs.radxa.com/en/zero/zero3
