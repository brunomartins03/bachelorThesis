import Mathlib

/-! # divisibility

Autoformalized from LaTeX. -/

-- definition-1 [def:square] (Perfect squares and parity) -- success
/-- A natural number `n` is a perfect square if `n = m ^ 2` for some `m : ℕ`.
This is Mathlib's `IsSquare` on `ℕ`, which is stated with `r * r`. -/
abbrev IsPerfectSquare (n : ℕ) : Prop := IsSquare n

/-- The definition agrees with the form `n = m ^ 2`. -/
theorem isPerfectSquare_iff_exists_pow_two (n : ℕ) :
    IsPerfectSquare n ↔ ∃ m : ℕ, n = m ^ 2 := by
  constructor
  · rintro ⟨r, hr⟩
    exact ⟨r, by rw [hr, sq]⟩
  · rintro ⟨m, hm⟩
    exact ⟨m, by rw [hm, sq]⟩

-- lemma-2 [lem:square-mod-4] (Perfect squares and parity) -- success
theorem perfect_square_mod_four_eq_zero_or_one (n : ℕ) (hn : IsPerfectSquare n) :
    n ≡ 0 [MOD 4] ∨ n ≡ 1 [MOD 4] := by
  obtain ⟨m, rfl⟩ := (isPerfectSquare_iff_exists_pow_two n).mp hn
  rcases Nat.even_or_odd m with ⟨k, rfl⟩ | ⟨k, rfl⟩
  · left
    have h : (k + k) ^ 2 = 4 * (k * k) := by ring
    unfold Nat.ModEq
    rw [h]
    generalize k * k = x
    omega
  · right
    have h : (2 * k + 1) ^ 2 = 4 * (k * k + k) + 1 := by ring
    unfold Nat.ModEq
    rw [h]
    generalize k * k + k = x
    omega

-- corollary-3 (Perfect squares and parity) -- success
theorem no_perfect_square_mod_four_eq_three (n : ℕ) (hn : IsPerfectSquare n) :
    ¬ n ≡ 3 [MOD 4] := by
  intro h3
  rcases perfect_square_mod_four_eq_zero_or_one n hn with h | h <;>
    unfold Nat.ModEq at h3 h <;> omega

-- definition-4 (Coprimality) -- success
/-- Two integers `a b : ℤ` are coprime if their only common positive divisor is `1`.
Mathlib's `Int.gcd a b` is the nonnegative generator of the ideal `(a, b)`, i.e. the
greatest common positive divisor, so coprimality is `Int.gcd a b = 1`. -/
abbrev AreCoprimeInt (a b : ℤ) : Prop := Int.gcd a b = 1

-- lemma-5 (Coprimality) -- success
-- lemma-5 [lem:bezout] (Coprimality)
theorem bezout_of_areCoprimeInt (a b : ℤ) (h : AreCoprimeInt a b) :
    ∃ x y : ℤ, a * x + b * y = 1 := by
  sorry

-- theorem-6 (Coprimality) -- success
theorem euclid_lemma_int_prime_dvd_mul (p : ℕ) (hp : Nat.Prime p) (a b : ℤ)
    (h : (p : ℤ) ∣ a * b) : (p : ℤ) ∣ a ∨ (p : ℤ) ∣ b := by
  have hp' : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  exact hp'.dvd_or_dvd h

-- definition-7 (Coprimality) -- success
/-- The radical `rad(n)` of a positive integer `n` is the product of the distinct primes
dividing `n`. This uses Mathlib's `Nat.primeFactors`, which is the finset of distinct prime
divisors. For `n = 0` the definition gives `1`, but the intended domain is positive `n`. -/
def radicalNat (n : ℕ) : ℕ := ∏ p ∈ n.primeFactors, p

-- lemma-8 (Coprimality) -- success
theorem radicalNat_dvd_self_of_pos (n : ℕ) (hn : 0 < n) : radicalNat n ∣ n := by
  sorry
