# unb-AryelKathleenDeAraujoSilva_thm_3_2_3

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 11 |
| PDF page / label / title | 77 / 3.2.3 / — |
| section | 3.2 Floquet Theory |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.0 |

## Informal statement

```latex
Suppose $\Phi, P$, and $B$ satisfy all the hypotheses of Theorem 3.2.2. Then $x$ solves (3.1) if, and only if, $y$ given by $y(t)=P^{-1}(t) x(t), t \in \mathbb{T}$, solves $y^{\Delta}(t)=B(t) y(t)$.
```

## Informal proof

```latex
Let $t_{0} \in \mathbb{T}$. Assume $x$ solves (3.1), by uniqueness of solution,

$$
x(t)=\Phi(t) x\left(t_{0}\right), \text { for all } t \in \mathbb{T} .
$$

Defining $y(t):=P^{-1}(t) x(t), t \in \mathbb{T}$, we have

$$
y(t)=P^{-1}(t) \Phi(t) x\left(t_{0}\right)=e_{B}\left(t, t_{0}\right) x\left(t_{0}\right)
$$

which solves $y^{\Delta}(t)=B(t) y(t)$.\\
Reciprocally, suppose $y$ solves $y^{\Delta}(t)=B(t) y(t)$ and define $x: \mathbb{T} \rightarrow \mathbb{R}^{n}$ by $x(t)=$ $P(t) y(t)$, for all $t \in \mathbb{T}$. By the uniqueness of solutions, we have

$$
y(t)=e_{B}\left(t, t_{0}\right) y\left(t_{0}\right), \text { for all } t \in \mathbb{T} .
$$

Therefore,

$$
x(t)=P(t) e_{B}\left(t, t_{0}\right) y\left(t_{0}\right)=\Phi(t) y\left(t_{0}\right),
$$

proving the desired result.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes an isolated time scale。
(3.1) denotes the Floquet isolated equation $x^{\Delta}(t)=A(t)x(t)$ on $\mathbb{T}$。
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_thm_3_2_2](unb-AryelKathleenDeAraujoSilva_thm_3_2_2.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_thm_3_2_2](unb-AryelKathleenDeAraujoSilva_thm_3_2_2.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_5](unb-AryelKathleenDeAraujoSilva_thm_1_6_5.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_thm_3_2_2](unb-AryelKathleenDeAraujoSilva_thm_3_2_2.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: This is a theorem about dynamic equations on time scales and the delta derivative, for which Mathlib currently lacks the necessary theory.

LeanSearch top hits: `LinearRecurrence.is_sol_iff_mem_solSpace`, `IsPicardLindelof.exists_eq_forall_mem_Icc_hasDerivWithinAt₀`, `LinearRecurrence.toInit`, `Module.Presentation.ofLinearEquiv_toSolution`, `Module.Relations.Solution.ext_iff`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01418 |

### Final Lean code

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 3.2.3]): Suppose `Φ`, `P`, and `B` satisfy all the
hypotheses of Theorem 3.2.2. Then `x` solves (3.1) if, and only if, `y` given by
`y(t) = P⁻¹(t) x(t)` solves `y^Δ(t) = B(t) y(t)`. -/
theorem floquet_solution_iff_transformed_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ B P : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier)
    (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j))
    (hPper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j))
    (hPinv : ∀ t : T.carrier, IsUnit (P t))
    (hfactor : ∀ t : T.carrier, Φ t = P t * matrixExponential T B hB t t0)
    (x : T.carrier → n → ℝ) :
    (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j)) ↔
    (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
     ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
        (∑ j : n, B t i j * y t j)) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Translation**

Let $\mathbb{T}$ be a time scale (the Lean `T.carrier`), and let $\kappa(\mathbb{T})=\mathbb{T}^\kappa$ denote its right-shifted-removed set (`kappa T`). Let $\omega \in \mathbb{N}$ and $n$ a finite type with decidable equality, so that $n\times n$ real matrices make sense. Let $A, B, P, \Phi : \mathbb{T} \to \mathbb{R}^{n\times n}$ and $t_0 \in \mathbb{T}$ be given, and assume:

1. $A \in \mathcal{R}^{\mathrm{rd}}(\mathbb{T}, \mathbb{R}^{n\times n})$, i.e. $A$ is regressive and rd-continuous. Each entry $A_{ij}$ is $\omega$-periodic on $\mathbb{T}$ (`IsOmegaPeriodic`).
2. $\Phi$ is delta-differentiable on $\mathbb{T}^\kappa$, and for every $t \in \mathbb{T}^\kappa$,
   $$\Phi^\Delta(t) = A(t)\,\Phi(t).$$
3. $\Phi(t)$ is invertible for every $t \in \mathbb{T}$.
4. $B \in \mathcal{R}^{\mathrm{rd}}(\mathbb{T}, \mathbb{R}^{n\times n})$, and each entry $B_{ij}$ is $\omega$-periodic on $\mathbb{T}$.
5. Each entry $P_{ij}$ is $\omega$-periodic on $\mathbb{T}$, and $P(t)$ is invertible for every $t \in \mathbb{T}$.
6. For every $t \in \mathbb{T}$,
   $$\Phi(t) = P(t)\, e_B(t, t_0),$$
   where $e_B(\cdot, t_0)$ is the matrix exponential of $B$ based at $t_0$.

Let $x : \mathbb{T} \to \mathbb{R}^n$ be an arbitrary function, with components $x_i$.

**Conclusion.** The following are equivalent:

(a) For every $t \in \mathbb{T}^\kappa$ and every $i \in n$, the function $x_i$ is delta-differentiable at $t$ with
$$x_i^\Delta(t) = \sum_{j} A_{ij}(t)\, x_j(t).$$

(b) Define $y : \mathbb{T} \to \mathbb{R}^n$ by $y(t) = P(t)^{-1} x(t)$. Then for every $t \in \mathbb{T}^\kappa$ and every $i \in n$, $y_i$ is delta-differentiable at $t$ with
$$y_i^\Delta(t) = \sum_{j} B_{ij}(t)\, y_j(t).$$

In words: $x$ solves $x^\Delta = A x$ on $\mathbb{T}^\kappa$ if and only if $y = P^{-1}x$ solves $y^\Delta = B y$ on $\mathbb{T}^\kappa$.

**Notes on the translation.**
- "Delta-differentiable at $t$ with derivative $v$" is `IsDeltaDifferentiableAt`, applied componentwise to $s \mapsto x_i(s)$ (resp. $s \mapsto y_i(s)$), with the stated value $v$.
- The hypotheses `hΦ` and `hΦsol` assert that $\Phi$ is delta-differentiable on $\mathbb{T}^\kappa$ with the derivative given by $A\Phi$. The hypothesis `hΦinv` gives invertibility of $\Phi$ on all of $\mathbb{T}$, as stated.
- The hypotheses are exactly those of the cited Theorem 3.2.2 (Floquet-type setup). Their only role in this equivalence is as stated. No additional hypotheses are introduced, and none are dropped.
- The precise meaning of `IsOmegaPeriodic`, `R_rd_matrix`, `kappa`, and `matrixExponential` is taken from the library definitions, which were not shown. The description above relies on their standard meanings in time scale theory.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

The translation appears faithful. The objects (Φ, P, B, and the solutions x and y = P⁻¹x) match, the hypotheses (A and B regressive and rd-continuous, ω-periodic entries, invertibility, and Φ = P e_B(·, t₀)) match what Statement A's cited Theorem 3.2.2 provides, and the conclusion is the same two-way equivalence with the same quantifiers over T^κ and the components. I could not check the library definitions or the source theorem's exact hypotheses, so this rests on the translation notes rather than a direct comparison.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 3.2.3]): Suppose `Φ`, `P`, and `B` satisfy all the
hypotheses of Theorem 3.2.2. Then `x` solves (3.1) if, and only if, `y` given by
`y(t) = P⁻¹(t) x(t)` solves `y^Δ(t) = B(t) y(t)`. -/
theorem floquet_solution_iff_transformed_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ B P : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier)
    (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j))
    (hPper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j))
    (hPinv : ∀ t : T.carrier, IsUnit (P t))
    (hfactor : ∀ t : T.carrier, Φ t = P t * matrixExponential T B hB t t0)
    (x : T.carrier → n → ℝ) :
    (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j)) ↔
    (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
     ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
        (∑ j : n, B t i j * y t j)) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -2082, col 8:
declaration uses `sorry`

warning at line -1997, col 8:
declaration uses `sorry`

warning at line -1974, col 8:
declaration uses `sorry`

warning at line -1951, col 8:
declaration uses `sorry`

warning at line -1822, col 8:
declaration uses `sorry`

warning at line -1783, col 8:
declaration uses `sorry`

warning at line -1767, col 8:
declaration uses `sorry`

warning at line -1739, col 8:
declaration uses `sorry`

warning at line -1690, col 8:
declaration uses `sorry`

warning at line -1680, col 8:
declaration uses `sorry`

warning at line -1666, col 8:
declaration uses `sorry`

warning at line -1652, col 8:
declaration uses `sorry`

warning at line -1594, col 8:
declaration uses `sorry`

warning at line -1481, col 8:
declaration uses `sorry`

warning at line -1464, col 8:
declaration uses `sorry`

warning at line -1444, col 8:
declaration uses `sorry`

warning at line -1417, col 8:
declaration uses `sorry`

warning at line -1394, col 8:
declaration uses `sorry`

warning at line -1314, col 8:
declaration uses `sorry`

warning at line -1294, col 8:
declaration uses `sorry`

warning at line -1250, col 8:
declaration uses `sorry`

warning at line -1198, col 8:
declaration uses `sorry`

warning at line -1180, col 8:
declaration uses `sorry`

warning at line -1136, col 8:
declaration uses `sorry`

warning at line -1111, col 8:
declaration uses `sorry`

warning at line -1053, col 8:
declaration uses `sorry`

warning at line -1041, col 8:
declaration uses `sorry`

warning at line -965, col 8:
declaration uses `sorry`

warning at line -901, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -887, col 8:
declaration uses `sorry`

warning at line -837, col 8:
declaration uses `sorry`

warning at line -795, col 8:
declaration uses `sorry`

warning at line -745, col 8:
declaration uses `sorry`

warning at line -680, col 8:
declaration uses `sorry`

warning at line -664, col 8:
declaration uses `sorry`

warning at line -648, col 8:
declaration uses `sorry`

warning at line -624, col 8:
declaration uses `sorry`

warning at line -604, col 8:
declaration uses `sorry`

warning at line -581, col 8:
declaration uses `sorry`

warning at line -544, col 8:
declaration uses `sorry`

warning at line -532, col 8:
declaration uses `sorry`

warning at line -515, col 8:
declaration uses `sorry`

warning at line -498, col 8:
declaration uses `sorry`

warning at line -479, col 8:
declaration uses `sorry`

warning at line -465, col 8:
declaration uses `sorry`

warning at line -445, col 8:
declaration uses `sorry`

warning at line -428, col 8:
declaration uses `sorry`

warning at line -406, col 8:
declaration uses `sorry`

warning at line -378, col 8:
declaration uses `sorry`

warning at line -354, col 8:
declaration uses `sorry`

warning at line -233, col 8:
declaration uses `sorry`

warning at line -88, col 8:
declaration uses `sorry`

warning at line -71, col 8:
declaration uses `sorry`

warning at line -52, col 8:
declaration uses `sorry`

warning at line -26, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Partial Structural** |
| outcome, with the finish pass | **Partial Structural** |
| outcome as logged by the run (before reassembly) | Partial Structural |
| goals extracted / solved | 1 / 0 |
| goals not extracted | 0 |
| goals skipped (budget) | 1 |
| cost (skeleton + goals) | $0.13702 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01335 |

```lean
theorem floquet_solution_iff_transformed_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ B P : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier)
    (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j))
    (hPper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j))
    (hPinv : ∀ t : T.carrier, IsUnit (P t))
    (hfactor : ∀ t : T.carrier, Φ t = P t * matrixExponential T B hB t t0)
    (x : T.carrier → n → ℝ) :
    (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j)) ↔
    (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
     ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
        (∑ j : n, B t i j * y t j)) := by
  have hforward :
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
          (∑ j : n, A t i j * x t j)) →
      (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
       ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
          (∑ j : n, B t i j * y t j)) := by
    sorry
  have hbackward :
      (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
       ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
          (∑ j : n, B t i j * y t j)) →
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
          (∑ j : n, A t i j * x t j)) := by
    sorry
  exact Iff.intro hforward hbackward
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem floquet_solution_iff_transformed_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ B P : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier)
    (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j))
    (hPper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j))
    (hPinv : ∀ t : T.carrier, IsUnit (P t))
    (hfactor : ∀ t : T.carrier, Φ t = P t * matrixExponential T B hB t t0)
    (x : T.carrier → n → ℝ) :
    (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j)) ↔
    (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
     ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
        (∑ j : n, B t i j * y t j)) := by
  have hforward :
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
          (∑ j : n, A t i j * x t j)) →
      (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
       ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
          (∑ j : n, B t i j * y t j)) := by
    sorry
  have hbackward :
      (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
       ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
          (∑ j : n, B t i j * y t j)) →
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
          (∑ j : n, A t i j * x t j)) := by
    sorry
  exact Iff.intro hforward hbackward
```

Compiler feedback sent back to the model:

```
warning at line -2084, col 8:
declaration uses `sorry`

warning at line -1999, col 8:
declaration uses `sorry`

warning at line -1976, col 8:
declaration uses `sorry`

warning at line -1953, col 8:
declaration uses `sorry`

warning at line -1824, col 8:
declaration uses `sorry`

warning at line -1785, col 8:
declaration uses `sorry`

warning at line -1769, col 8:
declaration uses `sorry`

warning at line -1741, col 8:
declaration uses `sorry`

warning at line -1692, col 8:
declaration uses `sorry`

warning at line -1682, col 8:
declaration uses `sorry`

warning at line -1668, col 8:
declaration uses `sorry`

warning at line -1654, col 8:
declaration uses `sorry`

warning at line -1596, col 8:
declaration uses `sorry`

warning at line -1483, col 8:
declaration uses `sorry`

warning at line -1466, col 8:
declaration uses `sorry`

warning at line -1446, col 8:
declaration uses `sorry`

warning at line -1419, col 8:
declaration uses `sorry`

warning at line -1396, col 8:
declaration uses `sorry`

warning at line -1316, col 8:
declaration uses `sorry`

warning at line -1296, col 8:
declaration uses `sorry`

warning at line -1252, col 8:
declaration uses `sorry`

warning at line -1200, col 8:
declaration uses `sorry`

warning at line -1182, col 8:
declaration uses `sorry`

warning at line -1138, col 8:
declaration uses `sorry`

warning at line -1113, col 8:
declaration uses `sorry`

warning at line -1055, col 8:
declaration uses `sorry`

warning at line -1043, col 8:
declaration uses `sorry`

warning at line -967, col 8:
declaration uses `sorry`

warning at line -903, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -889, col 8:
declaration uses `sorry`

warning at line -839, col 8:
declaration uses `sorry`

warning at line -797, col 8:
declaration uses `sorry`

warning at line -747, col 8:
declaration uses `sorry`

warning at line -682, col 8:
declaration uses `sorry`

warning at line -666, col 8:
declaration uses `sorry`

warning at line -650, col 8:
declaration uses `sorry`

warning at line -626, col 8:
declaration uses `sorry`

warning at line -606, col 8:
declaration uses `sorry`

warning at line -583, col 8:
declaration uses `sorry`

warning at line -546, col 8:
declaration uses `sorry`

warning at line -534, col 8:
declaration uses `sorry`

warning at line -517, col 8:
declaration uses `sorry`

warning at line -500, col 8:
declaration uses `sorry`

warning at line -481, col 8:
declaration uses `sorry`

warning at line -467, col 8:
declaration uses `sorry`

warning at line -447, col 8:
declaration uses `sorry`

warning at line -430, col 8:
declaration uses `sorry`

warning at line -408, col 8:
declaration uses `sorry`

warning at line -380, col 8:
declaration uses `sorry`

warning at line -356, col 8:
declaration uses `sorry`

warning at line -235, col 8:
declaration uses `sorry`

warning at line -90, col 8:
declaration uses `sorry`

warning at line -73, col 8:
declaration uses `sorry`

warning at line -54, col 8:
declaration uses `sorry`

warning at line -28, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · partial

```lean
theorem floquet_solution_iff_transformed_solution_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ B P : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n)
  (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) (t0 : ↑T.carrier) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j)
  (hPper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => P t i j) (hPinv : ∀ (t : ↑T.carrier), IsUnit (P t))
  (hfactor : ∀ (t : ↑T.carrier), Φ t = P t * T.matrixExponential B hB t t0) (x : ↑T.carrier → n → ℝ) :
  (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
    let y := fun t => (P t)⁻¹.mulVec (x t);
    ∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => y s i) t (∑ j, B t i j * y t j) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | partial / budget |
| attempts | 4 |
| cost | $0.12367 |

<details>
<summary>final code</summary>

```lean
theorem floquet_solution_iff_transformed_solution_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ B P : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n)
  (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) (t0 : ↑T.carrier) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j)
  (hPper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => P t i j) (hPinv : ∀ (t : ↑T.carrier), IsUnit (P t))
  (hfactor : ∀ (t : ↑T.carrier), Φ t = P t * T.matrixExponential B hB t t0) (x : ↑T.carrier → n → ℝ) :
  (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
    let y := fun t => (P t)⁻¹.mulVec (x t);
    ∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => y s i) t (∑ j, B t i j * y t j) := by
  intro hx
  dsimp only
  intro t ht i
  admit
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 4 |
| 2 | ✘ | ✘ | ✘ | (deterministic) timeout at `whnf`, maximum number of heartbeats (200000) has been reached | 0 |
| 3 | ✘ | ✘ | ✘ | unsolved goals | 0 |
| 4 | ✘ | ✘ | ✘ | aesop: Unable to interpret 'Matrix.mul' as a safe rule. Try specifying a builder. | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem floquet_solution_iff_transformed_solution_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ B P : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n)
  (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) (t0 : ↑T.carrier) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j)
  (hPper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => P t i j) (hPinv : ∀ (t : ↑T.carrier), IsUnit (P t))
  (hfactor : ∀ (t : ↑T.carrier), Φ t = P t * T.matrixExponential B hB t t0) (x : ↑T.carrier → n → ℝ) :
  (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
    let y := fun t => (P t)⁻¹.mulVec (x t);
    ∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => y s i) t (∑ j, B t i j * y t j) := by
  intro hx
  dsimp only
  intro t ht i
  admit
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

- loogle `"matrixDeltaDerivative"` → (no hits)

- loogle `"IsMatrixDeltaDifferentiableOnKappa"` → (no hits)

- loogle `"matrixExponential"` → (no hits)

- loogle `"floquet"` → (no hits)

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem floquet_solution_iff_transformed_solution_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ B P : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n)
  (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) (t0 : ↑T.carrier) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j)
  (hPper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => P t i j) (hPinv : ∀ (t : ↑T.carrier), IsUnit (P t))
  (hfactor : ∀ (t : ↑T.carrier), Φ t = P t * T.matrixExponential B hB t t0) (x : ↑T.carrier → n → ℝ) :
  (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
    let y := fun t => (P t)⁻¹.mulVec (x t);
    ∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => y s i) t (∑ j, B t i j * y t j) := by
  intro hx
  dsimp only
  intro t ht i
  first
  | trivial
  | exact hx t ht i
  | exact?
  | solve_by_elim [hx, hΦsol, hΦ, hfactor, hPinv, hPper, hBper, hB]
  | aesop (add safe [hx, hΦsol, hΦ, hfactor, hPinv, hPper, hBper, hB])
  | simp_all
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
(deterministic) timeout at `whnf`, maximum number of heartbeats (200000) has been reached

Note: Use `set_option maxHeartbeats <num>` to set the limit.

Hint: Additional diagnostic information may be available using the `set_option diagnostics true` command.
```

</details>

<details>
<summary>attempt 3</summary>

```lean
set_option maxHeartbeats 1000000 in
theorem floquet_solution_iff_transformed_solution_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ B P : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n)
  (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) (t0 : ↑T.carrier) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j)
  (hPper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => P t i j) (hPinv : ∀ (t : ↑T.carrier), IsUnit (P t))
  (hfactor : ∀ (t : ↑T.carrier), Φ t = P t * T.matrixExponential B hB t t0) (x : ↑T.carrier → n → ℝ) :
  (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
    let y := fun t => (P t)⁻¹.mulVec (x t);
    ∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => y s i) t (∑ j, B t i j * y t j) := by
  intro hx
  dsimp only
  intro t ht i
  aesop (add safe [hx, hΦsol, hΦ, hfactor, hPinv, hPper, hBper, hB])
```

Compiler feedback sent back to the model:

```
error at line 12, col 101:
unsolved goals
T : TimeScale
ω : ℕ
n : Type u_1
inst : Fintype n
inst_1 : DecidableEq n
A Φ B P : ↑T.carrier → Matrix n n ℝ
hA : A ∈ T.R_rd_matrix n
hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j
hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ
hB : B ∈ T.R_rd_matrix n
x : ↑T.carrier → n → ℝ
i : n
hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j
hPper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => P t i j
hPinv : ∀ (a : ℝ) (b : a ∈ T.carrier), IsUnit (P ⟨a, b⟩)
hx :
  ∀ (a : ℝ) (b : a ∈ T.carrier),
    ⟨a, b⟩ ∈ T.kappa → ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) ⟨a, b⟩ (∑ j, A ⟨a, b⟩ i j * x ⟨a, b⟩ j)
val : ℝ
property : val ∈ T.carrier
hΦsol :
  ∀ (a : ℝ) (b : a ∈ T.carrier) (ht : ⟨a, b⟩ ∈ T.kappa),
    T.matrixDeltaDerivative Φ hΦ ⟨a, b⟩ ht = A ⟨a, b⟩ * (P ⟨a, b⟩ * T.matrixExponential B hB ⟨a, b⟩ ⟨val, property⟩)
hΦinv : ∀ (a : ℝ) (b : a ∈ T.carrier), IsUnit (T.matrixExponential B hB ⟨a, b⟩ ⟨val, property⟩)
hfactor : ∀ (a : ℝ) (b : a ∈ T.carrier), Φ ⟨a, b⟩ = P ⟨a, b⟩ * T.matrixExponential B hB ⟨a, b⟩ ⟨val, property⟩
val_1 : ℝ
property_1 : val_1 ∈ T.carrier
ht : ⟨val_1, property_1⟩ ∈ T.kappa
⊢ T.IsDeltaDifferentiableAt (fun s => (P s)⁻¹.mulVec (x s) i) ⟨val_1, property_1⟩
    (∑ j, B ⟨val_1, property_1⟩ i j * (P ⟨val_1, property_1⟩)⁻¹.mulVec (x ⟨val_1, property_1⟩) j)
```

</details>

<details>
<summary>attempt 4</summary>

```lean
set_option maxHeartbeats 0 in
theorem floquet_solution_iff_transformed_solution_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ B P : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n)
  (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) (t0 : ↑T.carrier) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j)
  (hPper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => P t i j) (hPinv : ∀ (t : ↑T.carrier), IsUnit (P t))
  (hfactor : ∀ (t : ↑T.carrier), Φ t = P t * T.matrixExponential B hB t t0) (x : ↑T.carrier → n → ℝ) :
  (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
    let y := fun t => (P t)⁻¹.mulVec (x t);
    ∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => y s i) t (∑ j, B t i j * y t j) := by
  intro hx
  dsimp only
  intro t ht i
  aesop (add safe [hx, hΦsol, hΦ, hfactor, hPinv, hPper, hBper, hB,
    matrixExponential, matrixDeltaDerivative, IsMatrixDeltaDifferentiableOnKappa,
    IsDeltaDifferentiableAt, Matrix.mulVec, Matrix.inv, Matrix.mul, Matrix.one])
```

Compiler feedback sent back to the model:

```
error at line 16, col 2:
aesop: Unable to interpret 'Matrix.mul' as a safe rule. Try specifying a builder.
```

</details>

### Assembled proof, main run

From `runs/proofs_assembled_main.jsonl` (reassembled from the logged goals; this is what the main-run outcome is based on).

| field | value |
|---|---|
| compiles | ✔ |
| uses sorry | ✔ |
| timed out | ✘ |
| axioms | propext, sorryAx, Classical.choice, Quot.sound |
| errors (distinct) | — |

<details>
<summary>assembled Lean file</summary>

```lean
theorem floquet_solution_iff_transformed_solution
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ B P : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier)
    (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j))
    (hPper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j))
    (hPinv : ∀ t : T.carrier, IsUnit (P t))
    (hfactor : ∀ t : T.carrier, Φ t = P t * matrixExponential T B hB t t0)
    (x : T.carrier → n → ℝ) :
    (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j)) ↔
    (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
     ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
        (∑ j : n, B t i j * y t j)) := by
  have hforward :
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
          (∑ j : n, A t i j * x t j)) →
      (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
       ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
          (∑ j : n, B t i j * y t j)) := by
    sorry
  have hbackward :
      (let y : T.carrier → n → ℝ := fun t => Matrix.mulVec (P t)⁻¹ (x t)
       ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
          (∑ j : n, B t i j * y t j)) →
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
          (∑ j : n, A t i j * x t j)) := by
    sorry
  exact Iff.intro hforward hbackward

#print axioms floquet_solution_iff_transformed_solution
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
