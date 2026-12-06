# Claim–evidence map

> **v0.4.1 status.** The table below is the v0.4.0 map and remains accurate for the
> 32 assertions it covers; those four logs are byte-identical in v0.4.1. The suite is
> now **43 assertions, 43 PASS, 0 FAIL**, byte-identical across two runs. The 11
> additional assertions, which cover every statement proved for the first time in
> manuscript version 1.1, are mapped in the addendum at the end of this file.

Original v0.4.0 runs `20261206-164637` / `20261206-164726`: **32 assertions, 32 PASS,
0 FAIL**, byte-identical.

| claim | evidence | mathematical status |
|---|---|---|
| the previous observer used **unlabelled** marginals; its extremiser is inadmissible under O₂ | `cpAB` B0/B0b, explicit witness | correction confirmed |
| `I_dyn^C − I_dyn^D = dim π_R D − dim π_R C` and the bound `min(\|R\|,n−\|R\|) − λ` for arbitrary equal-dimension equal-cut-rank pairs | `cpAB` B1, 132 000+ cases | direct consequence |
| `ω_{O₁}(0) = min(\|R\|,n−\|R\|)` | `cpAB` B5, exhaustive over every half-dimensional code, `n = 4, 6` | valid new application |
| `ω_{O₂}(0) = ω_{O₃}(0) = min(\|R\|,n−\|R\|) − 1`, **no connectedness needed** | `cpAB` B5/B2 | valid new application |
| the two reduction mechanisms **do not stack** | `cpAB` B4, `ω_ALL = ω_CONN` at every `(n,r)` under O₂/O₃ | correction to earlier claim |
| grouped placement gives `H = log₂ rank`, so the price family contains all labelled cut ranks | `cpCD` C, from Thm 1.1(1)+(2) and eq. (2.2); mutual restrictability on 3000 matrices | valid new application |
| the eleven properties of `C_s / D_s`, including **both matroids connected** | `cpCD` D, `s = 2..8`, exhaustive for `n ≤ 12` | valid new application |
| the one-line connectedness proof via `K_{s,s}` | `cpCD` D(connectedness), graph computation `s = 2..8` | valid new application |
| `I_dyn^{C_s}(R) = r`, `I_dyn^{D_s}(R) = 1`, counts `1` and `2^{r−1}` | `cpCD` D(mobility), 35 pairs | valid new application |
| `E* = ω/2`; `E*_Z = ⌈ω/2⌉` | `cpEFH` E, brute force `w = 0..11` | established prior result (Chebyshev centre) |
| geometric-mean multiplicative minimax, factor `√(b/a)`; forced `2^{(r−1)/2}` | `cpEFH` E1/E1b, 4000 intervals | direct consequence |
| `I_dyn(R) = \|R\| − log₂\|π_R C\| + λ(R)` | `cpEFH` F, 1680 pairs | direct consequence |
| the binary profile = independent sets of `M_G`; and the matroid determines the code | `cpEFH` F2/F2b, 7914 pairs; 3287 subspaces | valid new application |
| `inf_q sup_m d_TV = 1 − 1/k` and `(1−1/k)(1−k/M)` | `cpEFH` H, exact rationals, 36 `(k,M)` pairs | valid new application, elementary |
| `I_dyn(R) = \|R\| − dim C + log₂\|π_{Rᶜ} C\|`, needing **no** tensor information | `cpResultE` E', 51 000 pairs over every subset | direct consequence (rank–nullity) |
| six Lean theorems, 0 `sorry`, `[propext, Quot.sound]` | `lean/Ambiguity.lean` | infrastructure, arithmetic cores only |
| two solver experiments failed held out | earlier campaigns, pre-registered | **refuted claims**, reported as such |

## The twelve final questions

**1. Was the labelled-marginal correction valid?** **Yes.** The previous observer used
the unlabelled multiset; the full-class extremiser is the coordinate-subspace pair,
which is O₁-equivalent (identically vanishing cut ranks, equal dimension and
cardinality, equal distance distribution and covering radius) but has labelled
marginals `(4,4,4,0,0,0)` versus `(0,0,0,4,4,4)`.

**2. The exact ambiguity modulus for each observer?** On half-dimensional codes:
`ω_{O₁}(0) = min(|R|, n−|R|)`; `ω_{O₂}(0) = ω_{O₃}(0) = min(|R|, n−|R|) − 1`.
Exhaustive over every code at `n = 4, 6`, with the three keys computed separately.

**3. Can the complete price family recover every labelled cut rank?** **Yes.** Grouping
`R` at one site and `Rᶜ` at another at unit distance makes the tensor a matrix; a
rank-`k` matrix is mutually locally restrictable with `Δ₂(k)`; and
`H(Δ_{a,b}(k)) = log₂ k`. If coincident placements were barred, eq. (2.2) recovers it
in the limit.

**4. Does that make the standalone cut-rank observable redundant?** **Yes**, given O₀.
The theorem can be stated against the price family plus dimension as a class condition
plus labelled marginals. Dimension is genuinely needed: O₀ alone does not give it.

**5. Is the connected-code construction extremal?** **Yes**, at every region size,
attaining `min(|R|, n−|R|) − 1` with `λ_M(R) = 1` and both matroids connected — so
connectedness costs nothing in sharpness.

**6. The sharp additive and multiplicative estimation limits?** Additive
`(min(|R|,n−|R|) − 1)/2`, or `⌈·/2⌉` for integer estimators. Multiplicative, for the
admissible-increment count, at least `2^{(r−1)/2}`.

**7. What complementary information restores identifiability?** The **projected
solution cardinality**, via `I_dyn(R) = |R| − log₂|π_R C| + λ(R)`; and, by rank–nullity
and using **no tensor information at all**,
`I_dyn(R) = |R| − dim C + log₂|π_{Rᶜ} C|`. So tensor geometry is **not** necessary for
recovery. Neither observable is claimed unique.

**8. What is classical and what is a contribution?** Classical: local Fourier/Clifford
equivalence and its invariants; cut rank = trellis state complexity = matroid
connectivity with self-duality; shortening–puncturing duality; the ambiguity modulus,
Chebyshev minimax and functional-observability framing; inverse-power recovery rates.
Contributions: the **connected** extremal construction; the **exact** moduli per
observer and the non-composition of the two reduction mechanisms; Theorem C; the
multiplicity TV minimax.

**9. Did the audit uncover the exact extremal theorem elsewhere?** **Not located in
the literature reviewed**, with limitations stated in `PRIOR_ART_FINAL.md` §G4. Every
individual ingredient **was** located and is attributed.

**10. Are the negative solver experiments appropriately explained and scoped?**
**Yes.** Both are reported as failures with their exact numbers; no retrospective
feature selection was performed. Theorem H supplies a partial explanation — no
observable of the solution set can be a complete predictor when the transition law
depends on the representation — and is scoped to a multiplicity-sensitive rule only.

**11. Is the narrow SAT manuscript ready?** **Yes** — `manuscript/main.pdf`, 5 pages,
compiled clean, with the local-Clifford provenance in the abstract, the classical
ingredients named, and the negative experiments stated.

**12. Is the candidate v0.4.0 release justified?** **Yes, as a reproducible
methods-and-limits release.** See `RELEASE_DECISION.md`.

## Addendum — v0.4.1 (`code/cpRev.py`, 11 assertions)

Manuscript numbering is that of version 1.1.

| claim | evidence | mathematical status |
|---|---|---|
| Prop 4.2 cut-rank identity, against the **actual** flattening rank over `Q`; and the decomposition `\|R\| = d_vis + d_mob + λ` with `I_dyn = d_vis + λ` | `cpRev` R0 — 12 264 (code, region) pairs over every subspace of `F_2^n`, `n ≤ 5` | **proved** in the text; classical identity, finite check only |
| Lemma 7.3, the range of `f_R` on `C_{2s,s}` | `cpRev` R1 — every code of `C_{2s,s}` for `s ≤ 3`; R2 — the four coordinate-subspace witnesses, `2 ≤ s ≤ 6` | **proved** in the text |
| Thm 7.4, `O_1` attainment: the witnesses are product tensors (all labelled cut ranks 0), equal `dim` and cardinality, differing labelled marginals | `cpRev` R3 — `2 ≤ s ≤ 5`, exhaustive over all labelled bipartitions | **proved** in the text |
| Cor 7.2, antisymmetry under complementation, with the `min − λ` bound | `cpRev` R4 — 616 128 triples; `n = 4,5` exhaustive over code pairs, `n = 6` a seeded sample | **proved** in the text |
| Thm 6.2(vii), `H^{⊗n} T_{C_s} = 2^s T_{D_s}` | `cpRev` R5 — coefficientwise over `Q`, every one of the `2^n` coefficients, `s = 2,3,4` | **proved** in the text; classical |
| Lemma 9.4, `μ_R(T_C) = \|C[Rᶜ]\| · T_{π_R C}` | `cpRev` R6 — 12 726 (code, region) pairs over every subspace, `n ≤ 5` | **proved** in the text |
| Lemma 9.5, `C⊥` is spanned by the circuit indicators of `M_G`, and `(C⊥)⊥ = C` | `cpRev` R7 — all 462 subspaces, `n ≤ 5` | **proved** in the text; classical (unique `F_2` representability) |
| Prop 9.6, marginal prices at `R` all vanish ⟺ `R` independent in `M_G`, for codes with no fixed coordinate | `cpRev` R8 — 438 pairs over the 34 fixed-coordinate-free codes, `n ≤ 4`, with the vanishing condition read off **actual** flattening ranks over `Q` | **proved** in the text |
| Prop 9.6, necessity of the no-fixed-coordinate hypothesis | `cpRev` R8b — the `n = 1` counterexample `{0}` vs `F_2` | **proved** in the text |
| Thm 10.1(a), `(1−1/k)(1−k/M)` with uniform `q` optimal and the vertex structure of `K_M` | `cpRev` R9 — 32 `(k,M)` cases, exact rationals | **proved** in the text |

Nothing in the addendum is a proof of a general statement; each row is a finite exact
confirmation of a statement proved analytically in the manuscript.
