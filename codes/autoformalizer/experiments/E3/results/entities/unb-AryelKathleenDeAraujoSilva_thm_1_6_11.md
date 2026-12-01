# unb-AryelKathleenDeAraujoSilva_thm_1_6_11

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 7 |
| PDF page / label / title | 54 / 1.6.11 / Variation of Constants Formula, see [2, Theorem 5.27] |
| section | 1.6 Regressive Matrices |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.875 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $A \in \mathcal{R}$ be an $n \times n$-matrix-valued function on $\mathbb{T}$ and suppose that $f: \mathbb{T} \rightarrow \mathbb{R}^{n}$ is $r d$-continuous. Let
$t_{0} \in \mathbb{T}$ and $x_{0} \in \mathbb{R}^{n}$. Then the initial value problem

\begin{equation*}
x^{\Delta}=-A^{*}(t) x^{\sigma}+f(t), x\left(t_{0}\right)=x_{0} \tag{1.9}
\end{equation*}

has a unique solution $x: \mathbb{T} \rightarrow \mathbb{R}^{n}$. Moreover, this solution is given by

\begin{equation*}
x(t)=e_{\ominus A^{*}}\left(t, t_{0}\right) x_{0}+\int_{t_{0}}^{t} e_{\ominus A^{*}}(t, \tau) f(\tau) \Delta \tau . \tag{1.10}
\end{equation*}
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
\mathbb{T} denotes a time scale, a closed and nonempty subset of the real numbers.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_6](unb-AryelKathleenDeAraujoSilva_def_1_6_6.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_6](unb-AryelKathleenDeAraujoSilva_def_1_6_6.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement is about dynamic equations on a time scale T (delta derivatives and time-scale exponentials), while the closest Mathlib results only cover ordinary differential equations over ℝ, so the required time-scale theory is absent.

LeanSearch top hits: `ODE_solution_unique`, `ODE_solution_unique_of_mem_Icc_left`, `ODE_solution_unique_of_mem_Icc_right`, `ODE.FunSpace.instCompleteSpace`, `IsPicardLindelof.of_contDiffAt_one`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01032 |

### Final Lean code

```lean
namespace TimeScale

/-- Variation of constants formula for the adjoint system
`x^Δ = -A^*(t) x^σ + f(t)`: if `A` is regressive and rd-continuous and `f` is
rd-continuous, then the initial value problem `x(t₀) = x₀` has a unique
solution, and this solution is given by
`x(t) = e_{⊖A^*}(t, t₀) x₀ + ∫_{t₀}^t e_{⊖A^*}(t, τ) f(τ) Δτ`. -/
theorem matrix_variation_of_constants_formula_adjoint
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (f : T.carrier → n → ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hf : ∀ i : n, IsRdContinuous T (fun t : T.carrier => f t i))
    (hNegAstar :
      matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)) ∈
        R_rd_matrix T n)
    (t0 : T.carrier) (x0 : n → ℝ) :
    (∃! x : T.carrier → n → ℝ,
      x t0 = x0 ∧
        ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
            (- (∑ j : n, A t j i * x (T.sigma t) j) + f t i)) ∧
    ∀ (x : T.carrier → n → ℝ),
      x t0 = x0 →
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
          (- (∑ j : n, A t j i * x (T.sigma t) j) + f t i)) →
      ∀ t : T.carrier,
        ∀ (F : n → T.carrier → ℝ)
          (hF : ∀ i : n, IsPreAntiderivative T (F i)
            (fun τ : T.carrier =>
              ∑ j : n,
                matrixExponential T
                  (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
                  hNegAstar τ t i j * f τ j)),
          ∀ i : n,
            x t i =
              (∑ j : n,
                matrixExponential T
                  (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
                  hNegAstar t0 t i j * x0 j) +
                cauchyIntegral T
                  (fun τ : T.carrier =>
                    ∑ j : n,
                      matrixExponential T
                        (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
                        hNegAstar τ t i j * f τ j)
                  (F i) (hF i) t0 t := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

**Setting.** Let $\mathbb{T}$ be a time scale with forward jump operator $\sigma$ and let $\mathbb{T}^\kappa$ be the associated set of points used in the delta-derivative conditions. Let $n$ be a finite index set with decidable equality (so $\mathbb{R}^n$ is finite-dimensional).

Let $A:\mathbb{T}\to\mathbb{R}^{n\times n}$ be a matrix-valued function, and let $f:\mathbb{T}\to\mathbb{R}^n$ be a vector-valued function. Assume:

* $A$ is regressive and rd-continuous (`A ∈ R_rd_matrix T n`).
* Each component $f_i:\mathbb{T}\to\mathbb{R}$ is rd-continuous.
* The circle-minus of the transposed matrix, $B := \ominus A^{*}$, where $A^{*}(t) = A(t)^{\mathsf T}$, is regressive and rd-continuous (`hNegAstar`).

Let $e_B$ denote the matrix exponential of $B$ on $\mathbb{T}$. The Lean term `matrixExponential T B hB s t` is written $e_B(s,t)$ below, and its $(i,j)$ entry is $e_B(s,t)_{ij}$.

**Notation for the equation.** Since $A(t)_{ji} = A^{*}(t)_{ij}$, the expression $\sum_j A(t)_{ji}\,x_j(\sigma(t))$ is the $i$-th component of $A^{*}(t)\,x^\sigma(t)$. So the system in the statement is
$$x^{\Delta}(t) = -A^{*}(t)\,x^{\sigma}(t) + f(t), \qquad t\in\mathbb{T}^\kappa,$$
understood componentwise. A function $x:\mathbb{T}\to\mathbb{R}^n$ is a *solution* if $x(t_0)=x_0$ and, for every $t\in\mathbb{T}^\kappa$ and every $i\in n$, the function $x_i$ is delta-differentiable at $t$ with
$$x_i^{\Delta}(t) = -\sum_{j} A(t)_{ji}\,x_j(\sigma(t)) + f_i(t).$$

**Theorem.** Let $t_0\in\mathbb{T}$ and $x_0\in\mathbb{R}^n$. Then:

1. **Existence and uniqueness.** There exists exactly one solution $x:\mathbb{T}\to\mathbb{R}^n$ with $x(t_0)=x_0$.

2. **Variation of constants.** Let $x$ be any solution with $x(t_0)=x_0$. Let $t\in\mathbb{T}$, and let $F_1,\dots,F_n:\mathbb{T}\to\mathbb{R}$ be any functions such that, for each $i$, $F_i$ is a pre-antiderivative of
$$\tau\mapsto \sum_j e_B(\tau,t)_{ij}\,f_j(\tau).$$
Then for every $i\in n$,
$$x_i(t) = \sum_j e_B(t_0,t)_{ij}\,x_{0,j} \;+\; \int_{t_0}^{t} \sum_j e_B(\tau,t)_{ij}\,f_j(\tau)\,\Delta\tau.$$
Here the Δ-integral is the Cauchy integral determined by the pre-antiderivative $F_i$, written `cauchyIntegral T g (F i) (hF i) t0 t` in Lean, which is the integral of $\tau\mapsto\sum_j e_B(\tau,t)_{ij}f_j(\tau)$ from $t_0$ to $t$.

**Remark on conventions.** The docstring describes the solution as $x(t)=e_{\ominus A^*}(t,t_0)x_0+\int_{t_0}^t e_{\ominus A^*}(t,\tau)f(\tau)\,\Delta\tau$. The Lean code writes the exponential with its arguments in the order $(t_0,t)$ in the first term and $(\tau,t)$ in the integrand. Whether this matches the docstring's $e(t,t_0)$ and $e(t,\tau)$ depends on the convention used by `matrixExponential`, which is not shown here. The translation above follows the Lean argument order literally.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

The main concern is the argument order of the matrix exponential. Statement A uses the standard form $e_{\ominus A^*}(t,t_0)$ and $e_{\ominus A^*}(t,\tau)$, with $t$ in the first slot. Statement B writes $e_B(t_0,t)$ and $e_B(\tau,t)$, with $t$ in the second slot. These match only if `matrixExponential T B hB s t` is the standard $e_B(t,s)$, which the Lean code does not show. Otherwise the formula in B is not the variation-of-constants formula of A. The other hypotheses and the existence/uniqueness claim look aligned, so the verdict rests on this convention.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Variation of constants formula for the adjoint system
`x^Δ = -A^*(t) x^σ + f(t)`: if `A` is regressive and rd-continuous and `f` is
rd-continuous, then the initial value problem `x(t₀) = x₀` has a unique
solution, and this solution is given by
`x(t) = e_{⊖A^*}(t, t₀) x₀ + ∫_{t₀}^t e_{⊖A^*}(t, τ) f(τ) Δτ`. -/
theorem matrix_variation_of_constants_formula_adjoint
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (f : T.carrier → n → ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hf : ∀ i : n, IsRdContinuous T (fun t : T.carrier => f t i))
    (hNegAstar :
      matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)) ∈
        R_rd_matrix T n)
    (t0 : T.carrier) (x0 : n → ℝ) :
    (∃! x : T.carrier → n → ℝ,
      x t0 = x0 ∧
        ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
            (- (∑ j : n, A t j i * x (T.sigma t) j) + f t i)) ∧
    ∀ (x : T.carrier → n → ℝ),
      x t0 = x0 →
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
          (- (∑ j : n, A t j i * x (T.sigma t) j) + f t i)) →
      ∀ t : T.carrier,
        ∀ (F : n → T.carrier → ℝ)
          (hF : ∀ i : n, IsPreAntiderivative T (F i)
            (fun τ : T.carrier =>
              ∑ j : n,
                matrixExponential T
                  (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
                  hNegAstar τ t i j * f τ j)),
          ∀ i : n,
            x t i =
              (∑ j : n,
                matrixExponential T
                  (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
                  hNegAstar t0 t i j * x0 j) +
                cauchyIntegral T
                  (fun τ : T.carrier =>
                    ∑ j : n,
                      matrixExponential T
                        (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
                        hNegAstar τ t i j * f τ j)
                  (F i) (hF i) t0 t := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1278, col 8:
declaration uses `sorry`

warning at line -1193, col 8:
declaration uses `sorry`

warning at line -1170, col 8:
declaration uses `sorry`

warning at line -1147, col 8:
declaration uses `sorry`

warning at line -1018, col 8:
declaration uses `sorry`

warning at line -979, col 8:
declaration uses `sorry`

warning at line -963, col 8:
declaration uses `sorry`

warning at line -935, col 8:
declaration uses `sorry`

warning at line -886, col 8:
declaration uses `sorry`

warning at line -876, col 8:
declaration uses `sorry`

warning at line -862, col 8:
declaration uses `sorry`

warning at line -848, col 8:
declaration uses `sorry`

warning at line -790, col 8:
declaration uses `sorry`

warning at line -677, col 8:
declaration uses `sorry`

warning at line -660, col 8:
declaration uses `sorry`

warning at line -640, col 8:
declaration uses `sorry`

warning at line -613, col 8:
declaration uses `sorry`

warning at line -590, col 8:
declaration uses `sorry`

warning at line -510, col 8:
declaration uses `sorry`

warning at line -490, col 8:
declaration uses `sorry`

warning at line -446, col 8:
declaration uses `sorry`

warning at line -394, col 8:
declaration uses `sorry`

warning at line -376, col 8:
declaration uses `sorry`

warning at line -332, col 8:
declaration uses `sorry`

warning at line -307, col 8:
declaration uses `sorry`

warning at line -249, col 8:
declaration uses `sorry`

warning at line -237, col 8:
declaration uses `sorry`

warning at line -161, col 8:
declaration uses `sorry`

warning at line -97, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -83, col 8:
declaration uses `sorry`

warning at line -33, col 8:
declaration uses `sorry`

warning at line 8, col 8:
declaration uses `sorry`
```

</details>
