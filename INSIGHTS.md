# What the Verified Works Tell Us (`INSIGHTS.md`)

Computed automatically on **2026-12-28** from `26` live-verified repositories and `5` visually audited real-asset builds in **Awesome Claude Videos**.

## At a Glance

- **Live-Verified Repositories:** `26` active, non-archived repos (`100% HTTP 200`).
- **Combined GitHub Stars:** `8,788` (median `28` stars; top 3: `zhuyansen/awesome-claude-video-skills` `4,421★`, `fengyiqicoder/awesome-fable-5.2` `2,750★`, `soyenriquerocha/editor-pro-max` `329★`).
- **Visual Proofs & Recipes Shipped In-Repo:** `5` step-by-step recipes backed by real inline `media/*.gif` animations and 4-shot cinema/gameplay proof sheets.

## Category Breakdown

| Category | Verified Repos | Share | Combined Stars | Median Stars |
| :--- | ---: | ---: | ---: | ---: |
| Flagship Showcases & Curated Video Collections | 11 | 42% | 7,981 | 107 |
| Remotion + Claude Code Production Pipelines | 7 | 27% | 780 | 101 |
| Code-to-Film Editors, Virtual Clocks & Footage Editing MCPs | 5 | 19% | 27 | 3 |
| Open-Source Anti-Cartoon Cinema Engines & QA Guardrails | 3 | 12% | 0 | 0 |

## Empirical Anti-Cartoon Guarding Loop Findings (`AP-R01` – `AP-R16`)

Across our own open-source Three.js r188 cinema & playable 3D builds evaluated by the 6-node Directed Anti-Cartoon Guarding Loop (`anti_cartoon_guard_graph.py`):

| Approach | Typical Flat/Blocky % | OKLab Chroma P90 | Guard Graph Score | Verdict |
| :--- | ---: | ---: | ---: | :---: |
| **Blocky Primitive Baseline (`Pass 0`, 548 tris)** | `89.4%` | `0.201` *(neon)* | `11.7 / 100` | **REJECT** |
| **Procedural Primitive Worlds (`Wave 3`, 250K–800K tris)** | `36.5%–48.9%` | `0.065–0.094` | `57.9–66.2 / 100` | **REJECT** |
| **Real CAD + 4K CC0 Photogrammetry + `.hdr` + GTAO + Kodak 2383 (`Wave 4–5`, 353K–2.85M tris)** | **`5.1%–15.1%`** | **`0.031–0.049`** | **`88.9–97.0 / 100`** | **PASS** |

> **Key Takeaway:** High triangle counts on stacked primitives do NOT cure the cartoon look (`AP-R13`). Switching to real CAD `.glb` + 4K CC0 photogrammetry + 3-scale scanned PBR + real 32-bit `.hdr` IBL + Hardware `GTAOPass` + planar wet `Reflector` + restrained filmic LUT produces a `+30 to +80` point jump on first pass.

![Directed Anti-Cartoon Guarding Loop Dashboard](media/AntiCartoon_Guarding_Loop_Graph_Dashboard.png)

## Primary Languages Represented

- **Multi**: 7 repos
- **Python**: 7 repos
- **TypeScript**: 5 repos
- **JavaScript**: 3 repos
- **HTML**: 2 repos
- **C++**: 1 repos
- **Rust**: 1 repos
