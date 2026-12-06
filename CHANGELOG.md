# Changelog

All notable changes to this repository. Earlier releases predate this file; their
content is recorded in `docs/VERSION_HISTORY.md` and in the release notes on GitHub.

## [v0.4.0] — 2026-12-06 — Exact Observational Blind Spots and Dynamical Confinement

### Added
- `extensions/observational-blindness-2026-12-06/` — exact observational blind spots
  for dynamical confinement in binary linear constraint systems.
  - New manuscript *Exact Observational Blind Spots and the Limits of
    Constraint-Based Predictability in Boolean Solution Spaces* (version 1.0), source
    and PDF.
  - Verification suite (Python standard library only), 32 assertions, run twice with
    byte-identical output.
  - `lean/Ambiguity.lean` — 6 theorems, no imports, 0 `sorry`, axioms
    `[propext, Quot.sound]`.
  - Machine-readable census `data/census.json`, verification logs, full theorem and
    proof documentation, observer specification, prior-art and dependency audits,
    correction ledger, claim–evidence map.
- `CHANGELOG.md` (this file).

### Results
- Sharp ambiguity modulus for the region-confinement target, computed exactly for
  explicitly separated observers: `min(|R|,n−|R|)` when coordinate marginals are
  unlabelled, `min(|R|,n−|R|) − 1` once labelled.
- A connected, equal-dimensional, mutually dual code pair agreeing on every compatible
  spectral price at every labelled placement and every labelled flattening rank, with
  region confinement differing by `r − 1`.
- The complete Euclidean tensor-price family contains every labelled cut rank.
- Sharp minimax limits: additive `(min(|R|,n−|R|) − 1)/2`, `⌈·/2⌉` for integer
  estimators, multiplicative `≥ 2^{(r−1)/2}` for the admissible-increment count.
- Two recovery identities, the second using no tensor information at all:
  `I_dyn(R) = |R| − log₂|π_R C| + λ(R)` and
  `I_dyn(R) = |R| − dim C + log₂|π_{Rᶜ} C|`.
- A scoped representation-dependent minimax obstruction, `1 − 1/k`, for a
  multiplicity-sensitive clause-selection rule.

### Changed
- Root `README.md`: new extension documented under "Post-publication extensions".
- `CITATION.cff`: version `0.4.0`, release date, and references for the external
  tensor paper, local-Clifford provenance, matroid/trellis complexity, SAT
  connectivity, frozen variables, functional observability, and super-resolution.

### Corrected
- The ambiguity modulus reported during development on the full code class used the
  **unlabelled** multiset of coordinate marginals; the corrected statement is
  observer-specific. See `docs/CORRECTION_LEDGER.md` in the extension.
- "Connectedness improves the bound by one bit" holds only relative to an observer
  **without** labelled marginals; under the stronger observers the two mechanisms do
  not compose.

### Preserved
- The September 2026 manuscript, all figures, and the frozen Phase 1–4 record are
  unchanged. Nothing in this release revises a published claim.
- Two pre-registered solver-prediction experiments that did **not** demonstrate
  held-out improvement are retained as negative results.

### Attribution
- Local Fourier/Clifford equivalence, and the invariance of entanglement-type
  invariants under local Clifford equivalence, are **established prior results**.
- Cut-rank / trellis-state-complexity / matroid-connectivity identities,
  shortening–puncturing duality and rank–nullity are **classical**.
- Functional observability and minimax optimal recovery are **established
  frameworks**.
- The extremal results were **not located in the literature reviewed**; exhaustive
  priority is **not** claimed.
- No flaw in the external tensor paper is claimed or implied.

## [v0.3.0] — 2026-10-28
Certified covering-radius measurement: representation invariance and lazy constraints.
See the GitHub release notes and `docs/VERSION_HISTORY.md`.
