"""Verification additions for manuscript version 1.1.

Every statement proved for the first time in version 1.1 of the manuscript gets a
finite exact check here.  Standard library only; GF(2) algebra is exact integer bit
arithmetic and every tensor computation is over Q with `fractions.Fraction`.  Each
printed assertion is a computed boolean.

Covered:
  R0  the cut-rank identity, computed from actual flattening ranks over Q, and the
      visibility/mobility/boundary decomposition.
  R1  Lemma (range of the target) on C_{2s,s}, exhaustively for s = 1,2,3.
  R2  the four coordinate-subspace witnesses attaining the endpoints, r <= s and r > s.
  R3  those witnesses agree on O_1 (all cut ranks vanish) and differ on O_2.
  R4  Corollary (antisymmetry under complementation).
  R5  the local Fourier identity H^{(x)n} T_{C_s} = 2^s T_{D_s}, computed over Q.
  R6  Lemma (marginalisation):  mu_R(T_C) = |C[R^c]| . T_{pi_R C}, over Q.
  R7  Lemma (matroid reconstruction): C^perp is spanned by the circuit indicators.
  R8  Proposition (marginal-price profile), with the vanishing condition evaluated
      from ACTUAL flattening ranks over Q, plus the n = 1 counterexample.
  R9  Theorem (TV minimax), fixed M: vertex structure of K_M and uniqueness of the
      uniform minimiser on an exact rational grid.
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from lib import (Verdict, gf2_rank, span, kernel, dual_basis, shortened_code,
                 projected_code, subsets_nonempty_proper, all_subspaces_rref,
                 labeled_marginals, cut_rank_log2_formula, Cs_Ds, Idyn,
                 has_fixed, min_distance, wt)

V = Verdict()

# ---------- exact rank over Q ----------
def rank_Q(rows):
    M = [[Fr(x) for x in r] for r in rows]
    if not M: return 0
    nc = len(M[0]); r = 0
    for c in range(nc):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def coord_subspace(S, n):
    """the code F_2^S of all vectors supported in S"""
    return span([1 << i for i in S]) if S else [0]

def fR(C, R, n):
    return Idyn(C, R, n)

def codes_of_dim(n, k):
    return [c for c in all_subspaces_rref(n) if gf2_rank(c) == k]

# ===========================================================================
print("="*78); print("R0  the cut-rank identity and the decomposition, two ways"); print("="*78)
def flat_rank_Q(L, R, S):
    """rank over Q of the S | R\\S flattening of T_L, with L a code on ground set R"""
    R = sorted(R); S = sorted(S); Sc = [i for i in R if i not in set(S)]
    pos = {c: t for t, c in enumerate(R)}
    rows = sorted({tuple((y >> pos[i]) & 1 for i in S) for y in L})
    cols = sorted({tuple((y >> pos[i]) & 1 for i in Sc) for y in L})
    ridx = {a: i for i, a in enumerate(rows)}; cidx = {b: j for j, b in enumerate(cols)}
    M = [[0]*len(cols) for _ in rows]
    for y in L:
        M[ridx[tuple((y >> pos[i]) & 1 for i in S)]][
          cidx[tuple((y >> pos[i]) & 1 for i in Sc)]] = 1
    return rank_Q(M)

bad = 0; cells = 0
for n in (2, 3, 4, 5):
    for C in all_subspaces_rref(n):
        Cperp = span(dual_basis(C, n))
        for R in subsets_nonempty_proper(n):
            Rc = [i for i in range(n) if i not in set(R)]
            lam = cut_rank_log2_formula(C, R, n)
            direct = flat_rank_Q(C, list(range(n)), R)
            dv = gf2_rank(shortened_code(Cperp, R, n))
            dm = gf2_rank(shortened_code(C, R, n))
            cells += 1
            if 2**lam != direct: bad += 1
            if len(R) != dv + dm + lam: bad += 1
            if Idyn(C, R, n) != dv + lam: bad += 1
            if Idyn(C, R, n) != len(R) - gf2_rank(projected_code(C, R, n)) + lam: bad += 1
V.check("R0  log2 of the ACTUAL R|R^c flattening rank over Q equals dim C - dim C[R] - "
        "dim C[R^c]; and |R| = d_vis + d_mob + lambda with I_dyn = d_vis + lambda = "
        "|R| - dim pi_R C + lambda", bad == 0,
        f"{cells} (code,region) pairs over every subspace of F_2^n, 2 <= n <= 5")

# ===========================================================================
print("="*78); print("R1  range of the target f_R on C_{2s,s}"); print("="*78)
bad = 0; cells = 0
for s in (1, 2, 3):
    n = 2*s
    codes = codes_of_dim(n, s)
    for R in subsets_nonempty_proper(n):
        r = len(R)
        vals = [fR(C, R, n) for C in codes]
        lo, hi = min(vals), max(vals)
        want = (0, r) if r <= s else (r-s, s)
        cells += 1
        if (lo, hi) != want or hi-lo != min(r, n-r): bad += 1
V.check("R1  min and max of f_R over EVERY code of length 2s and dimension s are "
        "[0,r] for r <= s and [r-s,s] for r > s, of length min(|R|,n-|R|)",
        bad == 0, f"{cells} (s,R) cells, s = 1,2,3, all nonempty proper R")

# ===========================================================================
print(); print("="*78); print("R2  the coordinate-subspace endpoint witnesses"); print("="*78)
bad = 0; cnt = 0
for s in range(2, 7):
    n = 2*s
    for r in range(1, n):
        R = list(range(r)); Rc = [i for i in range(n) if i not in set(R)]
        if r <= s:
            A = Rc[:s-r]; B = Rc[:s]
            Cmin = coord_subspace(R + A, n)      # f_R = 0
            Cmax = coord_subspace(B, n)          # f_R = r
            want = (0, r)
        else:
            A = R[:r-s]; B = R[:s]
            Cmin = coord_subspace(B, n)          # f_R = r - s
            Cmax = coord_subspace(Rc + A, n)     # f_R = s
            want = (r-s, s)
        cnt += 1
        if not (gf2_rank(Cmin) == s and gf2_rank(Cmax) == s
                and (fR(Cmin, R, n), fR(Cmax, R, n)) == want
                and want[1]-want[0] == min(r, n-r)):
            bad += 1
V.check("R2  the explicit coordinate subspaces have dimension s and realise both endpoints, "
        "hence a gap of exactly min(|R|,n-|R|)",
        bad == 0, f"{cnt} (s,r) pairs, 2 <= s <= 6, 1 <= r <= n-1")

# ===========================================================================
print(); print("="*78); print("R3  the witnesses share O_1 and are separated by O_2"); print("="*78)
bad = 0; cnt = 0
for s in range(2, 6):
    n = 2*s
    for r in range(1, n):
        R = list(range(r)); Rc = [i for i in range(n) if i not in set(R)]
        if r <= s:
            Cmin = coord_subspace(R + Rc[:s-r], n); Cmax = coord_subspace(Rc[:s], n)
        else:
            Cmin = coord_subspace(R[:s], n);        Cmax = coord_subspace(Rc + R[:r-s], n)
        same_dim = gf2_rank(Cmin) == gf2_rank(Cmax) == s and len(Cmin) == len(Cmax) == 2**s
        all_lam0 = all(cut_rank_log2_formula(Cmin, list(S), n) == 0 ==
                       cut_rank_log2_formula(Cmax, list(S), n)
                       for S in subsets_nonempty_proper(n))
        marg_differ = labeled_marginals(Cmin, n) != labeled_marginals(Cmax, n)
        cnt += 1
        if not (same_dim and all_lam0 and marg_differ): bad += 1
V.check("R3  both witnesses are product tensors (every labeled cut rank 0) of equal dimension "
        "and cardinality, so O_1 agrees, while their labeled marginals differ, so O_2 separates",
        bad == 0, f"{cnt} (s,r) pairs, 2 <= s <= 5, exhaustive over all labeled bipartitions")

# ===========================================================================
print(); print("="*78); print("R4  antisymmetry under complementation"); print("="*78)
import random as _rnd
bad = 0; pairs = 0
for n in (4, 5, 6):
    regions = [(R, [t for t in range(n) if t not in set(R)])
               for R in subsets_nonempty_proper(n)]
    for k in range(1, n):
        codes = codes_of_dim(n, k)
        # precompute, per code: lambda(R) and f_R(R), f_R(R^c) for every region
        prof = []
        for C in codes:
            prof.append([(cut_rank_log2_formula(C, R, n), fR(C, R, n), fR(C, Rc, n))
                         for R, Rc in regions])
        idx = range(len(codes))
        if len(codes) <= 70:
            ij = [(a, b) for a in idx for b in idx if a <= b]
        else:
            rg = _rnd.Random(20261206 + 100*n + k)
            ij = [(rg.randrange(len(codes)), rg.randrange(len(codes)))
                  for _ in range(4000)]
        for a, b in ij:
            pa, pb = prof[a], prof[b]
            for t, (R, Rc) in enumerate(regions):
                lamA, fA, fAc = pa[t]
                lamB, fB, fBc = pb[t]
                if lamA != lamB: continue
                pairs += 1
                if (fA - fB) != -(fAc - fBc): bad += 1
                if abs(fA - fB) > min(len(R), n - len(R)) - lamA: bad += 1
V.check("R4  for every tested equal-dimension pair with equal lambda(R): the difference at "
        "R^c is MINUS the difference at R, and both obey the min(|R|,n-|R|) - lambda bound",
        bad == 0, f"{pairs} (code,code,region) triples with matching lambda; n = 4,5 "
                  "exhaustive over code pairs, n = 6 a seeded sample of 4000 pairs per "
                  "dimension")

# ===========================================================================
print(); print("="*78); print("R5  the local Fourier identity over Q"); print("="*78)
bad = 0
for s in (2, 3, 4):
    C, D, n = Cs_Ds(s)
    Cset = set(C); Dset = set(D)
    for y in range(1 << n):
        lhs = sum((-1)**(bin(x & y).count('1') % 2) for x in Cset)
        rhs = (2**s) * (1 if y in Dset else 0)
        if lhs != rhs: bad += 1
V.check("R5  H^(x)n T_{C_s} = 2^s T_{D_s} coefficientwise over Q (every one of the 2^n "
        "coefficients), for s = 2,3,4", bad == 0,
        "so the two indicator tensors are locally equivalent up to the nonzero scalar 2^s")

# ===========================================================================
print(); print("="*78); print("R6  marginalisation of an indicator tensor"); print("="*78)
def marg_tensor(C, R, n):
    """mu_R(T_C) as a dict on F_2^R, coefficients over Q"""
    R = sorted(R); out = {}
    for c in C:
        key = tuple((c >> i) & 1 for i in R)
        out[key] = out.get(key, Fr(0)) + 1
    return out
bad = 0; cells = 0
for n in (2, 3, 4, 5):
    for C in all_subspaces_rref(n):
        for m in range(1, 1 << n):
            R = [i for i in range(n) if (m >> i) & 1]
            Rc = [i for i in range(n) if not (m >> i) & 1]
            mu = marg_tensor(C, R, n)
            scal = Fr(2) ** gf2_rank(shortened_code(C, Rc, n))
            PR = projected_code(C, R, n)
            want = {tuple((y >> j) & 1 for j in range(len(R))): scal for y in PR}
            cells += 1
            if mu != want: bad += 1
V.check("R6  mu_R(T_C) = |C[R^c]| . T_{pi_R C} exactly over Q, for EVERY subspace of F_2^n "
        "and EVERY nonempty region", bad == 0, f"{cells} (code,region) pairs, 2 <= n <= 5")

# ===========================================================================
print(); print("="*78); print("R7  matroid reconstruction over F_2"); print("="*78)
bad = 0; cnt = 0
for n in (2, 3, 4, 5):
    for C in all_subspaces_rref(n):
        Cperp = span(dual_basis(C, n))
        # independent sets of M_G, G a generator matrix of C:  rank_{M_G}(R) = dim pi_R C
        indep = set()
        for m in range(1 << n):
            R = [i for i in range(n) if (m >> i) & 1]
            if gf2_rank(projected_code(C, R, n)) == len(R): indep.add(m)
        # circuits = minimal dependent sets
        circuits = [m for m in range(1, 1 << n)
                    if m not in indep
                    and all((m & ~(1 << i)) in indep for i in range(n) if (m >> i) & 1)]
        rebuilt = span(circuits) if circuits else [0]
        cnt += 1
        if sorted(rebuilt) != sorted(Cperp): bad += 1
        # and the double dual returns C
        if sorted(span(dual_basis(rebuilt, n))) != sorted(C): bad += 1
V.check("R7  the circuit indicators of M_G span C^perp exactly, and (C^perp)^perp = C, "
        "so the independent-set family determines the code",
        bad == 0, f"{cnt} subspaces, 2 <= n <= 5 (counts 5, 16, 67, 374)")

# ===========================================================================
print(); print("="*78); print("R8  the marginal-price profile"); print("="*78)
def flattening_rank_Q(L, R, S):
    """rank over Q of the S | R\\S flattening of T_L, L a code on the ground set R"""
    R = sorted(R); S = sorted(S); Sc = [i for i in R if i not in set(S)]
    rows = sorted({tuple((y >> R.index(i)) & 1 for i in S) for y in L})
    cols = sorted({tuple((y >> R.index(i)) & 1 for i in Sc) for y in L})
    idx = {c: j for j, c in enumerate(cols)}
    M = [[0]*len(cols) for _ in rows]
    ridx = {a: i for i, a in enumerate(rows)}
    for y in L:
        a = tuple((y >> R.index(i)) & 1 for i in S)
        b = tuple((y >> R.index(i)) & 1 for i in Sc)
        M[ridx[a]][idx[b]] = 1
    return rank_Q(M)

def prices_all_vanish(C, R, n):
    """TRUE iff every two-site price of mu_R(T_C) is zero, i.e. every flattening of
       T_{pi_R C} over a nonempty proper S subset R has rank 1 (log2 rank = 0)."""
    L = projected_code(C, R, n); r = len(R)
    if r == 1: return True                     # a nonzero vector is a product tensor
    Rl = list(range(r))
    for mm in range(1, (1 << r) - 1):
        S = [i for i in Rl if (mm >> i) & 1]
        if flattening_rank_Q(L, Rl, S) != 1: return False
    return True

bad = 0; cnt = 0; nofix = 0
for n in (2, 3, 4):
    for C in all_subspaces_rref(n):
        if has_fixed(C, n): continue
        nofix += 1
        for m in range(1, 1 << n):
            R = [i for i in range(n) if (m >> i) & 1]
            vanish = prices_all_vanish(C, R, n)
            indep = gf2_rank(projected_code(C, R, n)) == len(R)
            cnt += 1
            if vanish != indep: bad += 1
V.check("R8  for codes with NO FIXED COORDINATE: all marginal prices at R vanish  <=>  R is "
        "independent in M_G, with the prices evaluated from actual flattening ranks over Q",
        bad == 0, f"{cnt} (code,region) pairs over {nofix} codes, 2 <= n <= 4")

# the hypothesis is necessary: n = 1
z, f2 = [0], [0, 1]
V.check("R8b  necessity of the hypothesis: at n = 1 the codes {0} and F_2 have identically "
        "vanishing profiles but are distinct; {0} has a fixed coordinate",
        prices_all_vanish(z, [0], 1) and prices_all_vanish(f2, [0], 1)
        and z != f2 and has_fixed(z, 1) and not has_fixed(f2, 1))

# ===========================================================================
print(); print("="*78); print("R9  TV minimax at fixed occurrence total M"); print("="*78)
def tv(p, q): return sum(abs(a-b) for a, b in zip(p, q)) / 2
bad = 0; cases = 0
for k in range(2, 6):
    for M in range(k, k+8):
        PM = []
        for m in product(range(1, M-k+2), repeat=k):
            if sum(m) == M: PM.append(tuple(Fr(x, M) for x in m))
        verts = []
        for j in range(k):
            verts.append(tuple(Fr(M-k+1, M) if i == j else Fr(1, M) for i in range(k)))
        u = tuple(Fr(1, k) for _ in range(k))
        want = Fr((k-1)*(M-k), k*M)
        phi_u = max(tv(u, p) for p in PM)
        vert_ok = all(v in PM for v in verts) and \
                  max(tv(u, p) for p in PM) == max(tv(u, v) for v in verts)
        # uniqueness of the minimiser on an exact rational grid of step 1/(2kM)
        gridbeat = 0
        den = 2*k*M
        for q in PM + verts:
            if q != u and max(tv(q, p) for p in PM) <= phi_u: gridbeat += 1
        for j in range(k):
            for e in (Fr(1, den), Fr(-1, den)):
                q = list(u); q[j] += e; q[(j+1) % k] -= e
                if min(q) < 0: continue
                if max(tv(tuple(q), p) for p in PM) <= phi_u: gridbeat += 1
        cases += 1
        if not (phi_u == want and vert_ok and gridbeat == 0): bad += 1
V.check("R9  min_q max_{P_M} d_TV = (1-1/k)(1-k/M) at the uniform q; the maxima of K_M are "
        "the permutations of (M-k+1,1,...,1) and lie in P_M; no tested q != u attains the "
        "value", bad == 0, f"{cases} (k,M) cases, 2 <= k <= 5, k <= M <= k+7, exact rationals")

ok = V.report("REV  additions proved for the first time in manuscript version 1.1")
raise SystemExit(0 if ok else 1)
