"""Exact primitives for the constraint-conditioned predictability campaign.
Standard library only (python-chess is used ONLY in the chess benchmark).
All GF(2) algebra is exact integer bit arithmetic; all probability identities are
checked in exact rational arithmetic where the quantities are rational."""
from fractions import Fraction as Fr
from math import log2, inf
from itertools import combinations, product
import random

class Verdict:
    def __init__(self): self.rows=[]
    def check(self,label,cond,detail=""):
        self.rows.append((label,bool(cond),detail)); return bool(cond)
    def report(self,title):
        print("="*78); print(title); print("="*78)
        ok=True
        for l,c,d in self.rows:
            print(("   [PASS] " if c else "   [FAIL] ")+l+(("   "+d) if d else "")); ok&=c
        print("   -> all assertions in this block: "+("PASS" if ok else "FAIL")); return ok

# ---------------- GF(2) linear algebra on bitmask rows ----------------
def gf2_rank(rows):
    rows=[int(r) for r in rows if r]; r=0; piv=[]
    for x in rows:
        for p in piv: 
            if x ^ p < x: x^=p
        if x: piv.append(x); piv.sort(reverse=True); r+=1
    return r
def gf2_rref(rows):
    """row-reduced pivots of the span, as a list of bitmasks"""
    piv=[]
    for x in [int(r) for r in rows]:
        cur=x
        for p in piv:
            if cur ^ p < cur: cur^=p
        if cur: piv.append(cur); piv.sort(reverse=True)
    return piv
def span(rows):
    piv=gf2_rref(rows); out=[0]
    for p in piv: out+=[o^p for o in out]
    return sorted(set(out))
def kernel(rows,n):
    """basis of {v in F_2^n : <r,v> = 0 for all r in rows}, as bitmasks"""
    # solve by Gaussian elimination on the rows as a matrix over columns 0..n-1
    M=[int(r) for r in rows]
    piv={}   # column -> row
    red=[]
    for r in M:
        cur=r
        for c,pr in piv.items():
            if (cur>>c)&1: cur^=pr
        if cur:
            c=cur.bit_length()-1
            piv[c]=cur
            # re-reduce existing
            for cc in list(piv):
                if cc!=c and (piv[cc]>>c)&1: piv[cc]^=cur
    pivcols=sorted(piv)
    free=[c for c in range(n) if c not in piv]
    basis=[]
    for f in free:
        v=1<<f
        for c in pivcols:
            if (piv[c]>>f)&1: v|=1<<c
        basis.append(v)
    return basis
def columns(H,R,n):
    """H is a list of row-bitmasks over n columns; return the submatrix on columns R
       as a list of row-bitmasks over |R| columns (in sorted order of R)."""
    R=sorted(R); out=[]
    for r in H:
        v=0
        for j,c in enumerate(R):
            if (r>>c)&1: v|=1<<j
        out.append(v)
    return out
def wt(x): return bin(x).count('1')

# ---------------- codes ----------------
def code_from_H(H,n):
    """all codewords of ker H, as bitmasks"""
    return span(kernel(H,n))
def dual_basis(C,n):
    """basis of C-perp given the codeword list C"""
    return kernel(gf2_rref(C),n)
def shortened_dim(H,R,n):
    """dim C[R] = |R| - rank(H_R)"""
    return len(R)-gf2_rank(columns(H,R,n))
def shortened_code(C,R,n):
    Rs=set(R); return [c for c in C if all((c>>i)&1==0 for i in range(n) if i not in Rs)]
def projected_code(C,R,n):
    R=sorted(R)
    return sorted({sum(((c>>r)&1)<<j for j,r in enumerate(R)) for c in C})
def weight_enum(C):
    d={}
    for c in C: d[wt(c)]=d.get(wt(c),0)+1
    return dict(sorted(d.items()))
def min_distance(C):
    nz=[wt(c) for c in C if c]
    return min(nz) if nz else inf

# ---------------- tensor cut rank, computed two ways ----------------
def cut_rank_log2_formula(C,R,n):
    """dim C - dim C[R] - dim C[R^c]  (the state-complexity formula)"""
    Rc=[i for i in range(n) if i not in set(R)]
    return gf2_rank(C)-gf2_rank(shortened_code(C,R,n))-gf2_rank(shortened_code(C,Rc,n))
def cut_rank_log2_direct(C,R,n):
    """log2 of the actual rank over Q of the R | R^c flattening of T_C"""
    R=sorted(R); Rc=[i for i in range(n) if i not in set(R)]
    rows={}
    for c in C:
        a=tuple((c>>i)&1 for i in R); b=tuple((c>>i)&1 for i in Rc)
        rows.setdefault(a,set()).add(b)
    mats=sorted(rows.values(),key=lambda s:sorted(s))
    uniq=[]
    for s in mats:
        if s not in uniq: uniq.append(s)
    return log2(len(uniq))
def matroid_lambda(H,R,n):
    """rank(H_R) + rank(H_{R^c}) - rank(H): the matroid connectivity function"""
    Rc=[i for i in range(n) if i not in set(R)]
    return gf2_rank(columns(H,R,n))+gf2_rank(columns(H,Rc,n))-gf2_rank(H)

# ---------------- predictability functionals ----------------
def entropy(p):
    return -sum(float(q)*log2(float(q)) for q in p if q>0)
def min_entropy(p):
    return -log2(float(max(p))) if max(p)>0 else inf
def bayes_acc(p): return float(max(p)) if p else 0.0
def kl(p,q):
    """D_KL(p||q) in bits; requires q>0 wherever p>0"""
    s=0.0
    for a,b in zip(p,q):
        if a>0: s+=float(a)*log2(float(a)/float(b))
    return s
def conditioned(q, allowed):
    """P_C from a proposal q and an admissible indicator list"""
    Z=sum(qi for qi,a in zip(q,allowed) if a)
    if Z==0: return None,Z
    return [ (qi/Z if a else 0*qi) for qi,a in zip(q,allowed) ], Z

# ---------------- random code generators ----------------
def random_H(n,m,rng):
    return [rng.randrange(0,1<<n) for _ in range(m)]

# ---------------- added for the observational-blindness campaign ----------------
def Cs_Ds(s):
    """C_s = {((xor u) 1_s, u)} and D_s = {(v, (xor v) 1_s)} on n = 2s coordinates.
    Coordinates 0..s-1 are the FIRST block, s..2s-1 the SECOND."""
    n=2*s; C=[]; D=[]
    for u in range(1<<s):
        p=bin(u).count('1')%2
        first=((1<<s)-1) if p else 0
        C.append(first | (u<<s))
        D.append(u | (((1<<s)-1)<<s if p else 0))
    return sorted(set(C)),sorted(set(D)),n
def H_of(C,n):
    """a parity-check matrix for the code C (a basis of C-perp), as row bitmasks"""
    return dual_basis(C,n)
def dvis(C,R,n):
    return gf2_rank(shortened_code(span(dual_basis(C,n)),R,n))
def dmob(C,R,n):
    return gf2_rank(shortened_code(C,R,n))
def Idyn(C,R,n):
    """I_dyn(R) = rank(H_R) = |R| - dim C[R]"""
    return len(R)-dmob(C,R,n)
def proj_dim(C,R,n):
    return gf2_rank(projected_code(C,R,n))
def lam(C,R,n):
    """matroid connectivity of the parity-check matroid = log2 cut rank"""
    return cut_rank_log2_formula(C,R,n)
def subsets_nonempty_proper(n):
    for m in range(1,(1<<n)-1):
        yield [i for i in range(n) if (m>>i)&1]
# NOTE (v0.4.1): a helper `hadamard_gf2` stood here.  It was dead code -- no check
# script ever called it -- and its body was wrong (it ignored x and y, so it did not
# compute a Hadamard transform at all).  Removed rather than fixed: the local Fourier
# identity is only ever asserted in characteristic != 2, where `hadamard_all` applies.
def hadamard_all(T,n):
    """apply H = [[1,1],[1,-1]] at every site, over Q"""
    out={}
    for y in product((0,1),repeat=n):
        c=Fr(0)
        for x,v in T.items():
            sgn=-1 if (sum(xi*yi for xi,yi in zip(x,y))%2) else 1
            c+=sgn*v
        if c!=0: out[y]=c
    return out

def hamm(a,b): return sum(1 for x,y in zip(a,b) if x!=y)
def distance_distribution(S):
    d={}
    for i,a in enumerate(S):
        for b in S[i+1:]:
            k=hamm(a,b); d[k]=d.get(k,0)+1
    return tuple(sorted(d.items()))

# ---------------- observers, specified separately (Checkpoint A) ----------------
def price_family_proxy(C,n):
    """O_0 PROXY: the complete labeled cut-rank profile.
    JUSTIFIED by Checkpoint C: grouping all of R at one site and all of R^c at
    another at unit distance makes T_C a two-party matrix, whose every normalized
    spectral point is the ordinary rank, so H = log2 rank(T_C^{R|R^c}).  This is a
    PROVEN CONSEQUENCE of the price family, not a numerical evaluation of arbitrary
    spectral prices, and it is all of the price family we use."""
    return tuple(cut_rank_log2_formula(C,list(R),n) for R in subsets_nonempty_proper(n))
def labeled_marginals(C,n):
    """O_2 ingredient: the LABELED one-coordinate marginals (ordered by coordinate)."""
    return tuple(sum((c>>i)&1 for c in C) for i in range(n))
def unlabeled_marginals(C,n):
    return tuple(sorted(labeled_marginals(C,n)))
def covering_radius_full(C,n):
    """covering radius of the code relative to the full cube"""
    W=[tuple((c>>i)&1 for i in range(n)) for c in C]
    best=0
    for y in product((0,1),repeat=n):
        best=max(best,min(hamm(y,x) for x in W))
    return best
def components_at(C,n,r):
    W=[tuple((c>>i)&1 for i in range(n)) for c in C]
    par=list(range(len(W)))
    def find(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for i in range(len(W)):
        for j in range(i+1,len(W)):
            if hamm(W[i],W[j])<=r:
                a,b=find(i),find(j)
                if a!=b: par[a]=b
    return len({find(i) for i in range(len(W))})
def O0(C,n): return ("O0",price_family_proxy(C,n))
def O1(C,n): return ("O1",gf2_rank(C),len(C),price_family_proxy(C,n))
def O2(C,n): return O1(C,n)+(labeled_marginals(C,n),)
def O3(C,n):
    W=[tuple((c>>i)&1 for i in range(n)) for c in C]
    return O2(C,n)+(distance_distribution(W),covering_radius_full(C,n),
                    tuple(components_at(C,n,r) for r in range(n+1)))
def all_codes_dim(n,k):
    """every binary linear code of length n and dimension k, as codeword lists"""
    out=set(); vecs=list(range(1,1<<n))
    def rec(basis,start):
        if len(basis)==k: out.add(tuple(span(basis))); return
        for i in range(start,len(vecs)):
            v=vecs[i]
            if gf2_rank(basis+[v])>len(basis): rec(basis+[v],i+1)
    rec([],0); return [list(c) for c in out]
def connected_matroid(C,n):
    return all(cut_rank_log2_formula(C,list(R),n)>=1 for R in subsets_nonempty_proper(n))
def has_fixed(C,n):
    return any(sum((c>>i)&1 for c in C) in (0,len(C)) for i in range(n))
def has_free(C,n):
    return any((1<<i) in C for i in range(n))

def all_subspaces_rref(n):
    """EVERY subspace of F_2^n, enumerated once each via canonical RREF.
    Choose the pivot columns, then the free entries above-right of each pivot."""
    out=[]
    for k in range(0,n+1):
        for piv in combinations(range(n),k):
            pivset=set(piv)
            free=[c for c in range(n) if c not in pivset]
            # for pivot i (0-indexed within piv), free columns to its RIGHT may be nonzero
            slots=[[c for c in free if c>piv[i]] for i in range(k)]
            tot=1
            for s in slots: tot*= 1<<len(s)
            for code in range(tot):
                rows=[]; t=code
                for i in range(k):
                    v=1<<piv[i]
                    for c in slots[i]:
                        if t&1: v|=1<<c
                        t>>=1
                    rows.append(v)
                out.append(span(rows) if rows else [0])
    return out
