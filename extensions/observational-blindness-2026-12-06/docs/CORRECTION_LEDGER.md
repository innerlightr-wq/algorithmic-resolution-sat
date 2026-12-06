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

## Corrections made in v0.4.1 (manuscript version 1.1)

Nothing in v0.4.0 was mathematically wrong; what follows are defects of *statement*,
*scope* and *released code*, all found in review of the compiled version 1.0.

**V1. Characteristic two was dismissed too briefly.** Version 1.0 said only that in
characteristic two "the Hadamard matrix has rank one and `|C| = 0`". The second clause
is false for the zero code: `|C| = 2^{dim C} = 1` there. The statement is now
qualified — the scalar vanishes **precisely for positive-dimensional** codes — and the
non-invertibility of `H` is given as the independent reason the equivalence is
unavailable in either case.

**V2. `s ≥ 2` was in the definition but its role was unstated.** Minimum distance two
requires a weight-two `u`, which exists only for `s ≥ 2`; at `s = 1` the construction
degenerates (`C_1 = D_1`). The hypothesis is now carried in the theorem statement and
its role is pointed out at the step that uses it.

**V3. The `|R| > n/2` case of the sharp theorem was asserted, not proved.** Version
1.0 gave the marginal-exclusion argument only for the case `|R| ≤ s`. The proof now
passes to the complementary projection through a new antisymmetry corollary, using the
common connectivity identity `λ(R) = λ(Rᶜ)` together with `λ_C = λ_D` (which the
observer supplies, since `O₀` determines every labelled cut rank).

**V4. The abstract overstated the construction's reach.** The `r − 1` separation is
for regions **inside the first block**; the general sharp value is
`min(|R|, n−|R|) − 1`. Both are now stated.

**V5. The marginal-price profile was conflated with the price family.** Version 1.0's
proposition sat beside the `O₀` results without saying that marginal prices are
**not** part of `O₀`: `O₀` prices the full tensor and is dual-blind, the profile
prices contracted tensors on subsets and is dual-sensitive. The distinction is now
explicit, the proposition has a proof, and its placement, field and marginalisation
assumptions (nondegenerate placements, characteristic `≠ 2`, ordinary tensor
marginal — not existential projection) are stated.

**V6. "All claims are verified by exact scripts" was inaccurate.** Analytical proofs,
finite computational checks and Lean verification are now separated in §14, with the
actual ranges and counts given, and with the explicit statement that the finite checks
are not proofs of the general statements.

**V7. The AI-assistance disclosure named only one assistant.** ChatGPT (OpenAI) and
Claude (Anthropic) are now both named, with their respective contributions.

**V8. Dead and incorrect helper in released code.** `code/lib.py` shipped a function
`hadamard_gf2` whose body ignored both of its index arguments and therefore did not
compute a Hadamard transform. **No check script ever called it**, so no published
assertion depended on it and no result changes. It is removed in v0.4.1 rather than
repaired: the local Fourier identity is only ever asserted in characteristic `≠ 2`,
where the correct `hadamard_all` applies. The identity itself is now verified
coefficientwise over `Q` in `code/cpRev.py` (check R5).

**V9. Statements proved for the first time in version 1.1 had no computational
check.** `code/cpRev.py` adds 11 assertions covering all of them, bringing the suite
to 43.

**V10. The v0.4.0 manifest listed an untracked build artefact.** `SHA256SUMS.txt`
included `./code/__pycache__/lib.cpython-314.pyc`, a byte-code cache that is
gitignored, interpreter-version specific and not reproducible. It is dropped from the
v0.4.1 manifest, which now covers 33 source, data, log and document files, all of them
tracked. `sha256sum -c SHA256SUMS.txt` passes on a clean checkout.

**Consistency note.** The four pre-existing verification logs
(`cpAB.log`, `cpCD.log`, `cpEFH.log`, `cpResultE.log`) are **byte-identical** to the
v0.4.0 ones. Only `out/RUN1.txt`, `out/RUN2.txt` (totals 32 → 43) and the new
`cpRev.log` differ. That is the intended signature of a revision that changed
statements and proofs but no mathematics.
