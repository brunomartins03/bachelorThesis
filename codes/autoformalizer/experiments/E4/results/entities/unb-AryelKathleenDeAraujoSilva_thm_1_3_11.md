# unb-AryelKathleenDeAraujoSilva_thm_1_3_11

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_1_3_11.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 6 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
If $f \in C_{r d}$ and $t \in \mathbb{T}^{\kappa}$, then

$$
\int_{t}^{\sigma(t)} f(\tau) \Delta \tau=\mu(t) f(t) .
$$
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (other) | **✘** | $0.00312 |
| [no_context](#no_context) | ✔ (✔) | 1 | ✔ | ✔ (none) | **✔** | $0.01822 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✘ (extra hypothesis) | **✘** | $0.00417 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

theorem cauchy_integral_sigma_eq_mu_mul
    (T : TimeScale) (f F : T.carrier → ℝ)
    (hf : IsRdContinuous T f) (hF : IsPreAntiderivative T F f)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    cauchyIntegral T f F hF t (T.sigma t) = T.mu t * f t := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · **✔ ✔ ✔**</summary>

```lean
open Set Filter Topology Classical

noncomputable section

namespace TimeScale

/-- A time scale is a nonempty closed subset of `ℝ`. -/
def IsTimeScale (T : Set ℝ) : Prop := T.Nonempty ∧ IsClosed T

/-- Forward jump operator, with the convention `σ(t) = t` if there is no point of `T` to the right of `t`. -/
def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s : ℝ | s ∈ T ∧ t < s} else t

/-- Backward jump operator, with the convention `ρ(t) = t` if there is no point of `T` to the left of `t`. -/
def rho (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, s < t then sSup {s : ℝ | s ∈ T ∧ s < t} else t

/-- Graininess function. -/
def mu (T : Set ℝ) (t : ℝ) : ℝ := sigma T t - t

/-- A point is right-dense if `σ(t) = t`. -/
def RightDense (T : Set ℝ) (t : ℝ) : Prop := sigma T t = t

/-- A point is left-dense if `ρ(t) = t`. -/
def LeftDense (T : Set ℝ) (t : ℝ) : Prop := rho T t = t

/-- A point is left-scattered if `ρ(t) < t`. -/
def LeftScattered (T : Set ℝ) (t : ℝ) : Prop := rho T t < t

/-- `T^κ`: remove the left-scattered maximum, if it exists. -/
def kappa (T : Set ℝ) : Set ℝ :=
  if h : ∃ m, IsGreatest T m ∧ LeftScattered T m then
    T \ {Classical.choose h}
  else
    T

/-- The `Δ`-derivative of `F` at `t` equals `f t`. -/
def HasDeltaDerivativeAt (T : Set ℝ) (F f : ℝ → ℝ) (t : ℝ) : Prop :=
  if h : mu T t = 0 then
    HasDerivWithinAt F (f t) T t
  else
    (F (sigma T t) - F t) / mu T t = f t

/-- `rd`-continuity: continuity at right-dense points and finite left-sided limits
at left-dense points. -/
def RdContinuous (T : Set ℝ) (f : ℝ → ℝ) : Prop :=
  (∀ t ∈ T, RightDense T t → ContinuousWithinAt f T t) ∧
  (∀ t ∈ T, LeftDense T t →
    ∃ L : ℝ, Tendsto f (nhdsWithin t (T ∩ Iio t)) (nhds L))

/-- The set of `rd`-continuous functions. -/
def C_rd (T : Set ℝ) : Set (ℝ → ℝ) := {f | RdContinuous T f}

/-- An antiderivative of `f` on `T`. -/
def IsAntiderivative (T : Set ℝ) (F f : ℝ → ℝ) : Prop :=
  ∀ t ∈ kappa T, HasDeltaDerivativeAt T F f t

/-- The Cauchy `Δ`-integral, defined using an antiderivative when one exists. -/
def cauchyDeltaIntegral (T : Set ℝ) (f : ℝ → ℝ) (r s : ℝ) : ℝ :=
  if h : ∃ F : ℝ → ℝ, IsAntiderivative T F f then
    Classical.choose h s - Classical.choose h r
  else
    0

/-- Theorem 1.75: if `f` is `rd`-continuous and `t ∈ T^κ`, then
`∫_t^{σ(t)} f(τ) Δτ = μ(t) f(t)`. -/
theorem integral_singleton_interval
    (T : Set ℝ) (hT : IsTimeScale T) (f : ℝ → ℝ) (t : ℝ)
    (hf : f ∈ C_rd T) (ht : t ∈ kappa T) :
    cauchyDeltaIntegral T f t (sigma T t) = mu T t * f t := by
  sorry

end TimeScale

end
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✘</summary>

```lean
namespace TimeScale

theorem cauchy_integral_adjacent_points
    (T : TimeScale) (f : T.carrier → ℝ) (F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (hf : IsRdContinuous T f)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    cauchyIntegral T f F hF t (T.sigma t) = T.mu t * f t := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

theorem cauchy_integral_sigma_eq_mu_mul
    (T : TimeScale) (f F : T.carrier → ℝ)
    (hf : IsRdContinuous T f) (hF : IsPreAntiderivative T F f)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    cauchyIntegral T f F hF t (T.sigma t) = T.mu t * f t := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Statement

Let $\mathbb{T}$ be a time scale, a nonempty closed subset of $\mathbb{R}$, with forward jump operator $\sigma$ and graininess $\mu$. Let $\mathbb{T}^\kappa$ denote the set $\mathbb{T}$ with its maximum removed, if $\mathbb{T}$ has a maximum. Let $f : \mathbb{T} \to \mathbb{R}$ and $F : \mathbb{T} \to \mathbb{R}$ satisfy:

- $f$ is rd-continuous on $\mathbb{T}$ (hypothesis `hf`).
- $F$ is a pre-antiderivative of $f$ (hypothesis `hF`), meaning $F$ is delta-differentiable on $\mathbb{T}^\kappa$ with $F^\Delta(t) = f(t)$ for all $t \in \mathbb{T}^\kappa$.

Let $\mathrm{cauchyIntegral}_{\mathbb{T}}(f, F, hF)$ be the Cauchy $\Delta$-integral of $f$ determined by $F$, so that for $a, b \in \mathbb{T}$ its value is the integral $\int_a^b f(\tau)\,\Delta\tau$.

**Claim.** For every $t \in \mathbb{T}^\kappa$,
$$
\int_t^{\sigma(t)} f(\tau)\,\Delta\tau \;=\; \mu(t)\, f(t).
$$

Here $\sigma(t)$ is the forward jump of $t$, $\mu(t) = \sigma(t) - t$, and the left-hand side is the Cauchy integral from $t$ to $\sigma(t)$ as defined by $F$.

## Notes on the translation

- The Lean hypotheses are used exactly as stated: `hf` gives rd-continuity of $f$, and `hF` gives that $F$ is a pre-antiderivative of $f$.
- The condition `t ∈ kappa T` is read as $t \in \mathbb{T}^\kappa$.
- The Lean names `IsRdContinuous`, `IsPreAntiderivative`, `cauchyIntegral`, and `kappa` were not defined in the snippet. The descriptions above use the standard time-scale calculus meanings. If the library defines them differently (for example, with $F$ taken as a different primitive or with $\mathbb{T}^\kappa$ defined another way), the statement should be adjusted accordingly.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": true, "issue": "other"}

Both statements assert the same identity, $\int_t^{\sigma(t)} f(\tau)\,\Delta\tau = \mu(t) f(t)$, for $t \in \mathbb{T}^\kappa$ and rd-continuous $f$. In B, the integral is the Cauchy integral determined by the pre-antiderivative $F$, which equals $F(\sigma(t)) - F(t) = \mu(t)F^\Delta(t) = \mu(t)f(t)$. Under the standard time-scale meanings, this agrees with the delta integral in A, so the difference is only in how the integral is presented. The "issue" field is a placeholder, since I found no genuine mismatch.
```

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
open Set Filter Topology Classical

noncomputable section

namespace TimeScale

/-- A time scale is a nonempty closed subset of `ℝ`. -/
def IsTimeScale (T : Set ℝ) : Prop := T.Nonempty ∧ IsClosed T

/-- Forward jump operator, with the convention `σ(t) = t` if there is no point of `T` to the right of `t`. -/
def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s : ℝ | s ∈ T ∧ t < s} else t

/-- Backward jump operator, with the convention `ρ(t) = t` if there is no point of `T` to the left of `t`. -/
def rho (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, s < t then sSup {s : ℝ | s ∈ T ∧ s < t} else t

/-- Graininess function. -/
def mu (T : Set ℝ) (t : ℝ) : ℝ := sigma T t - t

/-- A point is right-dense if `σ(t) = t`. -/
def RightDense (T : Set ℝ) (t : ℝ) : Prop := sigma T t = t

/-- A point is left-dense if `ρ(t) = t`. -/
def LeftDense (T : Set ℝ) (t : ℝ) : Prop := rho T t = t

/-- A point is left-scattered if `ρ(t) < t`. -/
def LeftScattered (T : Set ℝ) (t : ℝ) : Prop := rho T t < t

/-- `T^κ`: remove the left-scattered maximum, if it exists. -/
def kappa (T : Set ℝ) : Set ℝ :=
  if h : ∃ m, IsGreatest T m ∧ LeftScattered T m then
    T \ {Classical.choose h}
  else
    T

/-- The `Δ`-derivative of `F` at `t` equals `f t`. -/
def HasDeltaDerivativeAt (T : Set ℝ) (F f : ℝ → ℝ) (t : ℝ) : Prop :=
  if h : mu T t = 0 then
    HasDerivWithinAt F (f t) T t
  else
    (F (sigma T t) - F t) / mu T t = f t

/-- `rd`-continuity: continuity at right-dense points and finite left-sided limits
at left-dense points. -/
def RdContinuous (T : Set ℝ) (f : ℝ → ℝ) : Prop :=
  (∀ t ∈ T, RightDense T t → ContinuousWithinAt f T t) ∧
  (∀ t ∈ T, LeftDense T t →
    ∃ L : ℝ, Tendsto f (nhdsWithin t (T ∩ Iio t)) (nhds L))

/-- The set of `rd`-continuous functions. -/
def C_rd (T : Set ℝ) : Set (ℝ → ℝ) := {f | RdContinuous T f}

/-- An antiderivative of `f` on `T`. -/
def IsAntiderivative (T : Set ℝ) (F f : ℝ → ℝ) : Prop :=
  ∀ t ∈ kappa T, HasDeltaDerivativeAt T F f t

/-- The Cauchy `Δ`-integral, defined using an antiderivative when one exists. -/
def cauchyDeltaIntegral (T : Set ℝ) (f : ℝ → ℝ) (r s : ℝ) : ℝ :=
  if h : ∃ F : ℝ → ℝ, IsAntiderivative T F f then
    Classical.choose h s - Classical.choose h r
  else
    0

/-- Theorem 1.75: if `f` is `rd`-continuous and `t ∈ T^κ`, then
`∫_t^{σ(t)} f(τ) Δτ = μ(t) f(t)`. -/
theorem integral_singleton_interval
    (T : Set ℝ) (hT : IsTimeScale T) (f : ℝ → ℝ) (t : ℝ)
    (hf : f ∈ C_rd T) (ht : t ∈ kappa T) :
    cauchyDeltaIntegral T f t (sigma T t) = mu T t * f t := by
  sorry

end TimeScale

end
```

CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
# Translation

**Setting and conventions.** Throughout, $\mathbb{R}$ is the real line and all sets are subsets of $\mathbb{R}$.

**Time scales.** A set $T \subseteq \mathbb{R}$ is a *time scale* if $T$ is nonempty and closed.

**Jump operators.** For $T \subseteq \mathbb{R}$ and $t \in \mathbb{R}$:

- *Forward jump:* if some $s \in T$ satisfies $s > t$, then $\sigma(t) = \inf\{s \in T : s > t\}$. Otherwise $\sigma(t) = t$.
- *Backward jump:* if some $s \in T$ satisfies $s < t$, then $\rho(t) = \sup\{s \in T : s < t\}$. Otherwise $\rho(t) = t$.
- *Graininess:* $\mu(t) = \sigma(t) - t$.

**Classification of points.** For $t \in T$:

- $t$ is *right-dense* if $\sigma(t) = t$.
- $t$ is *left-dense* if $\rho(t) = t$.
- $t$ is *left-scattered* if $\rho(t) < t$.

**Removing a left-scattered maximum.** Define $T^\kappa$ as follows. If there exists $m$ with $m = \max T$ (i.e. $m \in T$ and $m \ge s$ for all $s \in T$) and $\rho(m) < m$, then $T^\kappa = T \setminus \{m\}$, where $m$ is one such point (in fact unique when it exists). Otherwise $T^\kappa = T$.

**Δ-derivative.** Let $F, f : \mathbb{R} \to \mathbb{R}$ and $t \in \mathbb{R}$. The statement $\mathrm{HasDeltaDerivativeAt}(T, F, f, t)$ means:

- if $\mu(t) = 0$, then $F$ has derivative $f(t)$ at $t$ relative to $T$, i.e. $\lim_{s \to t,\ s \in T} \frac{F(s) - F(t)}{s - t} = f(t)$ (the limit taken over $s \in T$, $s \neq t$, in the sense of `HasDerivWithinAt`);
- if $\mu(t) \neq 0$, then $\dfrac{F(\sigma(t)) - F(t)}{\mu(t)} = f(t)$.

**rd-continuity.** A function $f : \mathbb{R} \to \mathbb{R}$ is *rd-continuous on $T$* if:

1. for every right-dense $t \in T$, $f$ is continuous at $t$ relative to $T$; and
2. for every left-dense $t \in T$, the left-sided limit $\lim_{s \to t^-,\ s \in T} f(s)$ exists and is a real number.

The set $C_{rd}(T)$ is the set of all rd-continuous functions on $T$.

**Antiderivative.** $F$ is an *antiderivative of $f$ on $T$* if for every $t \in T^\kappa$, $\mathrm{HasDeltaDerivativeAt}(T, F, f, t)$ holds.

**Cauchy Δ-integral.** Let $r, s \in \mathbb{R}$. If there exists an antiderivative $F$ of $f$ on $T$, then $\int_r^s f(\tau)\,\Delta\tau$ is defined as $\Phi(s) - \Phi(r)$, where $\Phi$ is a fixed (chosen) antiderivative. If no antiderivative exists, the value is $0$.

**The theorem (Theorem 1.75).** Let $T$ be a time scale, and let $f : \mathbb{R} \to \mathbb{R}$ and $t \in \mathbb{R}$ satisfy:

- $f \in C_{rd}(T)$ (that is, $f$ is rd-continuous on $T$), and
- $t \in T^\kappa$.

Then
$$\int_t^{\sigma(t)} f(\tau)\,\Delta\tau = \mu(t)\, f(t).$$

Here the left side is the Cauchy Δ-integral as defined above, with $r = t$ and $s = \sigma(t)$.

---

**Notes on the formalization:**

- The hypothesis `hT : IsTimeScale T` is included in the theorem, as required.
- The integral is defined by a choice of antiderivative, so the statement is meaningful only because the value is independent of that choice (any two antiderivatives differ by a constant on the relevant set). If no antiderivative exists, the integral is $0$ by convention, and the statement then asserts $\mu(t) f(t) = 0$.
- The Lean code proves nothing at present (`sorry`). The translation above is only of the stated declaration.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

The two statements match on every point I checked:

- **Objects:** Both concern rd-continuous $f$ and the Cauchy Δ-integral defined through an antiderivative. The jump operators $\sigma$, $\rho$, $\mu$ and the set $T^\kappa$ are defined the same way in both.
- **Hypotheses:** Both require $f \in C_{rd}$ and $t \in T^\kappa$. The explicit `IsTimeScale T` hypothesis in B is the standing assumption that A leaves implicit.
- **Conclusion:** Both assert $\int_t^{\sigma(t)} f(\tau)\,\Delta\tau = \mu(t) f(t)$.
- **Quantifiers:** Both are universal over $f$ and $t$.

The Lean convention that the integral is $0$ when no antiderivative exists does not create a discrepancy. The mathematical theorem guarantees an antiderivative exists for rd-continuous $f$, so that branch is never the operative one.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 4 |

<details>
<summary>attempt 1</summary>

```lean
open Set Filter Topology Classical

noncomputable section

namespace TimeScale

/-- A time scale is a nonempty closed subset of `ℝ`. -/
def IsTimeScale (T : Set ℝ) : Prop := T.Nonempty ∧ IsClosed T

/-- Forward jump operator, with the convention `σ(t) = t` if there is no point of `T` to the right of `t`. -/
def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s : ℝ | s ∈ T ∧ t < s} else t

/-- Backward jump operator, with the convention `ρ(t) = t` if there is no point of `T` to the left of `t`. -/
def rho (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, s < t then sSup {s : ℝ | s ∈ T ∧ s < t} else t

/-- Graininess function. -/
def mu (T : Set ℝ) (t : ℝ) : ℝ := sigma T t - t

/-- A point is right-dense if `σ(t) = t`. -/
def RightDense (T : Set ℝ) (t : ℝ) : Prop := sigma T t = t

/-- A point is left-dense if `ρ(t) = t`. -/
def LeftDense (T : Set ℝ) (t : ℝ) : Prop := rho T t = t

/-- A point is left-scattered if `ρ(t) < t`. -/
def LeftScattered (T : Set ℝ) (t : ℝ) : Prop := rho T t < t

/-- `T^κ`: remove the left-scattered maximum, if it exists. -/
def kappa (T : Set ℝ) : Set ℝ :=
  if h : ∃ m, IsGreatest T m ∧ LeftScattered T m then
    T \ {Classical.choose h}
  else
    T

/-- The `Δ`-derivative of `F` at `t` equals `f t`. -/
def HasDeltaDerivativeAt (T : Set ℝ) (F f : ℝ → ℝ) (t : ℝ) : Prop :=
  if h : mu T t = 0 then
    HasDerivWithinAt F (f t) T t
  else
    (F (sigma T t) - F t) / mu T t = f t

/-- `rd`-continuity: continuity at right-dense points and finite left-sided limits
at left-dense points. -/
def RdContinuous (T : Set ℝ) (f : ℝ → ℝ) : Prop :=
  (∀ t ∈ T, RightDense T t → ContinuousWithinAt f T t) ∧
  (∀ t ∈ T, LeftDense T t →
    ∃ L : ℝ, Tendsto f (nhdsWithin t (T ∩ Iio t)) (nhds L))

/-- The set of `rd`-continuous functions. -/
def C_rd (T : Set ℝ) : Set (ℝ → ℝ) := {f | RdContinuous T f}

/-- An antiderivative of `f` on `T`. -/
def IsAntiderivative (T : Set ℝ) (F f : ℝ → ℝ) : Prop :=
  ∀ t ∈ kappa T, HasDeltaDerivativeAt T F f t

/-- The Cauchy `Δ`-integral, defined using an antiderivative when one exists. -/
def cauchyDeltaIntegral (T : Set ℝ) (f : ℝ → ℝ) (r s : ℝ) : ℝ :=
  if h : ∃ F : ℝ → ℝ, IsAntiderivative T F f then
    Classical.choose h s - Classical.choose h r
  else
    0

/-- Theorem 1.75: if `f` is `rd`-continuous and `t ∈ T^κ`, then
`∫_t^{σ(t)} f(τ) Δτ = μ(t) f(t)`. -/
theorem integral_singleton_interval
    (T : Set ℝ) (hT : IsTimeScale T) (f : ℝ → ℝ) (t : ℝ)
    (hf : f ∈ C_rd T) (ht : t ∈ kappa T) :
    cauchyDeltaIntegral T f t (sigma T t) = mu T t * f t := by
  sorry

end TimeScale

end
```

Compiler feedback sent back to the model:

```
warning at line 12, col 5:
Variable name `h` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 16, col 5:
Variable name `h` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 39, col 5:
Variable name `h` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 67, col 8:
declaration uses `sorry`
```

- loogle `time scale` → (no hits) · error: Unknown identifier `time`

- leansearch `time scale forward jump operator rd-continuous delta integral` → `fwdDiff_aux.fwdDiffₗ`, `Continuous.deriv_integral`, `isMIntegralCurveOn_comp_sub`, `IsMIntegralCurveAt.comp_add`, `intervalIntegral.continuousOn_primitive_Icc`, `isMIntegralCurveOn_comp_add`, `intervalIntegral.continuousOn_primitive_interval_left`, `Continuous.integral_hasStrictDerivAt` (dropped 2)

- loogle `"TimeScale"` → (no hits)

- loogle `"delta" "integral" "time"` → (no hits) · error: Function expected at
  "delta"
but this term has type
  String

Note: Expected a function because this term is being applied to the argument
  "integral"

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

theorem cauchy_integral_adjacent_points
    (T : TimeScale) (f : T.carrier → ℝ) (F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (hf : IsRdContinuous T f)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    cauchyIntegral T f F hF t (T.sigma t) = T.mu t * f t := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: extra hypothesis

Lean back-translated to English by Haiku:

```markdown
## Statement

Let $\mathbb{T}$ be a time scale (a nonempty closed subset of $\mathbb{R}$), with $\sigma$ the forward jump operator, $\mu(t) = \sigma(t) - t$ the graininess, and $\mathbb{T}^\kappa$ the set $\mathbb{T}$ with its maximum removed if it has one.

Let $f : \mathbb{T} \to \mathbb{R}$ and $F : \mathbb{T} \to \mathbb{R}$ satisfy:

- **(hF)** $F$ is a pre-antiderivative of $f$, i.e. $F$ is delta-differentiable on $\mathbb{T}^\kappa$ with $F^{\Delta} = f$ there.
- **(hf)** $f$ is rd-continuous on $\mathbb{T}$.

Then for every $t \in \mathbb{T}^\kappa$,

$$\int_t^{\sigma(t)} f(\tau)\,\Delta\tau \;=\; \mu(t)\, f(t).$$

Here the left-hand side is the Cauchy integral of $f$ from $t$ to $\sigma(t)$, computed using the pre-antiderivative $F$.

## Notes

The Lean definitions of `TimeScale`, `IsPreAntiderivative`, `IsRdContinuous`, `kappa`, and `cauchyIntegral` were not provided. The translation above uses the standard meanings from time-scale calculus (Bohner–Peterson). In particular, I have assumed `cauchyIntegral T f F hF t s` denotes $\int_t^s f(\tau)\,\Delta\tau$ as defined through $F$, which is $F(s) - F(t)$ under the usual convention.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "extra hypothesis"}
```

Statement B adds hypothesis (hF), that F is a pre-antiderivative of f on $\mathbb{T}^\kappa$. Statement A has no such assumption. The conclusion is the same in both. The Lean version also computes the integral through F, which is an additional modeling choice, but the main mismatch is the extra hypothesis.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem cauchy_integral_adjacent_points
    (T : TimeScale) (f : T.carrier → ℝ) (F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (hf : IsRdContinuous T f)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    cauchyIntegral T f F hF t (T.sigma t) = T.mu t * f t := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -398, col 8:
declaration uses `sorry`

warning at line -313, col 8:
declaration uses `sorry`

warning at line -290, col 8:
declaration uses `sorry`

warning at line -267, col 8:
declaration uses `sorry`

warning at line -138, col 8:
declaration uses `sorry`

warning at line -99, col 8:
declaration uses `sorry`

warning at line -83, col 8:
declaration uses `sorry`

warning at line -55, col 8:
declaration uses `sorry`

warning at line -6, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **Semantic-Type** |
| outcome as logged | Partial Structural | semantic_type |
| status / stop reason | success / success | success / success |
| attempts | skeleton 1, goals 3 (0 solved) | 2 |
| cost | $0.13434 | $0.04046 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✘ |
| uses sorry | ✘ |
| axioms | — |
| errors (distinct) | Unknown constant `cauchy_integral_sigma_eq_mu_mul` |

```lean
namespace TimeScale

theorem cauchy_integral_sigma_eq_mu_mul
    (T : TimeScale) (f F : T.carrier → ℝ)
    (hf : IsRdContinuous T f) (hF : IsPreAntiderivative T F f)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    cauchyIntegral T f F hF t (T.sigma t) = T.mu t * f t := by
  classical
  rcases hF with ⟨D, hF_pred, hderiv⟩
  by_cases h_sigma_eq : T.sigma t = t
  · have h_mu : T.mu t = 0 := by
      simp [TimeScale.mu, h_sigma_eq]
    simp [cauchyIntegral, h_sigma_eq, h_mu]
  · have h_sigma_ge : (t : ℝ) ≤ (T.sigma t : ℝ) := by
      unfold TimeScale.sigma
      split_ifs with h
      · exact le_csInf h (by
          rintro x ⟨_, hx⟩
          exact le_of_lt hx)
      · exact le_rfl
    have h_ne_val : (t : ℝ) ≠ (T.sigma t : ℝ) := by
      intro hval
      exact h_sigma_eq (Subtype.ext hval).symm
    have h_rs : RightScattered T t :=
      lt_of_le_of_ne h_sigma_ge h_ne_val
    have htD : t ∈ D := by
      by_contra ht_not_D
      have ht_kappa_diff : t ∈ kappa T \ D := ⟨hκ, ht_not_D⟩
      exact hF_pred.2.2.2.1 t ht_kappa_diff h_rs
    let L : ℝ := deltaDerivative T F t (hF_pred.2.2.2.2 t htD)
    have hL : IsDeltaDifferentiableAt T F t L :=
      deltaDerivative_spec T F t (hF_pred.2.2.2.2 t htD)
    have h_sigma : F (T.sigma t) = F t + T.mu t * L :=
      (delta_differentiable_properties T F t hκ).2.2.2 L hL
    have hL_eq : L = f t := hderiv t htD
    simp only [cauchyIntegral]
    rw [h_sigma, hL_eq]
    ring

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Tactic `introN` failed: There are no additional binders or `let` bindings in the goal to introduce; Type mismatch | 0 |
| 2 | ✔ | ✘ | ✘ | — | 1 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem cauchy_integral_sigma_eq_mu_mul
    (T : TimeScale) (f F : T.carrier → ℝ)
    (hf : IsRdContinuous T f) (hF : IsPreAntiderivative T F f)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    cauchyIntegral T f F hF t (T.sigma t) = T.mu t * f t := by
  classical
  rcases hF with ⟨D, hF_pred, hderiv⟩
  by_cases h_rs : RightScattered T t
  · have htD : t ∈ D := by
      by_contra ht_not_D
      have ht_kappa_diff : t ∈ kappa T \ D := ⟨hκ, ht_not_D⟩
      exact hF_pred.2.2.2.1 t ht_kappa_diff h_rs
    let L := deltaDerivative T F t (hF_pred.2.2.2.2 t htD)
    have hL : IsDeltaDifferentiableAt T F t L :=
      deltaDerivative_spec T F t (hF_pred.2.2.2.2 t htD)
    have h_sigma : F (T.sigma t) = F t + T.mu t * L :=
      (delta_differentiable_properties T F t hκ).2.2.2 L hL
    have hL_eq : L = f t := hderiv t htD
    simp only [cauchyIntegral]
    rw [h_sigma, hL_eq]
    ring
  · have h_sigma_le : (T.sigma t : ℝ) ≤ (t : ℝ) := not_lt.mp h_rs
    have h_sigma_ge : (t : ℝ) ≤ (T.sigma t : ℝ) := by
      unfold TimeScale.sigma
      split_ifs with h
      · apply le_csInf
        · intro b hb
          exact le_of_lt hb.2
        · exact h
      · exact le_rfl
    have h_sigma_eq : T.sigma t = t :=
      Subtype.ext (le_antisymm h_sigma_le h_sigma_ge)
    have h_mu_zero : T.mu t = 0 := by
      simp [TimeScale.mu, h_sigma_eq]
    simp [cauchyIntegral, h_sigma_eq, h_mu_zero]

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 29, col 16:
Tactic `introN` failed: There are no additional binders or `let` bindings in the goal to introduce

case pos.h₁
T : TimeScale
f F : ↑T.carrier → ℝ
hf : T.IsRdContinuous f
t : ↑T.carrier
hκ : t ∈ T.kappa
D : Set ↑T.carrier
hF_pred : T.IsPredifferentiableWithRegionOfDifferentiation F D
hderiv : ∀ (t : ↑T.carrier) (ht : t ∈ D), T.deltaDerivative F t ⋯ = f t
h_rs : ¬T.RightScattered t
h_sigma_le : ↑(T.sigma t) ≤ ↑t
h : (T.carrier ∩ Set.Ioi ↑t).Nonempty
⊢ (T.carrier ∩ Set.Ioi ↑t).Nonempty

error at line 31, col 10:
Type mismatch
  h
has type
  (T.carrier ∩ Set.Ioi ↑t).Nonempty
but is expected to have type
  ∀ b ∈ T.carrier ∩ Set.Ioi ↑t, ↑t ≤ b
```

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem cauchy_integral_sigma_eq_mu_mul
    (T : TimeScale) (f F : T.carrier → ℝ)
    (hf : IsRdContinuous T f) (hF : IsPreAntiderivative T F f)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    cauchyIntegral T f F hF t (T.sigma t) = T.mu t * f t := by
  classical
  rcases hF with ⟨D, hF_pred, hderiv⟩
  by_cases h_sigma_eq : T.sigma t = t
  · have h_mu : T.mu t = 0 := by
      simp [TimeScale.mu, h_sigma_eq]
    simp [cauchyIntegral, h_sigma_eq, h_mu]
  · have h_sigma_ge : (t : ℝ) ≤ (T.sigma t : ℝ) := by
      unfold TimeScale.sigma
      split_ifs with h
      · exact le_csInf h (by
          rintro x ⟨_, hx⟩
          exact le_of_lt hx)
      · exact le_rfl
    have h_ne_val : (t : ℝ) ≠ (T.sigma t : ℝ) := by
      intro hval
      exact h_sigma_eq (Subtype.ext hval).symm
    have h_rs : RightScattered T t :=
      lt_of_le_of_ne h_sigma_ge h_ne_val
    have htD : t ∈ D := by
      by_contra ht_not_D
      have ht_kappa_diff : t ∈ kappa T \ D := ⟨hκ, ht_not_D⟩
      exact hF_pred.2.2.2.1 t ht_kappa_diff h_rs
    let L : ℝ := deltaDerivative T F t (hF_pred.2.2.2.2 t htD)
    have hL : IsDeltaDifferentiableAt T F t L :=
      deltaDerivative_spec T F t (hF_pred.2.2.2.2 t htD)
    have h_sigma : F (T.sigma t) = F t + T.mu t * L :=
      (delta_differentiable_properties T F t hκ).2.2.2 L hL
    have hL_eq : L = f t := hderiv t htD
    simp only [cauchyIntegral]
    rw [h_sigma, hL_eq]
    ring

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -400, col 8:
declaration uses `sorry`

warning at line -315, col 8:
declaration uses `sorry`

warning at line -292, col 8:
declaration uses `sorry`

warning at line -269, col 8:
declaration uses `sorry`

warning at line -140, col 8:
declaration uses `sorry`

warning at line -101, col 8:
declaration uses `sorry`

warning at line -85, col 8:
declaration uses `sorry`

warning at line -57, col 8:
declaration uses `sorry`

warning at line -8, col 8:
declaration uses `sorry`

warning at line 5, col 5:
Variable name `hf` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.cauchy_integral_sigma_eq_mu_mul`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

- loogle `le_csInf` → `le_csInf`

</details>
