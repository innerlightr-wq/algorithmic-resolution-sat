# Release decision

## Classification along the two required axes

### Mathematical status, item by item

| item | status |
|---|---|
| local Fourier/Clifford blindness across all spectral points, placements, flattening ranks | **established prior result** |
| cut rank = trellis state complexity = matroid connectivity, self-dual; shortening–puncturing duality | **established prior result** |
| ambiguity modulus, factorisation equivalence, Chebyshev-centre minimax, target-specific (functional) observability framing | **established prior result** |
| frozen/backbone variables — the `\|R\| = 1` case of mobility | **established prior result** |
| `E*_ε = ε/√κ` and inverse-power recovery scaling | **direct consequence** of established optimal recovery; **different exponent** from the super-resolution literature |
| Theorem B1 bound; the extremal bound with antisymmetry; the recovery formula | **direct consequence** |
| the **connected** extremal construction `C_s / D_s`, eleven properties, one-line `K_{s,s}` connectedness proof | **valid new application** |
| Theorem B: the **exact** moduli per observer, and the proof that labelled marginals and connectedness **do not compose** | **valid new application**, and the strongest candidate for *potentially original sharp theorem* — classified conservatively as the former, since its proof is a consequence of classical ingredients |
| Theorem C: the complete price family contains every labelled cut rank | **valid new application** of Theorem 1.1(2) |
| Theorem H: multiplicity-sensitive TV minimax `1 − 1/k`, `(1−1/k)(1−k/M)` | **valid new application**, elementary |
| the two solver-prediction experiments | **refuted claims** |
| F1's attainable-value count; the `κ` ↔ super-resolution-conditioning relationship | **unresolved**, explicitly left open |

### Publication status

**Suitable as a reproducible methods-and-limits repository release.**
*Not* suitable as a claim of a major original theorem, and the manuscript does not
make one.

## Recommendation: **PROCEED to a candidate `v0.4.0` release, for author approval**

This reverses the HOLD of the two previous campaigns. The reversal is justified
because the specific blockers that produced it have been discharged, not because the
project is now larger.

| blocker that produced the earlier HOLD | status now |
|---|---|
| the blindness is a known invariance and the manuscript did not say so | **discharged** — the local-Clifford provenance is established, cited, and stated **in the abstract** |
| three literature directions unsearched (SAT backbone/frozen, observability/controllability, super-resolution) | **discharged** — all three searched, sources recorded, relations and *differences* stated; the super-resolution exponent is explicitly **different** and not identified with ours |
| the observer specification was wrong, so the headline modulus was wrong | **discharged and improved** — the corrected O₂/O₃ value needs **no** connectedness hypothesis |
| no predictive result exists | **unchanged, and now explained** — both failures are reported with their numbers, and Theorem H gives a scoped partial explanation |
| the repository has no Zenodo record | **unchanged** — a fact, not a blocker; it makes the deposit a new concept DOI rather than a version |

The brief's own standard is met: *"A methods-and-limits release need not claim a major
original theorem, provided its precise contributions, negative results, attribution,
and reproducibility justify publication."*

## What is prepared, and what is deliberately NOT done

**Prepared** (all inside this workspace, nothing in the repository):

* `manuscript/main.tex` and `main.pdf` — 5 pages, compiles clean, zero unresolved
  references.
* Verification scripts `code/cpAB.py`, `cpCD.py`, `cpEFH.py`, `lib.py`; `run_all.sh`.
* `data/census.json` — machine-readable census.
* `lean/Ambiguity.lean` — 6 theorems, 0 `sorry`, scope stated in the header.
* `certs/REPRODUCTION.md` — double-run certificate and SHA-256 manifest.
* `release/` — draft `CHANGELOG` entry, draft `CITATION.cff` additions, draft release
  notes.

**NOT done, and requiring explicit author approval:**

* No branch or worktree created in the repository.
* No file added to `extensions/observational-blindness-2026-12-06/`.
* No commit, no push, no tag, no GitHub release.
* No Zenodo deposit; **no DOI invented**. Whether the GitHub–Zenodo webhook is enabled
  is configured on Zenodo's side and cannot be verified from here.
* No external PDF redistributed; the tensor paper's licence was not established.
* `README.md`, `CITATION.cff` and `CHANGELOG.md` in the repository are **untouched**;
  drafts only are supplied.

## Proposed integration, for approval

    branch     research/observational-blindness-2026-12-06   (worktree, not main)
    directory  extensions/observational-blindness-2026-12-06/
    tag        v0.4.0
    preserve   paper/, notes/, docs/validation/** byte for byte

Version `v0.4.0` fits the history: `v0.3.0` is the only existing tag.

## Residual risks the author should weigh

1. **The extremal bound may be folklore in matroid theory.** It is a direct
   consequence of `λ_M ≥ 1` for connected matroids plus the decomposition identity.
   The manuscript uses "not located in the literature reviewed" and claims only a new
   *application*; the search did not cover the matroid monograph literature.
2. **The `|R| = 1` case of mobility is the established frozen-variable notion.** The
   manuscript says so. The generalisation to `|R| ≥ 2` with the exterior held fixed is
   what is offered as new, and it was not located — but the algebraic-coding literature
   on shortened codes was not systematically searched.
3. **No empirical contribution.** The release's value is mathematical and
   methodological; its two experiments are negative and are presented as such.
