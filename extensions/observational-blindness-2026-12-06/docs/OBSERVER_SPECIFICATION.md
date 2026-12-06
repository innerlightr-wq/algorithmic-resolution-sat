# Checkpoint A — the observer specification, frozen

Verification: `code/cpAB.py`, §A and §B0.

## The four observers, defined separately and never pooled

| | contents | observational equivalence |
|---|---|---|
| **O₀** | the complete family of Euclidean tensor prices at **all** labelled placements, for a fixed compatible spectral price system over `Q` | equality of the whole placement-indexed price function |
| **O₁** | O₀ **+** code dimension, solution cardinality, all labelled bipartition ranks | equality of the 4-tuple |
| **O₂** | O₁ **+** every **labelled** coordinate marginal under uniform solution sampling | equality of the 5-tuple |
| **O₃** | O₂ **+** the complete Hamming-distance distribution, the covering radius relative to the full cube, the connectivity-component counts at every Hamming threshold | equality of the 8-tuple |

Every theorem in this audit names its observer **and** its code class. Results from
different observers are never combined.

## How O₀ is handled, and what is *not* claimed

We use exactly **one** consequence of the price family: the labelled cut-rank profile.
Checkpoint C proves this is a consequence — grouping all of `R` at one site and all of
`Rᶜ` at another at unit distance makes `T_C` a two-party matrix, whose every
normalised spectral point is the ordinary rank. **No arbitrary spectral price is
evaluated numerically anywhere in this audit.** That is the strict separation the
brief demands between (i) computational verification of necessary invariants and
(ii) verification of full observational equivalence.

Full observational equivalence for the **lower-bound witnesses** is established
**mathematically**: for `C_s / D_s` it follows from exact local Fourier equivalence
(Checkpoint D), which gives equality of every compatible spectral price at every
placement; for the O₁ witnesses the cut-rank profiles are identically zero, verified
directly.

## O₀ alone does not give the dimension

A nonzero tensor with all indices at a single site has price zero, so the price family
does not determine `dim C`. This is why dimension enters as a **class condition**
(half-dimensional codes) or explicitly in O₁. The point surfaced concretely as a bug
in one of my own tests — see `CORRECTION_LEDGER.md`, item 3.

## The specification error in the previous campaign — **confirmed**

The previous campaign's observation function used

    marg = tuple(sorted( ... ))

i.e. the **unlabelled multiset** of coordinate marginals. **The brief's concern is
correct.** That observer is strictly weaker than O₂, and its full-class extremiser is
inadmissible once marginals are labelled.

**The inadmissible extremiser, identified.** The coordinate-subspace pair at `n = 6`:
`C = ⟨e₀,e₁,e₂⟩` (first block free, second fixed to 0) and `D = ⟨e₃,e₄,e₅⟩`. At
`R = {0,1,2}`: `I_dyn = 0` versus `3`; both have dimension 3, cardinality 8, and
**identically vanishing** cut ranks, so they are O₁-equivalent; their unlabelled
marginal multisets agree, which is why the old observer admitted them; but their
labelled marginals are `(4,4,4,0,0,0)` versus `(0,0,0,4,4,4)`.

**Mechanism.** By `I_dyn(R) = |R| − dim π_R C + λ(R)`, a confinement difference of
`|R|` with equal cut ranks forces projected dimensions `0` and `|R|`. A
zero-dimensional projection means every coordinate of `R` is **fixed**; a
full-dimensional projection means every coordinate of `R` is **uniform**. Those cannot
agree under O₂. Verified on the witness: `dim π_R = 3` and `0`, with the second
all-fixed.
