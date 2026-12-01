# unb-AryelKathleenDeAraujoSilva_thm_1_3_12

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_1_3_12.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 5 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
If $f \in C_{r d}$ and $f^{\Delta} \geq 0$, then $f$ is nondecreasing.
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (other) | **✘** | $0.00435 |
| [no_context](#no_context) | ✔ (✘) | 2 | ✔ | ✔ (none) | **✔** | $0.01619 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✔ | ✔ (none) | **✔** | $0.00350 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

/-- If `f` is rd-continuous, delta differentiable on `T^κ`, and its delta
derivative is nonnegative, then `f` is nondecreasing on the time scale. -/
theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · **✔ ✔ ✔**</summary>

```lean
open Set Filter Topology
open scoped Topology
open Classical

namespace TimeScaleIntegration

structure HilgerTimeScale where
  carrier : Set ℝ
  isClosed_carrier : IsClosed carrier
  nonempty_carrier : carrier.Nonempty

noncomputable def TSForwardJump (T : HilgerTimeScale) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T.carrier, t < s then
    sInf {s ∈ T.carrier | t < s}
  else t

def TSKappa (T : HilgerTimeScale) : Set ℝ :=
  {t | t ∈ T.carrier ∧ ¬ ∀ s ∈ T.carrier, s ≤ t}

def TSRightDense (T : HilgerTimeScale) (t : ℝ) : Prop :=
  t ∈ T.carrier ∧ ∀ ε > 0, ∃ s ∈ T.carrier, t < s ∧ s < t + ε

def TSLeftDense (T : HilgerTimeScale) (t : ℝ) : Prop :=
  t ∈ T.carrier ∧ ∀ ε > 0, ∃ s ∈ T.carrier, t - ε < s ∧ s < t

def TSRdContinuous (T : HilgerTimeScale) (f : ℝ → ℝ) : Prop :=
  (∀ t ∈ T.carrier, TSRightDense T t → ContinuousWithinAt f T.carrier t) ∧
  (∀ t ∈ T.carrier, TSLeftDense T t →
    ∃ L : ℝ, Tendsto f (𝓝[<] t ⊓ Filter.principal T.carrier) (𝓝 L))

def TSC_rd (T : HilgerTimeScale) : Set (ℝ → ℝ) :=
  {f | TSRdContinuous T f}

def TSIsDeltaDerivative (T : HilgerTimeScale) (f : ℝ → ℝ) (t y : ℝ) : Prop :=
  t ∈ TSKappa T ∧
    ∀ ε > 0, ∃ δ > 0, ∀ s ∈ T.carrier, |s - t| < δ →
      |(f (TSForwardJump T t) - f s) - y * (TSForwardJump T t - s)| ≤
        ε * |TSForwardJump T t - s|

def TSHasNonnegativeDeltaDerivative (T : HilgerTimeScale) (f : ℝ → ℝ) : Prop :=
  ∃ g : ℝ → ℝ,
    (∀ t ∈ TSKappa T, TSIsDeltaDerivative T f t (g t)) ∧
    (∀ t ∈ TSKappa T, 0 ≤ g t)

theorem rdContinuous_monotone_of_deltaDerivative_nonneg
    (T : HilgerTimeScale) (f : ℝ → ℝ)
    (hf : f ∈ TSC_rd T)
    (hΔ : TSHasNonnegativeDeltaDerivative T f) :
    MonotoneOn f T.carrier := by
  sorry

end TimeScaleIntegration
```

</details>

<details>
<summary>no_bundle · **✔ ✔ ✔**</summary>

```lean
namespace TimeScale

/-- If `f ∈ C_rd` and its delta derivative is nonnegative on `T^κ`, then `f` is
nondecreasing on the time scale. -/
theorem monotone_of_rdContinuous_deltaDerivative_nonneg
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf : IsRdContinuous T f)
    (hdiff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hdiff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- If `f` is rd-continuous, delta differentiable on `T^κ`, and its delta
derivative is nonnegative, then `f` is nondecreasing on the time scale. -/
theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
**Theorem.** Let $\mathbb{T}$ be a time scale and let $f:\mathbb{T}\to\mathbb{R}$ be a function such that:

1. $f$ is rd-continuous on $\mathbb{T}$. (`hf_rd`)
2. $f$ is delta differentiable at every point of $\mathbb{T}^\kappa$. (`hf_diff`)
3. For every $t\in\mathbb{T}^\kappa$, the delta derivative $f^\Delta(t)$ satisfies $f^\Delta(t)\ge 0$. (`hderiv`)

Then $f$ is nondecreasing on $\mathbb{T}$: for all $r,s\in\mathbb{T}$ with $r\le s$, we have $f(r)\le f(s)$.

---

**Notes on the translation:**

- The Lean names `IsRdContinuous`, `IsDeltaDifferentiableOnKappa`, `deltaDerivative`, and `kappa` are not defined in the snippet, so I have rendered them with their standard meanings: rd-continuity, delta differentiability on $\mathbb{T}^\kappa$, the delta derivative $f^\Delta$, and the set $\mathbb{T}^\kappa$ (the time scale with its maximal point removed, if it has one).
- In `hderiv`, the delta derivative is evaluated using the differentiability witness `hf_diff t ht`. Mathematically this just means $f^\Delta(t)$ is taken at the point $t$, where $f$ is known to be delta differentiable.
- The order $r \le s$ and the conclusion $f(r)\le f(s)$ are taken in $\mathbb{R}$, via the coercion of the points of $\mathbb{T}$ to real numbers.
- The hypothesis on the derivative is required only on $\mathbb{T}^\kappa$, while the conclusion concerns all of $\mathbb{T}$. This is the statement as written, and I have kept that asymmetry.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

The two statements match in objects, hypotheses, conclusion, and quantifiers. Both assume an rd-continuous $f$ on $\mathbb{T}$, delta differentiability with $f^\Delta \ge 0$ on $\mathbb{T}^\kappa$, and conclude monotonicity on all of $\mathbb{T}$. The "issue" field is set to "other" only because the schema requires a value, not because a discrepancy was found.

One point needed checking: monotonicity over all of $\mathbb{T}$ requires continuity at points where the derivative hypothesis does not apply, namely a maximal point $M$ of $\mathbb{T}$. There $M$ is right-dense, so rd-continuity forces continuity at $M$ from the left, which is what the argument needs.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
open Set Filter Topology
open scoped Topology
open Classical

namespace TimeScaleIntegration

structure HilgerTimeScale where
  carrier : Set ℝ
  isClosed_carrier : IsClosed carrier
  nonempty_carrier : carrier.Nonempty

noncomputable def TSForwardJump (T : HilgerTimeScale) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T.carrier, t < s then
    sInf {s ∈ T.carrier | t < s}
  else t

def TSKappa (T : HilgerTimeScale) : Set ℝ :=
  {t | t ∈ T.carrier ∧ ¬ ∀ s ∈ T.carrier, s ≤ t}

def TSRightDense (T : HilgerTimeScale) (t : ℝ) : Prop :=
  t ∈ T.carrier ∧ ∀ ε > 0, ∃ s ∈ T.carrier, t < s ∧ s < t + ε

def TSLeftDense (T : HilgerTimeScale) (t : ℝ) : Prop :=
  t ∈ T.carrier ∧ ∀ ε > 0, ∃ s ∈ T.carrier, t - ε < s ∧ s < t

def TSRdContinuous (T : HilgerTimeScale) (f : ℝ → ℝ) : Prop :=
  (∀ t ∈ T.carrier, TSRightDense T t → ContinuousWithinAt f T.carrier t) ∧
  (∀ t ∈ T.carrier, TSLeftDense T t →
    ∃ L : ℝ, Tendsto f (𝓝[<] t ⊓ Filter.principal T.carrier) (𝓝 L))

def TSC_rd (T : HilgerTimeScale) : Set (ℝ → ℝ) :=
  {f | TSRdContinuous T f}

def TSIsDeltaDerivative (T : HilgerTimeScale) (f : ℝ → ℝ) (t y : ℝ) : Prop :=
  t ∈ TSKappa T ∧
    ∀ ε > 0, ∃ δ > 0, ∀ s ∈ T.carrier, |s - t| < δ →
      |(f (TSForwardJump T t) - f s) - y * (TSForwardJump T t - s)| ≤
        ε * |TSForwardJump T t - s|

def TSHasNonnegativeDeltaDerivative (T : HilgerTimeScale) (f : ℝ → ℝ) : Prop :=
  ∃ g : ℝ → ℝ,
    (∀ t ∈ TSKappa T, TSIsDeltaDerivative T f t (g t)) ∧
    (∀ t ∈ TSKappa T, 0 ≤ g t)

theorem rdContinuous_monotone_of_deltaDerivative_nonneg
    (T : HilgerTimeScale) (f : ℝ → ℝ)
    (hf : f ∈ TSC_rd T)
    (hΔ : TSHasNonnegativeDeltaDerivative T f) :
    MonotoneOn f T.carrier := by
  sorry

end TimeScaleIntegration
```

CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Setting and notation

Throughout, $\mathbb{T}$ is a **Hilger time scale**: a nonempty, closed subset of $\mathbb{R}$. Write $\sigma(t)$ for the forward jump, $\kappa(\mathbb{T})$ for the set of points of $\mathbb{T}$ that are not an upper bound of $\mathbb{T}$, and $f^\Delta(t)$ for the delta derivative. Here $f$ ranges over functions $\mathbb{R} \to \mathbb{R}$.

## Definitions

**Time scale.** $\mathbb{T}\subseteq\mathbb{R}$ is closed and nonempty.

**Forward jump.** For $t\in\mathbb{R}$,
$$
\sigma(t)=\begin{cases}\inf\{s\in\mathbb{T} : t<s\} & \text{if } \exists\, s\in\mathbb{T} \text{ with } t<s,\\ t & \text{otherwise.}\end{cases}
$$

**$\kappa$-set.** $\kappa(\mathbb{T})=\{t\in\mathbb{T} : \neg\,\forall s\in\mathbb{T},\ s\le t\}$, i.e. $t\in\mathbb{T}$ and there exists $s\in\mathbb{T}$ with $s>t$. Thus $\kappa(\mathbb{T})$ is $\mathbb{T}$ with its maximum removed, if a maximum exists.

**Right-dense point.** $t$ is right-dense in $\mathbb{T}$ if $t\in\mathbb{T}$ and for every $\varepsilon>0$ there is $s\in\mathbb{T}$ with $t<s<t+\varepsilon$.

**Left-dense point.** $t$ is left-dense in $\mathbb{T}$ if $t\in\mathbb{T}$ and for every $\varepsilon>0$ there is $s\in\mathbb{T}$ with $t-\varepsilon<s<t$.

**rd-continuity.** $f$ is rd-continuous on $\mathbb{T}$, written $f\in\mathcal{C}_{\mathrm{rd}}(\mathbb{T})$, if both of the following hold:

1. For every right-dense $t\in\mathbb{T}$, the restriction $f|_{\mathbb{T}}$ is continuous at $t$ relative to $\mathbb{T}$, i.e. $\lim_{s\to t,\ s\in\mathbb{T}} f(s)=f(t)$.
2. For every left-dense $t\in\mathbb{T}$, the left limit exists along $\mathbb{T}$: there is $L\in\mathbb{R}$ with $\lim_{s\to t^-,\ s\in\mathbb{T}} f(s)=L$.

Note that condition 2 asserts only that the left limit exists; it does not require $L=f(t)$.

**Delta derivative.** For $t\in\mathbb{R}$ and $y\in\mathbb{R}$, $f$ has delta derivative $f^\Delta(t)=y$ at $t$ if $t\in\kappa(\mathbb{T})$ and for every $\varepsilon>0$ there is $\delta>0$ such that for all $s\in\mathbb{T}$ with $|s-t|<\delta$,
$$
\bigl|\,(f(\sigma(t))-f(s))-y\,(\sigma(t)-s)\,\bigr|\ \le\ \varepsilon\,|\sigma(t)-s|.
$$

**Nonnegative delta derivative.** $f$ has a nonnegative delta derivative on $\mathbb{T}$ if there exists a function $g:\mathbb{R}\to\mathbb{R}$ such that:

- for every $t\in\kappa(\mathbb{T})$, $f$ has delta derivative $g(t)$ at $t$; and
- for every $t\in\kappa(\mathbb{T})$, $g(t)\ge 0$.

## Theorem

Let $\mathbb{T}$ be a Hilger time scale and let $f:\mathbb{R}\to\mathbb{R}$. Suppose:

- **(hf)** $f\in\mathcal{C}_{\mathrm{rd}}(\mathbb{T})$, i.e. $f$ is rd-continuous on $\mathbb{T}$ in the sense above; and
- **(hΔ)** $f$ has a nonnegative delta derivative on $\mathbb{T}$ in the sense above.

Then $f$ is monotone (nondecreasing) on $\mathbb{T}$. That is, for all $a,b\in\mathbb{T}$,
$$
a\le b \implies f(a)\le f(b).
$$
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

I checked each component and found no mismatch:

- **Objects:** Both concern a time scale $\mathbb{T}$ (nonempty, closed in $\mathbb{R}$) and a function $f$ with rd-continuity and nonnegative delta derivative.
- **Rd-continuity:** Continuity at right-dense points and existence of left limits at left-dense points matches the standard definition.
- **Delta derivative:** The $\varepsilon$–$\delta$ condition matches the standard one, with $s$ ranging over $\mathbb{T}$ near $t$ and $t \in \kappa(\mathbb{T})$.
- **Domain of nonnegativity:** The Lean set $\kappa(\mathbb{T})$ (the time scale with its maximum removed) coincides with the standard $\mathbb{T}^\kappa$, because the only point removed from $\mathbb{T}$ in $\mathbb{T}^\kappa = \mathbb{T}\setminus(\rho(b),b]$ is the maximum $b$.
- **Conclusion:** "Nondecreasing on $\mathbb{T}$" is the same as $a \le b \implies f(a) \le f(b)$ for $a, b \in \mathbb{T}$.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | failed to synthesize instance of type class | 4 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
open Set Filter Topology
open scoped Topology

namespace TimeScaleIntegration

structure HilgerTimeScale where
  carrier : Set ℝ
  isClosed_carrier : IsClosed carrier
  nonempty_carrier : carrier.Nonempty

noncomputable def TSForwardJump (T : HilgerTimeScale) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T.carrier, t < s then
    sInf {s ∈ T.carrier | t < s}
  else t

def TSKappa (T : HilgerTimeScale) : Set ℝ :=
  {t | t ∈ T.carrier ∧ ¬ ∀ s ∈ T.carrier, s ≤ t}

def TSRightDense (T : HilgerTimeScale) (t : ℝ) : Prop :=
  t ∈ T.carrier ∧ ∀ ε > 0, ∃ s ∈ T.carrier, t < s ∧ s < t + ε

def TSLeftDense (T : HilgerTimeScale) (t : ℝ) : Prop :=
  t ∈ T.carrier ∧ ∀ ε > 0, ∃ s ∈ T.carrier, t - ε < s ∧ s < t

def TSRdContinuous (T : HilgerTimeScale) (f : ℝ → ℝ) : Prop :=
  (∀ t ∈ T.carrier, TSRightDense T t → ContinuousWithinAt f T.carrier t) ∧
  (∀ t ∈ T.carrier, TSLeftDense T t →
    ∃ L : ℝ, Tendsto f (𝓝[<] t ⊓ Filter.principal T.carrier) (𝓝 L))

def TSC_rd (T : HilgerTimeScale) : Set (ℝ → ℝ) :=
  {f | TSRdContinuous T f}

def TSIsDeltaDerivative (T : HilgerTimeScale) (f : ℝ → ℝ) (t y : ℝ) : Prop :=
  t ∈ TSKappa T ∧
    ∀ ε > 0, ∃ δ > 0, ∀ s ∈ T.carrier, |s - t| < δ →
      |(f (TSForwardJump T t) - f s) - y * (TSForwardJump T t - s)| ≤
        ε * |TSForwardJump T t - s|

def TSHasNonnegativeDeltaDerivative (T : HilgerTimeScale) (f : ℝ → ℝ) : Prop :=
  ∃ g : ℝ → ℝ,
    (∀ t ∈ TSKappa T, TSIsDeltaDerivative T f t (g t)) ∧
    (∀ t ∈ TSKappa T, 0 ≤ g t)

theorem rdContinuous_monotone_of_deltaDerivative_nonneg
    (T : HilgerTimeScale) (f : ℝ → ℝ)
    (hf : f ∈ TSC_rd T)
    (hΔ : TSHasNonnegativeDeltaDerivative T f) :
    MonotoneOn f T.carrier := by
  sorry

end TimeScaleIntegration
```

Compiler feedback sent back to the model:

```
error at line 12, col 2:
failed to synthesize instance of type class
  Decidable (∃ s ∈ T.carrier, t < s)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

- leansearch `time scale rd-continuous delta derivative nondecreasing` → `HasDerivAt.nonneg_of_monotone`, `ConvexOn.monotoneOn_deriv`, `ConvexOn.monotoneOn_rightDeriv`, `monotone_of_deriv_nonneg`, `StieltjesFunction.const`, `monotone_of_hasDerivAt_nonneg`, `antitone_of_deriv_nonpos`, `MeasureTheory.integrableOn_Ioi_deriv_of_nonneg`

- loogle `"rd-continuous"` → (no hits)

- loogle `"TimeScale"` → (no hits)

- leansearch `time scale sigma forward jump delta derivative Hilger` → `fwdDiff_aux.coe_fwdDiffₗ`, `fwdDiff_aux.fwdDiffₗ_apply`, `fwdDiff`, `fwdDiff_aux.fwdDiffₗ`, `fwdDiff_aux.shiftₗ`, `fwdDiff_const_smul`, `hasDerivAt_iff_tendsto_slope`, `deriv` (dropped 1)

</details>

<details>
<summary>attempt 2</summary>

```lean
open Set Filter Topology
open scoped Topology
open Classical

namespace TimeScaleIntegration

structure HilgerTimeScale where
  carrier : Set ℝ
  isClosed_carrier : IsClosed carrier
  nonempty_carrier : carrier.Nonempty

noncomputable def TSForwardJump (T : HilgerTimeScale) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T.carrier, t < s then
    sInf {s ∈ T.carrier | t < s}
  else t

def TSKappa (T : HilgerTimeScale) : Set ℝ :=
  {t | t ∈ T.carrier ∧ ¬ ∀ s ∈ T.carrier, s ≤ t}

def TSRightDense (T : HilgerTimeScale) (t : ℝ) : Prop :=
  t ∈ T.carrier ∧ ∀ ε > 0, ∃ s ∈ T.carrier, t < s ∧ s < t + ε

def TSLeftDense (T : HilgerTimeScale) (t : ℝ) : Prop :=
  t ∈ T.carrier ∧ ∀ ε > 0, ∃ s ∈ T.carrier, t - ε < s ∧ s < t

def TSRdContinuous (T : HilgerTimeScale) (f : ℝ → ℝ) : Prop :=
  (∀ t ∈ T.carrier, TSRightDense T t → ContinuousWithinAt f T.carrier t) ∧
  (∀ t ∈ T.carrier, TSLeftDense T t →
    ∃ L : ℝ, Tendsto f (𝓝[<] t ⊓ Filter.principal T.carrier) (𝓝 L))

def TSC_rd (T : HilgerTimeScale) : Set (ℝ → ℝ) :=
  {f | TSRdContinuous T f}

def TSIsDeltaDerivative (T : HilgerTimeScale) (f : ℝ → ℝ) (t y : ℝ) : Prop :=
  t ∈ TSKappa T ∧
    ∀ ε > 0, ∃ δ > 0, ∀ s ∈ T.carrier, |s - t| < δ →
      |(f (TSForwardJump T t) - f s) - y * (TSForwardJump T t - s)| ≤
        ε * |TSForwardJump T t - s|

def TSHasNonnegativeDeltaDerivative (T : HilgerTimeScale) (f : ℝ → ℝ) : Prop :=
  ∃ g : ℝ → ℝ,
    (∀ t ∈ TSKappa T, TSIsDeltaDerivative T f t (g t)) ∧
    (∀ t ∈ TSKappa T, 0 ≤ g t)

theorem rdContinuous_monotone_of_deltaDerivative_nonneg
    (T : HilgerTimeScale) (f : ℝ → ℝ)
    (hf : f ∈ TSC_rd T)
    (hΔ : TSHasNonnegativeDeltaDerivative T f) :
    MonotoneOn f T.carrier := by
  sorry

end TimeScaleIntegration
```

Compiler feedback sent back to the model:

```
warning at line 13, col 5:
Variable name `h` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 45, col 8:
declaration uses `sorry`
```

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- If `f ∈ C_rd` and its delta derivative is nonnegative on `T^κ`, then `f` is
nondecreasing on the time scale. -/
theorem monotone_of_rdContinuous_deltaDerivative_nonneg
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf : IsRdContinuous T f)
    (hdiff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hdiff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  sorry

end TimeScale
```

CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Translation:**

Let $\mathbb{T}$ be a time scale (a nonempty closed subset of $\mathbb{R}$), with $\mathbb{T}^\kappa$ denoting its $\kappa$-modification (the set $\mathbb{T}$ with its right-scattered maximum point removed, if one exists). Let $f : \mathbb{T} \to \mathbb{R}$ satisfy:

1. **(Rd-continuity)** $f$ is rd-continuous on $\mathbb{T}$.
2. **(Delta differentiability)** $f$ is delta differentiable at every point of $\mathbb{T}^\kappa$.
3. **(Nonnegative delta derivative)** For every $t \in \mathbb{T}^\kappa$, the delta derivative satisfies $f^\Delta(t) \ge 0$.

Then $f$ is nondecreasing on $\mathbb{T}$: for all $r, s \in \mathbb{T}$ with $r \le s$, we have $f(r) \le f(s)$.

**Notes on the translation:**

- `T.carrier` is the underlying set of the time scale, and `(r : ℝ) ≤ (s : ℝ)` is the usual order on $\mathbb{R}$ applied to the coerced points.
- `IsRdContinuous T f`, `IsDeltaDifferentiableOnKappa T f`, `kappa T`, and `deltaDerivative T f t _` are not defined in the snippet. I have read them in the standard way (rd-continuity, delta differentiability on $\mathbb{T}^\kappa$, the $\kappa$-modification, and the delta derivative $f^\Delta$). If the library defines them differently, the wording should be adjusted.
- The hypothesis `hdiff` is a proof that $f$ is delta differentiable at $t$ for each $t \in \mathbb{T}^\kappa$. It is needed only to make `deltaDerivative` well defined, so it is not an additional mathematical assumption beyond item 2.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": true, "issue": "none"}
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- If `f ∈ C_rd` and its delta derivative is nonnegative on `T^κ`, then `f` is
nondecreasing on the time scale. -/
theorem monotone_of_rdContinuous_deltaDerivative_nonneg
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf : IsRdContinuous T f)
    (hdiff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hdiff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -410, col 8:
declaration uses `sorry`

warning at line -325, col 8:
declaration uses `sorry`

warning at line -302, col 8:
declaration uses `sorry`

warning at line -279, col 8:
declaration uses `sorry`

warning at line -150, col 8:
declaration uses `sorry`

warning at line -111, col 8:
declaration uses `sorry`

warning at line -95, col 8:
declaration uses `sorry`

warning at line -67, col 8:
declaration uses `sorry`

warning at line -18, col 8:
declaration uses `sorry`

warning at line -8, col 8:
declaration uses `sorry`

warning at line 5, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **Semantic-Type** |
| outcome as logged | Partial Structural | semantic_type |
| status / stop reason | success / success | success / success |
| attempts | skeleton 2, goals 2 (0 solved) | 3 |
| cost | $0.18076 | $0.09809 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✘ |
| uses sorry | ✘ |
| axioms | — |
| errors (distinct) | Unknown constant `nondecreasing_of_nonneg_delta_derivative` |

```lean
namespace TimeScale

lemma continuousAt_of_isLeftScatteredMax (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (h : IsLeftScatteredMax T t) :
    ContinuousAt f t := by
  classical
  have hnonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra hne
    have hrho_eq : T.rho t = t := by
      unfold rho
      simp [hne]
    have hrho_real : (T.rho t : ℝ) = (t : ℝ) := by
      rw [hrho_eq]
    linarith [h.2]
  have hrho : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    unfold rho
    simp [hnonempty]
  have hU : {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} = {t} := by
    ext s
    constructor
    · intro hs
      have hs_gt : (s : ℝ) > (T.rho t : ℝ) := by
        simpa using hs
      have hs_le : (s : ℝ) ≤ (t : ℝ) := h.1 s
      by_cases hs_eq : s = t
      · simpa using hs_eq
      · exfalso
        have hs_ne : (s : ℝ) ≠ (t : ℝ) := fun h_eq => hs_eq (Subtype.ext h_eq)
        have hs_lt : (s : ℝ) < (t : ℝ) := lt_of_le_of_ne hs_le hs_ne
        have hmem : (s : ℝ) ∈ T.carrier ∩ Set.Iio (t : ℝ) := ⟨s.2, hs_lt⟩
        have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
          ⟨(t : ℝ), by rintro x ⟨_, hx⟩; exact le_of_lt hx⟩
        have hle : (s : ℝ) ≤ sSup (T.carrier ∩ Set.Iio (t : ℝ)) :=
          le_csSup hbdd hmem
        have hle' : (s : ℝ) ≤ (T.rho t : ℝ) := by
          rw [hrho]
          exact hle
        exact (not_le_of_gt hs_gt) hle'
    · intro hs
      rw [Set.mem_singleton_iff] at hs
      rw [hs]
      simpa using h.2
  have hOpen : IsOpen {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} := by
    have : {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} =
        (fun s : T.carrier => (s : ℝ)) ⁻¹' Set.Ioi (T.rho t : ℝ) := rfl
    rw [this]
    exact continuous_subtype_val.isOpen_preimage (Set.Ioi (T.rho t : ℝ)) isOpen_Ioi
  have hOpen' : IsOpen ({t} : Set T.carrier) := by
    rw [← hU]
    exact hOpen
  have hnhds : nhds t = pure t := (isOpen_singleton_iff_nhds_eq_pure t).mp hOpen'
  change Filter.Tendsto f (nhds t) (nhds (f t))
  rw [hnhds]
  exact tendsto_pure_nhds f t

theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  classical
  have hcont : Continuous f := by
    rw [continuous_iff_continuousAt]
    intro t
    by_cases ht : t ∈ kappa T
    · exact (delta_differentiable_properties T f t ht).1 (hf_diff t ht)
    · have hmax : IsLeftScatteredMax T t := by
        by_contra h
        exact ht (by simpa [kappa] using h)
      exact continuousAt_of_isLeftScatteredMax T f t hmax
  have hf_pred : IsPredifferentiableWithRegionOfDifferentiation T f (kappa T) := by
    refine ⟨hcont, ?_, ?_, ?_, ?_⟩
    · intro x hx
      exact hx
    · have hdiff : kappa T \ kappa T = ∅ := by
        ext x
        simp
      rw [hdiff]
      simp
    · intro t ht
      have ht' : False := by
        simpa using ht
      exact ht'.elim
    · exact hf_diff
  intro r s hrs
  have hderiv' : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      |deltaDerivative T f t (hf_pred.2.2.2.2 t ht)| ≤
        deltaDerivative T f t (hf_pred.2.2.2.2 t ht) := by
    intro t ht
    have hx : 0 ≤ deltaDerivative T f t (hf_pred.2.2.2.2 t ht) := by
      have hproof : hf_pred.2.2.2.2 t ht = hf_diff t ht := Subsingleton.elim _ _
      rw [hproof]
      exact hderiv t ht
    simpa [abs_of_nonneg hx]
  have hMVT :=
    mean_value_theorem_predifferentiable T f f (kappa T) hf_pred hf_pred hderiv'
  have h := hMVT r s hrs
  have h_nonneg : 0 ≤ f s - f r := le_trans (abs_nonneg _) h
  linarith

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | No goals to be solved; failed to synthesize instance of type class; linarith failed to find a contradiction; Application type mismatch: The argument | 4 |
| 2 | ✘ | ✘ | ✘ | linarith failed to find a contradiction | 0 |
| 3 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
lemma continuousAt_of_isLeftScatteredMax (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (h : IsLeftScatteredMax T t) :
    ContinuousAt f t := by
  have hnonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra hne
    have hrho_eq : T.rho t = t := by
      unfold rho
      simp [hne]
    have : (T.rho t : ℝ) = (t : ℝ) := by rw [hrho_eq]
    linarith [h.2]
  have hrho : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    unfold rho
    simp [hnonempty]
  have hU : {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} = {t} := by
    ext s
    constructor
    · intro hs
      have hs_le : (s : ℝ) ≤ (t : ℝ) := h.1 s
      by_contra hne
      have hs_ne : (s : ℝ) ≠ (t : ℝ) := fun h_eq => hne (Subtype.ext h_eq)
      have hs_lt : (s : ℝ) < (t : ℝ) := lt_of_le_of_ne hs_le hs_ne
      have hmem : s ∈ T.carrier ∩ Set.Iio (t : ℝ) := ⟨s.2, hs_lt⟩
      have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
        ⟨(t : ℝ), by rintro x ⟨_, hx⟩; exact le_of_lt hx⟩
      have hle : (s : ℝ) ≤ sSup (T.carrier ∩ Set.Iio (t : ℝ)) := le_csSup hbdd hmem
      have hle' : (s : ℝ) ≤ (T.rho t : ℝ) := by rw [hrho]; exact hle
      linarith
    · intro hs
      rw [Set.mem_singleton_iff] at hs
      rw [hs]
      exact h.2
  have hOpen : IsOpen {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} := by
    have : {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} =
        (fun s : T.carrier => (s : ℝ)) ⁻¹' Set.Ioi (T.rho t : ℝ) := rfl
    rw [this]
    exact continuous_subtype_val.isOpen_preimage isOpen_Ioi
  have hOpen' : IsOpen ({t} : Set T.carrier) := by
    rw [← hU]
    exact hOpen
  have hnhds : nhds t = pure t := (isOpen_singleton_iff_nhds_eq_pure t).mp hOpen'
  change Filter.Tendsto f (nhds t) (nhds (f t))
  rw [hnhds]
  exact tendsto_pure_nhds f t

theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  have hcont : Continuous f := by
    rw [continuous_iff_continuousAt]
    intro t
    by_cases ht : t ∈ kappa T
    · exact (delta_differentiable_properties T f t ht).1 (hf_diff t ht)
    · have hmax : IsLeftScatteredMax T t := by
        by_contra h
        exact ht h
      exact continuousAt_of_isLeftScatteredMax T f t hmax
  have hf_pred : IsPredifferentiableWithRegionOfDifferentiation T f (kappa T) := by
    refine ⟨hcont, ?_, ?_, ?_, ?_⟩
    · intro x hx; exact hx
    · simp
    · simp
    · exact hf_diff
  intro r s hrs
  have hderiv' : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      |deltaDerivative T f t (hf_pred.2.2.2.2 t ht)| ≤
        deltaDerivative T f t (hf_pred.2.2.2.2 t ht) := by
    intro t ht
    have hx : 0 ≤ deltaDerivative T f t (hf_pred.2.2.2.2 t ht) := by
      have hproof : hf_pred.2.2.2.2 t ht = hf_diff t ht := Subsingleton.elim _ _
      rw [hproof]
      exact hderiv t ht
    rw [abs_of_nonneg hx]
    exact le_rfl
  have hMVT := mean_value_theorem_predifferentiable T f f (kappa T) hf_pred hf_pred hderiv'
  have h := hMVT r s hrs
  have h_nonneg : 0 ≤ f s - f r := le_trans (abs_nonneg _) h
  linarith

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 77, col 4:
No goals to be solved

error at line 22, col 18:
failed to synthesize instance of type class
  Membership (↑T.carrier) (Set ℝ)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 27, col 6:
linarith failed to find a contradiction
case mp
T : TimeScale
f : ↑T.carrier → ℝ
t : ↑T.carrier
h : T.IsLeftScatteredMax t
hnonempty : (T.carrier ∩ Set.Iio ↑t).Nonempty
hrho : ↑(T.rho t) = sSup (T.carrier ∩ Set.Iio ↑t)
s : ↑T.carrier
hs : s ∈ {s | ↑s > ↑(T.rho t)}
hs_le : ↑s ≤ ↑t
hne : ¬s ∈ {t}
hs_ne : ↑s ≠ ↑t
hs_lt : ↑s < ↑t
hmem : sorry
hbdd : BddAbove (T.carrier ∩ Set.Iio ↑t)
hle : ↑s ≤ sSup (T.carrier ∩ Set.Iio ↑t)
hle' : ↑s ≤ ↑(T.rho t)
⊢ False
failed

error at line 36, col 49:
Application type mismatch: The argument
  isOpen_Ioi
has type
  IsOpen (Set.Ioi ?m.200)
of sort `Prop` but is expected to have type
  Set ?m.192
of sort `Type ?u.115` in the application
  continuous_subtype_val.isOpen_preimage isOpen_Ioi
```

- loogle `nhds_eq_pure` → (no hits) · error: unknown identifier 'nhds_eq_pure'

- leansearch `if a singleton is open then the neighborhood filter is pure` → `isOpen_singleton_iff_nhds_eq_pure`, `nhdsWithin_singleton`, `pure_le_nhds`, `IsOpen.nhdsSet_eq`, `pure_le_nhdsWithin`, `Filter.le_pure_iff`, `isOpen_singleton_iff_punctured_nhds`, `not_isOpen_singleton`

- loogle `ContinuousAt _ _ ∧ pure` → (no hits) · error: Application type mismatch: The argument
  pure
has type
  ?m.9 → ?m.7 ?m.9
but is expected to have type
  Prop
in the application
  ContinuousAt ?m.5 ?m.6 ∧ pure

- leansearch `continuous at a point if the neighborhood filter is pure` → `continuousAt_def`, `ContinuousAt`, `ContinuousOn.continuousAt`, `continuousWithinAt_iff_continuousAt`, `tendsto_pure_nhds`, `ContinuousWithinAt.continuousAt`, `continuous_nhdsAdjoint_dom`, `ContinuousAt.tendsto`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

lemma continuousAt_of_isLeftScatteredMax (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (h : IsLeftScatteredMax T t) :
    ContinuousAt f t := by
  have hnonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra hne
    have hrho_eq : T.rho t = t := by
      unfold rho
      simp [hne]
    have : (T.rho t : ℝ) = (t : ℝ) := by rw [hrho_eq]
    linarith [h.2]
  have hrho : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    unfold rho
    simp [hnonempty]
  have hU : {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} = {t} := by
    ext s
    constructor
    · intro hs
      have hs_le : (s : ℝ) ≤ (t : ℝ) := h.1 s
      by_contra hne
      have hs_ne : (s : ℝ) ≠ (t : ℝ) := fun h_eq => hne (Subtype.ext h_eq)
      have hs_lt : (s : ℝ) < (t : ℝ) := lt_of_le_of_ne hs_le hs_ne
      have hmem : (s : ℝ) ∈ T.carrier ∩ Set.Iio (t : ℝ) := ⟨s.2, hs_lt⟩
      have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
        ⟨(t : ℝ), by rintro x ⟨_, hx⟩; exact le_of_lt hx⟩
      have hle : (s : ℝ) ≤ sSup (T.carrier ∩ Set.Iio (t : ℝ)) := le_csSup hbdd hmem
      have hle' : (s : ℝ) ≤ (T.rho t : ℝ) := by rw [hrho]; exact hle
      linarith
    · intro hs
      rw [Set.mem_singleton_iff] at hs
      rw [hs]
      exact h.2
  have hOpen : IsOpen {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} := by
    have : {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} =
        (fun s : T.carrier => (s : ℝ)) ⁻¹' Set.Ioi (T.rho t : ℝ) := rfl
    rw [this]
    exact continuous_subtype_val.isOpen_preimage (Set.Ioi (T.rho t : ℝ)) isOpen_Ioi
  have hOpen' : IsOpen ({t} : Set T.carrier) := by
    rw [← hU]
    exact hOpen
  have hnhds : nhds t = pure t := (isOpen_singleton_iff_nhds_eq_pure t).mp hOpen'
  change Filter.Tendsto f (nhds t) (nhds (f t))
  rw [hnhds]
  exact tendsto_pure_nhds f t

theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  have hcont : Continuous f := by
    rw [continuous_iff_continuousAt]
    intro t
    by_cases ht : t ∈ kappa T
    · exact (delta_differentiable_properties T f t ht).1 (hf_diff t ht)
    · have hmax : IsLeftScatteredMax T t := by
        by_contra h
        exact ht h
      exact continuousAt_of_isLeftScatteredMax T f t hmax
  have hf_pred : IsPredifferentiableWithRegionOfDifferentiation T f (kappa T) := by
    refine ⟨hcont, ?_, ?_, ?_, ?_⟩
    · intro x hx; exact hx
    · simp
    · simp
    · exact hf_diff
  intro r s hrs
  have hderiv' : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      |deltaDerivative T f t (hf_pred.2.2.2.2 t ht)| ≤
        deltaDerivative T f t (hf_pred.2.2.2.2 t ht) := by
    intro t ht
    have hx : 0 ≤ deltaDerivative T f t (hf_pred.2.2.2.2 t ht) := by
      have hproof : hf_pred.2.2.2.2 t ht = hf_diff t ht := Subsingleton.elim _ _
      rw [hproof]
      exact hderiv t ht
    simpa [abs_of_nonneg hx]
  have hMVT := mean_value_theorem_predifferentiable T f f (kappa T) hf_pred hf_pred hderiv'
  have h := hMVT r s hrs
  have h_nonneg : 0 ≤ f s - f r := le_trans (abs_nonneg _) h
  linarith

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 29, col 6:
linarith failed to find a contradiction
case mp
T : TimeScale
f : ↑T.carrier → ℝ
t : ↑T.carrier
h : T.IsLeftScatteredMax t
hnonempty : (T.carrier ∩ Set.Iio ↑t).Nonempty
hrho : ↑(T.rho t) = sSup (T.carrier ∩ Set.Iio ↑t)
s : ↑T.carrier
hs : s ∈ {s | ↑s > ↑(T.rho t)}
hs_le : ↑s ≤ ↑t
hne : ¬s ∈ {t}
hs_ne : ↑s ≠ ↑t
hs_lt : ↑s < ↑t
hmem : ↑s ∈ T.carrier ∩ Set.Iio ↑t
hbdd : BddAbove (T.carrier ∩ Set.Iio ↑t)
hle : ↑s ≤ sSup (T.carrier ∩ Set.Iio ↑t)
hle' : ↑s ≤ ↑(T.rho t)
⊢ False
failed
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

lemma continuousAt_of_isLeftScatteredMax (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (h : IsLeftScatteredMax T t) :
    ContinuousAt f t := by
  classical
  have hnonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra hne
    have hrho_eq : T.rho t = t := by
      unfold rho
      simp [hne]
    have hrho_real : (T.rho t : ℝ) = (t : ℝ) := by
      rw [hrho_eq]
    linarith [h.2]
  have hrho : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    unfold rho
    simp [hnonempty]
  have hU : {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} = {t} := by
    ext s
    constructor
    · intro hs
      have hs_gt : (s : ℝ) > (T.rho t : ℝ) := by
        simpa using hs
      have hs_le : (s : ℝ) ≤ (t : ℝ) := h.1 s
      by_cases hs_eq : s = t
      · simpa using hs_eq
      · exfalso
        have hs_ne : (s : ℝ) ≠ (t : ℝ) := fun h_eq => hs_eq (Subtype.ext h_eq)
        have hs_lt : (s : ℝ) < (t : ℝ) := lt_of_le_of_ne hs_le hs_ne
        have hmem : (s : ℝ) ∈ T.carrier ∩ Set.Iio (t : ℝ) := ⟨s.2, hs_lt⟩
        have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
          ⟨(t : ℝ), by rintro x ⟨_, hx⟩; exact le_of_lt hx⟩
        have hle : (s : ℝ) ≤ sSup (T.carrier ∩ Set.Iio (t : ℝ)) :=
          le_csSup hbdd hmem
        have hle' : (s : ℝ) ≤ (T.rho t : ℝ) := by
          rw [hrho]
          exact hle
        exact (not_le_of_gt hs_gt) hle'
    · intro hs
      rw [Set.mem_singleton_iff] at hs
      rw [hs]
      simpa using h.2
  have hOpen : IsOpen {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} := by
    have : {s : T.carrier | (s : ℝ) > (T.rho t : ℝ)} =
        (fun s : T.carrier => (s : ℝ)) ⁻¹' Set.Ioi (T.rho t : ℝ) := rfl
    rw [this]
    exact continuous_subtype_val.isOpen_preimage (Set.Ioi (T.rho t : ℝ)) isOpen_Ioi
  have hOpen' : IsOpen ({t} : Set T.carrier) := by
    rw [← hU]
    exact hOpen
  have hnhds : nhds t = pure t := (isOpen_singleton_iff_nhds_eq_pure t).mp hOpen'
  change Filter.Tendsto f (nhds t) (nhds (f t))
  rw [hnhds]
  exact tendsto_pure_nhds f t

theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  classical
  have hcont : Continuous f := by
    rw [continuous_iff_continuousAt]
    intro t
    by_cases ht : t ∈ kappa T
    · exact (delta_differentiable_properties T f t ht).1 (hf_diff t ht)
    · have hmax : IsLeftScatteredMax T t := by
        by_contra h
        exact ht (by simpa [kappa] using h)
      exact continuousAt_of_isLeftScatteredMax T f t hmax
  have hf_pred : IsPredifferentiableWithRegionOfDifferentiation T f (kappa T) := by
    refine ⟨hcont, ?_, ?_, ?_, ?_⟩
    · intro x hx
      exact hx
    · have hdiff : kappa T \ kappa T = ∅ := by
        ext x
        simp
      rw [hdiff]
      simp
    · intro t ht
      have ht' : False := by
        simpa using ht
      exact ht'.elim
    · exact hf_diff
  intro r s hrs
  have hderiv' : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      |deltaDerivative T f t (hf_pred.2.2.2.2 t ht)| ≤
        deltaDerivative T f t (hf_pred.2.2.2.2 t ht) := by
    intro t ht
    have hx : 0 ≤ deltaDerivative T f t (hf_pred.2.2.2.2 t ht) := by
      have hproof : hf_pred.2.2.2.2 t ht = hf_diff t ht := Subsingleton.elim _ _
      rw [hproof]
      exact hderiv t ht
    simpa [abs_of_nonneg hx]
  have hMVT :=
    mean_value_theorem_predifferentiable T f f (kappa T) hf_pred hf_pred hderiv'
  have h := hMVT r s hrs
  have h_nonneg : 0 ≤ f s - f r := le_trans (abs_nonneg _) h
  linarith

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -412, col 8:
declaration uses `sorry`

warning at line -327, col 8:
declaration uses `sorry`

warning at line -304, col 8:
declaration uses `sorry`

warning at line -281, col 8:
declaration uses `sorry`

warning at line -152, col 8:
declaration uses `sorry`

warning at line -113, col 8:
declaration uses `sorry`

warning at line -97, col 8:
declaration uses `sorry`

warning at line -69, col 8:
declaration uses `sorry`

warning at line -20, col 8:
declaration uses `sorry`

warning at line -10, col 8:
declaration uses `sorry`

warning at line 84, col 8:
Try `simp at ht` instead of `simpa using ht`

Note: This linter can be disabled with `set_option linter.unnecessarySimpa false`

warning at line 96, col 4:
try 'simp' instead of 'simpa'

Note: This linter can be disabled with `set_option linter.unnecessarySimpa false`

warning at line 3, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.continuousAt_of_isLeftScatteredMax`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 58, col 5:
Variable name `hf_rd` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 56, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.nondecreasing_of_nonneg_delta_derivative`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>
