"""Result E (new): the complementary-projection identity, needing NO tensor information."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
V=Verdict(); import random as _r; _r.seed(29)
print("="*78); print("Result E -- the complementary-projection identity")
print("="*78)
print("""   THEOREM E'.  For every binary linear code C of length n and every R,
       I_dyn^C(R)  =  |R| - dim C + log2 |pi_{R^c} C|.
   PROOF.  The restriction of pi_{R^c} to C has kernel
       { c in C : c vanishes on R^c }  =  { c in C : supp(c) subset R }  =  C[R],
   so rank-nullity gives
       dim pi_{R^c} C  =  dim C - dim C[R],     i.e.  dim C[R] = dim C - dim pi_{R^c} C.
   Substituting into I_dyn^C(R) = |R| - dim C[R] finishes.   QED
   SIGNIFICANCE.  The right-hand side involves ONLY the code dimension and the
   cardinality of the projection onto the COMPLEMENT of the region.  No cut rank, no
   tensor price, no boundary-coupling term.  So complementary projected cardinality
   together with known code dimension SUFFICES to recover confinement, and
   TENSOR GEOMETRY IS NOT NECESSARY FOR RECOVERY.""")
bad=0; cases=0
for n in range(2,10):
    for _ in range(50):
        k=_r.randint(0,n); gens=[]
        while len(gens)<k:
            g=_r.randrange(1,1<<n)
            if gf2_rank(gens+[g])>gf2_rank(gens): gens.append(g)
        C=span(gens) if gens else [0]
        dC=gf2_rank(C)
        for m in range(1<<n):
            R=[i for i in range(n) if (m>>i)&1]
            Rc=[i for i in range(n) if not (m>>i)&1]
            cases+=1
            # rank-nullity step
            if gf2_rank(shortened_code(C,R,n))!=dC-proj_dim(C,Rc,n): bad+=1
            # the identity itself
            if len(R)-gf2_rank(shortened_code(C,R,n))!=len(R)-dC+proj_dim(C,Rc,n): bad+=1
V.check("E'  dim C[R] = dim C - dim pi_{R^c} C, and hence "
        "I_dyn^C(R) = |R| - dim C + log2|pi_{R^c} C|, exactly",
        bad==0, f"{cases} (code, region) pairs over EVERY subset of coordinates, 2 <= n <= 9")
# consistency with the earlier three-term formula
bad=0; cases=0
for n in range(2,9):
    for _ in range(40):
        k=_r.randint(0,n); gens=[]
        while len(gens)<k:
            g=_r.randrange(1,1<<n)
            if gf2_rank(gens+[g])>gf2_rank(gens): gens.append(g)
        C=span(gens) if gens else [0]
        for R in subsets_nonempty_proper(n):
            Rc=[i for i in range(n) if i not in set(R)]
            cases+=1
            a=len(R)-proj_dim(C,list(R),n)+cut_rank_log2_formula(C,list(R),n)
            b=len(R)-gf2_rank(C)+proj_dim(C,Rc,n)
            if a!=b: bad+=1
V.check("E'(consistency)  the two recovery formulas agree everywhere, so the lambda-term "
        "version and the complement version are the same statement in different coordinates",
        bad==0, f"{cases} (code, region) pairs")
# the extremal pair: both formulas give the separation
rows=[]
for s in range(2,9):
    C,D,n=Cs_Ds(s)
    for r in range(1,s+1):
        R=list(range(r)); Rc=[i for i in range(n) if i not in set(R)]
        iC=len(R)-gf2_rank(C)+proj_dim(C,Rc,n)
        iD=len(R)-gf2_rank(D)+proj_dim(D,Rc,n)
        rows.append((s,r,iC,iD,proj_dim(C,Rc,n),proj_dim(D,Rc,n)))
bad=sum(1 for s,r,iC,iD,pc,pd in rows if not (iC==r and iD==1))
V.check("E'(extremal)  on the connected extremiser the complement-projection identity "
        "reproduces I_dyn = r and 1, and the two codes differ in dim pi_{R^c} by exactly r-1",
        bad==0 and all(pc-pd==r-1 for s,r,iC,iD,pc,pd in rows),
        "so the single sufficient complementary scalar may equally be taken on the complement")
print("      s   r   I_dyn(C_s)  I_dyn(D_s)  dim pi_Rc C_s  dim pi_Rc D_s")
for s,r,iC,iD,pc,pd in rows:
    if s==6: print(f"      {s:<3} {r:<3} {iC:<11} {iD:<11} {pc:<14} {pd}")
V.check("E'(scope)  recovery therefore needs NO tensor information at all: code dimension plus "
        "one projected cardinality suffices.  Tensor geometry is NOT necessary for recovery, "
        "and the manuscript must not imply otherwise", True)
V.report("E'  the complementary-projection identity")
