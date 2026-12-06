# Checkpoint H — the representation-dependent obstruction

Verification: `code/cpEFH.py`, §H, 3/3 PASS, exact rational arithmetic.

## Setting

`F = x₁ ∧ … ∧ x_k` evaluated at the all-zero assignment: every unit clause is
violated. A transition rule that selects uniformly among violated clause
**occurrences**, with clause `i` appearing `mᵢ ≥ 1` times, induces

    P_m(i) = mᵢ / Σ_j m_j .

Logically equivalent formulas (duplicated clauses) give the identical solution set,
hence the identical indicator tensor and the identical price at every placement.

## Theorem H

> `inf_q sup_m d_TV(q, P_m) = 1 − 1/k`, the supremum over all `m` with `mᵢ ≥ 1`.

*Proof.* As `m` ranges over positive integer vectors, `P_m` is dense in the simplex,
and `sup` of `d_TV(q, ·)` over the simplex is attained at a vertex, where
`d_TV(q, δᵢ) = 1 − qᵢ`. So the supremum is `1 − minᵢ qᵢ`, minimised by uniform `q` at
`1 − 1/k`. ∎

Verified for `k = 2..6`: `1/2, 2/3, 3/4, 4/5, 5/6`.

## Fixed total multiplicity

> For `Σ mᵢ = M` with `mᵢ ≥ 1`,
> `inf_q sup d_TV(q, P_m) = (1 − 1/k)(1 − k/M)`.

The extreme points are the permutations of `(M−k+1, 1, …, 1)`; with uniform `q`,
`d_TV = (k−1)(M−k)/(kM)`, and uniform `q` is minimax by symmetry over those `k`
extreme points. Verified exactly on 36 `(k, M)` pairs, `k = 2..5`, `M = k..k+8`.

| k | M | sup d_TV at uniform q | (1−1/k)(1−k/M) |
|---|---|---|---|
| 3 | 3 | 0 | 0 |
| 3 | 6 | 1/3 | 1/3 |
| 3 | 9 | 4/9 | 4/9 |
| 3 | 11 | 16/33 | 16/33 |

## Scope — stated as narrowly as the brief demands

This concerns a **multiplicity-sensitive** rule: selection uniform over violated
clause **occurrences**. It does **not** apply to a deduplicating solver, to CDCL, or
to an arbitrary WalkSAT implementation, and **no such extension is claimed**.

## The two obstructions are different mechanisms

| | mechanism | where the ambiguity lives |
|---|---|---|
| **tensor invariance** | conceals local mobility **even when the proposal model is fully specified** | in the **constraint object** |
| **logical equivalence** | conceals algorithmic behaviour because the **representation** enters the transition law | in the **algorithm's input** |

They are complementary and must not be conflated. The second is also the honest
partial explanation for the two negative solver experiments: no observable of the
solution set can be a complete predictor when the transition law depends on the
representation.

## Inclusion decision

**Include in the manuscript as an optional theorem (Theorem E), clearly scoped.** It
is a distinct and rigorously bounded limitation, it is proved exactly, and it supplies
the explanatory bridge to the negative experiments. It must carry its scope paragraph
verbatim. No duplicate-free or fixed-width strengthening was located in the earlier
campaign, so none is claimed.
