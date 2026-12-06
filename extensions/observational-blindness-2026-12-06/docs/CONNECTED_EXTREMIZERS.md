# Checkpoint D — the connected extremiser, audited from first principles

Verification: `code/cpCD.py`, §D, 4/4 PASS, `s = 2..8` (exhaustive cut-rank and
connectedness checks for `n ≤ 12`).

## The construction

    C_s = { ( (⊕ᵢ uᵢ) 1_s , u ) : u ∈ F_2^s },
    D_s = { ( v , (⊕ᵢ vᵢ) 1_s ) : v ∈ F_2^s },     n = 2s.

Systematic forms, verified: `G_{C_s} = [ J | I_s ]` with `J` the all-ones `s × s`
matrix, and `H_{C_s} = [ I_s | J ]`, since `G Hᵀ = J + J = 0` over `F_2`.

## The eleven properties, all verified

| | property |
|---|---|
| 1 | `D_s = C_s^⊥` — from `⟨(1_s\|e_j), (e_k\|1_s)⟩ = 1 + 1 = 0` and equal dimension |
| 2 | both of dimension `s` |
| 3 | both with `2^s` codewords |
| 4 | every coordinate has **uniform** marginal |
| 5 | primal and dual minimum distance both exactly **2** |
| 6 | no fixed and no completely free coordinate |
| 7 | block exchange is a Hamming isometry |
| 8 | the indicator tensors are locally Fourier equivalent |
| 9 | all compatible spectral prices coincide at every labelled placement |
| 10 | every labelled flattening rank agrees (exhaustive over all `2^n − 2` bipartitions) |
| 11 | **both binary matroids are connected** |

## The shortest connectedness proof

`C_s` has systematic generator `G = [J | I_s]`, hence parity check `H = [I_s | J]`.
For a binary matroid represented as `M[I | A]`, the **fundamental bipartite graph** has
one vertex per identity column, one per non-identity column, and an edge `(i,j)`
exactly when `A_{ij} = 1`; the matroid is connected iff that graph is connected. Here
`A = J`, so the graph is the **complete bipartite graph `K_{s,s}`**, connected for
every `s ≥ 1`. Self-duality of the connectivity function transfers the conclusion to
`D_s`. ∎

**One line, no case analysis** — verified independently as a graph computation for
`s = 2..8`, separately from the `λ_M` census.

## The mobility separation

For `R` consisting of `r` coordinates of the first block:

* **`C_s`**: a codeword `((⊕u)1_s, u)` supported in block 1 forces `u = 0`, hence the
  first block is `0`. So `C_s[R] = 0`, `d_mob = 0`, **`I_dyn = r`**.
* **`D_s`**: a codeword `(v, (⊕v)1_s)` supported in block 1 forces `⊕v = 0` with
  `supp(v) ⊆ R`, so `D_s[R]` is the even-weight code on `R`, of dimension `r − 1`.
  Thus `d_mob = r − 1`, **`I_dyn = 1`**.

Admissible increment counts: `1` and `2^{r−1}` — a factor **`2^{r−1}`**. Verified on
35 `(s, r)` pairs.

Sharpness holds at every region size; for `|R| > s` use the complement and relabel,
which is legitimate because the gap is antisymmetric under `R ↔ Rᶜ` (Theorem B1).

## Three notions kept apart

| notion | status for `C_s`, `D_s` |
|---|---|
| **matroid connectedness** | **holds** for both (`K_{s,s}`) |
| **irreducibility under a mechanism** | mechanism-dependent; for `R`-supported uniform increments on `C_s` the admissible set is `{0}`, so the walk is trivial |
| **single-bit solution-graph connectivity** | **fails for both**: `d = 2`, so no nontrivial single-bit constraint-preserving move exists and the graph is totally disconnected |

**Matroid connectedness does not change the last fact and must not be read as
implying it.**
