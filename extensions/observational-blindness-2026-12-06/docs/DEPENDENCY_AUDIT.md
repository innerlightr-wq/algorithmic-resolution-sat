# Dependency and verification audit

## Repository checkpoint — independently verified

    commit   fa88b2c1318635f39ebd7ba6c5151edf8d666619   (short: fa88b2c)
    branch   main
    tags     v0.3.0        (the only tag)
    status   clean, 0 modified files

**Verified directly, not taken from the brief.** The brief's reported checkpoint is
correct.

### Zenodo configuration — inspected, not assumed

There is **no `.zenodo.json`** in the repository, so there is no in-repo metadata
override for a Zenodo deposit. `CITATION.cff` line 41 records
`10.5281/zenodo.23038050` as the **antecedent paper's** version DOI (concept
`10.5281/zenodo.18216781`), line 50 records a second antecedent, and the file states
"No DOI yet" for this repository. **The repository therefore has no version-specific
DOI.** Whether a GitHub–Zenodo webhook is enabled is configured on Zenodo's side and
**cannot be verified from here**; this is recorded as a limitation, and **no DOI is
invented**.

## External dependency

OpenAI, *Euclidean Geometry in the Asymptotic Spectrum of Tensors*, 24 November 2026,
sha256 `7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5`.

Used in this audit: **Theorem 1.1(1)** (`H(Δ_S(q)) = W(S) log₂ q`), **Theorem 1.1(2)**
(grouping indices at a site, and the spectral-point form), **eq. (2.2)** (placement
transport, and the statement that sites at distance zero may be identified), and
monotonicity under local maps. Nothing else.

**The PDF is not redistributed.** Its licence was not established, and it is kept
locally for reading only. The author's own manuscripts (cluster blind spots, prime-gap
coherence, observational fibers) were read in earlier campaigns at the hashes recorded
there and are likewise not redistributed.

## Earlier campaigns — preserved, unmodified

    sat-euclidean-tensor-geometry-2026-12-06                14 deliverables
    sat-constraint-conditioned-predictability-2026-12-06    17 deliverables
    observational-blindness-tensor-sat-2026-12-06           14 deliverables
    coarse-fine-symmetry-audit-2026-12-06                   14 deliverables

All read-only. All reports, failed hypotheses, scripts, certificates and source
versions intact.

## Formal verification — exact scope

`lean/Ambiguity.lean` compiles under **Lean 4.36.0** with **no imports at all** (core
only, no mathlib). `grep -c sorry` returns **0**. `#print axioms` gives
`[propext, Quot.sound]` for all six theorems — the standard pair, no `sorryAx`, no
custom axiom.

**Statements formalised:** `gap_le`, `gap_le_connected`, `gap_sharp`,
`gap_min_bound`, `int_minimax_achievable`, `int_minimax_optimal`.

**Proof coverage — stated so it cannot be overread.** Only two arithmetic cores are
formalised: the decomposition bound given `dv + dm + lam = m` with `dv, dm ≥ 0`, and
the integer minimax identity `⌈w/2⌉`. The file's header enumerates what is **not**
formalised: that `dv, dm, lam` are the shortened-dual dimension, the shortened
dimension and the log cut rank; that `lam ≥ 1` is matroid connectedness; that `lam` is
self-dual; the local Fourier/Clifford equivalence; Theorem 1.1 or any statement about
spectral prices; the labelled-marginal exclusion argument; and the multiplicative
minimax identity, which needs square roots.

**Formalising elementary arithmetic here does not constitute machine verification of
the spectral theorem or of any coding-theoretic content**, and the manuscript says so.

## Reproducibility

    sh run_all.sh <python>

Python: **standard library only** (`fractions`, `math`, `itertools`, `random`,
`json`). All `F_2` algebra is exact integer bit arithmetic; all probability and
modulus identities are checked in exact rational arithmetic. Every printed assertion
is a computed boolean.

Two runs produced **byte-identical** assertion lines: **32 PASS, 0 FAIL**. Per-script
counts and hashes are in `certs/REPRODUCTION.md`.

Manuscript: `manuscript/main.tex`, compiled with `latexmk -pdf` to a 5-page PDF with
**zero** unresolved references in the final pass.
