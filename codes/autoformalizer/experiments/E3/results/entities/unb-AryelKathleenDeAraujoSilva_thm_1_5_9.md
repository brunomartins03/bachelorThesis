# unb-AryelKathleenDeAraujoSilva_thm_1_5_9

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 7 |
| PDF page / label / title | 49 / 1.5.9 / See [2, Theorem 2.35] |
| section | 1.5 The Regressive Group |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.6666666666666666 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.42857142857142855 |

## Informal statement

```latex
If $y^{\Delta}=p(t) y$ is regressive, the only solution of (1.3) is given by $e_{p}\left(\cdot, t_{0}\right)$.
```

## Informal proof

```latex
Assuming $y$ is a solution and consider the quotient $\frac{y}{e_{p}\left(\cdot, t_{0}\right)}$. Using Theorem 1.5.9,

$$
\begin{aligned}
\left(\frac{y}{e_{p}\left(\cdot, t_{0}\right)}\right)^{\Delta}(t) & =\frac{y^{\Delta}(t) e_{p}\left(t, t_{0}\right)-y(t) e_{p}^{\Delta}\left(t, t_{0}\right)}{e_{p}\left(t, t_{0}\right) e_{p}\left(\sigma(t), t_{0}\right)} \\
& =\frac{p(t) y(t) e_{p}\left(t, t_{0}\right)-y(t) p(t) e_{p}\left(t, t_{0}\right)}{e_{p}\left(t, t_{0}\right) e_{p}\left(\sigma(t), t_{0}\right)} \\
& =0 .
\end{aligned}
$$

Thus, $\frac{y(t)}{e_{p}\left(t, t_{0}\right)}$ is constant and

$$
\frac{y(t)}{e_{p}\left(t, t_{0}\right)}=\frac{y\left(t_{0}\right)}{e_{p}\left(t_{0}, t_{0}\right)}=1 .
$$

This implies that $y(t)=e_{p}\left(t, t_{0}\right)$, for every $t \in \mathbb{T}$, getting the desired result.
```

## Notation (from Stage A)

```latex
(1.3) denotes the initial value problem $y^{\Delta}=p(t)y$, $y(t_{0})=1$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_7](unb-AryelKathleenDeAraujoSilva_def_1_5_7.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_7](unb-AryelKathleenDeAraujoSilva_def_1_5_7.md), [unb-AryelKathleenDeAraujoSilva_thm_1_2_7](unb-AryelKathleenDeAraujoSilva_thm_1_2_7.md), [unb-AryelKathleenDeAraujoSilva_cor_1_3_6](unb-AryelKathleenDeAraujoSilva_cor_1_3_6.md), [unb-AryelKathleenDeAraujoSilva_thm_1_5_6](unb-AryelKathleenDeAraujoSilva_thm_1_5_6.md), [unb-AryelKathleenDeAraujoSilva_thm_1_5_8](unb-AryelKathleenDeAraujoSilva_thm_1_5_8.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement concerns time-scale dynamic equations and the time-scale exponential e_p, for which Mathlib has no underlying time-scale theory; the found ODE uniqueness results do not formalize it.

LeanSearch top hits: `ODE_solution_unique_of_eventually`, `ODE_solution_unique_of_mem_Ioo`, `ODE_solution_unique_of_mem_Icc`, `LinearRecurrence.toInit`, `IsPicardLindelof.of_contDiffAt_one`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00473 |

### Final Lean code

```lean
namespace TimeScale

/-- If the first-order linear dynamic equation `y^Δ = p(t) y` is regressive,
then the only solution of the initial value problem `y^Δ = p(t) y`,
`y(t₀) = 1` is given by the exponential function `e_p(·, t₀)`. -/
theorem unique_solution_regressive_linear_dynamic_equation
    (T : TimeScale) (E : FirstOrderLinearDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y : T.carrier → ℝ)
    (hy0 : y t0 = 1)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t)) :
    ∀ t : T.carrier, y t = timeScaleExp T E.p t t0 := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Statement (mathematical English):**

Let $\mathbb{T}$ be a time scale, and let $t_0 \in \mathbb{T}$. Let $p:\mathbb{T}\to\mathbb{R}$ be the coefficient function of a first-order linear dynamic equation $y^{\Delta} = p(t)\,y$ on $\mathbb{T}$, and assume this equation is **regressive**. Let $y:\mathbb{T}\to\mathbb{R}$ satisfy:

1. the initial condition $y(t_0) = 1$, and
2. for every $t \in \mathbb{T}^{\kappa}$, the function $y$ is delta differentiable at $t$ with $y^{\Delta}(t) = p(t)\,y(t)$.

Then for every $t \in \mathbb{T}$,
$$y(t) = e_p(t, t_0),$$
where $e_p(\cdot, t_0)$ is the time scale exponential function.

In other words, under regressivity, the initial value problem $y^{\Delta} = p(t)y$, $y(t_0)=1$, has exactly one solution on $\mathbb{T}$, namely $e_p(\cdot,t_0)$.

**Notes on the translation:**

- The hypothesis in (2) is imposed only on $\mathbb{T}^{\kappa}$ (the time scale with its maximal point removed, if that point exists), matching `t ∈ kappa T`. It is not required at the maximal point.
- "Regressive" is the hypothesis `E.IsRegressive`. I have not restated its exact definition, since it is defined in the surrounding library. In the standard convention it means $1 + \mu(t)\,p(t) \neq 0$ for all $t \in \mathbb{T}^{\kappa}$, where $\mu$ is the graininess.
- No continuity hypothesis (such as rd-continuity of $p$) or differentiability hypothesis beyond the stated ones appears in the Lean statement, so none is included.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": true, "issue": "none"}
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- If the first-order linear dynamic equation `y^Δ = p(t) y` is regressive,
then the only solution of the initial value problem `y^Δ = p(t) y`,
`y(t₀) = 1` is given by the exponential function `e_p(·, t₀)`. -/
theorem unique_solution_regressive_linear_dynamic_equation
    (T : TimeScale) (E : FirstOrderLinearDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y : T.carrier → ℝ)
    (hy0 : y t0 = 1)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t)) :
    ∀ t : T.carrier, y t = timeScaleExp T E.p t t0 := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -895, col 8:
declaration uses `sorry`

warning at line -810, col 8:
declaration uses `sorry`

warning at line -787, col 8:
declaration uses `sorry`

warning at line -764, col 8:
declaration uses `sorry`

warning at line -635, col 8:
declaration uses `sorry`

warning at line -596, col 8:
declaration uses `sorry`

warning at line -580, col 8:
declaration uses `sorry`

warning at line -552, col 8:
declaration uses `sorry`

warning at line -503, col 8:
declaration uses `sorry`

warning at line -493, col 8:
declaration uses `sorry`

warning at line -479, col 8:
declaration uses `sorry`

warning at line -465, col 8:
declaration uses `sorry`

warning at line -407, col 8:
declaration uses `sorry`

warning at line -294, col 8:
declaration uses `sorry`

warning at line -277, col 8:
declaration uses `sorry`

warning at line -257, col 8:
declaration uses `sorry`

warning at line -230, col 8:
declaration uses `sorry`

warning at line -207, col 8:
declaration uses `sorry`

warning at line -127, col 8:
declaration uses `sorry`

warning at line -107, col 8:
declaration uses `sorry`

warning at line -63, col 8:
declaration uses `sorry`

warning at line -11, col 8:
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
| goals extracted / solved | 3 / 2 |
| goals not extracted | 0 |
| goals skipped (budget) | 1 |
| cost (skeleton + goals) | $0.19926 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.02439 |

```lean
theorem unique_solution_regressive_linear_dynamic_equation
    (T : TimeScale) (E : FirstOrderLinearDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y : T.carrier → ℝ)
    (hy0 : y t0 = 1)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t)) :
    ∀ t : T.carrier, y t = timeScaleExp T E.p t t0 := by
  have hp : E.p ∈ R_rd T := hE
  have h_exp_t0 : timeScaleExp T E.p t0 t0 = 1 := by
    sorry
  have h_exp_pos : ∀ t : T.carrier, 0 < timeScaleExp T E.p t t0 := by
    sorry
  have h_exp_ne_zero : ∀ t : T.carrier, timeScaleExp T E.p t t0 ≠ 0 := by
    intro t
    exact ne_of_gt (h_exp_pos t)
  have h_quot_deriv_zero : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => y s / timeScaleExp T E.p s t0) t 0 := by
    sorry
  have h_quot_const : ∃ C : ℝ,
      ∀ t : T.carrier, y t / timeScaleExp T E.p t t0 = C := by
    sorry
  have h_quot_eq_one : ∀ t : T.carrier,
      y t / timeScaleExp T E.p t t0 = 1 := by
    obtain ⟨C, hC⟩ := h_quot_const
    have h0 : y t0 / timeScaleExp T E.p t0 t0 = C := hC t0
    rw [hy0, h_exp_t0, div_one] at h0
    intro t
    rw [hC t, ← h0]
  intro t
  have hq : y t / timeScaleExp T E.p t t0 = 1 := h_quot_eq_one t
  rw [div_eq_one_iff_eq (h_exp_ne_zero t)] at hq
  exact hq
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | unexpected token 'namespace'; expected 'lemma' | 1 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem unique_solution_regressive_linear_dynamic_equation
    (T : TimeScale) (E : FirstOrderLinearDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y : T.carrier → ℝ)
    (hy0 : y t0 = 1)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t)) :
    ∀ t : T.carrier, y t = timeScaleExp T E.p t t0 := by
  let q : T.carrier → ℝ := fun t => y t / timeScaleExp T E.p t t0
  have hp : E.p ∈ R_rd T := by
    sorry
  have h_exp_t0 : timeScaleExp T E.p t0 t0 = 1 := by
    sorry
  have h_exp_ne_zero : ∀ t : T.carrier, timeScaleExp T E.p t t0 ≠ 0 := by
    sorry
  have h_q_pre : IsPredifferentiableWithRegionOfDifferentiation T q (kappa T) := by
    sorry
  have h_q_deriv_zero : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T q t 0 := by
    sorry
  have h_q_deltaDeriv_zero : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      deltaDerivative T q t (h_q_pre.2.2.2.2 t ht) = 0 := by
    sorry
  have h_const : ∃ C : ℝ, ∀ t : T.carrier, q t = C := by
    sorry
  have h_const_one : ∀ t : T.carrier, q t = 1 := by
    sorry
  intro t
  have hq : y t / timeScaleExp T E.p t t0 = 1 := by
    simpa [q] using h_const_one t
  have hne : timeScaleExp T E.p t t0 ≠ 0 := h_exp_ne_zero t
  rw [div_eq_one_iff_eq hne] at hq
  exact hq

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line -1, col 65:
unexpected token 'namespace'; expected 'lemma'
```

- loogle `div_eq_one_iff_eq` → `div_eq_one_iff_eq`

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem unique_solution_regressive_linear_dynamic_equation
    (T : TimeScale) (E : FirstOrderLinearDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y : T.carrier → ℝ)
    (hy0 : y t0 = 1)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t)) :
    ∀ t : T.carrier, y t = timeScaleExp T E.p t t0 := by
  have hp : E.p ∈ R_rd T := hE
  have h_exp_t0 : timeScaleExp T E.p t0 t0 = 1 := by
    sorry
  have h_exp_pos : ∀ t : T.carrier, 0 < timeScaleExp T E.p t t0 := by
    sorry
  have h_exp_ne_zero : ∀ t : T.carrier, timeScaleExp T E.p t t0 ≠ 0 := by
    intro t
    exact ne_of_gt (h_exp_pos t)
  have h_quot_deriv_zero : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => y s / timeScaleExp T E.p s t0) t 0 := by
    sorry
  have h_quot_const : ∃ C : ℝ,
      ∀ t : T.carrier, y t / timeScaleExp T E.p t t0 = C := by
    sorry
  have h_quot_eq_one : ∀ t : T.carrier,
      y t / timeScaleExp T E.p t t0 = 1 := by
    obtain ⟨C, hC⟩ := h_quot_const
    have h0 : y t0 / timeScaleExp T E.p t0 t0 = C := hC t0
    rw [hy0, h_exp_t0, div_one] at h0
    intro t
    rw [hC t, ← h0]
  intro t
  have hq : y t / timeScaleExp T E.p t t0 = 1 := h_quot_eq_one t
  rw [div_eq_one_iff_eq (h_exp_ne_zero t)] at hq
  exact hq
```

Compiler feedback sent back to the model:

```
warning at line -901, col 8:
declaration uses `sorry`

warning at line -816, col 8:
declaration uses `sorry`

warning at line -793, col 8:
declaration uses `sorry`

warning at line -770, col 8:
declaration uses `sorry`

warning at line -641, col 8:
declaration uses `sorry`

warning at line -602, col 8:
declaration uses `sorry`

warning at line -586, col 8:
declaration uses `sorry`

warning at line -558, col 8:
declaration uses `sorry`

warning at line -509, col 8:
declaration uses `sorry`

warning at line -499, col 8:
declaration uses `sorry`

warning at line -485, col 8:
declaration uses `sorry`

warning at line -471, col 8:
declaration uses `sorry`

warning at line -413, col 8:
declaration uses `sorry`

warning at line -300, col 8:
declaration uses `sorry`

warning at line -283, col 8:
declaration uses `sorry`

warning at line -263, col 8:
declaration uses `sorry`

warning at line -236, col 8:
declaration uses `sorry`

warning at line -213, col 8:
declaration uses `sorry`

warning at line -133, col 8:
declaration uses `sorry`

warning at line -113, col 8:
declaration uses `sorry`

warning at line -69, col 8:
declaration uses `sorry`

warning at line -17, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · success

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_1 (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation) (hE : E.IsRegressive) (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ) (hy0 : y t0 = 1)
  (hy : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) (hp : E.p ∈ T.R_rd) :
  T.timeScaleExp E.p t0 t0 = 1 := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00722 |

<details>
<summary>final code</summary>

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_1 (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation) (hE : E.IsRegressive) (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ) (hy0 : y t0 = 1)
  (hy : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) (hp : E.p ∈ T.R_rd) :
  T.timeScaleExp E.p t0 t0 = 1 := by
  have h := (TimeScale.time_scale_exponential_properties T E.p E.p
    (show E.p ∈ T.R_rd from hE) hp).2.1
  exact h t0
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_1 (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation) (hE : E.IsRegressive) (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ) (hy0 : y t0 = 1)
  (hy : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) (hp : E.p ∈ T.R_rd) :
  T.timeScaleExp E.p t0 t0 = 1 := by
  have h := (TimeScale.time_scale_exponential_properties T E.p E.p
    (show E.p ∈ T.R_rd from hE) hp).2.1
  exact h t0
```

Compiler feedback sent back to the model:

```
warning at line -901, col 8:
declaration uses `sorry`

warning at line -816, col 8:
declaration uses `sorry`

warning at line -793, col 8:
declaration uses `sorry`

warning at line -770, col 8:
declaration uses `sorry`

warning at line -641, col 8:
declaration uses `sorry`

warning at line -602, col 8:
declaration uses `sorry`

warning at line -586, col 8:
declaration uses `sorry`

warning at line -558, col 8:
declaration uses `sorry`

warning at line -509, col 8:
declaration uses `sorry`

warning at line -499, col 8:
declaration uses `sorry`

warning at line -485, col 8:
declaration uses `sorry`

warning at line -471, col 8:
declaration uses `sorry`

warning at line -413, col 8:
declaration uses `sorry`

warning at line -300, col 8:
declaration uses `sorry`

warning at line -283, col 8:
declaration uses `sorry`

warning at line -263, col 8:
declaration uses `sorry`

warning at line -236, col 8:
declaration uses `sorry`

warning at line -213, col 8:
declaration uses `sorry`

warning at line -133, col 8:
declaration uses `sorry`

warning at line -113, col 8:
declaration uses `sorry`

warning at line -69, col 8:
declaration uses `sorry`

warning at line -17, col 8:
declaration uses `sorry`

warning at line 2, col 104:
Variable name `hy0` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 3, col 3:
Variable name `hy` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`
```

</details>

#### Goal 2 · success

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_2 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd → T.timeScaleExp E.p t0 t0 = 1 → ∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0 := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.01854 |

<details>
<summary>final code</summary>

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_2 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd → T.timeScaleExp E.p t0 t0 = 1 → ∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0 := by
  intro T E hE t0 y hy hderiv hp hExp t
  unfold timeScaleExp
  split_ifs with h
  · dsimp only
    exact Real.exp_pos _
  · norm_num
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | unexpected token 'namespace'; expected 'lemma' | 0 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem unique_solution_regressive_linear_dynamic_equation_goal_2 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd → T.timeScaleExp E.p t0 t0 = 1 → ∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0 := by
  intro T E hE t0 y hy hderiv hp hExp t
  unfold timeScaleExp
  split_ifs with h
  · dsimp only
    exact Real.exp_pos _
  · norm_num

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line -1, col 65:
unexpected token 'namespace'; expected 'lemma'
```

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_2 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd → T.timeScaleExp E.p t0 t0 = 1 → ∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0 := by
  intro T E hE t0 y hy hderiv hp hExp t
  unfold timeScaleExp
  split_ifs with h
  · dsimp only
    exact Real.exp_pos _
  · norm_num
```

Compiler feedback sent back to the model:

```
warning at line -901, col 8:
declaration uses `sorry`

warning at line -816, col 8:
declaration uses `sorry`

warning at line -793, col 8:
declaration uses `sorry`

warning at line -770, col 8:
declaration uses `sorry`

warning at line -641, col 8:
declaration uses `sorry`

warning at line -602, col 8:
declaration uses `sorry`

warning at line -586, col 8:
declaration uses `sorry`

warning at line -558, col 8:
declaration uses `sorry`

warning at line -509, col 8:
declaration uses `sorry`

warning at line -499, col 8:
declaration uses `sorry`

warning at line -485, col 8:
declaration uses `sorry`

warning at line -471, col 8:
declaration uses `sorry`

warning at line -413, col 8:
declaration uses `sorry`

warning at line -300, col 8:
declaration uses `sorry`

warning at line -283, col 8:
declaration uses `sorry`

warning at line -263, col 8:
declaration uses `sorry`

warning at line -236, col 8:
declaration uses `sorry`

warning at line -213, col 8:
declaration uses `sorry`

warning at line -133, col 8:
declaration uses `sorry`

warning at line -113, col 8:
declaration uses `sorry`

warning at line -69, col 8:
declaration uses `sorry`

warning at line -17, col 8:
declaration uses `sorry`
```

</details>

#### Goal 3 · failed

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_3 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd →
            T.timeScaleExp E.p t0 t0 = 1 →
              (∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0) →
                (∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0) →
                  ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0 := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.14911 |

<details>
<summary>final code</summary>

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_3 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd →
            T.timeScaleExp E.p t0 t0 = 1 →
              (∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0) →
                (∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0) →
                  ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0 := by
  intro T E hE t0 y hy hderiv hp hExp0 hpos hne t ht
  have hy' : T.IsDeltaDifferentiableAt y t (E.p t * y t) := hderiv t ht
  have hinv : T.IsDeltaDifferentiableAt
      (fun s : T.carrier => (T.timeScaleExp E.p s t0)⁻¹) t
      (-(E.p t) / T.timeScaleExp E.p (T.sigma t) t0) :=
    (time_scale_exponential_properties T E.p E.p hp hp).2.2.2.2.2.2.2.2 t0 t ht
  have hmul := IsDeltaDifferentiableAt_mul hinv hy'
  have hfun : (fun s : T.carrier => (T.timeScaleExp E.p s t0)⁻¹ * y s)
      = (fun s : T.carrier => y s / T.timeScaleExp E.p s t0) := by
    ext s
    rw [div_eq_mul_inv, mul_comm]
  rw [hfun] at hmul
  convert hmul using 1
  field_simp [hne (T.sigma t)]
  ring
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Invalid field `div`: The environment does not contain `And.div`, so it is not possible to project the field `div` from an expression; unsolved goals | 4 |
| 2 | ✘ | ✘ | ✘ | unexpected token 'namespace'; expected 'lemma'; Unknown constant `TimeScale.IsDeltaDifferentiableAt.div`; unsolved goals | 0 |
| 3 | ✘ | ✘ | ✘ | Unknown constant `TimeScale.IsDeltaDifferentiableAt.mul`; unsolved goals | 0 |
| 4 | ✘ | ✘ | ✘ | Unknown identifier `IsDeltaDifferentiableAt_mul`; unsolved goals | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_3 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd →
            T.timeScaleExp E.p t0 t0 = 1 →
              (∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0) →
                (∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0) →
                  ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0 := by
  intro T E hE t0 y hy hderiv hp hExp0 hpos hne t ht
  have hy' : T.IsDeltaDifferentiableAt y t (E.p t * y t) := hderiv t ht
  have he' : T.IsDeltaDifferentiableAt
      (fun s : T.carrier => T.timeScaleExp E.p s t0) t
      (E.p t * T.timeScaleExp E.p t t0) :=
    (exponential_solves_regressive_linear_dynamic_equation T E hE t0).2 t ht
  have hdiv := hy'.div he' (hne t) (hne (T.sigma t))
  convert hdiv using 1
  ring_nf
```

Compiler feedback sent back to the model:

```
error at line 18, col 19:
Invalid field `div`: The environment does not contain `And.div`, so it is not possible to project the field `div` from an expression
  hy'
of type
  t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑t| < δ → |y (T.sigma t) - y s - E.p t * y t * (↑(T.sigma t) - ↑s)| ≤ ε * |↑(T.sigma t) - ↑s|

error at line 11, col 107:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearDynamicEquation
hE : E.IsRegressive
t0 : ↑T.carrier
y : ↑T.carrier → ℝ
hy : y t0 = 1
hderiv : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)
hp : E.p ∈ T.R_rd
hExp0 : T.timeScaleExp E.p t0 t0 = 1
hpos : ∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0
hne : ∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0
t : ↑T.carrier
ht : t ∈ T.kappa
hy' : T.IsDeltaDifferentiableAt y t (E.p t * y t)
he' : T.IsDeltaDifferentiableAt (fun s => T.timeScaleExp E.p s t0) t (E.p t * T.timeScaleExp E.p t t0)
⊢ T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0
```

- leansearch `time scale delta derivative quotient rule IsDeltaDifferentiableAt division` → `deriv_fun_div`, `deriv_div`, `HasDerivAt.fun_div`, `HasStrictDerivAt.fun_div`, `HasDerivAt.div`, `Derivation.leibniz_div`, `derivWithin_div`, `HasStrictDerivAt.div`

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

- loogle `TimeScale` → (no hits) · error: unknown identifier 'TimeScale'

- leansearch `IsDeltaDifferentiableAt time scale delta derivative quotient rule` → `deriv_fun_div`, `deriv_div`, `HasDerivAt.div`, `HasDerivAt.fun_div`, `HasStrictDerivAt.fun_div`, `DifferentiableAt.div`, `Derivation.leibniz_div`, `derivWithin_div`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem unique_solution_regressive_linear_dynamic_equation_goal_3 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd →
            T.timeScaleExp E.p t0 t0 = 1 →
              (∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0) →
                (∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0) →
                  ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0 := by
  intro T E hE t0 y hy hderiv hp hExp0 hpos hne t ht
  have hy' : T.IsDeltaDifferentiableAt y t (E.p t * y t) := hderiv t ht
  have he' : T.IsDeltaDifferentiableAt
      (fun s : T.carrier => T.timeScaleExp E.p s t0) t
      (E.p t * T.timeScaleExp E.p t t0) :=
    (exponential_solves_regressive_linear_dynamic_equation T E hE t0).2 t ht
  have hdiv := IsDeltaDifferentiableAt.div hy' he' (hne t) (hne (T.sigma t))
  convert hdiv using 1
  field_simp [hne t, hne (T.sigma t)]
  ring

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line -1, col 65:
unexpected token 'namespace'; expected 'lemma'

error at line 20, col 15:
Unknown constant `TimeScale.IsDeltaDifferentiableAt.div`

error at line 13, col 107:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearDynamicEquation
hE : E.IsRegressive
t0 : ↑T.carrier
y : ↑T.carrier → ℝ
hy : y t0 = 1
hderiv : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)
hp : E.p ∈ T.R_rd
hExp0 : T.timeScaleExp E.p t0 t0 = 1
hpos : ∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0
hne : ∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0
t : ↑T.carrier
ht : t ∈ T.kappa
hy' : T.IsDeltaDifferentiableAt y t (E.p t * y t)
he' : T.IsDeltaDifferentiableAt (fun s => T.timeScaleExp E.p s t0) t (E.p t * T.timeScaleExp E.p t t0)
⊢ T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0
```

</details>

<details>
<summary>attempt 3</summary>

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_3 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd →
            T.timeScaleExp E.p t0 t0 = 1 →
              (∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0) →
                (∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0) →
                  ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0 := by
  intro T E hE t0 y hy hderiv hp hExp0 hpos hne t ht
  have hy' : T.IsDeltaDifferentiableAt y t (E.p t * y t) := hderiv t ht
  have hinv : T.IsDeltaDifferentiableAt
      (fun s : T.carrier => (T.timeScaleExp E.p s t0)⁻¹) t
      (-(E.p t) / T.timeScaleExp E.p (T.sigma t) t0) :=
    (time_scale_exponential_properties T E.p E.p hp hp).2.2.2.2.2.2.2.2 t0 t ht
  have hmul := IsDeltaDifferentiableAt.mul hinv hy'
  have hfun : (fun s : T.carrier => (T.timeScaleExp E.p s t0)⁻¹ * y s)
      = (fun s : T.carrier => y s / T.timeScaleExp E.p s t0) := by
    ext s
    rw [div_eq_mul_inv, mul_comm]
  rw [hfun] at hmul
  convert hmul using 1
  field_simp [hne (T.sigma t)]
  ring
```

Compiler feedback sent back to the model:

```
error at line 18, col 15:
Unknown constant `TimeScale.IsDeltaDifferentiableAt.mul`

error at line 11, col 107:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearDynamicEquation
hE : E.IsRegressive
t0 : ↑T.carrier
y : ↑T.carrier → ℝ
hy : y t0 = 1
hderiv : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)
hp : E.p ∈ T.R_rd
hExp0 : T.timeScaleExp E.p t0 t0 = 1
hpos : ∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0
hne : ∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0
t : ↑T.carrier
ht : t ∈ T.kappa
hy' : T.IsDeltaDifferentiableAt y t (E.p t * y t)
hinv : T.IsDeltaDifferentiableAt (fun s => (T.timeScaleExp E.p s t0)⁻¹) t (-E.p t / T.timeScaleExp E.p (T.sigma t) t0)
⊢ T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0
```

</details>

<details>
<summary>attempt 4</summary>

```lean
theorem unique_solution_regressive_linear_dynamic_equation_goal_3 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd →
            T.timeScaleExp E.p t0 t0 = 1 →
              (∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0) →
                (∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0) →
                  ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0 := by
  intro T E hE t0 y hy hderiv hp hExp0 hpos hne t ht
  have hy' : T.IsDeltaDifferentiableAt y t (E.p t * y t) := hderiv t ht
  have hinv : T.IsDeltaDifferentiableAt
      (fun s : T.carrier => (T.timeScaleExp E.p s t0)⁻¹) t
      (-(E.p t) / T.timeScaleExp E.p (T.sigma t) t0) :=
    (time_scale_exponential_properties T E.p E.p hp hp).2.2.2.2.2.2.2.2 t0 t ht
  have hmul := IsDeltaDifferentiableAt_mul hinv hy'
  have hfun : (fun s : T.carrier => (T.timeScaleExp E.p s t0)⁻¹ * y s)
      = (fun s : T.carrier => y s / T.timeScaleExp E.p s t0) := by
    ext s
    rw [div_eq_mul_inv, mul_comm]
  rw [hfun] at hmul
  convert hmul using 1
  field_simp [hne (T.sigma t)]
  ring
```

Compiler feedback sent back to the model:

```
error at line 18, col 15:
Unknown identifier `IsDeltaDifferentiableAt_mul`

error at line 11, col 107:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearDynamicEquation
hE : E.IsRegressive
t0 : ↑T.carrier
y : ↑T.carrier → ℝ
hy : y t0 = 1
hderiv : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)
hp : E.p ∈ T.R_rd
hExp0 : T.timeScaleExp E.p t0 t0 = 1
hpos : ∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0
hne : ∀ (t : ↑T.carrier), T.timeScaleExp E.p t t0 ≠ 0
t : ↑T.carrier
ht : t ∈ T.kappa
hy' : T.IsDeltaDifferentiableAt y t (E.p t * y t)
hinv : T.IsDeltaDifferentiableAt (fun s => (T.timeScaleExp E.p s t0)⁻¹) t (-E.p t / T.timeScaleExp E.p (T.sigma t) t0)
⊢ T.IsDeltaDifferentiableAt (fun s => y s / T.timeScaleExp E.p s t0) t 0
```

</details>

### Assembled proof, main run

From `runs/proofs_assembled_main.jsonl` (reassembled from the logged goals; this is what the main-run outcome is based on).

| field | value |
|---|---|
| compiles | ✘ |
| uses sorry | ✘ |
| timed out | ✘ |
| axioms | propext, sorryAx, Classical.choice, Quot.sound |
| errors (distinct) | unsolved goals<br>case a<br>T : TimeScale<br>E : T.FirstOrderLinearDynamicEquation<br>hE : E.IsRegressive<br>t0 : ↑T.carrier<br>y : ↑T.carrier → ℝ<br>hy0 : y t0 = 1<br>hy : ∀ (a : ℝ) (b : a ∈ T.carrier), ⟨a, b⟩ ∈ T.kappa → T.IsDeltaDifferentiableAt y ⟨a, b⟩ (E.p ⟨a, b⟩ * y ⟨a, b⟩)<br>hp : E.p ∈ T.R_rd<br>h_exp_t0 : T.timeScaleExp E.p t0 t0 = 1<br>⊢ ∀ (a : ℝ) (b : a ∈ T.carrier),<br>    ⟨a, b⟩ ∈ T.kappa →<br>      T.IsDeltaDifferentiableAt (T.timeScaleExp E.p t0) ⟨a, b⟩ (E.p ⟨a, b⟩ * T.timeScaleExp E.p t0 ⟨a, b⟩) |

<details>
<summary>assembled Lean file</summary>

```lean
namespace Goal_1

theorem unique_solution_regressive_linear_dynamic_equation_goal_1 (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation) (hE : E.IsRegressive) (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ) (hy0 : y t0 = 1)
  (hy : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) (hp : E.p ∈ T.R_rd) :
  T.timeScaleExp E.p t0 t0 = 1 := by
  have h := (TimeScale.time_scale_exponential_properties T E.p E.p
    (show E.p ∈ T.R_rd from hE) hp).2.1
  exact h t0

end Goal_1

namespace Goal_2

theorem unique_solution_regressive_linear_dynamic_equation_goal_2 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y : ↑T.carrier → ℝ),
      y t0 = 1 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t)) →
          E.p ∈ T.R_rd → T.timeScaleExp E.p t0 t0 = 1 → ∀ (t : ↑T.carrier), 0 < T.timeScaleExp E.p t t0 := by
  intro T E hE t0 y hy hderiv hp hExp t
  unfold timeScaleExp
  split_ifs with h
  · dsimp only
    exact Real.exp_pos _
  · norm_num

end Goal_2

theorem unique_solution_regressive_linear_dynamic_equation
    (T : TimeScale) (E : FirstOrderLinearDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y : T.carrier → ℝ)
    (hy0 : y t0 = 1)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t)) :
    ∀ t : T.carrier, y t = timeScaleExp T E.p t t0 := by
  have hp : E.p ∈ R_rd T := hE
  have h_exp_t0 : timeScaleExp T E.p t0 t0 = 1 := by
    (first | (apply Goal_1.unique_solution_regressive_linear_dynamic_equation_goal_1 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_1.unique_solution_regressive_linear_dynamic_equation_goal_1])
  have h_exp_pos : ∀ t : T.carrier, 0 < timeScaleExp T E.p t t0 := by
    (first | (apply Goal_2.unique_solution_regressive_linear_dynamic_equation_goal_2 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_2.unique_solution_regressive_linear_dynamic_equation_goal_2])
  have h_exp_ne_zero : ∀ t : T.carrier, timeScaleExp T E.p t t0 ≠ 0 := by
    intro t
    exact ne_of_gt (h_exp_pos t)
  have h_quot_deriv_zero : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => y s / timeScaleExp T E.p s t0) t 0 := by
    sorry
  have h_quot_const : ∃ C : ℝ,
      ∀ t : T.carrier, y t / timeScaleExp T E.p t t0 = C := by
    sorry
  have h_quot_eq_one : ∀ t : T.carrier,
      y t / timeScaleExp T E.p t t0 = 1 := by
    obtain ⟨C, hC⟩ := h_quot_const
    have h0 : y t0 / timeScaleExp T E.p t0 t0 = C := hC t0
    rw [hy0, h_exp_t0, div_one] at h0
    intro t
    rw [hC t, ← h0]
  intro t
  have hq : y t / timeScaleExp T E.p t t0 = 1 := h_quot_eq_one t
  rw [div_eq_one_iff_eq (h_exp_ne_zero t)] at hq
  exact hq

#print axioms unique_solution_regressive_linear_dynamic_equation
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
