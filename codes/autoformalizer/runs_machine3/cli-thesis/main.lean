import Mathlib

/-! # main

Autoformalized from LaTeX. -/

-- lemma-1 [lem:inverse-unique] (Groups > Basic facts) -- success
theorem group_eq_inv_of_mul_eq_one {G : Type*} [Group G] (a b : G) (h : a * b = 1) :
    b = a⁻¹ := by
  calc b = a⁻¹ * (a * b) := by rw [← mul_assoc, inv_mul_cancel, one_mul]
    _ = a⁻¹ := by rw [h, mul_one]

-- lemma-2 (Groups > Basic facts) -- success
theorem inv_mul_rev_of_group_basic {G : Type*} [Group G] (a b : G) :
    (a * b)⁻¹ = b⁻¹ * a⁻¹ := by
  have h : (a * b) * (b⁻¹ * a⁻¹) = 1 := by
    simp [mul_assoc]
  exact (group_eq_inv_of_mul_eq_one (a * b) (b⁻¹ * a⁻¹) h).symm

-- definition-3 (Groups > Exponent two) -- success
/-- A group `G` has exponent two if `g ^ 2 = 1` for every `g ∈ G`. -/
def HasExponentTwo (G : Type*) [Group G] : Prop :=
  ∀ g : G, g ^ 2 = 1

-- proposition-4 [prop:exp-two-abelian] (Groups > Exponent two) -- success
theorem group_exponent_two_is_abelian {G : Type*} [Group G] (hG : HasExponentTwo G) :
    ∀ a b : G, a * b = b * a := by
  have hG' : ∀ g : G, g ^ 2 = 1 := hG
  have hinv : ∀ g : G, g⁻¹ = g := by
    intro g
    have h2 : g * g = 1 := by
      rw [← pow_two]
      exact hG' g
    exact (group_eq_inv_of_mul_eq_one g g h2).symm
  intro a b
  calc a * b = (a * b)⁻¹ := (hinv (a * b)).symm
    _ = b⁻¹ * a⁻¹ := inv_mul_rev_of_group_basic a b
    _ = b * a := by rw [hinv b, hinv a]

-- theorem-5 (Groups > Finite groups) -- success
theorem card_subgroup_dvd_card_of_finite_group {G : Type*} [Group G] [Fintype G]
    (H : Subgroup G) [Fintype H] :
    Fintype.card H ∣ Fintype.card G := by
  sorry

-- theorem-6 (Groups > Finite groups) -- success
theorem finite_exponent_two_group_card_is_power_of_two {G : Type*} [Group G] [Fintype G]
    (hG : HasExponentTwo G) :
    ∃ k : ℕ, Fintype.card G = 2 ^ k := by
  sorry

-- definition-7 (Sequences of real numbers) -- success
/-- A real sequence `a : ℕ → ℝ` converges to `L` in the sense of the epsilon-N definition.
This is Mathlib's standard topological notion: `a` tends to `L` along `atTop` in the usual topology on `ℝ`. -/
def RealSeqConvergesTo (a : ℕ → ℝ) (L : ℝ) : Prop :=
  Filter.Tendsto a Filter.atTop (nhds L)

/-- Unfolding the definition gives the epsilon-N statement: for every `ε > 0` there is `N`
such that `|a n - L| < ε` for all `n ≥ N`. -/
theorem realSeqConvergesTo_iff_epsilon_N (a : ℕ → ℝ) (L : ℝ) :
    RealSeqConvergesTo a L ↔
      ∀ ε > 0, ∃ N : ℕ, ∀ n : ℕ, n ≥ N → |a n - L| < ε := by
  unfold RealSeqConvergesTo
  rw [Metric.tendsto_atTop]
  simp only [Real.dist_eq]

-- lemma-8 (Sequences of real numbers) -- success
-- lemma (Sequences of real numbers)
theorem realSeqConvergesTo_limit_unique (a : ℕ → ℝ) (L M : ℝ)
    (hL : RealSeqConvergesTo a L) (hM : RealSeqConvergesTo a M) :
    L = M := by
  unfold RealSeqConvergesTo at hL hM
  exact tendsto_nhds_unique hL hM

-- theorem-9 (Sequences of real numbers) -- success
theorem realSeqConvergesTo_add_of_converges (a b : ℕ → ℝ) (L M : ℝ)
    (ha : RealSeqConvergesTo a L) (hb : RealSeqConvergesTo b M) :
    RealSeqConvergesTo (fun n => a n + b n) (L + M) := by
  unfold RealSeqConvergesTo at ha hb ⊢
  exact ha.add hb

-- theorem-10 (Sequences of real numbers) -- success
theorem monotone_bounded_realSeq_converges (a : ℕ → ℝ) (hmono : Monotone a)
    (hbdd : ∃ M : ℝ, ∀ n : ℕ, |a n| ≤ M) :
    ∃ L : ℝ, RealSeqConvergesTo a L := by
  sorry
