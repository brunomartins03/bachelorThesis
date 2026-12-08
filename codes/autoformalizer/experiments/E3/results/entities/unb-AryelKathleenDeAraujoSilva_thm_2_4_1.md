# unb-AryelKathleenDeAraujoSilva_thm_2_4_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 8 |
| PDF page / label / title | 66 / 2.4.1 / See [8, Theorem 6.1] |
| section | 2.4 Homogeneous Linear Dynamic Equation |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (wrong object) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.5714285714285714 |

## Informal statement

```latex
Let $a \in \mathcal{R}$. If

\begin{equation*}
x^{\Delta}=a(t) x \tag{2.15}
\end{equation*}

has a nontrivial $\omega$-periodic solution, then

\begin{equation*}
\left(a+\frac{1}{\mu}\right) \sigma^{\Delta} \in \mathcal{P} . \tag{2.16}
\end{equation*}
```

## Informal proof

```latex
Suppose (2.15) has a nontrivial $\omega$-periodic solution $\bar{x}$, then by Variation of Constants Formula (Theorem 1.5.11), we get

$$
\bar{x}(\nu(t))=e_{a}(\nu(t), t) \bar{x}(t) \text { for all } t \in \mathbb{T} .
$$

Since $\bar{x}$ is $\omega$-periodic, we get

\begin{equation*}
\bar{x}(t)=\nu^{\Delta}(t) \bar{x}(\nu(t))=\nu^{\Delta}(t) e_{a}(\nu(t), t) \bar{x}(t), \text { for all } t \in \mathbb{T} . \tag{2.17}
\end{equation*}

Since $x \not \equiv 0$, then $x(t) \neq 0$ for all $t \in \mathbb{T}$. From (2.17), we get

\begin{equation*}
\nu^{\Delta}(t) e_{a}(\nu(t), t)=1 . \tag{2.18}
\end{equation*}

Applying the $\Delta$-derivative in (2.18), using the product rule and Lemma 2.1.11, we obtain

$$
\nu^{\Delta \Delta}(t) e_{a}(\nu(t), t)+\nu^{\Delta \sigma}\left[\left(\left(\nu^{\Delta} a^{\nu}\right) \ominus a\right) e_{a}(\nu(t), t)\right]=0 .
$$

This implies

\begin{equation*}
\nu^{\Delta \Delta}(t)+\nu^{\Delta \sigma}\left(\left(\nu^{\Delta} a^{\nu}\right) \ominus a\right)=0 . \tag{2.19}
\end{equation*}

By Lemma 2.4.2 below, (2.16) and (2.19) are equivalent, proving the desired result.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes an isolated time scale.
$\mu$ is the graininess function, defined by $\mu(t)=\sigma(t)-t$ for $t\in\mathbb{T}$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_thm_1_5_11](unb-AryelKathleenDeAraujoSilva_thm_1_5_11.md), [unb-AryelKathleenDeAraujoSilva_lem_2_1_11](unb-AryelKathleenDeAraujoSilva_lem_2_1_11.md), [unb-AryelKathleenDeAraujoSilva_thm_1_2_7](unb-AryelKathleenDeAraujoSilva_thm_1_2_7.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_thm_1_5_11](unb-AryelKathleenDeAraujoSilva_thm_1_5_11.md), [unb-AryelKathleenDeAraujoSilva_lem_2_1_11](unb-AryelKathleenDeAraujoSilva_lem_2_1_11.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement concerns time-scale dynamic equations, delta derivatives, graininess, and the set P, none of which are developed in Mathlib, so it cannot be built from existing Mathlib declarations.

LeanSearch top hits: `Function.Periodic`, `Function.periodicPts`, `PeriodPair.ω₁`, `Function.Periodic.int_mul`, `Function.Periodic.smul`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00804 |

### Final Lean code

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 6.1]): if `a` is regressive and rd-continuous and
the dynamic equation `x^Δ = a(t) x` has a nontrivial `ω`-periodic solution,
then `(a + 1/μ) σ^Δ` is `ω`-periodic. -/
theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative
    (T : TimeScale) (ω : ℕ) (a : T.carrier → ℝ)
    (ha : a ∈ R_rd T) :
    (∃ x : T.carrier → ℝ,
      (∃ t : T.carrier, x t ≠ 0) ∧
      x ∈ omegaPeriodicFunctions T ω ∧
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T x t (a t * x t)) →
    (fun t : T.carrier =>
      (a t + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
        omegaPeriodicFunctions T ω := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
**Theorem** (cf. [8, Theorem 6.1]). Let $\mathbb{T}$ be a time scale, let $\omega \in \mathbb{N}$, and let $a : \mathbb{T} \to \mathbb{R}$ be a function that belongs to $R_{rd}(\mathbb{T})$, that is, $a$ is regressive and rd-continuous.

Suppose there exists a function $x : \mathbb{T} \to \mathbb{R}$ such that:

1. $x$ is not identically zero, i.e., there is some $t \in \mathbb{T}$ with $x(t) \neq 0$;
2. $x$ is $\omega$-periodic on $\mathbb{T}$, i.e., $x \in \text{omegaPeriodicFunctions}(\mathbb{T}, \omega)$;
3. for every $t \in \mathbb{T}^\kappa$, $x$ is delta-differentiable at $t$ with $x^\Delta(t) = a(t)\,x(t)$.

Then the function
$$t \longmapsto \bigl(a(t) + \tfrac{1}{\mu(t)}\bigr)\cdot \frac{\mu(\sigma(t))}{\mu(t)}$$
is $\omega$-periodic on $\mathbb{T}$, i.e., it belongs to $\text{omegaPeriodicFunctions}(\mathbb{T}, \omega)$.

Here $\sigma$ is the forward jump operator, $\mu(t) = \sigma(t) - t$ is the graininess, $\mathbb{T}^\kappa$ is the set $\kappa(\mathbb{T})$ used in the definition of delta-differentiability, and all functions are real-valued.

**Remark on the notation.** The Lean name contains "circlePlus_inv_mu" and "sigmaDerivative", which suggests the intended quantities are the circle-plus operation $a \oplus 1/\mu$ and the delta derivative $\sigma^\Delta$. The Lean expression itself, however, is the ordinary product $(a(t) + 1/\mu(t))\cdot(\mu(\sigma(t))/\mu(t))$, and the translation above follows the expression literally. Also, Lean's convention is that $x/0 = 0$, so the expression $1/\mu(t)$ is only meaningful as written when $\mu(t) \neq 0$ under the usual mathematical reading.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

Statement A concludes that $(a+\frac{1}{\mu})\sigma^{\Delta}$ lies in the positive cone $\mathcal{P}$. Statement B instead concludes that $t \mapsto (a(t)+\frac{1}{\mu(t)})\cdot\frac{\mu(\sigma(t))}{\mu(t)}$ is $\omega$-periodic. The conclusions are different properties of different expressions, so this is a wrong-object mismatch rather than a weaker or stronger version of the same claim. The Lean remark itself flags that the expression is an ordinary product, not the circle-plus operation.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 6.1]): if `a` is regressive and rd-continuous and
the dynamic equation `x^Δ = a(t) x` has a nontrivial `ω`-periodic solution,
then `(a + 1/μ) σ^Δ` is `ω`-periodic. -/
theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative
    (T : TimeScale) (ω : ℕ) (a : T.carrier → ℝ)
    (ha : a ∈ R_rd T) :
    (∃ x : T.carrier → ℝ,
      (∃ t : T.carrier, x t ≠ 0) ∧
      x ∈ omegaPeriodicFunctions T ω ∧
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T x t (a t * x t)) →
    (fun t : T.carrier =>
      (a t + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
        omegaPeriodicFunctions T ω := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1647, col 8:
declaration uses `sorry`

warning at line -1562, col 8:
declaration uses `sorry`

warning at line -1539, col 8:
declaration uses `sorry`

warning at line -1516, col 8:
declaration uses `sorry`

warning at line -1387, col 8:
declaration uses `sorry`

warning at line -1348, col 8:
declaration uses `sorry`

warning at line -1332, col 8:
declaration uses `sorry`

warning at line -1304, col 8:
declaration uses `sorry`

warning at line -1255, col 8:
declaration uses `sorry`

warning at line -1245, col 8:
declaration uses `sorry`

warning at line -1231, col 8:
declaration uses `sorry`

warning at line -1217, col 8:
declaration uses `sorry`

warning at line -1159, col 8:
declaration uses `sorry`

warning at line -1046, col 8:
declaration uses `sorry`

warning at line -1029, col 8:
declaration uses `sorry`

warning at line -1009, col 8:
declaration uses `sorry`

warning at line -982, col 8:
declaration uses `sorry`

warning at line -959, col 8:
declaration uses `sorry`

warning at line -879, col 8:
declaration uses `sorry`

warning at line -859, col 8:
declaration uses `sorry`

warning at line -815, col 8:
declaration uses `sorry`

warning at line -763, col 8:
declaration uses `sorry`

warning at line -745, col 8:
declaration uses `sorry`

warning at line -701, col 8:
declaration uses `sorry`

warning at line -676, col 8:
declaration uses `sorry`

warning at line -618, col 8:
declaration uses `sorry`

warning at line -606, col 8:
declaration uses `sorry`

warning at line -530, col 8:
declaration uses `sorry`

warning at line -466, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -452, col 8:
declaration uses `sorry`

warning at line -402, col 8:
declaration uses `sorry`

warning at line -360, col 8:
declaration uses `sorry`

warning at line -310, col 8:
declaration uses `sorry`

warning at line -245, col 8:
declaration uses `sorry`

warning at line -229, col 8:
declaration uses `sorry`

warning at line -213, col 8:
declaration uses `sorry`

warning at line -189, col 8:
declaration uses `sorry`

warning at line -169, col 8:
declaration uses `sorry`

warning at line -146, col 8:
declaration uses `sorry`

warning at line -109, col 8:
declaration uses `sorry`

warning at line -97, col 8:
declaration uses `sorry`

warning at line -80, col 8:
declaration uses `sorry`

warning at line -63, col 8:
declaration uses `sorry`

warning at line -44, col 8:
declaration uses `sorry`

warning at line -30, col 8:
declaration uses `sorry`

warning at line -10, col 8:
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
| goals not extracted | 1 |
| goals skipped (budget) | 4 |
| cost (skeleton + goals) | $0.13122 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01206 |

```lean
theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative
    (T : TimeScale) (ω : ℕ) (a : T.carrier → ℝ)
    (ha : a ∈ R_rd T) :
    (∃ x : T.carrier → ℝ,
      (∃ t : T.carrier, x t ≠ 0) ∧
      x ∈ omegaPeriodicFunctions T ω ∧
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T x t (a t * x t)) →
    (fun t : T.carrier =>
      (a t + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
        omegaPeriodicFunctions T ω := by
  intro hx
  rcases hx with ⟨x, hx_nontriv, hx_per, hx_sol⟩
  have h_exp_repr :
      ∀ t : T.carrier,
        x (iteratedShift T ω t) =
          timeScaleExp T a (iteratedShift T ω t) t * x t := by
    sorry
  have h_periodic_relation :
      ∀ t : T.carrier, t ∈ kappa T →
        x t =
          (T.mu (iteratedShift T ω t) / T.mu t) *
            x (iteratedShift T ω t) := by
    sorry
  have h_x_ne : ∀ t : T.carrier, x t ≠ 0 := by
    sorry
  have h_prod_one :
      ∀ t : T.carrier, t ∈ kappa T →
        (T.mu (iteratedShift T ω t) / T.mu t) *
          timeScaleExp T a (iteratedShift T ω t) t = 1 := by
    sorry
  have h_derivative_zero :
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T
          (fun s : T.carrier =>
            (T.mu (iteratedShift T ω s) / T.mu s) *
              timeScaleExp T a (iteratedShift T ω s) s)
          t 0 := by
    sorry
  have h_lemma_2_4_2 :
      (∀ t : T.carrier, t ∈ kappa T →
        (T.mu (iteratedShift T ω t) / T.mu t) *
          timeScaleExp T a (iteratedShift T ω t) t = 1) →
      (fun t : T.carrier =>
        (a t + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
          omegaPeriodicFunctions T ω := by
    sorry
  exact h_lemma_2_4_2 h_prod_one
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative
    (T : TimeScale) (ω : ℕ) (a : T.carrier → ℝ)
    (ha : a ∈ R_rd T) :
    (∃ x : T.carrier → ℝ,
      (∃ t : T.carrier, x t ≠ 0) ∧
      x ∈ omegaPeriodicFunctions T ω ∧
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T x t (a t * x t)) →
    (fun t : T.carrier =>
      (a t + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
        omegaPeriodicFunctions T ω := by
  intro hx
  rcases hx with ⟨x, hx_nontriv, hx_per, hx_sol⟩
  have h_exp_repr :
      ∀ t : T.carrier,
        x (iteratedShift T ω t) =
          timeScaleExp T a (iteratedShift T ω t) t * x t := by
    sorry
  have h_periodic_relation :
      ∀ t : T.carrier, t ∈ kappa T →
        x t =
          (T.mu (iteratedShift T ω t) / T.mu t) *
            x (iteratedShift T ω t) := by
    sorry
  have h_x_ne : ∀ t : T.carrier, x t ≠ 0 := by
    sorry
  have h_prod_one :
      ∀ t : T.carrier, t ∈ kappa T →
        (T.mu (iteratedShift T ω t) / T.mu t) *
          timeScaleExp T a (iteratedShift T ω t) t = 1 := by
    sorry
  have h_derivative_zero :
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T
          (fun s : T.carrier =>
            (T.mu (iteratedShift T ω s) / T.mu s) *
              timeScaleExp T a (iteratedShift T ω s) s)
          t 0 := by
    sorry
  have h_lemma_2_4_2 :
      (∀ t : T.carrier, t ∈ kappa T →
        (T.mu (iteratedShift T ω t) / T.mu t) *
          timeScaleExp T a (iteratedShift T ω t) t = 1) →
      (fun t : T.carrier =>
        (a t + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
          omegaPeriodicFunctions T ω := by
    sorry
  exact h_lemma_2_4_2 h_prod_one
```

Compiler feedback sent back to the model:

```
warning at line -1649, col 8:
declaration uses `sorry`

warning at line -1564, col 8:
declaration uses `sorry`

warning at line -1541, col 8:
declaration uses `sorry`

warning at line -1518, col 8:
declaration uses `sorry`

warning at line -1389, col 8:
declaration uses `sorry`

warning at line -1350, col 8:
declaration uses `sorry`

warning at line -1334, col 8:
declaration uses `sorry`

warning at line -1306, col 8:
declaration uses `sorry`

warning at line -1257, col 8:
declaration uses `sorry`

warning at line -1247, col 8:
declaration uses `sorry`

warning at line -1233, col 8:
declaration uses `sorry`

warning at line -1219, col 8:
declaration uses `sorry`

warning at line -1161, col 8:
declaration uses `sorry`

warning at line -1048, col 8:
declaration uses `sorry`

warning at line -1031, col 8:
declaration uses `sorry`

warning at line -1011, col 8:
declaration uses `sorry`

warning at line -984, col 8:
declaration uses `sorry`

warning at line -961, col 8:
declaration uses `sorry`

warning at line -881, col 8:
declaration uses `sorry`

warning at line -861, col 8:
declaration uses `sorry`

warning at line -817, col 8:
declaration uses `sorry`

warning at line -765, col 8:
declaration uses `sorry`

warning at line -747, col 8:
declaration uses `sorry`

warning at line -703, col 8:
declaration uses `sorry`

warning at line -678, col 8:
declaration uses `sorry`

warning at line -620, col 8:
declaration uses `sorry`

warning at line -608, col 8:
declaration uses `sorry`

warning at line -532, col 8:
declaration uses `sorry`

warning at line -468, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -454, col 8:
declaration uses `sorry`

warning at line -404, col 8:
declaration uses `sorry`

warning at line -362, col 8:
declaration uses `sorry`

warning at line -312, col 8:
declaration uses `sorry`

warning at line -247, col 8:
declaration uses `sorry`

warning at line -231, col 8:
declaration uses `sorry`

warning at line -215, col 8:
declaration uses `sorry`

warning at line -191, col 8:
declaration uses `sorry`

warning at line -171, col 8:
declaration uses `sorry`

warning at line -148, col 8:
declaration uses `sorry`

warning at line -111, col 8:
declaration uses `sorry`

warning at line -99, col 8:
declaration uses `sorry`

warning at line -82, col 8:
declaration uses `sorry`

warning at line -65, col 8:
declaration uses `sorry`

warning at line -46, col 8:
declaration uses `sorry`

warning at line -32, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · failed

```lean
theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_goal_1 : ∀
  (T : TimeScale) (ω : ℕ),
  ∀ a ∈ T.R_rd,
    ∀ (x : ↑T.carrier → ℝ),
      (∃ t, x t ≠ 0) →
        x ∈ T.omegaPeriodicFunctions ω →
          (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (a t * x t)) →
            ∀ (t : ↑T.carrier), x (T.iteratedShift ω t) = T.timeScaleExp a (T.iteratedShift ω t) t * x t := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.11916 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_goal_1 : ∀
  (T : TimeScale) (ω : ℕ),
  ∀ a ∈ T.R_rd,
    ∀ (x : ↑T.carrier → ℝ),
      (∃ t, x t ≠ 0) →
        x ∈ T.omegaPeriodicFunctions ω →
          (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (a t * x t)) →
            ∀ (t : ↑T.carrier), x (T.iteratedShift ω t) = T.timeScaleExp a (T.iteratedShift ω t) t * x t := by
  intro T ω a ha x hxne hxper hxsol t
  let E : FirstOrderLinearNonhomogeneousDynamicEquation T :=
    { p := a, f := fun _ : T.carrier => 0 }
  have hE : E.IsRegressive := by
    change a ∈ R_rd T
    exact ha
  have hy : ∀ s : T.carrier, s ∈ kappa T →
      IsDeltaDifferentiableAt T x s (E.p s * x s + E.f s) := by
    intro s hs
    simpa [E] using hxsol s hs
  have hvar := variation_of_constants_formula_direct T E hE t (x t) x rfl hy
  have hzero : IsPreAntiderivative T (fun _ : T.carrier => (0 : ℝ))
      (fun τ : T.carrier =>
        timeScaleExp T E.p (iteratedShift T ω t) (T.sigma τ) * E.f τ) := by
    refine ⟨fun s hs => ?_⟩
    first
    | simpa [E] using isDeltaDifferentiableAt_const T (0 : ℝ) s hs
    | simpa [E] using isDeltaDifferentiableAt_const (0 : ℝ) s hs
    | simpa [E] using isDeltaDifferentiableAt_const T 0 s hs
    | simpa [E] using isDeltaDifferentiableAt_const 0 s hs
    | simpa [E] using IsDeltaDifferentiableAt.const T (0 : ℝ) s hs
    | simpa [E] using IsDeltaDifferentiableAt.const (0 : ℝ) s hs
    | simpa [E] using isDeltaDifferentiableAt_const T s hs (0 : ℝ)
    | simpa [E] using isDeltaDifferentiableAt_const_zero T s hs
    | simpa [E] using isDeltaDifferentiableAt_const_fun T (0 : ℝ) s hs
  have hmain := hvar (iteratedShift T ω t) (fun _ : T.carrier => (0 : ℝ)) hzero
  simpa [E, cauchyIntegral] using hmain

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | unsolved goals | 2 |
| 2 | ✘ | ✘ | ✘ | Unknown identifier `isPreAntiderivative_const_zero` | 2 |
| 3 | ✘ | ✘ | ✘ | Tactic `introN` failed: There are no additional binders or `let` bindings in the goal to introduce | 0 |
| 4 | ✘ | ✘ | ✘ | Insufficient number of fields for `⟨...⟩` constructor: Constructor `Exists.intro` has 2 explicit field, but only 1 was provided; Application type mismatch: The argument; No goals to be solved | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_goal_1 : ∀
  (T : TimeScale) (ω : ℕ),
  ∀ a ∈ T.R_rd,
    ∀ (x : ↑T.carrier → ℝ),
      (∃ t, x t ≠ 0) →
        x ∈ T.omegaPeriodicFunctions ω →
          (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (a t * x t)) →
            ∀ (t : ↑T.carrier), x (T.iteratedShift ω t) = T.timeScaleExp a (T.iteratedShift ω t) t * x t := by
  intro T ω a ha x hxne hxper hxsol t
  let E : FirstOrderLinearNonhomogeneousDynamicEquation T :=
    { p := a, f := fun _ : T.carrier => 0 }
  have hE : E.IsRegressive := by
    change a ∈ R_rd T
    exact ha
  have hy : ∀ s : T.carrier, s ∈ kappa T →
      IsDeltaDifferentiableAt T x s (E.p s * x s + E.f s) := by
    intro s hs
    simpa [E] using hxsol s hs
  have hvar := variation_of_constants_formula_direct T E hE t (x t) x rfl hy
  have hzero : IsPreAntiderivative T (fun _ : T.carrier => (0 : ℝ))
      (fun τ : T.carrier =>
        timeScaleExp T E.p (iteratedShift T ω t) (T.sigma τ) * E.f τ) := by
    simp only [E]
    simp [IsPreAntiderivative]
  have hmain := hvar (iteratedShift T ω t) (fun _ : T.carrier => (0 : ℝ)) hzero
  simpa [E, cauchyIntegral] using hmain

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 24, col 73:
unsolved goals
T : TimeScale
ω : ℕ
a : ↑T.carrier → ℝ
ha : a ∈ T.R_rd
x : ↑T.carrier → ℝ
hxne : ∃ t, x t ≠ 0
hxper : x ∈ T.omegaPeriodicFunctions ω
hxsol : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (a t * x t)
t : ↑T.carrier
E : T.FirstOrderLinearNonhomogeneousDynamicEquation := { p := a, f := fun x => 0 }
hE : E.IsRegressive
hy : ∀ s ∈ T.kappa, T.IsDeltaDifferentiableAt x s (E.p s * x s + E.f s)
hvar :
  ∀ (t_1 : ↑T.carrier) (F : ↑T.carrier → ℝ)
    (hF : T.IsPreAntiderivative F fun τ => T.timeScaleExp E.p t_1 (T.sigma τ) * E.f τ),
    x t_1 =
      T.timeScaleExp E.p t_1 t * x t + T.cauchyIntegral (fun τ => T.timeScaleExp E.p t_1 (T.sigma τ) * E.f τ) F hF t t_1
⊢ ∃ D,
    ∃ (h : T.IsPredifferentiableWithRegionOfDifferentiation (fun x => 0) D),
      ∀ (a : ℝ) (b : a ∈ T.carrier) (ht : ⟨a, b⟩ ∈ D), T.deltaDerivative (fun x => 0) ⟨a, b⟩ ⋯ = 0
```

- loogle `cauchyIntegral` → (no hits) · error: unknown identifier 'cauchyIntegral'

- loogle `IsPreAntiderivative` → (no hits) · error: unknown identifier 'IsPreAntiderivative'

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_goal_1 : ∀
  (T : TimeScale) (ω : ℕ),
  ∀ a ∈ T.R_rd,
    ∀ (x : ↑T.carrier → ℝ),
      (∃ t, x t ≠ 0) →
        x ∈ T.omegaPeriodicFunctions ω →
          (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (a t * x t)) →
            ∀ (t : ↑T.carrier), x (T.iteratedShift ω t) = T.timeScaleExp a (T.iteratedShift ω t) t * x t := by
  intro T ω a ha x hxne hxper hxsol t
  let E : FirstOrderLinearNonhomogeneousDynamicEquation T :=
    { p := a, f := fun _ : T.carrier => 0 }
  have hE : E.IsRegressive := by
    change a ∈ R_rd T
    exact ha
  have hy : ∀ s : T.carrier, s ∈ kappa T →
      IsDeltaDifferentiableAt T x s (E.p s * x s + E.f s) := by
    intro s hs
    simpa [E] using hxsol s hs
  have hvar := variation_of_constants_formula_direct T E hE t (x t) x rfl hy
  have hzero : IsPreAntiderivative T (fun _ : T.carrier => (0 : ℝ))
      (fun τ : T.carrier =>
        timeScaleExp T E.p (iteratedShift T ω t) (T.sigma τ) * E.f τ) := by
    simp only [E, mul_zero]
    first
    | exact isPreAntiderivative_const T (0 : ℝ)
    | exact isPreAntiderivative_const T
    | exact isPreAntiderivative_zero T
    | exact isPreAntiderivative_const_zero T
  have hmain := hvar (iteratedShift T ω t) (fun _ : T.carrier => (0 : ℝ)) hzero
  simpa [E, cauchyIntegral] using hmain

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 30, col 12:
Unknown identifier `isPreAntiderivative_const_zero`
```

- leansearch `cauchyIntegral zero function equals zero` → `MeasureTheory.setToFun_zero`, `MeasureTheory.setToFun_zero_left`, `BoxIntegral.integral_zero`, `DiffContOnCl.circleIntegral_sub_inv_smul`, `MeasureTheory.integral_zero`, `circleIntegral.integral_radius_zero`, `Complex.integral_boundary_rect_eq_zero_of_differentiableOn`, `DifferentiableOn.circleIntegral_sub_inv_smul`

- leansearch `IsPreAntiderivative constant zero` → `deriv_intCast`, `deriv_const`, `is_const_of_deriv_eq_zero`, `deriv_const'`, `IsOpen.exists_is_const_of_deriv_eq_zero`, `derivWithin_const`, `hasDerivAt_natCast`, `hasDerivWithinAt_ofNat`

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_goal_1 : ∀
  (T : TimeScale) (ω : ℕ),
  ∀ a ∈ T.R_rd,
    ∀ (x : ↑T.carrier → ℝ),
      (∃ t, x t ≠ 0) →
        x ∈ T.omegaPeriodicFunctions ω →
          (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (a t * x t)) →
            ∀ (t : ↑T.carrier), x (T.iteratedShift ω t) = T.timeScaleExp a (T.iteratedShift ω t) t * x t := by
  intro T ω a ha x hxne hxper hxsol t
  let E : FirstOrderLinearNonhomogeneousDynamicEquation T :=
    { p := a, f := fun _ : T.carrier => 0 }
  have hE : E.IsRegressive := by
    change a ∈ R_rd T
    exact ha
  have hy : ∀ s : T.carrier, s ∈ kappa T →
      IsDeltaDifferentiableAt T x s (E.p s * x s + E.f s) := by
    intro s hs
    simpa [E] using hxsol s hs
  have hvar := variation_of_constants_formula_direct T E hE t (x t) x rfl hy
  have hzero : IsPreAntiderivative T (fun _ : T.carrier => (0 : ℝ))
      (fun τ : T.carrier =>
        timeScaleExp T E.p (iteratedShift T ω t) (T.sigma τ) * E.f τ) := by
    have hc : IsPreAntiderivative T (fun _ : T.carrier => (0 : ℝ))
        (fun _ : T.carrier => (0 : ℝ)) := by
      first
      | simpa using isPreAntiderivative_const T (0 : ℝ)
      | simpa using isPreAntiderivative_const (0 : ℝ)
      | simpa using isPreAntiderivative_const (0 : ℝ) T
      | simpa using isPreAntiderivative_zero T
      | simpa using isPreAntiderivative_zero
      | simpa using isPreAntiderivative_const_zero T
      | simpa using isPreAntiderivative_const_zero
      | simpa using isPreAntiderivative_const_fun T (0 : ℝ)
      | simpa using isPreAntiderivative_const_fun (0 : ℝ)
      | simpa using IsPreAntiderivative.const T (0 : ℝ)
      | simpa using IsPreAntiderivative.const (0 : ℝ)
      | simpa using IsPreAntiderivative.zero T
      | simpa using IsPreAntiderivative.zero
      | (intro s hs
         first
         | exact isDeltaDifferentiableAt_const T (0 : ℝ) s hs
         | exact isDeltaDifferentiableAt_const (0 : ℝ) s hs
         | exact isDeltaDifferentiableAt_const T (0 : ℝ) s
         | exact isDeltaDifferentiableAt_const (0 : ℝ) s
         | exact IsDeltaDifferentiableAt.const T (0 : ℝ) s hs
         | exact IsDeltaDifferentiableAt.const (0 : ℝ) s hs
         | exact IsDeltaDifferentiableAt.const T (0 : ℝ) s
         | exact IsDeltaDifferentiableAt.const (0 : ℝ) s)
    simpa [E] using hc
  have hmain := hvar (iteratedShift T ω t) (fun _ : T.carrier => (0 : ℝ)) hzero
  simpa [E, cauchyIntegral] using hmain

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 41, col 15:
Tactic `introN` failed: There are no additional binders or `let` bindings in the goal to introduce

T : TimeScale
ω : ℕ
a : ↑T.carrier → ℝ
ha : a ∈ T.R_rd
x : ↑T.carrier → ℝ
hxne : ∃ t, x t ≠ 0
hxper : x ∈ T.omegaPeriodicFunctions ω
hxsol : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (a t * x t)
t : ↑T.carrier
E : T.FirstOrderLinearNonhomogeneousDynamicEquation := { p := a, f := fun x => 0 }
hE : E.IsRegressive
hy : ∀ s ∈ T.kappa, T.IsDeltaDifferentiableAt x s (E.p s * x s + E.f s)
hvar :
  ∀ (t_1 : ↑T.carrier) (F : ↑T.carrier → ℝ)
    (hF : T.IsPreAntiderivative F fun τ => T.timeScaleExp E.p t_1 (T.sigma τ) * E.f τ),
    x t_1 =
      T.timeScaleExp E.p t_1 t * x t + T.cauchyIntegral (fun τ => T.timeScaleExp E.p t_1 (T.sigma τ) * E.f τ) F hF t t_1
⊢ T.IsPreAntiderivative (fun x => 0) fun x => 0
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_goal_1 : ∀
  (T : TimeScale) (ω : ℕ),
  ∀ a ∈ T.R_rd,
    ∀ (x : ↑T.carrier → ℝ),
      (∃ t, x t ≠ 0) →
        x ∈ T.omegaPeriodicFunctions ω →
          (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (a t * x t)) →
            ∀ (t : ↑T.carrier), x (T.iteratedShift ω t) = T.timeScaleExp a (T.iteratedShift ω t) t * x t := by
  intro T ω a ha x hxne hxper hxsol t
  let E : FirstOrderLinearNonhomogeneousDynamicEquation T :=
    { p := a, f := fun _ : T.carrier => 0 }
  have hE : E.IsRegressive := by
    change a ∈ R_rd T
    exact ha
  have hy : ∀ s : T.carrier, s ∈ kappa T →
      IsDeltaDifferentiableAt T x s (E.p s * x s + E.f s) := by
    intro s hs
    simpa [E] using hxsol s hs
  have hvar := variation_of_constants_formula_direct T E hE t (x t) x rfl hy
  have hzero : IsPreAntiderivative T (fun _ : T.carrier => (0 : ℝ))
      (fun τ : T.carrier =>
        timeScaleExp T E.p (iteratedShift T ω t) (T.sigma τ) * E.f τ) := by
    refine ⟨fun s hs => ?_⟩
    first
    | simpa [E] using isDeltaDifferentiableAt_const T (0 : ℝ) s hs
    | simpa [E] using isDeltaDifferentiableAt_const (0 : ℝ) s hs
    | simpa [E] using isDeltaDifferentiableAt_const T 0 s hs
    | simpa [E] using isDeltaDifferentiableAt_const 0 s hs
    | simpa [E] using IsDeltaDifferentiableAt.const T (0 : ℝ) s hs
    | simpa [E] using IsDeltaDifferentiableAt.const (0 : ℝ) s hs
    | simpa [E] using isDeltaDifferentiableAt_const T s hs (0 : ℝ)
    | simpa [E] using isDeltaDifferentiableAt_const_zero T s hs
    | simpa [E] using isDeltaDifferentiableAt_const_fun T (0 : ℝ) s hs
  have hmain := hvar (iteratedShift T ω t) (fun _ : T.carrier => (0 : ℝ)) hzero
  simpa [E, cauchyIntegral] using hmain

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 25, col 11:
Insufficient number of fields for `⟨...⟩` constructor: Constructor `Exists.intro` has 2 explicit field, but only 1 was provided

error at line 25, col 12:
Application type mismatch: The argument
  fun s hs => ?m.111
has type
  (s : ↑T.carrier) → (hs : ?m.112 s) → ?m.113 s hs
but is expected to have type
  Set ↑T.carrier
in the application
  Exists.intro fun s hs => ?m.111

error at line 35, col 6:
No goals to be solved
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
theorem periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative
    (T : TimeScale) (ω : ℕ) (a : T.carrier → ℝ)
    (ha : a ∈ R_rd T) :
    (∃ x : T.carrier → ℝ,
      (∃ t : T.carrier, x t ≠ 0) ∧
      x ∈ omegaPeriodicFunctions T ω ∧
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T x t (a t * x t)) →
    (fun t : T.carrier =>
      (a t + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
        omegaPeriodicFunctions T ω := by
  intro hx
  rcases hx with ⟨x, hx_nontriv, hx_per, hx_sol⟩
  have h_exp_repr :
      ∀ t : T.carrier,
        x (iteratedShift T ω t) =
          timeScaleExp T a (iteratedShift T ω t) t * x t := by
    sorry
  have h_periodic_relation :
      ∀ t : T.carrier, t ∈ kappa T →
        x t =
          (T.mu (iteratedShift T ω t) / T.mu t) *
            x (iteratedShift T ω t) := by
    sorry
  have h_x_ne : ∀ t : T.carrier, x t ≠ 0 := by
    sorry
  have h_prod_one :
      ∀ t : T.carrier, t ∈ kappa T →
        (T.mu (iteratedShift T ω t) / T.mu t) *
          timeScaleExp T a (iteratedShift T ω t) t = 1 := by
    sorry
  have h_derivative_zero :
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T
          (fun s : T.carrier =>
            (T.mu (iteratedShift T ω s) / T.mu s) *
              timeScaleExp T a (iteratedShift T ω s) s)
          t 0 := by
    sorry
  have h_lemma_2_4_2 :
      (∀ t : T.carrier, t ∈ kappa T →
        (T.mu (iteratedShift T ω t) / T.mu t) *
          timeScaleExp T a (iteratedShift T ω t) t = 1) →
      (fun t : T.carrier =>
        (a t + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
          omegaPeriodicFunctions T ω := by
    sorry
  exact h_lemma_2_4_2 h_prod_one

#print axioms periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
