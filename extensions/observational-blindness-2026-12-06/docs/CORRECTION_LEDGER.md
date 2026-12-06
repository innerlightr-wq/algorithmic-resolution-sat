# Correction ledger

Every correction made in this final audit, and every error of mine found in the
earlier campaigns. Nothing is silently fixed.

## Corrections to the earlier campaigns

**1. The observer specification error — CONFIRMED, and the brief was right.**
The previous campaign reported `ω(0) = min(|R|, n−|R|)` on the full class of
half-dimensional codes. Its observation function used
`marg = tuple(sorted(...))`, i.e. the **unlabelled multiset** of coordinate
marginals. That observer is strictly weaker than O₂, and its extremiser — the
coordinate-subspace pair with one block fixed and the other free — is **inadmissible**
once marginals are labelled. Resolved in `OBSERVER_SPECIFICATION.md` and
`SHARP_AMBIGUITY_THEOREM.md`: the correct values are
`ω_{O₁}(0) = min(|R|,n−|R|)` and `ω_{O₂}(0) = ω_{O₃}(0) = min(|R|,n−|R|) − 1`.

**2. "Connectedness is worth one bit" — must be qualified.**
The earlier campaign stated this without reference to an observer. It is true
**only relative to an observer without labelled marginals**. Under O₂ or O₃ the
full-class and connected-class moduli are **equal at every `(n, r)`**: the stronger
observer already imposes the reduction, and the two mechanisms do **not** compose.

**3. "The profile carries nothing beyond matroid structure" — understated and
potentially misleading.**
Over `F_2` a labelled binary matroid **determines** its code, because the circuits of
`M_H` are the minimal supports of `C` and every codeword is a disjoint union of
circuits. So the binary visibility profile is a **complete** invariant on the
no-fixed-coordinate class, not a lossy one, and the question whether the numerical
profile contains more than matroid structure is vacuous. Restated in
`COMPLEMENTARY_INFORMATION.md`.

## Errors made during this final audit

**4. A rank-function key that omitted the ground set.**
My first injectivity test for "the matroid determines the code" keyed on **nonempty
proper** subsets only, which omits `r([n]) = n − dim C`. That produced a spurious
collision between the zero code `{00}` and the repetition code `{00,11}` at `n = 2`,
whose proper-subset rank functions are both identically `1` while their full ranks are
`2` and `1`. The assertion correctly **failed**, I found the witness, and the key was
completed. The mathematical claim was never in doubt.

This matters beyond the test: it is the same reason **O₀ alone does not determine
`dim C`** — a nonzero tensor with all indices at one site has price zero — which is
precisely why dimension must enter as a class condition.

**5. A combinatorially infeasible subspace enumerator.**
My first `all_codes_dim` enumerated subsets of size `k` from all `2^n − 1` nonzero
vectors, i.e. `C(63,6) ≈ 6.7·10⁷` at `n = 6`; the run had to be stopped. Replaced by
`all_subspaces_rref`, canonical-RREF enumeration, whose counts match the Galois
numbers `2, 5, 16, 67, 374, 2825` exactly.

**6. Two unused Lean hypotheses.**
`int_minimax_achievable` and `int_minimax_optimal` are proved by `omega` without using
`0 ≤ w`. Renamed to `_hw` and kept, because the hypothesis is needed to *read* `w` as
a fibre width, not for the algebra.

## Errors carried forward from earlier campaigns, already recorded there

* The `B4a` marginal coefficient (1, not 2) in the tensor campaign.
* The `B3c` invisibility threshold (permutation-invariance makes it hold at **every**
  order).
* A Monte-Carlo width where the exact planar half-perimeter applies.
* The Chebyshev-radius heuristic that printed `0.6187` instead of `1/√3`.
* The vacuous fixed-ceiling comparison at small `n`.
* The brittle step-monotonicity test on a 12-sample median.
* Two pre-registered solver experiments that failed held out; **not** rescued.

## Things that remain deliberately unresolved

* **F1's counting question.** The number of **distinct attainable** confinement values
  within an O₂/O₃ fibre is not determined here, so no logarithmic information bound is
  inferred from the interval width, and no average-case figure is given — that would
  need a prior we do not have.
* **The relationship between `κ` and the super-resolution condition number.** The
  exponents differ (`n−1` versus `2p−1` in the error) because the problems differ;
  the precise relationship is **not** established.
