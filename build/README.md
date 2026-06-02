# CLARiTy talk — "Constraining soil-carbon responses to land-use change in Brazil"

Deliverable: **`Clarity Presentations_Bo Yi_V1(LSCE).pptx`** — a 13-slide, ~12-minute
talk for the CLARiTy Annual General & Challenge Meeting (Exeter, 8–10 June 2026,
Challenge 3). Built for **Bo Yi (LSCE/IPSL)**, on the official CLARiTy template palette
(navy `#17406D`, blues/teals/greens, orange accent; Arial; 16:9). Every slide has
speaker notes with timing cues.

## Structure
1. Title · 2. Why land-use carbon is the budget's biggest uncertainty ·
3. The C₃/C₄ gap in models · 4. Objectives & approach (MetaCRF + SpatialTau) ·
5. Data & sites · 6. Result 1 — C₄ transitions lose less SOC ·
7. Result 2 — loss rates over time · 8. Result 3 — recovery dynamics ·
9. Synthesis: C₃/C₄ response functions · 10. From data → ORCHIDEE (SpatialTau) ·
11. Implications for CLARiTy · 12. Conclusions & next steps · 13. Acknowledgements.

## How it was built (reproducible)
- `figs/gen_backgrounds.py` — custom on-brand background / concept figures (matplotlib).
- `deck.py` — declarative slide engine: every primitive draws to PPTX **and** records an
  op; a PIL previewer replays the ops so the deck can be QA'd without LibreOffice
  (LibreOffice headless conversion is broken in the build environment).
- `build_deck.py` — slide content + speaker notes; emits the `.pptx` and a preview.
- Run: `python3 figs/gen_backgrounds.py && python3 build_deck.py`

## Figures
- **Fig 1 / 3 / 4** are the author's own figures, extracted from the manuscript draft.
- **Fig 2** (transition comparison) was **regenerated from the raw meta-analysis data**
  (`assets/crf_processed.csv`, 1,573 usable obs): C3→C4 loses less SOC than C3→C3
  (LRR −0.05 vs −0.14, Welch p ≈ 8×10⁻⁵), reproducing the manuscript's headline result.
- Concept figures (budget uncertainty, C₃/C₄, framework, CRF curves, SpatialTau) are
  generated from project facts + the manuscript's own ln-fits.

## Known gaps (need local inputs)
- **04_SpatialTau** process-modelling results were not available (local only). Slide 10 is
  an honest framework/roadmap slide flagged "in progress"; drop in the real τ maps when ready.
- The two `EO4BK Results1/2.pptx` reference decks were local-only and not used.

Background facts cited: Global Carbon Budget 2024 (Friedlingstein et al., ESSD);
CLARiTy = *Combining LAnd-use, modelling and Remote-sensing to Transform carbon budgets*,
funded by Schmidt Sciences / Virtual Institute for the Carbon Cycle (VICC).
