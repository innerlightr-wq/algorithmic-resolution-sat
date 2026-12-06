# Changelog

All notable changes to this repository. Earlier releases predate this file; their
content is recorded in `docs/VERSION_HISTORY.md` and in the release notes on GitHub.

## [v0.4.1] — 2026-12-06 — Corrective release: manuscript version 1.1

Documented corrective release. The `v0.4.0` tag, its commit
`f40e652b4218302a7e745bf412893a2eaa36e4e7` and its assets are **unchanged**; nothing
was moved, force-pushed, overwritten or deleted. No mathematical result of v0.4.0 was
withdrawn, weakened or renumbered in substance.

### Changed
- Manuscript raised to **version 1.1** (17 pages, was 6). Ten bounded revisions:
  1. Complete standalone proofs of the five main theorems. The sharp-ambiguity proof
     now handles `|R| > n/2` explicitly, via the complementary projection and the
     common connectivity identity `λ(R) = λ(Rᶜ)`, through a new antisymmetry
     corollary.
  2. New §2 *Formal setting* defining class, target, observer, observational
     equivalence and fibre, ambiguity modulus, estimator and minimax error; a lemma
     records that `O₀` and `O₁` induce the **same fibres** on a fixed-dimensional
     class, so every statement about `O₁` there is a statement about the price family
     alone.
  3. `s ≥ 2` fixed in the construction (it is needed for minimum distance two) and
     the coefficient field, characteristic `≠ 2`, specified throughout. The abstract
     now says that the `r − 1` separation is for regions **inside the first block**
     and that the general sharp value is `min(|R|, n−|R|) − 1`.
  4. The marginal-price profile is given a rigorous proof, with the marginalisation
     lemma `μ_R(T_C) = |C[Rᶜ]|·T_{π_R C}`, a self-contained proof of unique `F₂`
     representability, and explicit placement, field and marginalisation assumptions.
     It is now stated explicitly that the marginal-price profile is **not** part of
     the full-tensor price family `O₀`: `O₀` is dual-blind, the profile is not.
  5. In the Chebyshev-centre theorem, `a` and `b` are specified as the minimum and
     maximum positive target values **on the observational fibre**; in the
     total-variation theorem, `M ≥ k` is required and a matching lower bound is
     supplied by symmetrisation of a convex objective.
  6. The characteristic-two statement is qualified: `|C| = 2^dim C` vanishes in
     characteristic two **precisely for positive-dimensional** codes, and the
     Hadamard matrix is singular there, so neither the identity nor the equivalence
     is available.
  7. *"All claims are verified by exact scripts"* replaced by a three-way
     §14 *Verification status* separating analytical proofs, finite computational
     checks (with the actual ranges and counts), and Lean verification of selected
     elementary statements.
  8. AI-assistance disclosure now names **both** ChatGPT (OpenAI) and Claude
     (Anthropic) with their respective contributions.
  9. Direct citations added to the author's antecedent SAT paper, the ERV note, the
     confluent cluster blind-spot paper and the prime-gap manuscript, and the
     repository and verified release links added to the reproducibility section.
  10. Bibliography completed with authors and publication information where
      established; abstract shortened and split for readability.
- Verification suite: **43 assertions** (was 32), run twice with byte-identical
  output; `out/RUN1.txt`, `out/RUN2.txt` and `out/verification-logs/` regenerated.

### Added
- `extensions/observational-blindness-2026-12-06/code/cpRev.py` — 11 assertions
  covering every statement proved for the first time in manuscript version 1.1:
  the cut-rank identity evaluated from **actual** flattening ranks over `Q` together
  with the visibility/mobility/boundary decomposition; the target-range lemma over
  every code of `C_{2s,s}`; the coordinate-subspace extremisers for both `r ≤ s` and
  `r > s`, with their `O₁` agreement and `O₂` separation; antisymmetry under
  complementation; the local Fourier identity coefficientwise over `Q`; the
  marginalisation lemma; matroid reconstruction from the circuit indicators; the
  marginal-price profile equivalence with the `n = 1` counterexample; and the
  fixed-`M` total-variation minimax with the vertex structure of `K_M`.

### Removed
- Dead helper `hadamard_gf2` in `extensions/.../code/lib.py`. It was never called by
  any check script, so no published assertion depended on it, and its body was wrong:
  it ignored both of its index arguments and did not compute a Hadamard transform.
  Removed rather than repaired, since the local Fourier identity is only ever asserted
  in characteristic `≠ 2`, where the correct `hadamard_all` applies. Recorded in the
  correction ledger.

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
