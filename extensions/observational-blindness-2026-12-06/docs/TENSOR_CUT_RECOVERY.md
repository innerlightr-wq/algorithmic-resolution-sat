# Checkpoint C — the price family recovers every labelled cut rank

Verification: `code/cpCD.py`, §C, 3/3 PASS.

## Theorem C

> Place every coordinate of `R` at a site `a` and every coordinate of `Rᶜ` at a site
> `b` with `‖a − b‖ = 1`. Then
>
>     H(T_C ; z_{R|Rᶜ})  =  log₂ rank( T_C^{R|Rᶜ} ).

### Proof, from the external source's own definitions

**(i) Grouping is permitted.** Theorem 1.1(2) states verbatim: *"In evaluating `F_S`,
**group the indices at each site** and adjoin a one-dimensional factor at each unused
site."* So coincident placements are allowed and the grouping **is** the flattening.
Immediately after eq. (2.2) the paper also states outright that *"Sites at distance
zero may therefore be identified."*

**(ii)** After grouping, the placed tensor is a **two-party** tensor, i.e. a matrix.

**(iii)** Over any field, invertible row and column operations carry a rank-`k` matrix
to the `k × k` identity padded with zeros, **and back**. Both directions are local
invertible maps, so the matrix and `Δ_{a,b}(k)` are **mutually** locally restrictable,
and monotonicity of any spectral point in both directions forces equality of the
price. Verified on 3000 random rational matrices.

**(iv)** Theorem 1.1(1) gives `H(Δ_S(q)) = W(S) log₂ q`. For `S = {a,b}` the mean
width of a segment is its length, so `W(S) = ‖a − b‖ = 1` and the price is
`log₂ k`. ∎

### If coincident placements were disallowed

The transport estimate (2.2), `|H(T;x) − H(T;y)| ≤ Σᵢ d(xᵢ,yᵢ) log₂ qᵢ`, recovers the
value in the limit: place the `R`-coordinates within `δ` of `a` and the
`Rᶜ`-coordinates within `δ` of `b`; for binary indices the discrepancy is at most
`2nδ → 0`.

## C1 — consequence for the main theorem

**The separately supplied bipartition ranks in O₁ are redundant given O₀.** The sharp
ambiguity theorem can therefore be stated against

* the **complete Euclidean tensor-price family**,
* code **dimension as a class condition** (necessary: see below),
* **labelled coordinate marginals** where specified,

with no auxiliary rank observable. That makes the limitation one of the price
**family** itself, not of a single fixed-placement scalar price.

**Dimension is genuinely needed as a class condition.** A nonzero tensor with all
indices at one site has price zero, so O₀ alone does not determine `dim C`. This is
not a technicality: it surfaced as a concrete bug in one of my own injectivity tests
(`CORRECTION_LEDGER.md`, item 3), where omitting the ground set from a rank-function
key produced a spurious collision between the zero code and the repetition code at
`n = 2`.

## What this is, and is not

It is a **scope statement about the price family**: the family *does* contain the cut
ranks; what it cannot contain is the dual-sensitive part `(d_vis, d_mob)`. **It is not
a flaw in the external theorem**, and none is claimed or implied.

The census of Checkpoint B is unchanged by this result, because its O₁ key already
used exactly the cut-rank profile as the price-family proxy.
