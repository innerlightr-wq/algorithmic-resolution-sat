# Final Report — Sharp Tensor Observational Blindness and SAT Release Preparation

Final audit, 6 December 2026. Workspace
`(final-audit workspace)/`.

> **v0.4.1 status.** This report records the v0.4.0 final audit and is kept as that
> record. Current state: **43 assertions, 43 PASS, 0 FAIL**, byte-identical across two
> runs; manuscript **version 1.1**, **17 pages**, zero unresolved references; Lean
> unchanged. See `CORRECTION_LEDGER.md` items V1–V10 and the repository `CHANGELOG.md`.

**32 assertions, 32 PASS, 0 FAIL**, byte-identical across two runs. Six Lean 4.36.0
theorems, no imports, 0 `sorry`, axioms `[propext, Quot.sound]`. Manuscript compiles
to 5 pages with zero unresolved references. *(The page count stated here was for an
intermediate build; the v0.4.0 PDF is 6 pages and the v0.4.1 PDF is 17.)*

**Repository verified independently:** `fa88b2c1318635f39ebd7ba6c5151edf8d666619`,
`main`, tag `v0.3.0` only, clean tree. All four earlier campaigns preserved unmodified
(14 + 17 + 14 + 14 deliverables). **Nothing published, pushed, tagged or deposited.**

## Verdict

**Mathematical status: valid new application, with established prior results and
direct consequences clearly separated. Publication status: suitable as a reproducible
methods-and-limits release. Recommendation: PROCEED to a candidate `v0.4.0`, for
author approval.**

This reverses the previous HOLD, because the specific blockers behind it are now
discharged — the local-Clifford provenance is documented and placed in the abstract,
all three outstanding literature directions are searched with sources and
*differences* recorded, and the observer specification error is found and fixed in a
way that **strengthens** the theorem. Details in `RELEASE_DECISION.md`.

## What the audit changed

**The brief's suspected specification error was real.** The previous campaign's
observer used the **unlabelled** multiset of coordinate marginals. Its full-class
extremiser — the coordinate-subspace pair, one block fixed and one free — is
O₁-equivalent but has labelled marginals `(4,4,4,0,0,0)` versus `(0,0,0,4,4,4)`, so it
is inadmissible under O₂. Correcting this gives:

    ω_{f_R,O₁}(0) = min(|R|, n−|R|)
    ω_{f_R,O₂}(0) = ω_{f_R,O₃}(0) = min(|R|, n−|R|) − 1

exhaustively over **every** half-dimensional code at `n = 4, 6`, with the three
observer keys computed separately and never pooled.

**And it strengthens the theorem**: the O₂/O₃ value needs **no connectedness
hypothesis**, because labelled marginals already exclude the larger extremiser. A
confinement difference of `|R|` forces projected dimensions `0` and `|R|`, i.e. all
coordinates of `R` fixed in one code and all uniform in the other.

**A correction to my own earlier claim.** "Connectedness is worth one bit" is true
**only** relative to an observer without labelled marginals. Under O₂ or O₃ the
full-class and connected-class moduli are **equal at every `(n, r)`** — the two
mechanisms do **not** compose.

**Theorem C strengthens the scope.** Grouping all of `R` at one site and all of `Rᶜ`
at another at unit distance makes `T_C` a two-party matrix; a rank-`k` matrix is
mutually locally restrictable with `Δ₂(k)`; and `H(Δ_{a,b}(k)) = log₂ k`. So the
complete price family **contains every labelled cut rank**, the standalone rank
observable is redundant, and the limitation is one of the price **family** — not of a
single fixed-placement scalar. Dimension must still enter as a class condition,
because a nonzero tensor with all indices at one site has price zero.

**The connectedness proof is now one line.** `C_s` has systematic generator
`G = [J | I_s]`, hence `H = [I_s | J]`; the fundamental bipartite graph of `A = J` is
`K_{s,s}`, which is connected, so the matroid is connected and self-duality of `λ`
transfers it to `D_s`.

## The twelve questions

Answered in full in `CLAIM_EVIDENCE_MAP.md`. In brief: **(1)** yes, the correction was
valid; **(2)** `min(|R|,n−|R|)` for O₁ and `min(|R|,n−|R|) − 1` for O₂/O₃; **(3)** yes,
the price family recovers every labelled cut rank; **(4)** yes, the standalone rank
observable is redundant; **(5)** yes, extremal at every region size with both matroids
connected; **(6)** additive `(min−1)/2`, or `⌈·/2⌉` for integer estimators, and
multiplicative at least `2^{(r−1)/2}`; **(7)** the projected solution cardinality, not
claimed unique; **(8)** see the ledger — the mechanism is classical, the sharp
specialisation is the contribution; **(9)** not located in the literature reviewed,
with limitations stated; **(10)** yes, both failures reported with their numbers and
scoped by Theorem H; **(11)** yes, the manuscript is ready; **(12)** yes, as a
methods-and-limits release.

## Honest residuals

* The extremal bound may be **folklore in matroid theory**; the search did not cover
  the monograph literature, and the manuscript claims only a new application.
* The `|R| = 1` case of mobility **is** the established frozen-variable notion; only
  the regional generalisation with the exterior held fixed is offered as new, and the
  algebraic-coding literature on shortened codes was not systematically searched.
* **F1's counting question is unresolved**: the number of distinct *attainable*
  confinement values in a fibre is not determined, so no logarithmic information bound
  is inferred from the interval width.
* The relationship between the detector strength `κ` and the super-resolution
  condition number is **not** established; the exponents differ (`n−1` versus `2p−1`
  in the error) because the problems differ.
* **No empirical contribution.** Two pre-registered solver experiments failed held
  out; neither was rescued.

## Deliverables

| file | content |
|---|---|
| `OBSERVER_SPECIFICATION.md` | the four observers, frozen; the confirmed specification error |
| `SHARP_AMBIGUITY_THEOREM.md` | B1, B2, B3, B4, B5 with the exhaustive census and witnesses |
| `TENSOR_CUT_RECOVERY.md` | Theorem C from the source's own definitions |
| `CONNECTED_EXTREMIZERS.md` | the eleven properties and the one-line connectedness proof |
| `MINIMAX_RECOVERY.md` | additive, integer and multiplicative limits |
| `COMPLEMENTARY_INFORMATION.md` | the recovery formula and the F2 audit with conventions fixed |
| `REPRESENTATION_OBSTRUCTION.md` | the multiplicity TV minimax, scoped |
| `PRIOR_ART_FINAL.md` | G0–G4 with sources, relations, differences and limitations |
| `DEPENDENCY_AUDIT.md` | checkpoint, Zenodo inspection, Lean scope, reproducibility |
| `CORRECTION_LEDGER.md` | every correction, including six errors of mine |
| `CLAIM_EVIDENCE_MAP.md` | claim→evidence and the twelve answers |
| `RELEASE_DECISION.md` | the two-axis classification and the recommendation |
| `manuscript/`, `code/`, `lean/`, `data/`, `out/`, `certs/`, `release/` | artefacts |
