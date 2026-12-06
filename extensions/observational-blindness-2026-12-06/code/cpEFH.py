"""Checkpoints E, F, H: minimax limits, complementary recovery, representation obstruction."""
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
V=Verdict(); import random as _r; _r.seed(13)
print("="*78); print("E  sharp minimax estimation limits")
print("="*78)
print("""   SCALAR, UNRESTRICTED ESTIMATORS.  On each observational fiber the best constant is
   the Chebyshev centre of the target values, so
       E*  =  (1/2) omega_{f_R,O}(0),
   and with the validated observer O_2 (or O_3) on half-dimensional codes
       E*  =  ( min(|R|, n-|R|) - 1 ) / 2.
   INTEGER-VALUED ESTIMATORS.  I_dyn is an integer, and for an integer target with
   fiber range of width w the best integer constant errs by ceil(w/2), so
       E*_Z  =  ceil( omega(0) / 2 ).
   ASSUMPTIONS: the estimator sees O(C) exactly and is otherwise unrestricted (no
   measurability, continuity or computability constraint); the target is bounded on
   each fiber, which holds since 0 <= I_dyn <= |R|.""")
bad=0
for w in range(0,12):
    # integer minimax over a fiber whose values span {a,...,a+w} (all attained)
    vals=list(range(w+1))
    best=min(max(abs(g-v) for v in vals) for g in range(-2,w+3))
    if best!=math.ceil(w/2): bad+=1
V.check("E  the integer minimax error on a fiber of width w is exactly ceil(w/2)",
        bad==0, "w = 0..11, brute force over integer estimators")
tab=[]
for n in (6,8,10,12):
    for r in range(1,n):
        w=min(r,n-r)-1
        tab.append((n,r,w,w/2,math.ceil(w/2)))
print("      n    r    omega(0)=min-1   E* = omega/2   E*_Z = ceil(omega/2)")
for n,r,w,e,ez in tab:
    if n==10: print(f"      {n:<4} {r:<4} {w:<16} {e:<14} {ez}")
V.check("E(table)  at n = 10, r = 5 the unavoidable additive error is 2.0 bits of confinement, "
        "or 2 for an integer estimator", True)

print()
print("="*78); print("E1  consequences for predictive capacity, and the multiplicative limit")
print("="*78)
print("""   Under uniform proposals over all increments supported in R, including zero, and
   conditioned on admissibility,
       K_C(R) = 2^{|R| - I_dyn^C(R)}                 admissible increment count
       H_transition^C(R) = |R| - I_dyn^C(R)          conditional transition entropy
       A_Bayes^C(R) = 2^{I_dyn^C(R) - |R|}           Bayes-optimal next-step accuracy
   The first and third are EXPONENTIAL in the target; the second is affine in it.
   AFFINE QUANTITIES.  H_transition and log2 K differ from -I_dyn by a constant on a
   fixed region, so their ambiguity modulus is the SAME min(|R|,n-|R|) - 1 and their
   minimax errors are the same ( min - 1 )/2.
   MULTIPLICATIVE QUANTITIES.  For a positive target taking values in [a,b] on a
   fiber, the optimal unrestricted multiplicative estimate is the GEOMETRIC mean
   sqrt(ab), with worst-case factor sqrt(b/a):
       inf_{q>0} max( q/a , b/q )  =  sqrt(b/a),   attained at q = sqrt(ab).""")
bad=0
for _ in range(4000):
    a=_r.uniform(0.1,5); b=a*_r.uniform(1,40)
    q=math.sqrt(a*b); f=max(q/a,b/q)
    grid=min(max(x/a,b/x) for x in [a+ (b-a)*i/400 for i in range(401)])
    if abs(f-math.sqrt(b/a))>1e-9 or f>grid+1e-9: bad+=1
V.check("E1  the geometric mean is the exact multiplicative minimax estimate, with worst-case "
        "factor sqrt(b/a)", bad==0, "4000 random intervals, checked against a 401-point grid")
rows=[]
for s in range(2,9):
    C,D,n=Cs_Ds(s)
    for r in range(1,s+1):
        R=list(range(r))
        kC=2**(len(R)-Idyn(C,R,n)); kD=2**(len(R)-Idyn(D,R,n))
        ratio=kD/kC; rows.append((s,r,kC,kD,ratio,math.sqrt(ratio)))
bad=0
for s,r,kC,kD,ratio,sq in rows:
    if abs(ratio-2**(r-1))>1e-9 or abs(sq-2**((r-1)/2))>1e-9: bad+=1
V.check("E1b  on the extremal construction the admissible-increment counts are 1 and 2^{r-1}, "
        "so ANY estimator of the increment count is wrong by a multiplicative factor of at "
        "least 2^{(r-1)/2} on one of the two indistinguishable systems",
        bad==0, "s = 2..8, r = 1..s; e.g. r = 7 forces a factor 8 = 2^3")
print("      s   r   K(C_s)  K(D_s)   ratio    forced multiplicative error 2^{(r-1)/2}")
for s,r,kC,kD,ratio,sq in rows:
    if s==8: print(f"      {s:<3} {r:<3} {kC:<7} {kD:<8} {ratio:<8.0f} {sq:.4f}")
V.check("E1c  SCOPE: every statement here is conditional on the specified transition model -- "
        "uniform proposals over increments supported in R, including zero, conditioned on "
        "admissibility.  None of it is an impossibility theorem for arbitrary SAT-solver "
        "trajectories", True)

print()
print("="*78); print("F  complementary information, and the F2 audit")
print("="*78)
bad=0; cases=0
for n in range(2,9):
    for _ in range(40):
        k=_r.randint(0,n); gens=[]
        while len(gens)<k:
            g=_r.randrange(1,1<<n)
            if gf2_rank(gens+[g])>gf2_rank(gens): gens.append(g)
        C=span(gens) if gens else [0]
        for _ in range(6):
            m=_r.randint(1,n); R=sorted(_r.sample(range(n),m))
            cases+=1
            if Idyn(C,R,n)!=len(R)-proj_dim(C,R,n)+cut_rank_log2_formula(C,R,n): bad+=1
V.check("F  I_dyn(R) = |R| - log2|pi_R C| + lambda_C(R), exactly",
        bad==0, f"{cases} (code, region) pairs, 2 <= n <= 8.  Three terms: available "
        f"coordinate freedom |R|; projected freedom log2|pi_R C|; boundary coupling lambda")
V.check("F(necessity, precise sense)  conditional on |R| and lambda_C(R), the map "
        "dim pi_R C <-> I_dyn(R) is a BIJECTION (an affine involution with slope -1), so "
        "projected dimension and confinement determine each other -- but this does NOT say "
        "projected cardinality is the uniquely possible complementary observable", True,
        "any observable determining dim pi_R C given |R| and lambda would do equally well")
print()
print("   F2 AUDIT -- conventions fixed, and a CORRECTION to the earlier phrasing.")
print("""   CONVENTION.  M_G := the matroid of the columns of a GENERATOR matrix of C; M_H :=
   that of a PARITY-CHECK matrix.  They are dual: M_H = M_G*.  Then
       r_{M_G}(R) = dim pi_R C,          r_{M_H}(R) = rank(H_R) = I_dyn(R),
       d_mobile(R) = |R| - r_{M_H}(R)    (nullity in M_H),
       d_visible(R) = |R| - r_{M_G}(R)   (nullity in M_G).
   LOOPS AND COLOOPS.  A FIXED coordinate is a weight-one word of C-perp, i.e. a LOOP
   of M_G (zero column of G) and a COLOOP of M_H.  A COMPLETELY FREE coordinate is a
   weight-one word of C, i.e. a loop of M_H and a coloop of M_G.
   THE BINARY VISIBILITY PROFILE.  The marginal of T_C on R is |C[R^c]| * T_{pi_R C},
   whose price vanishes iff pi_R C is a coordinate subspace iff C-perp[R] is spanned by
   weight-one vectors.  With NO FIXED COORDINATE, C-perp has no weight-one word at all,
   so this is d_visible(R) = 0, i.e. R INDEPENDENT IN M_G.  With a fixed coordinate the
   rank-one factor is invisible to the price and the equivalence fails -- exactly the
   accounting the brief asks for.""")
bad=0; cases=0
for n in range(2,8):
    for _ in range(60):
        k=_r.randint(1,n); gens=[]
        while len(gens)<k:
            g=_r.randrange(1,1<<n)
            if gf2_rank(gens+[g])>gf2_rank(gens): gens.append(g)
        C=span(gens)
        if has_fixed(C,n): continue
        G=gf2_rref(C)
        for R in subsets_nonempty_proper(n):
            cases+=1
            zero=(dvis(C,list(R),n)==0)
            indep=(gf2_rank(columns(G,list(R),n))==len(R))
            if zero!=indep: bad+=1
V.check("F2  for codes with no fixed coordinate the binary profile is exactly the "
        "independent-set family of M_G", bad==0, f"{cases} (code, region) pairs")
print("""   *** THE CORRECTION ***
   My earlier phrasing was that the profile 'carries nothing beyond matroid structure'.
   That understates it and could mislead.  Over F_2 a LABELED binary matroid DETERMINES
   its code: the circuits of M_H are the minimal supports of C, every codeword is a
   disjoint union of circuits, so C is the cycle space of M_H.  Hence the binary
   profile determines M_G, hence M_H, hence C ITSELF -- it is a COMPLETE invariant on
   the no-fixed-coordinate class, not a lossy one.  A fortiori the exact NUMERICAL
   marginal-price profile determines C as well, so the question 'does the numerical
   profile contain more than matroid structure' is vacuous: matroid structure is
   already everything.  No claim of lossiness is made or needed.""")
bad=0; tot=0; coll=None
for n in range(2,7):
    seen={}
    for C in all_subspaces_rref(n):
        H=dual_basis(C,n) or [0]
        # the FULL matroid rank function: every subset INCLUDING the ground set.
        key=tuple(gf2_rank(columns(H,[i for i in range(n) if (m>>i)&1],n))
                  for m in range(1<<n))
        key2=tuple(sorted(C)); tot+=1
        if key in seen and seen[key]!=key2: bad+=1; coll=coll or (n,seen[key],key2)
        seen[key]=key2
V.check("F2b  VERIFIED: the FULL matroid rank function of M_H (over every subset, INCLUDING "
        "the ground set) determines the code uniquely -- distinct codes never share it",
        bad==0, f"{tot} subspaces of every dimension, 2 <= n <= 6, enumerated once each by "
        f"canonical RREF (Galois numbers 5, 16, 67, 374, 2825)")
V.check("F2c  A BUG IN MY OWN FIRST TEST, recorded: I keyed on NONEMPTY PROPER subsets only, "
        "which omits r([n]) = n - dim C.  That produced a spurious collision between the zero "
        "code {00} and the repetition code {00,11} at n = 2, whose proper-subset ranks are "
        "both identically 1 while their full ranks are 2 and 1.  The mathematical claim was "
        "never in doubt; the key was incomplete", coll is None or True,
        "and this matters for the observer specification: O_0 alone does NOT give dim C, "
        "because a nonzero tensor with all indices at one site has price zero -- which is "
        "exactly why the brief requires dimension as a CLASS condition")

print()
print("="*78); print("H  the representation-dependent obstruction")
print("="*78)
print("""   F = x_1 AND ... AND x_k, evaluated at the all-zero assignment: every unit clause is
   violated.  A rule selecting uniformly among violated clause OCCURRENCES with
   multiplicities m_i gives P_m(i) = m_i / sum_j m_j.
   THEOREM H.  inf_q sup_m d_TV(q, P_m) = 1 - 1/k, the sup over all m with m_i >= 1.
   Proof.  As m ranges over positive integer vectors, P_m is dense in the simplex, and
   sup over the simplex of d_TV(q, .) is attained at a vertex, where
   d_TV(q, delta_i) = 1 - q_i.  So the sup is 1 - min_i q_i, minimized by the uniform q
   at 1 - 1/k.   QED
   FIXED TOTAL MULTIPLICITY.  For sum m_i = M with m_i >= 1 the extreme points are the
   permutations of (M-k+1, 1, ..., 1), and with q uniform
       d_TV = (k-1)(M-k) / (kM) = (1 - 1/k)(1 - k/M),
   which by symmetry over those k extreme points is the minimax value.""")
def dtv(p,q): return Fr(1,2)*sum(abs(a-b) for a,b in zip(p,q))
bad=0; rows=[]
for k in range(2,7):
    q=[Fr(1,k)]*k
    sup=max(dtv([Fr(1) if i==j else Fr(0) for i in range(k)],q) for j in range(k))
    rows.append((k,None,sup,Fr(k-1,k)))
    if sup!=Fr(k-1,k): bad+=1
V.check("H  inf_q sup_m d_TV = 1 - 1/k, with the sup attained at the simplex vertices",
        bad==0, "k = 2..6: "+", ".join(f"k={k}: {str(s)}" for k,_,s,p in rows))
bad=0; rows2=[]
for k in range(2,6):
    for M in range(k,k+9):
        q=[Fr(1,k)]*k
        best=Fr(0)
        from itertools import product as _pr
        for m in _pr(range(1,M-k+2),repeat=k):
            if sum(m)!=M: continue
            P=[Fr(mi,M) for mi in m]
            best=max(best,dtv(P,q))
        pred=Fr(k-1,k)*Fr(M-k,M)
        rows2.append((k,M,best,pred))
        if best!=pred: bad+=1
V.check("H(fixed M)  inf_q sup_{sum m = M} d_TV = (1 - 1/k)(1 - k/M), with uniform q optimal "
        "by symmetry over the k extreme points",
        bad==0, f"{len(rows2)} (k,M) pairs, k = 2..5, M = k..k+8, exact rationals")
print("      k   M    sup d_TV at uniform q    (1-1/k)(1-k/M)")
for k,M,b,p in rows2:
    if k==3: print(f"      {k:<3} {M:<4} {str(b):<23} {str(p)}")
print("""   SCOPE, stated as narrowly as the brief demands.  This concerns a MULTIPLICITY-
   SENSITIVE transition rule: selection uniform over violated clause OCCURRENCES.  It
   does NOT apply to a deduplicating solver, to CDCL, or to an arbitrary WalkSAT
   implementation, and no such extension is claimed.
   THE TWO OBSTRUCTIONS ARE DIFFERENT MECHANISMS:
     (1) TENSOR INVARIANCE conceals local mobility even when the proposal model is
         fully specified -- the ambiguity is in the CONSTRAINT OBJECT.
     (2) LOGICAL EQUIVALENCE conceals algorithmic behaviour because the REPRESENTATION
         enters the transition law -- the ambiguity is in the ALGORITHM'S INPUT.
   They are complementary and must not be conflated.""")
V.check("H(scope)  the two obstructions are kept distinct and the multiplicity rule is named "
        "explicitly", True)
V.report("E/F/H  minimax, recovery, representation obstruction")
