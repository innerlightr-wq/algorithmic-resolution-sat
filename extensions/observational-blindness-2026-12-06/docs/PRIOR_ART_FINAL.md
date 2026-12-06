# Checkpoint G — final literature and attribution audit

All three outstanding directions are now discharged. Search terms, sources examined,
and limitations are recorded per section. Per the brief, the wording
**"not located in the literature reviewed"** is used throughout rather than any claim
that no prior result exists.

## G0 — the local-Clifford provenance (established, must appear prominently)

`T_C = Σ_{x∈C} |x⟩` is, up to normalisation, a **CSS stabiliser state**; the
transversal Hadamard is a **local Clifford** operation with
`H^{⊗n} T_C = |C| · T_{C^⊥}`. The invariance of entanglement-type invariants under
local Clifford equivalence is classical: *"Any stabilizer state is local Clifford (LC)
equivalent to some graph state"*; *"Homological invariants of multi-party stabilizer
states with respect to local Clifford equivalence are discrete entities defined in
terms of the entanglement a state enjoys with respect to arbitrary groupings of the
parties"*; and *"a finite set of invariants completely characterizes the LC
equivalence class of any stabilizer state"*. There is a paper at the exact
intersection of our framing: **On Local Equivalence, Surface Code States and
Matroids**.

**Consequence.** Proposition "blindness across every spectral point, every placement,
every flattening rank" is a **special case of a known invariance**. No novelty is
claimed for it, and the manuscript states this in its abstract.

Sources: [On Local Equivalence, Surface Code States and Matroids](https://arxiv.org/html/0911.1571), [Homological invariants of stabilizer states](https://arxiv.org/pdf/quant-ph/0611131), [Finite set of invariants for LC equivalence](https://arxiv.org/html/quant-ph/0410165), [Local Clifford equivalence to CSS codes](https://arxiv.org/abs/2610.28737), [Kashyap, Matroid Pathwidth and Code Trellis Complexity](https://arxiv.org/abs/0705.1384).

## G1 — SAT backbone and frozen variables

**Search terms:** SAT backbone frozen variables; solution space connectivity; Gopalan;
Achlioptas Ricci-Tersenghi; conditionally frozen.

**What the literature establishes.** Achlioptas and Ricci-Tersenghi were the first to
prove rigorously that freezing occurs in a random CSP: for `k`-SAT with `k ≥ 8`, over
a range of densities below the threshold, for **every** satisfying assignment the vast
majority of variables are **1-frozen**. Solutions organise into exponentially many
clusters, each small and far from the others, with most variables inside a cluster
frozen. Every cluster has at least `(1 − 2/k)n` frozen variables, and `Ω(n)` frozen
variables implies `2^{Ω(n)}` clusters. Gopalan et al. (2006) study connectivity of the
solution graph and the associated complexity dichotomies, motivated by the behaviour
of WalkSAT and DPLL.

**Relation to our objects.** The `|R| = 1` case of `d_mob` — can coordinate `i` be
flipped alone, i.e. is `e_i ∈ C` — **is** the frozen-variable notion, and it is
established. What differs:

* the literature's freezing is **within a cluster** of a random instance, a statement
  about typical structure under a distribution;
* our `d_mob(R) = dim C[R]` for `|R| ≥ 2` is **regional immobility with the exterior
  held fixed**, a deterministic structural quantity of a linear code.

**Global fixed variables versus conditionally frozen** are kept distinct throughout:
a global fixed coordinate is a weight-one word of `C^⊥` (a coloop of `M_H`); regional
immobility is `C[R] = 0`, which does not require any coordinate to be fixed — and in
`C_s` no coordinate is fixed at all while `C_s[R] = 0` for every first-block region.

**Not located in the literature reviewed:** a characterisation of regional immobility
with the exterior fixed through **shortened codes**, **restricted parity-check ranks**,
or conditional solution sets. **Limitation:** the search covered random-CSP structure
and solution-graph connectivity; it did not cover the algebraic-coding literature on
shortened codes with this interpretation, where such a characterisation may well be
folklore.

Sources: [Frozen variables in random boolean CSPs](https://arxiv.org/pdf/1209.4829), [On the Solution-Space Geometry of Random CSPs](https://cgi.di.uoa.gr/~optas/papers/structure.pdf), [The Connectivity of Boolean Satisfiability](https://arxiv.org/pdf/cs/0609072), [From one solution of a 3-SAT formula to a solution cluster](https://arxiv.org/html/0809.4332), [Single-Variable Connectivity in Random k-SAT](https://arxiv.org/pdf/2611.05981).

## G2 — observability and controllability

**Search terms:** functional observability; target-specific identifiability; partial
state reconstruction; observable subspace decomposition.

**What the literature establishes.** **Functional observability** is exactly the
target-specific notion: a system is functionally observable if a target
`z = Fx` can be uniquely determined even when the full state cannot; *"functional
observability extends the classical notion of observability to the ability to
reconstruct a function of the state from the system's external outputs, even when the
full state itself is not observable"*. The Kalman decomposition partitions the state
space into observable/unobservable subspaces, and generalised PBH tests and subspace
sequences give necessary and sufficient conditions.

**Relation to our objects.** Our Checkpoint-A framing — a target `f`, an observation
`O`, the modulus `ω_{f,O}`, and `ω(0) = 0 ⟺ f` factors through `O` — is the
**established** target-specific identifiability framework. **No originality is claimed
for the framing.**

**Not located in the literature reviewed:** the specific three-term identity
`|R| = d_vis + d_mob + λ` as an instance of a functional-observability decomposition.
It is a coding/matroid statement, and the resemblance to the Kalman
observable/controllable split is structural rather than a formal specialisation.
**Limitation:** the search covered functional observability and sensor placement; it
did not cover the structured-systems or behavioural-systems literature in depth.

Sources: [Functional observability and target state estimation in large-scale networks (PNAS)](https://www.pnas.org/doi/10.1073/pnas.2113750119), [Functional Observability, Structural Functional Observability and Optimal Sensor Placement](https://arxiv.org/html/2307.08923), [Functional observability and subspace reconstruction in nonlinear systems](https://arxiv.org/pdf/2301.04108), [On sample-based functional observability of linear systems](https://arxiv.org/pdf/2506.23744).

## G3 — super-resolution

**Search terms:** Batenkov Demanet Goldman Yomdin; super-resolution; conditioning of
partial nonuniform Fourier matrices with clustered nodes; minimax error rate.

**What the literature establishes.** Sharp lower bounds for the smallest singular
value of a partial Fourier matrix with off-the-grid nodes, with the exponent set by
the maximum cluster size. For a cluster of `p` nodes and super-resolution factor
`SRF = (ΩΔ)^{-1}`, provided `ε ≲ SRF^{−2p+1}`, **the minimax error rate for
reconstructing the cluster nodes is of order `(1/Ω)·SRF^{2p−1}·ε`**, and for the
amplitudes of order `SRF^{2p−1}·ε`. Non-clustered nodes are recovered far more
accurately, and their condition number does not depend on `SRF` at all.

**Relation to our objects — and an important clarification.** The law
`E*_ε = ε/√κ` is a **direct application of standard optimal recovery**, and **no
originality is asserted for it**. Moreover the inverse-power scaling we derived,
`Θ(ε·g^{−(n−1)})`, has a **different exponent** from the established joint-recovery
rate `SRF^{2p−1}`:

* the super-resolution results concern **joint** recovery of all cluster nodes and
  amplitudes;
* the cluster paper's `κ` is a **single-direction** detector strength — displacement of
  one ordinate with the remaining amplitudes refitted at fixed positions.

These are **different problems**, and their exponents (`n−1` versus `2p−1` in the
error) should not be identified. The relationship between the two quantities is **not
established here**.

Sources: [Super-resolution of near-colliding point sources](https://arxiv.org/abs/1904.09186), [Conditioning of partial nonuniform Fourier matrices with clustered nodes](https://dimabatenkov.info/pdf/batenkov2018v2.pdf), [Super-resolution of positive near-colliding point sources](https://arxiv.org/html/2212.00536), [Selecting Optimal Sampling Rate for Stable Super-Resolution](https://arxiv.org/pdf/2502.06673).

## G4 — the specific priority question

**Searched for the combination:** equal-dimensional **connected** binary dual codes;
equality of **all** local-invariant tensor observables; **sharp** separation in
region-supported admissible transitions; **exact** target-specific minimax ambiguity;
restoration of identifiability by **projected solution cardinality**.

**Prior art contains the individual ingredients:**

| ingredient | status |
|---|---|
| local Fourier / local Clifford equivalence and its invariants | **classical** (G0) |
| cut rank = trellis state complexity = matroid connectivity, self-dual | **classical** (Kashyap; Forney) |
| shortening–puncturing duality | **classical** |
| frozen/backbone variables (the `\|R\| = 1` case) | **classical** (G1) |
| target-specific identifiability and the Chebyshev-centre minimax | **classical** (G2) |
| inverse-power recovery rates for clustered nodes | **classical**, different exponent (G3) |

**The complete extremal problem — the five ingredients together — was not located in
the literature reviewed.** That is a statement about the searches performed, not a
claim of non-existence.

**Limitations of this audit.** Searches were English-language web searches against the
listed terms; no systematic database query, no citation-graph traversal, and no
examination of the matroid-theory monograph literature where the extremal bound may be
folklore. Specific theorem numbers were recorded only where the source text was read
directly (Kashyap's trellis-width = matroid pathwidth; the state-complexity profile
`s_i = rank G_i + rank G_{n−i} − rank G`).

## Final attribution ledger

| item | status |
|---|---|
| local Fourier/Clifford blindness across all spectral points, placements, ranks | **established prior result** |
| cut-rank identity, matroid form, self-duality; shortening–puncturing duality | **established prior result** |
| ambiguity modulus, factorisation equivalence, Chebyshev minimax, functional observability framing | **established prior result** |
| `E*_ε = ε/√κ` and the inverse-power scaling | **direct consequence** of established optimal recovery; different exponent from the super-resolution literature |
| `I_dyn(R) = rank(H_R)`; the three-term decomposition; the recovery formula | **direct consequence** of classical coding/matroid identities |
| Theorem B1 bound, and the extremal bound with antisymmetry | **direct consequence**; not located in the literature reviewed |
| the **connected** extremal construction `C_s / D_s` with all eleven properties | **valid new application** |
| the **exact** moduli for O₁ versus O₂/O₃, and the proof that the two reduction mechanisms do not stack | **valid new application** |
| Theorem C: the price family contains all labelled cut ranks | **valid new application** of Theorem 1.1(2) |
| Theorem H: the multiplicity-sensitive TV minimax `1 − 1/k` and `(1−1/k)(1−k/M)` | **valid new application**, elementary |
| the two negative solver experiments | **refuted claims**, reported as such |
