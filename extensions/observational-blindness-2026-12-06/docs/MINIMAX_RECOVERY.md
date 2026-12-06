# Checkpoint E — sharp minimax estimation limits

Verification: `code/cpEFH.py`, §E and §E1, 5/5 PASS.

## Additive limits

For unrestricted real estimators seeing `O(C)` exactly, the best constant on each
fibre is the Chebyshev centre, so

    E*  =  (1/2) ω_{f_R,O}(0),

and with the validated observer O₂ (or O₃) on half-dimensional codes

    **E*  =  ( min(|R|, n−|R|) − 1 ) / 2.**

For **integer-valued** estimators — and `I_dyn` is an integer — a fibre of width `w`
forces `⌈w/2⌉`, verified by brute force for `w = 0..11`:

    **E*_Z  =  ⌈ ω_{f_R,O}(0) / 2 ⌉.**

**Assumptions, stated.** The estimator sees `O(C)` exactly and is otherwise
unrestricted — no measurability, continuity or computability constraint. The target is
bounded on each fibre, which holds since `0 ≤ I_dyn ≤ |R|`.

At `n = 10`, `r = 5`: the unavoidable additive error is **2.0 bits** of confinement,
or **2** for an integer estimator.

## E1 — consequences for predictive capacity

Under the stated mechanism (uniform proposals over all increments supported in `R`,
including zero, conditioned on admissibility):

    K_C(R)              = 2^{|R| − I_dyn^C(R)}      admissible increment count
    H_transition^C(R)   = |R| − I_dyn^C(R)          conditional transition entropy
    A_Bayes^C(R)        = 2^{I_dyn^C(R) − |R|}      Bayes-optimal next-step accuracy

**Affine quantities.** `H_transition` and `log₂ K` differ from `−I_dyn` by a constant
on a fixed region, so their ambiguity modulus is the **same** `min(|R|,n−|R|) − 1` and
their minimax errors are the same `(min − 1)/2`.

**Multiplicative quantities.** For a positive target with values in `[a,b]` on a
fibre,

    inf_{q>0} max( q/a , b/q )  =  √(b/a),   attained at q = √(ab),

verified on 4000 random intervals against a 401-point grid. Applied to the extremal
construction, where the counts are `1` and `2^{r−1}`:

> **Any estimator of the admissible-increment count is wrong by a multiplicative
> factor of at least `2^{(r−1)/2}` on one of the two indistinguishable systems.**

| s | r | K(C_s) | K(D_s) | ratio | forced factor `2^{(r−1)/2}` |
|---|---|---|---|---|---|
| 8 | 3 | 1 | 4 | 4 | 2.0000 |
| 8 | 5 | 1 | 16 | 16 | 4.0000 |
| 8 | 7 | 1 | 64 | 64 | 8.0000 |

## Scope

Every statement here is **conditional on the specified transition model**. None of it
is an impossibility theorem for arbitrary SAT-solver trajectories, and no such claim
is made.
