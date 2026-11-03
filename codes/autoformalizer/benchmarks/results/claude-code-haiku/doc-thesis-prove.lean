import Mathlib

/-! # main

Autoformalized from LaTeX. -/

-- lemma-1 [lem:inverse-unique] (Groups > Basic facts) -- success
theorem group_eq_inv_of_mul_eq_one {G : Type*} [Group G] (a b : G)
    (h : a * b = 1) : b = a⁻¹ := by
  have h2 : a⁻¹ * (a * b) = a⁻¹ * 1 := by rw [h]
  rw [← mul_assoc, inv_mul_cancel, one_mul, mul_one] at h2
  exact h2

-- lemma-2 (Groups > Basic facts) -- success
theorem group_inv_mul_rev_basic {G : Type*} [Group G] (a b : G) :
    (a * b)⁻¹ = b⁻¹ * a⁻¹ := by
  have h : (a * b) * (b⁻¹ * a⁻¹) = 1 := by
    simp [mul_assoc]
  exact (group_eq_inv_of_mul_eq_one (a * b) (b⁻¹ * a⁻¹) h).symm

-- definition-3 (Groups > Exponent two) -- success
/-- A group `G` has exponent two if `g ^ 2 = 1` for every `g ∈ G`. -/
def HasExponentTwoGroup (G : Type*) [Group G] : Prop :=
  ∀ g : G, g ^ 2 = 1

-- proposition-4 [prop:exp-two-abelian] (Groups > Exponent two) -- success
theorem exponent_two_group_is_comm {G : Type*} [Group G] (hG : HasExponentTwoGroup G) :
    ∀ a b : G, a * b = b * a := by
  intro a b
  have hinv : ∀ g : G, g = g⁻¹ := by
    intro g
    have hg : g * g = 1 := by
      have h2 := hG g
      rw [pow_two] at h2
      exact h2
    exact group_eq_inv_of_mul_eq_one g g hg
  calc a * b = (a * b)⁻¹ := hinv (a * b)
    _ = b⁻¹ * a⁻¹ := group_inv_mul_rev_basic a b
    _ = b * a := by rw [← hinv a, ← hinv b]

-- theorem-5 (Groups > Finite groups) -- success
-- theorem (Lagrange) (Groups > Finite groups)
theorem card_subgroup_dvd_card_of_finite_group {G : Type*} [Group G] [Fintype G]
    (H : Subgroup G) [Fintype H] :
    Fintype.card H ∣ Fintype.card G := by
  sorry

-- theorem-6 (Groups > Finite groups) -- success
theorem exponent_two_finite_group_card_is_power_of_two {G : Type*} [Group G] [Fintype G]
    (hG : HasExponentTwoGroup G) :
    ∃ n : ℕ, Fintype.card G = 2 ^ n := by
  sorry

-- definition-7 (Sequences of real numbers) -- success
/-- A real sequence `a` converges to `L`. This is Mathlib's `Filter.Tendsto` along `atTop`
(the ε–N definition is recorded as `seqConvergesToReal_iff_epsilon_N`). -/
def SeqConvergesToReal (a : ℕ → ℝ) (L : ℝ) : Prop :=
  Filter.Tendsto a Filter.atTop (nhds L)

/-- The ε–N characterization: for every `ε > 0` there is `N` such that `|a n - L| < ε`
for all `n ≥ N`. -/
theorem seqConvergesToReal_iff_epsilon_N (a : ℕ → ℝ) (L : ℝ) :
    SeqConvergesToReal a L ↔
      ∀ ε : ℝ, ε > 0 → ∃ N : ℕ, ∀ n : ℕ, n ≥ N → |a n - L| < ε := by
  unfold SeqConvergesToReal
  rw [Metric.tendsto_atTop]
  simp only [Real.dist_eq]

-- lemma-8 (Sequences of real numbers) -- success
-- lemma (Sequences of real numbers): limits of real sequences are unique
theorem seqConvergesToReal_limit_unique (a : ℕ → ℝ) (L M : ℝ)
    (hL : SeqConvergesToReal a L) (hM : SeqConvergesToReal a M) :
    L = M := by
  unfold SeqConvergesToReal at hL hM
  exact tendsto_nhds_unique hL hM

-- theorem-9 (Sequences of real numbers) -- success
theorem seqConvergesToReal_add_limit (a b : ℕ → ℝ) (L M : ℝ)
    (hL : SeqConvergesToReal a L) (hM : SeqConvergesToReal b M) :
    SeqConvergesToReal (fun n => a n + b n) (L + M) := by
  unfold SeqConvergesToReal at hL hM ⊢
  exact hL.add hM

-- theorem-10 (Sequences of real numbers) -- success
/-- Every bounded, non-decreasing real sequence converges. -/
theorem seqConvergesToReal_monotone_bounded_converges (a : ℕ → ℝ)
    (hmono : Monotone a)
    (hbdd : ∃ M : ℝ, ∀ n : ℕ, |a n| ≤ M) :
    ∃ L : ℝ, SeqConvergesToReal a L := by
  sorry
