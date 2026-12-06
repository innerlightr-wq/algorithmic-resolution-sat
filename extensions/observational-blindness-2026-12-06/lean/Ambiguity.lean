/-
  ARITHMETIC CORE of the sharp ambiguity theorem and of the integer minimax identity.

  SELF-CONTAINED: no mathlib, no imports beyond Lean 4 core.

  ============================  SCOPE OF THIS FILE  ============================
  WHAT IS FORMALIZED.  Two things, both purely arithmetic:
    (1) the decomposition bound: given  dv + dm + lam = m  with dv, dm >= 0, the
        signed visibility-mobility gap is at most  m - lam, and at most  m - 1  when
        lam >= 1;
    (2) the integer minimax identity: on a fiber whose integer target values span a
        range of width w, the best integer constant errs by exactly ceil(w/2),
        written as (w+1)/2 in Int division.

  WHAT IS *NOT* FORMALIZED, and must not be implied:
    - that dv, dm, lam are the shortened-dual dimension, the shortened dimension and
      the log cut rank;
    - that lam >= 1 is matroid connectedness, or that lam is self-dual;
    - the local Fourier / local Clifford equivalence of the indicator tensors;
    - Theorem 1.1 of the external tensor paper, or ANY statement about spectral
      prices;
    - the labeled-marginal exclusion argument;
    - the multiplicative (geometric-mean) minimax identity, which needs square roots.
  Formalizing elementary arithmetic here does NOT constitute machine verification of
  the spectral theorem or of any coding-theoretic content.
  ==============================================================================
-/

/-- **Decomposition bound.**  From the three-term identity and nonnegativity. -/
theorem gap_le (dv dm lam m : Int)
    (hid : dv + dm + lam = m) (h1 : 0 ≤ dv) (h2 : 0 ≤ dm) :
    dv - dm ≤ m - lam ∧ dm - dv ≤ m - lam := by
  constructor <;> omega

/-- **Connected case.**  `lam >= 1` gives the bound `m - 1`. -/
theorem gap_le_connected (dv dm lam m : Int)
    (hid : dv + dm + lam = m) (h1 : 0 ≤ dv) (h2 : 0 ≤ dm) (hc : 1 ≤ lam) :
    dv - dm ≤ m - 1 ∧ dm - dv ≤ m - 1 := by
  constructor <;> omega

/-- **Sharpness of the connected bound.**  `dv = m - 1`, `dm = 0`, `lam = 1` satisfies
    every hypothesis and makes the gap exactly `m - 1`. -/
theorem gap_sharp (m : Int) (hm : 1 ≤ m) :
    (m - 1) + 0 + 1 = m ∧ (0 : Int) ≤ m - 1 ∧ (1 : Int) ≤ 1 ∧ (m - 1) - 0 = m - 1 := by
  refine ⟨by omega, by omega, by omega, by omega⟩

/-- **Complement bound.**  The gap is bounded by both region sizes, hence by their
    minimum.  (The antisymmetry that supplies the second hypothesis is proved
    elsewhere and is NOT formalized here.) -/
theorem gap_min_bound (g lam m mc : Int)
    (hR : g ≤ m - lam) (hRc : -g ≤ m - lam)
    (hR' : g ≤ mc - lam) (hRc' : -g ≤ mc - lam) :
    g ≤ min m mc - lam ∧ -g ≤ min m mc - lam := by
  constructor <;> omega

/-- **Integer minimax, achievability.**  The constant `w / 2` errs by at most
    `(w+1)/2 = ceil(w/2)` on every value in `[0, w]`. -/
theorem int_minimax_achievable (w v : Int) (_hw : 0 ≤ w) (h0 : 0 ≤ v) (h1 : v ≤ w) :
    (w / 2) - v ≤ (w + 1) / 2 ∧ v - (w / 2) ≤ (w + 1) / 2 := by
  constructor <;> omega

/-- **Integer minimax, optimality.**  No integer constant does better: for every `g`
    one of the two endpoints is at distance at least `(w+1)/2`. -/
theorem int_minimax_optimal (w g : Int) (_hw : 0 ≤ w) :
    (w + 1) / 2 ≤ g - 0 ∨ (w + 1) / 2 ≤ w - g ∨
    (w + 1) / 2 ≤ 0 - g ∨ (w + 1) / 2 ≤ g - w := by
  omega

#print axioms gap_le
#print axioms gap_le_connected
#print axioms gap_sharp
#print axioms gap_min_bound
#print axioms int_minimax_achievable
#print axioms int_minimax_optimal

#guard ((5 : Int) - 1) + 0 + 1 == 5
#guard (7 + 1) / 2 == 4          -- ceil(7/2) = 4
#guard (6 + 1) / 2 == 3          -- ceil(6/2) = 3
