# Reproducibility — observational-blindness extension

## Environment

* Python **standard library only** for the verification suite (`fractions`, `math`,
  `itertools`, `random`, `json`). No third-party package is required.
* Lean **4.36.0**, used with **no imports at all** (core only, no mathlib).
* LaTeX: `latexmk` + `pdflatex`.

## Commands

    sh run_all.sh <python>                 # writes out/<timestamp>/*.log, prints totals
    cd manuscript && latexmk -pdf main.tex # 17 pages, zero unresolved references
    cd lean && lean Ambiguity.lean         # prints the axiom profile

## Expected baseline

    43 assertions, 0 failures
    byte-identical assertion lines across two runs
    6 Lean theorems, 0 sorry, axioms [propext, Quot.sound]

Every printed assertion is a **computed boolean**, not a transcribed claim. All `F_2`
algebra is exact integer bit arithmetic; all probability and modulus identities are
checked in exact rational arithmetic.

The one randomised element is the `n = 6` sample in `cpRev.py` R4, drawn from a
`random.Random` seeded with a fixed constant, so the run is deterministic; the
`n = 4` and `n = 5` parts of the same check are exhaustive over code pairs.

## Scripts

| script | content |
|---|---|
| `code/lib.py` | shared exact primitives; the four observer keys; canonical-RREF subspace enumeration |
| `code/cpAB.py` | observer specification; the confirmed specification error; the exhaustive census of ambiguity moduli |
| `code/cpCD.py` | cut-rank recovery from the price family; the connected extremiser audit |
| `code/cpEFH.py` | minimax limits; the recovery formula; the marginal-visibility audit; the representation obstruction |
| `code/cpResultE.py` | the complementary-projection identity over **every** subset of coordinates |
| `code/cpRev.py` | additions for manuscript version 1.1: the cut-rank identity from actual flattening ranks over Q, the target range lemma, the coordinate-subspace witnesses, antisymmetry under complementation, the local Fourier identity over Q, the marginalisation lemma, matroid reconstruction, the marginal-price profile equivalence, and the fixed-`M` TV minimax |

## Lean proof coverage — exact scope

Statements: `gap_le`, `gap_le_connected`, `gap_sharp`, `gap_min_bound`,
`int_minimax_achievable`, `int_minimax_optimal`. Imports: **none**. Axioms:
`propext`, `Quot.sound` — the standard pair; no `sorryAx`, no custom axiom.

**Not formalised**, and the file header says so: that the three quantities are the
shortened-dual dimension, the shortened dimension and the log cut rank; that
`lam ≥ 1` is matroid connectedness; that `lam` is self-dual; the local
Fourier/Clifford equivalence; the external Theorem 1.1 or any statement about
spectral prices; the labelled-marginal exclusion argument; and the multiplicative
minimax identity. **Formalising elementary arithmetic does not constitute machine
verification of the spectral theorem.**

## Existing repository verifications

The pre-existing verification scripts were re-run against this branch and pass:
`scripts/phase2/h0_correspondence_verify.py`,
`scripts/phase2/hamming_ball_theorem_verify.py`,
`scripts/phase3/fragmentation_theorem_verify.py` (0 violations in 877 checks).
These require `networkx`, `numpy`, `scipy` per the root `requirements.txt`.
