# Observational blindness and dynamical confinement (2026-12-06)

Extension accompanying release **v0.4.1** (first released as **v0.4.0**; the v0.4.0
tag is unchanged and v0.4.1 is a corrective release carrying manuscript version 1.1).

**Paper:** *Exact Observational Blind Spots and the Limits of Constraint-Based
Predictability in Boolean Solution Spaces* — version 1.1, `manuscript/main.pdf`, source
`manuscript/main.tex`.

## What this contains

For a binary linear code `C`, the indicator tensor `T_C` is a CSS stabiliser state and
the transversal Hadamard is a local Clifford carrying it to `T_{C⊥}`. **That
equivalence, and the invariance of entanglement-type invariants under it, are
established prior results**; so are the cut-rank / trellis-state-complexity / matroid
connectivity identities, and the optimal-recovery and functional-observability
frameworks. The contribution here is their sharp specialisation to a *dynamical*
target: the confinement `I_dyn(R) = rank(H_R)` of a transition mechanism restricted to
a coordinate region `R`.

| result | statement |
|---|---|
| **A** | a connected, equal-dimensional, mutually dual code pair agreeing on every compatible spectral price at every labelled placement and every labelled flattening rank, whose region confinement differs by `r − 1` |
| **B** | the exact ambiguity modulus: `min(\|R\|,n−\|R\|)` with unlabelled marginals, `min(\|R\|,n−\|R\|) − 1` with labelled ones, the latter needing **no** connectedness hypothesis |
| **C** | the complete price family contains every labelled cut rank |
| **D** | minimax limits: additive `(min−1)/2`, `⌈·/2⌉` for integer estimators, multiplicative `≥ 2^{(r−1)/2}` |
| **E** | recovery: `I_dyn(R) = \|R\| − log₂\|π_R C\| + λ(R)` and, with no tensor information at all, `I_dyn(R) = \|R\| − dim C + log₂\|π_{Rᶜ} C\|` |
| **F** | a scoped representation-dependent minimax obstruction, `1 − 1/k` |

## Reproduction

    sh run_all.sh <python>          # standard library only; 43 assertions; run twice
    cd manuscript && latexmk -pdf main.tex
    cd lean && lean Ambiguity.lean  # 6 theorems, 0 sorry, axioms [propext, Quot.sound]

`REPRODUCIBILITY.md` has the full instructions and the SHA-256 manifest.

### What changed in v0.4.1

Manuscript version 1.1 adds complete standalone proofs of the five main theorems
(including the `|R| > n/2` case, handled via the complementary projection and the
common connectivity identity `λ(R) = λ(Rᶜ)`), a formal setting section defining the
target, observer, observational fibre, ambiguity modulus and minimax estimator, the
`s ≥ 2` and characteristic-`≠ 2` qualifications, a rigorous proof and explicit
assumptions for the marginal-price profile, accurate three-way verification language,
a dual ChatGPT/Claude assistance disclosure, and citations to the antecedent work.
`code/cpRev.py` adds 11 assertions covering every statement proved for the first time
in version 1.1. **No mathematical result was withdrawn or weakened.**

## Scope, stated plainly

* The Lean file certifies **arithmetic cores only**; its header enumerates what it does
  not cover, including the external tensor theorem and all coding-theoretic content.
* Two pre-registered solver-prediction experiments **did not** demonstrate held-out
  improvement; they are retained as negative results in `docs/`. They motivated the
  mathematical redirection but do **not** prove that all constraint-based predictors
  must fail.
* No flaw in the external tensor paper is claimed or implied.
* The extremal results were **not located in the literature reviewed**; exhaustive
  priority is **not** claimed. See `docs/PRIOR_ART_FINAL.md`.
