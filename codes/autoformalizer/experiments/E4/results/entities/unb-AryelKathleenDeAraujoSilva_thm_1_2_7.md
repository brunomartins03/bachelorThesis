# unb-AryelKathleenDeAraujoSilva_thm_1_2_7

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_1_2_7.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 3 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
Assume $f, g: \mathbb{T} \rightarrow \mathbb{R}$ are $\Delta$-differentiable at $t \in \mathbb{T}^{\kappa}$. Then:

\begin{itemize}
  \item[(i)] The sum $f+g: \mathbb{T} \rightarrow \mathbb{R}$ is $\Delta$-differentiable at $t$ with
$$
(f+g)^{\Delta}(t)=f^{\Delta}(t)+g^{\Delta}(t) .
$$
  \item[(ii)] For any constant $\alpha, \alpha f: \mathbb{T} \rightarrow \mathbb{R}$ is $\Delta$-differentiable at $t$ with
$$
(\alpha f)^{\Delta}(t)=\alpha f^{\Delta}(t) .
$$
  \item[(iii)] The product $f g: \mathbb{T} \rightarrow \mathbb{R}$ is $\Delta$-differentiable at $t$ with
$$
(f g)^{\Delta}(t)=f^{\Delta}(t) g(t)+f(\sigma(t)) g^{\Delta}(t)=f(t) g^{\Delta}(t)+f^{\Delta}(t) g(\sigma(t)) .
$$
  \item[(iv)] If $f(t) f(\sigma(t)) \neq 0$, then $\frac{1}{f}$ is $\Delta$-differentiable at $t$ with
$$
\left(\frac{1}{f}\right)^{\Delta}(t)=-\frac{f^{\Delta}(t)}{f(t) f(\sigma(t))} .
$$
\end{itemize}

\begin{itemize}
  \item[(v)] If $g(t) g(\sigma(t)) \neq 0$, then $\frac{f}{g}$ is $\Delta$-differentiable at $t$ with
$$
\left(\frac{f}{g}\right)^{\Delta}(t)=\frac{f^{\Delta}(t) g(t)-f(t) g^{\Delta}(t)}{g(t) g(\sigma(t))} .
$$
\end{itemize}
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (none) | **✘** | $0.00392 |
| [no_context](#no_context) | ✔ (✔) | 1 | ✘ | ✔ (other) | **✘** | $0.01175 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✘ (missing hypothesis) | **✘** | $0.00372 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

theorem delta_differentiable_operations (T : TimeScale) (f g : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) (Lf Lg : ℝ)
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t)))) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✔</summary>

```lean
open Classical

noncomputable section

/-- A left-scattered maximum of a subset of `ℝ`: a maximum element with an
immediate predecessor in the set. -/
def IsLeftScatteredMax (T : Set ℝ) (m : ℝ) : Prop :=
  m ∈ T ∧
    (∀ y ∈ T, y ≤ m) ∧
    ∃ x ∈ T, x < m ∧ ∀ y ∈ T, y < m → y ≤ x

/-- The set `T^κ`, obtained from `T` by removing its left-scattered maximum,
if one exists. -/
def kappa (T : Set ℝ) : Set ℝ :=
  {t | t ∈ T ∧ ¬ IsLeftScatteredMax T t}

/-- The forward jump operator on a subset of `ℝ`. -/
def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s : ℝ | s ∈ T ∧ t < s} else t

/-- `f` has delta-derivative `d` at `t` with respect to the time scale `T`. -/
def HasDeltaDerivative (T : Set ℝ) (f : ℝ → ℝ) (t d : ℝ) : Prop :=
  ∀ ε > 0, ∃ δ > 0, ∀ s ∈ T, |s - t| < δ →
    |(f (sigma T t) - f s) - d * (sigma T t - s)| ≤ ε * |sigma T t - s|

/-- Differentiability rules for the delta (Hilger) derivative. -/
theorem delta_derivative_sum_scalar_product_inverse_quotient
    (T : Set ℝ) (hTne : T.Nonempty) (hTclosed : IsClosed T)
    (t : ℝ) (f g : ℝ → ℝ) (a b : ℝ)
    (ht : t ∈ kappa T)
    (hf : HasDeltaDerivative T f t a)
    (hg : HasDeltaDerivative T g t b) :
    HasDeltaDerivative T (fun x => f x + g x) t (a + b) ∧
    (∀ α : ℝ, HasDeltaDerivative T (fun x => α * f x) t (α * a)) ∧
    HasDeltaDerivative T (fun x => f x * g x) t
      (a * g t + f (sigma T t) * b) ∧
    HasDeltaDerivative T (fun x => f x * g x) t
      (f t * b + a * g (sigma T t)) ∧
    (f t * f (sigma T t) ≠ 0 →
      HasDeltaDerivative T (fun x => (f x)⁻¹) t
        (-(a / (f t * f (sigma T t))))) ∧
    (g t * g (sigma T t) ≠ 0 →
      HasDeltaDerivative T (fun x => f x / g x) t
        ((a * g t - f t * b) / (g t * g (sigma T t)))) := by
  sorry
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✘</summary>

```lean
namespace TimeScale

theorem delta_differentiable_arithmetic
    (T : TimeScale) (f g : T.carrier → ℝ) (t : T.carrier)
    (hf : IsDeltaDifferentiableAtSome T f t)
    (hg : IsDeltaDifferentiableAtSome T g t) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t
      (deltaDerivative T f t hf + deltaDerivative T g t hg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t
      (α * deltaDerivative T f t hf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (deltaDerivative T f t hf * g t +
        f (T.sigma t) * deltaDerivative T g t hg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * deltaDerivative T g t hg +
        deltaDerivative T f t hf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => 1 / f s) t
        (-(deltaDerivative T f t hf) / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((deltaDerivative T f t hf * g t -
            f t * deltaDerivative T g t hg) /
          (g t * g (T.sigma t)))) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

theorem delta_differentiable_operations (T : TimeScale) (f g : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) (Lf Lg : ℝ)
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t)))) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, with carrier set (the underlying subset of $\mathbb{R}$) also written $\mathbb{T}$. Let $\sigma:\mathbb{T}\to\mathbb{T}$ be its forward jump operator, and let $\mathbb{T}^\kappa$ denote its κ-modified set (the set of points that are not a maximal element of $\mathbb{T}$, as in the library's definition of `kappa T`).

Let $f, g : \mathbb{T}\to\mathbb{R}$ be functions, let $t\in\mathbb{T}^\kappa$, and let $L_f, L_g\in\mathbb{R}$. Assume:

- $f$ is delta-differentiable at $t$ with delta derivative $L_f$, i.e. $f^\Delta(t)$ exists and equals $L_f$;
- $g$ is delta-differentiable at $t$ with delta derivative $L_g$.

Then the following hold:

1. **Sum rule:** $f+g$ is delta-differentiable at $t$ with delta derivative $L_f + L_g$.

2. **Constant multiple rule:** for every $\alpha\in\mathbb{R}$, $\alpha f$ is delta-differentiable at $t$ with delta derivative $\alpha L_f$.

3. **Product rule (first form):** $fg$ is delta-differentiable at $t$ with delta derivative
$$L_f\, g(t) + f(\sigma(t))\, L_g.$$

4. **Product rule (second form):** $fg$ is delta-differentiable at $t$ with delta derivative
$$f(t)\, L_g + L_f\, g(\sigma(t)).$$

5. **Reciprocal rule:** if $f(t)\,f(\sigma(t)) \neq 0$, then $s\mapsto 1/f(s)$ is delta-differentiable at $t$ with delta derivative
$$\frac{-L_f}{f(t)\, f(\sigma(t))}.$$

6. **Quotient rule:** if $g(t)\,g(\sigma(t)) \neq 0$, then $f/g$ is delta-differentiable at $t$ with delta derivative
$$\frac{L_f\, g(t) - f(t)\, L_g}{g(t)\, g(\sigma(t))}.$$

All six conclusions are asserted together as a single conjunction. The hypotheses are exactly $t\in\mathbb{T}^\kappa$ and the delta-differentiability of $f$ and $g$ at $t$ with the stated derivatives $L_f$ and $L_g$. The nonvanishing conditions appear only as antecedents of the reciprocal and quotient conclusions (items 5 and 6).
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements have the same hypotheses: $f$ and $g$ are $\Delta$-differentiable at $t\in\mathbb{T}^\kappa$. The six conclusions match item by item. The two product-rule forms, the reciprocal rule, and the quotient rule give identical formulas. The nonvanishing conditions appear as antecedents in both. Statement B packages the conclusions as a conjunction, which is a presentational difference rather than a mathematical one.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
open Classical

noncomputable section

/-- A left-scattered maximum of a subset of `ℝ`: a maximum element with an
immediate predecessor in the set. -/
def IsLeftScatteredMax (T : Set ℝ) (m : ℝ) : Prop :=
  m ∈ T ∧
    (∀ y ∈ T, y ≤ m) ∧
    ∃ x ∈ T, x < m ∧ ∀ y ∈ T, y < m → y ≤ x

/-- The set `T^κ`, obtained from `T` by removing its left-scattered maximum,
if one exists. -/
def kappa (T : Set ℝ) : Set ℝ :=
  {t | t ∈ T ∧ ¬ IsLeftScatteredMax T t}

/-- The forward jump operator on a subset of `ℝ`. -/
def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s : ℝ | s ∈ T ∧ t < s} else t

/-- `f` has delta-derivative `d` at `t` with respect to the time scale `T`. -/
def HasDeltaDerivative (T : Set ℝ) (f : ℝ → ℝ) (t d : ℝ) : Prop :=
  ∀ ε > 0, ∃ δ > 0, ∀ s ∈ T, |s - t| < δ →
    |(f (sigma T t) - f s) - d * (sigma T t - s)| ≤ ε * |sigma T t - s|

/-- Differentiability rules for the delta (Hilger) derivative. -/
theorem delta_derivative_sum_scalar_product_inverse_quotient
    (T : Set ℝ) (hTne : T.Nonempty) (hTclosed : IsClosed T)
    (t : ℝ) (f g : ℝ → ℝ) (a b : ℝ)
    (ht : t ∈ kappa T)
    (hf : HasDeltaDerivative T f t a)
    (hg : HasDeltaDerivative T g t b) :
    HasDeltaDerivative T (fun x => f x + g x) t (a + b) ∧
    (∀ α : ℝ, HasDeltaDerivative T (fun x => α * f x) t (α * a)) ∧
    HasDeltaDerivative T (fun x => f x * g x) t
      (a * g t + f (sigma T t) * b) ∧
    HasDeltaDerivative T (fun x => f x * g x) t
      (f t * b + a * g (sigma T t)) ∧
    (f t * f (sigma T t) ≠ 0 →
      HasDeltaDerivative T (fun x => (f x)⁻¹) t
        (-(a / (f t * f (sigma T t))))) ∧
    (g t * g (sigma T t) ≠ 0 →
      HasDeltaDerivative T (fun x => f x / g x) t
        ((a * g t - f t * b) / (g t * g (sigma T t)))) := by
  sorry
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

**Setting and definitions.** Let $\mathbb{T} \subseteq \mathbb{R}$ be a nonempty closed set (a time scale).

- **Left-scattered maximum.** A point $m \in \mathbb{T}$ is a *left-scattered maximum* of $\mathbb{T}$, written $\mathrm{IsLeftScatteredMax}(\mathbb{T}, m)$, if
  1. $m \in \mathbb{T}$,
  2. $y \le m$ for all $y \in \mathbb{T}$, and
  3. there exists $x \in \mathbb{T}$ with $x < m$ such that every $y \in \mathbb{T}$ with $y < m$ satisfies $y \le x$.

  In other words, $m$ is the maximum of $\mathbb{T}$ and is isolated from the left, with $x$ as its immediate predecessor in $\mathbb{T}$.

- **$\kappa$-set.** $\mathbb{T}^\kappa = \{t \in \mathbb{T} : t \text{ is not a left-scattered maximum of } \mathbb{T}\}$.

- **Forward jump.** For $t \in \mathbb{R}$,
$$\sigma(t) = \begin{cases} \inf\{s \in \mathbb{T} : s > t\} & \text{if } \exists\, s \in \mathbb{T} \text{ with } s > t, \\ t & \text{otherwise.} \end{cases}$$

- **Delta derivative.** For $f : \mathbb{R} \to \mathbb{R}$, $t, d \in \mathbb{R}$, we say $f$ has delta-derivative $d$ at $t$ with respect to $\mathbb{T}$, written $\mathrm{HasDeltaDerivative}(\mathbb{T}, f, t, d)$, if for every $\varepsilon > 0$ there exists $\delta > 0$ such that for all $s \in \mathbb{T}$ with $|s - t| < \delta$,
$$\bigl|\,(f(\sigma(t)) - f(s)) - d\,(\sigma(t) - s)\,\bigr| \le \varepsilon\,|\sigma(t) - s|.$$
Note that the jump $\sigma(t)$ is used at the fixed point $t$ for every $s$. When $\sigma(t) = t$ (for example, if $t$ is right-dense), this reduces to the usual condition $|f(t) - f(s) - d(t - s)| \le \varepsilon |t - s|$.

**Theorem.** Let $\mathbb{T} \subseteq \mathbb{R}$ be nonempty and closed. Let $t \in \mathbb{T}^\kappa$, let $f, g : \mathbb{R} \to \mathbb{R}$, and let $a, b \in \mathbb{R}$. Assume that $f$ has delta-derivative $a$ at $t$ and $g$ has delta-derivative $b$ at $t$, both with respect to $\mathbb{T}$. Then:

1. $f + g$ has delta-derivative $a + b$ at $t$.
2. For every $\alpha \in \mathbb{R}$, $\alpha f$ has delta-derivative $\alpha a$ at $t$.
3. $fg$ has delta-derivative $a\,g(t) + f(\sigma(t))\,b$ at $t$.
4. $fg$ has delta-derivative $f(t)\,b + a\,g(\sigma(t))$ at $t$.
5. If $f(t)\,f(\sigma(t)) \neq 0$, then $x \mapsto (f(x))^{-1}$ has delta-derivative $-\dfrac{a}{f(t)\,f(\sigma(t))}$ at $t$.
6. If $g(t)\,g(\sigma(t)) \neq 0$, then $f/g$ has delta-derivative $\dfrac{a\,g(t) - f(t)\,b}{g(t)\,g(\sigma(t))}$ at $t$.

**Notes on conventions.** The Lean statement uses the convention $x^{-1} = 0$ and $u/0 = 0$ for real numbers. This matters only in items 5 and 6, where the hypotheses $f(t)f(\sigma(t)) \neq 0$ and $g(t)g(\sigma(t)) \neq 0$ are the nonvanishing conditions that make the stated formulas the intended derivatives.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": true, "issue": "other"}

Statement B matches Statement A in objects, hypotheses, conclusions, and quantifiers. The delta-derivative condition, $|(f(\sigma(t))-f(s)) - d(\sigma(t)-s)| \le \varepsilon|\sigma(t)-s|$ for $s\in\mathbb{T}$ near $t$, is the standard Bohner–Peterson definition. The product-rule forms in items 3 and 4, the reciprocal and quotient rules in items 5 and 6, and the sum and scalar rules all agree with A. The only differences are cosmetic: B takes $f,g:\mathbb{R}\to\mathbb{R}$ rather than $\mathbb{T}\to\mathbb{R}$, which does not affect the values used, and B's $x^{-1}=0$ convention is harmless because the nonvanishing hypotheses are assumed.
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 3 |

<details>
<summary>attempt 1</summary>

```lean
open Classical

noncomputable section

/-- A left-scattered maximum of a subset of `ℝ`: a maximum element with an
immediate predecessor in the set. -/
def IsLeftScatteredMax (T : Set ℝ) (m : ℝ) : Prop :=
  m ∈ T ∧
    (∀ y ∈ T, y ≤ m) ∧
    ∃ x ∈ T, x < m ∧ ∀ y ∈ T, y < m → y ≤ x

/-- The set `T^κ`, obtained from `T` by removing its left-scattered maximum,
if one exists. -/
def kappa (T : Set ℝ) : Set ℝ :=
  {t | t ∈ T ∧ ¬ IsLeftScatteredMax T t}

/-- The forward jump operator on a subset of `ℝ`. -/
def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s : ℝ | s ∈ T ∧ t < s} else t

/-- `f` has delta-derivative `d` at `t` with respect to the time scale `T`. -/
def HasDeltaDerivative (T : Set ℝ) (f : ℝ → ℝ) (t d : ℝ) : Prop :=
  ∀ ε > 0, ∃ δ > 0, ∀ s ∈ T, |s - t| < δ →
    |(f (sigma T t) - f s) - d * (sigma T t - s)| ≤ ε * |sigma T t - s|

/-- Differentiability rules for the delta (Hilger) derivative. -/
theorem delta_derivative_sum_scalar_product_inverse_quotient
    (T : Set ℝ) (hTne : T.Nonempty) (hTclosed : IsClosed T)
    (t : ℝ) (f g : ℝ → ℝ) (a b : ℝ)
    (ht : t ∈ kappa T)
    (hf : HasDeltaDerivative T f t a)
    (hg : HasDeltaDerivative T g t b) :
    HasDeltaDerivative T (fun x => f x + g x) t (a + b) ∧
    (∀ α : ℝ, HasDeltaDerivative T (fun x => α * f x) t (α * a)) ∧
    HasDeltaDerivative T (fun x => f x * g x) t
      (a * g t + f (sigma T t) * b) ∧
    HasDeltaDerivative T (fun x => f x * g x) t
      (f t * b + a * g (sigma T t)) ∧
    (f t * f (sigma T t) ≠ 0 →
      HasDeltaDerivative T (fun x => (f x)⁻¹) t
        (-(a / (f t * f (sigma T t))))) ∧
    (g t * g (sigma T t) ≠ 0 →
      HasDeltaDerivative T (fun x => f x / g x) t
        ((a * g t - f t * b) / (g t * g (sigma T t)))) := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 19, col 5:
Variable name `h` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 27, col 8:
declaration uses `sorry`
```

- loogle `"TimeScale"` → (no hits)

- loogle `"delta derivative"` → (no hits)

- leansearch `time scale delta derivative forward jump operator` → `fwdDiff_aux.coe_fwdDiffₗ`, `fwdDiff_aux.fwdDiffₗ_apply`, `fwdDiff`, `fwdDiff_aux.shiftₗ`, `fwdDiff_aux.fwdDiffₗ`, `fwdDiff_iter_comp_add`, `fwdDiff_aux.coe_fwdDiffₗ_pow`, `fwdDiff_const_smul` (dropped 1)

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

theorem delta_differentiable_arithmetic
    (T : TimeScale) (f g : T.carrier → ℝ) (t : T.carrier)
    (hf : IsDeltaDifferentiableAtSome T f t)
    (hg : IsDeltaDifferentiableAtSome T g t) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t
      (deltaDerivative T f t hf + deltaDerivative T g t hg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t
      (α * deltaDerivative T f t hf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (deltaDerivative T f t hf * g t +
        f (T.sigma t) * deltaDerivative T g t hg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * deltaDerivative T g t hg +
        deltaDerivative T f t hf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => 1 / f s) t
        (-(deltaDerivative T f t hf) / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((deltaDerivative T f t hf * g t -
            f t * deltaDerivative T g t hg) /
          (g t * g (T.sigma t)))) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: missing hypothesis

Lean back-translated to English by Haiku:

```markdown
## Setting and notation

- $\mathbb{T}$ is a time scale, a nonempty closed subset of $\mathbb{R}$. The Lean type `T.carrier` is the underlying set of $\mathbb{T}$.
- $\sigma(t)$ is the forward jump operator, $\sigma(t) = \inf\{s \in \mathbb{T} : s > t\}$, and $f^\sigma(t) := f(\sigma(t))$.
- $f : \mathbb{T} \to \mathbb{R}$ and $g : \mathbb{T} \to \mathbb{R}$ are real-valued functions on $\mathbb{T}$, and $t \in \mathbb{T}$.
- The hypothesis $\text{hf}$ says that $f$ is delta-differentiable at $t$. The delta derivative $f^\Delta(t) = $ `deltaDerivative T f t hf` is the value of this derivative. The hypothesis $\text{hg}$ says the same for $g$, with $g^\Delta(t)$.
- $\text{IsDeltaDifferentiableAt}\ \mathbb{T}\ h\ t\ L$ means that $h : \mathbb{T} \to \mathbb{R}$ is delta-differentiable at $t$ with delta derivative equal to $L$.

I am reading the names `IsDeltaDifferentiableAt` and `deltaDerivative` from the Lean code, not from their definitions. I assume they have the standard meaning: the delta derivative is $h^\Delta(t) = \frac{h(\sigma(t)) - h(t)}{\sigma(t) - t}$ when $t$ is right-scattered, and the limit of difference quotients over $s \to t$ in $\mathbb{T}$ when $t$ is right-dense.

## Statement

**Hypotheses.** Let $\mathbb{T}$ be a time scale, let $f, g : \mathbb{T} \to \mathbb{R}$, and let $t \in \mathbb{T}$. Assume that $f$ is delta-differentiable at $t$ and that $g$ is delta-differentiable at $t$. Write $f^\Delta(t)$ and $g^\Delta(t)$ for their delta derivatives at $t$.

**Conclusion.** The following six statements hold.

1. **Sum rule.** The function $s \mapsto f(s) + g(s)$ is delta-differentiable at $t$, with
$$(f+g)^\Delta(t) = f^\Delta(t) + g^\Delta(t).$$

2. **Constant multiple rule.** For every $\alpha \in \mathbb{R}$, the function $s \mapsto \alpha f(s)$ is delta-differentiable at $t$, with
$$(\alpha f)^\Delta(t) = \alpha f^\Delta(t).$$

3. **Product rule (first form).** The function $s \mapsto f(s)g(s)$ is delta-differentiable at $t$, with
$$(fg)^\Delta(t) = f^\Delta(t)\, g(t) + f^\sigma(t)\, g^\Delta(t).$$

4. **Product rule (second form).** The function $s \mapsto f(s)g(s)$ is delta-differentiable at $t$, with
$$(fg)^\Delta(t) = f(t)\, g^\Delta(t) + f^\Delta(t)\, g^\sigma(t).$$

5. **Reciprocal rule.** If $f(t)\, f^\sigma(t) \neq 0$, then the function $s \mapsto 1/f(s)$ is delta-differentiable at $t$, with
$$\left(\frac{1}{f}\right)^\Delta(t) = \frac{-f^\Delta(t)}{f(t)\, f^\sigma(t)}.$$

6. **Quotient rule.** If $g(t)\, g^\sigma(t) \neq 0$, then the function $s \mapsto f(s)/g(s)$ is delta-differentiable at $t$, with
$$\left(\frac{f}{g}\right)^\Delta(t) = \frac{f^\Delta(t)\, g(t) - f(t)\, g^\Delta(t)}{g(t)\, g^\sigma(t)}.$$

The proof is not included, since the Lean declaration ends in `sorry`.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A assumes $t \in \mathbb{T}^\kappa$, but Statement B only assumes $t \in \mathbb{T}$. The two statements therefore have different hypotheses. The conclusions match item by item: sum, constant multiple, both product forms, reciprocal, and quotient. The difference is that B drops the condition $t \in \mathbb{T}^\kappa$, which A needs (for example, so that the difference quotients make sense at $t$). Whether B's version still holds at a maximal point depends on Lean's convention for the derivative there, which the statement does not settle.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem delta_differentiable_arithmetic
    (T : TimeScale) (f g : T.carrier → ℝ) (t : T.carrier)
    (hf : IsDeltaDifferentiableAtSome T f t)
    (hg : IsDeltaDifferentiableAtSome T g t) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t
      (deltaDerivative T f t hf + deltaDerivative T g t hg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t
      (α * deltaDerivative T f t hf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (deltaDerivative T f t hf * g t +
        f (T.sigma t) * deltaDerivative T g t hg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * deltaDerivative T g t hg +
        deltaDerivative T f t hf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => 1 / f s) t
        (-(deltaDerivative T f t hf) / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((deltaDerivative T f t hf * g t -
            f t * deltaDerivative T g t hg) /
          (g t * g (T.sigma t)))) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -104, col 8:
declaration uses `sorry`

warning at line -19, col 8:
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
| attempts | skeleton 1, goals 3 (2 solved) | 5 |
| cost | $0.22835 | $0.34558 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✘ |
| uses sorry | ✘ |
| axioms | — |
| errors (distinct) | Unknown constant `delta_differentiable_operations` |

```lean
namespace TimeScale

lemma tendsto_nhdsWithin_iff_metric {α β : Type*} [PseudoMetricSpace α] [PseudoMetricSpace β]
    {f : α → β} {a : α} {b : β} {s : Set α} :
    Filter.Tendsto f (nhdsWithin a s) (nhds b) ↔
      ∀ ε > 0, ∃ δ > 0, ∀ x ∈ s, dist x a < δ → dist (f x) b < ε := by
  constructor
  · intro h ε hε
    have hball : Metric.ball b ε ∈ nhds b := Metric.ball_mem_nhds b hε
    have hpre : f ⁻¹' Metric.ball b ε ∈ nhdsWithin a s := h hball
    rw [Metric.mem_nhdsWithin_iff] at hpre
    rcases hpre with ⟨δ, hδ, hsub⟩
    exact ⟨δ, hδ, fun x hx hdist => hsub ⟨hdist, hx⟩⟩
  · intro h V hV
    rw [Filter.mem_map]
    rw [Metric.mem_nhds_iff] at hV
    rcases hV with ⟨ε, hε, hball⟩
    rcases h ε hε with ⟨δ, hδ, hδball⟩
    rw [Metric.mem_nhdsWithin_iff]
    exact ⟨δ, hδ, fun x hx => hball (hδball x hx.2 hx.1)⟩

lemma eventually_ne_sigma (T : TimeScale) (t : T.carrier) :
    ∀ᶠ (s : T.carrier) in nhdsWithin t (({t} : Set T.carrier)ᶜ),
      (s : ℝ) ≠ (T.sigma t : ℝ) := by
  by_cases hσ : T.sigma t = t
  · filter_upwards [self_mem_nhdsWithin] with s hs
    intro h
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    exact hs (Subtype.ext (by simpa [hσ] using h))
  · have hσ_ne : (T.sigma t : ℝ) ≠ (t : ℝ) := by
      intro h
      exact hσ (Subtype.ext h)
    let δ : ℝ := |(T.sigma t : ℝ) - (t : ℝ)| / 2
    have hδ : 0 < δ := by
      exact half_pos (abs_pos.mpr (sub_ne_zero.mpr hσ_ne))
    have hball : Metric.ball t δ ∈ nhds t := Metric.ball_mem_nhds t hδ
    have hball' : Metric.ball t δ ∈ nhdsWithin t (({t} : Set T.carrier)ᶜ) :=
      nhdsWithin_le_nhds hball
    filter_upwards [hball', self_mem_nhdsWithin] with s hs _
    intro h_eq
    have hdist : dist s t < δ := hs
    rw [Subtype.dist_eq, Real.dist_eq] at hdist
    have hlt : |(T.sigma t : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 := by
      calc
        |(T.sigma t : ℝ) - (t : ℝ)| = |(s : ℝ) - (t : ℝ)| := by rw [h_eq]
        _ < δ := hdist
        _ = |(T.sigma t : ℝ) - (t : ℝ)| / 2 := rfl
    have hpos : 0 < |(T.sigma t : ℝ) - (t : ℝ)| :=
      abs_pos.mpr (sub_ne_zero.mpr hσ_ne)
    linarith

lemma eventually_sigma_sub_ne_zero (T : TimeScale) (t : T.carrier) :
    ∀ᶠ (s : T.carrier) in nhdsWithin t (({t} : Set T.carrier)ᶜ),
      ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
  filter_upwards [eventually_ne_sigma T t] with s hs
  intro h
  apply hs
  linarith

lemma IsDeltaDifferentiableAt.tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  obtain ⟨_, hf_def⟩ := hf
  rw [tendsto_nhdsWithin_iff_metric]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  rcases hf_def (ε / 2) hε2 with ⟨δ, hδpos, hbound⟩
  by_cases hσ : T.sigma t = t
  · refine ⟨δ, hδpos, ?_⟩
    intro s hs hdist
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    have hst : |(s : ℝ) - (t : ℝ)| < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      rw [hσ]
      intro h
      apply hs
      apply Subtype.ext
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden] <;> ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      calc
        |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| /
            |((T.sigma t : ℝ) - (s : ℝ))|
            ≤ ((ε / 2) * |((T.sigma t : ℝ) - (s : ℝ))|) /
                |((T.sigma t : ℝ) - (s : ℝ))| := by
              exact div_le_div_of_nonneg_right hb (abs_nonneg _)
        _ = ε / 2 := by
              field_simp [ne_of_gt (abs_pos.mpr hden)] <;> ring
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)
  · let δ' : ℝ := min δ (|(T.sigma t : ℝ) - (t : ℝ)| / 2)
    have hσ_ne : (T.sigma t : ℝ) ≠ (t : ℝ) := by
      intro h
      exact hσ (Subtype.ext h)
    have hδ'pos : 0 < δ' := by
      apply lt_min hδpos
      exact half_pos (abs_pos.mpr (sub_ne_zero.mpr hσ_ne))
    refine ⟨δ', hδ'pos, ?_⟩
    intro s hs hdist
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    have hst' : |(s : ℝ) - (t : ℝ)| < δ' := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hst : |(s : ℝ) - (t : ℝ)| < δ := lt_of_lt_of_le hst' (min_le_left _ _)
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      intro h
      have hlt : |(s : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 :=
        lt_of_lt_of_le hst' (min_le_right _ _)
      have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have hcontra : |(T.sigma t : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 := by
        simpa [hs_eq] using hlt
      have hpos : 0 < |(T.sigma t : ℝ) - (t : ℝ)| :=
        abs_pos.mpr (sub_ne_zero.mpr hσ_ne)
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden] <;> ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      calc
        |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| /
            |((T.sigma t : ℝ) - (s : ℝ))|
            ≤ ((ε / 2) * |((T.sigma t : ℝ) - (s : ℝ))|) /
                |((T.sigma t : ℝ) - (s : ℝ))| := by
              exact div_le_div_of_nonneg_right hb (abs_nonneg _)
        _ = ε / 2 := by
              field_simp [ne_of_gt (abs_pos.mpr hden)] <;> ring
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)

lemma IsDeltaDifferentiableAt.of_tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hκ : t ∈ kappa T)
    (hσ : f (T.sigma t) = f t + T.mu t * L)
    (hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [tendsto_nhdsWithin_iff_metric] at hlim
  rcases hlim ε hε with ⟨δ, hδpos, hbound⟩
  refine ⟨δ, hδpos, ?_⟩
  intro s hst
  by_cases hst_eq : s = t
  · rw [hst_eq]
    have hzero : f (T.sigma t) - f t - L * ((T.sigma t : ℝ) - (t : ℝ)) = 0 := by
      rw [hσ]
      unfold mu
      ring
    rw [hzero, abs_zero]
    exact mul_nonneg (le_of_lt hε) (abs_nonneg _)
  · have hs_compl : s ∈ (({t} : Set T.carrier)ᶜ) := by
      simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hst_eq
    have hdist : dist s t < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hst
    have hb := hbound s hs_compl hdist
    have hq : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| < ε := by
      simpa [Real.dist_eq] using hb
    by_cases hden : ((T.sigma t : ℝ) - (s : ℝ)) = 0
    · have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have hs_sub : s = T.sigma t := Subtype.ext hs_eq
      have hnum : f (T.sigma t) - f s = 0 := by rw [hs_sub]; ring
      rw [hnum, hden]
      simp
    · have hmul : |((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
          ((T.sigma t : ℝ) - (s : ℝ))| < ε * |((T.sigma t : ℝ) - (s : ℝ))| := by
        rw [abs_mul]
        exact mul_lt_mul_of_pos_right hq (abs_pos.mpr hden)
      have heq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
            ((T.sigma t : ℝ) - (s : ℝ)) := by
        field_simp [hden] <;> ring
      rw [heq]
      exact le_of_lt hmul

lemma IsDeltaDifferentiableAt.add {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s + g s) (T.sigma t) = (f t + g t) + T.mu t * (Lf + Lg) := by
    show f (T.sigma t) + g (T.sigma t) = f t + g t + T.mu t * (Lf + Lg)
    rw [hf_sigma, hg_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) := by
    have h_add : Filter.Tendsto
        (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) :=
      hf_lim.add hg_lim
    have h_eq : (fun s : T.carrier => ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
        ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t] with s hs
      field_simp [hs] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_add
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.const_mul {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) (α : ℝ) :
    IsDeltaDifferentiableAt T (fun s => α * f s) t (α * L) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hσ : (fun s => α * f s) (T.sigma t) = (α * f t) + T.mu t * (α * L) := by
    show α * f (T.sigma t) = α * f t + T.mu t * (α * L)
    rw [hf_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (α * f (T.sigma t) - α * f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) := by
    have h_const : Filter.Tendsto
        (fun s : T.carrier => α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) :=
      hf_lim.const_mul α
    have h_eq : (fun s : T.carrier => (α * f (T.sigma t) - α * f s) /
        ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t] with s hs
      field_simp [hs] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_const
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.mul_sigma {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g (T.sigma t) + f t * Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨Lf, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s * g s) (T.sigma t) =
      (f t * g t) + T.mu t * (Lf * g (T.sigma t) + f t * Lg) := by
    show f (T.sigma t) * g (T.sigma t) =
      f t * g t + T.mu t * (Lf * g (T.sigma t) + f t * Lg)
    rw [hf_sigma, hg_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t)) :=
    Filter.Tendsto.mono_left hf_cont nhdsWithin_le_nhds
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) * g (T.sigma t) - f s * g s) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (Lf * g (T.sigma t) + f t * Lg)) := by
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (g (T.sigma t) * Lf + f t * Lg)) := by
      have h1 : Filter.Tendsto (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ))
          (nhds (g (T.sigma t) * Lf)) :=
        hf_lim.const_mul (g (T.sigma t))
      have h2 : Filter.Tendsto (fun s : T.carrier => f s *
          ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t * Lg)) :=
        hf_tendsto.mul hg_lim
      exact h1.add h2
    have htarget : g (T.sigma t) * Lf + f t * Lg =
        Lf * g (T.sigma t) + f t * Lg := by ring
    rw [htarget] at h_expr
    have h_eq : (fun s : T.carrier => (f (T.sigma t) * g (T.sigma t) - f s * g s) /
          ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)))) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t] with s hs
      field_simp [hs] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.inv {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L)
    (hne : f t * f (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
      (-L / (f t * f (T.sigma t))) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨L, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hft_ne : f t ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hfσ_ne : f (T.sigma t) ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hden : f t + ((T.sigma t : ℝ) - (t : ℝ)) * L ≠ 0 := by
    simpa [mu, hf_sigma] using hfσ_ne
  have hσ : (fun s => (f s)⁻¹) (T.sigma t) =
      (fun s => (f s)⁻¹) t + T.mu t * (-L / (f t * f (T.sigma t))) := by
    show (f (T.sigma t))⁻¹ = (f t)⁻¹ + T.mu t * (-L / (f t * f (T.sigma t)))
    rw [hf_sigma, show T.mu t = (T.sigma t : ℝ) - (t : ℝ) from rfl]
    field_simp [hft_ne, hden] <;> ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t)) :=
    Filter.Tendsto.mono_left hf_cont nhdsWithin_le_nhds
  have h_eventually_ne : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ), f s ≠ 0 := by
    have hft_abs : 0 < |f t| := abs_pos.mpr hft_ne
    let η : ℝ := |f t| / 2
    have hη : 0 < η := half_pos hft_abs
    rcases (Metric.continuousAt_iff.mp hf_cont) η hη with ⟨δ, hδ, hδball⟩
    have hball : Metric.ball t δ ∈ nhds t := Metric.ball_mem_nhds t hδ
    have hball' : Metric.ball t δ ∈ nhdsWithin t (({t} : Set T.carrier)ᶜ) :=
      nhdsWithin_le_nhds hball
    filter_upwards [hball', self_mem_nhdsWithin] with s hs _
    intro hfs
    have hdist : dist (f s) (f t) < η := hδball hs
    have hlt : |f t| < η := by
      simpa [hfs, Real.dist_eq, η] using hdist
    have : |f t| < |f t| / 2 := by simpa [η] using hlt
    linarith
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t))⁻¹ - (f s)⁻¹) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (-L / (f t * f (T.sigma t)))) := by
    have h_inv_tendsto : Filter.Tendsto (fun s : T.carrier => (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds ((f t * f (T.sigma t))⁻¹)) := by
      have h := hf_tendsto.mul_const (f (T.sigma t))
      exact h.inv₀ hne
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (-L * (f t * f (T.sigma t))⁻¹)) := by
      have h1 : Filter.Tendsto
          (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (-L)) :=
        hf_lim.neg
      exact h1.mul h_inv_tendsto
    have h_eq_target : -L * (f t * f (T.sigma t))⁻¹ =
        -L / (f t * f (T.sigma t)) := by
      rw [div_eq_mul_inv]
    rw [h_eq_target] at h_expr
    have h_eq : (fun s : T.carrier => ((f (T.sigma t))⁻¹ - (f s)⁻¹) /
          ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t, h_eventually_ne] with s hs hfs
      field_simp [hs, hfs, hfσ_ne, mul_ne_zero hfs hfσ_ne] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.div {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg)
    (hne : g t * g (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => f s / g s) t
      ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) := by
  have hg_inv : IsDeltaDifferentiableAt T (fun s => (g s)⁻¹) t
      (-Lg / (g t * g (T.sigma t))) :=
    IsDeltaDifferentiableAt.inv hg hne
  have hmul := IsDeltaDifferentiableAt.mul_sigma hf hg_inv
  have hfun : (fun s => f s * (g s)⁻¹) = (fun s => f s / g s) := by
    funext s
    rw [div_eq_mul_inv]
  have hgt_ne : g t ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hgσ_ne : g (T.sigma t) ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hderiv : Lf * (g (T.sigma t))⁻¹ + f t * (-Lg / (g t * g (T.sigma t))) =
      (Lf * g t - f t * Lg) / (g t * g (T.sigma t)) := by
    field_simp [hgt_ne, hgσ_ne] <;> ring
  simpa [hfun, hderiv] using hmul

theorem delta_differentiable_operations (T : TimeScale) (f g : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) (Lf Lg : ℝ)
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t)))) := by
  have h_add := IsDeltaDifferentiableAt.add hf hg
  have h_smul : ∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf) :=
    fun α => IsDeltaDifferentiableAt.const_mul hf α
  have h_mul_sigma := IsDeltaDifferentiableAt.mul_sigma hf hg
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have h_mul1 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) := by
    have hderiv : Lf * g t + f (T.sigma t) * Lg =
        Lf * g (T.sigma t) + f t * Lg := by
      rw [hf_sigma, hg_sigma]
      unfold mu
      ring
    rw [hderiv]
    exact h_mul_sigma
  have h_mul2 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) := by
    have hderiv : f t * Lg + Lf * g (T.sigma t) =
        Lf * g (T.sigma t) + f t * Lg := by ring
    rw [hderiv]
    exact h_mul_sigma
  have h_inv : f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.inv hf hne
  have h_div : g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.div hf hg hne
  exact ⟨h_add, h_smul, h_mul1, h_mul2, h_inv, h_div⟩

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Unknown identifier `eventually_of_mem`; Application type mismatch: The argument ×9; Unknown identifier `Metric.tendsto_nhdsWithin_iff` ×2; unsolved goals ×3 | 8 |
| 2 | ✘ | ✘ | ✘ | Tactic `rewrite` failed: Did not find an occurrence of the pattern; Invalid argument name `α` for function `nhdsWithin` ×11; No goals to be solved; unsolved goals | 0 |
| 3 | ✘ | ✘ | ✘ | Unknown identifier `t` ×4; No goals to be solved ×4; Invalid field `symm`: The environment does not contain `Exists.symm`, so it is not possible to project the field `symm` from an expression ×4; Type mismatch: After simplification, term; Unknown identifier `div_le_iff` ×2 | 0 |
| 4 | ✘ | ✘ | ✘ | Unknown identifier `t` ×4 | 0 |
| 5 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

lemma eventually_ne_sigma (T : TimeScale) (t : T.carrier) :
    ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ),
      ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
  have hne : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ), s ≠ T.sigma t := by
    by_cases hσ : T.sigma t = t
    · filter_upwards [show (({t} : Set T.carrier)ᶜ) ∈ nhdsWithin t (({t} : Set T.carrier)ᶜ) from
          self_mem_nhdsWithin] with s hs
      rw [hσ]
      exact hs
    · have hσne : T.sigma t ≠ t := hσ
      have hmem : {s : T.carrier | s ≠ T.sigma t} ∈ nhds t := by
        have hopen : IsOpen ({s : T.carrier | s ≠ T.sigma t}) :=
          isClosed_singleton.isOpen_compl
        exact hopen.mem_nhds (by simpa using hσne.symm)
      exact eventually_nhdsWithin_of_eventually_nhds
        (eventually_of_mem hmem (fun s hs => hs))
  filter_upwards [hne] with s hs
  intro h
  apply hs
  apply Subtype.ext
  linarith

lemma IsDeltaDifferentiableAt.tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  rcases hf with ⟨hκ, hf_def⟩
  rw [Metric.tendsto_nhdsWithin_iff]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  rcases hf_def (ε / 2) hε2 with ⟨δ, hδpos, hbound⟩
  by_cases hσ : T.sigma t = t
  · refine ⟨δ, hδpos, ?_⟩
    intro s hs_ne hdist
    have hst : |(s : ℝ) - (t : ℝ)| < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      rw [hσ]
      intro h
      apply hs_ne
      apply Subtype.ext
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden]
      ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      have hy : 0 < |((T.sigma t : ℝ) - (s : ℝ))| := abs_pos.mpr hden
      rw [div_le_iff hy]
      simpa [mul_comm] using hb
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)
  · let δ' : ℝ := min δ (|(T.sigma t : ℝ) - (t : ℝ)| / 2)
    have hδ'pos : 0 < δ' := by
      apply lt_min hδpos
      apply half_pos
      apply abs_pos.mpr
      intro h
      apply hσ
      apply Subtype.ext
      linarith
    refine ⟨δ', hδ'pos, ?_⟩
    intro s hs_ne hdist
    have hst' : |(s : ℝ) - (t : ℝ)| < δ' := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hst : |(s : ℝ) - (t : ℝ)| < δ := lt_of_lt_of_le hst' (min_le_left _ _)
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      intro h
      have hlt : |(s : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 :=
        lt_of_lt_of_le hst' (min_le_right _ _)
      have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have : |(T.sigma t : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 := by
        simpa [hs_eq] using hlt
      have hpos : 0 < |(T.sigma t : ℝ) - (t : ℝ)| := by
        apply abs_pos.mpr
        intro h'
        apply hσ
        apply Subtype.ext
        linarith
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden]
      ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      have hy : 0 < |((T.sigma t : ℝ) - (s : ℝ))| := abs_pos.mpr hden
      rw [div_le_iff hy]
      simpa [mul_comm] using hb
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)

lemma IsDeltaDifferentiableAt.of_tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hκ : t ∈ kappa T)
    (hσ : f (T.sigma t) = f t + T.mu t * L)
    (hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [Metric.tendsto_nhdsWithin_iff] at hlim
  rcases hlim ε hε with ⟨δ, hδpos, hbound⟩
  refine ⟨δ, hδpos, ?_⟩
  intro s hst
  by_cases hst_eq : s = t
  · subst hst_eq
    have hzero : f (T.sigma t) - f t - L * ((T.sigma t : ℝ) - (t : ℝ)) = 0 := by
      rw [hσ]
      unfold mu
      ring
    rw [hzero, abs_zero]
    positivity
  · have hdist : dist s t < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hst
    have hb := hbound s (by simpa using hst_eq) hdist
    have hq : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| < ε := by
      simpa [Real.dist_eq] using hb
    by_cases hden : ((T.sigma t : ℝ) - (s : ℝ)) = 0
    · have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have : f (T.sigma t) - f s = 0 := by rw [hs_eq]; ring
      rw [this, hden]
      simp
    · have hden' : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := hden
      have hmul : |((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
          ((T.sigma t : ℝ) - (s : ℝ))| < ε * |((T.sigma t : ℝ) - (s : ℝ))| := by
        rw [abs_mul]
        exact mul_lt_mul_of_pos_right hq (abs_pos.mpr hden')
      have heq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
            ((T.sigma t : ℝ) - (s : ℝ)) := by
        field_simp [hden']
        ring
      rw [heq]
      exact le_of_lt hmul

lemma IsDeltaDifferentiableAt.add {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s + g s) (T.sigma t) = (f t + g t) + T.mu t * (Lf + Lg) := by
    simp [hf_sigma, hg_sigma, mu]
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) := by
    have h_add : Filter.Tendsto
        (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) :=
      hf_lim.add hg_lim
    have h_eq : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ),
        ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
          ((T.sigma t : ℝ) - (s : ℝ)) =
        (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)) := by
      filter_upwards [eventually_ne_sigma T t] with s hs
      field_simp [hs]
      ring
    exact Filter.Tendsto.congr' h_eq h_add
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.const_mul {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) (α : ℝ) :
    IsDeltaDifferentiableAt T (fun s => α * f s) t (α * L) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hσ : (fun s => α * f s) (T.sigma t) = (α * f t) + T.mu t * (α * L) := by
    simp [hf_sigma, mu]
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (α * f (T.sigma t) - α * f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) := by
    have h_const : Filter.Tendsto
        (fun s : T.carrier => α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) :=
      hf_lim.const_mul α
    have h_eq : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ),
        (α * f (T.sigma t) - α * f s) / ((T.sigma t : ℝ) - (s : ℝ)) =
        α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) := by
      filter_upwards [eventually_ne_sigma T t] with s hs
      field_simp [hs]
      ring
    exact Filter.Tendsto.congr' h_eq h_const
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.mul_left {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨Lf, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s * g s) (T.sigma t) =
      (f t * g t) + T.mu t * (Lf * g t + f (T.sigma t) * Lg) := by
    simp [hf_sigma, hg_sigma, mu]
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (f t)) :=
    hf_cont.mono_left nhdsWithin_le_nhds
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) * g (T.sigma t) - f s * g s) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (Lf * g t + f (T.sigma t) * Lg)) := by
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (g (T.sigma t) * Lf + f t * Lg)) := by
      have h1 : Filter.Tendsto (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ))
          (nhds (g (T.sigma t) * Lf)) :=
        hf_lim.const_mul (g (T.sigma t))
      have h2 : Filter.Tendsto (fun s : T.carrier => f s *
          ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t * Lg)) :=
        hf_tendsto.mul hg_lim
      exact h1.add h2
    have h_eq_target : g (T.sigma t) * Lf + f t * Lg =
        Lf * g t + f (T.sigma t) * Lg := by
      rw [hg_sigma, hf_sigma]
      ring
    rw [h_eq_target] at h_expr
    have h_eq : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ),
        (f (T.sigma t) * g (T.sigma t) - f s * g s) /
          ((T.sigma t : ℝ) - (s : ℝ)) =
        g (T.sigma t) * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))) := by
      filter_upwards [eventually_ne_sigma T t] with s hs
      field_simp [hs]
      ring
    exact Filter.Tendsto.congr' h_eq h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.inv {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L)
    (hne : f t * f (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
      (-L / (f t * f (T.sigma t))) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨L, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hft_ne : f t ≠ 0 := by
    intro h
    apply hne
    rw [h]
    ring
  have hfσ_ne : f (T.sigma t) ≠ 0 := by
    intro h
    apply hne
    rw [h]
    ring
  have hσ : (fun s => (f s)⁻¹) (T.sigma t) =
      (f t)⁻¹ + T.mu t * (-L / (f t * f (T.sigma t))) := by
    rw [hf_sigma]
    unfold mu
    have hden : f t + (T.sigma t - t) * L ≠ 0 := by
      simpa [hf_sigma, mu] using hfσ_ne
    field_simp [hft_ne, hden]
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (f t)) :=
    hf_cont.mono_left nhdsWithin_le_nhds
  have h_eventually_ne : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ), f s ≠ 0 := by
    have hmem : {x : ℝ | x ≠ 0} ∈ nhds (f t) := by
      have hopen : IsOpen ({x : ℝ | x ≠ 0}) :=
        isClosed_singleton.isOpen_compl
      exact hopen.mem_nhds (by simpa using hft_ne)
    exact hf_tendsto.eventually hmem
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t))⁻¹ - (f s)⁻¹) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (-L / (f t * f (T.sigma t)))) := by
    have h_inv_tendsto : Filter.Tendsto (fun s : T.carrier => (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds ((f t * f (T.sigma t))⁻¹)) := by
      have h := hf_tendsto.mul_const (f (T.sigma t))
      exact h.inv₀ (by simpa [mul_comm] using hne)
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (-L * (f t * f (T.sigma t))⁻¹)) := by
      have h1 : Filter.Tendsto (fun s : T.carrier => -((f (T.sigma t) - f s) /
          ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (-L)) :=
        hf_lim.neg
      exact h1.mul h_inv_tendsto
    have h_eq_target : -L * (f t * f (T.sigma t))⁻¹ =
        -L / (f t * f (T.sigma t)) := by
      rw [div_eq_mul_inv]
    rw [h_eq_target] at h_expr
    have h_eq : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ),
        ((f (T.sigma t))⁻¹ - (f s)⁻¹) / ((T.sigma t : ℝ) - (s : ℝ)) =
        -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹ := by
      filter_upwards [eventually_ne_sigma T t, h_eventually_ne] with s hs hfs
      field_simp [hs, hfs, hfσ_ne]
      ring
    exact Filter.Tendsto.congr' h_eq h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.div {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg)
    (hne : g t * g (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => f s / g s) t
      ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) := by
  have hκ : t ∈ kappa T := hf.1
  have hg_inv : IsDeltaDifferentiableAt T (fun s => (g s)⁻¹) t
      (-Lg / (g t * g (T.sigma t))) :=
    IsDeltaDifferentiableAt.inv hg hne
  have hmul := IsDeltaDifferentiableAt.mul_left hf hg_inv
  have hfun : (fun s => f s * (g s)⁻¹) = (fun s => f s / g s) := by
    funext s
    rw [div_eq_mul_inv]
  have hderiv : Lf * (g t)⁻¹ + f (T.sigma t) * (-Lg / (g t * g (T.sigma t))) =
      (Lf * g t - f t * Lg) / (g t * g (T.sigma t)) := by
    have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
      (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
    have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
      (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
    have hgt_ne : g t ≠ 0 := by
      intro h
      apply hne
      rw [h]
      ring
    have hgσ_ne : g (T.sigma t) ≠ 0 := by
      intro h
      apply hne
      rw [h]
      ring
    have hgσ_ne' : g t + T.mu t * Lg ≠ 0 := by
      simpa [hg_sigma] using hgσ_ne
    rw [hf_sigma, hg_sigma]
    field_simp [hgt_ne, hgσ_ne']
    ring
  simpa [hfun, hderiv] using hmul

theorem delta_differentiable_operations (T : TimeScale) (f g : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) (Lf Lg : ℝ)
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t)))) := by
  have h_add := IsDeltaDifferentiableAt.add hf hg
  have h_smul : ∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf) :=
    fun α => IsDeltaDifferentiableAt.const_mul hf α
  have h_mul1 := IsDeltaDifferentiableAt.mul_left hf hg
  have h_mul2 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) := by
    have h := IsDeltaDifferentiableAt.mul_left hg hf
    have hfun : (fun s => g s * f s) = (fun s => f s * g s) := by
      funext s
      ring
    have hderiv : Lg * f t + g (T.sigma t) * Lf =
        f t * Lg + Lf * g (T.sigma t) := by
      ring
    simpa [hfun, hderiv] using h
  have h_inv : f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.inv hf hne
  have h_div : g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.div hf hg hne
  exact ⟨h_add, h_smul, h_mul1, h_mul2, h_inv, h_div⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 18, col 9:
Unknown identifier `eventually_of_mem`

error at line 19, col 18:
Application type mismatch: The argument
  hne
has type
  ∀ᶠ (s : ↑T.carrier) in nhdsWithin t {t}ᶜ, s ≠ T.sigma t
but is expected to have type
  ?m.132 ∈ nhdsWithin (↑t) (Subtype.val '' {t})ᶜ
in the application
  Filter.mp_mem hne

error at line 31, col 6:
Unknown identifier `Metric.tendsto_nhdsWithin_iff`

error at line 29, col 58:
unsolved goals
T : TimeScale
f : ↑T.carrier → ℝ
t : ↑T.carrier
L : ℝ
hκ : t ∈ T.kappa
hf_def :
  ∀ (ε : ℝ),
    0 < ε →
      ∃ δ,
        0 < δ ∧
          ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → |f (T.sigma t) - f s - L * (↑(T.sigma t) - ↑s)| ≤ ε * |↑(T.sigma t) - ↑s|
⊢ Filter.Tendsto (fun s => (f (T.sigma t) - f s) / (↑(T.sigma t) - ↑s)) (nhdsWithin t {t}ᶜ) (nhds L)

error at line 110, col 6:
Unknown identifier `Metric.tendsto_nhdsWithin_iff`

error at line 107, col 39:
unsolved goals
T : TimeScale
f : ↑T.carrier → ℝ
t : ↑T.carrier
L : ℝ
hκ : t ∈ T.kappa
hσ : f (T.sigma t) = f t + T.mu t * L
hlim : Filter.Tendsto (fun s => (f (T.sigma t) - f s) / (↑(T.sigma t) - ↑s)) (nhdsWithin t {t}ᶜ) (nhds L)
ε : ℝ
hε : 0 < ε
⊢ ∃ δ,
    0 < δ ∧
      ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → |f (T.sigma t) - f s - L * (↑(T.sigma t) - ↑s)| ≤ ε * |↑(T.sigma t) - ↑s|

error at line 200, col 22:
Application type mismatch: The argument
  eventually_ne_sigma T t
has type
  ∀ᶠ (s : ℝ) in nhdsWithin (↑t) (Subtype.val '' {t})ᶜ, ↑(T.sigma t) - s ≠ 0
but is expected to have type
  ?m.205 ∈ nhdsWithin t {t}ᶜ
in the application
  Filter.mp_mem (eventually_ne_sigma T t)

error at line 203, col 32:
Application type mismatch: The argument
  h_eq
has type
  ∀ᶠ (s : ↑T.carrier) in nhdsWithin t {t}ᶜ,
    (α * f (T.sigma t) - α * f s) / (↑(T.sigma t) - ↑s) = α * ((f (T.sigma t) - f s) / (↑(T.sigma t) - ↑s))
but is expected to have type
  ?m.210 =ᶠ[nhdsWithin t {t}ᶜ] fun s => (α * f (T.sigma t) - α * f s) / (↑(T.sigma t) - ↑s)
in the application
  Filter.Tendsto.congr' h_eq

error at line 259, col 22:
Application type mismatch: The argument
  eventually_ne_sigma T t
has type
  ∀ᶠ (s : ℝ) in nhdsWithin (↑t) (Subtype.val '' {t})ᶜ, ↑(T.sigma t) - s ≠ 0
but is expected to have type
  ?m.461 ∈ nhdsWithin t {t}ᶜ
in the application
  Filter.mp_mem (eventually_ne_sigma T t)

error at line 262, col 32:
Application type mismatch: The argument
  h_eq
has type
  ∀ᶠ (s : ↑T.carrier) in nhdsWithin t {t}ᶜ,
    (f (T.sigma t) * g (T.sigma t) - f s * g s) / (↑(T.sigma t) - ↑s) =
      g (T.sigma t) * ((f (T.sigma t) - f s) / (↑(T.sigma t) - ↑s)) +
        f s * ((g (T.sigma t) - g s) / (↑(T.sigma t) - ↑s))
but is expected to have type
  ?m.466 =ᶠ[nhdsWithin t {t}ᶜ] fun s => (f (T.sigma t) * g (T.sigma t) - f s * g s) / (↑(T.sigma t) - ↑s)
in the application
  Filter.Tendsto.congr' h_eq

error at line 286, col 57:
unsolved goals
T : TimeScale
f : ↑T.carrier → ℝ
t : ↑T.carrier
L : ℝ
hf : T.IsDeltaDifferentiableAt f t L
hne : f t * f (T.sigma t) ≠ 0
hκ : t ∈ T.kappa
hf_cont : ContinuousAt f t
hf_sigma : f (T.sigma t) = f t + T.mu t * L
hft_ne : f t ≠ 0
hfσ_ne : f (T.sigma t) ≠ 0
hden : f t + (↑(T.sigma t) - ↑t) * L ≠ 0
⊢ f t * ↑(T.sigma t) * L - f t * ↑t * L + f t ^ 2 = f t * f (T.sigma t)

error at line 331, col 22:
Application type mismatch: The argument
  eventually_ne_sigma T t
has type
  ∀ᶠ (s : ℝ) in nhdsWithin (↑t) (Subtype.val '' {t})ᶜ, ↑(T.sigma t) - s ≠ 0
but is expected to have type
  ?m.529 ∈ nhdsWithin t {t}ᶜ
in the application
  Filter.mp_mem (eventually_ne_sigma T t)

error at line 334, col 32:
Application type mismatch: The argument
  h_eq
has type
  ∀ᶠ (s : ↑T.carrier) in nhdsWithin t {t}ᶜ,
    ((f (T.sigma t))⁻¹ - (f s)⁻¹) / (↑(T.sigma t) - ↑s) =
      -((f (T.sigma t) - f s) / (↑(T.sigma t) - ↑s)) * (f s * f (T.sigma t))⁻¹
but is expected to have type
  ?m.534 =ᶠ[nhdsWithin t {t}ᶜ] fun s => ((f (T.sigma t))⁻¹ - (f s)⁻¹) / (↑(T.sigma t) - ↑s)
in the application
  Filter.Tendsto.congr' h_eq

error at line 174, col 22:
Application type mismatch: The argum
... (truncated)
```

- loogle `TimeScale` → (no hits) · error: unknown identifier 'TimeScale'

- loogle `Metric.continuousAt_iff` → `Metric.continuousAt_iff`

- loogle `Subtype.dist_eq` → `Subtype.dist_eq`

- loogle `le_of_forall_pos_le_add` → `le_of_forall_pos_le_add`

- loogle `abs_eq_zero` → `abs_eq_zero`

- loogle `sInf_mem_closure` → `sInf_mem_closure`

- loogle `mem_nhds_iff` → `mem_nhds_iff`

- loogle `Metric.mem_nhds_iff` → `Metric.mem_nhds_iff`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

lemma tendsto_nhdsWithin_iff_metric {α β : Type*} [PseudoMetricSpace α] [PseudoMetricSpace β]
    {f : α → β} {a : α} {b : β} {s : Set α} :
    Filter.Tendsto f (nhdsWithin a s) (nhds b) ↔
      ∀ ε > 0, ∃ δ > 0, ∀ x ∈ s, dist x a < δ → dist (f x) b < ε := by
  constructor
  · intro h ε hε
    have hball : Metric.ball b ε ∈ nhds b := Metric.ball_mem_nhds b hε
    have hpre : f ⁻¹' Metric.ball b ε ∈ nhdsWithin a s := h hball
    rw [Metric.mem_nhdsWithin_iff] at hpre
    rcases hpre with ⟨δ, hδ, hsub⟩
    refine ⟨δ, hδ, ?_⟩
    intro x hx hdist
    exact hsub ⟨hdist, hx⟩
  · intro h V hV
    rw [Metric.mem_nhds_iff] at hV
    rcases hV with ⟨ε, hε, hball⟩
    rcases h ε hε with ⟨δ, hδ, hδball⟩
    rw [Metric.mem_nhdsWithin_iff]
    refine ⟨δ, hδ, ?_⟩
    rintro x ⟨hdist, hx⟩
    exact hball (hδball x hx hdist)

lemma eventually_ne_sigma (T : TimeScale) (t : T.carrier) :
    ∀ᶠ (s : T.carrier) in nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ),
      ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
  by_cases hσ : T.sigma t = t
  · filter_upwards [self_mem_nhdsWithin] with s hs
    rw [hσ]
    intro h
    apply hs
    apply Subtype.ext
    linarith
  · have hσne : (T.sigma t : ℝ) ≠ (t : ℝ) := by
      intro h
      apply hσ
      exact Subtype.ext h
    have hmem : {s : T.carrier | s ≠ T.sigma t} ∈ nhds t := by
      have hopen : IsOpen ({s : T.carrier | s ≠ T.sigma t}) :=
        isClosed_singleton.isOpen_compl
      exact hopen.mem_nhds (by
        intro h
        exact hσne (congrArg Subtype.val h).symm)
    have h_ev : ∀ᶠ (s : T.carrier) in nhds t, s ≠ T.sigma t :=
      Filter.eventually_of_mem hmem (fun s hs => hs)
    filter_upwards [Filter.Eventually.filter_mono nhdsWithin_le_nhds h_ev] with s hs
    intro h
    apply hs
    apply Subtype.ext
    linarith

lemma IsDeltaDifferentiableAt.tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  rcases hf with ⟨hκ, hf_def⟩
  rw [tendsto_nhdsWithin_iff_metric]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  rcases hf_def (ε / 2) hε2 with ⟨δ, hδpos, hbound⟩
  by_cases hσ : T.sigma t = t
  · refine ⟨δ, hδpos, ?_⟩
    intro s hs_ne hdist
    have hst : |(s : ℝ) - (t : ℝ)| < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      rw [hσ]
      intro h
      apply hs_ne
      apply Subtype.ext
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden]
      ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      have hy : 0 < |((T.sigma t : ℝ) - (s : ℝ))| := abs_pos.mpr hden
      rw [div_le_iff hy]
      simpa [mul_comm] using hb
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)
  · let δ' : ℝ := min δ (|(T.sigma t : ℝ) - (t : ℝ)| / 2)
    have hδ'pos : 0 < δ' := by
      apply lt_min hδpos
      apply half_pos
      apply abs_pos.mpr
      intro h
      apply hσ
      apply Subtype.ext
      linarith
    refine ⟨δ', hδ'pos, ?_⟩
    intro s hs_ne hdist
    have hst' : |(s : ℝ) - (t : ℝ)| < δ' := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hst : |(s : ℝ) - (t : ℝ)| < δ := lt_of_lt_of_le hst' (min_le_left _ _)
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      intro h
      have hlt : |(s : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 :=
        lt_of_lt_of_le hst' (min_le_right _ _)
      have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have : |(T.sigma t : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 := by
        simpa [hs_eq] using hlt
      have hpos : 0 < |(T.sigma t : ℝ) - (t : ℝ)| := by
        apply abs_pos.mpr
        intro h'
        apply hσ
        apply Subtype.ext
        linarith
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden]
      ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      have hy : 0 < |((T.sigma t : ℝ) - (s : ℝ))| := abs_pos.mpr hden
      rw [div_le_iff hy]
      simpa [mul_comm] using hb
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)

lemma IsDeltaDifferentiableAt.of_tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hκ : t ∈ kappa T)
    (hσ : f (T.sigma t) = f t + T.mu t * L)
    (hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [tendsto_nhdsWithin_iff_metric] at hlim
  rcases hlim ε hε with ⟨δ, hδpos, hbound⟩
  refine ⟨δ, hδpos, ?_⟩
  intro s hst
  by_cases hst_eq : s = t
  · subst hst_eq
    have hzero : f (T.sigma t) - f t - L * ((T.sigma t : ℝ) - (t : ℝ)) = 0 := by
      rw [hσ]
      unfold mu
      ring
    rw [hzero, abs_zero]
    positivity
  · have hdist : dist s t < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hst
    have hb := hbound s (by simpa using hst_eq) hdist
    have hq : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| < ε := by
      simpa [Real.dist_eq] using hb
    by_cases hden : ((T.sigma t : ℝ) - (s : ℝ)) = 0
    · have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have hs_sub : s = T.sigma t := Subtype.ext hs_eq
      have hnum : f (T.sigma t) - f s = 0 := by rw [hs_sub]; ring
      rw [hnum, hden]
      simp
    · have hden' : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := hden
      have hmul : |((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
          ((T.sigma t : ℝ) - (s : ℝ))| < ε * |((T.sigma t : ℝ) - (s : ℝ))| := by
        rw [abs_mul]
        exact mul_lt_mul_of_pos_right hq (abs_pos.mpr hden')
      have heq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
            ((T.sigma t : ℝ) - (s : ℝ)) := by
        field_simp [hden']
        ring
      rw [heq]
      exact le_of_lt hmul

lemma IsDeltaDifferentiableAt.add {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s + g s) (T.sigma t) = (f t + g t) + T.mu t * (Lf + Lg) := by
    simp [hf_sigma, hg_sigma, mu]
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) := by
    have h_add : Filter.Tendsto
        (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)))
        (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) :=
      hf_lim.add hg_lim
    have h_eq : ∀ᶠ s in nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ),
        ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
          ((T.sigma t : ℝ) - (s : ℝ)) =
        (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)) := by
      filter_upwards [eventually_ne_sigma T t] with s hs
      field_simp [hs]
      ring
    exact Filter.Tendsto.congr' h_eq.symm h_add
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.const_mul {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) (α : ℝ) :
    IsDeltaDifferentiableAt T (fun s => α * f s) t (α * L) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hσ : (fun s => α * f s) (T.sigma t) = (α * f t) + T.mu t * (α * L) := by
    simp [hf_sigma, mu]
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (α * f (T.sigma t) - α * f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) := by
    have h_const : Filter.Tendsto
        (fun s : T.carrier => α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) :=
      hf_lim.const_mul α
    have h_eq : ∀ᶠ s in nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ),
        (α * f (T.sigma t) - α * f s) / ((T.sigma t : ℝ) - (s : ℝ)) =
        α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) := by
      filter_upwards [eventually_ne_sigma T t] with s hs
      field_simp [hs]
      ring
    exact Filter.Tendsto.congr' h_eq.symm h_const
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.mul_sigma {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g (T.sigma t) + f t * Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨Lf, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s * g s) (T.sigma t) =
      (f t * g t) + T.mu t * (Lf * g (T.sigma t) + f t * Lg) := by
    simp [hf_sigma, hg_sigma, mu]
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hf_tendsto : Filter.Tendsto f (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ))
      (nhds (f t)) :=
    hf_cont.mono_left nhdsWithin_le_nhds
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) * g (T.sigma t) - f s * g s) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ))
      (nhds (Lf * g (T.sigma t) + f t * Lg)) := by
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ))
        (nhds (g (T.sigma t) * Lf + f t * Lg)) := by
      have h1 : Filter.Tendsto (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ))
          (nhds (g (T.sigma t) * Lf)) :=
        hf_lim.const_mul (g (T.sigma t))
      have h2 : Filter.Tendsto (fun s : T.carrier => f s *
          ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ)) (nhds (f t * Lg)) :=
        hf_tendsto.mul hg_lim
      exact h1.add h2
    have h_eq_target : g (T.sigma t) * Lf + f t * Lg =
        Lf * g (T.sigma t) + f t * Lg := by ring
    rw [h_eq_target] at h_expr
    have h_eq : ∀ᶠ s in nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ),
        (f (T.sigma t) * g (T.sigma t) - f s * g s) /
          ((T.sigma t : ℝ) - (s : ℝ)) =
        g (T.sigma t) * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))) := by
      filter_upwards [eventually_ne_sigma T t] with s hs
      field_simp [hs]
      ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.inv {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L)
    (hne : f t * f (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
      (-L / (f t * f (T.sigma t))) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨L, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hft_ne : f t ≠ 0 := by
    intro h
    apply hne
    rw [h]
    ring
  have hfσ_ne : f (T.sigma t) ≠ 0 := by
    intro h
    apply hne
    rw [h]
    ring
  have hden : f t + ((T.sigma t : ℝ) - (t : ℝ)) * L ≠ 0 := by
    simpa [mu, hf_sigma] using hfσ_ne
  have hσ : (fun s => (f s)⁻¹) (T.sigma t) =
      (f t)⁻¹ + T.mu t * (-L / (f t * f (T.sigma t))) := by
    rw [hf_sigma]
    unfold mu
    field_simp [hft_ne, hden]
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hf_tendsto : Filter.Tendsto f (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ))
      (nhds (f t)) :=
    hf_cont.mono_left nhdsWithin_le_nhds
  have h_eventually_ne : ∀ᶠ s in nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ),
      f s ≠ 0 := by
    have hmem : {x : ℝ | x ≠ 0} ∈ nhds (f t) := by
      have hopen : IsOpen ({x : ℝ | x ≠ 0}) :=
        isClosed_singleton.isOpen_compl
      exact hopen.mem_nhds (by simpa using hft_ne)
    exact hf_tendsto.eventually hmem
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t))⁻¹ - (f s)⁻¹) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ))
      (nhds (-L / (f t * f (T.sigma t)))) := by
    have h_inv_tendsto : Filter.Tendsto (fun s : T.carrier => (f s * f (T.sigma t))⁻¹)
        (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ))
        (nhds ((f t * f (T.sigma t))⁻¹)) := by
      have h := hf_tendsto.mul_const (f (T.sigma t))
      exact h.inv₀ hne
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹)
        (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ))
        (nhds (-L * (f t * f (T.sigma t))⁻¹)) := by
      have h1 : Filter.Tendsto (fun s : T.carrier => -((f (T.sigma t) - f s) /
          ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ)) (nhds (-L)) :=
        hf_lim.neg
      exact h1.mul h_inv_tendsto
    have h_eq_target : -L * (f t * f (T.sigma t))⁻¹ =
        -L / (f t * f (T.sigma t)) := by
      rw [div_eq_mul_inv]
    rw [h_eq_target] at h_expr
    have h_eq : ∀ᶠ s in nhdsWithin (α := T.carrier) t (({t} : Set T.carrier)ᶜ),
        ((f (T.sigma t))⁻¹ - (f s)⁻¹) / ((T.sigma t : ℝ) - (s : ℝ)) =
        -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹ := by
      filter_upwards [eventually_ne_sigma T t, h_eventually_ne] with s hs hfs
      field_simp [hs, hfs, hfσ_ne]
      ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.div {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg)
    (hne : g t * g (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => f s / g s) t
      ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) := by
  have hκ : t ∈ kappa T := hf.1
  have hg_inv : IsDeltaDifferentiableAt T (fun s => (g s)⁻¹) t
      (-Lg / (g t * g (T.sigma t))) :=
    IsDeltaDifferentiableAt.inv hg hne
  have hmul := IsDeltaDifferentiableAt.mul_sigma hf hg_inv
  have hfun : (fun s => f s * (g s)⁻¹) = (fun s => f s / g s) := by
    funext s
    rw [div_eq_mul_inv]
  have hgt_ne : g t ≠ 0 := by
    intro h
    apply hne
    rw [h]
    ring
  have hgσ_ne : g (T.sigma t) ≠ 0 := by
    intro h
    apply hne
    rw [h]
    ring
  have hderiv : Lf * (g (T.sigma t))⁻¹ + f t * (-Lg / (g t * g (T.sigma t))) =
      (Lf * g t - f t * Lg) / (g t * g (T.sigma t)) := by
    field_simp [hgt_ne, hgσ_ne]
    ring
  simpa [hfun, hderiv] using hmul

theorem delta_differentiable_operations (T : TimeScale) (f g : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) (Lf Lg : ℝ)
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t)))) := by
  have h_add := IsDeltaDifferentiableAt.add hf hg
  have h_smul : ∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf) :=
    fun α => IsDeltaDifferentiableAt.const_mul hf α
  have h_mul_sigma := IsDeltaDifferentiableAt.mul_sigma hf hg
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have h_mul1 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) := by
    have hderiv : Lf * g t + f (T.sigma t) * Lg =
        Lf * g (T.sigma t) + f t * Lg := by
      rw [hf_sigma, hg_sigma]
      ring
    simpa [hderiv] using h_mul_sigma
  have h_mul2 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) := by
    have hderiv : f t * Lg + Lf * g (T.sigma t) =
        Lf * g (T.sigma t) + f t * Lg := by ring
    simpa [hderiv] using h_mul_sigma
  have h_inv : f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.inv hf hne
  have h_div : g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.div hf hg hne
  exact ⟨h_add, h_smul, h_mul1, h_mul2, h_inv, h_div⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 20, col 8:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  ?m.160 ∈ nhdsWithin ?m.159 ?m.161
in the target expression
  V ∈ Filter.map f (nhdsWithin a s)

case mpr
α : Type u_1
β : Type u_2
inst✝¹ : PseudoMetricSpace α
inst✝ : PseudoMetricSpace β
f : α → β
a : α
b : β
s : Set α
h : ∀ ε > 0, ∃ δ > 0, ∀ x ∈ s, dist x a < δ → dist (f x) b < ε
V : Set β
ε : ℝ
hε : ε > 0
hball : Metric.ball b ε ⊆ V
δ : ℝ
hδ : δ > 0
hδball : ∀ x ∈ s, dist x a < δ → dist (f x) b < ε
⊢ V ∈ Filter.map f (nhdsWithin a s)

error at line 26, col 37:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 57, col 18:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 134, col 18:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 192, col 18:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 196, col 20:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 198, col 35:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 221, col 18:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 224, col 20:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 226, col 35:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 231, col 6:
No goals to be solved

error at line 254, col 49:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲

error at line 315, col 57:
unsolved goals
T : TimeScale
f : ↑T.carrier → ℝ
t : ↑T.carrier
L : ℝ
hf : T.IsDeltaDifferentiableAt f t L
hne : f t * f (T.sigma t) ≠ 0
hκ : t ∈ T.kappa
hf_cont : ContinuousAt f t
hf_sigma : f (T.sigma t) = f t + T.mu t * L
hft_ne : f t ≠ 0
hfσ_ne : f (T.sigma t) ≠ 0
hden : f t + (↑(T.sigma t) - ↑t) * L ≠ 0
⊢ f t * ↑(T.sigma t) * L - f t * ↑t * L + f t ^ 2 = f t * f (T.sigma t)

error at line 321, col 49:
Invalid argument name `α` for function `nhdsWithin`

Hint: Perhaps you meant one of the following parameter names:
  • `X`: α̵X̲
  • `x`: α̵x̲
  • `s`: α̵s̲
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

lemma tendsto_nhdsWithin_iff_metric {α β : Type*} [PseudoMetricSpace α] [PseudoMetricSpace β]
    {f : α → β} {a : α} {b : β} {s : Set α} :
    Filter.Tendsto f (nhdsWithin a s) (nhds b) ↔
      ∀ ε > 0, ∃ δ > 0, ∀ x ∈ s, dist x a < δ → dist (f x) b < ε := by
  constructor
  · intro h ε hε
    have hball : Metric.ball b ε ∈ nhds b := Metric.ball_mem_nhds b hε
    have hpre : f ⁻¹' Metric.ball b ε ∈ nhdsWithin a s := h hball
    rw [Metric.mem_nhdsWithin_iff] at hpre
    rcases hpre with ⟨δ, hδ, hsub⟩
    exact ⟨δ, hδ, fun x hx hdist => hsub ⟨hdist, hx⟩⟩
  · intro h V hV
    rw [Filter.mem_map]
    rw [Metric.mem_nhds_iff] at hV
    rcases hV with ⟨ε, hε, hball⟩
    rcases h ε hε with ⟨δ, hδ, hδball⟩
    rw [Metric.mem_nhdsWithin_iff]
    exact ⟨δ, hδ, fun x hx => hball (hδball x hx.2 hx.1)⟩

lemma eventually_ne_sigma (T : TimeScale) (t : T.carrier) :
    ∀ᶠ (s : T.carrier) in nhdsWithin t (({t} : Set T.carrier)ᶜ),
      ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
  by_cases hσ : T.sigma t = t
  · filter_upwards [self_mem_nhdsWithin] with s hs
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    rw [hσ]
    intro h
    exact hs (Subtype.ext (by linarith)).symm
  · have hσ' : (T.sigma t : ℝ) ≠ (t : ℝ) := by
      intro h
      exact hσ (Subtype.ext h)
    have hopen : IsOpen {s : T.carrier | (T.sigma t : ℝ) - (s : ℝ) ≠ 0} := by
      have heq : {s : T.carrier | (T.sigma t : ℝ) - (s : ℝ) ≠ 0} = {T.sigma t}ᶜ := by
        ext s
        simp only [Set.mem_setOf_eq, Set.mem_compl_iff, Set.mem_singleton_iff]
        constructor
        · intro h hs
          exact h (by rw [hs]; ring)
        · intro hs h
          exact hs (Subtype.ext (by linarith))
      rw [heq]
      exact isClosed_singleton.isOpen_compl
    have hmem : t ∈ {s : T.carrier | (T.sigma t : ℝ) - (s : ℝ) ≠ 0} := by
      simp only [Set.mem_setOf_eq]
      intro h
      exact hσ' (by linarith)
    exact Filter.Eventually.filter_mono nhdsWithin_le_nhds (hopen.mem_nhds hmem)

lemma IsDeltaDifferentiableAt.tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  obtain ⟨_, hf_def⟩ := hf
  rw [tendsto_nhdsWithin_iff_metric]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  rcases hf_def (ε / 2) hε2 with ⟨δ, hδpos, hbound⟩
  by_cases hσ : T.sigma t = t
  · refine ⟨δ, hδpos, ?_⟩
    intro s hs hdist
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    have hst : |(s : ℝ) - (t : ℝ)| < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      rw [hσ]
      intro h
      exact hs (Subtype.ext (by linarith)).symm
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden]
      ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      have hy : 0 < |((T.sigma t : ℝ) - (s : ℝ))| := abs_pos.mpr hden
      rw [div_le_iff hy]
      simpa [mul_comm] using hb
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)
  · let δ' : ℝ := min δ (|(T.sigma t : ℝ) - (t : ℝ)| / 2)
    have hδ'pos : 0 < δ' := by
      apply lt_min hδpos
      apply half_pos
      apply abs_pos.mpr
      intro h
      exact hσ (Subtype.ext (by linarith))
    refine ⟨δ', hδ'pos, ?_⟩
    intro s hs hdist
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    have hst' : |(s : ℝ) - (t : ℝ)| < δ' := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hst : |(s : ℝ) - (t : ℝ)| < δ := lt_of_lt_of_le hst' (min_le_left _ _)
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      intro h
      have hlt : |(s : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 :=
        lt_of_lt_of_le hst' (min_le_right _ _)
      have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have hcontra : |(T.sigma t : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 := by
        simpa [hs_eq] using hlt
      have hpos : 0 < |(T.sigma t : ℝ) - (t : ℝ)| := by
        apply abs_pos.mpr
        intro h'
        exact hσ (Subtype.ext (by linarith))
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden]
      ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      have hy : 0 < |((T.sigma t : ℝ) - (s : ℝ))| := abs_pos.mpr hden
      rw [div_le_iff hy]
      simpa [mul_comm] using hb
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)

lemma IsDeltaDifferentiableAt.of_tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hκ : t ∈ kappa T)
    (hσ : f (T.sigma t) = f t + T.mu t * L)
    (hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [tendsto_nhdsWithin_iff_metric] at hlim
  rcases hlim ε hε with ⟨δ, hδpos, hbound⟩
  refine ⟨δ, hδpos, ?_⟩
  intro s hst
  by_cases hst_eq : s = t
  · subst hst_eq
    have hzero : f (T.sigma t) - f t - L * ((T.sigma t : ℝ) - (t : ℝ)) = 0 := by
      rw [hσ]; unfold mu; ring
    rw [hzero, abs_zero]
    positivity
  · have hdist : dist s t < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hst
    have hb := hbound s (by simpa using hst_eq) hdist
    have hq : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| < ε := by
      simpa [Real.dist_eq] using hb
    by_cases hden : ((T.sigma t : ℝ) - (s : ℝ)) = 0
    · have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have hs_sub : s = T.sigma t := Subtype.ext hs_eq
      have hnum : f (T.sigma t) - f s = 0 := by rw [hs_sub]; ring
      rw [hnum, hden]
      simp
    · have hmul : |((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
          ((T.sigma t : ℝ) - (s : ℝ))| < ε * |((T.sigma t : ℝ) - (s : ℝ))| := by
        rw [abs_mul]
        exact mul_lt_mul_of_pos_right hq (abs_pos.mpr hden)
      have heq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
            ((T.sigma t : ℝ) - (s : ℝ)) := by
        field_simp [hden]
        ring
      rw [heq]
      exact le_of_lt hmul

lemma IsDeltaDifferentiableAt.add {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s + g s) (T.sigma t) = (f t + g t) + T.mu t * (Lf + Lg) := by
    show f (T.sigma t) + g (T.sigma t) = f t + g t + T.mu t * (Lf + Lg)
    rw [hf_sigma, hg_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) := by
    have h_add : Filter.Tendsto
        (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) :=
      hf_lim.add hg_lim
    have h_eq : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ),
        ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) / ((T.sigma t : ℝ) - (s : ℝ)) =
        (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)) := by
      filter_upwards [eventually_ne_sigma T t] with s hs
      field_simp [hs]
      ring
    exact Filter.Tendsto.congr' h_eq.symm h_add
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.const_mul {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) (α : ℝ) :
    IsDeltaDifferentiableAt T (fun s => α * f s) t (α * L) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hσ : (fun s => α * f s) (T.sigma t) = (α * f t) + T.mu t * (α * L) := by
    show α * f (T.sigma t) = α * f t + T.mu t * (α * L)
    rw [hf_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (α * f (T.sigma t) - α * f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) := by
    have h_const : Filter.Tendsto
        (fun s : T.carrier => α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) :=
      hf_lim.const_mul α
    have h_eq : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ),
        (α * f (T.sigma t) - α * f s) / ((T.sigma t : ℝ) - (s : ℝ)) =
        α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) := by
      filter_upwards [eventually_ne_sigma T t] with s hs
      field_simp [hs]
      ring
    exact Filter.Tendsto.congr' h_eq.symm h_const
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.mul_sigma {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g (T.sigma t) + f t * Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨Lf, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s * g s) (T.sigma t) =
      (f t * g t) + T.mu t * (Lf * g (T.sigma t) + f t * Lg) := by
    show f (T.sigma t) * g (T.sigma t) = f t * g t + T.mu t * (Lf * g (T.sigma t) + f t * Lg)
    rw [hf_sigma, hg_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t)) :=
    Filter.Tendsto.mono_left hf_cont nhdsWithin_le_nhds
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) * g (T.sigma t) - f s * g s) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (Lf * g (T.sigma t) + f t * Lg)) := by
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (g (T.sigma t) * Lf + f t * Lg)) := by
      have h1 : Filter.Tendsto (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ))
          (nhds (g (T.sigma t) * Lf)) :=
        hf_lim.const_mul (g (T.sigma t))
      have h2 : Filter.Tendsto (fun s : T.carrier => f s *
          ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t * Lg)) :=
        hf_tendsto.mul hg_lim
      exact h1.add h2
    have h_eq_target : g (T.sigma t) * Lf + f t * Lg =
        Lf * g (T.sigma t) + f t * Lg := by ring
    rw [h_eq_target] at h_expr
    have h_eq : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ),
        (f (T.sigma t) * g (T.sigma t) - f s * g s) /
          ((T.sigma t : ℝ) - (s : ℝ)) =
        g (T.sigma t) * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))) := by
      filter_upwards [eventually_ne_sigma T t] with s hs
      field_simp [hs]
      ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.inv {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L)
    (hne : f t * f (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
      (-L / (f t * f (T.sigma t))) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨L, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hft_ne : f t ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hfσ_ne : f (T.sigma t) ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hden : f t + ((T.sigma t : ℝ) - (t : ℝ)) * L ≠ 0 := by
    simpa [mu, hf_sigma] using hfσ_ne
  have hσ : (fun s => (f s)⁻¹) (T.sigma t) =
      (fun s => (f s)⁻¹) t + T.mu t * (-L / (f t * f (T.sigma t))) := by
    show (f (T.sigma t))⁻¹ = (f t)⁻¹ + T.mu t * (-L / (f t * f (T.sigma t)))
    rw [hf_sigma, show T.mu t = (T.sigma t : ℝ) - (t : ℝ) from rfl]
    field_simp [hft_ne, hden]
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t)) :=
    Filter.Tendsto.mono_left hf_cont nhdsWithin_le_nhds
  have h_eventually_ne : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ), f s ≠ 0 := by
    have hmem : {x : ℝ | x ≠ 0} ∈ nhds (f t) := by
      have hopen : IsOpen ({x : ℝ | x ≠ 0}) := by
        have h : IsOpen ({0} : Set ℝ)ᶜ := isClosed_singleton.isOpen_compl
        simpa using h
      exact hopen.mem_nhds (by simpa using hft_ne)
    exact hf_tendsto.eventually hmem
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t))⁻¹ - (f s)⁻¹) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (-L / (f t * f (T.sigma t)))) := by
    have h_inv_tendsto : Filter.Tendsto (fun s : T.carrier => (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds ((f t * f (T.sigma t))⁻¹)) := by
      have h := hf_tendsto.mul_const (f (T.sigma t))
      exact h.inv₀ hne
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (-L * (f t * f (T.sigma t))⁻¹)) := by
      have h1 : Filter.Tendsto
          (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (-L)) :=
        hf_lim.neg
      exact h1.mul h_inv_tendsto
    have h_eq_target : -L * (f t * f (T.sigma t))⁻¹ =
        -L / (f t * f (T.sigma t)) := by
      rw [div_eq_mul_inv]
    rw [h_eq_target] at h_expr
    have h_eq : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ),
        ((f (T.sigma t))⁻¹ - (f s)⁻¹) / ((T.sigma t : ℝ) - (s : ℝ)) =
        -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹ := by
      filter_upwards [eventually_ne_sigma T t, h_eventually_ne] with s hs hfs
      field_simp [hs, hfs, hfσ_ne]
      ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.div {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg)
    (hne : g t * g (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => f s / g s) t
      ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) := by
  have hg_inv : IsDeltaDifferentiableAt T (fun s => (g s)⁻¹) t
      (-Lg / (g t * g (T.sigma t))) :=
    IsDeltaDifferentiableAt.inv hg hne
  have hmul := IsDeltaDifferentiableAt.mul_sigma hf hg_inv
  have hfun : (fun s => f s * (g s)⁻¹) = (fun s => f s / g s) := by
    funext s
    rw [div_eq_mul_inv]
  have hgt_ne : g t ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hgσ_ne : g (T.sigma t) ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hderiv : Lf * (g (T.sigma t))⁻¹ + f t * (-Lg / (g t * g (T.sigma t))) =
      (Lf * g t - f t * Lg) / (g t * g (T.sigma t)) := by
    field_simp [hgt_ne, hgσ_ne]
    ring
  simpa [hfun, hderiv] using hmul

theorem delta_differentiable_operations (T : TimeScale) (f g : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) (Lf Lg : ℝ)
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t)))) := by
  have h_add := IsDeltaDifferentiableAt.add hf hg
  have h_smul : ∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf) :=
    fun α => IsDeltaDifferentiableAt.const_mul hf α
  have h_mul_sigma := IsDeltaDifferentiableAt.mul_sigma hf hg
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have h_mul1 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) := by
    have hderiv : Lf * g t + f (T.sigma t) * Lg =
        Lf * g (T.sigma t) + f t * Lg := by
      rw [hf_sigma, hg_sigma]
      unfold mu
      ring
    rw [hderiv]
    exact h_mul_sigma
  have h_mul2 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) := by
    have hderiv : f t * Lg + Lf * g (T.sigma t) =
        Lf * g (T.sigma t) + f t * Lg := by ring
    rw [hderiv]
    exact h_mul_sigma
  have h_inv : f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.inv hf hne
  have h_div : g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.div hf hg hne
  exact ⟨h_add, h_smul, h_mul1, h_mul2, h_inv, h_div⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 138, col 28:
Unknown identifier `t`

error at line 138, col 35:
Unknown identifier `t`

error at line 138, col 53:
Unknown identifier `t`

error at line 138, col 63:
Unknown identifier `t`

error at line 161, col 8:
No goals to be solved

error at line 198, col 37:
Invalid field `symm`: The environment does not contain `Exists.symm`, so it is not possible to project the field `symm` from an expression
  h_eq
of type
  ∃ a ∈ nhds t,
    ∃ b ∈ Filter.principal {t}ᶜ,
      {x |
          (fun s =>
              (f (T.sigma t) + g (T.sigma t) - (f s + g s)) / (↑(T.sigma t) - ↑s) =
                (f (T.sigma t) - f s) / (↑(T.sigma t) - ↑s) + (g (T.sigma t) - g s) / (↑(T.sigma t) - ↑s))
            x} =
        a ∩ b

error at line 225, col 6:
No goals to be solved

error at line 226, col 37:
Invalid field `symm`: The environment does not contain `Exists.symm`, so it is not possible to project the field `symm` from an expression
  h_eq
of type
  ∃ a ∈ nhds t,
    ∃ b ∈ Filter.principal {t}ᶜ,
      {x |
          (fun s =>
              (α * f (T.sigma t) - α * f s) / (↑(T.sigma t) - ↑s) = α * ((f (T.sigma t) - f s) / (↑(T.sigma t) - ↑s)))
            x} =
        a ∩ b

error at line 284, col 37:
Invalid field `symm`: The environment does not contain `Exists.symm`, so it is not possible to project the field `symm` from an expression
  h_eq
of type
  ∃ a ∈ nhds t,
    ∃ b ∈ Filter.principal {t}ᶜ,
      {x |
          (fun s =>
              (f (T.sigma t) * g (T.sigma t) - f s * g s) / (↑(T.sigma t) - ↑s) =
                g (T.sigma t) * ((f (T.sigma t) - f s) / (↑(T.sigma t) - ↑s)) +
                  f s * ((g (T.sigma t) - g s) / (↑(T.sigma t) - ↑s)))
            x} =
        a ∩ b

error at line 316, col 8:
Type mismatch: After simplification, term
  h
 has type
  True
but is expected to have type
  IsOpen {x | ¬x = 0}

error at line 350, col 37:
Invalid field `symm`: The environment does not contain `Exists.symm`, so it is not possible to project the field `symm` from an expression
  h_eq
of type
  ∃ a ∈ nhds t,
    ∃ b ∈ Filter.principal {t}ᶜ,
      {x |
          (fun s =>
              ((f (T.sigma t))⁻¹ - (f s)⁻¹) / (↑(T.sigma t) - ↑s) =
                -((f (T.sigma t) - f s) / (↑(T.sigma t) - ↑s)) * (f s * f (T.sigma t))⁻¹)
            x} =
        a ∩ b

error at line 76, col 6:
No goals to be solved

error at line 80, col 10:
Unknown identifier `div_le_iff`

error at line 114, col 6:
No goals to be solved

error at line 118, col 10:
Unknown identifier `div_le_iff`
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

lemma tendsto_nhdsWithin_iff_metric {α β : Type*} [PseudoMetricSpace α] [PseudoMetricSpace β]
    {f : α → β} {a : α} {b : β} {s : Set α} :
    Filter.Tendsto f (nhdsWithin a s) (nhds b) ↔
      ∀ ε > 0, ∃ δ > 0, ∀ x ∈ s, dist x a < δ → dist (f x) b < ε := by
  constructor
  · intro h ε hε
    have hball : Metric.ball b ε ∈ nhds b := Metric.ball_mem_nhds b hε
    have hpre : f ⁻¹' Metric.ball b ε ∈ nhdsWithin a s := h hball
    rw [Metric.mem_nhdsWithin_iff] at hpre
    rcases hpre with ⟨δ, hδ, hsub⟩
    exact ⟨δ, hδ, fun x hx hdist => hsub ⟨hdist, hx⟩⟩
  · intro h V hV
    rw [Filter.mem_map]
    rw [Metric.mem_nhds_iff] at hV
    rcases hV with ⟨ε, hε, hball⟩
    rcases h ε hε with ⟨δ, hδ, hδball⟩
    rw [Metric.mem_nhdsWithin_iff]
    exact ⟨δ, hδ, fun x hx => hball (hδball x hx.2 hx.1)⟩

lemma eventually_ne_sigma (T : TimeScale) (t : T.carrier) :
    ∀ᶠ (s : T.carrier) in nhdsWithin t (({t} : Set T.carrier)ᶜ),
      (s : ℝ) ≠ (T.sigma t : ℝ) := by
  by_cases hσ : T.sigma t = t
  · filter_upwards [self_mem_nhdsWithin] with s hs
    intro h
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    exact hs (Subtype.ext (by simpa [hσ] using h))
  · have hσ_ne : (T.sigma t : ℝ) ≠ (t : ℝ) := by
      intro h
      exact hσ (Subtype.ext h)
    let δ : ℝ := |(T.sigma t : ℝ) - (t : ℝ)| / 2
    have hδ : 0 < δ := by
      exact half_pos (abs_pos.mpr (sub_ne_zero.mpr hσ_ne))
    have hball : Metric.ball t δ ∈ nhds t := Metric.ball_mem_nhds t hδ
    have hball' : Metric.ball t δ ∈ nhdsWithin t (({t} : Set T.carrier)ᶜ) :=
      nhdsWithin_le_nhds hball
    filter_upwards [hball', self_mem_nhdsWithin] with s hs _
    intro h_eq
    have hdist : dist s t < δ := hs
    rw [Subtype.dist_eq, Real.dist_eq] at hdist
    have hlt : |(T.sigma t : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 := by
      calc
        |(T.sigma t : ℝ) - (t : ℝ)| = |(s : ℝ) - (t : ℝ)| := by rw [h_eq]
        _ < δ := hdist
        _ = |(T.sigma t : ℝ) - (t : ℝ)| / 2 := rfl
    have hpos : 0 < |(T.sigma t : ℝ) - (t : ℝ)| :=
      abs_pos.mpr (sub_ne_zero.mpr hσ_ne)
    linarith

lemma eventually_sigma_sub_ne_zero (T : TimeScale) (t : T.carrier) :
    ∀ᶠ (s : T.carrier) in nhdsWithin t (({t} : Set T.carrier)ᶜ),
      ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
  filter_upwards [eventually_ne_sigma T t] with s hs
  intro h
  apply hs
  linarith

lemma IsDeltaDifferentiableAt.tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  obtain ⟨_, hf_def⟩ := hf
  rw [tendsto_nhdsWithin_iff_metric]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  rcases hf_def (ε / 2) hε2 with ⟨δ, hδpos, hbound⟩
  by_cases hσ : T.sigma t = t
  · refine ⟨δ, hδpos, ?_⟩
    intro s hs hdist
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    have hst : |(s : ℝ) - (t : ℝ)| < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      rw [hσ]
      intro h
      apply hs
      apply Subtype.ext
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden] <;> ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      calc
        |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| /
            |((T.sigma t : ℝ) - (s : ℝ))|
            ≤ ((ε / 2) * |((T.sigma t : ℝ) - (s : ℝ))|) /
                |((T.sigma t : ℝ) - (s : ℝ))| := by
              exact div_le_div_of_nonneg_right hb (abs_nonneg _)
        _ = ε / 2 := by
              field_simp [ne_of_gt (abs_pos.mpr hden)] <;> ring
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)
  · let δ' : ℝ := min δ (|(T.sigma t : ℝ) - (t : ℝ)| / 2)
    have hσ_ne : (T.sigma t : ℝ) ≠ (t : ℝ) := by
      intro h
      exact hσ (Subtype.ext h)
    have hδ'pos : 0 < δ' := by
      apply lt_min hδpos
      exact half_pos (abs_pos.mpr (sub_ne_zero.mpr hσ_ne))
    refine ⟨δ', hδ'pos, ?_⟩
    intro s hs hdist
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    have hst' : |(s : ℝ) - (t : ℝ)| < δ' := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hst : |(s : ℝ) - (t : ℝ)| < δ := lt_of_lt_of_le hst' (min_le_left _ _)
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      intro h
      have hlt : |(s : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 :=
        lt_of_lt_of_le hst' (min_le_right _ _)
      have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have hcontra : |(T.sigma t : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 := by
        simpa [hs_eq] using hlt
      have hpos : 0 < |(T.sigma t : ℝ) - (t : ℝ)| :=
        abs_pos.mpr (sub_ne_zero.mpr hσ_ne)
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden] <;> ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      calc
        |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| /
            |((T.sigma t : ℝ) - (s : ℝ))|
            ≤ ((ε / 2) * |((T.sigma t : ℝ) - (s : ℝ))|) /
                |((T.sigma t : ℝ) - (s : ℝ))| := by
              exact div_le_div_of_nonneg_right hb (abs_nonneg _)
        _ = ε / 2 := by
              field_simp [ne_of_gt (abs_pos.mpr hden)] <;> ring
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)

lemma IsDeltaDifferentiableAt.of_tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hκ : t ∈ kappa T)
    (hσ : f (T.sigma t) = f t + T.mu t * L)
    (hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [tendsto_nhdsWithin_iff_metric] at hlim
  rcases hlim ε hε with ⟨δ, hδpos, hbound⟩
  refine ⟨δ, hδpos, ?_⟩
  intro s hst
  by_cases hst_eq : s = t
  · subst hst_eq
    have hzero : f (T.sigma t) - f t - L * ((T.sigma t : ℝ) - (t : ℝ)) = 0 := by
      rw [hσ]
      unfold mu
      ring
    rw [hzero, abs_zero]
    exact mul_nonneg (le_of_lt hε) (abs_nonneg _)
  · have hs_compl : s ∈ (({t} : Set T.carrier)ᶜ) := by
      simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hst_eq
    have hdist : dist s t < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hst
    have hb := hbound s hs_compl hdist
    have hq : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| < ε := by
      simpa [Real.dist_eq] using hb
    by_cases hden : ((T.sigma t : ℝ) - (s : ℝ)) = 0
    · have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have hs_sub : s = T.sigma t := Subtype.ext hs_eq
      have hnum : f (T.sigma t) - f s = 0 := by rw [hs_sub]; ring
      rw [hnum, hden]
      simp
    · have hmul : |((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
          ((T.sigma t : ℝ) - (s : ℝ))| < ε * |((T.sigma t : ℝ) - (s : ℝ))| := by
        rw [abs_mul]
        exact mul_lt_mul_of_pos_right hq (abs_pos.mpr hden)
      have heq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
            ((T.sigma t : ℝ) - (s : ℝ)) := by
        field_simp [hden] <;> ring
      rw [heq]
      exact le_of_lt hmul

lemma IsDeltaDifferentiableAt.add {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s + g s) (T.sigma t) = (f t + g t) + T.mu t * (Lf + Lg) := by
    show f (T.sigma t) + g (T.sigma t) = f t + g t + T.mu t * (Lf + Lg)
    rw [hf_sigma, hg_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) := by
    have h_add : Filter.Tendsto
        (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) :=
      hf_lim.add hg_lim
    have h_eq : (fun s : T.carrier => ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
        ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t] with s hs
      field_simp [hs] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_add
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.const_mul {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) (α : ℝ) :
    IsDeltaDifferentiableAt T (fun s => α * f s) t (α * L) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hσ : (fun s => α * f s) (T.sigma t) = (α * f t) + T.mu t * (α * L) := by
    show α * f (T.sigma t) = α * f t + T.mu t * (α * L)
    rw [hf_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (α * f (T.sigma t) - α * f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) := by
    have h_const : Filter.Tendsto
        (fun s : T.carrier => α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) :=
      hf_lim.const_mul α
    have h_eq : (fun s : T.carrier => (α * f (T.sigma t) - α * f s) /
        ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t] with s hs
      field_simp [hs] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_const
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.mul_sigma {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g (T.sigma t) + f t * Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨Lf, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s * g s) (T.sigma t) =
      (f t * g t) + T.mu t * (Lf * g (T.sigma t) + f t * Lg) := by
    show f (T.sigma t) * g (T.sigma t) =
      f t * g t + T.mu t * (Lf * g (T.sigma t) + f t * Lg)
    rw [hf_sigma, hg_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t)) :=
    Filter.Tendsto.mono_left hf_cont nhdsWithin_le_nhds
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) * g (T.sigma t) - f s * g s) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (Lf * g (T.sigma t) + f t * Lg)) := by
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (g (T.sigma t) * Lf + f t * Lg)) := by
      have h1 : Filter.Tendsto (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ))
          (nhds (g (T.sigma t) * Lf)) :=
        hf_lim.const_mul (g (T.sigma t))
      have h2 : Filter.Tendsto (fun s : T.carrier => f s *
          ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t * Lg)) :=
        hf_tendsto.mul hg_lim
      exact h1.add h2
    have htarget : g (T.sigma t) * Lf + f t * Lg =
        Lf * g (T.sigma t) + f t * Lg := by ring
    rw [htarget] at h_expr
    have h_eq : (fun s : T.carrier => (f (T.sigma t) * g (T.sigma t) - f s * g s) /
          ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)))) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t] with s hs
      field_simp [hs] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.inv {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L)
    (hne : f t * f (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
      (-L / (f t * f (T.sigma t))) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨L, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hft_ne : f t ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hfσ_ne : f (T.sigma t) ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hden : f t + ((T.sigma t : ℝ) - (t : ℝ)) * L ≠ 0 := by
    simpa [mu, hf_sigma] using hfσ_ne
  have hσ : (fun s => (f s)⁻¹) (T.sigma t) =
      (fun s => (f s)⁻¹) t + T.mu t * (-L / (f t * f (T.sigma t))) := by
    show (f (T.sigma t))⁻¹ = (f t)⁻¹ + T.mu t * (-L / (f t * f (T.sigma t)))
    rw [hf_sigma, show T.mu t = (T.sigma t : ℝ) - (t : ℝ) from rfl]
    field_simp [hft_ne, hden] <;> ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t)) :=
    Filter.Tendsto.mono_left hf_cont nhdsWithin_le_nhds
  have h_eventually_ne : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ), f s ≠ 0 := by
    have hft_abs : 0 < |f t| := abs_pos.mpr hft_ne
    let η : ℝ := |f t| / 2
    have hη : 0 < η := half_pos hft_abs
    rcases (Metric.continuousAt_iff.mp hf_cont) η hη with ⟨δ, hδ, hδball⟩
    have hball : Metric.ball t δ ∈ nhds t := Metric.ball_mem_nhds t hδ
    have hball' : Metric.ball t δ ∈ nhdsWithin t (({t} : Set T.carrier)ᶜ) :=
      nhdsWithin_le_nhds hball
    filter_upwards [hball', self_mem_nhdsWithin] with s hs _
    intro hfs
    have hdist : dist (f s) (f t) < η := hδball hs
    have hlt : |f t| < η := by
      simpa [hfs, Real.dist_eq, η] using hdist
    have : |f t| < |f t| / 2 := by simpa [η] using hlt
    linarith
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t))⁻¹ - (f s)⁻¹) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (-L / (f t * f (T.sigma t)))) := by
    have h_inv_tendsto : Filter.Tendsto (fun s : T.carrier => (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds ((f t * f (T.sigma t))⁻¹)) := by
      have h := hf_tendsto.mul_const (f (T.sigma t))
      exact h.inv₀ hne
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (-L * (f t * f (T.sigma t))⁻¹)) := by
      have h1 : Filter.Tendsto
          (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (-L)) :=
        hf_lim.neg
      exact h1.mul h_inv_tendsto
    have h_eq_target : -L * (f t * f (T.sigma t))⁻¹ =
        -L / (f t * f (T.sigma t)) := by
      rw [div_eq_mul_inv]
    rw [h_eq_target] at h_expr
    have h_eq : (fun s : T.carrier => ((f (T.sigma t))⁻¹ - (f s)⁻¹) /
          ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t, h_eventually_ne] with s hs hfs
      field_simp [hs, hfs, hfσ_ne, mul_ne_zero hfs hfσ_ne] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.div {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg)
    (hne : g t * g (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => f s / g s) t
      ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) := by
  have hg_inv : IsDeltaDifferentiableAt T (fun s => (g s)⁻¹) t
      (-Lg / (g t * g (T.sigma t))) :=
    IsDeltaDifferentiableAt.inv hg hne
  have hmul := IsDeltaDifferentiableAt.mul_sigma hf hg_inv
  have hfun : (fun s => f s * (g s)⁻¹) = (fun s => f s / g s) := by
    funext s
    rw [div_eq_mul_inv]
  have hgt_ne : g t ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hgσ_ne : g (T.sigma t) ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hderiv : Lf * (g (T.sigma t))⁻¹ + f t * (-Lg / (g t * g (T.sigma t))) =
      (Lf * g t - f t * Lg) / (g t * g (T.sigma t)) := by
    field_simp [hgt_ne, hgσ_ne] <;> ring
  simpa [hfun, hderiv] using hmul

theorem delta_differentiable_operations (T : TimeScale) (f g : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) (Lf Lg : ℝ)
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t)))) := by
  have h_add := IsDeltaDifferentiableAt.add hf hg
  have h_smul : ∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf) :=
    fun α => IsDeltaDifferentiableAt.const_mul hf α
  have h_mul_sigma := IsDeltaDifferentiableAt.mul_sigma hf hg
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have h_mul1 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) := by
    have hderiv : Lf * g t + f (T.sigma t) * Lg =
        Lf * g (T.sigma t) + f t * Lg := by
      rw [hf_sigma, hg_sigma]
      unfold mu
      ring
    rw [hderiv]
    exact h_mul_sigma
  have h_mul2 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) := by
    have hderiv : f t * Lg + Lf * g (T.sigma t) =
        Lf * g (T.sigma t) + f t * Lg := by ring
    rw [hderiv]
    exact h_mul_sigma
  have h_inv : f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.inv hf hne
  have h_div : g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.div hf hg hne
  exact ⟨h_add, h_smul, h_mul1, h_mul2, h_inv, h_div⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 155, col 28:
Unknown identifier `t`

error at line 155, col 35:
Unknown identifier `t`

error at line 155, col 53:
Unknown identifier `t`

error at line 155, col 63:
Unknown identifier `t`
```

</details>

<details>
<summary>attempt 5</summary>

```lean
namespace TimeScale

lemma tendsto_nhdsWithin_iff_metric {α β : Type*} [PseudoMetricSpace α] [PseudoMetricSpace β]
    {f : α → β} {a : α} {b : β} {s : Set α} :
    Filter.Tendsto f (nhdsWithin a s) (nhds b) ↔
      ∀ ε > 0, ∃ δ > 0, ∀ x ∈ s, dist x a < δ → dist (f x) b < ε := by
  constructor
  · intro h ε hε
    have hball : Metric.ball b ε ∈ nhds b := Metric.ball_mem_nhds b hε
    have hpre : f ⁻¹' Metric.ball b ε ∈ nhdsWithin a s := h hball
    rw [Metric.mem_nhdsWithin_iff] at hpre
    rcases hpre with ⟨δ, hδ, hsub⟩
    exact ⟨δ, hδ, fun x hx hdist => hsub ⟨hdist, hx⟩⟩
  · intro h V hV
    rw [Filter.mem_map]
    rw [Metric.mem_nhds_iff] at hV
    rcases hV with ⟨ε, hε, hball⟩
    rcases h ε hε with ⟨δ, hδ, hδball⟩
    rw [Metric.mem_nhdsWithin_iff]
    exact ⟨δ, hδ, fun x hx => hball (hδball x hx.2 hx.1)⟩

lemma eventually_ne_sigma (T : TimeScale) (t : T.carrier) :
    ∀ᶠ (s : T.carrier) in nhdsWithin t (({t} : Set T.carrier)ᶜ),
      (s : ℝ) ≠ (T.sigma t : ℝ) := by
  by_cases hσ : T.sigma t = t
  · filter_upwards [self_mem_nhdsWithin] with s hs
    intro h
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    exact hs (Subtype.ext (by simpa [hσ] using h))
  · have hσ_ne : (T.sigma t : ℝ) ≠ (t : ℝ) := by
      intro h
      exact hσ (Subtype.ext h)
    let δ : ℝ := |(T.sigma t : ℝ) - (t : ℝ)| / 2
    have hδ : 0 < δ := by
      exact half_pos (abs_pos.mpr (sub_ne_zero.mpr hσ_ne))
    have hball : Metric.ball t δ ∈ nhds t := Metric.ball_mem_nhds t hδ
    have hball' : Metric.ball t δ ∈ nhdsWithin t (({t} : Set T.carrier)ᶜ) :=
      nhdsWithin_le_nhds hball
    filter_upwards [hball', self_mem_nhdsWithin] with s hs _
    intro h_eq
    have hdist : dist s t < δ := hs
    rw [Subtype.dist_eq, Real.dist_eq] at hdist
    have hlt : |(T.sigma t : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 := by
      calc
        |(T.sigma t : ℝ) - (t : ℝ)| = |(s : ℝ) - (t : ℝ)| := by rw [h_eq]
        _ < δ := hdist
        _ = |(T.sigma t : ℝ) - (t : ℝ)| / 2 := rfl
    have hpos : 0 < |(T.sigma t : ℝ) - (t : ℝ)| :=
      abs_pos.mpr (sub_ne_zero.mpr hσ_ne)
    linarith

lemma eventually_sigma_sub_ne_zero (T : TimeScale) (t : T.carrier) :
    ∀ᶠ (s : T.carrier) in nhdsWithin t (({t} : Set T.carrier)ᶜ),
      ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
  filter_upwards [eventually_ne_sigma T t] with s hs
  intro h
  apply hs
  linarith

lemma IsDeltaDifferentiableAt.tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  obtain ⟨_, hf_def⟩ := hf
  rw [tendsto_nhdsWithin_iff_metric]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  rcases hf_def (ε / 2) hε2 with ⟨δ, hδpos, hbound⟩
  by_cases hσ : T.sigma t = t
  · refine ⟨δ, hδpos, ?_⟩
    intro s hs hdist
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    have hst : |(s : ℝ) - (t : ℝ)| < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      rw [hσ]
      intro h
      apply hs
      apply Subtype.ext
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden] <;> ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      calc
        |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| /
            |((T.sigma t : ℝ) - (s : ℝ))|
            ≤ ((ε / 2) * |((T.sigma t : ℝ) - (s : ℝ))|) /
                |((T.sigma t : ℝ) - (s : ℝ))| := by
              exact div_le_div_of_nonneg_right hb (abs_nonneg _)
        _ = ε / 2 := by
              field_simp [ne_of_gt (abs_pos.mpr hden)] <;> ring
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)
  · let δ' : ℝ := min δ (|(T.sigma t : ℝ) - (t : ℝ)| / 2)
    have hσ_ne : (T.sigma t : ℝ) ≠ (t : ℝ) := by
      intro h
      exact hσ (Subtype.ext h)
    have hδ'pos : 0 < δ' := by
      apply lt_min hδpos
      exact half_pos (abs_pos.mpr (sub_ne_zero.mpr hσ_ne))
    refine ⟨δ', hδ'pos, ?_⟩
    intro s hs hdist
    simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs
    have hst' : |(s : ℝ) - (t : ℝ)| < δ' := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hdist
    have hst : |(s : ℝ) - (t : ℝ)| < δ := lt_of_lt_of_le hst' (min_le_left _ _)
    have hb := hbound s hst
    have hden : ((T.sigma t : ℝ) - (s : ℝ)) ≠ 0 := by
      intro h
      have hlt : |(s : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 :=
        lt_of_lt_of_le hst' (min_le_right _ _)
      have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have hcontra : |(T.sigma t : ℝ) - (t : ℝ)| < |(T.sigma t : ℝ) - (t : ℝ)| / 2 := by
        simpa [hs_eq] using hlt
      have hpos : 0 < |(T.sigma t : ℝ) - (t : ℝ)| :=
        abs_pos.mpr (sub_ne_zero.mpr hσ_ne)
      linarith
    have hq : (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L
        = ((f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))) /
            ((T.sigma t : ℝ) - (s : ℝ)) := by
      field_simp [hden] <;> ring
    have hbound' : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| ≤ ε / 2 := by
      rw [hq, abs_div]
      calc
        |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| /
            |((T.sigma t : ℝ) - (s : ℝ))|
            ≤ ((ε / 2) * |((T.sigma t : ℝ) - (s : ℝ))|) /
                |((T.sigma t : ℝ) - (s : ℝ))| := by
              exact div_le_div_of_nonneg_right hb (abs_nonneg _)
        _ = ε / 2 := by
              field_simp [ne_of_gt (abs_pos.mpr hden)] <;> ring
    rw [Real.dist_eq]
    exact lt_of_le_of_lt hbound' (by linarith)

lemma IsDeltaDifferentiableAt.of_tendsto {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hκ : t ∈ kappa T)
    (hσ : f (T.sigma t) = f t + T.mu t * L)
    (hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [tendsto_nhdsWithin_iff_metric] at hlim
  rcases hlim ε hε with ⟨δ, hδpos, hbound⟩
  refine ⟨δ, hδpos, ?_⟩
  intro s hst
  by_cases hst_eq : s = t
  · rw [hst_eq]
    have hzero : f (T.sigma t) - f t - L * ((T.sigma t : ℝ) - (t : ℝ)) = 0 := by
      rw [hσ]
      unfold mu
      ring
    rw [hzero, abs_zero]
    exact mul_nonneg (le_of_lt hε) (abs_nonneg _)
  · have hs_compl : s ∈ (({t} : Set T.carrier)ᶜ) := by
      simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hst_eq
    have hdist : dist s t < δ := by
      simpa [Subtype.dist_eq, Real.dist_eq] using hst
    have hb := hbound s hs_compl hdist
    have hq : |(f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L| < ε := by
      simpa [Real.dist_eq] using hb
    by_cases hden : ((T.sigma t : ℝ) - (s : ℝ)) = 0
    · have hs_eq : (s : ℝ) = (T.sigma t : ℝ) := by linarith
      have hs_sub : s = T.sigma t := Subtype.ext hs_eq
      have hnum : f (T.sigma t) - f s = 0 := by rw [hs_sub]; ring
      rw [hnum, hden]
      simp
    · have hmul : |((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
          ((T.sigma t : ℝ) - (s : ℝ))| < ε * |((T.sigma t : ℝ) - (s : ℝ))| := by
        rw [abs_mul]
        exact mul_lt_mul_of_pos_right hq (abs_pos.mpr hden)
      have heq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) - L) *
            ((T.sigma t : ℝ) - (s : ℝ)) := by
        field_simp [hden] <;> ring
      rw [heq]
      exact le_of_lt hmul

lemma IsDeltaDifferentiableAt.add {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s + g s) (T.sigma t) = (f t + g t) + T.mu t * (Lf + Lg) := by
    show f (T.sigma t) + g (T.sigma t) = f t + g t + T.mu t * (Lf + Lg)
    rw [hf_sigma, hg_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) := by
    have h_add : Filter.Tendsto
        (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (Lf + Lg)) :=
      hf_lim.add hg_lim
    have h_eq : (fun s : T.carrier => ((f (T.sigma t) + g (T.sigma t)) - (f s + g s)) /
        ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => (f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)) +
          (g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t] with s hs
      field_simp [hs] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_add
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.const_mul {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L) (α : ℝ) :
    IsDeltaDifferentiableAt T (fun s => α * f s) t (α * L) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hσ : (fun s => α * f s) (T.sigma t) = (α * f t) + T.mu t * (α * L) := by
    show α * f (T.sigma t) = α * f t + T.mu t * (α * L)
    rw [hf_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (α * f (T.sigma t) - α * f s) / ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) := by
    have h_const : Filter.Tendsto
        (fun s : T.carrier => α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (α * L)) :=
      hf_lim.const_mul α
    have h_eq : (fun s : T.carrier => (α * f (T.sigma t) - α * f s) /
        ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => α * ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ)))) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t] with s hs
      field_simp [hs] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_const
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.mul_sigma {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g (T.sigma t) + f t * Lg) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨Lf, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have hσ : (fun s => f s * g s) (T.sigma t) =
      (f t * g t) + T.mu t * (Lf * g (T.sigma t) + f t * Lg) := by
    show f (T.sigma t) * g (T.sigma t) =
      f t * g t + T.mu t * (Lf * g (T.sigma t) + f t * Lg)
    rw [hf_sigma, hg_sigma]
    unfold mu
    ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hg_lim := IsDeltaDifferentiableAt.tendsto hg
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t)) :=
    Filter.Tendsto.mono_left hf_cont nhdsWithin_le_nhds
  have hlim : Filter.Tendsto
      (fun s : T.carrier => (f (T.sigma t) * g (T.sigma t) - f s * g s) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (Lf * g (T.sigma t) + f t * Lg)) := by
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (g (T.sigma t) * Lf + f t * Lg)) := by
      have h1 : Filter.Tendsto (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ))
          (nhds (g (T.sigma t) * Lf)) :=
        hf_lim.const_mul (g (T.sigma t))
      have h2 : Filter.Tendsto (fun s : T.carrier => f s *
          ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t * Lg)) :=
        hf_tendsto.mul hg_lim
      exact h1.add h2
    have htarget : g (T.sigma t) * Lf + f t * Lg =
        Lf * g (T.sigma t) + f t * Lg := by ring
    rw [htarget] at h_expr
    have h_eq : (fun s : T.carrier => (f (T.sigma t) * g (T.sigma t) - f s * g s) /
          ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => g (T.sigma t) *
          ((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) +
          f s * ((g (T.sigma t) - g s) / ((T.sigma t : ℝ) - (s : ℝ)))) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t] with s hs
      field_simp [hs] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.inv {T : TimeScale} {f : T.carrier → ℝ}
    {t : T.carrier} {L : ℝ} (hf : IsDeltaDifferentiableAt T f t L)
    (hne : f t * f (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
      (-L / (f t * f (T.sigma t))) := by
  have hκ : t ∈ kappa T := hf.1
  have hf_cont : ContinuousAt f t :=
    (delta_differentiable_properties T f t hκ).1 ⟨L, hf⟩
  have hf_sigma : f (T.sigma t) = f t + T.mu t * L :=
    (delta_differentiable_properties T f t hκ).2.2.2 L hf
  have hft_ne : f t ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hfσ_ne : f (T.sigma t) ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hden : f t + ((T.sigma t : ℝ) - (t : ℝ)) * L ≠ 0 := by
    simpa [mu, hf_sigma] using hfσ_ne
  have hσ : (fun s => (f s)⁻¹) (T.sigma t) =
      (fun s => (f s)⁻¹) t + T.mu t * (-L / (f t * f (T.sigma t))) := by
    show (f (T.sigma t))⁻¹ = (f t)⁻¹ + T.mu t * (-L / (f t * f (T.sigma t)))
    rw [hf_sigma, show T.mu t = (T.sigma t : ℝ) - (t : ℝ) from rfl]
    field_simp [hft_ne, hden] <;> ring
  have hf_lim := IsDeltaDifferentiableAt.tendsto hf
  have hf_tendsto : Filter.Tendsto f (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (f t)) :=
    Filter.Tendsto.mono_left hf_cont nhdsWithin_le_nhds
  have h_eventually_ne : ∀ᶠ s in nhdsWithin t (({t} : Set T.carrier)ᶜ), f s ≠ 0 := by
    have hft_abs : 0 < |f t| := abs_pos.mpr hft_ne
    let η : ℝ := |f t| / 2
    have hη : 0 < η := half_pos hft_abs
    rcases (Metric.continuousAt_iff.mp hf_cont) η hη with ⟨δ, hδ, hδball⟩
    have hball : Metric.ball t δ ∈ nhds t := Metric.ball_mem_nhds t hδ
    have hball' : Metric.ball t δ ∈ nhdsWithin t (({t} : Set T.carrier)ᶜ) :=
      nhdsWithin_le_nhds hball
    filter_upwards [hball', self_mem_nhdsWithin] with s hs _
    intro hfs
    have hdist : dist (f s) (f t) < η := hδball hs
    have hlt : |f t| < η := by
      simpa [hfs, Real.dist_eq, η] using hdist
    have : |f t| < |f t| / 2 := by simpa [η] using hlt
    linarith
  have hlim : Filter.Tendsto
      (fun s : T.carrier => ((f (T.sigma t))⁻¹ - (f s)⁻¹) /
        ((T.sigma t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ))
      (nhds (-L / (f t * f (T.sigma t)))) := by
    have h_inv_tendsto : Filter.Tendsto (fun s : T.carrier => (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds ((f t * f (T.sigma t))⁻¹)) := by
      have h := hf_tendsto.mul_const (f (T.sigma t))
      exact h.inv₀ hne
    have h_expr : Filter.Tendsto
        (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹)
        (nhdsWithin t (({t} : Set T.carrier)ᶜ))
        (nhds (-L * (f t * f (T.sigma t))⁻¹)) := by
      have h1 : Filter.Tendsto
          (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds (-L)) :=
        hf_lim.neg
      exact h1.mul h_inv_tendsto
    have h_eq_target : -L * (f t * f (T.sigma t))⁻¹ =
        -L / (f t * f (T.sigma t)) := by
      rw [div_eq_mul_inv]
    rw [h_eq_target] at h_expr
    have h_eq : (fun s : T.carrier => ((f (T.sigma t))⁻¹ - (f s)⁻¹) /
          ((T.sigma t : ℝ) - (s : ℝ)))
        =ᶠ[nhdsWithin t (({t} : Set T.carrier)ᶜ)]
        (fun s : T.carrier => -((f (T.sigma t) - f s) / ((T.sigma t : ℝ) - (s : ℝ))) *
          (f s * f (T.sigma t))⁻¹) := by
      filter_upwards [eventually_sigma_sub_ne_zero T t, h_eventually_ne] with s hs hfs
      field_simp [hs, hfs, hfσ_ne, mul_ne_zero hfs hfσ_ne] <;> ring
    exact Filter.Tendsto.congr' h_eq.symm h_expr
  exact IsDeltaDifferentiableAt.of_tendsto hκ hσ hlim

lemma IsDeltaDifferentiableAt.div {T : TimeScale} {f g : T.carrier → ℝ}
    {t : T.carrier} {Lf Lg : ℝ}
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg)
    (hne : g t * g (T.sigma t) ≠ 0) :
    IsDeltaDifferentiableAt T (fun s => f s / g s) t
      ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) := by
  have hg_inv : IsDeltaDifferentiableAt T (fun s => (g s)⁻¹) t
      (-Lg / (g t * g (T.sigma t))) :=
    IsDeltaDifferentiableAt.inv hg hne
  have hmul := IsDeltaDifferentiableAt.mul_sigma hf hg_inv
  have hfun : (fun s => f s * (g s)⁻¹) = (fun s => f s / g s) := by
    funext s
    rw [div_eq_mul_inv]
  have hgt_ne : g t ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hgσ_ne : g (T.sigma t) ≠ 0 := by
    intro h; apply hne; rw [h]; ring
  have hderiv : Lf * (g (T.sigma t))⁻¹ + f t * (-Lg / (g t * g (T.sigma t))) =
      (Lf * g t - f t * Lg) / (g t * g (T.sigma t)) := by
    field_simp [hgt_ne, hgσ_ne] <;> ring
  simpa [hfun, hderiv] using hmul

theorem delta_differentiable_operations (T : TimeScale) (f g : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) (Lf Lg : ℝ)
    (hf : IsDeltaDifferentiableAt T f t Lf)
    (hg : IsDeltaDifferentiableAt T g t Lg) :
    IsDeltaDifferentiableAt T (fun s => f s + g s) t (Lf + Lg) ∧
    (∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf)) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) ∧
    IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) ∧
    (f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t)))) ∧
    (g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t)))) := by
  have h_add := IsDeltaDifferentiableAt.add hf hg
  have h_smul : ∀ α : ℝ, IsDeltaDifferentiableAt T (fun s => α * f s) t (α * Lf) :=
    fun α => IsDeltaDifferentiableAt.const_mul hf α
  have h_mul_sigma := IsDeltaDifferentiableAt.mul_sigma hf hg
  have hf_sigma : f (T.sigma t) = f t + T.mu t * Lf :=
    (delta_differentiable_properties T f t hκ).2.2.2 Lf hf
  have hg_sigma : g (T.sigma t) = g t + T.mu t * Lg :=
    (delta_differentiable_properties T g t hκ).2.2.2 Lg hg
  have h_mul1 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (Lf * g t + f (T.sigma t) * Lg) := by
    have hderiv : Lf * g t + f (T.sigma t) * Lg =
        Lf * g (T.sigma t) + f t * Lg := by
      rw [hf_sigma, hg_sigma]
      unfold mu
      ring
    rw [hderiv]
    exact h_mul_sigma
  have h_mul2 : IsDeltaDifferentiableAt T (fun s => f s * g s) t
      (f t * Lg + Lf * g (T.sigma t)) := by
    have hderiv : f t * Lg + Lf * g (T.sigma t) =
        Lf * g (T.sigma t) + f t * Lg := by ring
    rw [hderiv]
    exact h_mul_sigma
  have h_inv : f t * f (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => (f s)⁻¹) t
        (-Lf / (f t * f (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.inv hf hne
  have h_div : g t * g (T.sigma t) ≠ 0 →
      IsDeltaDifferentiableAt T (fun s => f s / g s) t
        ((Lf * g t - f t * Lg) / (g t * g (T.sigma t))) :=
    fun hne => IsDeltaDifferentiableAt.div hf hg hne
  exact ⟨h_add, h_smul, h_mul1, h_mul2, h_inv, h_div⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -106, col 8:
declaration uses `sorry`

warning at line -21, col 8:
declaration uses `sorry`

warning at line 3, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.tendsto_nhdsWithin_iff_metric`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 22, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.eventually_ne_sigma`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 52, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.eventually_sigma_sub_ne_zero`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 86, col 28:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 96, col 59:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 126, col 28:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 136, col 59:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 86, col 28:
'ring' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 96, col 59:
'ring' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 126, col 28:
'ring' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 136, col 59:
'ring' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 60, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.IsDeltaDifferentiableAt.tendsto`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 181, col 30:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 181, col 30:
'ring' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 140, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.IsDeltaDifferentiableAt.of_tendsto`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 217, col 22:
Used `tac1 <;> tac2` where `(tac1; tac2)` would suffice

Note: This linter can be disabled with `set_option linter.unnecessarySeqFocus false`

warning at line 185, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.IsDeltaDifferentiableAt.add`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 245, col 26:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 245, col 26:
'ring' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 221, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.IsDeltaDifferentiableAt.const_mul`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 304, col 22:
Used `tac1 <;> tac2` where `(tac1; tac2)` would suffice

Note: This linter can be disabled with `set_option linter.unnecessarySeqFocus false`

warning at line 249, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.IsDeltaDifferentiableAt.mul_sigma`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 328, col 30:
Used `tac1 <;> tac2` where `(tac1; tac2)` would suffice

Note: This linter can be dis
... (truncated)
```

</details>
