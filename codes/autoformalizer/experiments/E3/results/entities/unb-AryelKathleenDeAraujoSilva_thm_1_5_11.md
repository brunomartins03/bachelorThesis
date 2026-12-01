# unb-AryelKathleenDeAraujoSilva_thm_1_5_11

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 7 |
| PDF page / label / title | 50 / 1.5.11 / Variation of Constants Formula, see [2, Theorem 2.74] |
| section | 1.5 The Regressive Group |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (weaker conclusion) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.8571428571428571 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.6 |

## Informal statement

```latex
Suppose $y^{\Delta}=$ $p(t) y+f(t)$ is regressive. Let $t_{0} \in \mathbb{T}$ and $x_{0} \in \mathbb{R}$. The unique solution of the initial value problem

$$
x^{\Delta}=-p(t) x^{\sigma}+f(t), \quad x\left(t_{0}\right)=x_{0}
$$

is given by

$$
x(t)=e_{\ominus p}\left(t, t_{0}\right) x_{0}+\int_{t_{0}}^{t} e_{\ominus p}(t, \tau) f(\tau) \Delta \tau .
$$
```

## Informal proof

```latex
Let us consider that

$$
x^{\Delta}=-p(t) x^{\sigma}(t)+f(t), \quad x\left(t_{0}\right)=x_{0}
$$

has a solution $x(t)$. Hence,

$$
\begin{aligned}
e_{p}\left(t, t_{0}\right) f(t) & =e_{p}\left(t, t_{0}\right) x^{\Delta}+e_{p}\left(t, t_{0}\right) p(t) x^{\sigma}(t) \\
& =\left[e_{p}\left(\cdot, t_{0}\right) x\right]^{\Delta}(t) .
\end{aligned}
$$

Integrating from $t_{0}$ to $t$ and applying Fundamental Theorem of Calculus, we have

$$
\begin{aligned}
\int_{t_{0}}^{t}\left[e_{p}\left(\tau, t_{0}\right) f(\tau)\right] \Delta \tau & =\int_{t_{0}}^{t}\left[e_{p}\left(\tau, t_{0}\right) x(\tau)\right]^{\Delta} \Delta \tau \\
& =e_{p}\left(t, t_{0}\right) x(t)-e_{p}\left(t_{0}, t_{0}\right) x\left(t_{0}\right) \\
& =e_{p}\left(t, t_{0}\right) x(t)-x_{0} .
\end{aligned}
$$

Thus, we write

$$
\begin{aligned}
x(t) & =\frac{x_{0}}{e_{p}\left(t, t_{0}\right)}+\frac{\int_{t_{0}}^{t}\left[e_{p}\left(\tau, t_{0}\right) f(\tau)\right] \Delta \tau}{e_{p}\left(t, t_{0}\right)} \\
& =e_{\ominus p}\left(t, t_{0}\right) x_{0}+\int_{t_{0}}^{t} e_{\ominus p}(t, \tau) f(\tau) \Delta \tau,
\end{aligned}
$$

proving the result.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
$\sigma$ denotes the forward jump operator.
$\mu$ denotes the graininess function.
For a function $x$, $x^\sigma(t)=x(\sigma(t))$.
$x^\Delta$ denotes the delta derivative of $x$.
$\int_a^b x(t)\Delta t$ denotes the delta integral of $x$ from $a$ to $b$.
$\mathcal R$ denotes the set of regressive and rd-continuous functions.
$\ominus$ denotes circle minus subtraction.
$e_p(t,s)$ denotes the exponential function.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_2](unb-AryelKathleenDeAraujoSilva_def_1_5_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_10](unb-AryelKathleenDeAraujoSilva_def_1_5_10.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_2](unb-AryelKathleenDeAraujoSilva_def_1_5_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_10](unb-AryelKathleenDeAraujoSilva_def_1_5_10.md), [unb-AryelKathleenDeAraujoSilva_thm_1_2_7](unb-AryelKathleenDeAraujoSilva_thm_1_2_7.md), [unb-AryelKathleenDeAraujoSilva_thm_1_3_10](unb-AryelKathleenDeAraujoSilva_thm_1_3_10.md), [unb-AryelKathleenDeAraujoSilva_thm_1_5_6](unb-AryelKathleenDeAraujoSilva_thm_1_5_6.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing** (the reason could not be parsed from the answer; raw answer below)

```text
{"mathlib_gap":"missing","reason":"Mathlib does not currently develop time-scale calculus, including the delta derivative/integral, regressive functions, or the time-scale exponential \(e_{\ominus p}\), so this theorem is not available or buildable from existing Mathlib."}
```

LeanSearch top hits: none

LeanSearch error: request failed (HTTPError)

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01468 |

### Final Lean code

```lean
namespace TimeScale

/-- Variation of constants formula for a regressive first-order linear
nonhomogeneous dynamic equation `y^Δ = p(t) y + f(t)`: the unique solution of
the initial value problem `x^Δ = -p(t) x^σ + f(t)`, `x(t₀) = x₀` is
`x(t) = e_{⊖p}(t, t₀) x₀ + ∫_{t₀}^t e_{⊖p}(t, τ) f(τ) Δτ`. -/
theorem variation_of_constants_formula
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (x0 : ℝ)
    (x : T.carrier → ℝ)
    (hx0 : x t0 = x0)
    (hx : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T x t
        (- E.p t * x (T.sigma t) + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier =>
            timeScaleExp T (circleNeg T E.p) t τ * E.f τ)),
        x t = timeScaleExp T (circleNeg T E.p) t t0 * x0 +
          cauchyIntegral T
            (fun τ : T.carrier =>
              timeScaleExp T (circleNeg T E.p) t τ * E.f τ)
            F hF t0 t := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: weaker conclusion

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, with $\kappa(\mathbb{T})$ denoting its $\kappa$-set (the set $\mathbb{T}$ with its right endpoint removed, if it has one), $\sigma$ the forward jump operator, and $\Delta$ the delta derivative.

Let $p, f : \mathbb{T} \to \mathbb{R}$ be the coefficient functions of the first-order linear nonhomogeneous dynamic equation
$$y^\Delta = p(t)\,y + f(t),$$
and assume this equation is **regressive**. Let $e_{\ominus p}(t,\tau)$ denote the time-scale exponential function for the circle-minus transform $\ominus p$ of $p$, so that $e_{\ominus p}(t,\cdot)$ is evaluated at $\tau$ with $t$ fixed.

Let $t_0 \in \mathbb{T}$ and $x_0 \in \mathbb{R}$. Let $x : \mathbb{T} \to \mathbb{R}$ satisfy:

1. **Initial condition:** $x(t_0) = x_0$.
2. **Differential equation:** for every $t \in \kappa(\mathbb{T})$, $x$ is delta-differentiable at $t$ and
$$x^\Delta(t) = -p(t)\,x(\sigma(t)) + f(t).$$

**Conclusion.** For every $t \in \mathbb{T}$ and every function $F : \mathbb{T} \to \mathbb{R}$ that is a pre-antiderivative of the function
$$\tau \mapsto e_{\ominus p}(t,\tau)\,f(\tau)$$
on $\mathbb{T}$, we have
$$x(t) = e_{\ominus p}(t,t_0)\,x_0 + \int_{t_0}^{t} e_{\ominus p}(t,\tau)\,f(\tau)\,\Delta\tau,$$
where the integral is the Cauchy integral of $\tau \mapsto e_{\ominus p}(t,\tau) f(\tau)$ with respect to the pre-antiderivative $F$, taken from $t_0$ to $t$.

## Remarks

- The hypothesis $F$ is a pre-antiderivative is part of the hypothesis `hF`, and it is required for the integral to be defined by the Cauchy integral construction. The integrand depends on the outer variable $t$, so the pre-antiderivative $F$ is chosen separately for each $t$.
- The claim is the variation-of-constants formula for the nonhomogeneous equation. Its uniqueness part is not stated here.
- I have assumed the Lean names have the meanings given in the docstring. The precise definitions of `IsRegressive`, `IsPreAntiderivative`, `cauchyIntegral`, and `IsDeltaDifferentiableAt` are not included in the declaration, so the English above relies on their standard meanings.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "weaker conclusion"}
```

Statement A asserts that the formula is the solution of the initial value problem, which includes both that the formula solves the equation and that any solution equals it. Statement B only shows that any solution $x$ equals the formula. It never shows that the formula satisfies the differential equation and initial condition, so the existence part is missing. The remarks also say the uniqueness part is not stated, so B is strictly weaker.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Variation of constants formula for a regressive first-order linear
nonhomogeneous dynamic equation `y^Δ = p(t) y + f(t)`: the unique solution of
the initial value problem `x^Δ = -p(t) x^σ + f(t)`, `x(t₀) = x₀` is
`x(t) = e_{⊖p}(t, t₀) x₀ + ∫_{t₀}^t e_{⊖p}(t, τ) f(τ) Δτ`. -/
theorem variation_of_constants_formula
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (x0 : ℝ)
    (x : T.carrier → ℝ)
    (hx0 : x t0 = x0)
    (hx : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T x t
        (- E.p t * x (T.sigma t) + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier =>
            timeScaleExp T (circleNeg T E.p) t τ * E.f τ)),
        x t = timeScaleExp T (circleNeg T E.p) t t0 * x0 +
          cauchyIntegral T
            (fun τ : T.carrier =>
              timeScaleExp T (circleNeg T E.p) t τ * E.f τ)
            F hF t0 t := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -938, col 8:
declaration uses `sorry`

warning at line -853, col 8:
declaration uses `sorry`

warning at line -830, col 8:
declaration uses `sorry`

warning at line -807, col 8:
declaration uses `sorry`

warning at line -678, col 8:
declaration uses `sorry`

warning at line -639, col 8:
declaration uses `sorry`

warning at line -623, col 8:
declaration uses `sorry`

warning at line -595, col 8:
declaration uses `sorry`

warning at line -546, col 8:
declaration uses `sorry`

warning at line -536, col 8:
declaration uses `sorry`

warning at line -522, col 8:
declaration uses `sorry`

warning at line -508, col 8:
declaration uses `sorry`

warning at line -450, col 8:
declaration uses `sorry`

warning at line -337, col 8:
declaration uses `sorry`

warning at line -320, col 8:
declaration uses `sorry`

warning at line -300, col 8:
declaration uses `sorry`

warning at line -273, col 8:
declaration uses `sorry`

warning at line -250, col 8:
declaration uses `sorry`

warning at line -170, col 8:
declaration uses `sorry`

warning at line -150, col 8:
declaration uses `sorry`

warning at line -106, col 8:
declaration uses `sorry`

warning at line -54, col 8:
declaration uses `sorry`

warning at line -36, col 8:
declaration uses `sorry`

warning at line 7, col 8:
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
| goals skipped (budget) | 3 |
| cost (skeleton + goals) | $0.13819 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01184 |

```lean
theorem variation_of_constants_formula
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (x0 : ℝ)
    (x : T.carrier → ℝ)
    (hx0 : x t0 = x0)
    (hx : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T x t
        (- E.p t * x (T.sigma t) + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier =>
            timeScaleExp T (circleNeg T E.p) t τ * E.f τ)),
        x t = timeScaleExp T (circleNeg T E.p) t t0 * x0 +
          cauchyIntegral T
            (fun τ : T.carrier =>
              timeScaleExp T (circleNeg T E.p) t τ * E.f τ)
            F hF t0 t := by
  have h_derivative :
      ∀ (t : T.carrier), t ∈ kappa T →
        IsDeltaDifferentiableAt T
          (fun τ : T.carrier => timeScaleExp T E.p τ t0 * x τ) t
          (timeScaleExp T E.p t t0 * E.f t) := by sorry
  have h_integrated :
      ∀ (t : T.carrier) (G : T.carrier → ℝ)
        (hG : IsPreAntiderivative T G
          (fun τ : T.carrier => timeScaleExp T E.p τ t0 * E.f τ)),
        cauchyIntegral T
          (fun τ : T.carrier => timeScaleExp T E.p τ t0 * E.f τ)
          G hG t0 t =
        timeScaleExp T E.p t t0 * x t - x0 := by sorry
  have h_exponential_quotient :
      ∀ (t τ : T.carrier),
        timeScaleExp T (circleNeg T E.p) t τ =
          timeScaleExp T E.p τ t0 / timeScaleExp T E.p t t0 := by sorry
  have h_formula :
      ∀ t : T.carrier,
        ∀ (F : T.carrier → ℝ)
          (hF : IsPreAntiderivative T F
            (fun τ : T.carrier =>
              timeScaleExp T (circleNeg T E.p) t τ * E.f τ)),
          x t = timeScaleExp T (circleNeg T E.p) t t0 * x0 +
            cauchyIntegral T
              (fun τ : T.carrier =>
                timeScaleExp T (circleNeg T E.p) t τ * E.f τ)
              F hF t0 t := by sorry
  exact h_formula
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem variation_of_constants_formula
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (x0 : ℝ)
    (x : T.carrier → ℝ)
    (hx0 : x t0 = x0)
    (hx : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T x t
        (- E.p t * x (T.sigma t) + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier =>
            timeScaleExp T (circleNeg T E.p) t τ * E.f τ)),
        x t = timeScaleExp T (circleNeg T E.p) t t0 * x0 +
          cauchyIntegral T
            (fun τ : T.carrier =>
              timeScaleExp T (circleNeg T E.p) t τ * E.f τ)
            F hF t0 t := by
  have h_derivative :
      ∀ (t : T.carrier), t ∈ kappa T →
        IsDeltaDifferentiableAt T
          (fun τ : T.carrier => timeScaleExp T E.p τ t0 * x τ) t
          (timeScaleExp T E.p t t0 * E.f t) := by sorry
  have h_integrated :
      ∀ (t : T.carrier) (G : T.carrier → ℝ)
        (hG : IsPreAntiderivative T G
          (fun τ : T.carrier => timeScaleExp T E.p τ t0 * E.f τ)),
        cauchyIntegral T
          (fun τ : T.carrier => timeScaleExp T E.p τ t0 * E.f τ)
          G hG t0 t =
        timeScaleExp T E.p t t0 * x t - x0 := by sorry
  have h_exponential_quotient :
      ∀ (t τ : T.carrier),
        timeScaleExp T (circleNeg T E.p) t τ =
          timeScaleExp T E.p τ t0 / timeScaleExp T E.p t t0 := by sorry
  have h_formula :
      ∀ t : T.carrier,
        ∀ (F : T.carrier → ℝ)
          (hF : IsPreAntiderivative T F
            (fun τ : T.carrier =>
              timeScaleExp T (circleNeg T E.p) t τ * E.f τ)),
          x t = timeScaleExp T (circleNeg T E.p) t t0 * x0 +
            cauchyIntegral T
              (fun τ : T.carrier =>
                timeScaleExp T (circleNeg T E.p) t τ * E.f τ)
              F hF t0 t := by sorry
  exact h_formula
```

Compiler feedback sent back to the model:

```
warning at line -940, col 8:
declaration uses `sorry`

warning at line -855, col 8:
declaration uses `sorry`

warning at line -832, col 8:
declaration uses `sorry`

warning at line -809, col 8:
declaration uses `sorry`

warning at line -680, col 8:
declaration uses `sorry`

warning at line -641, col 8:
declaration uses `sorry`

warning at line -625, col 8:
declaration uses `sorry`

warning at line -597, col 8:
declaration uses `sorry`

warning at line -548, col 8:
declaration uses `sorry`

warning at line -538, col 8:
declaration uses `sorry`

warning at line -524, col 8:
declaration uses `sorry`

warning at line -510, col 8:
declaration uses `sorry`

warning at line -452, col 8:
declaration uses `sorry`

warning at line -339, col 8:
declaration uses `sorry`

warning at line -322, col 8:
declaration uses `sorry`

warning at line -302, col 8:
declaration uses `sorry`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -252, col 8:
declaration uses `sorry`

warning at line -172, col 8:
declaration uses `sorry`

warning at line -152, col 8:
declaration uses `sorry`

warning at line -108, col 8:
declaration uses `sorry`

warning at line -56, col 8:
declaration uses `sorry`

warning at line -38, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · failed

```lean
theorem variation_of_constants_formula_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (x0 : ℝ) (x : ↑T.carrier → ℝ),
      x t0 = x0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t
              (T.timeScaleExp E.p t t0 * E.f t) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.12635 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (x0 : ℝ) (x : ↑T.carrier → ℝ),
      x t0 = x0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t
              (T.timeScaleExp E.p t t0 * E.f t) := by
  intro T E hE t0 x0 x hx0 hx t ht
  have hE' : E.homogeneous.IsRegressive := by
    simpa [FirstOrderLinearDynamicEquation.IsRegressive,
      FirstOrderLinearNonhomogeneousDynamicEquation.homogeneous] using hE
  have h_exp : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E.p u t0) t
      (E.p t * T.timeScaleExp E.p t t0) := by
    have h :=
      (exponential_solves_regressive_linear_dynamic_equation T E.homogeneous hE' t0).2 t ht
    simpa [FirstOrderLinearNonhomogeneousDynamicEquation.homogeneous] using h
  have h_x : T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t) := hx t ht
  first
  | have h_prod := isDeltaDifferentiableAt_mul h_exp h_x
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := isDeltaDifferentiableAt_mul h_x h_exp
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := is_delta_differentiable_at_mul h_exp h_x
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := is_delta_differentiable_at_mul h_x h_exp
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := deltaDerivative_mul h_exp h_x
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := deltaDerivative_mul h_x h_exp
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := delta_derivative_mul h_exp h_x
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := delta_derivative_mul h_x h_exp
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Application type mismatch: The argument; Unknown constant `TimeScale.IsDeltaDifferentiableAt.mul`; unsolved goals | 0 |
| 2 | ✘ | ✘ | ✘ | Type mismatch: After simplification, term ×2; Unknown identifier `mul_delta`; unsolved goals | 4 |
| 3 | ✘ | ✘ | ✘ | Type mismatch: After simplification, term; Unknown constant `TimeScale.IsDeltaDifferentiableAt.mul`; unsolved goals | 0 |
| 4 | ✘ | ✘ | ✘ | Type mismatch: After simplification, term; Unknown identifier `delta_derivative_mul`; unsolved goals | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale
theorem variation_of_constants_formula_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (x0 : ℝ) (x : ↑T.carrier → ℝ),
      x t0 = x0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t
              (T.timeScaleExp E.p t t0 * E.f t) := by
  intro T E hE t0 x0 x hx0 hx t ht
  have h_exp := (exponential_solves_regressive_linear_dynamic_equation T E hE t0).2 t ht
  have h_x := hx t ht
  have h_prod := IsDeltaDifferentiableAt.mul h_x h_exp
  convert h_prod using 1
  · ext τ; ring
  · ring
end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 12, col 73:
Application type mismatch: The argument
  E
has type
  T.FirstOrderLinearNonhomogeneousDynamicEquation
but is expected to have type
  T.FirstOrderLinearDynamicEquation
in the application
  exponential_solves_regressive_linear_dynamic_equation T E

error at line 14, col 17:
Unknown constant `TimeScale.IsDeltaDifferentiableAt.mul`

error at line 10, col 51:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearNonhomogeneousDynamicEquation
hE : E.IsRegressive
t0 : ↑T.carrier
x0 : ℝ
x : ↑T.carrier → ℝ
hx0 : x t0 = x0
hx : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)
t : ↑T.carrier
ht : t ∈ T.kappa
h_exp : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp sorry.p u t0) t (sorry.p t * T.timeScaleExp sorry.p t t0)
h_x : T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)
⊢ T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t (T.timeScaleExp E.p t t0 * E.f t)
```

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (x0 : ℝ) (x : ↑T.carrier → ℝ),
      x t0 = x0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t
              (T.timeScaleExp E.p t t0 * E.f t) := by
  intro T E hE t0 x0 x hx0 hx t ht
  let E0 : T.FirstOrderLinearDynamicEquation := E.homogeneous
  have hE0 : E0.IsRegressive := by simpa [E0] using hE
  have h_exp : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E0.p u t0) t
      (E0.p t * T.timeScaleExp E0.p t t0) :=
    (exponential_solves_regressive_linear_dynamic_equation T E0 hE0 t0).2 t ht
  have h_exp' : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E.p u t0) t
      (E.p t * T.timeScaleExp E.p t t0) := by
    simpa [E0] using h_exp
  have h_x : T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t) := hx t ht
  first
  | have h_prod := IsDeltaDifferentiableAt.mul h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt.mul h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt.mul h_x h_exp' ht
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt.mul h_exp' h_x ht
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt.mul ht h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt.mul ht h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt_mul h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt_mul h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt_mul h_x h_exp' ht
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt_mul h_exp' h_x ht
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt_mul ht h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := IsDeltaDifferentiableAt_mul ht h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := deltaDifferentiableAt_mul h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := deltaDifferentiableAt_mul h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := deltaDifferentiableAt_mul h_x h_exp' ht
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := deltaDifferentiableAt_mul h_exp' h_x ht
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := deltaDifferentiableAt_mul ht h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := deltaDifferentiableAt_mul ht h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := isDeltaDifferentiableAt_mul h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := isDeltaDifferentiableAt_mul h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := delta_differentiableAt_mul h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := delta_differentiableAt_mul h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := mul_deltaDifferentiableAt h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := mul_deltaDifferentiableAt h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := deltaDerivative_mul h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := deltaDerivative_mul h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := delta_derivative_mul h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := delta_derivative_mul h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := delta_mul h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := delta_mul h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := mul_delta h_x h_exp'
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring
  | have h_prod := mul_delta h_exp' h_x
    convert h_prod using 1
    all_goals
      first
      | ext τ; ring
      | ring

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 14, col 35:
Type mismatch: After simplification, term
  hE
 has type
  E.IsRegressive
but is expected to have type
  E.homogeneous.IsRegressive

error at line 20, col 4:
Type mismatch: After simplification, term
  h_exp
 has type
  T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E.homogeneous.p u t0) t
    (E.homogeneous.p t * T.timeScaleExp E.homogeneous.p t t0)
but is expected to have type
  T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E.p u t0) t (E.p t * T.timeScaleExp E.p t t0)

error at line 209, col 19:
Unknown identifier `mul_delta`

error at line 11, col 51:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearNonhomogeneousDynamicEquation
hE : E.IsRegressive
t0 : ↑T.carrier
x0 : ℝ
x : ↑T.carrier → ℝ
hx0 : x t0 = x0
hx : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)
t : ↑T.carrier
ht : t ∈ T.kappa
E0 : T.FirstOrderLinearDynamicEquation := E.homogeneous
hE0 : E0.IsRegressive
h_exp : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E0.p u t0) t (E0.p t * T.timeScaleExp E0.p t t0)
h_exp' : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E.p u t0) t (E.p t * T.timeScaleExp E.p t t0)
h_x : T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)
⊢ T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t (T.timeScaleExp E.p t t0 * E.f t)
```

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

- loogle `TimeScale.IsDeltaDifferentiableAt.mul` → (no hits) · error: unknown identifier 'TimeScale.IsDeltaDifferentiableAt.mul'

- leansearch `product rule delta derivative time scale IsDeltaDifferentiableAt` → `HasDerivAt.fun_mul`, `deriv_smul`, `deriv_mul`, `deriv_fun_mul`, `fderiv_mul'`, `deriv_fun_finset_prod`, `HasDerivAt.finset_prod`, `HasDerivAt.clm_apply`

- leansearch `time scale exponential solves linear dynamic equation product rule` → `HasFDerivWithinAt.exp`, `hasFDerivAt_exp_smul_const_of_mem_ball'`, `hasStrictDerivAt_exp_smul_const'`, `hasDerivAt_exp_smul_const_of_mem_ball'`, `hasFDerivAt_exp_smul_const_of_mem_ball`, `hasDerivAt_exp_smul_const`, `ExpGrowth.le_expGrowthSup_mul`, `VectorFourier.fourierPowSMulRight_apply`

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (x0 : ℝ) (x : ↑T.carrier → ℝ),
      x t0 = x0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t
              (T.timeScaleExp E.p t t0 * E.f t) := by
  intro T E hE t0 x0 x hx0 hx t ht
  have hE0 : E.homogeneous.IsRegressive := by
    simpa only [FirstOrderLinearNonhomogeneousDynamicEquation.IsRegressive,
      FirstOrderLinearNonhomogeneousDynamicEquation.homogeneous] using hE
  have h_exp : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E.p u t0) t
      (E.p t * T.timeScaleExp E.p t t0) := by
    have h :=
      (exponential_solves_regressive_linear_dynamic_equation T E.homogeneous hE0 t0).2 t ht
    simpa [FirstOrderLinearNonhomogeneousDynamicEquation.homogeneous] using h
  have h_x : T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t) := hx t ht
  have h_prod := IsDeltaDifferentiableAt.mul h_x h_exp
  convert h_prod using 1 <;> (try ext τ) <;> ring

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 14, col 4:
Type mismatch: After simplification, term
  hE
 has type
  E.p ∈ T.R_rd
but is expected to have type
  { p := E.p }.IsRegressive

error at line 22, col 17:
Unknown constant `TimeScale.IsDeltaDifferentiableAt.mul`

error at line 11, col 51:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearNonhomogeneousDynamicEquation
hE : E.IsRegressive
t0 : ↑T.carrier
x0 : ℝ
x : ↑T.carrier → ℝ
hx0 : x t0 = x0
hx : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)
t : ↑T.carrier
ht : t ∈ T.kappa
hE0 : E.homogeneous.IsRegressive
h_exp : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E.p u t0) t (E.p t * T.timeScaleExp E.p t t0)
h_x : T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)
⊢ T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t (T.timeScaleExp E.p t t0 * E.f t)
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (x0 : ℝ) (x : ↑T.carrier → ℝ),
      x t0 = x0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t
              (T.timeScaleExp E.p t t0 * E.f t) := by
  intro T E hE t0 x0 x hx0 hx t ht
  have hE' : E.homogeneous.IsRegressive := by
    simpa [FirstOrderLinearDynamicEquation.IsRegressive,
      FirstOrderLinearNonhomogeneousDynamicEquation.homogeneous] using hE
  have h_exp : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E.p u t0) t
      (E.p t * T.timeScaleExp E.p t t0) := by
    have h :=
      (exponential_solves_regressive_linear_dynamic_equation T E.homogeneous hE' t0).2 t ht
    simpa [FirstOrderLinearNonhomogeneousDynamicEquation.homogeneous] using h
  have h_x : T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t) := hx t ht
  first
  | have h_prod := isDeltaDifferentiableAt_mul h_exp h_x
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := isDeltaDifferentiableAt_mul h_x h_exp
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := is_delta_differentiable_at_mul h_exp h_x
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := is_delta_differentiable_at_mul h_x h_exp
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := deltaDerivative_mul h_exp h_x
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := deltaDerivative_mul h_x h_exp
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := delta_derivative_mul h_exp h_x
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring
  | have h_prod := delta_derivative_mul h_x h_exp
    convert h_prod using 1 <;> try (ext τ; ring) <;> ring

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 14, col 4:
Type mismatch: After simplification, term
  hE
 has type
  E.IsRegressive
but is expected to have type
  E.p ∈ T.R_rd

error at line 37, col 19:
Unknown identifier `delta_derivative_mul`

error at line 11, col 51:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearNonhomogeneousDynamicEquation
hE : E.IsRegressive
t0 : ↑T.carrier
x0 : ℝ
x : ↑T.carrier → ℝ
hx0 : x t0 = x0
hx : ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)
t : ↑T.carrier
ht : t ∈ T.kappa
hE' : E.homogeneous.IsRegressive
h_exp : T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp E.p u t0) t (E.p t * T.timeScaleExp E.p t t0)
h_x : T.IsDeltaDifferentiableAt x t (-E.p t * x (T.sigma t) + E.f t)
⊢ T.IsDeltaDifferentiableAt (fun τ => T.timeScaleExp E.p τ t0 * x τ) t (T.timeScaleExp E.p t t0 * E.f t)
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
theorem variation_of_constants_formula
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (x0 : ℝ)
    (x : T.carrier → ℝ)
    (hx0 : x t0 = x0)
    (hx : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T x t
        (- E.p t * x (T.sigma t) + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier =>
            timeScaleExp T (circleNeg T E.p) t τ * E.f τ)),
        x t = timeScaleExp T (circleNeg T E.p) t t0 * x0 +
          cauchyIntegral T
            (fun τ : T.carrier =>
              timeScaleExp T (circleNeg T E.p) t τ * E.f τ)
            F hF t0 t := by
  have h_derivative :
      ∀ (t : T.carrier), t ∈ kappa T →
        IsDeltaDifferentiableAt T
          (fun τ : T.carrier => timeScaleExp T E.p τ t0 * x τ) t
          (timeScaleExp T E.p t t0 * E.f t) := by sorry
  have h_integrated :
      ∀ (t : T.carrier) (G : T.carrier → ℝ)
        (hG : IsPreAntiderivative T G
          (fun τ : T.carrier => timeScaleExp T E.p τ t0 * E.f τ)),
        cauchyIntegral T
          (fun τ : T.carrier => timeScaleExp T E.p τ t0 * E.f τ)
          G hG t0 t =
        timeScaleExp T E.p t t0 * x t - x0 := by sorry
  have h_exponential_quotient :
      ∀ (t τ : T.carrier),
        timeScaleExp T (circleNeg T E.p) t τ =
          timeScaleExp T E.p τ t0 / timeScaleExp T E.p t t0 := by sorry
  have h_formula :
      ∀ t : T.carrier,
        ∀ (F : T.carrier → ℝ)
          (hF : IsPreAntiderivative T F
            (fun τ : T.carrier =>
              timeScaleExp T (circleNeg T E.p) t τ * E.f τ)),
          x t = timeScaleExp T (circleNeg T E.p) t t0 * x0 +
            cauchyIntegral T
              (fun τ : T.carrier =>
                timeScaleExp T (circleNeg T E.p) t τ * E.f τ)
              F hF t0 t := by sorry
  exact h_formula

#print axioms variation_of_constants_formula
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
