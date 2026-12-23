# Project structure

This repository is documentation-first, with official manufacturer CAD models and a desktop fit-check assembly added 2026-12-23. It contains no firmware, app, enclosure design, or circuit implementation.

```text
smart-bottle/
├── README.md
├── cad/
│   ├── README.md
│   ├── fit_check_report.json
│   ├── scripts/
│   │   └── make_fit_check.py
│   └── stp/
│       ├── radxa_zero_3w.stp                  # official Radxa STEP
│       ├── waveshare_2.8inch_hdmi_lcd_h.stp   # official Waveshare STEP
│       ├── battery_105050_3000mah.stp         # derived worst-case envelope
│       └── smart_bottle_cap_fit_check.stp     # 3-part fit-check assembly
└── docs/
    ├── README.md
    ├── requirements.md
    ├── architecture.md
    ├── hardware-research.md
    ├── compatibility-review.md
    ├── power-and-safety.md
    ├── software-and-media.md
    ├── enclosure-cad.md
    ├── verification-plan.md
    ├── budget.md
    ├── tasks.md
    ├── progress.md
    ├── data.md
    ├── project-structure.md
    └── ai-experiments.md
```

Future additions: `electronics/` for reviewed schematics/PCB/BOM; `firmware/` or `app/` for software; `test-results/` for non-sensitive raw measurements; final enclosure source goes in `cad/` after design. Keep credentials, private account data, personal school correspondence, and device tokens out of the repository. Manufacturer STEP files are redistributed unmodified with attribution in `cad/README.md`; check their terms before commercial reuse.
