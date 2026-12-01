# unb-AryelKathleenDeAraujoSilva_thm_1_5_12

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 8 |
| PDF page / label / title | 51 / 1.5.12 / Variation of Constants, see [2, Theorem 2.77] |
| section | 1.5 The Regressive Group |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✘ (wrong object) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.8333333333333334 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.6363636363636364 |

## Informal statement

```latex
Suppose $y^{\Delta}=p(t) y+$ $f(t)$ is regressive. Let $t_{0} \in \mathbb{T}$ and $y_{0} \in \mathbb{R}$. The unique solution of the initial problem

$$
y^{\Delta}=p(t) y+f(t), \quad y\left(t_{0}\right)=y_{0}
$$

is given by

\begin{equation*}
y(t)=e_{p}\left(t, t_{0}\right) y_{0}+\int_{t_{0}}^{t} e_{p}(t, \sigma(\tau)) f(\tau) \Delta \tau . \tag{1.4}
\end{equation*}
```

## Informal proof

```latex
Since $y^{\sigma}(t)=y(t)+\mu(t) y^{\Delta}(t)$, it follows

$$
y^{\Delta}(t)=p(t)\left[y^{\sigma}(t)-\mu(t) y^{\Delta}(t)\right]+f(t) .
$$

It implies

$$
(1+p(t) \mu(t)) y^{\Delta}(t)=p(t) y^{\sigma}(t)+f(t) .
$$

Hence,

$$
y^{\Delta}(t)=\frac{p(t)}{1+p(t) \mu(t)} y^{\sigma}(t)+\frac{f(t)}{1+p(t) \mu(t)} .
$$

Hence,

$$
y(t)=-\ominus p y^{\sigma}(t)+\frac{f(t)}{1+\mu(t) p(t)} .
$$

Applying Theorem 1.5.11, and using $\ominus(\ominus p)(t)=p(t)$, we have

$$
\begin{aligned}
y(t) & =e_{p}\left(t, t_{0}\right) y_{0}+\int_{t_{0}}^{t} e_{p}(t, \tau) \frac{f(\tau)}{1+\mu(\tau) p(\tau)} \Delta \tau \\
& =e_{p}\left(t, t_{0}\right) y_{0}+\int_{t_{0}}^{t} \frac{f(\tau)}{e_{p}(\tau, t)[1+\mu(\tau) p(\tau)]} \Delta \tau
\end{aligned}
$$

$$
\begin{aligned}
& =e_{p}\left(t, t_{0}\right) y_{0}+\int_{t_{0}}^{t} \frac{f(\tau)}{e_{p}(\sigma(\tau), t)} \Delta \tau \\
& =e_{p}\left(t, t_{0}\right) y_{0}+\int_{t_{0}}^{t} f(\tau) e_{p}(t, \sigma(\tau)) \Delta \tau,
\end{aligned}
$$

obtaining the expression (1.4).
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
$\sigma$ denotes the forward jump operator.
$\mu$ denotes the graininess function.
$\int_{a}^{b} x(t) \Delta t$ denotes the delta integral of $x$ from $a$ to $b$.
$e_{p}(t, s)$ denotes the exponential function.
$\mathcal{R}$ denotes the set of regressive and rd-continuous functions.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_10](unb-AryelKathleenDeAraujoSilva_def_1_5_10.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_10](unb-AryelKathleenDeAraujoSilva_def_1_5_10.md), [unb-AryelKathleenDeAraujoSilva_thm_1_5_11](unb-AryelKathleenDeAraujoSilva_thm_1_5_11.md), [unb-AryelKathleenDeAraujoSilva_thm_1_2_4](unb-AryelKathleenDeAraujoSilva_thm_1_2_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_2](unb-AryelKathleenDeAraujoSilva_def_1_5_2.md), [unb-AryelKathleenDeAraujoSilva_thm_1_5_3](unb-AryelKathleenDeAraujoSilva_thm_1_5_3.md), [unb-AryelKathleenDeAraujoSilva_thm_1_5_6](unb-AryelKathleenDeAraujoSilva_thm_1_5_6.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_thm_1_5_11](unb-AryelKathleenDeAraujoSilva_thm_1_5_11.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not contain time-scale calculus (delta derivatives, regressivity, or the delta exponential), so this theorem requires theory missing from Mathlib.

LeanSearch top hits: none

LeanSearch error: request failed (HTTPError)

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00840 |

### Final Lean code

```lean
namespace TimeScale

theorem variation_of_constants_formula_direct
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y0 : ℝ)
    (y : T.carrier → ℝ)
    (hy0 : y t0 = y0)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)),
        y t = timeScaleExp T E.p t t0 * y0 +
          cauchyIntegral T
            (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)
            F hF t0 t := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, with carrier set $T$ (its points are the elements of $\mathbb{T}$), and let $\sigma$ be its forward jump operator. Let $\mathbb{T}^\kappa$ denote $\mathbb{T}$ with its right endpoint removed, if it has one.

Let $E$ be a first-order linear nonhomogeneous dynamic equation on $\mathbb{T}$ with coefficient $p$ and forcing term $f$, where $p$ and $f$ are functions on $T$. Assume $E$ is regressive.

Let $t_0 \in T$, $y_0 \in \mathbb{R}$, and let $y : T \to \mathbb{R}$ satisfy:

1. $y(t_0) = y_0$.
2. For every $t \in \mathbb{T}^\kappa$, $y$ is delta differentiable at $t$ and
$$y^{\Delta}(t) = p(t)\,y(t) + f(t).$$

**Claim.** For every $t \in T$ and every function $F : T \to \mathbb{R}$ that is a delta pre-antiderivative on $T$ of the function
$$\tau \mapsto e_p(\sigma(\tau), t)\, f(\tau),$$
we have
$$y(t) = e_p(t, t_0)\, y_0 + \int_{t_0}^{t} e_p(\sigma(\tau), t)\, f(\tau)\, \Delta\tau,$$
where the delta integral is the Cauchy integral determined by $F$ (the hypothesis $hF$ certifies that $F$ is such an antiderivative).

Here $e_p(\cdot,\cdot)$ is the time-scale exponential function, written `timeScaleExp T E.p a b` in the Lean code. The notation $e_p(t,t_0)$ and $e_p(\sigma(\tau),t)$ follows the argument order used in the Lean expression `timeScaleExp T E.p t t0` and `timeScaleExp T E.p t (T.sigma τ)`. I have not verified that order against the library's definition.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

The main discrepancy is the integrand kernel. Statement A uses $e_p(t,\sigma(\tau))$, the standard variation-of-constants kernel. Statement B uses $e_p(\sigma(\tau),t)$. For regressive $p$, $e_p(\sigma(\tau),t) = 1/e_p(t,\sigma(\tau))$, so these are different functions unless the Lean argument order is reversed. The prompt says that order was not verified, so the Lean formula may encode the wrong kernel.

Statement B also restricts the differential equation to $\mathbb{T}^\kappa$ rather than all of the domain, which may be a further hypothesis difference. I have not treated it as the deciding issue.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_direct
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y0 : ℝ)
    (y : T.carrier → ℝ)
    (hy0 : y t0 = y0)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)),
        y t = timeScaleExp T E.p t t0 * y0 +
          cauchyIntegral T
            (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)
            F hF t0 t := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -967, col 8:
declaration uses `sorry`

warning at line -882, col 8:
declaration uses `sorry`

warning at line -859, col 8:
declaration uses `sorry`

warning at line -836, col 8:
declaration uses `sorry`

warning at line -707, col 8:
declaration uses `sorry`

warning at line -668, col 8:
declaration uses `sorry`

warning at line -652, col 8:
declaration uses `sorry`

warning at line -624, col 8:
declaration uses `sorry`

warning at line -575, col 8:
declaration uses `sorry`

warning at line -565, col 8:
declaration uses `sorry`

warning at line -551, col 8:
declaration uses `sorry`

warning at line -537, col 8:
declaration uses `sorry`

warning at line -479, col 8:
declaration uses `sorry`

warning at line -366, col 8:
declaration uses `sorry`

warning at line -349, col 8:
declaration uses `sorry`

warning at line -329, col 8:
declaration uses `sorry`

warning at line -302, col 8:
declaration uses `sorry`

warning at line -279, col 8:
declaration uses `sorry`

warning at line -199, col 8:
declaration uses `sorry`

warning at line -179, col 8:
declaration uses `sorry`

warning at line -135, col 8:
declaration uses `sorry`

warning at line -83, col 8:
declaration uses `sorry`

warning at line -65, col 8:
declaration uses `sorry`

warning at line -21, col 8:
declaration uses `sorry`

warning at line 3, col 8:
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
| goals skipped (budget) | 5 |
| cost (skeleton + goals) | $0.13627 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01818 |

```lean
theorem variation_of_constants_formula_direct
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y0 : ℝ)
    (y : T.carrier → ℝ)
    (hy0 : y t0 = y0)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)),
        y t = timeScaleExp T E.p t t0 * y0 +
          cauchyIntegral T
            (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)
            F hF t0 t := by
  classical
  let E' : FirstOrderLinearNonhomogeneousDynamicEquation T :=
    { p := circleNeg T E.p
      f := fun τ : T.carrier => E.f τ / (1 + T.mu τ * E.p τ) }
  have hsigma :
      ∀ t : T.carrier, t ∈ kappa T →
        y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t) := by
    sorry
  have hE' : E'.IsRegressive := by
    sorry
  have hx' :
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T y t
          (- E'.p t * y (T.sigma t) + E'.f t) := by
    sorry
  have hExp :
      ∀ t s : T.carrier,
        timeScaleExp T (circleNeg T E'.p) t s =
          timeScaleExp T E.p t s := by
    sorry
  intro t F hF
  have hF' :
      IsPreAntiderivative T F
        (fun τ : T.carrier =>
          timeScaleExp T (circleNeg T E'.p) t τ * E'.f τ) := by
    sorry
  have hInt :
      cauchyIntegral T
          (fun τ : T.carrier =>
            timeScaleExp T (circleNeg T E'.p) t τ * E'.f τ)
          F hF' t0 t =
        cauchyIntegral T
          (fun τ : T.carrier =>
            timeScaleExp T E.p t (T.sigma τ) * E.f τ)
          F hF t0 t := by
    sorry
  rw [variation_of_constants_formula T E' hE' t0 y0 y hy0 hx' t F hF',
    hExp t t0, hInt]
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
theorem variation_of_constants_formula_direct
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y0 : ℝ)
    (y : T.carrier → ℝ)
    (hy0 : y t0 = y0)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)),
        y t = timeScaleExp T E.p t t0 * y0 +
          cauchyIntegral T
            (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)
            F hF t0 t := by
  classical
  let E' : FirstOrderLinearNonhomogeneousDynamicEquation T :=
    { p := circleNeg T E.p
      f := fun τ : T.carrier => E.f τ / (1 + T.mu τ * E.p τ) }
  have hsigma :
      ∀ t : T.carrier, t ∈ kappa T →
        y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t) := by
    sorry
  have hE' : E'.IsRegressive := by
    sorry
  have hx' :
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T y t
          (- E'.p t * y (T.sigma t) + E'.f t) := by
    sorry
  have hExp :
      ∀ t s : T.carrier,
        timeScaleExp T (circleNeg T E'.p) t s =
          timeScaleExp T E.p t s := by
    sorry
  intro t F hF
  have hF' :
      IsPreAntiderivative T F
        (fun τ : T.carrier =>
          timeScaleExp T (circleNeg T E'.p) t τ * E'.f τ) := by
    sorry
  have hInt :
      cauchyIntegral T
          (fun τ : T.carrier =>
            timeScaleExp T (circleNeg T E'.p) t τ * E'.f τ)
          F hF' t0 t =
        cauchyIntegral T
          (fun τ : T.carrier =>
            timeScaleExp T E.p t (T.sigma τ) * E.f τ)
          F hF t0 t := by
    sorry
  rw [variation_of_constants_formula T E' hE' t0 y0 y hy0 hx' t F hF',
    hExp t t0, hInt]
```

Compiler feedback sent back to the model:

```
warning at line -969, col 8:
declaration uses `sorry`

warning at line -884, col 8:
declaration uses `sorry`

warning at line -861, col 8:
declaration uses `sorry`

warning at line -838, col 8:
declaration uses `sorry`

warning at line -709, col 8:
declaration uses `sorry`

warning at line -670, col 8:
declaration uses `sorry`

warning at line -654, col 8:
declaration uses `sorry`

warning at line -626, col 8:
declaration uses `sorry`

warning at line -577, col 8:
declaration uses `sorry`

warning at line -567, col 8:
declaration uses `sorry`

warning at line -553, col 8:
declaration uses `sorry`

warning at line -539, col 8:
declaration uses `sorry`

warning at line -481, col 8:
declaration uses `sorry`

warning at line -368, col 8:
declaration uses `sorry`

warning at line -351, col 8:
declaration uses `sorry`

warning at line -331, col 8:
declaration uses `sorry`

warning at line -304, col 8:
declaration uses `sorry`

warning at line -281, col 8:
declaration uses `sorry`

warning at line -201, col 8:
declaration uses `sorry`

warning at line -181, col 8:
declaration uses `sorry`

warning at line -137, col 8:
declaration uses `sorry`

warning at line -85, col 8:
declaration uses `sorry`

warning at line -67, col 8:
declaration uses `sorry`

warning at line -23, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

- leansearch `if f is delta differentiable at t then f sigma t = f t + mu t f delta t` → `DifferentiableAt.sigmoid`, `sub_smul_dslope`, `differentiable_sigmoid`, `DifferentiableOn.of_dslope`, `HasDerivAt`, `DifferentiableAt.of_dslope`, `Differentiable`, `LSeries.delta_mul`

</details>

### Goals (main run)

#### Goal 1 · failed

```lean
theorem variation_of_constants_formula_direct_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y0 : ℝ) (y : ↑T.carrier → ℝ),
      y t0 = y0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t + E.f t)) →
          let E' := { p := T.circleNeg E.p, f := fun τ => E.f τ / (1 + T.mu τ * E.p τ) };
          ∀ t ∈ T.kappa, y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.11809 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_direct_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y0 : ℝ) (y : ↑T.carrier → ℝ),
      y t0 = y0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t + E.f t)) →
          let E' : T.FirstOrderLinearNonhomogeneousDynamicEquation :=
            { p := T.circleNeg E.p, f := fun τ => E.f τ / (1 + T.mu τ * E.p τ) };
          ∀ t ∈ T.kappa, y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t) := by
  intro T E hE t0 y0 y hy0 hy
  dsimp only
  intro t ht
  exact (hy t ht).sigma_eq

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | invalid {...} notation, expected type is not known; unsolved goals | 1 |
| 2 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 3 |
| 3 | ✘ | ✘ | ✘ | invalid {...} notation, expected type is not known; unsolved goals | 0 |
| 4 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_direct_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y0 : ℝ) (y : ↑T.carrier → ℝ),
      y t0 = y0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t + E.f t)) →
          let E' := { p := T.circleNeg E.p, f := fun τ => E.f τ / (1 + T.mu τ * E.p τ) };
          ∀ t ∈ T.kappa, y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t) := by
  intro T E hE t0 y0 y hy0 hy
  dsimp only
  intro t ht
  have h := hy t ht
  first
  | exact?
  | aesop
  | exact h.sigma_eq
  | simpa [mul_comm] using h.sigma_eq
  | exact h.eq_sigma
  | simpa [mul_comm] using h.eq_sigma
  | exact h.sigma_eq_mu
  | simpa [mul_comm] using h.sigma_eq_mu
  | exact h.eq_sigma_mu
  | simpa [mul_comm] using h.eq_sigma_mu
  | exact h.sigma_sub
  | simpa [mul_comm] using h.sigma_sub
  | exact h.eq
  | simpa [mul_comm] using h.eq
  | exact h.apply_sigma
  | simpa [mul_comm] using h.apply_sigma
  | exact h.delta_eq
  | simpa [mul_comm] using h.delta_eq
  | exact h.derivative_eq
  | simpa [mul_comm] using h.derivative_eq
  | exact h.mu_mul
  | simpa [mul_comm] using h.mu_mul
  | exact h.sigma_eq ht
  | simpa [mul_comm] using h.sigma_eq ht
  | exact h.eq_sigma ht
  | simpa [mul_comm] using h.eq_sigma ht
  | exact h.sigma_eq_mu ht
  | simpa [mul_comm] using h.sigma_eq_mu ht
  | exact h.eq_sigma_mu ht
  | simpa [mul_comm] using h.eq_sigma_mu ht
  | exact h.sigma_sub ht
  | simpa [mul_comm] using h.sigma_sub ht
  | exact h.eq ht
  | simpa [mul_comm] using h.eq ht
  | exact h.apply_sigma ht
  | simpa [mul_comm] using h.apply_sigma ht
  | exact h.delta_eq ht
  | simpa [mul_comm] using h.delta_eq ht
  | exact h.derivative_eq ht
  | simpa [mul_comm] using h.derivative_eq ht
  | exact h.mu_mul ht
  | simpa [mul_comm] using h.mu_mul ht
  | exact h.sigma_eq'
  | simpa [mul_comm] using h.sigma_eq'
  | exact h.eq_sigma'
  | simpa [mul_comm] using h.eq_sigma'
  | exact h.sigma_eq_mu'
  | simpa [mul_comm] using h.sigma_eq_mu'
  | exact h.eq_sigma_mu'
  | simpa [mul_comm] using h.eq_sigma_mu'
  | exact h.sigma_eq' ht
  | simpa [mul_comm] using h.sigma_eq' ht
  | exact h.eq_sigma' ht
  | simpa [mul_comm] using h.eq_sigma' ht
  | exact h.sigma_eq_mu' ht
  | simpa [mul_comm] using h.sigma_eq_mu' ht
  | exact h.eq_sigma_mu' ht
  | simpa [mul_comm] using h.eq_sigma_mu' ht
  | exact TimeScale.IsDeltaDifferentiableAt.sigma_eq h
  | exact TimeScale.IsDeltaDifferentiableAt.sigma_eq h ht
  | exact TimeScale.IsDeltaDifferentiableAt.sigma_eq ht h
  | exact TimeScale.IsDeltaDifferentiableAt.eq_sigma h
  | exact TimeScale.IsDeltaDifferentiableAt.eq_sigma h ht
  | exact TimeScale.IsDeltaDifferentiableAt.eq_sigma ht h
  | exact IsDeltaDifferentiableAt.sigma_eq h
  | exact IsDeltaDifferentiableAt.sigma_eq h ht
  | exact IsDeltaDifferentiableAt.sigma_eq ht h
  | exact IsDeltaDifferentiableAt.eq_sigma h
  | exact IsDeltaDifferentiableAt.eq_sigma h ht
  | exact IsDeltaDifferentiableAt.eq_sigma ht h
  | exact delta_sigma_eq h
  | exact delta_sigma_eq h ht
  | exact delta_sigma_eq ht h
  | exact deltaDerivative_sigma_eq h
  | exact deltaDerivative_sigma_eq h ht
  | exact deltaDerivative_sigma_eq ht h
  | exact h.2
  | cases h; simp_all
  | simp_all [TimeScale.IsDeltaDifferentiableAt]

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 9, col 20:
invalid {...} notation, expected type is not known

error at line 10, col 81:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearNonhomogeneousDynamicEquation
hE : E.IsRegressive
y : ↑T.carrier → ℝ
hy :
  ∀ (a : ℝ) (b : a ∈ T.carrier),
    ⟨a, b⟩ ∈ T.kappa → T.IsDeltaDifferentiableAt y ⟨a, b⟩ (E.p ⟨a, b⟩ * y ⟨a, b⟩ + E.f ⟨a, b⟩)
val : ℝ
property : val ∈ T.carrier
val_1 : ℝ
property_1 : val_1 ∈ T.carrier
ht : ⟨val_1, property_1⟩ ∈ T.kappa
⊢ y (T.sigma ⟨val_1, property_1⟩) =
    y ⟨val_1, property_1⟩ +
      T.mu ⟨val_1, property_1⟩ * (E.p ⟨val_1, property_1⟩ * y ⟨val_1, property_1⟩ + E.f ⟨val_1, property_1⟩)
```

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_direct_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y0 : ℝ) (y : ↑T.carrier → ℝ),
      y t0 = y0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t + E.f t)) →
          let E' : T.FirstOrderLinearNonhomogeneousDynamicEquation := { p := T.circleNeg E.p, f := fun τ => E.f τ / (1 + T.mu τ * E.p τ) };
          ∀ t ∈ T.kappa, y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t) := by
  intro T E hE t0 y0 y hy0 hy
  dsimp only
  intro t ht
  have h := hy t ht
  let hsome : IsDeltaDifferentiableAtSome T y t := ⟨E.p t * y t + E.f t, h⟩
  have hderiv : deltaDerivative T y t hsome = E.p t * y t + E.f t := by
    first
    | rfl
    | simp [deltaDerivative, hsome]
    | exact?
    | aesop
  have hsigma : y (T.sigma t) = y t + T.mu t * deltaDerivative T y t hsome := by
    first
    | exact deltaDerivative_sigma_eq hsome ht
    | exact TimeScale.deltaDerivative_sigma_eq hsome ht
    | exact IsDeltaDifferentiableAtSome.sigma_eq hsome ht
    | exact TimeScale.IsDeltaDifferentiableAtSome.sigma_eq hsome ht
    | exact deltaDerivative_sigma_eq hsome
    | exact TimeScale.deltaDerivative_sigma_eq hsome
    | exact IsDeltaDifferentiableAtSome.sigma_eq hsome
    | exact TimeScale.IsDeltaDifferentiableAtSome.sigma_eq hsome
    | exact delta_sigma_eq hsome ht
    | exact TimeScale.delta_sigma_eq hsome ht
    | exact delta_sigma_eq hsome
    | exact TimeScale.delta_sigma_eq hsome
    | exact IsDeltaDifferentiableAt.sigma_eq h ht
    | exact TimeScale.IsDeltaDifferentiableAt.sigma_eq h ht
    | exact IsDeltaDifferentiableAt.eq_sigma h ht
    | exact TimeScale.IsDeltaDifferentiableAt.eq_sigma h ht
    | exact?
    | aesop
    | simp_all [deltaDerivative]
  rw [hderiv] at hsigma
  exact hsigma

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem variation_of_constants_formula_direct_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y0 : ℝ) (y : ↑T.carrier → ℝ),
      y t0 = y0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t + E.f t)) →
          let E' := { p := T.circleNeg E.p, f := fun τ => E.f τ / (1 + T.mu τ * E.p τ) };
          ∀ t ∈ T.kappa, y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t)
```

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

- leansearch `delta differentiable at t implies f sigma t equals f t plus mu t times derivative` → `DifferentiableAt`, `differentiableAt_iff_comp_const_add`, `deriv_comp_const_add`, `differentiableAt_comp_sub`, `differentiableAt_comp_add_const`, `deriv_comp_add_const`, `HasDerivAt`, `differentiableAt_iff_comp_add_const`

- loogle `TimeScale.IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'TimeScale.IsDeltaDifferentiableAt'

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_direct_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y0 : ℝ) (y : ↑T.carrier → ℝ),
      y t0 = y0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t + E.f t)) →
          let E' := { p := T.circleNeg E.p, f := fun τ => E.f τ / (1 + T.mu τ * E.p τ) };
          ∀ t ∈ T.kappa, y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t) := by
  intro T E hE t0 y0 y hy0 hy
  dsimp only
  change ∀ t ∈ T.kappa, y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t)
  intro t ht
  first
  | exact?
  | have h := hy t ht
    let hsome : IsDeltaDifferentiableAtSome T y t := ⟨E.p t * y t + E.f t, h⟩
    have hderiv : deltaDerivative T y t hsome = E.p t * y t + E.f t := by
      exact?
    have hsigma : y (T.sigma t) = y t + T.mu t * deltaDerivative T y t hsome := by
      exact?
    rw [hderiv] at hsigma
    exact hsigma
  | aesop
  | simp_all

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 9, col 20:
invalid {...} notation, expected type is not known

error at line 10, col 81:
unsolved goals
T : TimeScale
E : T.FirstOrderLinearNonhomogeneousDynamicEquation
hE : E.IsRegressive
y : ↑T.carrier → ℝ
hy :
  ∀ (a : ℝ) (b : a ∈ T.carrier),
    ⟨a, b⟩ ∈ T.kappa → T.IsDeltaDifferentiableAt y ⟨a, b⟩ (E.p ⟨a, b⟩ * y ⟨a, b⟩ + E.f ⟨a, b⟩)
val : ℝ
property : val ∈ T.carrier
val_1 : ℝ
property_1 : val_1 ∈ T.carrier
ht : ⟨val_1, property_1⟩ ∈ T.kappa
⊢ y (T.sigma ⟨val_1, property_1⟩) =
    y ⟨val_1, property_1⟩ +
      T.mu ⟨val_1, property_1⟩ * (E.p ⟨val_1, property_1⟩ * y ⟨val_1, property_1⟩ + E.f ⟨val_1, property_1⟩)
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

theorem variation_of_constants_formula_direct_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y0 : ℝ) (y : ↑T.carrier → ℝ),
      y t0 = y0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t + E.f t)) →
          let E' : T.FirstOrderLinearNonhomogeneousDynamicEquation :=
            { p := T.circleNeg E.p, f := fun τ => E.f τ / (1 + T.mu τ * E.p τ) };
          ∀ t ∈ T.kappa, y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t) := by
  intro T E hE t0 y0 y hy0 hy
  dsimp only
  intro t ht
  exact (hy t ht).sigma_eq

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem variation_of_constants_formula_direct_goal_1 : ∀ (T : TimeScale)
  (E : T.FirstOrderLinearNonhomogeneousDynamicEquation),
  E.IsRegressive →
    ∀ (t0 : ↑T.carrier) (y0 : ℝ) (y : ↑T.carrier → ℝ),
      y t0 = y0 →
        (∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt y t (E.p t * y t + E.f t)) →
          let E' := { p := T.circleNeg E.p, f := fun τ => E.f τ / (1 + T.mu τ * E.p τ) };
          ∀ t ∈ T.kappa, y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t)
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
theorem variation_of_constants_formula_direct
    (T : TimeScale) (E : FirstOrderLinearNonhomogeneousDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) (y0 : ℝ)
    (y : T.carrier → ℝ)
    (hy0 : y t0 = y0)
    (hy : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T y t (E.p t * y t + E.f t)) :
    ∀ t : T.carrier,
      ∀ (F : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F
          (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)),
        y t = timeScaleExp T E.p t t0 * y0 +
          cauchyIntegral T
            (fun τ : T.carrier => timeScaleExp T E.p t (T.sigma τ) * E.f τ)
            F hF t0 t := by
  classical
  let E' : FirstOrderLinearNonhomogeneousDynamicEquation T :=
    { p := circleNeg T E.p
      f := fun τ : T.carrier => E.f τ / (1 + T.mu τ * E.p τ) }
  have hsigma :
      ∀ t : T.carrier, t ∈ kappa T →
        y (T.sigma t) = y t + T.mu t * (E.p t * y t + E.f t) := by
    sorry
  have hE' : E'.IsRegressive := by
    sorry
  have hx' :
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T y t
          (- E'.p t * y (T.sigma t) + E'.f t) := by
    sorry
  have hExp :
      ∀ t s : T.carrier,
        timeScaleExp T (circleNeg T E'.p) t s =
          timeScaleExp T E.p t s := by
    sorry
  intro t F hF
  have hF' :
      IsPreAntiderivative T F
        (fun τ : T.carrier =>
          timeScaleExp T (circleNeg T E'.p) t τ * E'.f τ) := by
    sorry
  have hInt :
      cauchyIntegral T
          (fun τ : T.carrier =>
            timeScaleExp T (circleNeg T E'.p) t τ * E'.f τ)
          F hF' t0 t =
        cauchyIntegral T
          (fun τ : T.carrier =>
            timeScaleExp T E.p t (T.sigma τ) * E.f τ)
          F hF t0 t := by
    sorry
  rw [variation_of_constants_formula T E' hE' t0 y0 y hy0 hx' t F hF',
    hExp t t0, hInt]

#print axioms variation_of_constants_formula_direct
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
