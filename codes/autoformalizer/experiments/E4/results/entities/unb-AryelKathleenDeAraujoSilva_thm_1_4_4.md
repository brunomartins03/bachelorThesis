# unb-AryelKathleenDeAraujoSilva_thm_1_4_4

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_1_4_4.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 2 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
Let $f: \mathbb{R} \rightarrow \mathbb{R}$ be continuously differentiable and suppose $g: \mathbb{T} \rightarrow \mathbb{R}$ is delta differentiable. Then $f \circ g: \mathbb{T} \rightarrow \mathbb{R}$ is delta differentiable and the formula

$$
(f \circ g)^{\Delta}(t)=\left\{\int_{0}^{1} f^{\prime}\left(g(t)+h \mu(t) g^{\Delta}(t)\right) d h\right\} g^{\Delta}(t)
$$

holds.
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (none) | **✘** | $0.00459 |
| [no_context](#no_context) | ✔ (✘) | 2 | ✘ | ✔ (none) | **✘** | $0.01573 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✔ | ✔ (none) | **✔** | $0.00798 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✔</summary>

```lean
open scoped Interval
open Set

namespace TimeScaleChainRule

/-- A time scale is a nonempty closed subset of the real numbers. -/
structure TimeScale where
  carrier : Set ℝ
  isClosed_carrier : IsClosed carrier
  nonempty_carrier : carrier.Nonempty

namespace TimeScale

/-- The forward jump operator `σ(t) = inf {s ∈ 𝕋 | s ≥ t}`. -/
noncomputable def sigma (T : TimeScale) (t : ℝ) : ℝ :=
  sInf {s : ℝ | s ∈ T.carrier ∧ t ≤ s}

/-- The graininess function `μ(t) = σ(t) - t`. -/
noncomputable def mu (T : TimeScale) (t : ℝ) : ℝ :=
  T.sigma t - t

/-- The set `𝕋^κ`: the time scale with its maximum removed, if a maximum exists. -/
noncomputable def kappa (T : TimeScale) : Set ℝ := by
  classical
  exact if h : ∃ m : ℝ, IsGreatest T.carrier m then
    T.carrier \ {Classical.choose h}
  else
    T.carrier

end TimeScale

/-- The epsilon definition of the delta (Hilger) derivative of `g` at `t`. -/
def DeltaDifferentiableAt (T : TimeScale) (g : ℝ → ℝ) (t g' : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
    ∀ s : ℝ, s ∈ T.carrier → |s - t| < δ →
      |(g (T.sigma t) - g s) - g' * (T.sigma t - s)| ≤
        ε * |T.sigma t - s|

/-- `g` is delta differentiable on `𝕋^κ`. -/
def DeltaDifferentiable (T : TimeScale) (g : ℝ → ℝ) : Prop :=
  ∀ t : ℝ, t ∈ T.kappa → ∃ g' : ℝ, DeltaDifferentiableAt T g t g'

/-- The delta derivative, chosen noncomputably from its existence. -/
noncomputable def deltaDeriv (T : TimeScale) (g : ℝ → ℝ) (t : ℝ) : ℝ := by
  classical
  exact if h : ∃ g' : ℝ, DeltaDifferentiableAt T g t g' then Classical.choose h else 0

/-- Chain rule for the delta derivative on a time scale. -/
theorem timeScale_chain_rule
    (T : TimeScale) (f g : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : DeltaDifferentiable T g)
    {t : ℝ} (ht : t ∈ T.kappa) :
    DeltaDifferentiableAt T (fun x => f (g x)) t
      ((∫ h in (0 : ℝ)..1,
          deriv f (g t + h * T.mu t * deltaDeriv T g t)) *
        deltaDeriv T g t) ∧
    deltaDeriv T (fun x => f (g x)) t =
      (∫ h in (0 : ℝ)..1,
          deriv f (g t + h * T.mu t * deltaDeriv T g t)) *
        deltaDeriv T g t := by
  sorry

end TimeScaleChainRule
```

</details>

<details>
<summary>no_bundle · **✔ ✔ ✔**</summary>

```lean
namespace TimeScale

/-- The integral form of the chain rule on a time scale: if `f` is continuously
differentiable and `g` is delta differentiable, then `f ∘ g` is delta
differentiable and
`(f ∘ g)^Δ(t) = (∫_0^1 f'(g(t) + h μ(t) g^Δ(t)) dh) g^Δ(t)`. -/
theorem chain_rule_integral_formula
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hg : IsDeltaDifferentiableOnKappa T g)
    (hf : ContDiff ℝ 1 f) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..(1 : ℝ),
          deriv f ((g t : ℝ) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}\subseteq\mathbb{R}$ be a time scale, with underlying set $\mathbb{T}$ (`T.carrier`). Write $\sigma$ for the forward jump operator, $\mu(t)=\sigma(t)-t$ for the graininess (`T.mu t`), and $\mathbb{T}^\kappa$ for `kappa T`. Let $g:\mathbb{T}\to\mathbb{R}$ and let $f:\mathbb{R}\to\mathbb{R}$ be continuously differentiable (`ContDiff ℝ 1 f`).

**Hypothesis:** $g$ is $\Delta$-differentiable at every point of $\mathbb{T}^\kappa$ (`IsDeltaDifferentiableOnKappa T g`), and $g^\Delta(t)$ denotes the $\Delta$-derivative (`deltaDerivative T g t _`).

**Conclusion:** For every $t\in\mathbb{T}^\kappa$, the composition $f\circ g:\mathbb{T}\to\mathbb{R}$ is $\Delta$-differentiable at $t$, and

$$
(f\circ g)^\Delta(t)=\left(\int_0^1 f'\bigl(g(t)+h\,\mu(t)\,g^\Delta(t)\bigr)\,dh\right)\cdot g^\Delta(t).
$$

Here $f'$ is the ordinary derivative of $f$ (`deriv f`), and the integral is the Riemann integral over $[0,1]$ of the continuous function $h\mapsto f'(g(t)+h\,\mu(t)\,g^\Delta(t))$.

In words: for every right-scattered-or-dense point $t$ of the time scale where $g$ is $\Delta$-differentiable, $f\circ g$ is $\Delta$-differentiable at $t$, and its $\Delta$-derivative is the average of $f'$ over the segment between $g(t)$ and $g(t)+\mu(t)g^\Delta(t)=g(\sigma(t))$ (in the linear approximation), multiplied by $g^\Delta(t)$. This is the integral form of the time-scale chain rule (Pötzsche's chain rule).

**Note:** The Lean code does not show the definitions of `TimeScale`, `kappa`, `IsDeltaDifferentiableAt`, and `deltaDerivative`. The description above assumes the standard definitions from time-scale calculus. The statement has no extra hypotheses beyond those in the declaration.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements assume the same things: $f$ is continuously differentiable on $\mathbb{R}$, and $g$ is Δ-differentiable at the points of $\mathbb{T}^\kappa$, which is the standard reading of "delta differentiable" on a time scale. Both conclude that $f\circ g$ is Δ-differentiable at those points with the same Pötzsche-type formula, and the integrand is continuous, so the Riemann integral is well defined. The Lean version makes explicit the pointwise quantifier over $\mathbb{T}^\kappa$ that statement A leaves implicit.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
open scoped Interval
open Set

namespace TimeScaleChainRule

/-- A time scale is a nonempty closed subset of the real numbers. -/
structure TimeScale where
  carrier : Set ℝ
  isClosed_carrier : IsClosed carrier
  nonempty_carrier : carrier.Nonempty

namespace TimeScale

/-- The forward jump operator `σ(t) = inf {s ∈ 𝕋 | s ≥ t}`. -/
noncomputable def sigma (T : TimeScale) (t : ℝ) : ℝ :=
  sInf {s : ℝ | s ∈ T.carrier ∧ t ≤ s}

/-- The graininess function `μ(t) = σ(t) - t`. -/
noncomputable def mu (T : TimeScale) (t : ℝ) : ℝ :=
  T.sigma t - t

/-- The set `𝕋^κ`: the time scale with its maximum removed, if a maximum exists. -/
noncomputable def kappa (T : TimeScale) : Set ℝ := by
  classical
  exact if h : ∃ m : ℝ, IsGreatest T.carrier m then
    T.carrier \ {Classical.choose h}
  else
    T.carrier

end TimeScale

/-- The epsilon definition of the delta (Hilger) derivative of `g` at `t`. -/
def DeltaDifferentiableAt (T : TimeScale) (g : ℝ → ℝ) (t g' : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
    ∀ s : ℝ, s ∈ T.carrier → |s - t| < δ →
      |(g (T.sigma t) - g s) - g' * (T.sigma t - s)| ≤
        ε * |T.sigma t - s|

/-- `g` is delta differentiable on `𝕋^κ`. -/
def DeltaDifferentiable (T : TimeScale) (g : ℝ → ℝ) : Prop :=
  ∀ t : ℝ, t ∈ T.kappa → ∃ g' : ℝ, DeltaDifferentiableAt T g t g'

/-- The delta derivative, chosen noncomputably from its existence. -/
noncomputable def deltaDeriv (T : TimeScale) (g : ℝ → ℝ) (t : ℝ) : ℝ := by
  classical
  exact if h : ∃ g' : ℝ, DeltaDifferentiableAt T g t g' then Classical.choose h else 0

/-- Chain rule for the delta derivative on a time scale. -/
theorem timeScale_chain_rule
    (T : TimeScale) (f g : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : DeltaDifferentiable T g)
    {t : ℝ} (ht : t ∈ T.kappa) :
    DeltaDifferentiableAt T (fun x => f (g x)) t
      ((∫ h in (0 : ℝ)..1,
          deriv f (g t + h * T.mu t * deltaDeriv T g t)) *
        deltaDeriv T g t) ∧
    deltaDeriv T (fun x => f (g x)) t =
      (∫ h in (0 : ℝ)..1,
          deriv f (g t + h * T.mu t * deltaDeriv T g t)) *
        deltaDeriv T g t := by
  sorry

end TimeScaleChainRule
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Setting.** A *time scale* is a nonempty, closed subset $\mathbb{T} \subseteq \mathbb{R}$. For a time scale $T$ (with carrier $\mathbb{T}$):

- **Forward jump:** $\sigma(t) = \inf\{s \in \mathbb{T} : s \ge t\}$.
- **Graininess:** $\mu(t) = \sigma(t) - t$.
- **$\mathbb{T}^\kappa$:** if $\mathbb{T}$ has a maximum $m$, then $\mathbb{T}^\kappa = \mathbb{T} \setminus \{m\}$; otherwise $\mathbb{T}^\kappa = \mathbb{T}$.

**Delta differentiability at a point.** For $g : \mathbb{R} \to \mathbb{R}$, $t \in \mathbb{R}$, and $g' \in \mathbb{R}$, we say $g$ is *delta differentiable at $t$ with delta derivative $g'$* (written $\text{DeltaDifferentiableAt}(T, g, t, g')$) if for every $\varepsilon > 0$ there exists $\delta > 0$ such that for all $s \in \mathbb{T}$ with $|s - t| < \delta$,
$$
\bigl|\,(g(\sigma(t)) - g(s)) - g'\,(\sigma(t) - s)\,\bigr| \;\le\; \varepsilon\,|\sigma(t) - s|.
$$

**Delta differentiability on $\mathbb{T}^\kappa$.** $g$ is *delta differentiable* (on $\mathbb{T}^\kappa$) if for every $t \in \mathbb{T}^\kappa$ there exists $g' \in \mathbb{R}$ with $g$ delta differentiable at $t$ with derivative $g'$.

**Delta derivative.** $g^\Delta(t)$, written $\text{deltaDeriv}(T, g, t)$, is defined as a value $g'$ satisfying the above condition at $t$ if one exists, and $0$ otherwise. Thus when $g$ is delta differentiable at $t$ with derivative $g'$, we have $g^\Delta(t) = g'$ (provided this value is uniquely determined, which is the intended meaning).

**Theorem (time scale chain rule).** Let $T$ be a time scale, and let $f, g : \mathbb{R} \to \mathbb{R}$ satisfy:

1. $f$ is continuously differentiable on $\mathbb{R}$ (i.e. $f \in C^1(\mathbb{R})$);
2. $g$ is delta differentiable on $\mathbb{T}^\kappa$;

and let $t \in \mathbb{T}^\kappa$. Then:

**(a)** $f \circ g$ is delta differentiable at $t$, with delta derivative
$$
\left(\int_0^1 f'\bigl(g(t) + h\,\mu(t)\,g^\Delta(t)\bigr)\,dh\right) g^\Delta(t);
$$

**(b)** the delta derivative of $f \circ g$ at $t$ equals the same quantity:
$$
(f\circ g)^\Delta(t) = \left(\int_0^1 f'\bigl(g(t) + h\,\mu(t)\,g^\Delta(t)\bigr)\,dh\right) g^\Delta(t).
$$

Here $\int_0^1$ is the Riemann integral over $[0,1]$ in the variable $h$, and $f'$ denotes `deriv f`, the ordinary derivative of $f$.

**Remarks on the formalization.**
- Since $\sigma(t)$ is defined as $\inf$ of a set in $\mathbb{R}$, Lean's convention is that $\inf \varnothing = 0$. This matters only when no point of $\mathbb{T}$ lies at or above $t$.
- The hypotheses are exactly those listed above; no additional assumptions (such as $\mu(t) \ge 0$ or regularity of $g$ beyond delta differentiability) are included.
- The statement is an unproved theorem (its proof is `sorry`).
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements assert the same time-scale chain rule for $f \in C^1(\mathbb{R})$ and $g$ delta differentiable, with the same formula $(f\circ g)^\Delta(t)=\left(\int_0^1 f'(g(t)+h\mu(t)g^\Delta(t))\,dh\right)g^\Delta(t)$. The differences are only in packaging:

- **Domain of $g$:** A takes $g:\mathbb{T}\to\mathbb{R}$, while B takes $g:\mathbb{R}\to\mathbb{R}$. Delta differentiability only involves $s\in\mathbb{T}$, so the extension does not change the content.
- **Quantifiers:** A's global statement over all points is the universal form of B's pointwise statement at $t\in\mathbb{T}^\kappa$.
- **Conclusion split:** B's (a) and (b) together say what A's single conclusion says.
- **Lean's $\inf\varnothing = 0$ convention:** this only matters when $t$ is the maximum of $\mathbb{T}$, which is excluded by $t\in\mathbb{T}^\kappa$.

This is the standard chain rule (Bohner–Peterson), so the formalization faithfully reflects the statement.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | failed to synthesize instance of type class ×2 | 8 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
open scoped Interval
open Set

namespace TimeScaleChainRule

/-- A time scale is a nonempty closed subset of the real numbers. -/
structure TimeScale where
  carrier : Set ℝ
  isClosed_carrier : IsClosed carrier
  nonempty_carrier : carrier.Nonempty

namespace TimeScale

/-- The forward jump operator `σ(t) = inf {s ∈ 𝕋 | s ≥ t}`. -/
noncomputable def sigma (T : TimeScale) (t : ℝ) : ℝ :=
  sInf {s : ℝ | s ∈ T.carrier ∧ t ≤ s}

/-- The graininess function `μ(t) = σ(t) - t`. -/
noncomputable def mu (T : TimeScale) (t : ℝ) : ℝ :=
  T.sigma t - t

/-- The set `𝕋^κ`: the time scale with its maximum removed, if a maximum exists. -/
noncomputable def kappa (T : TimeScale) : Set ℝ :=
  if h : ∃ m : ℝ, IsGreatest T.carrier m then
    T.carrier \ {Classical.choose h}
  else
    T.carrier

end TimeScale

/-- The epsilon definition of the delta (Hilger) derivative of `g` at `t`. -/
def DeltaDifferentiableAt (T : TimeScale) (g : ℝ → ℝ) (t g' : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
    ∀ s : ℝ, s ∈ T.carrier → |s - t| < δ →
      |(g (T.sigma t) - g s) - g' * (T.sigma t - s)| ≤
        ε * |T.sigma t - s|

/-- `g` is delta differentiable on `𝕋^κ`. -/
def DeltaDifferentiable (T : TimeScale) (g : ℝ → ℝ) : Prop :=
  ∀ t : ℝ, t ∈ T.kappa → ∃ g' : ℝ, DeltaDifferentiableAt T g t g'

/-- The delta derivative, chosen noncomputably from its existence. -/
noncomputable def deltaDeriv (T : TimeScale) (g : ℝ → ℝ) (t : ℝ) : ℝ :=
  if h : ∃ g' : ℝ, DeltaDifferentiableAt T g t g' then Classical.choose h else 0

/-- Chain rule for the delta derivative on a time scale. -/
theorem timeScale_chain_rule
    (T : TimeScale) (f g : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : DeltaDifferentiable T g)
    {t : ℝ} (ht : t ∈ T.kappa) :
    DeltaDifferentiableAt T (fun x => f (g x)) t
      ((∫ h in (0 : ℝ)..1,
          deriv f (g t + h * T.mu t * deltaDeriv T g t)) *
        deltaDeriv T g t) ∧
    deltaDeriv T (fun x => f (g x)) t =
      (∫ h in (0 : ℝ)..1,
          deriv f (g t + h * T.mu t * deltaDeriv T g t)) *
        deltaDeriv T g t := by
  sorry

end TimeScaleChainRule
```

Compiler feedback sent back to the model:

```
error at line 24, col 2:
failed to synthesize instance of type class
  Decidable (∃ m, IsGreatest T.carrier m)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 44, col 2:
failed to synthesize instance of type class
  Decidable (∃ g', DeltaDifferentiableAt T g t g')

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

- loogle `time scale delta derivative` → (no hits) · error: Unknown identifier `time`

- leansearch `time scale delta derivative Hilger derivative` → `Differential.logDeriv`, `HasFDerivAt`, `fwdDiff_aux.fwdDiffₗ`, `deriv.star`, `deriv`, `HasDerivAt.deriv`, `Differential.deriv`, `Polynomial.hasseDeriv_one` (dropped 1)

- loogle `"TimeScale"` → (no hits)

- loogle `"timeScale"` → (no hits)

- loogle `"Hilger"` → (no hits)

- leansearch `time scale sigma graininess delta derivative chain rule` → `deriv.scomp`, `HasStrictDerivAt.scomp_of_eq`, `HasStrictDerivAt.scomp`, `HasDerivAt.comp_of_eq`, `HasDerivAt.scomp`, `HasStrictDerivAt.comp_of_eq`, `deriv.scomp_of_eq`, `derivWithin.scomp_of_eq`

- loogle `ContDiff ℝ 1 _` → `HasCompactSupport.integral_Iic_deriv_eq`, `HasCompactSupport.integral_Ioi_deriv_eq`, `HasCompactSupport.enorm_le_lintegral_Ici_deriv`, `contDiff_norm_rpow`, `ContDiff.norm_rpow`, `MeasureTheory.lintegral_pow_le_pow_lintegral_fderiv`, `MeasureTheory.eLpNorm_le_eLpNorm_fderiv_one`, `MeasureTheory.eLpNorm_le_eLpNorm_fderiv` (dropped 1)

- loogle `intervalIntegral ∫ _ in _.._, _` → (no hits) · error: <input>:1:17: expected end of input

</details>

<details>
<summary>attempt 2</summary>

```lean
open scoped Interval
open Set

namespace TimeScaleChainRule

/-- A time scale is a nonempty closed subset of the real numbers. -/
structure TimeScale where
  carrier : Set ℝ
  isClosed_carrier : IsClosed carrier
  nonempty_carrier : carrier.Nonempty

namespace TimeScale

/-- The forward jump operator `σ(t) = inf {s ∈ 𝕋 | s ≥ t}`. -/
noncomputable def sigma (T : TimeScale) (t : ℝ) : ℝ :=
  sInf {s : ℝ | s ∈ T.carrier ∧ t ≤ s}

/-- The graininess function `μ(t) = σ(t) - t`. -/
noncomputable def mu (T : TimeScale) (t : ℝ) : ℝ :=
  T.sigma t - t

/-- The set `𝕋^κ`: the time scale with its maximum removed, if a maximum exists. -/
noncomputable def kappa (T : TimeScale) : Set ℝ := by
  classical
  exact if h : ∃ m : ℝ, IsGreatest T.carrier m then
    T.carrier \ {Classical.choose h}
  else
    T.carrier

end TimeScale

/-- The epsilon definition of the delta (Hilger) derivative of `g` at `t`. -/
def DeltaDifferentiableAt (T : TimeScale) (g : ℝ → ℝ) (t g' : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
    ∀ s : ℝ, s ∈ T.carrier → |s - t| < δ →
      |(g (T.sigma t) - g s) - g' * (T.sigma t - s)| ≤
        ε * |T.sigma t - s|

/-- `g` is delta differentiable on `𝕋^κ`. -/
def DeltaDifferentiable (T : TimeScale) (g : ℝ → ℝ) : Prop :=
  ∀ t : ℝ, t ∈ T.kappa → ∃ g' : ℝ, DeltaDifferentiableAt T g t g'

/-- The delta derivative, chosen noncomputably from its existence. -/
noncomputable def deltaDeriv (T : TimeScale) (g : ℝ → ℝ) (t : ℝ) : ℝ := by
  classical
  exact if h : ∃ g' : ℝ, DeltaDifferentiableAt T g t g' then Classical.choose h else 0

/-- Chain rule for the delta derivative on a time scale. -/
theorem timeScale_chain_rule
    (T : TimeScale) (f g : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : DeltaDifferentiable T g)
    {t : ℝ} (ht : t ∈ T.kappa) :
    DeltaDifferentiableAt T (fun x => f (g x)) t
      ((∫ h in (0 : ℝ)..1,
          deriv f (g t + h * T.mu t * deltaDeriv T g t)) *
        deltaDeriv T g t) ∧
    deltaDeriv T (fun x => f (g x)) t =
      (∫ h in (0 : ℝ)..1,
          deriv f (g t + h * T.mu t * deltaDeriv T g t)) *
        deltaDeriv T g t := by
  sorry

end TimeScaleChainRule
```

Compiler feedback sent back to the model:

```
warning at line 49, col 8:
declaration uses `sorry`
```

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- The integral form of the chain rule on a time scale: if `f` is continuously
differentiable and `g` is delta differentiable, then `f ∘ g` is delta
differentiable and
`(f ∘ g)^Δ(t) = (∫_0^1 f'(g(t) + h μ(t) g^Δ(t)) dh) g^Δ(t)`. -/
theorem chain_rule_integral_formula
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hg : IsDeltaDifferentiableOnKappa T g)
    (hf : ContDiff ℝ 1 f) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..(1 : ℝ),
          deriv f ((g t : ℝ) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  sorry

end TimeScale
```

CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Statement

Let $\mathbb{T}$ be a time scale, with $\mathbb{T}^\kappa$ its associated set (as in `kappa T`) and $\mu(t)$ the graininess at $t$. Let $g : \mathbb{T} \to \mathbb{R}$ and $f : \mathbb{R} \to \mathbb{R}$ satisfy:

1. **(hg)** $g$ is delta differentiable at every point of $\mathbb{T}^\kappa$.
2. **(hf)** $f$ is continuously differentiable on $\mathbb{R}$, i.e. $f \in C^1(\mathbb{R})$.

Then for every $t \in \mathbb{T}^\kappa$, the composition $f \circ g : \mathbb{T} \to \mathbb{R}$ is delta differentiable at $t$, and its delta derivative satisfies

$$
(f\circ g)^{\Delta}(t) \;=\; \left(\int_0^1 f'\big(g(t) + h\,\mu(t)\,g^{\Delta}(t)\big)\,dh\right) g^{\Delta}(t).
$$

Here $g^{\Delta}(t)$ is the delta derivative of $g$ at $t$, which exists by (1), and $f'$ is the ordinary derivative of $f$, which is continuous by (2). The integrand is continuous in $h$, so the integral is an ordinary Riemann integral over $[0,1]$.

## Notes on the translation

- The Lean hypothesis `ht : t ∈ kappa T` is what restricts the conclusion to $t \in \mathbb{T}^\kappa$. It is a bound variable in the universal statement, not a separate hypothesis on $g$.
- The Lean statement asserts the delta differentiability of $f \circ g$ at $t$ together with the explicit value of its delta derivative, so both claims are part of the conclusion.
- The Lean expression `(g t : ℝ)` is the real value of $g$ at $t$, coerced from the carrier.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements assume $f \in C^1(\mathbb{R})$ and that $g$ is delta differentiable on $\mathbb{T}^\kappa$, and both conclude that $f \circ g$ is delta differentiable with the same formula for $(f\circ g)^\Delta(t)$. Statement A leaves the domain of $t$ implicit, which in the standard reading is $\mathbb{T}^\kappa$, the same restriction Statement B makes explicit. The integrals and the derivative expression are identical.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- The integral form of the chain rule on a time scale: if `f` is continuously
differentiable and `g` is delta differentiable, then `f ∘ g` is delta
differentiable and
`(f ∘ g)^Δ(t) = (∫_0^1 f'(g(t) + h μ(t) g^Δ(t)) dh) g^Δ(t)`. -/
theorem chain_rule_integral_formula
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hg : IsDeltaDifferentiableOnKappa T g)
    (hf : ContDiff ℝ 1 f) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..(1 : ℝ),
          deriv f ((g t : ℝ) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -614, col 8:
declaration uses `sorry`

warning at line -529, col 8:
declaration uses `sorry`

warning at line -506, col 8:
declaration uses `sorry`

warning at line -483, col 8:
declaration uses `sorry`

warning at line -354, col 8:
declaration uses `sorry`

warning at line -315, col 8:
declaration uses `sorry`

warning at line -299, col 8:
declaration uses `sorry`

warning at line -271, col 8:
declaration uses `sorry`

warning at line -222, col 8:
declaration uses `sorry`

warning at line -212, col 8:
declaration uses `sorry`

warning at line -198, col 8:
declaration uses `sorry`

warning at line -184, col 8:
declaration uses `sorry`

warning at line -126, col 8:
declaration uses `sorry`

warning at line -13, col 8:
declaration uses `sorry`

warning at line 7, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **Dependency-Compromised** |
| outcome as logged | Partial Structural | proved |
| status / stop reason | success / success | success / success |
| attempts | skeleton 1, goals 2 (2 solved) | 2 |
| cost | $0.08548 | $0.11348 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✔ |
| uses sorry | ✘ |
| axioms | propext, sorryAx, Classical.choice, Quot.sound |
| errors (distinct) | — |

```lean
namespace TimeScale

lemma continuous_of_isDeltaDifferentiableOnKappa
    (T : TimeScale) (g : T.carrier → ℝ)
    (hg : IsDeltaDifferentiableOnKappa T g) : Continuous g := by
  rw [continuous_iff_continuousAt]
  intro t
  by_cases ht : t ∈ kappa T
  · exact (delta_differentiable_properties T g t ht).1 (hg t ht)
  · have hmax : IsLeftScatteredMax T t := by
      by_contra h
      exact ht (by simpa [kappa] using h)
    rw [Metric.continuousAt_iff]
    intro ε hε
    refine ⟨(t - T.rho t) / 2, ?_, ?_⟩
    · have hlt : (T.rho t : ℝ) < (t : ℝ) := hmax.2
      linarith
    · intro s hs
      have hst : s = t := by
        have hle : (s : ℝ) ≤ (t : ℝ) := hmax.1 s
        by_contra hne
        have hlt : (s : ℝ) < (t : ℝ) := lt_of_le_of_ne hle (fun h => hne (Subtype.ext h))
        have hmem : (s : ℝ) ∈ T.carrier ∩ Set.Iio (t : ℝ) := ⟨s.2, hlt⟩
        have hne_set : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := ⟨(s : ℝ), hmem⟩
        have hrho_eq : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
          simp [rho, hne_set]
        have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
          ⟨(t : ℝ), by rintro x ⟨_, hx⟩; exact le_of_lt hx⟩
        have hs_le : (s : ℝ) ≤ sSup (T.carrier ∩ Set.Iio (t : ℝ)) :=
          le_csSup hbdd hmem
        have hs_le_rho : (s : ℝ) ≤ (T.rho t : ℝ) := by
          simpa [hrho_eq] using hs_le
        have hdist : dist s t = (t : ℝ) - (s : ℝ) := by
          rw [Subtype.dist_eq, Real.dist_eq, abs_of_nonpos]
          · ring
          · linarith
        have hlt_dist : (t : ℝ) - (s : ℝ) < (t - T.rho t) / 2 := by
          simpa [hdist] using hs
        have hge : (t : ℝ) - (T.rho t) ≤ (t : ℝ) - (s : ℝ) := by
          linarith
        linarith
      subst hst
      simpa using hε

lemma affine_integral_deriv
    (f : ℝ → ℝ) (hf : ContDiff ℝ 1 f) (a b : ℝ) :
    (∫ h in (0 : ℝ)..1, deriv f (a + h * (b - a))) * (b - a) =
      f b - f a := by
  have hderiv : ∀ x ∈ Set.uIcc (0 : ℝ) 1,
      HasDerivAt (fun h : ℝ => a + h * (b - a)) (b - a) x := by
    intro x hx
    have h1 : HasDerivAt (fun h : ℝ => h * (b - a)) (b - a) x := by
      simpa using (hasDerivAt_id x).mul_const (b - a)
    simpa [add_comm] using h1.const_add a
  have hcont : ContinuousOn (fun _ : ℝ => b - a) (Set.uIcc (0 : ℝ) 1) :=
    continuous_const.continuousOn
  have hg : Continuous (deriv f) := hf.continuous_deriv (by norm_num)
  have h := intervalIntegral.integral_comp_mul_deriv
    (a := (0 : ℝ)) (b := 1) (f := fun h : ℝ => a + h * (b - a))
    (f' := fun _ : ℝ => b - a) (g := deriv f) hderiv hcont hg
  have hFTC : ∫ x in a..b, deriv f x = f b - f a :=
    intervalIntegral.integral_deriv_of_contDiffOn_uIcc hf.contDiffOn
  calc
    (∫ h in (0 : ℝ)..1, deriv f (a + h * (b - a))) * (b - a)
        = ∫ h in (0 : ℝ)..1, (deriv f (a + h * (b - a))) * (b - a) := by
          rw [intervalIntegral.integral_mul_const]
    _ = ∫ x in a..b, deriv f x := by
          simpa [Function.comp] using h
    _ = f b - f a := hFTC

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  intro t ht
  let Lg := deltaDerivative T g t (hg t ht)
  let I := ∫ h in (0 : ℝ)..1, deriv f ((g t) + h * T.mu t * Lg)
  change IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t (I * Lg)
  have hgAt : IsDeltaDifferentiableAt T g t Lg :=
    deltaDerivative_spec T g t (hg t ht)
  have hgs : (g (T.sigma t) : ℝ) = (g t) + T.mu t * Lg :=
    (delta_differentiable_properties T g t ht).2.2.2 Lg hgAt
  have hg_cont : Continuous g :=
    continuous_of_isDeltaDifferentiableOnKappa T g hg
  obtain ⟨c, hc1, hc2, hdiff⟩ :=
    chain_rule T g f hg_cont hg hf t ht
  have hFG_sigma :
      f (g (T.sigma t)) = f (g t) + T.mu t * (deriv f (g c) * Lg) :=
    (delta_differentiable_properties T (fun s : T.carrier => f (g s)) t ht).2.2.2
      (deriv f (g c) * Lg) hdiff
  have hFTC_aff := affine_integral_deriv f hf (g t) (g (T.sigma t))
  have hI_aff : I =
      ∫ h in (0 : ℝ)..1,
        deriv f ((g t) + h * ((g (T.sigma t) : ℝ) - (g t))) := by
    change (∫ h in (0 : ℝ)..1, deriv f ((g t) + h * T.mu t * Lg)) =
      ∫ h in (0 : ℝ)..1,
        deriv f ((g t) + h * ((g (T.sigma t) : ℝ) - (g t)))
    apply intervalIntegral.integral_congr
    intro h hh
    change deriv f (g t + h * T.mu t * Lg) =
      deriv f (g t + h * ((g (T.sigma t) : ℝ) - (g t)))
    have hmu : T.mu t * Lg = (g (T.sigma t) : ℝ) - (g t) := by linarith [hgs]
    have harg : (g t) + h * T.mu t * Lg =
        (g t) + h * ((g (T.sigma t) : ℝ) - (g t)) := by
      calc
        g t + h * T.mu t * Lg = g t + h * (T.mu t * Lg) := by ring
        _ = g t + h * ((g (T.sigma t) : ℝ) - (g t)) := by rw [hmu]
    rw [harg]
  have hFTC' : (T.mu t * Lg) * I = f (g (T.sigma t)) - f (g t) := by
    calc
      (T.mu t * Lg) * I = I * (T.mu t * Lg) := by ring
      _ = (∫ h in (0 : ℝ)..1,
              deriv f ((g t) + h * ((g (T.sigma t) : ℝ) - (g t)))) *
            ((g (T.sigma t) : ℝ) - (g t)) := by
            rw [hI_aff]
            have hmu : T.mu t * Lg = (g (T.sigma t) : ℝ) - (g t) := by linarith [hgs]
            rw [hmu]
      _ = f (g (T.sigma t)) - f (g t) := hFTC_aff
  have h_eq : (T.mu t * Lg) * I = (T.mu t * Lg) * deriv f (g c) := by
    calc
      (T.mu t * Lg) * I = f (g (T.sigma t)) - f (g t) := hFTC'
      _ = (T.mu t * Lg) * deriv f (g c) := by
        rw [hFG_sigma]
        ring
  by_cases hμLg : T.mu t * Lg = 0
  · by_cases hLg : Lg = 0
    · have htarget : I * Lg = deriv f (g c) * Lg := by
        simp [hLg]
      simpa [htarget] using hdiff
    · have hμ : T.mu t = 0 := by
        by_contra h
        exact (mul_ne_zero h hLg) hμLg
      have hσ : (T.sigma t : ℝ) = (t : ℝ) := by
        have : (T.sigma t : ℝ) - (t : ℝ) = 0 := by
          simpa [mu] using hμ
        linarith
      have hct : c = t := by
        apply Subtype.ext
        have hc2' : (c : ℝ) ≤ (T.sigma t : ℝ) := hc2
        rw [hσ] at hc2'
        exact le_antisymm hc2' hc1
      have hI : I = deriv f (g t) := by
        change (∫ h in (0 : ℝ)..1, deriv f ((g t) + h * T.mu t * Lg)) =
          deriv f (g t)
        rw [hμ]
        simp [intervalIntegral.integral_const]
      have htarget : I * Lg = deriv f (g c) * Lg := by
        rw [hI, hct]
      simpa [htarget] using hdiff
  · have hIeq : I = deriv f (g c) :=
      mul_left_cancel₀ hμLg h_eq
    have htarget : I * Lg = deriv f (g c) * Lg := by
      rw [hIeq]
    simpa [htarget] using hdiff

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Application type mismatch: The argument; Tactic `rewrite` failed: Did not find an occurrence of the pattern ×2; Function expected at | 8 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

lemma continuous_of_isDeltaDifferentiableOnKappa
    (T : TimeScale) (g : T.carrier → ℝ)
    (hg : IsDeltaDifferentiableOnKappa T g) : Continuous g := by
  rw [continuous_iff_continuousAt]
  intro t
  by_cases ht : t ∈ kappa T
  · exact (delta_differentiable_properties T g t ht).1 (hg t ht)
  · have hmax : IsLeftScatteredMax T t := by
      by_contra h
      exact ht (by simpa [kappa] using h)
    rw [Metric.continuousAt_iff]
    intro ε hε
    refine ⟨(t - T.rho t) / 2, ?_, ?_⟩
    · have hlt : (T.rho t : ℝ) < (t : ℝ) := hmax.2
      linarith
    · intro s hs
      have hst : s = t := by
        have hle : (s : ℝ) ≤ (t : ℝ) := hmax.1 s
        by_contra hne
        have hlt : (s : ℝ) < (t : ℝ) := lt_of_le_of_ne hle hne
        have hmem : (s : ℝ) ∈ T.carrier ∩ Set.Iio (t : ℝ) := ⟨s.2, hlt⟩
        have hne_set : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := ⟨(s : ℝ), hmem⟩
        have hrho_eq : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
          simp [rho, hne_set]
        have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
          ⟨(t : ℝ), by rintro x ⟨_, hx⟩; exact le_of_lt hx⟩
        have hs_le : (s : ℝ) ≤ sSup (T.carrier ∩ Set.Iio (t : ℝ)) :=
          le_csSup hbdd hmem
        have hs_le_rho : (s : ℝ) ≤ (T.rho t : ℝ) := by
          simpa [hrho_eq] using hs_le
        have hdist : dist s t = (t : ℝ) - (s : ℝ) := by
          rw [Subtype.dist_eq, Real.dist_eq, abs_of_nonpos]
          · ring
          · linarith
        have hlt_dist : (t : ℝ) - (s : ℝ) < (t - T.rho t) / 2 := by
          simpa [hdist] using hs
        have hge : (t : ℝ) - (T.rho t) ≤ (t : ℝ) - (s : ℝ) := by
          linarith
        linarith
      subst hst
      simp [hε]

lemma affine_integral_deriv
    (f : ℝ → ℝ) (hf : ContDiff ℝ 1 f) (a b : ℝ) :
    (∫ h in (0 : ℝ)..1, deriv f (a + h * (b - a))) * (b - a) =
      f b - f a := by
  have hderiv : ∀ x ∈ Set.uIcc (0 : ℝ) 1,
      HasDerivAt (fun h : ℝ => a + h * (b - a)) (b - a) x := by
    intro x hx
    have h1 : HasDerivAt (fun h : ℝ => h * (b - a)) (b - a) x := by
      simpa using (hasDerivAt_id x).mul_const (b - a)
    simpa [add_comm] using h1.const_add a
  have hcont : ContinuousOn (fun _ : ℝ => b - a) (Set.uIcc (0 : ℝ) 1) :=
    continuous_const.continuousOn
  have hg : Continuous (deriv f) := hf.continuous_deriv (by norm_num)
  have h := intervalIntegral.integral_comp_mul_deriv
    (a := (0 : ℝ)) (b := 1) (f := fun h : ℝ => a + h * (b - a))
    (f' := fun _ : ℝ => b - a) (g := deriv f) hderiv hcont hg
  have hFTC : ∫ x in a..b, deriv f x = f b - f a :=
    intervalIntegral.integral_deriv_of_contDiffOn_uIcc hf.contDiffOn
  calc
    (∫ h in (0 : ℝ)..1, deriv f (a + h * (b - a))) * (b - a)
        = ∫ h in (0 : ℝ)..1, (deriv f (a + h * (b - a))) * (b - a) := by
          rw [intervalIntegral.integral_mul_const]
    _ = ∫ x in a..b, deriv f x := by
          simpa [Function.comp] using h
    _ = f b - f a := hFTC

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  intro t ht
  let Lg := deltaDerivative T g t (hg t ht)
  let I := ∫ h in (0 : ℝ)..1, deriv f ((g t) + h * T.mu t * Lg)
  change IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t (I * Lg)
  have hgAt : IsDeltaDifferentiableAt T g t Lg :=
    deltaDerivative_spec T g t (hg t ht)
  have hgs : (g (T.sigma t) : ℝ) = (g t) + T.mu t * Lg :=
    (delta_differentiable_properties T g t ht).2.2.2 Lg hgAt
  have hg_cont : Continuous g :=
    continuous_of_isDeltaDifferentiableOnKappa T g hg
  obtain ⟨c, hc1, hc2, hdiff⟩ :=
    chain_rule T g f hg_cont hg hf t ht
  have hFG_sigma :
      f (g (T.sigma t)) = f (g t) + T.mu t * (deriv f (g c) * Lg) :=
    (delta_differentiable_properties T (fun s : T.carrier => f (g s)) t ht).2.2.2
      (deriv f (g c) * Lg) hdiff
  have hFTC_aff := affine_integral_deriv f hf (g t) (g (T.sigma t))
  have hI_aff : I =
      ∫ h in (0 : ℝ)..1,
        deriv f ((g t) + h * ((g (T.sigma t) : ℝ) - (g t))) := by
    change (∫ h in (0 : ℝ)..1, deriv f ((g t) + h * T.mu t * Lg)) =
      ∫ h in (0 : ℝ)..1,
        deriv f ((g t) + h * ((g (T.sigma t) : ℝ) - (g t)))
    apply intervalIntegral.integral_congr
    intro h hh
    have harg : (g t) + h * T.mu t * Lg =
        (g t) + h * ((g (T.sigma t) : ℝ) - (g t)) := by
      rw [show T.mu t * Lg = (g (T.sigma t) : ℝ) - (g t) by linarith [hgs]]
      ring
    rw [harg]
  have hFTC' : (T.mu t * Lg) * I = f (g (T.sigma t)) - f (g t) := by
    calc
      (T.mu t * Lg) * I = I * (T.mu t * Lg) := by ring
      _ = (∫ h in (0 : ℝ)..1,
              deriv f ((g t) + h * ((g (T.sigma t) : ℝ) - (g t)))) *
            ((g (T.sigma t) : ℝ) - (g t)) := by
            rw [hI_aff]
            congr 1
            linarith [hgs]
      _ = f (g (T.sigma t)) - f (g t) := hFTC_aff
  have h_eq : (T.mu t * Lg) * I = (T.mu t * Lg) * deriv f (g c) := by
    calc
      (T.mu t * Lg) * I = f (g (T.sigma t)) - f (g t) := hFTC'
      _ = (T.mu t * Lg) * deriv f (g c) := by
        rw [hFG_sigma]
        ring
  by_cases hμLg : T.mu t * Lg = 0
  · by_cases hLg : Lg = 0
    · have htarget : I * Lg = deriv f (g c) * Lg := by
        simp [hLg]
      simpa [htarget] using hdiff
    · have hμ : T.mu t = 0 := by
        by_contra h
        exact hμLg (mul_ne_zero h hLg)
      have hσ : (T.sigma t : ℝ) = (t : ℝ) := by
        have : (T.sigma t : ℝ) - (t : ℝ) = 0 := by
          simpa [mu] using hμ
        linarith
      have hct : c = t := by
        apply Subtype.ext
        have hc2' : (c : ℝ) ≤ (T.sigma t : ℝ) := hc2
        rw [hσ] at hc2'
        exact le_antisymm hc2' hc1
      have hI : I = deriv f (g t) := by
        change (∫ h in (0 : ℝ)..1, deriv f ((g t) + h * T.mu t * Lg)) =
          deriv f (g t)
        rw [hμ]
        simp [intervalIntegral.integral_const]
      have htarget : I * Lg = deriv f (g c) * Lg := by
        rw [hI, hct]
      simpa [htarget] using hdiff
  · have hIeq : I = deriv f (g c) :=
      mul_left_cancel₀ hμLg h_eq
    have htarget : I * Lg = deriv f (g c) * Lg := by
      rw [hIeq]
    simpa [htarget] using hdiff

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 22, col 59:
Application type mismatch: The argument
  hne
has type
  ¬s = t
but is expected to have type
  ↑s ≠ ↑t
in the application
  lt_of_le_of_ne hle hne

error at line 107, col 10:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  T.mu t * Lg
in the target expression
  g t + h * T.mu t * Lg = g t + h * (g (T.sigma t) - g t)

T : TimeScale
g : ↑T.carrier → ℝ
f : ℝ → ℝ
hf : ContDiff ℝ 1 f
hg : T.IsDeltaDifferentiableOnKappa g
t : ↑T.carrier
ht : t ∈ T.kappa
Lg : ℝ := T.deltaDerivative g t ⋯
I : ℝ := ∫ (h : ℝ) in 0..1, deriv f (g t + h * T.mu t * Lg)
hgAt : T.IsDeltaDifferentiableAt g t Lg
hgs : g (T.sigma t) = g t + T.mu t * Lg
hg_cont : Continuous g
c : ↑T.carrier
hc1 : ↑t ≤ ↑c
hc2 : ↑c ≤ ↑(T.sigma t)
hdiff : T.IsDeltaDifferentiableAt (fun s => f (g s)) t (deriv f (g c) * T.deltaDerivative g t ⋯)
hFG_sigma : f (g (T.sigma t)) = f (g t) + T.mu t * (deriv f (g c) * Lg)
hFTC_aff :
  (∫ (h : ℝ) in 0..1, deriv f (g t + h * (g (T.sigma t) - g t))) * (g (T.sigma t) - g t) = f (g (T.sigma t)) - f (g t)
h : ℝ
hh : h ∈ Set.uIcc 0 1
⊢ g t + h * T.mu t * Lg = g t + h * (g (T.sigma t) - g t)

error at line 109, col 8:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  g t + h * T.mu t * Lg
in the target expression
  (fun x => deriv f (g t + x * T.mu t * Lg)) h = (fun x => deriv f (g t + x * (g (T.sigma t) - g t))) h

T : TimeScale
g : ↑T.carrier → ℝ
f : ℝ → ℝ
hf : ContDiff ℝ 1 f
hg : T.IsDeltaDifferentiableOnKappa g
t : ↑T.carrier
ht : t ∈ T.kappa
Lg : ℝ := T.deltaDerivative g t ⋯
I : ℝ := ∫ (h : ℝ) in 0..1, deriv f (g t + h * T.mu t * Lg)
hgAt : T.IsDeltaDifferentiableAt g t Lg
hgs : g (T.sigma t) = g t + T.mu t * Lg
hg_cont : Continuous g
c : ↑T.carrier
hc1 : ↑t ≤ ↑c
hc2 : ↑c ≤ ↑(T.sigma t)
hdiff : T.IsDeltaDifferentiableAt (fun s => f (g s)) t (deriv f (g c) * T.deltaDerivative g t ⋯)
hFG_sigma : f (g (T.sigma t)) = f (g t) + T.mu t * (deriv f (g c) * Lg)
hFTC_aff :
  (∫ (h : ℝ) in 0..1, deriv f (g t + h * (g (T.sigma t) - g t))) * (g (T.sigma t) - g t) = f (g (T.sigma t)) - f (g t)
h : ℝ
hh : h ∈ Set.uIcc 0 1
harg : g t + h * T.mu t * Lg = g t + h * (g (T.sigma t) - g t)
⊢ (fun x => deriv f (g t + x * T.mu t * Lg)) h = (fun x => deriv f (g t + x * (g (T.sigma t) - g t))) h

error at line 133, col 14:
Function expected at
  hμLg
but this term has type
  T.mu t * Lg = 0

Note: Expected a function because this term is being applied to the argument
  (mul_ne_zero h hLg)
```

- leansearch `fundamental theorem of calculus integral of derivative over interval equals difference` → `intervalIntegral.integral_derivWithin_uIcc_of_contDiffOn_uIcc`, `intervalIntegral.integral_deriv_eq_sub`, `intervalIntegral.integral_eq_sub_of_hasDerivAt_of_tendsto`, `intervalIntegral.integral_eq_sub_of_hasDeriv_right_of_le`, `intervalIntegral.integral_unitInterval_deriv_eq_sub`, `intervalIntegral.integral_eq_sub_of_hasDeriv_right`, `intervalIntegral.integral_eq_sub_of_hasDerivAt`, `intervalIntegral.integral_deriv_of_contDiffOn_uIcc`

- loogle `intervalIntegral.integral_deriv_eq_sub` → `intervalIntegral.integral_deriv_eq_sub`

- leansearch `substitution rule interval integral compose affine map derivative` → `intervalIntegral.integral_comp_mul_deriv''`, `intervalIntegral.integral_comp_mul_deriv'`, `intervalIntegral.integral_deriv_comp_mul_deriv'`, `intervalIntegral.integral_comp_smul_deriv`, `intervalIntegral.integral_comp_smul_deriv'`, `intervalIntegral.integral_deriv_comp_mul_deriv`, `intervalIntegral.integral_comp_mul_deriv'''`, `intervalIntegral.integral_comp_smul_deriv'''`

- loogle `intervalIntegral.integral_comp_mul_deriv` → `intervalIntegral.integral_comp_mul_deriv`

- loogle `ContDiff.continuous_deriv` → `ContDiff.continuous_deriv`

- loogle `intervalIntegral.integral_const` → `intervalIntegral.integral_const`

- loogle `Subtype.dist_eq` → `Subtype.dist_eq`

- loogle `dist_eq_norm Subtype` → (no hits)

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

lemma continuous_of_isDeltaDifferentiableOnKappa
    (T : TimeScale) (g : T.carrier → ℝ)
    (hg : IsDeltaDifferentiableOnKappa T g) : Continuous g := by
  rw [continuous_iff_continuousAt]
  intro t
  by_cases ht : t ∈ kappa T
  · exact (delta_differentiable_properties T g t ht).1 (hg t ht)
  · have hmax : IsLeftScatteredMax T t := by
      by_contra h
      exact ht (by simpa [kappa] using h)
    rw [Metric.continuousAt_iff]
    intro ε hε
    refine ⟨(t - T.rho t) / 2, ?_, ?_⟩
    · have hlt : (T.rho t : ℝ) < (t : ℝ) := hmax.2
      linarith
    · intro s hs
      have hst : s = t := by
        have hle : (s : ℝ) ≤ (t : ℝ) := hmax.1 s
        by_contra hne
        have hlt : (s : ℝ) < (t : ℝ) := lt_of_le_of_ne hle (fun h => hne (Subtype.ext h))
        have hmem : (s : ℝ) ∈ T.carrier ∩ Set.Iio (t : ℝ) := ⟨s.2, hlt⟩
        have hne_set : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := ⟨(s : ℝ), hmem⟩
        have hrho_eq : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
          simp [rho, hne_set]
        have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
          ⟨(t : ℝ), by rintro x ⟨_, hx⟩; exact le_of_lt hx⟩
        have hs_le : (s : ℝ) ≤ sSup (T.carrier ∩ Set.Iio (t : ℝ)) :=
          le_csSup hbdd hmem
        have hs_le_rho : (s : ℝ) ≤ (T.rho t : ℝ) := by
          simpa [hrho_eq] using hs_le
        have hdist : dist s t = (t : ℝ) - (s : ℝ) := by
          rw [Subtype.dist_eq, Real.dist_eq, abs_of_nonpos]
          · ring
          · linarith
        have hlt_dist : (t : ℝ) - (s : ℝ) < (t - T.rho t) / 2 := by
          simpa [hdist] using hs
        have hge : (t : ℝ) - (T.rho t) ≤ (t : ℝ) - (s : ℝ) := by
          linarith
        linarith
      subst hst
      simpa using hε

lemma affine_integral_deriv
    (f : ℝ → ℝ) (hf : ContDiff ℝ 1 f) (a b : ℝ) :
    (∫ h in (0 : ℝ)..1, deriv f (a + h * (b - a))) * (b - a) =
      f b - f a := by
  have hderiv : ∀ x ∈ Set.uIcc (0 : ℝ) 1,
      HasDerivAt (fun h : ℝ => a + h * (b - a)) (b - a) x := by
    intro x hx
    have h1 : HasDerivAt (fun h : ℝ => h * (b - a)) (b - a) x := by
      simpa using (hasDerivAt_id x).mul_const (b - a)
    simpa [add_comm] using h1.const_add a
  have hcont : ContinuousOn (fun _ : ℝ => b - a) (Set.uIcc (0 : ℝ) 1) :=
    continuous_const.continuousOn
  have hg : Continuous (deriv f) := hf.continuous_deriv (by norm_num)
  have h := intervalIntegral.integral_comp_mul_deriv
    (a := (0 : ℝ)) (b := 1) (f := fun h : ℝ => a + h * (b - a))
    (f' := fun _ : ℝ => b - a) (g := deriv f) hderiv hcont hg
  have hFTC : ∫ x in a..b, deriv f x = f b - f a :=
    intervalIntegral.integral_deriv_of_contDiffOn_uIcc hf.contDiffOn
  calc
    (∫ h in (0 : ℝ)..1, deriv f (a + h * (b - a))) * (b - a)
        = ∫ h in (0 : ℝ)..1, (deriv f (a + h * (b - a))) * (b - a) := by
          rw [intervalIntegral.integral_mul_const]
    _ = ∫ x in a..b, deriv f x := by
          simpa [Function.comp] using h
    _ = f b - f a := hFTC

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  intro t ht
  let Lg := deltaDerivative T g t (hg t ht)
  let I := ∫ h in (0 : ℝ)..1, deriv f ((g t) + h * T.mu t * Lg)
  change IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t (I * Lg)
  have hgAt : IsDeltaDifferentiableAt T g t Lg :=
    deltaDerivative_spec T g t (hg t ht)
  have hgs : (g (T.sigma t) : ℝ) = (g t) + T.mu t * Lg :=
    (delta_differentiable_properties T g t ht).2.2.2 Lg hgAt
  have hg_cont : Continuous g :=
    continuous_of_isDeltaDifferentiableOnKappa T g hg
  obtain ⟨c, hc1, hc2, hdiff⟩ :=
    chain_rule T g f hg_cont hg hf t ht
  have hFG_sigma :
      f (g (T.sigma t)) = f (g t) + T.mu t * (deriv f (g c) * Lg) :=
    (delta_differentiable_properties T (fun s : T.carrier => f (g s)) t ht).2.2.2
      (deriv f (g c) * Lg) hdiff
  have hFTC_aff := affine_integral_deriv f hf (g t) (g (T.sigma t))
  have hI_aff : I =
      ∫ h in (0 : ℝ)..1,
        deriv f ((g t) + h * ((g (T.sigma t) : ℝ) - (g t))) := by
    change (∫ h in (0 : ℝ)..1, deriv f ((g t) + h * T.mu t * Lg)) =
      ∫ h in (0 : ℝ)..1,
        deriv f ((g t) + h * ((g (T.sigma t) : ℝ) - (g t)))
    apply intervalIntegral.integral_congr
    intro h hh
    change deriv f (g t + h * T.mu t * Lg) =
      deriv f (g t + h * ((g (T.sigma t) : ℝ) - (g t)))
    have hmu : T.mu t * Lg = (g (T.sigma t) : ℝ) - (g t) := by linarith [hgs]
    have harg : (g t) + h * T.mu t * Lg =
        (g t) + h * ((g (T.sigma t) : ℝ) - (g t)) := by
      calc
        g t + h * T.mu t * Lg = g t + h * (T.mu t * Lg) := by ring
        _ = g t + h * ((g (T.sigma t) : ℝ) - (g t)) := by rw [hmu]
    rw [harg]
  have hFTC' : (T.mu t * Lg) * I = f (g (T.sigma t)) - f (g t) := by
    calc
      (T.mu t * Lg) * I = I * (T.mu t * Lg) := by ring
      _ = (∫ h in (0 : ℝ)..1,
              deriv f ((g t) + h * ((g (T.sigma t) : ℝ) - (g t)))) *
            ((g (T.sigma t) : ℝ) - (g t)) := by
            rw [hI_aff]
            have hmu : T.mu t * Lg = (g (T.sigma t) : ℝ) - (g t) := by linarith [hgs]
            rw [hmu]
      _ = f (g (T.sigma t)) - f (g t) := hFTC_aff
  have h_eq : (T.mu t * Lg) * I = (T.mu t * Lg) * deriv f (g c) := by
    calc
      (T.mu t * Lg) * I = f (g (T.sigma t)) - f (g t) := hFTC'
      _ = (T.mu t * Lg) * deriv f (g c) := by
        rw [hFG_sigma]
        ring
  by_cases hμLg : T.mu t * Lg = 0
  · by_cases hLg : Lg = 0
    · have htarget : I * Lg = deriv f (g c) * Lg := by
        simp [hLg]
      simpa [htarget] using hdiff
    · have hμ : T.mu t = 0 := by
        by_contra h
        exact (mul_ne_zero h hLg) hμLg
      have hσ : (T.sigma t : ℝ) = (t : ℝ) := by
        have : (T.sigma t : ℝ) - (t : ℝ) = 0 := by
          simpa [mu] using hμ
        linarith
      have hct : c = t := by
        apply Subtype.ext
        have hc2' : (c : ℝ) ≤ (T.sigma t : ℝ) := hc2
        rw [hσ] at hc2'
        exact le_antisymm hc2' hc1
      have hI : I = deriv f (g t) := by
        change (∫ h in (0 : ℝ)..1, deriv f ((g t) + h * T.mu t * Lg)) =
          deriv f (g t)
        rw [hμ]
        simp [intervalIntegral.integral_const]
      have htarget : I * Lg = deriv f (g c) * Lg := by
        rw [hI, hct]
      simpa [htarget] using hdiff
  · have hIeq : I = deriv f (g c) :=
      mul_left_cancel₀ hμLg h_eq
    have htarget : I * Lg = deriv f (g c) * Lg := by
      rw [hIeq]
    simpa [htarget] using hdiff

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -616, col 8:
declaration uses `sorry`

warning at line -531, col 8:
declaration uses `sorry`

warning at line -508, col 8:
declaration uses `sorry`

warning at line -485, col 8:
declaration uses `sorry`

warning at line -356, col 8:
declaration uses `sorry`

warning at line -317, col 8:
declaration uses `sorry`

warning at line -301, col 8:
declaration uses `sorry`

warning at line -273, col 8:
declaration uses `sorry`

warning at line -224, col 8:
declaration uses `sorry`

warning at line -214, col 8:
declaration uses `sorry`

warning at line -200, col 8:
declaration uses `sorry`

warning at line -186, col 8:
declaration uses `sorry`

warning at line -128, col 8:
declaration uses `sorry`

warning at line -15, col 8:
declaration uses `sorry`

warning at line 3, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.continuous_of_isDeltaDifferentiableOnKappa`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 45, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.affine_integral_deriv`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 71, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.chain_rule_integral_form`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>
