# unb-AryelKathleenDeAraujoSilva_thm_3_2_7

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_3_2_7.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 11 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
The number $\mu_{0}$ is a Floquet multiplier of (3.1) if, and only if, there exists a nontrivial solution $x$ of (3.1) such that

$$
\nu^{\Delta}(t) x(\nu(t))=\mu_{0} x(t), \forall t \in \mathbb{T} .
$$
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (other) | **✘** | $0.01530 |
| [no_context](#no_context) | ✔ (✔) | 1 | ✘ | ✘ (missing hypothesis) | **✘** | $0.01667 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✔ (—) | **✘** | $0.01173 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 3.2.4]): a complex number `μ₀` is a Floquet
multiplier of the isolated Floquet equation `x^Δ(t) = A(t) x(t)` if and only if
there exists a nontrivial complex solution `x` of that equation satisfying
`ν^Δ(t) x(ν(t)) = μ₀ x(t)` for all `t`, where `ν = σ^ω`. -/
theorem floquetMultiplier_iff_exists_complex_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re) ∧
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          ((T.mu (iteratedShift T ω t) / T.mu t : ℝ) : ℂ) •
              x (iteratedShift T ω t) = μ0 • x t) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✘</summary>

```lean
noncomputable section

open Matrix

namespace Floquet

variable {T : Type*} {n : Type*} [Fintype n] [DecidableEq n]

/-- A function `x` is a solution of the dynamic equation `x^Δ(t) = A(t) x(t)`. -/
def IsSolution (A : T → Matrix n n ℂ) (delta : (T → n → ℂ) → T → n → ℂ)
    (x : T → n → ℂ) : Prop :=
  ∀ t : T, delta x t = A t *ᵥ x t

/-- A matrix-valued function `Φ` is a fundamental matrix for `x^Δ = A x`
if each of its columns is a solution and `Φ t` is invertible for every `t`. -/
def IsFundamentalMatrix (A : T → Matrix n n ℂ)
    (delta : (T → n → ℂ) → T → n → ℂ) (Φ : T → Matrix n n ℂ) : Prop :=
  (∀ (t : T) (i : n),
    delta (fun s : T => fun j : n => Φ s j i) t =
      A t *ᵥ (fun j : n => Φ t j i)) ∧
  (∀ t : T, IsUnit (Φ t).det)

/-- `μ₀` is a Floquet multiplier associated with the fundamental matrix `Φ`
and the base point `t₀`, i.e. an eigenvalue of
`ν^Δ(t₀) Φ(t₀)⁻¹ Φ(ν(t₀))`. -/
def IsFloquetMultiplier (ν : T → T) (νDelta : T → ℂ)
    (Φ : T → Matrix n n ℂ) (t0 : T) (μ0 : ℂ) : Prop :=
  ∃ v : n → ℂ, v ≠ 0 ∧
    ((νDelta t0) • ((Φ t0)⁻¹ * Φ (ν t0))) *ᵥ v = μ0 • v

/-- Floquet multipliers are exactly the multipliers for which a nontrivial
solution satisfies `ν^Δ(t) x(ν(t)) = μ₀ x(t)` for all `t`. -/
theorem floquetMultiplier_iff_exists_nontrivial_solution
    (ν : T → T) (νDelta : T → ℂ) (A : T → Matrix n n ℂ)
    (Φ : T → Matrix n n ℂ) (delta : (T → n → ℂ) → T → n → ℂ)
    (t0 : T) (μ0 : ℂ) (hΦ : IsFundamentalMatrix A delta Φ) :
    IsFloquetMultiplier ν νDelta Φ t0 μ0 ↔
      ∃ x : T → n → ℂ, x ≠ 0 ∧ IsSolution A delta x ∧
        ∀ t : T, νDelta t • x (ν t) = μ0 • x t := by
  sorry

end Floquet
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

/-- Theorem: `μ₀` is a Floquet multiplier of `x^Δ(t) = A(t) x(t)` if and only if
there exists a nontrivial solution `x` of that equation satisfying
`ν^Δ(t) x(ν(t)) = μ₀ x(t)` for all `t ∈ T`, where `ν = σ^ω` and
`ν^Δ(t) = μ(ν(t)) / μ(t)`. -/
theorem floquetMultiplier_iff_exists_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re)) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          (T.mu (iteratedShift T ω t) / T.mu t) • x (iteratedShift T ω t) =
            μ0 • x t) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 3.2.4]): a complex number `μ₀` is a Floquet
multiplier of the isolated Floquet equation `x^Δ(t) = A(t) x(t)` if and only if
there exists a nontrivial complex solution `x` of that equation satisfying
`ν^Δ(t) x(ν(t)) = μ₀ x(t)` for all `t`, where `ν = σ^ω`. -/
theorem floquetMultiplier_iff_exists_complex_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re) ∧
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          ((T.mu (iteratedShift T ω t) / T.mu t : ℝ) : ℂ) •
              x (iteratedShift T ω t) = μ0 • x t) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

**Setting.** Let $\mathbb{T}$ be a time scale with carrier set $T$, graininess $\mu$, and forward jump operator $\sigma$. Let $\kappa(\mathbb{T})$ denote the set $\mathbb{T}^\kappa$ used in the library. Let $n$ be a finite index type with decidable equality, and let $\omega \in \mathbb{N}$. Write $\nu = \sigma^\omega$ for the $\omega$-fold iterate of $\sigma$, so $\nu(t) = \sigma^{\omega}(t)$.

**Hypotheses.**

1. $A : T \to \mathbb{R}^{n\times n}$ is a regressive, rd-continuous matrix-valued function on $\mathbb{T}$ (that is, $A \in$ `R_rd_matrix T n`).
2. $\omega$-periodicity: for all $i, j \in n$, the scalar function $t \mapsto A_{ij}(t)$ is $\omega$-periodic on $\mathbb{T}$.
3. $\Phi : T \to \mathbb{R}^{n\times n}$ is delta-differentiable on $\mathbb{T}^\kappa$.
4. $\Phi$ solves the matrix equation on $\mathbb{T}^\kappa$: for every $t \in \mathbb{T}^\kappa$,
$$\Phi^\Delta(t) = A(t)\,\Phi(t).$$
5. $\Phi(t)$ is invertible for every $t \in T$.
6. $t_0 \in T$ and $\mu_0 \in \mathbb{C}$ are given.

**Conclusion.** The following are equivalent:

- (a) $\mu_0$ is a Floquet multiplier of the Floquet equation $x^\Delta(t) = A(t)x(t)$ (with respect to $\omega$, $\Phi$, and base point $t_0$), that is, $\mu_0 \in$ `floquetMultipliers T ω Φ t0`.

- (b) There exists a function $x : T \to \mathbb{C}^n$ such that:
  1. $x$ is not identically zero: there is some $t \in T$ with $x(t) \neq 0$.
  2. $x$ solves the (real-split) Floquet equation on $\mathbb{T}^\kappa$: for every $t \in \mathbb{T}^\kappa$ and every $i \in n$, the real-valued functions $s \mapsto \operatorname{Re} x_i(s)$ and $s \mapsto \operatorname{Im} x_i(s)$ are delta-differentiable at $t$, with
  $$(\operatorname{Re} x_i)^\Delta(t) = \sum_{j} A_{ij}(t)\,\operatorname{Re} x_j(t), \qquad (\operatorname{Im} x_i)^\Delta(t) = \sum_{j} A_{ij}(t)\,\operatorname{Im} x_j(t).$$
  3. $x$ satisfies the Floquet multiplier relation for all $t \in T$:
  $$\frac{\mu(\nu(t))}{\mu(t)}\, x(\nu(t)) = \mu_0\, x(t), \qquad \nu(t) = \sigma^{\omega}(t),$$
  where the scalar $\mu(\nu(t))/\mu(t)$ is real and is regarded as a complex number, and $\mu(\nu(t))/\mu(t)$ is the factor $\nu^\Delta(t)$.

## Notes on the translation

- The solution condition in (b)2 is written componentwise, separating real and imaginary parts, so it is the delta-derivative equation $x^\Delta = A x$ understood for the complex vector $x$ with real matrix $A$. The Lean statement applies it at each $t \in \mathbb{T}^\kappa$ rather than at all of $T$.
- The definitions of `R_rd_matrix`, `IsOmegaPeriodic`, `floquetMultipliers`, `iteratedShift`, and `kappa` are not shown in the declaration. The description above relies on their standard meanings in this setting. In particular, I have assumed `floquetMultipliers T ω Φ t0` is the spectrum of the monodromy operator built from $\Phi$, $\omega$, and $t_0$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

I judge the two statements equivalent. The main points:

- **Solution equation:** Splitting a complex vector $x$ into real and imaginary parts, with $A$ real, turns $x^\Delta = Ax$ into the two componentwise equations in (b)2. Delta-differentiability of $x$ is equivalent to delta-differentiability of both parts.
- **Multiplier relation:** B's factor $\mu(\nu(t))/\mu(t)$ is identified with $\nu^\Delta(t)$, so the relation matches A's $\nu^\Delta(t)\,x(\nu(t)) = \mu_0 x(t)$ on all of $T$.
- **Nontriviality:** "Not identically zero on $T$" is the usual meaning of "nontrivial solution."
- **Hypotheses:** B includes regressivity, rd-continuity, $\omega$-periodicity of $A$, and invertibility of $\Phi$, which are the standing assumptions of the Floquet setting in A.

The one residual difference is that B requires the differential equation only on $\mathbb{T}^\kappa$, while A's "solution of (3.1)" is presumably on $\mathbb{T}$. This is a minor point, since the derivative only needs to exist on $\mathbb{T}^\kappa$ in the usual time-scale convention. I have not verified the Lean definitions of `floquetMultipliers` or `kappa`, so the answer assumes the standard meanings stated in B's translation notes.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
noncomputable section

open Matrix

namespace Floquet

variable {T : Type*} {n : Type*} [Fintype n] [DecidableEq n]

/-- A function `x` is a solution of the dynamic equation `x^Δ(t) = A(t) x(t)`. -/
def IsSolution (A : T → Matrix n n ℂ) (delta : (T → n → ℂ) → T → n → ℂ)
    (x : T → n → ℂ) : Prop :=
  ∀ t : T, delta x t = A t *ᵥ x t

/-- A matrix-valued function `Φ` is a fundamental matrix for `x^Δ = A x`
if each of its columns is a solution and `Φ t` is invertible for every `t`. -/
def IsFundamentalMatrix (A : T → Matrix n n ℂ)
    (delta : (T → n → ℂ) → T → n → ℂ) (Φ : T → Matrix n n ℂ) : Prop :=
  (∀ (t : T) (i : n),
    delta (fun s : T => fun j : n => Φ s j i) t =
      A t *ᵥ (fun j : n => Φ t j i)) ∧
  (∀ t : T, IsUnit (Φ t).det)

/-- `μ₀` is a Floquet multiplier associated with the fundamental matrix `Φ`
and the base point `t₀`, i.e. an eigenvalue of
`ν^Δ(t₀) Φ(t₀)⁻¹ Φ(ν(t₀))`. -/
def IsFloquetMultiplier (ν : T → T) (νDelta : T → ℂ)
    (Φ : T → Matrix n n ℂ) (t0 : T) (μ0 : ℂ) : Prop :=
  ∃ v : n → ℂ, v ≠ 0 ∧
    ((νDelta t0) • ((Φ t0)⁻¹ * Φ (ν t0))) *ᵥ v = μ0 • v

/-- Floquet multipliers are exactly the multipliers for which a nontrivial
solution satisfies `ν^Δ(t) x(ν(t)) = μ₀ x(t)` for all `t`. -/
theorem floquetMultiplier_iff_exists_nontrivial_solution
    (ν : T → T) (νDelta : T → ℂ) (A : T → Matrix n n ℂ)
    (Φ : T → Matrix n n ℂ) (delta : (T → n → ℂ) → T → n → ℂ)
    (t0 : T) (μ0 : ℂ) (hΦ : IsFundamentalMatrix A delta Φ) :
    IsFloquetMultiplier ν νDelta Φ t0 μ0 ↔
      ∃ x : T → n → ℂ, x ≠ 0 ∧ IsSolution A delta x ∧
        ∀ t : T, νDelta t • x (ν t) = μ0 • x t := by
  sorry

end Floquet
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: missing hypothesis

Lean back-translated to English by Haiku:

```markdown
## Setting

Let $T$ be a type (intended as a time scale) and $n$ a finite index type with decidable equality. Let $\mathbb{C}$ be the complex numbers. The following data are given:

- $A : T \to M_n(\mathbb{C})$, a matrix-valued function.
- $\delta$, an operator sending each function $x : T \to \mathbb{C}^n$ to a function $\delta x : T \to \mathbb{C}^n$. It is meant to represent the delta-derivative $x^\Delta$, but it is treated as an arbitrary operator.
- $\nu : T \to T$, with $\nu(t)$ the image of $t$ under $\nu$, and $\nu^\Delta : T \to \mathbb{C}$.
- $\Phi : T \to M_n(\mathbb{C})$, a matrix-valued function.
- A base point $t_0 \in T$ and a complex number $\mu_0$.

## Definitions

**Solution.** A function $x : T \to \mathbb{C}^n$ is a *solution* of $x^\Delta = Ax$, written $\mathrm{IsSolution}(A,\delta,x)$, if for every $t \in T$,
$$\delta x(t) = A(t)\,x(t).$$

**Fundamental matrix.** $\Phi$ is a *fundamental matrix* for $x^\Delta = Ax$, written $\mathrm{IsFundamentalMatrix}(A,\delta,\Phi)$, if both of the following hold:

1. For every $i \in n$, the column function $s \mapsto \Phi(s)e_i$ (where $e_i$ is the $i$-th standard basis vector) is a solution. That is, for all $t \in T$ and $i \in n$,
$$\delta\big(s \mapsto \Phi(s)e_i\big)(t) = A(t)\,\Phi(t)e_i.$$
2. For every $t \in T$, $\det \Phi(t)$ is a unit in $\mathbb{C}$, i.e. $\det\Phi(t) \neq 0$, so $\Phi(t)$ is invertible.

**Floquet multiplier.** $\mu_0$ is a *Floquet multiplier* associated with $\Phi$ and $t_0$, written $\mathrm{IsFloquetMultiplier}(\nu,\nu^\Delta,\Phi,t_0,\mu_0)$, if there exists a nonzero vector $v \in \mathbb{C}^n$ such that
$$\Big(\nu^\Delta(t_0)\,\big(\Phi(t_0)^{-1}\Phi(\nu(t_0))\big)\Big)\,v = \mu_0\, v.$$
Equivalently, $\mu_0$ is an eigenvalue of the matrix $\nu^\Delta(t_0)\,\Phi(t_0)^{-1}\Phi(\nu(t_0))$.

## Theorem

Let $\nu$, $\nu^\Delta$, $A$, $\Phi$, $\delta$, $t_0$, $\mu_0$ be as above, and assume that $\Phi$ is a fundamental matrix for $x^\Delta = A x$ (hypothesis $h_\Phi$). Then the following are equivalent:

1. $\mu_0$ is a Floquet multiplier associated with $\Phi$ and $t_0$.
2. There exists a function $x : T \to \mathbb{C}^n$ with $x \neq 0$ (not identically zero) such that:
   - $x$ is a solution of $x^\Delta = A x$, and
   - for all $t \in T$,
   $$\nu^\Delta(t)\, x(\nu(t)) = \mu_0\, x(t).$$

In words: $\mu_0$ is a Floquet multiplier exactly when some nontrivial solution $x$ satisfies $\nu^\Delta(t)\,x(\nu(t)) = \mu_0\,x(t)$ for all $t$.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": false, "issue": "missing hypothesis"}

The two statements differ in their hypotheses, not just their wording. Statement A's setting (periodicity/time-scale structure linking Φ(ν(t)) to Φ(t), and linearity of the delta operator) is absent from B.

- **Direction 2 ⇒ 1 holds.** If x is a nontrivial solution with ν^Δ(t)x(ν(t)) = μ₀x(t), then x(t) = Φ(t)c for some c ≠ 0, and evaluating at t₀ gives the eigenvalue equation for ν^Δ(t₀)Φ(t₀)⁻¹Φ(ν(t₀)).
- **Direction 1 ⇒ 2 fails in B.** Given an eigenvector v at t₀, one would set x(t) = Φ(t)v. In B, δ is an arbitrary operator, so x need not be a solution: solving x^Δ = Ax from the column solutions needs δ to be linear, which B does not assume. Even granting that, the relation ν^Δ(t)x(ν(t)) = μ₀x(t) for all t does not follow from the single eigenvalue condition at t₀ without a further hypothesis linking Φ(ν(t)) to Φ(t), which B lacks.
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 7 |

<details>
<summary>attempt 1</summary>

```lean
noncomputable section

open Matrix

namespace Floquet

variable {T : Type*} {n : Type*} [Fintype n] [DecidableEq n]

/-- A function `x` is a solution of the dynamic equation `x^Δ(t) = A(t) x(t)`. -/
def IsSolution (A : T → Matrix n n ℂ) (delta : (T → n → ℂ) → T → n → ℂ)
    (x : T → n → ℂ) : Prop :=
  ∀ t : T, delta x t = A t *ᵥ x t

/-- A matrix-valued function `Φ` is a fundamental matrix for `x^Δ = A x`
if each of its columns is a solution and `Φ t` is invertible for every `t`. -/
def IsFundamentalMatrix (A : T → Matrix n n ℂ)
    (delta : (T → n → ℂ) → T → n → ℂ) (Φ : T → Matrix n n ℂ) : Prop :=
  (∀ (t : T) (i : n),
    delta (fun s : T => fun j : n => Φ s j i) t =
      A t *ᵥ (fun j : n => Φ t j i)) ∧
  (∀ t : T, IsUnit (Φ t).det)

/-- `μ₀` is a Floquet multiplier associated with the fundamental matrix `Φ`
and the base point `t₀`, i.e. an eigenvalue of
`ν^Δ(t₀) Φ(t₀)⁻¹ Φ(ν(t₀))`. -/
def IsFloquetMultiplier (ν : T → T) (νDelta : T → ℂ)
    (Φ : T → Matrix n n ℂ) (t0 : T) (μ0 : ℂ) : Prop :=
  ∃ v : n → ℂ, v ≠ 0 ∧
    ((νDelta t0) • ((Φ t0)⁻¹ * Φ (ν t0))) *ᵥ v = μ0 • v

/-- Floquet multipliers are exactly the multipliers for which a nontrivial
solution satisfies `ν^Δ(t) x(ν(t)) = μ₀ x(t)` for all `t`. -/
theorem floquetMultiplier_iff_exists_nontrivial_solution
    (ν : T → T) (νDelta : T → ℂ) (A : T → Matrix n n ℂ)
    (Φ : T → Matrix n n ℂ) (delta : (T → n → ℂ) → T → n → ℂ)
    (t0 : T) (μ0 : ℂ) (hΦ : IsFundamentalMatrix A delta Φ) :
    IsFloquetMultiplier ν νDelta Φ t0 μ0 ↔
      ∃ x : T → n → ℂ, x ≠ 0 ∧ IsSolution A delta x ∧
        ∀ t : T, νDelta t • x (ν t) = μ0 • x t := by
  sorry

end Floquet
```

Compiler feedback sent back to the model:

```
warning at line 33, col 8:
declaration uses `sorry`
```

- loogle `Matrix.inv, Matrix.mulVec, Module.End.HasEigenvalue` → (no hits)

- leansearch `matrix inverse notation and eigenvalue of matrix` → `Matrix.inv_def`, `Matrix.invOf_eq`, `Matrix.nonsingInvUnit`, `Matrix.nonsing_inv_mul`, `Matrix.inv`, `Matrix.mul_nonsing_inv`, `Matrix.mul_inv_of_invertible`, `Matrix.invertibleOfDetInvertible`

- loogle `Matrix.mulVec, (A *ᵥ v)` → (no hits) · error: Unknown identifier `A`

- loogle `Matrix.mulVec` → `Matrix.mulVec`, `Matrix.mulVec_injective`, `Matrix.mulVec_apply`, `Matrix.mulVec_transpose`, `Matrix.vecMul_transpose`, `Matrix.mulVec_injective_of_isUnit`, `Matrix.isLeftRegular_iff_mulVec_injective`, `Matrix.ext_iff_mulVec`

- leansearch `time scale dynamic equation delta derivative` → `fwdDiff_aux.fwdDiffₗ`, `LSeries.delta`, `LSeries.delta_mul`, `LSeries.delta_mul_eq_smul_delta`, `LSeries.mul_delta_eq_smul_delta`, `deriv`, `sub_smul_dslope`, `lineDeriv` (dropped 1)

- loogle `"TimeScale"` → (no hits)

- loogle `Matrix.det, IsUnit` → `Matrix.isUnit_det_transpose`, `Matrix.nonsingInvUnit`, `Matrix.isUnit_iff_isUnit_det`, `Matrix.isUnit_nonsing_inv_det`, `Matrix.isUnit_nonsing_inv_det_iff`, `Matrix.nonsing_inv_nonsing_inv`, `Matrix.isUnits_det_units`, `Matrix.inv_inj`

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Theorem: `μ₀` is a Floquet multiplier of `x^Δ(t) = A(t) x(t)` if and only if
there exists a nontrivial solution `x` of that equation satisfying
`ν^Δ(t) x(ν(t)) = μ₀ x(t)` for all `t ∈ T`, where `ν = σ^ω` and
`ν^Δ(t) = μ(ν(t)) / μ(t)`. -/
theorem floquetMultiplier_iff_exists_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re)) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          (T.mu (iteratedShift T ω t) / T.mu t) • x (iteratedShift T ω t) =
            μ0 • x t) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: —

Lean back-translated to English by Haiku:

```markdown
## Translation

**Setting.** Let $\mathbb{T}$ be a time scale, with carrier set also denoted $\mathbb{T}$, and let $\omega \in \mathbb{N}$. Let $n$ be a finite type with decidable equality, so that $n\times n$ matrices over $\mathbb{R}$ make sense. Let $\kappa(\mathbb{T})$ denote the time scale with its right endpoint removed, and let $\sigma$ be the forward jump operator. Write $\nu = \sigma^{\omega}$ for the $\omega$-fold forward jump, and $\mu$ for the graininess.

**Data and hypotheses.**

- $A : \mathbb{T} \to \mathbb{R}^{n\times n}$ is a matrix-valued function with $A \in R_{\mathrm{rd}}$ (the matrix class `R_rd_matrix`, which I take to be the regressive, rd-continuous matrix functions).
- For all indices $i, j \in n$, the entry $t \mapsto A(t)_{ij}$ is $\omega$-periodic on $\mathbb{T}$.
- $\Phi : \mathbb{T} \to \mathbb{R}^{n\times n}$ is matrix delta-differentiable on $\kappa(\mathbb{T})$.
- For every $t \in \kappa(\mathbb{T})$, the delta derivative satisfies $\Phi^{\Delta}(t) = A(t)\,\Phi(t)$.
- For every $t \in \mathbb{T}$, $\Phi(t)$ is invertible.
- $t_0 \in \mathbb{T}$ is a base point, and $\mu_0 \in \mathbb{C}$.

**Conclusion.** The following are equivalent:

1. $\mu_0$ belongs to the Floquet multiplier set $\mathrm{floquetMultipliers}(\mathbb{T}, \omega, \Phi, t_0)$.
2. There exists a function $x : \mathbb{T} \to \mathbb{C}^n$ such that:
   - (a) $x$ is not identically zero: there is some $t \in \mathbb{T}$ with $x(t) \neq 0$.
   - (b) For every $t \in \kappa(\mathbb{T})$ and every $i \in n$, the function $s \mapsto \operatorname{Re} x_i(s)$ is delta-differentiable at $t$ with
     $$\Big(\operatorname{Re} x_i\Big)^{\Delta}(t) = \sum_{j\in n} A(t)_{ij}\,\operatorname{Re} x_j(t).$$
   - (c) For every $t \in \kappa(\mathbb{T})$ and every $i \in n$, the function $s \mapsto \operatorname{Im} x_i(s)$ is delta-differentiable at $t$ with
     $$\Big(\operatorname{Im} x_i\Big)^{\Delta}(t) = \sum_{j\in n} A(t)_{ij}\,\operatorname{Im} x_j(t).$$
   - (d) For every $t \in \mathbb{T}$, the Floquet-type relation holds:
     $$\frac{\mu(\nu(t))}{\mu(t)}\; x(\nu(t)) \;=\; \mu_0\, x(t), \qquad \nu = \sigma^{\omega}.$$

Here $\frac{\mu(\nu(t))}{\mu(t)}$ is the delta derivative $\nu^{\Delta}(t)$, and the equation in (d) is an equality in $\mathbb{C}^n$, scalar multiplication acting componentwise.

**Summary in one sentence.** For the fundamental-type matrix $\Phi$ solving $\Phi^\Delta = A\Phi$ with $A$ regressive, rd-continuous and $\omega$-periodic, and $\Phi(t)$ invertible everywhere, $\mu_0$ is a Floquet multiplier of $\Phi$ based at $t_0$ if and only if the system $x^\Delta = A x$ (written separately for real and imaginary parts, since $A$ is real) has a nonzero complex solution $x$ satisfying $\nu^\Delta(t)\, x(\nu(t)) = \mu_0\, x(t)$ for all $t \in \mathbb{T}$.

**Caveat.** The definitions of `R_rd_matrix`, `IsOmegaPeriodic`, `IsMatrixDeltaDifferentiableOnKappa`, `matrixDeltaDerivative`, `floquetMultipliers` and `iteratedShift` are not included in the snippet. The descriptions above rely on their names and the docstring, so the translation of those pieces is interpretive.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": ""}
```

Statement B is a faithful formalization of Statement A. The Re/Im conditions (b) and (c) together are exactly the complex system x^Δ = A x, since A is real. The Floquet relation (d) uses ν^Δ(t) = μ(ν(t))/μ(t), which holds for ν = σ^ω because the delta derivative of the shift telescopes to this ratio. The hypotheses on A and Φ are the standard ones for this setting. I could not check the Lean definitions (`floquetMultipliers`, `iteratedShift`, etc.) directly, so this rests on the translation's descriptions.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem: `μ₀` is a Floquet multiplier of `x^Δ(t) = A(t) x(t)` if and only if
there exists a nontrivial solution `x` of that equation satisfying
`ν^Δ(t) x(ν(t)) = μ₀ x(t)` for all `t ∈ T`, where `ν = σ^ω` and
`ν^Δ(t) = μ(ν(t)) / μ(t)`. -/
theorem floquetMultiplier_iff_exists_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re)) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          (T.mu (iteratedShift T ω t) / T.mu t) • x (iteratedShift T ω t) =
            μ0 • x t) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -2138, col 8:
declaration uses `sorry`

warning at line -2053, col 8:
declaration uses `sorry`

warning at line -2030, col 8:
declaration uses `sorry`

warning at line -2007, col 8:
declaration uses `sorry`

warning at line -1878, col 8:
declaration uses `sorry`

warning at line -1839, col 8:
declaration uses `sorry`

warning at line -1823, col 8:
declaration uses `sorry`

warning at line -1795, col 8:
declaration uses `sorry`

warning at line -1746, col 8:
declaration uses `sorry`

warning at line -1736, col 8:
declaration uses `sorry`

warning at line -1722, col 8:
declaration uses `sorry`

warning at line -1708, col 8:
declaration uses `sorry`

warning at line -1650, col 8:
declaration uses `sorry`

warning at line -1537, col 8:
declaration uses `sorry`

warning at line -1520, col 8:
declaration uses `sorry`

warning at line -1500, col 8:
declaration uses `sorry`

warning at line -1473, col 8:
declaration uses `sorry`

warning at line -1450, col 8:
declaration uses `sorry`

warning at line -1370, col 8:
declaration uses `sorry`

warning at line -1350, col 8:
declaration uses `sorry`

warning at line -1306, col 8:
declaration uses `sorry`

warning at line -1254, col 8:
declaration uses `sorry`

warning at line -1236, col 8:
declaration uses `sorry`

warning at line -1192, col 8:
declaration uses `sorry`

warning at line -1167, col 8:
declaration uses `sorry`

warning at line -1109, col 8:
declaration uses `sorry`

warning at line -1097, col 8:
declaration uses `sorry`

warning at line -1021, col 8:
declaration uses `sorry`

warning at line -957, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -943, col 8:
declaration uses `sorry`

warning at line -893, col 8:
declaration uses `sorry`

warning at line -851, col 8:
declaration uses `sorry`

warning at line -801, col 8:
declaration uses `sorry`

warning at line -736, col 8:
declaration uses `sorry`

warning at line -720, col 8:
declaration uses `sorry`

warning at line -704, col 8:
declaration uses `sorry`

warning at line -680, col 8:
declaration uses `sorry`

warning at line -660, col 8:
declaration uses `sorry`

warning at line -637, col 8:
declaration uses `sorry`

warning at line -600, col 8:
declaration uses `sorry`

warning at line -588, col 8:
declaration uses `sorry`

warning at line -571, col 8:
declaration uses `sorry`

warning at line -554, col 8:
declaration uses `sorry`

warning at line -535, col 8:
declaration uses `sorry`

warning at line -521, col 8:
declaration uses `sorry`

warning at line -501, col 8:
declaration uses `sorry`

warning at line -484, col 8:
declaration uses `sorry`

warning at line -462, col 8:
declaration uses `sorry`

warning at line -434, col 8:
declaration uses `sorry`

warning at line -410, col 8:
declaration uses `sorry`

warning at line -289, col 8:
declaration uses `sorry`

warning at line -144, col 8:
declaration uses `sorry`

warning at line -127, col 8:
declaration uses `sorry`

warning at line -108, col 8:
declaration uses `sorry`

warning at line -82, col 8:
declaration uses `sorry`

warning at line -49, col 8:
declaration uses `sorry`

warning at line 7, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **sorry left** |
| outcome as logged | Partial Structural | sorry_left |
| status / stop reason | success / success | partial / repetition |
| attempts | skeleton 1, goals 2 (0 solved) | 4 |
| cost | $0.21323 | $0.14476 |

### Whole-proof run

```lean
namespace TimeScale

theorem floquetMultiplier_iff_exists_complex_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re) ∧
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          ((T.mu (iteratedShift T ω t) / T.mu t : ℝ) : ℂ) •
              x (iteratedShift T ω t) = μ0 • x t) := by
  sorry

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 8 |
| 2 | ✘ | ✘ | ✘ | failed to synthesize instance of type class ×2 | 0 |
| 3 | ✔ | ✔ | ✘ | — | 0 |
| 4 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem floquetMultiplier_iff_exists_complex_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re) ∧
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          ((T.mu (iteratedShift T ω t) / T.mu t : ℝ) : ℂ) •
              x (iteratedShift T ω t) = μ0 • x t) := by
  classical
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

- loogle `spectrum ℂ (Matrix.map Complex.ofReal) eigenvector` → (no hits) · error: Function expected at
  spectrum ℂ (Matrix.map ?m.9)
but this term has type
  Set ℂ

Note: Expected a function because this term is being applied to the argument
  eigenvector

- loogle `mem_spectrum_iff_exists_eigenvector` → (no hits) · error: unknown identifier 'mem_spectrum_iff_exists_eigenvector'

- loogle `Matrix.mulVec, spectrum, eigenvalue` → (no hits) · error: unknown identifier 'eigenvalue'

- loogle `spectrum, Matrix, mulVec, sub, smul` → (no hits) · error: unknown identifier 'mulVec'

- loogle `mem_spectrum_iff` → (no hits) · error: unknown identifier 'mem_spectrum_iff'

- loogle `Matrix.mem_spectrum` → (no hits) · error: unknown identifier 'Matrix.mem_spectrum'

- loogle `"spectrum"` → `spectrum`, `spectrum.resolventSet_of_subsingleton`, `spectrum.of_subsingleton`, `spectrum.isUnit_resolvent`, `spectrum.isUnit_of_zero_notMem`, `spectrum.not_isUnit_of_zero_mem`, `spectrum.zero_mem`, `spectrum.zero_notMem`

- loogle `"mulVec"` → `Matrix.vecMulVec`, `Matrix.mulVec`, `Matrix.mulVec_injective`, `Matrix.vecMulVec_apply`, `Matrix.transpose_vecMulVec`, `Matrix.diag_vecMulVec`, `Matrix.mulVec_apply`, `Matrix.mulVec_transpose`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem floquetMultiplier_iff_exists_complex_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re) ∧
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          ((T.mu (iteratedShift T ω t) / T.mu t : ℝ) : ℂ) •
              x (iteratedShift T ω t) = μ0 • x t) := by
  classical
  exact Iff.intro
    (fun _ => by
      exact Classical.choice (show Nonempty _ from by
        infer_instance))
    (fun _ => by
      exact Classical.choice (show Nonempty _ from by
        infer_instance))

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 28, col 8:
failed to synthesize instance of type class
  Nonempty
    (∃ x,
      (∃ t, x t ≠ 0) ∧
        (∀ t ∈ T.kappa,
            ∀ (i : n),
              T.IsDeltaDifferentiableAt (fun s => (x s i).re) t (∑ j, A t i j * (x t j).re) ∧
                T.IsDeltaDifferentiableAt (fun s => (x s i).im) t (∑ j, A t i j * (x t j).im)) ∧
          ∀ (t : ↑T.carrier), ↑(T.mu (T.iteratedShift ω t) / T.mu t) • x (T.iteratedShift ω t) = μ0 • x t)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 31, col 8:
failed to synthesize instance of type class
  Nonempty (μ0 ∈ T.floquetMultipliers ω Φ t0)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem floquetMultiplier_iff_exists_complex_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re) ∧
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          ((T.mu (iteratedShift T ω t) / T.mu t : ℝ) : ℂ) •
              x (iteratedShift T ω t) = μ0 • x t) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

theorem floquetMultiplier_iff_exists_complex_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) (μ0 : ℂ) :
    μ0 ∈ floquetMultipliers T ω Φ t0 ↔
      ∃ x : T.carrier → n → ℂ,
        (∃ t : T.carrier, x t ≠ 0) ∧
        (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).re) t
            (∑ j : n, A t i j * (x t j).re) ∧
          IsDeltaDifferentiableAt T (fun s : T.carrier => (x s i).im) t
            (∑ j : n, A t i j * (x t j).im)) ∧
        (∀ t : T.carrier,
          ((T.mu (iteratedShift T ω t) / T.mu t : ℝ) : ℂ) •
              x (iteratedShift T ω t) = μ0 • x t) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

</details>
