# Checkpoint B — the sharp ambiguity theorem, resolved

Verification: `code/cpAB.py`, 8/8 PASS. Machine-readable census: `data/census.json`.

## B1 — the general upper bound (no duality, no connectedness)

> **Theorem B1.** If `C, D` have the same dimension and `λ_C(R) = λ_D(R) = λ` then
>
>     I_dyn^C(R) − I_dyn^D(R) = dim π_R D − dim π_R C,
>     |I_dyn^C(R) − I_dyn^D(R)| ≤ min(|R|, n−|R|) − λ(R).

Immediate from `I_dyn(R) = |R| − dim π_R C + λ(R)` together with
`0 ≤ dim π_R C ≤ |R|`, and for the complement from `dim π_S C = |S| − d_vis(S)` and
`ker(π_{Rᶜ}|_C) = C[R]`, which make `d_vis − d_mob` **antisymmetric** under
`R ↔ Rᶜ` while `λ` is symmetric.

Verified on **132 000+** (code-pair, region) cases at `n = 4, 6, 8` with matching cut
rank. It needs only equal dimension and equal cut rank at `R` — both supplied by O₁.

## B5 — the exhaustive census, with separate observer keys

Over **every** binary linear code of length `n` and dimension `n/2`:

| n | observer | #codes | #connected | r | ω(0) full class | ω(0) connected class |
|---|---|---|---|---|---|---|
| 6 | O₁ | 1395 | 320 | 1 | **1** | 0 |
| 6 | O₁ | 1395 | 320 | 2 | **2** | 1 |
| 6 | O₁ | 1395 | 320 | 3 | **3** | 2 |
| 6 | O₂ | 1395 | 320 | 1 | **0** | 0 |
| 6 | O₂ | 1395 | 320 | 2 | **1** | 1 |
| 6 | O₂ | 1395 | 320 | 3 | **2** | 2 |
| 6 | O₃ | 1395 | 320 | 3 | **2** | 2 |

(The full table, including `n = 4` and all regions, is in the log and in
`data/census.json`.)

> **Theorem B (sharp ambiguity).** On half-dimensional binary linear codes, for every
> nonempty proper `R`:
>
>     ω_{f_R,O₁}(0) = min(|R|, n−|R|)
>     ω_{f_R,O₂}(0) = ω_{f_R,O₃}(0) = min(|R|, n−|R|) − 1

## B2 — the labelled-marginal correction is **valid**

Adding labelled marginals reduces the full-class modulus by exactly one, **with no
connectedness hypothesis**. The proposed boxed theorem of the brief is confirmed.

## B3 — the weaker observer, and its witnesses

`ω_{f_R,O₁}(0) = min(|R|, n−|R|)`, attained by the **coordinate-subspace codes** (one
block completely fixed, the other completely free). These witnesses **do** agree in
intrinsic Hamming geometry — identical distance distributions and covering radius,
both being isometric copies of the cube `F_2^s` — while failing labelled-marginal
equivalence. Every O₁ extremiser found in the census has `λ_M(R) = 0`, i.e. a
disconnected matroid, and complementary fixed/free marginal structure.

## B4 — connectedness does **not** stack with labelled marginals

Under O₂ and O₃ the full-class and connected-class moduli are **equal at every
`(n, r)`**. So:

* relative to an observer **without** labelled marginals, connectedness is worth
  exactly one bit;
* relative to O₂ or O₃ it is worth **nothing further**, because the stronger observer
  already imposes the reduction.

**This corrects the previous campaign's unqualified statement** that "connectedness is
worth one bit". The two mechanisms do not compose.

## Smallest extremising witnesses

| observer | n | r | I_dyn values | dim π_R | λ(R) | labelled marginals |
|---|---|---|---|---|---|---|
| O₁ | 6 | 3 | 0 and 3 | 3 and 0 | 0 and 0 | `(4,4,4,0,0,0)` / `(0,0,0,4,4,4)` |
| O₂ | 6 | 2 | 1 and 2 | 2 and 1 | 1 and 1 | both uniform |

The O₂ extremiser has `λ = 1` on both sides — i.e. it is **connected**, consistent
with B4.
