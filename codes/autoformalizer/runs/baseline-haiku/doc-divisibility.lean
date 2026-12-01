import Mathlib

/-! # divisibility

Autoformalized from LaTeX. -/

-- definition-1 [def:square] (Perfect squares and parity) -- success
/-- A natural number `n` is a perfect square if `n = m ^ 2` for some `m : ℕ`.
This is Mathlib's `IsSquare` on `ℕ`; see `isPerfectSquare_iff_exists_sq` for the `m ^ 2` form. -/
def IsPerfectSquare (n : ℕ) : Prop := IsSquare n

theorem isPerfectSquare_iff_exists_sq (n : ℕ) :
    IsPerfectSquare n ↔ ∃ m : ℕ, n = m ^ 2 := by
  unfold IsPerfectSquare
  constructor
  · rintro ⟨r, hr⟩
    exact ⟨r, by rw [hr, sq]⟩
  · rintro ⟨m, hm⟩
    exact ⟨m, by rw [hm, sq]⟩

-- lemma-2 [lem:square-mod-4] (Perfect squares and parity) -- success
theorem perfect_square_mod_four (n : ℕ) (hn : IsPerfectSquare n) :
    n % 4 = 0 ∨ n % 4 = 1 := by
  sorry

-- corollary-3 (Perfect squares and parity) -- success
theorem no_perfect_square_three_mod_four (n : ℕ) (hn : n % 4 = 3) :
    ¬ IsPerfectSquare n := by
  sorry

-- definition-4 (Coprimality) -- success
/-- Two integers `a b : ℤ` are coprime if their only common positive divisor is `1`.
We take Mathlib's gcd-based notion `Int.gcd a b = 1` as the definition; the equivalence
with the "only common positive divisor is `1`" formulation is proved below. -/
def AreCoprimeInt (a b : ℤ) : Prop := Int.gcd a b = 1

theorem areCoprimeInt_iff_forall_pos_dvd (a b : ℤ) :
    AreCoprimeInt a b ↔ ∀ d : ℤ, 0 < d → d ∣ a → d ∣ b → d = 1 := by
  unfold AreCoprimeInt
  constructor
  · intro h d hd hda hdb
    have h1 : d ∣ (Int.gcd a b : ℤ) := by
      rw [Int.gcd_eq_gcd_ab]
      exact dvd_add (dvd_mul_of_dvd_left hda _) (dvd_mul_of_dvd_left hdb _)
    rw [h] at h1
    exact Int.eq_one_of_dvd_one hd.le (by exact_mod_cast h1)
  · intro h
    by_cases hg : Int.gcd a b = 0
    · have ha : a = 0 := (Int.gcd_eq_zero_iff.mp hg).1
      have hb : b = 0 := (Int.gcd_eq_zero_iff.mp hg).2
      have h2 := h 2 (by norm_num) (by rw [ha]; exact dvd_zero 2) (by rw [hb]; exact dvd_zero 2)
      norm_num at h2
    · have hpos : (0:ℤ) < (Int.gcd a b : ℤ) := by
        exact_mod_cast Nat.pos_of_ne_zero hg
      have h3 := h (Int.gcd a b : ℤ) hpos (Int.gcd_dvd_left a b) (Int.gcd_dvd_right a b)
      exact_mod_cast h3

-- lemma-5 (Coprimality) -- success
theorem bezout_lemma_coprime_int (a b : ℤ) (h : AreCoprimeInt a b) :
    ∃ x y : ℤ, a * x + b * y = 1 := by
  sorry

-- theorem-6 (Coprimality) -- success
theorem euclid_lemma_int_prime_dvd_mul (p : ℕ) (hp : Nat.Prime p) (a b : ℤ)
    (h : (p : ℤ) ∣ a * b) :
    (p : ℤ) ∣ a ∨ (p : ℤ) ∣ b := by
  sorry

-- definition-7 (Coprimality) -- success
/-- The radical `rad n` of a natural number `n`: the product of the distinct primes dividing `n`.
It is defined via Mathlib's `Nat.primeFactors`, which is the finset of distinct prime divisors.
The definition is meant for positive `n`; for `n = 0` it gives `1` because `Nat.primeFactors 0 = ∅`. -/
def primeRadical (n : ℕ) : ℕ := ∏ p ∈ n.primeFactors, p

-- lemma-8 (Coprimality) -- success
theorem primeRadical_dvd_self_of_pos (n : ℕ) (hn : 0 < n) :
    primeRadical n ∣ n := by
  sorry
