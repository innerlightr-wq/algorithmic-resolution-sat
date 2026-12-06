# Checkpoint F — complementary information and the marginal-visibility audit

Verification: `code/cpEFH.py`, §F, 5/5 PASS.

## The recovery formula

    **I_dyn^C(R)  =  |R|  −  log₂|π_R C|  +  λ_C(R)**

verified exactly on 1680 (code, region) pairs, `2 ≤ n ≤ 8`. The three terms are:

| term | meaning |
|---|---|
| `\|R\|` | available coordinate freedom inside the region |
| `log₂\|π_R C\|` | projected freedom — what the region's patterns actually realise |
| `λ_C(R)` | coupling across the region boundary |

**Sufficiency.** If the complete price family is known (so `λ` is known by
Checkpoint C), the **projected solution cardinality** restores confinement exactly.

**Necessity, in a precise sense only.** Conditional on `|R|` and `λ_C(R)`, the map
`dim π_R C ↔ I_dyn(R)` is a bijection — an affine involution of slope `−1`. So
projected dimension and confinement determine each other. **This does not say the
projected cardinality is the uniquely possible complementary observable**: any
observable determining `dim π_R C` given `|R|` and `λ` would serve equally well, and
no uniqueness is claimed.

## Result E (added at release) — the complementary-projection identity

> **Theorem E'.** For every binary linear code `C` of length `n` and every `R ⊆ [n]`,
>
>     I_dyn^C(R)  =  |R| − dim C + log₂|π_{Rᶜ} C|.

*Proof.* The restriction of `π_{Rᶜ}` to `C` has kernel
`{c ∈ C : supp(c) ⊆ R} = C[R]`, so rank–nullity gives
`dim π_{Rᶜ} C = dim C − dim C[R]`. Substituting into `I_dyn^C(R) = |R| − dim C[R]`
finishes. ∎

Verified on **51 000** (code, region) pairs over **every** subset of coordinates,
`2 ≤ n ≤ 9`, and checked for consistency with the λ-version on 19 760 further pairs.

**Significance, and a scope correction.** The right-hand side involves only the code
dimension and the cardinality of the projection onto the **complement** of the
region — no cut rank, no tensor price, no boundary-coupling term. So complementary
projected cardinality together with known code dimension **suffices** to recover
confinement, and **tensor geometry is not necessary for recovery.** The manuscript
states this explicitly and does not imply otherwise. On the extremal pair the two
codes differ in `dim π_{Rᶜ}` by exactly `r − 1`, so the complementary scalar carries
precisely the missing information.

## F2 — the marginal-visibility audit, with conventions fixed

**Convention.** `M_G` is the matroid of the columns of a **generator** matrix of `C`;
`M_H` that of a **parity-check** matrix. They are dual, `M_H = M_G*`, and

    r_{M_G}(R) = dim π_R C,        r_{M_H}(R) = rank(H_R) = I_dyn(R),
    d_mob(R)  = |R| − r_{M_H}(R)   (nullity in M_H),
    d_vis(R)  = |R| − r_{M_G}(R)   (nullity in M_G).

**Loops and coloops, accounted for.** A **fixed** coordinate is a weight-one word of
`C^⊥`, i.e. a **loop of `M_G`** (zero column of `G`) and a **coloop of `M_H`**. A
**completely free** coordinate is a weight-one word of `C`, i.e. a loop of `M_H` and a
coloop of `M_G`.

**The binary visibility profile.** The marginal of `T_C` on `R` is
`|C[Rᶜ]| · T_{π_R C}` — a nonzero scalar times the indicator tensor of the projected
code. Its price vanishes iff `π_R C` is a coordinate subspace iff `C^⊥[R]` is spanned
by weight-one vectors. **With no fixed coordinate** `C^⊥` has no weight-one word at
all, so this is `d_vis(R) = 0`, i.e. `R` **independent in `M_G`**. Verified on 7914
(code, region) pairs.

**With a fixed coordinate the equivalence fails**, because the rank-one tensor factor
it contributes is invisible to the price — exactly the accounting the brief requires.

### The correction to my earlier phrasing

I previously wrote that the profile "carries nothing beyond matroid structure". That
**understates it and could mislead**. Over `F_2` a **labelled** binary matroid
**determines** its code: the circuits of `M_H` are the minimal supports of `C`, every
codeword is a disjoint union of circuits, so `C` is the cycle space of `M_H`. Hence
the binary profile determines `M_G`, hence `M_H`, hence **`C` itself** — it is a
**complete** invariant on the no-fixed-coordinate class, not a lossy one.

A fortiori the exact **numerical** marginal-price profile determines `C` as well, so
the brief's question "does the numerical profile contain more than matroid structure"
is **vacuous**: matroid structure is already everything. No claim of lossiness is made
or needed.

Verified: the full matroid rank function of `M_H`, taken over **every** subset
including the ground set, determines the code uniquely — 3287 subspaces of every
dimension, `2 ≤ n ≤ 6`, enumerated once each by canonical RREF (counts match the
Galois numbers 5, 16, 67, 374, 2825).

## F1 — the information requirement

The brief's caution is respected: **no logarithmic bound is inferred from interval
width alone.** What the census supports is the *range* `min(|R|,n−|R|) − 1`; the
number of **distinct attainable** values within an O₂/O₃ fibre is a separate question
that this audit does **not** resolve, and no average-case conditional-information
figure is reported, because that would require an explicitly specified prior which we
do not have. Worst-case additional description length is therefore reported only as
`≥ 1` bit whenever the fibre carries two or more values, and no sharper claim is made.
