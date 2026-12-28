# RetailBench Paper Writing & Data Conventions

## Seed Protocol Rule (Mandatory)
- **Unified Three-Seed Description (`seeds 41–43`)**: When writing or editing any paper prose, table captions, figure captions, or experimental setup descriptions in this repository, **never describe the evaluation data or setup as a single `seed 42`**.
- Always state and align experimental descriptions under the unified three-seed evaluation protocol (**`seeds 41–43`** / **`seeds 41, 42, and 43`**).
- Do not include `(seed 42)` single-seed qualifiers in paper tables, figures, or main/appendix text; ensure auxiliary ablations and reference baselines (e.g., quality-signal ablations) are likewise evaluated and reported on **`seeds 41–43`**.
