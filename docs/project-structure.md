# Project structure

This repository is currently documentation-first. It contains no firmware, app, CAD source, or circuit implementation.

```text
smart-bottle/
├── README.md
└── docs/
    ├── requirements.md
    ├── architecture.md
    ├── hardware-research.md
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

Future additions should be placed by type only after a design decision: `cad/` for source CAD and exports; `electronics/` for reviewed schematics/PCB/BOM; `firmware/` or `app/` for software; `test-results/` for non-sensitive raw measurements. Keep credentials, private account data, personal school correspondence, and device tokens out of the repository. Do not add generated binaries or vendor files without checking licensing and need.
