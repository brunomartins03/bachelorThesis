# unb-AryelKathleenDeAraujoSilva_thm_1_6_10

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 7 |
| PDF page / label / title | 54 / 1.6.10 / Variation of Constants Formula, see [2, Definition 5.24] |
| section | 1.6 Regressive Matrices |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ? |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.8571428571428571 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $A \in \mathcal{R}$ be an $n \times n$-matrix-valued function on $\mathbb{T}$ and suppose $f: \mathbb{T} \rightarrow \mathbb{R}^{n}$ is rd-continuous. Let $t_{0} \in \mathbb{T}$ and $y_{0} \in \mathbb{R}^{n}$. Then the initial value problem

\begin{equation*}
y^{\Delta}=A(t) y+f(t), y\left(t_{0}\right)=y_{0} \tag{1.6}
\end{equation*}

has a unique solution $y: \mathbb{T} \rightarrow \mathbb{R}$. Moreover, this solution is given by

\begin{equation*}
y(t)=e_{A}\left(t, t_{0}\right) y_{0}+\int_{t_{0}}^{t} e_{A}(t, \sigma(\tau)) f(\tau) \Delta \tau . \tag{1.7}
\end{equation*}
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
$\sigma$ denotes the forward jump operator.
$\Delta$ denotes the delta derivative, and $x^{\Delta}$ denotes the delta derivative of $x$.
$\int_{a}^{b} x(t)\,\Delta t$ denotes the delta integral of $x$ from $a$ to $b$.
$\mathcal{R}$ denotes the set of regressive and rd-continuous functions.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_5](unb-AryelKathleenDeAraujoSilva_thm_1_6_5.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_5](unb-AryelKathleenDeAraujoSilva_thm_1_6_5.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib only has related real ODE uniqueness results, but it lacks time-scale calculus notions such as rd-continuity, the delta derivative, and the time-scale exponential/integral needed for this theorem.

LeanSearch top hits: `ODE_solution_unique`, `ODE_solution_unique_of_mem_Icc_right`, `IsPicardLindelof.of_contDiffAt_one`, `ODE_solution_unique_univ`, `ODE.picard_apply`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01504 |

### Final Lean code

```lean
namespace TimeScale

/-- Variation of constants formula for a regressive first-order linear
nonhomogeneous matrix dynamic equation `y^Δ = A(t) y + f(t)`: the initial value
problem `y(t₀) = y₀` has a unique solution, and this solution is given by
`y(t) = e_A(t, t₀) y₀ + ∫_{t₀}^t e_A(t, σ(τ)) f(τ) Δτ`. -/
theorem matrix_variation_of_constants_formula
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (f : T.carrier → n → ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hf : ∀ i : n, IsRdContinuous T (fun t : T.carrier => f t i))
    (t0 : T.carrier) (y0 : n → ℝ) :
    (∃! y : T.carrier → n → ℝ,
      y t0 = y0 ∧
        ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
            ((∑ j : n, A t i j * y t j) + f t i)) ∧
    ∀ (y : T.carrier → n → ℝ),
      y t0 = y0 →
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
          ((∑ j : n, A t i j * y t j) + f t i)) →
      ∀ t : T.carrier,
        ∀ (F : n → T.carrier → ℝ)
          (hF : ∀ i : n, IsPreAntiderivative T (F i)
            (fun τ : T.carrier =>
              ∑ j : n,
                matrixExponential T A hA (T.sigma τ) t i j * f τ j)),
          ∀ i : n,
            y t i =
              (∑ j : n, matrixExponential T A hA t0 t i j * y0 j) +
                cauchyIntegral T
                  (fun τ : T.carrier =>
                    ∑ j : n,
                      matrixExponential T A hA (T.sigma τ) t i j * f τ j)
                  (F i) (hF i) t0 t := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

**Setting.** Let $\mathbb{T}$ be a time scale, with $\mathbb{T}^\kappa$ its κ-modified set (the points of $\mathbb{T}$ that are not left-scattered maximum points), $\sigma$ its forward jump operator, and $\Delta$ the delta derivative and delta integral. Let $n$ be a finite index set. Let
- $A : \mathbb{T} \to \mathbb{R}^{n\times n}$ be a matrix-valued function with $A \in \mathcal{R}_{rd}$, i.e. $A$ is rd-continuous and regressive, and
- $f = (f_1,\dots,f_n) : \mathbb{T} \to \mathbb{R}^n$ be such that each component $f_i$ is rd-continuous.

Let $t_0 \in \mathbb{T}$ and $y_0 \in \mathbb{R}^n$. For $s, t \in \mathbb{T}$, let $e_A(t,s)$ denote the matrix exponential (the Lean term `matrixExponential T A hA s t` is $e_A(t,s)$, matching the docstring convention).

**Claim.**

**(1) Existence and uniqueness.** There exists exactly one function $y : \mathbb{T} \to \mathbb{R}^n$ such that
- $y(t_0) = y_0$, and
- for every $t \in \mathbb{T}^\kappa$ and every $i \in n$, the function $y_i$ is delta differentiable at $t$ with
$$y_i^{\Delta}(t) = \Big(\sum_{j\in n} A_{ij}(t)\, y_j(t)\Big) + f_i(t).$$

In other words, $y^\Delta = A(t)y + f(t)$ on $\mathbb{T}^\kappa$ with $y(t_0) = y_0$ has a unique solution.

**(2) Variation of constants formula.** Let $y : \mathbb{T}\to\mathbb{R}^n$ be any function satisfying $y(t_0)=y_0$ and the equation in (1). Then for every $t \in \mathbb{T}$ and every family $F = (F_1,\dots,F_n)$ of functions $F_i : \mathbb{T}\to\mathbb{R}$ such that each $F_i$ is a delta antiderivative (pre-antiderivative) of
$$\tau \longmapsto \sum_{j\in n} e_A(t,\sigma(\tau))_{ij}\, f_j(\tau),$$
and for every $i \in n$, we have
$$y_i(t) = \sum_{j\in n} e_A(t,t_0)_{ij}\, y_{0,j} \;+\; \int_{t_0}^{t} \sum_{j\in n} e_A(t,\sigma(\tau))_{ij}\, f_j(\tau)\,\Delta\tau.$$
Here the delta integral is the one determined by the antiderivative $F_i$, namely $\int_{t_0}^{t} g_i(\tau)\,\Delta\tau = F_i(t) - F_i(t_0)$ with $g_i(\tau)=\sum_j e_A(t,\sigma(\tau))_{ij} f_j(\tau)$. (The hypothesis that $F_i$ is an antiderivative is carried in the Lean proof term `hF i`, which is needed for the integral to be defined.)
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements assert existence and uniqueness of the solution to $y^\Delta = A(t)y + f(t)$, $y(t_0)=y_0$, under the same hypotheses (A regressive and rd-continuous, f rd-continuous), and both give the variation-of-constants formula with $e_A(t,\sigma(\tau))$. Statement B's "for every antiderivative $F_i$" phrasing does not change the content. The delta integral $\int_{t_0}^t g_i(\tau)\Delta\tau$ equals $F_i(t)-F_i(t_0)$ for any antiderivative, and antiderivatives of rd-continuous functions exist, so B's formula is the same as A's. The only differences are cosmetic: A's "$y:\mathbb{T}\to\mathbb{R}$" is a typo for $\mathbb{R}^n$, and B spells out the $\mathbb{T}^\kappa$ differentiability domain.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 3 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Variation of constants formula for a regressive first-order linear
nonhomogeneous matrix dynamic equation `y^Δ = A(t) y + f(t)`: the initial value
problem `y(t₀) = y₀` has a unique solution, and this solution is given by
`y(t) = e_A(t, t₀) y₀ + ∫_{t₀}^t e_A(t, σ(τ)) f(τ) Δτ`. -/
theorem matrix_variation_of_constants_formula
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (f : T.carrier → n → ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hf : ∀ i : n, IsRdContinuous T (fun t : T.carrier => f t i))
    (t0 : T.carrier) (y0 : n → ℝ) :
    (∃! y : T.carrier → n → ℝ,
      y t0 = y0 ∧
        ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
          IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
            ((∑ j : n, A t i j * y t j) + f t i)) ∧
    ∀ (y : T.carrier → n → ℝ),
      y t0 = y0 →
      (∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
          ((∑ j : n, A t i j * y t j) + f t i)) →
      ∀ t : T.carrier,
        ∀ (F : n → T.carrier → ℝ)
          (hF : ∀ i : n, IsPreAntiderivative T (F i)
            (fun τ : T.carrier =>
              ∑ j : n,
                matrixExponential T A hA (T.sigma τ) t i j * f τ j)),
          ∀ i : n,
            y t i =
              (∑ j : n, matrixExponential T A hA t0 t i j * y0 j) +
                cauchyIntegral T
                  (fun τ : T.carrier =>
                    ∑ j : n,
                      matrixExponential T A hA (T.sigma τ) t i j * f τ j)
                  (F i) (hF i) t0 t := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1237, col 8:
declaration uses `sorry`

warning at line -1152, col 8:
declaration uses `sorry`

warning at line -1129, col 8:
declaration uses `sorry`

warning at line -1106, col 8:
declaration uses `sorry`

warning at line -977, col 8:
declaration uses `sorry`

warning at line -938, col 8:
declaration uses `sorry`

warning at line -922, col 8:
declaration uses `sorry`

warning at line -894, col 8:
declaration uses `sorry`

warning at line -845, col 8:
declaration uses `sorry`

warning at line -835, col 8:
declaration uses `sorry`

warning at line -821, col 8:
declaration uses `sorry`

warning at line -807, col 8:
declaration uses `sorry`

warning at line -749, col 8:
declaration uses `sorry`

warning at line -636, col 8:
declaration uses `sorry`

warning at line -619, col 8:
declaration uses `sorry`

warning at line -599, col 8:
declaration uses `sorry`

warning at line -572, col 8:
declaration uses `sorry`

warning at line -549, col 8:
declaration uses `sorry`

warning at line -469, col 8:
declaration uses `sorry`

warning at line -449, col 8:
declaration uses `sorry`

warning at line -405, col 8:
declaration uses `sorry`

warning at line -353, col 8:
declaration uses `sorry`

warning at line -335, col 8:
declaration uses `sorry`

warning at line -291, col 8:
declaration uses `sorry`

warning at line -266, col 8:
declaration uses `sorry`

warning at line -208, col 8:
declaration uses `sorry`

warning at line -196, col 8:
declaration uses `sorry`

warning at line -120, col 8:
declaration uses `sorry`

warning at line -56, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -42, col 8:
declaration uses `sorry`

warning at line 7, col 8:
declaration uses `sorry`
```

- loogle `Matrix.mulVec` → `Matrix.mulVec`, `Matrix.mulVec_injective`, `Matrix.mulVec_apply`, `Matrix.mulVec_transpose`, `Matrix.vecMul_transpose`, `Matrix.mulVec_injective_of_isUnit`, `Matrix.isLeftRegular_iff_mulVec_injective`, `Matrix.ext_iff_mulVec`

- loogle `"*ᵥ"` → `Matrix.«term_*ᵥ_»`

- loogle `IsPreAntiderivative cauchyIntegral` → (no hits) · error: Unknown identifier `IsPreAntiderivative`

</details>
