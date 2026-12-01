import Mathlib

/-! # main

Autoformalized from LaTeX. -/

-- lemma-1 [lem:inverse-unique] (Groups > Basic facts) -- success
theorem group_mul_eq_one_imp_eq_inv {G : Type*} [Group G] :
    ∀ a b : G, a * b = 1 → b = a⁻¹ := by
  sorry

-- lemma-2 (Groups > Basic facts) -- success
-- lemma-2 [lem:inverse-mul] (Groups > Basic facts)
theorem mul_inv_rev_eq_inv_mul_inv {G : Type*} [Group G] :
    ∀ a b : G, (a * b)⁻¹ = b⁻¹ * a⁻¹ := by
  sorry

-- definition-3 (Groups > Exponent two) -- success
/-- A group `G` has exponent two if `g ^ 2 = 1` for every `g : G`. -/
def HasExponentTwo (G : Type*) [Group G] : Prop :=
  ∀ g : G, g ^ 2 = 1

-- proposition-4 [prop:exp-two-abelian] (Groups > Exponent two) -- success
theorem hasExponentTwo_imp_comm {G : Type*} [Group G] (h : HasExponentTwo G) :
    ∀ a b : G, a * b = b * a := by
  sorry

-- theorem-5 (Groups > Finite groups) -- success
theorem lagrange_card_subgroup_dvd {G : Type*} [Group G] [Fintype G]
    (H : Subgroup G) [Fintype H] :
    Fintype.card H ∣ Fintype.card G := by
  sorry

-- theorem-6 (Groups > Finite groups) -- success
theorem hasExponentTwo_finite_card_eq_two_pow {G : Type*} [Group G] [Fintype G]
    (h : HasExponentTwo G) :
    ∃ k : ℕ, Fintype.card G = 2 ^ k := by
  sorry

-- definition-7 (Sequences of real numbers) -- success
/-- A real sequence `a : ℕ → ℝ` converges to `L : ℝ` if it tends to `L` along `atTop`
in the standard topology on `ℝ`. This is the Mathlib notion of convergence, which is
equivalent to the ε–N definition: for every `ε > 0` there is `N` with `|a n - L| < ε`
for all `n ≥ N`. -/
def RealSeqConverges (a : ℕ → ℝ) (L : ℝ) : Prop :=
  Filter.Tendsto a Filter.atTop (nhds L)

-- lemma-8 (Sequences of real numbers) -- success
theorem realSeqConverges_unique_limit :
    ∀ (a : ℕ → ℝ) (L M : ℝ),
      RealSeqConverges a L → RealSeqConverges a M → L = M := by
  sorry

-- theorem-9 (Sequences of real numbers) -- success
theorem realSeqConverges_add_of_converges :
    ∀ (a b : ℕ → ℝ) (L M : ℝ),
      RealSeqConverges a L → RealSeqConverges b M →
        RealSeqConverges (fun n => a n + b n) (L + M) := by
  sorry

-- theorem-10 (Sequences of real numbers) -- success
theorem realSeq_monotone_bounded_converges :
    ∀ a : ℕ → ℝ, Monotone a → (∃ C : ℝ, ∀ n : ℕ, |a n| ≤ C) →
      ∃ L : ℝ, RealSeqConverges a L := by
  sorry
