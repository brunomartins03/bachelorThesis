# unb-AryelKathleenDeAraujoSilva_thm_1_2_4

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_1_2_4.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 2 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
Assume $f: \mathbb{T} \rightarrow \mathbb{R}$ is a function and let $t \in \mathbb{T}^{\kappa}$. The following statements hold:

\begin{itemize}
  \item[(i)] If $f$ is $\Delta$-differentiable at $t$, then $f$ is continuous at $t$.
  \item[(ii)] If $f$ is continuous at $t$ and $t$ is right-scattered, then $f$ is $\Delta$-differentiable at $t$ with
$$
f^{\Delta}(t)=\frac{f(\sigma(t))-f(t)}{\mu(t)} .
$$
  \item[(iii)] If $t$ is right-dense, then $f$ is $\Delta$-differentiable at $t$ iff the limit
$$
\lim _{s \rightarrow t} \frac{f(t)-f(s)}{t-s}
$$
exists as a finite number. In this case,
$$
f^{\Delta}(t)=\lim _{s \rightarrow t} \frac{f(t)-f(s)}{t-s} .
$$
  \item[(iv)] If $f$ is $\Delta$-differentiable at $t$, then
$$
f(\sigma(t))=f(t)+\mu(t) f^{\Delta}(t) .
$$
\end{itemize}
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✘) | 2 | ✘ | ✔ (none) | **✘** | $0.01797 |
| [no_context](#no_context) | ✔ (✘) | 2 | ✘ | ✘ (other) | **✘** | $0.03420 |
| [no_bundle](#no_bundle) | ✔ (✘) | 4 | ? | ✔ (none) | **✘** | $0.02050 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

/-- The graininess function `μ(t) = σ(t) - t`. -/
noncomputable def mu (T : TimeScale) (t : T.carrier) : ℝ :=
  (T.sigma t : ℝ) - (t : ℝ)

/-- A point `t` is right-scattered if `t < σ(t)`. -/
def RightScattered (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < (T.sigma t : ℝ)

/-- A point `t` is right-dense if `t < sup T` and `σ(t) = t`. -/
def RightDense (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < sSup T.carrier ∧ T.sigma t = t

theorem delta_differentiable_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → RightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / T.mu t)) ∧
    (RightDense T t →
      (IsDeltaDifferentiableAtSome T f t ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) ∧
      (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
        Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L))) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + T.mu t * L) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✘</summary>

```lean
open Set Filter
open scoped Topology Classical

namespace TimeScale

/-- A left-scattered maximum of a time scale. -/
def IsLeftScatteredMax (T : Set ℝ) (m : ℝ) : Prop :=
  IsGreatest T m ∧ ∃ δ : ℝ, 0 < δ ∧ ∀ s ∈ T, s < m → m - δ < s → False

/-- The set `T^κ`: the time scale with its left-scattered maximum removed. -/
def kappa (T : Set ℝ) : Set ℝ :=
  T \ {m | IsLeftScatteredMax T m}

/-- The forward jump operator. -/
noncomputable def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s | s ∈ T ∧ t < s} else t

/-- The backward jump operator. -/
noncomputable def rho (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, s < t then sSup {s | s ∈ T ∧ s < t} else t

/-- The graininess function `μ(t) = σ(t) - t`. -/
noncomputable def mu (T : Set ℝ) (t : ℝ) : ℝ :=
  sigma T t - t

/-- A right-scattered point. -/
def RightScattered (T : Set ℝ) (t : ℝ) : Prop :=
  t < sigma T t

/-- A right-dense point. -/
def RightDense (T : Set ℝ) (t : ℝ) : Prop :=
  t < sSup T ∧ t = sigma T t

/-- The Hilger (delta) derivative of `f` at `t`, with value `d`. -/
def HasDeltaDerivAt (T : Set ℝ) (f : ℝ → ℝ) (t d : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
    ∀ s : ℝ, s ∈ T → |s - t| < δ →
      |(f (sigma T t) - f s) - d * (sigma T t - s)| ≤ ε * |sigma T t - s|

/-- Delta differentiability at a point. -/
def DeltaDifferentiableAt (T : Set ℝ) (f : ℝ → ℝ) (t : ℝ) : Prop :=
  ∃ d : ℝ, HasDeltaDerivAt T f t d

/-- The delta derivative, chosen arbitrarily when it exists. -/
noncomputable def deltaDeriv (T : Set ℝ) (f : ℝ → ℝ) (t : ℝ) : ℝ :=
  if h : DeltaDifferentiableAt T f t then Classical.choose h else 0

/-- Theorem 1.16: basic properties of the delta derivative. -/
theorem timeScale_delta_derivative_properties
    {T : Set ℝ} {f : ℝ → ℝ} {t : ℝ} (ht : t ∈ kappa T) :
    (DeltaDifferentiableAt T f t → ContinuousWithinAt f T t) ∧
    (ContinuousWithinAt f T t → RightScattered T t →
      DeltaDifferentiableAt T f t ∧
      deltaDeriv T f t = (f (sigma T t) - f t) / mu T t) ∧
    (RightDense T t →
      (DeltaDifferentiableAt T f t ↔
        ∃ L : ℝ, Tendsto (fun s : ℝ => (f t - f s) / (t - s)) (𝓝[T] t) (𝓝 L)) ∧
      (∀ L : ℝ, Tendsto (fun s : ℝ => (f t - f s) / (t - s)) (𝓝[T] t) (𝓝 L) →
        deltaDeriv T f t = L)) ∧
    (DeltaDifferentiableAt T f t →
      f (sigma T t) = f t + mu T t * deltaDeriv T f t) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_bundle · ✔ ? ✔</summary>

```lean
namespace TimeScale

def IsRightScattered (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < (T.sigma t : ℝ)

def IsRightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

noncomputable def mu (T : TimeScale) (t : T.carrier) : ℝ :=
  (T.sigma t : ℝ) - (t : ℝ)

theorem delta_derivative_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → IsRightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / mu T t)) ∧
    (IsRightDense T t →
      ((IsDeltaDifferentiableAtSome T f t) ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (nhds L)) ∧
      (∀ (h : IsDeltaDifferentiableAtSome T f t) (L : ℝ),
        Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (nhds L) →
        deltaDerivative T f t h = L)) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + mu T t * L) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- The graininess function `μ(t) = σ(t) - t`. -/
noncomputable def mu (T : TimeScale) (t : T.carrier) : ℝ :=
  (T.sigma t : ℝ) - (t : ℝ)

/-- A point `t` is right-scattered if `t < σ(t)`. -/
def RightScattered (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < (T.sigma t : ℝ)

/-- A point `t` is right-dense if `t < sup T` and `σ(t) = t`. -/
def RightDense (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < sSup T.carrier ∧ T.sigma t = t

theorem delta_differentiable_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → RightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / T.mu t)) ∧
    (RightDense T t →
      (IsDeltaDifferentiableAtSome T f t ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) ∧
      (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
        Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L))) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + T.mu t * L) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Setting and notation

Let $\mathbb{T}$ be a time scale, a nonempty closed subset of $\mathbb{R}$, with the subspace topology. For $t \in \mathbb{T}$:

- $\sigma(t)$ is the forward jump operator.
- $\mu(t) = \sigma(t) - t$ is the graininess.
- $\kappa(\mathbb{T})$ is the set $\mathbb{T}$ with its maximum removed if the maximum exists, and $\mathbb{T}$ otherwise. So $t \in \kappa(\mathbb{T})$ means $t$ is not a maximal point of $\mathbb{T}$.
- $t$ is **right-scattered** if $t < \sigma(t)$.
- $t$ is **right-dense** if $t < \sup \mathbb{T}$ and $\sigma(t) = t$.

The predicates $\mathrm{IsDeltaDifferentiableAt}$ and $\mathrm{IsDeltaDifferentiableAtSome}$ are not defined in the snippet. I am reading them as the usual Δ-differentiability notions: $f$ is Δ-differentiable at $t$ with derivative $L$, and $f$ is Δ-differentiable at $t$ for some $L \in \mathbb{R}$, respectively.

## Statement

**Theorem.** Let $\mathbb{T}$ be a time scale, let $f : \mathbb{T} \to \mathbb{R}$, and let $t \in \kappa(\mathbb{T})$. Then the following hold.

1. If $f$ is Δ-differentiable at $t$ for some $L \in \mathbb{R}$, then $f$ is continuous at $t$.

2. If $f$ is continuous at $t$ and $t$ is right-scattered, then $f$ is Δ-differentiable at $t$ with derivative
$$\frac{f(\sigma(t)) - f(t)}{\mu(t)}.$$

3. If $t$ is right-dense, then both of the following hold.

   (a) $f$ is Δ-differentiable at $t$ for some $L \in \mathbb{R}$ if and only if the limit
   $$\lim_{\substack{s \to t \\ s \in \mathbb{T},\ s \neq t}} \frac{f(t) - f(s)}{t - s}$$
   exists and is a real number.

   (b) For every $L \in \mathbb{R}$, if $f$ is Δ-differentiable at $t$ with derivative $L$, then
   $$\lim_{\substack{s \to t \\ s \in \mathbb{T},\ s \neq t}} \frac{f(t) - f(s)}{t - s} = L.$$

4. For every $L \in \mathbb{R}$, if $f$ is Δ-differentiable at $t$ with derivative $L$, then
$$f(\sigma(t)) = f(t) + \mu(t)\, L.$$

In the limits in part 3, $s$ ranges over $\mathbb{T} \setminus \{t\}$, and the limit is taken in $\mathbb{R}$ as $s \to t$ within that set.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

The two statements agree on objects, hypotheses, and conclusions. Statement B only makes explicit what A leaves implicit: "for some L" is the same as "Δ-differentiable at t", and A's biconditional in (iii) is split into 3(a) (the iff) and 3(b) (the derivative equals the limit). The limit is over s in T with s ≠ t in both, and part 2 and part 4 match. The one difference is the presence of the derivative-value identity in 3(b), which A states as "in this case" within (iii), so it is not an extra claim.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
open Set Filter
open scoped Topology Classical

namespace TimeScale

/-- A left-scattered maximum of a time scale. -/
def IsLeftScatteredMax (T : Set ℝ) (m : ℝ) : Prop :=
  IsGreatest T m ∧ ∃ δ : ℝ, 0 < δ ∧ ∀ s ∈ T, s < m → m - δ < s → False

/-- The set `T^κ`: the time scale with its left-scattered maximum removed. -/
def kappa (T : Set ℝ) : Set ℝ :=
  T \ {m | IsLeftScatteredMax T m}

/-- The forward jump operator. -/
noncomputable def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s | s ∈ T ∧ t < s} else t

/-- The backward jump operator. -/
noncomputable def rho (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, s < t then sSup {s | s ∈ T ∧ s < t} else t

/-- The graininess function `μ(t) = σ(t) - t`. -/
noncomputable def mu (T : Set ℝ) (t : ℝ) : ℝ :=
  sigma T t - t

/-- A right-scattered point. -/
def RightScattered (T : Set ℝ) (t : ℝ) : Prop :=
  t < sigma T t

/-- A right-dense point. -/
def RightDense (T : Set ℝ) (t : ℝ) : Prop :=
  t < sSup T ∧ t = sigma T t

/-- The Hilger (delta) derivative of `f` at `t`, with value `d`. -/
def HasDeltaDerivAt (T : Set ℝ) (f : ℝ → ℝ) (t d : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
    ∀ s : ℝ, s ∈ T → |s - t| < δ →
      |(f (sigma T t) - f s) - d * (sigma T t - s)| ≤ ε * |sigma T t - s|

/-- Delta differentiability at a point. -/
def DeltaDifferentiableAt (T : Set ℝ) (f : ℝ → ℝ) (t : ℝ) : Prop :=
  ∃ d : ℝ, HasDeltaDerivAt T f t d

/-- The delta derivative, chosen arbitrarily when it exists. -/
noncomputable def deltaDeriv (T : Set ℝ) (f : ℝ → ℝ) (t : ℝ) : ℝ :=
  if h : DeltaDifferentiableAt T f t then Classical.choose h else 0

/-- Theorem 1.16: basic properties of the delta derivative. -/
theorem timeScale_delta_derivative_properties
    {T : Set ℝ} {f : ℝ → ℝ} {t : ℝ} (ht : t ∈ kappa T) :
    (DeltaDifferentiableAt T f t → ContinuousWithinAt f T t) ∧
    (ContinuousWithinAt f T t → RightScattered T t →
      DeltaDifferentiableAt T f t ∧
      deltaDeriv T f t = (f (sigma T t) - f t) / mu T t) ∧
    (RightDense T t →
      (DeltaDifferentiableAt T f t ↔
        ∃ L : ℝ, Tendsto (fun s : ℝ => (f t - f s) / (t - s)) (𝓝[T] t) (𝓝 L)) ∧
      (∀ L : ℝ, Tendsto (fun s : ℝ => (f t - f s) / (t - s)) (𝓝[T] t) (𝓝 L) →
        deltaDeriv T f t = L)) ∧
    (DeltaDifferentiableAt T f t →
      f (sigma T t) = f t + mu T t * deltaDeriv T f t) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
**Setting.** Let $T \subseteq \mathbb{R}$ be a set (a time scale in the informal sense), and let $f : \mathbb{R} \to \mathbb{R}$ and $t \in \mathbb{R}$. The definitions used are:

- **Left-scattered maximum.** $m$ is a left-scattered maximum of $T$ if $m = \max T$ and there exists $\delta > 0$ such that no $s \in T$ satisfies $m - \delta < s < m$.
- **$T^\kappa$.** $\kappa(T) = T \setminus \{m : m \text{ is a left-scattered maximum of } T\}$.
- **Forward jump.** $\sigma(t) = \inf\{s \in T : s > t\}$ if there is some $s \in T$ with $s > t$; otherwise $\sigma(t) = t$.
- **Graininess.** $\mu(t) = \sigma(t) - t$.
- **Right-scattered.** $t$ is right-scattered if $t < \sigma(t)$.
- **Right-dense.** $t$ is right-dense if $t < \sup T$ and $\sigma(t) = t$.
- **Delta derivative.** $f$ has delta derivative $d$ at $t$, written $\mathrm{HasDeltaDerivAt}(T, f, t, d)$, if for every $\varepsilon > 0$ there exists $\delta > 0$ such that for all $s \in T$ with $|s - t| < \delta$,
$$\bigl|(f(\sigma(t)) - f(s)) - d\,(\sigma(t) - s)\bigr| \le \varepsilon\,|\sigma(t) - s|.$$
- **Delta differentiable.** $f$ is delta differentiable at $t$ if some $d \in \mathbb{R}$ satisfies the above.
- **deltaDeriv.** $f^{\Delta}(t)$ is a chosen value $d$ when $f$ is delta differentiable at $t$, and $0$ otherwise. It is only meaningful as a derivative when differentiability holds.

**Theorem 1.16 (basic properties of the delta derivative).** Let $T \subseteq \mathbb{R}$, $f : \mathbb{R} \to \mathbb{R}$, and let $t \in \kappa(T)$, i.e. $t \in T$ and $t$ is not a left-scattered maximum of $T$. Then:

1. If $f$ is delta differentiable at $t$, then $f$ is continuous at $t$ relative to $T$.

2. If $f$ is continuous at $t$ relative to $T$ and $t$ is right-scattered, then $f$ is delta differentiable at $t$ and
$$f^{\Delta}(t) = \frac{f(\sigma(t)) - f(t)}{\mu(t)}.$$

3. If $t$ is right-dense, then:
   - (a) $f$ is delta differentiable at $t$ if and only if there exists $L \in \mathbb{R}$ such that
   $$\lim_{s \to t,\ s \in T} \frac{f(t) - f(s)}{t - s} = L.$$
   - (b) For every $L \in \mathbb{R}$ such that $\displaystyle\lim_{s \to t,\ s \in T} \frac{f(t) - f(s)}{t - s} = L$, we have $f^{\Delta}(t) = L$.

4. If $f$ is delta differentiable at $t$, then
$$f(\sigma(t)) = f(t) + \mu(t)\, f^{\Delta}(t).$$

Here the limits are taken along the filter $\mathcal{N}[T]\,t$, the neighbourhood filter of $t$ within $T$.

**Remarks on the formalization.**
- The statement is a conjunction of four claims, and claim 3 is itself a conjunction of two implications, with (a) and (b) both conditioned on $t$ being right-dense.
- The hypothesis $\mathrm{ht} : t \in \kappa(T)$ is the only standing assumption. The other conditions (continuity, right-scatteredness, right-density, differentiability) appear as antecedents of the individual claims.
- The Lean convention $\sup T = 0$ for unbounded $T$ and $\inf \emptyset = 0$ / $\sup \emptyset = 0$ affects the definitions only in edge cases. In claim 3, right-density is only used via $t < \sup T$, so the stated hypotheses should be read with these conventions in mind.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

The Lean statement is not fully equivalent to Statement A. Claims 1, 2 and 4 match the standard results, and the definition of `HasDeltaDerivAt` agrees with the usual one. The mismatch is in claim 3. Lean uses the convention $\sup T = 0$ for unbounded $T$, so for unbounded $T$ the Lean hypothesis $t < \sup T$ forces $t < 0$. Right-dense points $t \ge 0$ of an unbounded time scale are therefore excluded, and claim 3 becomes vacuous there, while Statement A applies to them. This makes the Lean conclusion weaker in that case.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | failed to synthesize instance of type class ×3 | 5 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
open Set Filter
open scoped Topology

namespace TimeScale

/-- A left-scattered maximum of a time scale. -/
def IsLeftScatteredMax (T : Set ℝ) (m : ℝ) : Prop :=
  IsGreatest T m ∧ ∃ δ : ℝ, 0 < δ ∧ ∀ s ∈ T, s < m → m - δ < s → False

/-- The set `T^κ`: the time scale with its left-scattered maximum removed. -/
def kappa (T : Set ℝ) : Set ℝ :=
  T \ {m | IsLeftScatteredMax T m}

/-- The forward jump operator. -/
def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s | s ∈ T ∧ t < s} else t

/-- The backward jump operator. -/
def rho (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, s < t then sSup {s | s ∈ T ∧ s < t} else t

/-- The graininess function `μ(t) = σ(t) - t`. -/
def mu (T : Set ℝ) (t : ℝ) : ℝ :=
  sigma T t - t

/-- A right-scattered point. -/
def RightScattered (T : Set ℝ) (t : ℝ) : Prop :=
  t < sigma T t

/-- A right-dense point. -/
def RightDense (T : Set ℝ) (t : ℝ) : Prop :=
  t < sSup T ∧ t = sigma T t

/-- The Hilger (delta) derivative of `f` at `t`, with value `d`. -/
def HasDeltaDerivAt (T : Set ℝ) (f : ℝ → ℝ) (t d : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
    ∀ s : ℝ, s ∈ T → |s - t| < δ →
      |(f (sigma T t) - f s) - d * (sigma T t - s)| ≤ ε * |sigma T t - s|

/-- Delta differentiability at a point. -/
def DeltaDifferentiableAt (T : Set ℝ) (f : ℝ → ℝ) (t : ℝ) : Prop :=
  ∃ d : ℝ, HasDeltaDerivAt T f t d

/-- The delta derivative, chosen arbitrarily when it exists. -/
noncomputable def deltaDeriv (T : Set ℝ) (f : ℝ → ℝ) (t : ℝ) : ℝ :=
  if h : DeltaDifferentiableAt T f t then Classical.choose h else 0

/-- Theorem 1.16: basic properties of the delta derivative. -/
theorem timeScale_delta_derivative_properties
    {T : Set ℝ} {f : ℝ → ℝ} {t : ℝ} (ht : t ∈ kappa T) :
    (DeltaDifferentiableAt T f t → ContinuousWithinAt f T t) ∧
    (ContinuousWithinAt f T t → RightScattered T t →
      DeltaDifferentiableAt T f t ∧
      deltaDeriv T f t = (f (sigma T t) - f t) / mu T t) ∧
    (RightDense T t →
      (DeltaDifferentiableAt T f t ↔
        ∃ L : ℝ, Tendsto (fun s : ℝ => (f t - f s) / (t - s)) (𝓝[T] t) (𝓝 L)) ∧
      (∀ L : ℝ, Tendsto (fun s : ℝ => (f t - f s) / (t - s)) (𝓝[T] t) (𝓝 L) →
        deltaDeriv T f t = L)) ∧
    (DeltaDifferentiableAt T f t →
      f (sigma T t) = f t + mu T t * deltaDeriv T f t) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 16, col 2:
failed to synthesize instance of type class
  Decidable (∃ s ∈ T, t < s)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 20, col 2:
failed to synthesize instance of type class
  Decidable (∃ s ∈ T, s < t)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 46, col 2:
failed to synthesize instance of type class
  Decidable (DeltaDifferentiableAt T f t)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

- loogle `time scale` → (no hits) · error: Unknown identifier `time`

- loogle `"Hilger"` → (no hits)

- leansearch `time scale delta derivative Hilger derivative` → `Differential.logDeriv`, `HasFDerivAt`, `fwdDiff_aux.fwdDiffₗ`, `deriv.star`, `deriv`, `HasDerivAt.deriv`, `Differential.deriv`, `Polynomial.hasseDeriv_one` (dropped 1)

- loogle `IsGreatest` → `IsGreatest`, `isGreatest_Iic`, `IsGreatest.nonempty`, `isGreatest_singleton`, `isGreatest_univ_iff`, `IsGreatest.bddAbove`, `IsGreatest.isLUB`, `isGreatest_Icc` (dropped 2)

- loogle `ContinuousWithinAt` → `ContinuousWithinAt`, `continuousWithinAt_id`, `continuousWithinAt_const`, `continuousWithinAt_singleton`, `Continuous.continuousWithinAt`, `continuousWithinAt_univ`, `ContinuousAt.continuousWithinAt`, `continuousWithinAt_of_not_accPt`

</details>

<details>
<summary>attempt 2</summary>

```lean
open Set Filter
open scoped Topology Classical

namespace TimeScale

/-- A left-scattered maximum of a time scale. -/
def IsLeftScatteredMax (T : Set ℝ) (m : ℝ) : Prop :=
  IsGreatest T m ∧ ∃ δ : ℝ, 0 < δ ∧ ∀ s ∈ T, s < m → m - δ < s → False

/-- The set `T^κ`: the time scale with its left-scattered maximum removed. -/
def kappa (T : Set ℝ) : Set ℝ :=
  T \ {m | IsLeftScatteredMax T m}

/-- The forward jump operator. -/
noncomputable def sigma (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, t < s then sInf {s | s ∈ T ∧ t < s} else t

/-- The backward jump operator. -/
noncomputable def rho (T : Set ℝ) (t : ℝ) : ℝ :=
  if h : ∃ s ∈ T, s < t then sSup {s | s ∈ T ∧ s < t} else t

/-- The graininess function `μ(t) = σ(t) - t`. -/
noncomputable def mu (T : Set ℝ) (t : ℝ) : ℝ :=
  sigma T t - t

/-- A right-scattered point. -/
def RightScattered (T : Set ℝ) (t : ℝ) : Prop :=
  t < sigma T t

/-- A right-dense point. -/
def RightDense (T : Set ℝ) (t : ℝ) : Prop :=
  t < sSup T ∧ t = sigma T t

/-- The Hilger (delta) derivative of `f` at `t`, with value `d`. -/
def HasDeltaDerivAt (T : Set ℝ) (f : ℝ → ℝ) (t d : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
    ∀ s : ℝ, s ∈ T → |s - t| < δ →
      |(f (sigma T t) - f s) - d * (sigma T t - s)| ≤ ε * |sigma T t - s|

/-- Delta differentiability at a point. -/
def DeltaDifferentiableAt (T : Set ℝ) (f : ℝ → ℝ) (t : ℝ) : Prop :=
  ∃ d : ℝ, HasDeltaDerivAt T f t d

/-- The delta derivative, chosen arbitrarily when it exists. -/
noncomputable def deltaDeriv (T : Set ℝ) (f : ℝ → ℝ) (t : ℝ) : ℝ :=
  if h : DeltaDifferentiableAt T f t then Classical.choose h else 0

/-- Theorem 1.16: basic properties of the delta derivative. -/
theorem timeScale_delta_derivative_properties
    {T : Set ℝ} {f : ℝ → ℝ} {t : ℝ} (ht : t ∈ kappa T) :
    (DeltaDifferentiableAt T f t → ContinuousWithinAt f T t) ∧
    (ContinuousWithinAt f T t → RightScattered T t →
      DeltaDifferentiableAt T f t ∧
      deltaDeriv T f t = (f (sigma T t) - f t) / mu T t) ∧
    (RightDense T t →
      (DeltaDifferentiableAt T f t ↔
        ∃ L : ℝ, Tendsto (fun s : ℝ => (f t - f s) / (t - s)) (𝓝[T] t) (𝓝 L)) ∧
      (∀ L : ℝ, Tendsto (fun s : ℝ => (f t - f s) / (t - s)) (𝓝[T] t) (𝓝 L) →
        deltaDeriv T f t = L)) ∧
    (DeltaDifferentiableAt T f t →
      f (sigma T t) = f t + mu T t * deltaDeriv T f t) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line 16, col 5:
Variable name `h` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 20, col 5:
Variable name `h` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 49, col 8:
declaration uses `sorry`
```

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

def IsRightScattered (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < (T.sigma t : ℝ)

def IsRightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

noncomputable def mu (T : TimeScale) (t : T.carrier) : ℝ :=
  (T.sigma t : ℝ) - (t : ℝ)

theorem delta_derivative_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → IsRightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / mu T t)) ∧
    (IsRightDense T t →
      ((IsDeltaDifferentiableAtSome T f t) ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (nhds L)) ∧
      (∀ (h : IsDeltaDifferentiableAtSome T f t) (L : ℝ),
        Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (nhds L) →
        deltaDerivative T f t h = L)) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + mu T t * L) := by
  sorry

end TimeScale
```

CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Setting.** Let $\mathbb{T}$ be a time scale (a nonempty closed subset of $\mathbb{R}$), with forward jump operator $\sigma:\mathbb{T}\to\mathbb{T}$, graininess $\mu(t)=\sigma(t)-t$, and $\mathbb{T}^\kappa$ the set $\kappa$ of $\kappa$-points of $\mathbb{T}$. Let $f:\mathbb{T}\to\mathbb{R}$ and $t\in\mathbb{T}^\kappa$.

Here $t$ is right-scattered when $t<\sigma(t)$, and right-dense when $\sigma(t)=t$. The mean-value-type quotient is taken in $\mathbb{R}$, and $\mu(t)=\sigma(t)-t$ is the graininess.

(The Lean snippet uses $\mathrm{IsDeltaDifferentiableAtSome}$, $\mathrm{IsDeltaDifferentiableAt}$, $\mathrm{deltaDerivative}$ and $\mathrm{kappa}$ without defining them. I have assumed their standard meanings: $\Delta$-differentiability at $t$ means $\Delta$-differentiability in the time-scale sense, with the second argument of $\mathrm{IsDeltaDifferentiableAt}$ being the candidate derivative value.)

**Statement.** For every $t\in\mathbb{T}^\kappa$, the following three conditions hold.

1. **(Differentiability implies continuity.)** If $f$ is $\Delta$-differentiable at $t$ for some value, then $f$ is continuous at $t$ (relative to $\mathbb{T}$).

2. **(Continuity and right-scattering give differentiability.)** If $f$ is continuous at $t$ and $t$ is right-scattered, then $f$ is $\Delta$-differentiable at $t$ with derivative value
$$\frac{f(\sigma(t))-f(t)}{\mu(t)}.$$

3. **(Right-dense case.)** If $t$ is right-dense, then both of the following hold.

   (a) $f$ is $\Delta$-differentiable at $t$ for some value if and only if there exists $L\in\mathbb{R}$ such that
   $$\lim_{\substack{s\to t\\ s\in\mathbb{T},\ s\neq t}} \frac{f(t)-f(s)}{t-s} = L.$$

   (b) For every proof $h$ that $f$ is $\Delta$-differentiable at $t$ for some value, and for every $L\in\mathbb{R}$ such that
   $$\lim_{\substack{s\to t\\ s\in\mathbb{T},\ s\neq t}} \frac{f(t)-f(s)}{t-s} = L,$$
   the $\Delta$-derivative of $f$ at $t$ (as given by $h$) equals $L$.

4. **(Derivative value at a right-dense or scattered point.)** For every $L\in\mathbb{R}$, if $f$ is $\Delta$-differentiable at $t$ with derivative value $L$, then
$$f(\sigma(t)) = f(t)+\mu(t)\,L.$$

In the Lean statement, the three top-level conjuncts are joined by $\wedge$, and the third conjunct is itself a conjunction of (a) and (b). The limits are taken along the filter $\mathrm{nhdsWithin}\,t\,(\{t\}^c)$ on $\mathbb{T}$, i.e. as $s\to t$ with $s\in\mathbb{T}$ and $s\neq t$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

The four items line up. The Lean item 3(b) (uniqueness of the derivative value at right-dense points) is not in Statement A as written, but it follows from A's item (iii): when the limit exists, that limit equals $f^{\Delta}(t)$, so any $\Delta$-derivative value must equal $L$. It is therefore a consequence rather than a change in content.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | unexpected token '≠'; expected ':' or term | 0 |
| 2 | ✘ | ✘ | ✘ | Function expected at ×2 | 0 |
| 3 | ✘ | ✘ | ✘ | Function expected at ×2 | 0 |
| 4 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

def IsRightScattered (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < (T.sigma t : ℝ)

def IsRightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

noncomputable def mu (T : TimeScale) (t : T.carrier) : ℝ :=
  (T.sigma t : ℝ) - (t : ℝ)

theorem delta_derivative_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → IsRightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / mu T t)) ∧
    (IsRightDense T t →
      ((IsDeltaDifferentiableAtSome T f t) ↔
        ∃ L : ℝ, Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (𝓝[≠] t) (𝓝 L)) ∧
      (∀ (h : IsDeltaDifferentiableAtSome T f t) (L : ℝ),
        Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (𝓝[≠] t) (𝓝 L) →
        deltaDerivative T f t h = L)) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + mu T t * L) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 22, col 14:
unexpected token '≠'; expected ':' or term
```

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

def IsRightScattered (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < (T.sigma t : ℝ)

def IsRightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

noncomputable def mu (T : TimeScale) (t : T.carrier) : ℝ :=
  (T.sigma t : ℝ) - (t : ℝ)

theorem delta_derivative_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → IsRightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / mu T t)) ∧
    (IsRightDense T t →
      ((IsDeltaDifferentiableAtSome T f t) ↔
        ∃ L : ℝ, Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (𝓝 L)) ∧
      (∀ (h : IsDeltaDifferentiableAtSome T f t) (L : ℝ),
        Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (𝓝 L) →
        deltaDerivative T f t h = L)) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + mu T t * L) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 20, col 17:
Function expected at
  Tendsto
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))

Hint: The identifier `Tendsto` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 24, col 8:
Function expected at
  Tendsto
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))

Hint: The identifier `Tendsto` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

def IsRightScattered (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < (T.sigma t : ℝ)

def IsRightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

noncomputable def mu (T : TimeScale) (t : T.carrier) : ℝ :=
  (T.sigma t : ℝ) - (t : ℝ)

theorem delta_derivative_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → IsRightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / mu T t)) ∧
    (IsRightDense T t →
      ((IsDeltaDifferentiableAtSome T f t) ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (𝓝 L)) ∧
      (∀ (h : IsDeltaDifferentiableAtSome T f t) (L : ℝ),
        Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (𝓝 L) →
        deltaDerivative T f t h = L)) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + mu T t * L) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 22, col 49:
Function expected at
  𝓝
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  L

Hint: The identifier `𝓝` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 26, col 49:
Function expected at
  𝓝
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  L

Hint: The identifier `𝓝` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

def IsRightScattered (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) < (T.sigma t : ℝ)

def IsRightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

noncomputable def mu (T : TimeScale) (t : T.carrier) : ℝ :=
  (T.sigma t : ℝ) - (t : ℝ)

theorem delta_derivative_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → IsRightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / mu T t)) ∧
    (IsRightDense T t →
      ((IsDeltaDifferentiableAtSome T f t) ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (nhds L)) ∧
      (∀ (h : IsDeltaDifferentiableAtSome T f t) (L : ℝ),
        Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t ({t}ᶜ : Set T.carrier)) (nhds L) →
        deltaDerivative T f t h = L)) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + mu T t * L) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -69, col 8:
declaration uses `sorry`

warning at line 12, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **Semantic-Type** |
| outcome as logged | Partial Structural | semantic_type |
| status / stop reason | success / success | success / success |
| attempts | skeleton 1, goals 1 (1 solved) | 3 |
| cost | $0.14053 | $0.15364 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✘ |
| uses sorry | ✘ |
| axioms | — |
| errors (distinct) | Unknown constant `delta_differentiable_properties` |

```lean
namespace TimeScale

private lemma abs_add_real_aux (a b : ℝ) : |a + b| ≤ |a| + |b| := by
  rw [abs_le]
  constructor <;> linarith [neg_abs_le a, neg_abs_le b, le_abs_self a, le_abs_self b]

private lemma continuousAt_of_deltaDifferentiableAt (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hL : IsDeltaDifferentiableAt T f t L) :
    ContinuousAt f t := by
  rw [Metric.continuousAt_iff]
  intro ε hε
  let μ : ℝ := T.mu t
  let C : ℝ := |μ| + 1
  have hCpos : 0 < C := by dsimp [C]; positivity
  let ε' : ℝ := min 1 (ε / (8 * C))
  have hε'pos : 0 < ε' := by
    apply lt_min one_pos
    exact div_pos hε (by positivity)
  obtain ⟨δ', hδ'pos, hδ'⟩ := hL.2 ε' hε'pos
  let δ : ℝ := min δ' (min (ε / (4 * (|L| + 1))) 1)
  have hδpos : 0 < δ := by
    apply lt_min hδ'pos
    apply lt_min
    · exact div_pos hε (by positivity)
    · norm_num
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  rw [Subtype.dist_eq, Real.dist_eq] at hs
  have hsδ' : |(s : ℝ) - (t : ℝ)| < δ' := by
    exact lt_of_lt_of_le hs (by dsimp [δ]; exact min_le_left _ _)
  have hineq := hδ' s hsδ'
  have hineq_t := hδ' t (by simpa using hδ'pos)
  let A_s : ℝ := (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))
  let A_t : ℝ := (f (T.sigma t) - f t) - L * ((T.sigma t : ℝ) - (t : ℝ))
  have hA_s : |A_s| ≤ ε' * |(T.sigma t : ℝ) - (s : ℝ)| := by
    dsimp [A_s]
    exact hineq
  have hA_t : |A_t| ≤ ε' * |μ| := by
    dsimp [A_t, μ]
    simpa [TimeScale.mu] using hineq_t
  have htri : |A_s - A_t| ≤ |A_s| + |A_t| := by
    have := abs_add_real_aux A_s (-A_t)
    simpa [sub_eq_add_neg, abs_neg] using this
  have hsig : |(T.sigma t : ℝ) - (s : ℝ)| ≤ |μ| + |(s : ℝ) - (t : ℝ)| := by
    have hEq : (T.sigma t : ℝ) - (s : ℝ) = μ + ((t : ℝ) - (s : ℝ)) := by
      dsimp [μ, TimeScale.mu]
      ring
    rw [hEq]
    calc
      |μ + ((t : ℝ) - (s : ℝ))| ≤ |μ| + |(t : ℝ) - (s : ℝ)| :=
        abs_add_real_aux _ _
      _ = |μ| + |(s : ℝ) - (t : ℝ)| := by rw [abs_sub_comm]
  have hA_bound : |A_s - A_t| ≤
      ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| := by
    calc
      |A_s - A_t| ≤ |A_s| + |A_t| := htri
      _ ≤ ε' * |(T.sigma t : ℝ) - (s : ℝ)| + ε' * |μ| :=
        add_le_add hA_s hA_t
      _ ≤ ε' * (|μ| + |(s : ℝ) - (t : ℝ)|) + ε' * |μ| := by
        have := mul_le_mul_of_nonneg_left hsig (le_of_lt hε'pos)
        linarith
      _ = ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| := by ring
  have hFinal : |f s - f t| ≤
      ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| +
        |L| * |(s : ℝ) - (t : ℝ)| := by
    have hdecomp : f s - f t = -(A_s - A_t) + L * ((s : ℝ) - (t : ℝ)) := by
      dsimp [A_s, A_t]
      ring
    calc
      |f s - f t| = |-(A_s - A_t) + L * ((s : ℝ) - (t : ℝ))| := by
        rw [hdecomp]
      _ ≤ |-(A_s - A_t)| + |L * ((s : ℝ) - (t : ℝ))| :=
        abs_add_real_aux _ _
      _ = |A_s - A_t| + |L| * |(s : ℝ) - (t : ℝ)| := by
        rw [abs_neg, abs_mul]
      _ ≤ (ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ|) +
            |L| * |(s : ℝ) - (t : ℝ)| := by
        linarith [hA_bound]
      _ = ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| +
            |L| * |(s : ℝ) - (t : ℝ)| := by ring
  have hε'le1 : ε' ≤ 1 := min_le_left _ _
  have hδle : δ ≤ ε / (4 * (|L| + 1)) := by
    dsimp [δ]
    exact le_trans (min_le_right _ _) (min_le_left _ _)
  have hst_lt : |(s : ℝ) - (t : ℝ)| < ε / (4 * (|L| + 1)) :=
    lt_of_lt_of_le hs hδle
  have hBound1 : ε' * |(s : ℝ) - (t : ℝ)| ≤ ε / 4 := by
    calc
      ε' * |(s : ℝ) - (t : ℝ)| ≤ 1 * |(s : ℝ) - (t : ℝ)| :=
        mul_le_mul_of_nonneg_right hε'le1 (abs_nonneg _)
      _ = |(s : ℝ) - (t : ℝ)| := one_mul _
      _ ≤ ε / (4 * (|L| + 1)) := le_of_lt hst_lt
      _ ≤ ε / 4 := by
        have hdenpos : 0 < 4 * (|L| + 1) := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg L, le_of_lt hε]
  have hε'le2 : ε' ≤ ε / (8 * C) := min_le_right _ _
  have hBound2 : 2 * ε' * |μ| ≤ ε / 4 := by
    calc
      2 * ε' * |μ| ≤ 2 * (ε / (8 * C)) * |μ| := by
        apply mul_le_mul_of_nonneg_right
        · exact mul_le_mul_of_nonneg_left hε'le2 (by norm_num)
        · exact abs_nonneg μ
      _ = ε * |μ| / (4 * C) := by
        have hCne : C ≠ 0 := ne_of_gt hCpos
        field_simp [hCne]
        ring
      _ ≤ ε / 4 := by
        have hdenpos : 0 < 4 * C := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg μ, hCpos, le_of_lt hε]
  have hBound3 : |L| * |(s : ℝ) - (t : ℝ)| ≤ ε / 4 := by
    calc
      |L| * |(s : ℝ) - (t : ℝ)| ≤ |L| * (ε / (4 * (|L| + 1))) :=
        mul_le_mul_of_nonneg_left (le_of_lt hst_lt) (abs_nonneg L)
      _ = (|L| * ε) / (4 * (|L| + 1)) := by ring
      _ ≤ ε / 4 := by
        have hdenpos : 0 < 4 * (|L| + 1) := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg L, le_of_lt hε]
  have hTotal : |f s - f t| ≤ 3 * ε / 4 := by
    calc
      |f s - f t| ≤ ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| +
          |L| * |(s : ℝ) - (t : ℝ)| := hFinal
      _ ≤ ε / 4 + ε / 4 + ε / 4 := by
        linarith [hBound1, hBound2, hBound3]
      _ = 3 * ε / 4 := by ring
  have hlt : 3 * ε / 4 < ε := by nlinarith [hε]
  rw [Real.dist_eq]
  exact lt_of_le_of_lt hTotal hlt

private lemma deltaDifferentiableAt_of_continuousAt_rightScattered
    (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) (hκ : t ∈ kappa T)
    (hcont : ContinuousAt f t) (hrs : RightScattered T t) :
    IsDeltaDifferentiableAt T f t ((f (T.sigma t) - f t) / T.mu t) := by
  have hμpos : 0 < T.mu t := by
    dsimp [TimeScale.mu]
    exact sub_pos.mpr hrs
  let L : ℝ := (f (T.sigma t) - f t) / T.mu t
  change IsDeltaDifferentiableAt T f t L
  refine ⟨hκ, ?_⟩
  intro ε hε
  have hLμ : L * T.mu t = f (T.sigma t) - f t := by
    dsimp [L]
    field_simp [ne_of_gt hμpos]
  have hεμ4 : 0 < ε * T.mu t / 4 := by positivity
  obtain ⟨δ1, hδ1pos, hδ1⟩ :=
    (Metric.continuousAt_iff.mp hcont) (ε * T.mu t / 4) hεμ4
  let δ2 : ℝ := ε * T.mu t / (4 * (|L| + 1))
  have hδ2pos : 0 < δ2 := by
    apply div_pos
    · positivity
    · positivity
  let δ : ℝ := min (T.mu t / 2) (min δ1 δ2)
  have hδpos : 0 < δ := by
    apply lt_min
    · positivity
    · exact lt_min hδ1pos hδ2pos
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  have hst_half : |(s : ℝ) - (t : ℝ)| < T.mu t / 2 :=
    lt_of_lt_of_le hs (by dsimp [δ]; exact min_le_left _ _)
  have hstδ1_abs : |(s : ℝ) - (t : ℝ)| < δ1 :=
    lt_of_lt_of_le hs (by
      dsimp [δ]
      exact le_trans (min_le_right _ _) (min_le_left _ _))
  have hstδ1 : dist s t < δ1 := by
    rw [Subtype.dist_eq, Real.dist_eq]
    exact hstδ1_abs
  have hfs : |f s - f t| < ε * T.mu t / 4 := by
    have h := hδ1 hstδ1
    rw [Real.dist_eq] at h
    exact h
  have hstδ2 : |(s : ℝ) - (t : ℝ)| < δ2 :=
    lt_of_lt_of_le hs (by
      dsimp [δ]
      exact le_trans (min_le_right _ _) (min_le_right _ _))
  have hneg : -|(s : ℝ) - (t : ℝ)| ≤ (t : ℝ) - (s : ℝ) := by
    simpa [abs_sub_comm] using neg_abs_le ((t : ℝ) - (s : ℝ))
  have hsigpos : 0 < (T.sigma t : ℝ) - (s : ℝ) := by
    have h : (T.sigma t : ℝ) - (s : ℝ) =
        T.mu t + ((t : ℝ) - (s : ℝ)) := by
      dsimp [TimeScale.mu]
      ring
    rw [h]
    linarith
  have hsigt : T.mu t / 2 < |(T.sigma t : ℝ) - (s : ℝ)| := by
    rw [abs_of_pos hsigpos]
    have h : (T.sigma t : ℝ) - (s : ℝ) =
        T.mu t + ((t : ℝ) - (s : ℝ)) := by
      dsimp [TimeScale.mu]
      ring
    rw [h]
    linarith
  have hAeq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
      (f t - f s) - L * ((t : ℝ) - (s : ℝ)) := by
    calc
      _ = ((f (T.sigma t) - f t) + (f t - f s)) -
            L * ((T.sigma t : ℝ) - (s : ℝ)) := by ring
      _ = (L * T.mu t + (f t - f s)) -
            L * ((T.sigma t : ℝ) - (s : ℝ)) := by rw [hLμ]
      _ = (f t - f s) - L * ((t : ℝ) - (s : ℝ)) := by
        dsimp [TimeScale.mu]
        ring
  have hineq : |(f (T.sigma t) - f s) -
      L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
      |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := by
    rw [hAeq]
    calc
      |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| =
          |(f t - f s) + (-(L * ((t : ℝ) - (s : ℝ))))| := by
        rw [sub_eq_add_neg]
      _ ≤ |f t - f s| + |-(L * ((t : ℝ) - (s : ℝ)))| :=
        abs_add_real_aux _ _
      _ = |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := by
        rw [abs_neg, abs_mul]
  have hfs' : |f t - f s| < ε * T.mu t / 4 := by
    simpa [abs_sub_comm] using hfs
  have hLterm : |L| * |(t : ℝ) - (s : ℝ)| ≤ ε * T.mu t / 4 := by
    have hst : |(t : ℝ) - (s : ℝ)| < δ2 := by
      simpa [abs_sub_comm] using hstδ2
    calc
      |L| * |(t : ℝ) - (s : ℝ)| ≤ |L| * δ2 :=
        mul_le_mul_of_nonneg_left (le_of_lt hst) (abs_nonneg L)
      _ = (|L| * ε * T.mu t) / (4 * (|L| + 1)) := by
        dsimp [δ2]
        ring
      _ ≤ ε * T.mu t / 4 := by
        have hdenpos : 0 < 4 * (|L| + 1) := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg L, le_of_lt hε, le_of_lt hμpos]
  have hbound : |(f (T.sigma t) - f s) -
      L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
      ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    calc
      _ ≤ |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := hineq
      _ ≤ ε * T.mu t / 4 + ε * T.mu t / 4 := by
        linarith [le_of_lt hfs', hLterm]
      _ = ε * T.mu t / 2 := by ring
      _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
        calc ε * T.mu t / 2 = ε * (T.mu t / 2) := by ring
          _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| :=
            mul_le_mul_of_nonneg_left (le_of_lt hsigt) (le_of_lt hε)
  exact hbound

private lemma tendsto_ratio_of_deltaDifferentiableAt (T : TimeScale)
    (f : T.carrier → ℝ) (t : T.carrier) (L : ℝ) (hσ : T.sigma t = t)
    (hL : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  rw [Metric.tendsto_nhdsWithin_nhds]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  obtain ⟨δ, hδpos, hδ⟩ := hL.2 (ε / 2) hε2
  refine ⟨δ, hδpos, ?_⟩
  intro s hs hsδ
  have hst : s ≠ t := by
    simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hs
  have hsδ' : |(s : ℝ) - (t : ℝ)| < δ := by
    rw [Subtype.dist_eq, Real.dist_eq] at hsδ
    exact hsδ
  have hineq := hδ s hsδ'
  rw [hσ] at hineq
  have hts_ne : (t : ℝ) - (s : ℝ) ≠ 0 := by
    intro h
    have hts : (t : ℝ) = (s : ℝ) := sub_eq_zero.mp h
    exact hst (Subtype.ext hts).symm
  rw [Real.dist_eq]
  have hdiv : (f t - f s) / ((t : ℝ) - (s : ℝ)) - L =
      ((f t - f s) - L * ((t : ℝ) - (s : ℝ))) /
        ((t : ℝ) - (s : ℝ)) := by
    field_simp [hts_ne] <;> ring
  rw [hdiv, abs_div]
  have hdenpos : 0 < |(t : ℝ) - (s : ℝ)| := abs_pos.mpr hts_ne
  calc
    |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| /
        |(t : ℝ) - (s : ℝ)|
        ≤ ((ε / 2) * |(t : ℝ) - (s : ℝ)|) /
            |(t : ℝ) - (s : ℝ)| := by
          exact div_le_div_of_nonneg_right hineq (abs_nonneg _)
    _ = ε / 2 := by
      field_simp [ne_of_gt hdenpos]
    _ < ε := by linarith

private lemma deltaDifferentiableAt_of_tendsto_ratio (T : TimeScale)
    (f : T.carrier → ℝ) (t : T.carrier) (L : ℝ) (hκ : t ∈ kappa T)
    (hσ : T.sigma t = t)
    (hlim : Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [Metric.tendsto_nhdsWithin_nhds] at hlim
  obtain ⟨δ, hδpos, hδ⟩ := hlim ε hε
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  by_cases hst : s = t
  · subst hst
    simp [hσ]
  · have hmem : s ∈ ({t} : Set T.carrier)ᶜ := by
      simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hst
    have hsδ : dist s t < δ := by
      rw [Subtype.dist_eq, Real.dist_eq]
      exact hs
    have hratio := hδ hmem hsδ
    rw [Real.dist_eq] at hratio
    have hts_ne : (t : ℝ) - (s : ℝ) ≠ 0 := by
      intro h
      have hts : (t : ℝ) = (s : ℝ) := sub_eq_zero.mp h
      exact hst (Subtype.ext hts).symm
    have hpos : 0 < |(t : ℝ) - (s : ℝ)| := abs_pos.mpr hts_ne
    have hdiv : (f t - f s) / ((t : ℝ) - (s : ℝ)) - L =
        ((f t - f s) - L * ((t : ℝ) - (s : ℝ))) /
          ((t : ℝ) - (s : ℝ)) := by
      field_simp [hts_ne] <;> ring
    rw [hdiv, abs_div] at hratio
    have hmul : |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| <
        ε * |(t : ℝ) - (s : ℝ)| :=
      (div_lt_iff₀ hpos).mp hratio
    rw [hσ]
    exact le_of_lt hmul

private lemma deltaDifferentiableAt_eq_sigma (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hL : IsDeltaDifferentiableAt T f t L) :
    f (T.sigma t) = f t + T.mu t * L := by
  have hX : |(f (T.sigma t) - f t) - L * T.mu t| = 0 := by
    apply le_antisymm
    · apply le_of_forall_pos_le_add
      intro η hη
      have hεpos : 0 < η / (|T.mu t| + 1) :=
        div_pos hη (by positivity)
      obtain ⟨δ, hδpos, hδ⟩ :=
        hL.2 (η / (|T.mu t| + 1)) hεpos
      have ht : |(t : ℝ) - (t : ℝ)| < δ := by simpa using hδpos
      have h := hδ t ht
      calc
        |(f (T.sigma t) - f t) - L * T.mu t|
            ≤ (η / (|T.mu t| + 1)) * |T.mu t| := by
          simpa [TimeScale.mu] using h
        _ ≤ η := by
          rw [div_mul_eq_mul_div]
          rw [div_le_iff₀ (by positivity : (0 : ℝ) < |T.mu t| + 1)]
          nlinarith [abs_nonneg (T.mu t), le_of_lt hη]
        _ = 0 + η := by ring
    · exact abs_nonneg _
  have hzero : (f (T.sigma t) - f t) - L * T.mu t = 0 :=
    abs_eq_zero.mp hX
  have hdiff : f (T.sigma t) - f t = L * T.mu t := by linarith
  calc
    f (T.sigma t) = f t + (f (T.sigma t) - f t) := by ring
    _ = f t + L * T.mu t := by rw [hdiff]
    _ = f t + T.mu t * L := by ring

theorem delta_differentiable_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → RightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / T.mu t)) ∧
    (RightDense T t →
      (IsDeltaDifferentiableAtSome T f t ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) ∧
      (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
        Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L))) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + T.mu t * L) := by
  constructor
  · intro h
    rcases h with ⟨L, hL⟩
    exact continuousAt_of_deltaDifferentiableAt T f t L hL
  · constructor
    · intro hcont hrs
      exact deltaDifferentiableAt_of_continuousAt_rightScattered T f t hκ hcont hrs
    · constructor
      · intro hd
        have hσ : T.sigma t = t := hd.2
        constructor
        · constructor
          · rintro ⟨L, hL⟩
            exact ⟨L, tendsto_ratio_of_deltaDifferentiableAt T f t L hσ hL⟩
          · rintro ⟨L, hlim⟩
            exact ⟨L, deltaDifferentiableAt_of_tendsto_ratio T f t L hκ hσ hlim⟩
        · intro L hL
          exact tendsto_ratio_of_deltaDifferentiableAt T f t L hσ hL
      · intro L hL
        exact deltaDifferentiableAt_eq_sigma T f t L hL

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Application type mismatch: The argument ×2; Tactic `rewrite` failed: Did not find an occurrence of the pattern ×4; Function expected at; Unknown identifier `abs_add` ×4; Tactic `apply` failed: could not unify the type of `add_le_add_right this ?m.997`; Type mismatch; Tactic `apply` failed: could not unify the type of `mul_le_mul_of_nonneg_left (le_of_lt hsig_gt) (le_of_lt hε)`; unsolved goals ×2; 'calc' expression has type | 8 |
| 2 | ✘ | ✘ | ✘ | No goals to be solved ×2; Type mismatch ×2 | 0 |
| 3 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

lemma continuousAt_of_deltaDifferentiableAt (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hL : IsDeltaDifferentiableAt T f t L) :
    ContinuousAt f t := by
  rw [Metric.continuousAt_iff]
  intro ε hε
  let ε' : ℝ := min 1 (ε / (8 * (|T.mu t| + 1)))
  have hε'pos : 0 < ε' := by
    apply lt_min one_pos
    apply div_pos hε
    positivity
  obtain ⟨δ', hδ'pos, hδ'⟩ := hL.2 ε' hε'pos
  let δ : ℝ := min δ' (min (ε / (4 * (|L| + 1))) 1)
  have hδpos : 0 < δ := by
    apply lt_min hδ'pos
    apply lt_min
    · apply div_pos hε
      positivity
    · norm_num
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  have hsabs : |(s : ℝ) - (t : ℝ)| < δ := by
    rw [Subtype.dist_eq, Real.dist_eq] at hs
    exact hs
  have hsδ' : |(s : ℝ) - (t : ℝ)| < δ' := by
    exact lt_of_lt_of_le hsabs (le_trans (min_le_right _ _) (min_le_left _ _))
  have hineq := hδ' s hsδ'
  have hineq_t := hδ' t (by simpa using hδ'pos)
  have h1 : |(f s - L * (s : ℝ)) - (f (T.sigma t) - L * (T.sigma t : ℝ))| ≤
      ε' * |(T.sigma t : ℝ) - (s : ℝ)| := by
    rw [abs_sub_comm]
    convert hineq using 2 <;> ring
  have h2 : |(f (T.sigma t) - L * (T.sigma t : ℝ)) - (f t - L * (t : ℝ))| ≤
      ε' * |T.mu t| := by
    rw [TimeScale.mu]
    convert hineq_t using 2 <;> ring
  have h3 : |(f s - L * (s : ℝ)) - (f t - L * (t : ℝ))| ≤
      ε' * |(T.sigma t : ℝ) - (s : ℝ)| + ε' * |T.mu t| := by
    calc
      _ ≤ |(f s - L * (s : ℝ)) - (f (T.sigma t) - L * (T.sigma t : ℝ))| +
          |(f (T.sigma t) - L * (T.sigma t : ℝ)) - (f t - L * (t : ℝ))| := by
        have : (f s - L * (s : ℝ)) - (f t - L * (t : ℝ)) =
            ((f s - L * (s : ℝ)) - (f (T.sigma t) - L * (T.sigma t : ℝ))) +
            ((f (T.sigma t) - L * (T.sigma t : ℝ)) - (f t - L * (t : ℝ))) := by ring
        rw [this]
        exact abs_add _ _
      _ ≤ ε' * |(T.sigma t : ℝ) - (s : ℝ)| + ε' * |T.mu t| := add_le_add h1 h2
  have h4 : |(T.sigma t : ℝ) - (s : ℝ)| ≤ |T.mu t| + |(s : ℝ) - (t : ℝ)| := by
    have : (T.sigma t : ℝ) - (s : ℝ) = T.mu t + ((t : ℝ) - (s : ℝ)) := by
      rw [TimeScale.mu]; ring
    rw [this]
    calc
      |T.mu t + ((t : ℝ) - (s : ℝ))| ≤ |T.mu t| + |(t : ℝ) - (s : ℝ)| := abs_add _ _
      _ = |T.mu t| + |(s : ℝ) - (t : ℝ)| := by rw [abs_sub_comm]
  have h5 : ε' * |(T.sigma t : ℝ) - (s : ℝ)| + ε' * |T.mu t| ≤
      ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |T.mu t| := by
    have := mul_le_mul_of_nonneg_left h4 (le_of_lt hε'pos)
    calc
      ε' * |(T.sigma t : ℝ) - (s : ℝ)| + ε' * |T.mu t| ≤
          ε' * (|T.mu t| + |(s : ℝ) - (t : ℝ)|) + ε' * |T.mu t| := by
        apply add_le_add_right this _
      _ = ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |T.mu t| := by ring
  have hB : |(f s - L * (s : ℝ)) - (f t - L * (t : ℝ))| ≤
      ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |T.mu t| := by
    calc
      _ ≤ ε' * |(T.sigma t : ℝ) - (s : ℝ)| + ε' * |T.mu t| := h3
      _ ≤ ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |T.mu t| := h5
  have hFinal : |f s - f t| ≤
      ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |T.mu t| + |L| * |(s : ℝ) - (t : ℝ)| := by
    have hdecomp : f s - f t =
        ((f s - L * (s : ℝ)) - (f t - L * (t : ℝ))) + L * ((s : ℝ) - (t : ℝ)) := by ring
    calc
      |f s - f t| = |((f s - L * (s : ℝ)) - (f t - L * (t : ℝ))) + L * ((s : ℝ) - (t : ℝ))| := by rw [hdecomp]
      _ ≤ |(f s - L * (s : ℝ)) - (f t - L * (t : ℝ))| + |L * ((s : ℝ) - (t : ℝ))| := abs_add _ _
      _ = |(f s - L * (s : ℝ)) - (f t - L * (t : ℝ))| + |L| * |(s : ℝ) - (t : ℝ)| := by rw [abs_mul]
      _ ≤ (ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |T.mu t|) + |L| * |(s : ℝ) - (t : ℝ)| := by
        exact add_le_add_right hB _
      _ = ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |T.mu t| + |L| * |(s : ℝ) - (t : ℝ)| := by ring
  have hBound1 : ε' * |(s : ℝ) - (t : ℝ)| ≤ ε / 4 := by
    have hε'le : ε' ≤ 1 := min_le_left _ _
    have hδle : δ ≤ ε / (4 * (|L| + 1)) := le_trans (min_le_right _ _) (min_le_left _ _)
    have hεdiv : ε / (4 * (|L| + 1)) ≤ ε / 4 := by
      rw [div_le_iff₀ (by positivity : (0 : ℝ) < 4 * (|L| + 1))]
      nlinarith [abs_nonneg L, le_of_lt hε]
    calc
      ε' * |(s : ℝ) - (t : ℝ)| ≤ 1 * |(s : ℝ) - (t : ℝ)| := mul_le_mul_of_nonneg_right hε'le (abs_nonneg _)
      _ = |(s : ℝ) - (t : ℝ)| := one_mul _
      _ < δ := hsabs
      _ ≤ ε / (4 * (|L| + 1)) := hδle
      _ ≤ ε / 4 := hεdiv
  have hBound2 : 2 * ε' * |T.mu t| ≤ ε / 4 := by
    have hε'le : ε' ≤ ε / (8 * (|T.mu t| + 1)) := min_le_right _ _
    have hμnonneg : 0 ≤ |T.mu t| := abs_nonneg _
    calc
      2 * ε' * |T.mu t| ≤ 2 * (ε / (8 * (|T.mu t| + 1))) * |T.mu t| := by
        apply mul_le_mul_of_nonneg_right
        · exact mul_le_mul_of_nonneg_left hε'le (by norm_num)
        · exact hμnonneg
      _ = (ε * |T.mu t|) / (4 * (|T.mu t| + 1)) := by ring_nf
      _ ≤ ε / 4 := by
        rw [div_le_iff₀ (by positivity : (0 : ℝ) < 4 * (|T.mu t| + 1))]
        nlinarith [hμnonneg, le_of_lt hε]
  have hBound3 : |L| * |(s : ℝ) - (t : ℝ)| ≤ ε / 4 := by
    have hδle : δ ≤ ε / (4 * (|L| + 1)) := le_trans (min_le_right _ _) (min_le_left _ _)
    calc
      |L| * |(s : ℝ) - (t : ℝ)| ≤ |L| * δ := mul_le_mul_of_nonneg_left (le_of_lt hsabs) (abs_nonneg L)
      _ ≤ |L| * (ε / (4 * (|L| + 1))) := mul_le_mul_of_nonneg_left hδle (abs_nonneg L)
      _ ≤ ε / 4 := by
        rw [mul_div_assoc]
        rw [div_le_iff₀ (by positivity : (0 : ℝ) < 4 * (|L| + 1))]
        nlinarith [abs_nonneg L, le_of_lt hε]
  have hTotal : |f s - f t| ≤ 3 * ε / 4 := by
    calc
      |f s - f t| ≤ ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |T.mu t| + |L| * |(s : ℝ) - (t : ℝ)| := hFinal
      _ ≤ ε / 4 + ε / 4 + ε / 4 := by
        apply add_le_add
        · exact add_le_add hBound1 hBound2
        · exact hBound3
      _ = 3 * ε / 4 := by ring
  have hlt : 3 * ε / 4 < ε := by nlinarith [hε]
  rw [Subtype.dist_eq, Real.dist_eq]
  exact lt_of_le_of_lt hTotal hlt

lemma deltaDifferentiableAt_of_continuousAt_rightScattered (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) (hcont : ContinuousAt f t)
    (hrs : RightScattered T t) :
    IsDeltaDifferentiableAt T f t ((f (T.sigma t) - f t) / T.mu t) := by
  have hμpos : 0 < T.mu t := by
    rw [TimeScale.mu]
    exact sub_pos.mpr hrs
  let L : ℝ := (f (T.sigma t) - f t) / T.mu t
  change IsDeltaDifferentiableAt T f t L
  refine ⟨hκ, ?_⟩
  intro ε hε
  have hLμ : L * T.mu t = f (T.sigma t) - f t := by
    dsimp [L]
    field_simp [hμpos.ne']
  have hεμ4 : 0 < ε * T.mu t / 4 := by positivity
  obtain ⟨δ1, hδ1pos, hδ1⟩ := (Metric.continuousAt_iff.mp hcont) (ε * T.mu t / 4) hεμ4
  let δ2 : ℝ := ε * T.mu t / (4 * (|L| + 1))
  have hδ2pos : 0 < δ2 := by
    apply div_pos
    · positivity
    · positivity
  let δ : ℝ := min (T.mu t / 2) (min δ1 δ2)
  have hδpos : 0 < δ := by
    apply lt_min
    · positivity
    · apply lt_min hδ1pos hδ2pos
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  have hsabs : |(s : ℝ) - (t : ℝ)| < δ := by
    rw [Subtype.dist_eq, Real.dist_eq] at hs
    exact hs
  have hsδ1 : dist s t < δ1 := by
    rw [Subtype.dist_eq, Real.dist_eq]
    exact lt_of_lt_of_le hsabs (le_trans (min_le_right _ _) (min_le_left _ _))
  have hfs : |f t - f s| < ε * T.mu t / 4 := by
    have := hδ1 s hsδ1
    rw [Subtype.dist_eq, Real.dist_eq] at this
    simpa [abs_sub_comm] using this
  have hts_lt : |(t : ℝ) - (s : ℝ)| < T.mu t / 2 := by
    rw [abs_sub_comm]
    exact lt_of_lt_of_le hsabs (min_le_left _ _)
  have htsδ2 : |(t : ℝ) - (s : ℝ)| < δ2 := by
    rw [abs_sub_comm]
    exact lt_of_lt_of_le hsabs (le_trans (min_le_right _ _) (min_le_right _ _))
  have hsig_pos : 0 < (T.sigma t : ℝ) - (s : ℝ) := by
    have h : (T.sigma t : ℝ) - (s : ℝ) = T.mu t + ((t : ℝ) - (s : ℝ)) := by
      rw [TimeScale.mu]; ring
    rw [h]
    linarith [neg_abs_le ((t : ℝ) - (s : ℝ))]
  have hsig_gt : T.mu t / 2 < |(T.sigma t : ℝ) - (s : ℝ)| := by
    rw [abs_of_pos hsig_pos]
    have h : (T.sigma t : ℝ) - (s : ℝ) = T.mu t + ((t : ℝ) - (s : ℝ)) := by
      rw [TimeScale.mu]; ring
    rw [h]
    linarith [neg_abs_le ((t : ℝ) - (s : ℝ))]
  have hAeq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
      (f t - f s) - L * ((t : ℝ) - (s : ℝ)) := by
    calc
      _ = ((f (T.sigma t) - f t) + (f t - f s)) - L * ((T.sigma t : ℝ) - (s : ℝ)) := by ring
      _ = (L * T.mu t + (f t - f s)) - L * ((T.sigma t : ℝ) - (s : ℝ)) := by rw [← hLμ]
      _ = (f t - f s) - L * ((t : ℝ) - (s : ℝ)) := by
        rw [TimeScale.mu]
        ring
  have hineq : |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
      |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := by
    rw [hAeq]
    calc
      |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| =
          |(f t - f s) + (-(L * ((t : ℝ) - (s : ℝ))))| := by rw [sub_eq_add_neg]
      _ ≤ |f t - f s| + |-(L * ((t : ℝ) - (s : ℝ)))| := abs_add _ _
      _ = |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := by rw [abs_neg, abs_mul]
  have hbound : |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
      ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    calc
      _ ≤ |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := hineq
      _ ≤ ε * T.mu t / 4 + ε * T.mu t / 4 := by
        apply add_le_add
        · exact le_of_lt hfs
        · calc
            |L| * |(t : ℝ) - (s : ℝ)| ≤ |L| * δ2 := mul_le_mul_of_nonneg_left (le_of_lt htsδ2) (abs_nonneg L)
            _ ≤ ε * T.mu t / 4 := by
              dsimp [δ2]
              rw [mul_div_assoc]
              rw [div_le_iff₀ (by positivity : (0 : ℝ) < 4 * (|L| + 1))]
              nlinarith [abs_nonneg L, le_of_lt hε, le_of_lt hμpos]
      _ = ε * T.mu t / 2 := by ring
      _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
        apply mul_le_mul_of_nonneg_left (le_of_lt hsig_gt) (le_of_lt hε)
  exact hbound

lemma tendsto_ratio_of_deltaDifferentiableAt (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hσ : T.sigma t = t)
    (hL : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  rw [Metric.tendsto_nhdsWithin_nhds]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  obtain ⟨δ, hδpos, hδ⟩ := hL.2 (ε / 2) hε2
  refine ⟨δ, hδpos, ?_⟩
  intro s hs hsδ
  have hst : s ≠ t := by
    simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hs
  have hsδ' : |(s : ℝ) - (t : ℝ)| < δ := by
    rw [Subtype.dist_eq, Real.dist_eq] at hsδ
    exact hsδ
  have hineq := hδ s hsδ'
  rw [hσ] at hineq
  have hts_ne : (t : ℝ) - (s : ℝ) ≠ 0 := by
    intro h
    have hts : (t : ℝ) = (s : ℝ) := sub_eq_zero.mp h
    exact hst (Subtype.ext hts.symm)
  rw [Real.dist_eq]
  have hratio : |(f t - f s) / ((t : ℝ) - (s : ℝ)) - L| =
      |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| / |(t : ℝ) - (s : ℝ)| := by
    rw [← abs_div]
    congr 1
    field_simp [hts_ne]
  rw [hratio]
  calc
    |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| / |(t : ℝ) - (s : ℝ)|
        ≤ (ε / 2 * |(t : ℝ) - (s : ℝ)|) / |(t : ℝ) - (s : ℝ)| := by
          apply div_le_div_of_nonneg_right hineq (abs_nonneg _)
    _ = ε / 2 := by
      rw [mul_div_assoc, div_self (abs_ne_zero.mpr hts_ne), mul_one]
    _ < ε := by linarith

lemma deltaDifferentiableAt_of_tendsto_ratio (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hκ : t ∈ kappa T) (hσ : T.sigma t = t)
    (hlim : Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [Metric.tendsto_nhdsWithin_nhds] at hlim
  obtain ⟨δ, hδpos, hδ⟩ := hlim ε hε
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  by_cases hst : s = t
  · subst hst
    simp [hσ]
  · have hst' : s ≠ t := hst
    have hmem : s ∈ ({t} : Set T.carrier)ᶜ := by
      simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hst'
    have hsδ : dist s t < δ := by
      rw [Subtype.dist_eq, Real.dist_eq]
      exact hs
    have hratio := hδ hmem hsδ
    rw [Real.dist_eq] at hratio
    rw [hσ]
    have hts_ne : (t : ℝ) - (s : ℝ) ≠ 0 := by
      intro h
      have hts : (t : ℝ) = (s : ℝ) := sub_eq_zero.mp h
      exact hst' (Subtype.ext hts.symm)
    have hpos : 0 < |(t : ℝ) - (s : ℝ)| := abs_pos.mpr hts_ne
    have hratio' : |(f t - f s) / ((t : ℝ) - (s : ℝ)) - L| =
        |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| / |(t : ℝ) - (s : ℝ)| := by
      rw [← abs_div]
      congr 1
      field_simp [hts_ne]
    rw [hratio'] at hratio
    have hmul : |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| < ε * |(t : ℝ) - (s : ℝ)| := by
      have := (div_lt_iff₀ hpos).mp hratio
      exact this
    exact le_of_lt hmul

lemma deltaDifferentiableAt_eq_sigma (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hL : IsDeltaDifferentiableAt T f t L) :
    f (T.sigma t) = f t + T.mu t * L := by
  have hA : (f (T.sigma t) - f t) - L * T.mu t = 0 := by
    have hle : |(f (T.sigma t) - f t) - L * T.mu t| ≤ 0 := by
      apply le_of_forall_pos_le_add
      intro η hη
      have hεpos : 0 < η / (|T.mu t| + 1) := div_pos hη (by positivity)
      obtain ⟨δ, hδpos, hδ⟩ := hL.2 (η / (|T.mu t| + 1)) hεpos
      have hst : |((t : ℝ) - (t : ℝ))| < δ := by simpa using hδpos
      have h := hδ t hst
      have h' : |(f (T.sigma t) - f t) - L * T.mu t| ≤
          (η / (|T.mu t| + 1)) * |T.mu t| := by
        simpa [TimeScale.mu] using h
      calc
        |(f (T.sigma t) - f t) - L * T.mu t|
            ≤ (η / (|T.mu t| + 1)) * |T.mu t| := h'
        _ ≤ η := by
          rw [div_mul_eq_mul_div]
          rw [div_le_iff₀ (by positivity : (0 : ℝ) < |T.mu t| + 1)]
          nlinarith [abs_nonneg (T.mu t), le_of_lt hη]
    exact abs_nonpos_iff.mp hle
  rw [TimeScale.mu] at hA ⊢
  linarith

theorem delta_differentiable_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → RightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / T.mu t)) ∧
    (RightDense T t →
      (IsDeltaDifferentiableAtSome T f t ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) ∧
      (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
        Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L))) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + T.mu t * L) := by
  constructor
  · intro h
    rcases h with ⟨L, hL⟩
    exact continuousAt_of_deltaDifferentiableAt T f t L hL
  · constructor
    · intro hcont hrs
      exact deltaDifferentiableAt_of_continuousAt_rightScattered T f t hκ hcont hrs
    · constructor
      · intro hd
        have hσ : T.sigma t = t := hd.2
        constructor
        · constructor
          · rintro ⟨L, hL⟩
            exact ⟨L, tendsto_ratio_of_deltaDifferentiableAt T f t L hσ hL⟩
          · rintro ⟨L, hlim⟩
            exact ⟨L, deltaDifferentiableAt_of_tendsto_ratio T f t L hκ hσ hlim⟩
        · intro L hL
          exact tendsto_ratio_of_deltaDifferentiableAt T f t L hσ hL
      · intro L hL
        exact deltaDifferentiableAt_eq_sigma T f t L hL

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 27, col 60:
Application type mismatch: The argument
  min_le_left ?m.207 ?m.208
has type
  min ?m.207 ?m.208 ≤ ?m.207
but is expected to have type
  min (ε / (4 * (|L| + 1))) 1 ≤ δ'
in the application
  le_trans (min_le_right δ' (min (ε / (4 * (|L| + 1))) 1)) (min_le_left ?m.207 ?m.208)

error at line 154, col 8:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  dist ?x ?y
in the target expression
  |↑s - ↑t| < δ

T : TimeScale
f : ↑T.carrier → ℝ
t : ↑T.carrier
hκ : t ∈ T.kappa
hcont : ContinuousAt f t
hrs : T.RightScattered t
hμpos : 0 < T.mu t
L : ℝ := (f (T.sigma t) - f t) / T.mu t
ε : ℝ
hε : 0 < ε
hLμ : L * T.mu t = f (T.sigma t) - f t
hεμ4 : 0 < ε * T.mu t / 4
δ1 : ℝ
hδ1pos : δ1 > 0
hδ1 : ∀ ⦃x : ↑T.carrier⦄, dist x t < δ1 → dist (f x) (f t) < ε * T.mu t / 4
δ2 : ℝ := ε * T.mu t / (4 * (|L| + 1))
hδ2pos : 0 < δ2
δ : ℝ := min (T.mu t / 2) (min δ1 δ2)
hδpos : 0 < δ
s : ↑T.carrier
hs : |↑s - ↑t| < δ
⊢ |↑s - ↑t| < δ

error at line 160, col 12:
Function expected at
  hδ1 ?m.275
but this term has type
  dist (f ?m.274) (f t) < ε * T.mu t / 4

Note: Expected a function because this term is being applied to the argument
  hsδ1

error at line 160, col 16:
Application type mismatch: The argument
  s
has type
  ↑T.carrier
of sort `Type` but is expected to have type
  dist ?m.274 t < δ1
of sort `Prop` in the application
  hδ1 s

error at line 47, col 14:
Unknown identifier `abs_add`

error at line 54, col 73:
Unknown identifier `abs_add`

error at line 62, col 8:
Tactic `apply` failed: could not unify the type of `add_le_add_right this ?m.997`
  ?m.997 + ε' * |↑(T.sigma t) - ↑s| ≤ ?m.997 + ε' * (|T.mu t| + |↑s - ↑t|)
with the goal
  ε' * |↑(T.sigma t) - ↑s| + ε' * |T.mu t| ≤ ε' * (|T.mu t| + |↑s - ↑t|) + ε' * |T.mu t|

T : TimeScale
f : ↑T.carrier → ℝ
t : ↑T.carrier
L : ℝ
hL : T.IsDeltaDifferentiableAt f t L
ε : ℝ
hε : ε > 0
ε' : ℝ := min 1 (ε / (8 * (|T.mu t| + 1)))
hε'pos : 0 < ε'
δ' : ℝ
hδ'pos : 0 < δ'
hδ' : ∀ (s : ↑T.carrier), |↑s - ↑t| < δ' → |f (T.sigma t) - f s - L * (↑(T.sigma t) - ↑s)| ≤ ε' * |↑(T.sigma t) - ↑s|
δ : ℝ := min δ' (min (ε / (4 * (|L| + 1))) 1)
hδpos : 0 < δ
s : ↑T.carrier
hs : dist s t < δ
hsabs : |↑s - ↑t| < δ
hsδ' : |↑s - ↑t| < δ'
hineq : |f (T.sigma t) - f s - L * (↑(T.sigma t) - ↑s)| ≤ ε' * |↑(T.sigma t) - ↑s|
hineq_t : |f (T.sigma t) - f t - L * (↑(T.sigma t) - ↑t)| ≤ ε' * |↑(T.sigma t) - ↑t|
h1 : |f s - L * ↑s - (f (T.sigma t) - L * ↑(T.sigma t))| ≤ ε' * |↑(T.sigma t) - ↑s|
h2 : |f (T.sigma t) - L * ↑(T.sigma t) - (f t - L * ↑t)| ≤ ε' * |T.mu t|
h3 : |f s - L * ↑s - (f t - L * ↑t)| ≤ ε' * |↑(T.sigma t) - ↑s| + ε' * |T.mu t|
h4 : |↑(T.sigma t) - ↑s| ≤ |T.mu t| + |↑s - ↑t|
this : ε' * |↑(T.sigma t) - ↑s| ≤ ε' * (|T.mu t| + |↑s - ↑t|)
⊢ ε' * |↑(T.sigma t) - ↑s| + ε' * |T.mu t| ≤ ε' * (|T.mu t| + |↑s - ↑t|) + ε' * |T.mu t|

error at line 75, col 85:
Unknown identifier `abs_add`

error at line 78, col 8:
Type mismatch
  add_le_add_right hB ?m.1461
has type
  ?m.1461 + |f s - L * ↑s - (f t - L * ↑t)| ≤ ?m.1461 + (ε' * |↑s - ↑t| + 2 * ε' * |T.mu t|)
but is expected to have type
  |f s - L * ↑s - (f t - L * ↑t)| + |L| * |↑s - ↑t| ≤ ε' * |↑s - ↑t| + 2 * ε' * |T.mu t| + |L| * |↑s - ↑t|

error at line 194, col 56:
Unknown identifier `abs_add`

error at line 208, col 18:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  ?m.992 / (4 * (|L| + 1)) ≤ ?m.991
in the target expression
  |L| * (ε * (T.mu t / (4 * (|L| + 1)))) ≤ ε * T.mu t / 4

T : TimeScale
f : ↑T.carrier → ℝ
t : ↑T.carrier
hκ : t ∈ T.kappa
hcont : ContinuousAt f t
hrs : T.RightScattered t
hμpos : 0 < T.mu t
L : ℝ := (f (T.sigma t) - f t) / T.mu t
ε : ℝ
hε : 0 < ε
hLμ : L * T.mu t = f (T.sigma t) - f t
hεμ4 : 0 < ε * T.mu t / 4
δ1 : ℝ
hδ1pos : δ1 > 0
hδ1 : ∀ ⦃x : ↑T.carrier⦄, dist x t < δ1 → dist (f x) (f t) < ε * T.mu t / 4
δ2 : ℝ := ε * T.mu t / (4 * (|L| + 1))
hδ2pos : 0 < δ2
δ : ℝ := min (T.mu t / 2) (min δ1 δ2)
hδpos : 0 < δ
s : ↑T.carrier
hs hsabs : |↑s - ↑t| < δ
hsδ1 : dist s t < δ1
hfs : |f t - f s| 
... (truncated)
```

- leansearch `Metric continuousAt iff epsilon delta dist` → `Metric.continuousAt_iff`, `Metric.continuous_iff'`, `Metric.continuous_iff`, `Metric.continuousOn_iff`, `Metric.continuousWithinAt_iff`, `EMetric.tendsto_nhds_nhds`, `Metric.tendsto_nhds_nhds`, `Metric.uniformContinuous_iff_le`

- leansearch `Tendsto nhdsWithin punctured metric epsilon delta` → `Metric.tendsto_nhdsWithin_nhdsWithin`, `Metric.tendsto_nhdsWithin_nhds`, `EMetric.tendsto_nhdsWithin_nhds`, `EMetric.tendsto_nhdsWithin_nhdsWithin`, `continuousAt_iff_punctured_nhds`, `insert_mem_nhds_iff`, `tendsto_nhdsWithin_of_tendsto_nhds`, `tendsto_nhds_of_tendsto_nhdsWithin`

- leansearch `abs nonpos iff le zero` → `abs_nonpos_iff`, `AbsoluteValue.nonpos_iff`, `Real.norm_of_nonpos`, `abs_eq_neg_self`, `nonpos_iff_eq_zero`, `sign_nonpos_iff`, `abs_of_nonpos`, `SignType.nonpos_iff_ne_one`

- leansearch `le_of_forall_pos_le_add` → `le_of_forall_pos_le_add`, `le_of_forall_pos_lt_add'`, `le_iff_forall_pos_le_add`, `le_of_forall_pos_lt_add`, `le_iff_forall_pos_lt_add`, `lt_add_of_pos_of_le`, `pos_of_lt_add_left`, `add_pos'` (dropped 4)

- leansearch `Subtype.dist_eq` → `Subtype.dist_eq`, `Subtype.nndist_eq`, `Subtype.instSetoid_mathlib`, `Subtype.pseudoMetricSpace`, `Subtype.instHasEquiv_mathlib`, `instEMetricSpaceSubtype`, `instPseudoEMetricSpaceSubtype`, `Subtype.edist_mk_mk`

- leansearch `dist_eq absolute value real` → `Real.dist_0_eq_abs`, `NNReal.dist_eq`, `Real.dist_eq`, `Real.nndist_eq'`, `Nat.dist_eq`, `Real.nndist_eq`, `Real.norm_eq_abs`, `abs_dist`

- leansearch `Real.dist_eq` → `Real.dist_eq`, `NNReal.dist_eq`, `NormedField.dist_eq`, `Rat.dist_cast`, `Real.pseudoMetricSpace`, `NormedAddGroup.dist_eq`, `Rat.dist_eq`, `Complex.dist_eq`

- leansearch `div_le_div_iff positive denominators` → `div_le_div_iff_of_pos_right`, `div_le_div_iff_of_pos_left`, `Int.div_le_div_iff_of_dvd_of_pos_of_pos`, `Int.div_le_iff_of_dvd_of_pos`, `Int.div_le_div_iff_of_dvd_of_neg_of_pos`, `div_le_div''`, `div_le_div_of_nonneg_right`, `ENNReal.div_le_div`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

private lemma abs_add_real_aux (a b : ℝ) : |a + b| ≤ |a| + |b| := by
  rw [abs_le]
  constructor <;> linarith [neg_abs_le a, neg_abs_le b, le_abs_self a, le_abs_self b]

private lemma continuousAt_of_deltaDifferentiableAt (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hL : IsDeltaDifferentiableAt T f t L) :
    ContinuousAt f t := by
  rw [Metric.continuousAt_iff]
  intro ε hε
  let μ : ℝ := T.mu t
  let C : ℝ := |μ| + 1
  have hCpos : 0 < C := by dsimp [C]; positivity
  let ε' : ℝ := min 1 (ε / (8 * C))
  have hε'pos : 0 < ε' := by
    apply lt_min one_pos
    exact div_pos hε (by positivity)
  obtain ⟨δ', hδ'pos, hδ'⟩ := hL.2 ε' hε'pos
  let δ : ℝ := min δ' (min (ε / (4 * (|L| + 1))) 1)
  have hδpos : 0 < δ := by
    apply lt_min hδ'pos
    apply lt_min
    · exact div_pos hε (by positivity)
    · norm_num
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  rw [Subtype.dist_eq, Real.dist_eq] at hs
  have hsδ' : |(s : ℝ) - (t : ℝ)| < δ' := by
    exact lt_of_lt_of_le hs (by dsimp [δ]; exact min_le_left _ _)
  have hineq := hδ' s hsδ'
  have hineq_t := hδ' t (by simpa using hδ'pos)
  let A_s : ℝ := (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))
  let A_t : ℝ := (f (T.sigma t) - f t) - L * ((T.sigma t : ℝ) - (t : ℝ))
  have hA_s : |A_s| ≤ ε' * |(T.sigma t : ℝ) - (s : ℝ)| := by
    dsimp [A_s]
    exact hineq
  have hA_t : |A_t| ≤ ε' * |μ| := by
    dsimp [A_t, μ]
    simpa [TimeScale.mu] using hineq_t
  have htri : |A_s - A_t| ≤ |A_s| + |A_t| := by
    have := abs_add_real_aux A_s (-A_t)
    simpa [sub_eq_add_neg, abs_neg] using this
  have hsig : |(T.sigma t : ℝ) - (s : ℝ)| ≤ |μ| + |(s : ℝ) - (t : ℝ)| := by
    have hEq : (T.sigma t : ℝ) - (s : ℝ) = μ + ((t : ℝ) - (s : ℝ)) := by
      dsimp [μ, TimeScale.mu]
      ring
    rw [hEq]
    calc
      |μ + ((t : ℝ) - (s : ℝ))| ≤ |μ| + |(t : ℝ) - (s : ℝ)| :=
        abs_add_real_aux _ _
      _ = |μ| + |(s : ℝ) - (t : ℝ)| := by rw [abs_sub_comm]
  have hA_bound : |A_s - A_t| ≤
      ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| := by
    calc
      |A_s - A_t| ≤ |A_s| + |A_t| := htri
      _ ≤ ε' * |(T.sigma t : ℝ) - (s : ℝ)| + ε' * |μ| :=
        add_le_add hA_s hA_t
      _ ≤ ε' * (|μ| + |(s : ℝ) - (t : ℝ)|) + ε' * |μ| := by
        have := mul_le_mul_of_nonneg_left hsig (le_of_lt hε'pos)
        linarith
      _ = ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| := by ring
  have hFinal : |f s - f t| ≤
      ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| +
        |L| * |(s : ℝ) - (t : ℝ)| := by
    have hdecomp : f s - f t = -(A_s - A_t) + L * ((s : ℝ) - (t : ℝ)) := by
      dsimp [A_s, A_t]
      ring
    calc
      |f s - f t| = |-(A_s - A_t) + L * ((s : ℝ) - (t : ℝ))| := by
        rw [hdecomp]
      _ ≤ |-(A_s - A_t)| + |L * ((s : ℝ) - (t : ℝ))| :=
        abs_add_real_aux _ _
      _ = |A_s - A_t| + |L| * |(s : ℝ) - (t : ℝ)| := by
        rw [abs_neg, abs_mul]
      _ ≤ (ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ|) +
            |L| * |(s : ℝ) - (t : ℝ)| := by
        exact add_le_add_right hA_bound _
      _ = ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| +
            |L| * |(s : ℝ) - (t : ℝ)| := by ring
  have hε'le1 : ε' ≤ 1 := min_le_left _ _
  have hδle : δ ≤ ε / (4 * (|L| + 1)) := by
    dsimp [δ]
    exact le_trans (min_le_right _ _) (min_le_left _ _)
  have hst_lt : |(s : ℝ) - (t : ℝ)| < ε / (4 * (|L| + 1)) :=
    lt_of_lt_of_le hs hδle
  have hBound1 : ε' * |(s : ℝ) - (t : ℝ)| ≤ ε / 4 := by
    calc
      ε' * |(s : ℝ) - (t : ℝ)| ≤ 1 * |(s : ℝ) - (t : ℝ)| :=
        mul_le_mul_of_nonneg_right hε'le1 (abs_nonneg _)
      _ = |(s : ℝ) - (t : ℝ)| := one_mul _
      _ ≤ ε / (4 * (|L| + 1)) := le_of_lt hst_lt
      _ ≤ ε / 4 := by
        have hdenpos : 0 < 4 * (|L| + 1) := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg L, le_of_lt hε]
  have hε'le2 : ε' ≤ ε / (8 * C) := min_le_right _ _
  have hBound2 : 2 * ε' * |μ| ≤ ε / 4 := by
    calc
      2 * ε' * |μ| ≤ 2 * (ε / (8 * C)) * |μ| := by
        apply mul_le_mul_of_nonneg_right
        · exact mul_le_mul_of_nonneg_left hε'le2 (by norm_num)
        · exact abs_nonneg μ
      _ = ε * |μ| / (4 * C) := by
        have hCne : C ≠ 0 := ne_of_gt hCpos
        field_simp [hCne]
        ring
      _ ≤ ε / 4 := by
        have hdenpos : 0 < 4 * C := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg μ, hCpos, le_of_lt hε]
  have hBound3 : |L| * |(s : ℝ) - (t : ℝ)| ≤ ε / 4 := by
    calc
      |L| * |(s : ℝ) - (t : ℝ)| ≤ |L| * (ε / (4 * (|L| + 1))) :=
        mul_le_mul_of_nonneg_left (le_of_lt hst_lt) (abs_nonneg L)
      _ = (|L| * ε) / (4 * (|L| + 1)) := by ring
      _ ≤ ε / 4 := by
        have hdenpos : 0 < 4 * (|L| + 1) := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg L, le_of_lt hε]
  have hTotal : |f s - f t| ≤ 3 * ε / 4 := by
    calc
      |f s - f t| ≤ ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| +
          |L| * |(s : ℝ) - (t : ℝ)| := hFinal
      _ ≤ ε / 4 + ε / 4 + ε / 4 := by
        linarith [hBound1, hBound2, hBound3]
      _ = 3 * ε / 4 := by ring
  have hlt : 3 * ε / 4 < ε := by nlinarith [hε]
  rw [Real.dist_eq]
  exact lt_of_le_of_lt hTotal hlt

private lemma deltaDifferentiableAt_of_continuousAt_rightScattered
    (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) (hκ : t ∈ kappa T)
    (hcont : ContinuousAt f t) (hrs : RightScattered T t) :
    IsDeltaDifferentiableAt T f t ((f (T.sigma t) - f t) / T.mu t) := by
  have hμpos : 0 < T.mu t := by
    dsimp [TimeScale.mu]
    exact sub_pos.mpr hrs
  let L : ℝ := (f (T.sigma t) - f t) / T.mu t
  change IsDeltaDifferentiableAt T f t L
  refine ⟨hκ, ?_⟩
  intro ε hε
  have hLμ : L * T.mu t = f (T.sigma t) - f t := by
    dsimp [L]
    field_simp [ne_of_gt hμpos]
  have hεμ4 : 0 < ε * T.mu t / 4 := by positivity
  obtain ⟨δ1, hδ1pos, hδ1⟩ :=
    (Metric.continuousAt_iff.mp hcont) (ε * T.mu t / 4) hεμ4
  let δ2 : ℝ := ε * T.mu t / (4 * (|L| + 1))
  have hδ2pos : 0 < δ2 := by
    apply div_pos
    · positivity
    · positivity
  let δ : ℝ := min (T.mu t / 2) (min δ1 δ2)
  have hδpos : 0 < δ := by
    apply lt_min
    · positivity
    · exact lt_min hδ1pos hδ2pos
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  have hst_half : |(s : ℝ) - (t : ℝ)| < T.mu t / 2 :=
    lt_of_lt_of_le hs (by dsimp [δ]; exact min_le_left _ _)
  have hstδ1_abs : |(s : ℝ) - (t : ℝ)| < δ1 :=
    lt_of_lt_of_le hs (by
      dsimp [δ]
      exact le_trans (min_le_right _ _) (min_le_left _ _))
  have hstδ1 : dist s t < δ1 := by
    rw [Subtype.dist_eq, Real.dist_eq]
    exact hstδ1_abs
  have hfs : |f s - f t| < ε * T.mu t / 4 := by
    have h := hδ1 hstδ1
    rw [Real.dist_eq] at h
    exact h
  have hstδ2 : |(s : ℝ) - (t : ℝ)| < δ2 :=
    lt_of_lt_of_le hs (by
      dsimp [δ]
      exact le_trans (min_le_right _ _) (min_le_right _ _))
  have hneg : -|(s : ℝ) - (t : ℝ)| ≤ (t : ℝ) - (s : ℝ) := by
    simpa [abs_sub_comm] using neg_abs_le ((t : ℝ) - (s : ℝ))
  have hsigpos : 0 < (T.sigma t : ℝ) - (s : ℝ) := by
    have h : (T.sigma t : ℝ) - (s : ℝ) =
        T.mu t + ((t : ℝ) - (s : ℝ)) := by
      dsimp [TimeScale.mu]
      ring
    rw [h]
    linarith
  have hsigt : T.mu t / 2 < |(T.sigma t : ℝ) - (s : ℝ)| := by
    rw [abs_of_pos hsigpos]
    have h : (T.sigma t : ℝ) - (s : ℝ) =
        T.mu t + ((t : ℝ) - (s : ℝ)) := by
      dsimp [TimeScale.mu]
      ring
    rw [h]
    linarith
  have hAeq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
      (f t - f s) - L * ((t : ℝ) - (s : ℝ)) := by
    calc
      _ = ((f (T.sigma t) - f t) + (f t - f s)) -
            L * ((T.sigma t : ℝ) - (s : ℝ)) := by ring
      _ = (L * T.mu t + (f t - f s)) -
            L * ((T.sigma t : ℝ) - (s : ℝ)) := by rw [hLμ]
      _ = (f t - f s) - L * ((t : ℝ) - (s : ℝ)) := by
        dsimp [TimeScale.mu]
        ring
  have hineq : |(f (T.sigma t) - f s) -
      L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
      |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := by
    rw [hAeq]
    calc
      |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| =
          |(f t - f s) + (-(L * ((t : ℝ) - (s : ℝ))))| := by
        rw [sub_eq_add_neg]
      _ ≤ |f t - f s| + |-(L * ((t : ℝ) - (s : ℝ)))| :=
        abs_add_real_aux _ _
      _ = |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := by
        rw [abs_neg, abs_mul]
  have hfs' : |f t - f s| < ε * T.mu t / 4 := by
    simpa [abs_sub_comm] using hfs
  have hLterm : |L| * |(t : ℝ) - (s : ℝ)| ≤ ε * T.mu t / 4 := by
    have hst : |(t : ℝ) - (s : ℝ)| < δ2 := by
      simpa [abs_sub_comm] using hstδ2
    calc
      |L| * |(t : ℝ) - (s : ℝ)| ≤ |L| * δ2 :=
        mul_le_mul_of_nonneg_left (le_of_lt hst) (abs_nonneg L)
      _ = (|L| * ε * T.mu t) / (4 * (|L| + 1)) := by
        dsimp [δ2]
        ring
      _ ≤ ε * T.mu t / 4 := by
        have hdenpos : 0 < 4 * (|L| + 1) := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg L, le_of_lt hε, le_of_lt hμpos]
  have hbound : |(f (T.sigma t) - f s) -
      L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
      ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    calc
      _ ≤ |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := hineq
      _ ≤ ε * T.mu t / 4 + ε * T.mu t / 4 := by
        linarith [le_of_lt hfs', hLterm]
      _ = ε * T.mu t / 2 := by ring
      _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
        exact mul_le_mul_of_nonneg_left (le_of_lt hsigt) (le_of_lt hε)
  exact hbound

private lemma tendsto_ratio_of_deltaDifferentiableAt (T : TimeScale)
    (f : T.carrier → ℝ) (t : T.carrier) (L : ℝ) (hσ : T.sigma t = t)
    (hL : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  rw [Metric.tendsto_nhdsWithin_nhds]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  obtain ⟨δ, hδpos, hδ⟩ := hL.2 (ε / 2) hε2
  refine ⟨δ, hδpos, ?_⟩
  intro s hs hsδ
  have hst : s ≠ t := by
    simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hs
  have hsδ' : |(s : ℝ) - (t : ℝ)| < δ := by
    rw [Subtype.dist_eq, Real.dist_eq] at hsδ
    exact hsδ
  have hineq := hδ s hsδ'
  rw [hσ] at hineq
  have hts_ne : (t : ℝ) - (s : ℝ) ≠ 0 := by
    intro h
    have hts : (t : ℝ) = (s : ℝ) := sub_eq_zero.mp h
    exact hst (Subtype.ext hts).symm
  rw [Real.dist_eq]
  have hdiv : (f t - f s) / ((t : ℝ) - (s : ℝ)) - L =
      ((f t - f s) - L * ((t : ℝ) - (s : ℝ))) /
        ((t : ℝ) - (s : ℝ)) := by
    field_simp [hts_ne]
    ring
  rw [hdiv, abs_div]
  have hdenpos : 0 < |(t : ℝ) - (s : ℝ)| := abs_pos.mpr hts_ne
  calc
    |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| /
        |(t : ℝ) - (s : ℝ)|
        ≤ ((ε / 2) * |(t : ℝ) - (s : ℝ)|) /
            |(t : ℝ) - (s : ℝ)| := by
          exact div_le_div_of_nonneg_right hineq (abs_nonneg _)
    _ = ε / 2 := by
      field_simp [ne_of_gt hdenpos]
    _ < ε := by linarith

private lemma deltaDifferentiableAt_of_tendsto_ratio (T : TimeScale)
    (f : T.carrier → ℝ) (t : T.carrier) (L : ℝ) (hκ : t ∈ kappa T)
    (hσ : T.sigma t = t)
    (hlim : Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [Metric.tendsto_nhdsWithin_nhds] at hlim
  obtain ⟨δ, hδpos, hδ⟩ := hlim ε hε
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  by_cases hst : s = t
  · subst hst
    simp [hσ]
  · have hmem : s ∈ ({t} : Set T.carrier)ᶜ := by
      simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hst
    have hsδ : dist s t < δ := by
      rw [Subtype.dist_eq, Real.dist_eq]
      exact hs
    have hratio := hδ hmem hsδ
    rw [Real.dist_eq] at hratio
    have hts_ne : (t : ℝ) - (s : ℝ) ≠ 0 := by
      intro h
      have hts : (t : ℝ) = (s : ℝ) := sub_eq_zero.mp h
      exact hst (Subtype.ext hts).symm
    have hpos : 0 < |(t : ℝ) - (s : ℝ)| := abs_pos.mpr hts_ne
    have hdiv : (f t - f s) / ((t : ℝ) - (s : ℝ)) - L =
        ((f t - f s) - L * ((t : ℝ) - (s : ℝ))) /
          ((t : ℝ) - (s : ℝ)) := by
      field_simp [hts_ne]
      ring
    rw [hdiv, abs_div] at hratio
    have hmul : |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| <
        ε * |(t : ℝ) - (s : ℝ)| :=
      (div_lt_iff₀ hpos).mp hratio
    rw [hσ]
    exact le_of_lt hmul

private lemma deltaDifferentiableAt_eq_sigma (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hL : IsDeltaDifferentiableAt T f t L) :
    f (T.sigma t) = f t + T.mu t * L := by
  have hX : |(f (T.sigma t) - f t) - L * T.mu t| = 0 := by
    apply le_antisymm
    · apply le_of_forall_pos_le_add
      intro η hη
      have hεpos : 0 < η / (|T.mu t| + 1) :=
        div_pos hη (by positivity)
      obtain ⟨δ, hδpos, hδ⟩ :=
        hL.2 (η / (|T.mu t| + 1)) hεpos
      have ht : |(t : ℝ) - (t : ℝ)| < δ := by simpa using hδpos
      have h := hδ t ht
      calc
        |(f (T.sigma t) - f t) - L * T.mu t|
            ≤ (η / (|T.mu t| + 1)) * |T.mu t| := by
          simpa [TimeScale.mu] using h
        _ ≤ η := by
          rw [div_mul_eq_mul_div]
          rw [div_le_iff₀ (by positivity : (0 : ℝ) < |T.mu t| + 1)]
          nlinarith [abs_nonneg (T.mu t), le_of_lt hη]
        _ = 0 + η := by ring
    · exact abs_nonneg _
  have hzero : (f (T.sigma t) - f t) - L * T.mu t = 0 :=
    abs_eq_zero.mp hX
  have hdiff : f (T.sigma t) - f t = L * T.mu t := by linarith
  calc
    f (T.sigma t) = f t + (f (T.sigma t) - f t) := by ring
    _ = f t + L * T.mu t := by rw [hdiff]
    _ = f t + T.mu t * L := by ring

theorem delta_differentiable_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → RightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / T.mu t)) ∧
    (RightDense T t →
      (IsDeltaDifferentiableAtSome T f t ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) ∧
      (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
        Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L))) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + T.mu t * L) := by
  constructor
  · intro h
    rcases h with ⟨L, hL⟩
    exact continuousAt_of_deltaDifferentiableAt T f t L hL
  · constructor
    · intro hcont hrs
      exact deltaDifferentiableAt_of_continuousAt_rightScattered T f t hκ hcont hrs
    · constructor
      · intro hd
        have hσ : T.sigma t = t := hd.2
        constructor
        · constructor
          · rintro ⟨L, hL⟩
            exact ⟨L, tendsto_ratio_of_deltaDifferentiableAt T f t L hσ hL⟩
          · rintro ⟨L, hlim⟩
            exact ⟨L, deltaDifferentiableAt_of_tendsto_ratio T f t L hκ hσ hlim⟩
        · intro L hL
          exact tendsto_ratio_of_deltaDifferentiableAt T f t L hσ hL
      · intro L hL
        exact deltaDifferentiableAt_eq_sigma T f t L hL

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 271, col 4:
No goals to be solved

error at line 315, col 6:
No goals to be solved

error at line 78, col 8:
Type mismatch
  add_le_add_right hA_bound ?m.912
has type
  ?m.912 + |A_s - A_t| ≤ ?m.912 + (ε' * |↑s - ↑t| + 2 * ε' * |μ|)
but is expected to have type
  |A_s - A_t| + |L| * |↑s - ↑t| ≤ ε' * |↑s - ↑t| + 2 * ε' * |μ| + |L| * |↑s - ↑t|

error at line 241, col 8:
Type mismatch
  mul_le_mul_of_nonneg_left (le_of_lt hsigt) (le_of_lt hε)
has type
  ε * (T.mu t / 2) ≤ ε * |↑(T.sigma t) - ↑s|
but is expected to have type
  ε * T.mu t / 2 ≤ ε * |↑(T.sigma t) - ↑s|
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

private lemma abs_add_real_aux (a b : ℝ) : |a + b| ≤ |a| + |b| := by
  rw [abs_le]
  constructor <;> linarith [neg_abs_le a, neg_abs_le b, le_abs_self a, le_abs_self b]

private lemma continuousAt_of_deltaDifferentiableAt (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hL : IsDeltaDifferentiableAt T f t L) :
    ContinuousAt f t := by
  rw [Metric.continuousAt_iff]
  intro ε hε
  let μ : ℝ := T.mu t
  let C : ℝ := |μ| + 1
  have hCpos : 0 < C := by dsimp [C]; positivity
  let ε' : ℝ := min 1 (ε / (8 * C))
  have hε'pos : 0 < ε' := by
    apply lt_min one_pos
    exact div_pos hε (by positivity)
  obtain ⟨δ', hδ'pos, hδ'⟩ := hL.2 ε' hε'pos
  let δ : ℝ := min δ' (min (ε / (4 * (|L| + 1))) 1)
  have hδpos : 0 < δ := by
    apply lt_min hδ'pos
    apply lt_min
    · exact div_pos hε (by positivity)
    · norm_num
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  rw [Subtype.dist_eq, Real.dist_eq] at hs
  have hsδ' : |(s : ℝ) - (t : ℝ)| < δ' := by
    exact lt_of_lt_of_le hs (by dsimp [δ]; exact min_le_left _ _)
  have hineq := hδ' s hsδ'
  have hineq_t := hδ' t (by simpa using hδ'pos)
  let A_s : ℝ := (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))
  let A_t : ℝ := (f (T.sigma t) - f t) - L * ((T.sigma t : ℝ) - (t : ℝ))
  have hA_s : |A_s| ≤ ε' * |(T.sigma t : ℝ) - (s : ℝ)| := by
    dsimp [A_s]
    exact hineq
  have hA_t : |A_t| ≤ ε' * |μ| := by
    dsimp [A_t, μ]
    simpa [TimeScale.mu] using hineq_t
  have htri : |A_s - A_t| ≤ |A_s| + |A_t| := by
    have := abs_add_real_aux A_s (-A_t)
    simpa [sub_eq_add_neg, abs_neg] using this
  have hsig : |(T.sigma t : ℝ) - (s : ℝ)| ≤ |μ| + |(s : ℝ) - (t : ℝ)| := by
    have hEq : (T.sigma t : ℝ) - (s : ℝ) = μ + ((t : ℝ) - (s : ℝ)) := by
      dsimp [μ, TimeScale.mu]
      ring
    rw [hEq]
    calc
      |μ + ((t : ℝ) - (s : ℝ))| ≤ |μ| + |(t : ℝ) - (s : ℝ)| :=
        abs_add_real_aux _ _
      _ = |μ| + |(s : ℝ) - (t : ℝ)| := by rw [abs_sub_comm]
  have hA_bound : |A_s - A_t| ≤
      ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| := by
    calc
      |A_s - A_t| ≤ |A_s| + |A_t| := htri
      _ ≤ ε' * |(T.sigma t : ℝ) - (s : ℝ)| + ε' * |μ| :=
        add_le_add hA_s hA_t
      _ ≤ ε' * (|μ| + |(s : ℝ) - (t : ℝ)|) + ε' * |μ| := by
        have := mul_le_mul_of_nonneg_left hsig (le_of_lt hε'pos)
        linarith
      _ = ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| := by ring
  have hFinal : |f s - f t| ≤
      ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| +
        |L| * |(s : ℝ) - (t : ℝ)| := by
    have hdecomp : f s - f t = -(A_s - A_t) + L * ((s : ℝ) - (t : ℝ)) := by
      dsimp [A_s, A_t]
      ring
    calc
      |f s - f t| = |-(A_s - A_t) + L * ((s : ℝ) - (t : ℝ))| := by
        rw [hdecomp]
      _ ≤ |-(A_s - A_t)| + |L * ((s : ℝ) - (t : ℝ))| :=
        abs_add_real_aux _ _
      _ = |A_s - A_t| + |L| * |(s : ℝ) - (t : ℝ)| := by
        rw [abs_neg, abs_mul]
      _ ≤ (ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ|) +
            |L| * |(s : ℝ) - (t : ℝ)| := by
        linarith [hA_bound]
      _ = ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| +
            |L| * |(s : ℝ) - (t : ℝ)| := by ring
  have hε'le1 : ε' ≤ 1 := min_le_left _ _
  have hδle : δ ≤ ε / (4 * (|L| + 1)) := by
    dsimp [δ]
    exact le_trans (min_le_right _ _) (min_le_left _ _)
  have hst_lt : |(s : ℝ) - (t : ℝ)| < ε / (4 * (|L| + 1)) :=
    lt_of_lt_of_le hs hδle
  have hBound1 : ε' * |(s : ℝ) - (t : ℝ)| ≤ ε / 4 := by
    calc
      ε' * |(s : ℝ) - (t : ℝ)| ≤ 1 * |(s : ℝ) - (t : ℝ)| :=
        mul_le_mul_of_nonneg_right hε'le1 (abs_nonneg _)
      _ = |(s : ℝ) - (t : ℝ)| := one_mul _
      _ ≤ ε / (4 * (|L| + 1)) := le_of_lt hst_lt
      _ ≤ ε / 4 := by
        have hdenpos : 0 < 4 * (|L| + 1) := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg L, le_of_lt hε]
  have hε'le2 : ε' ≤ ε / (8 * C) := min_le_right _ _
  have hBound2 : 2 * ε' * |μ| ≤ ε / 4 := by
    calc
      2 * ε' * |μ| ≤ 2 * (ε / (8 * C)) * |μ| := by
        apply mul_le_mul_of_nonneg_right
        · exact mul_le_mul_of_nonneg_left hε'le2 (by norm_num)
        · exact abs_nonneg μ
      _ = ε * |μ| / (4 * C) := by
        have hCne : C ≠ 0 := ne_of_gt hCpos
        field_simp [hCne]
        ring
      _ ≤ ε / 4 := by
        have hdenpos : 0 < 4 * C := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg μ, hCpos, le_of_lt hε]
  have hBound3 : |L| * |(s : ℝ) - (t : ℝ)| ≤ ε / 4 := by
    calc
      |L| * |(s : ℝ) - (t : ℝ)| ≤ |L| * (ε / (4 * (|L| + 1))) :=
        mul_le_mul_of_nonneg_left (le_of_lt hst_lt) (abs_nonneg L)
      _ = (|L| * ε) / (4 * (|L| + 1)) := by ring
      _ ≤ ε / 4 := by
        have hdenpos : 0 < 4 * (|L| + 1) := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg L, le_of_lt hε]
  have hTotal : |f s - f t| ≤ 3 * ε / 4 := by
    calc
      |f s - f t| ≤ ε' * |(s : ℝ) - (t : ℝ)| + 2 * ε' * |μ| +
          |L| * |(s : ℝ) - (t : ℝ)| := hFinal
      _ ≤ ε / 4 + ε / 4 + ε / 4 := by
        linarith [hBound1, hBound2, hBound3]
      _ = 3 * ε / 4 := by ring
  have hlt : 3 * ε / 4 < ε := by nlinarith [hε]
  rw [Real.dist_eq]
  exact lt_of_le_of_lt hTotal hlt

private lemma deltaDifferentiableAt_of_continuousAt_rightScattered
    (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) (hκ : t ∈ kappa T)
    (hcont : ContinuousAt f t) (hrs : RightScattered T t) :
    IsDeltaDifferentiableAt T f t ((f (T.sigma t) - f t) / T.mu t) := by
  have hμpos : 0 < T.mu t := by
    dsimp [TimeScale.mu]
    exact sub_pos.mpr hrs
  let L : ℝ := (f (T.sigma t) - f t) / T.mu t
  change IsDeltaDifferentiableAt T f t L
  refine ⟨hκ, ?_⟩
  intro ε hε
  have hLμ : L * T.mu t = f (T.sigma t) - f t := by
    dsimp [L]
    field_simp [ne_of_gt hμpos]
  have hεμ4 : 0 < ε * T.mu t / 4 := by positivity
  obtain ⟨δ1, hδ1pos, hδ1⟩ :=
    (Metric.continuousAt_iff.mp hcont) (ε * T.mu t / 4) hεμ4
  let δ2 : ℝ := ε * T.mu t / (4 * (|L| + 1))
  have hδ2pos : 0 < δ2 := by
    apply div_pos
    · positivity
    · positivity
  let δ : ℝ := min (T.mu t / 2) (min δ1 δ2)
  have hδpos : 0 < δ := by
    apply lt_min
    · positivity
    · exact lt_min hδ1pos hδ2pos
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  have hst_half : |(s : ℝ) - (t : ℝ)| < T.mu t / 2 :=
    lt_of_lt_of_le hs (by dsimp [δ]; exact min_le_left _ _)
  have hstδ1_abs : |(s : ℝ) - (t : ℝ)| < δ1 :=
    lt_of_lt_of_le hs (by
      dsimp [δ]
      exact le_trans (min_le_right _ _) (min_le_left _ _))
  have hstδ1 : dist s t < δ1 := by
    rw [Subtype.dist_eq, Real.dist_eq]
    exact hstδ1_abs
  have hfs : |f s - f t| < ε * T.mu t / 4 := by
    have h := hδ1 hstδ1
    rw [Real.dist_eq] at h
    exact h
  have hstδ2 : |(s : ℝ) - (t : ℝ)| < δ2 :=
    lt_of_lt_of_le hs (by
      dsimp [δ]
      exact le_trans (min_le_right _ _) (min_le_right _ _))
  have hneg : -|(s : ℝ) - (t : ℝ)| ≤ (t : ℝ) - (s : ℝ) := by
    simpa [abs_sub_comm] using neg_abs_le ((t : ℝ) - (s : ℝ))
  have hsigpos : 0 < (T.sigma t : ℝ) - (s : ℝ) := by
    have h : (T.sigma t : ℝ) - (s : ℝ) =
        T.mu t + ((t : ℝ) - (s : ℝ)) := by
      dsimp [TimeScale.mu]
      ring
    rw [h]
    linarith
  have hsigt : T.mu t / 2 < |(T.sigma t : ℝ) - (s : ℝ)| := by
    rw [abs_of_pos hsigpos]
    have h : (T.sigma t : ℝ) - (s : ℝ) =
        T.mu t + ((t : ℝ) - (s : ℝ)) := by
      dsimp [TimeScale.mu]
      ring
    rw [h]
    linarith
  have hAeq : (f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ)) =
      (f t - f s) - L * ((t : ℝ) - (s : ℝ)) := by
    calc
      _ = ((f (T.sigma t) - f t) + (f t - f s)) -
            L * ((T.sigma t : ℝ) - (s : ℝ)) := by ring
      _ = (L * T.mu t + (f t - f s)) -
            L * ((T.sigma t : ℝ) - (s : ℝ)) := by rw [hLμ]
      _ = (f t - f s) - L * ((t : ℝ) - (s : ℝ)) := by
        dsimp [TimeScale.mu]
        ring
  have hineq : |(f (T.sigma t) - f s) -
      L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
      |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := by
    rw [hAeq]
    calc
      |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| =
          |(f t - f s) + (-(L * ((t : ℝ) - (s : ℝ))))| := by
        rw [sub_eq_add_neg]
      _ ≤ |f t - f s| + |-(L * ((t : ℝ) - (s : ℝ)))| :=
        abs_add_real_aux _ _
      _ = |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := by
        rw [abs_neg, abs_mul]
  have hfs' : |f t - f s| < ε * T.mu t / 4 := by
    simpa [abs_sub_comm] using hfs
  have hLterm : |L| * |(t : ℝ) - (s : ℝ)| ≤ ε * T.mu t / 4 := by
    have hst : |(t : ℝ) - (s : ℝ)| < δ2 := by
      simpa [abs_sub_comm] using hstδ2
    calc
      |L| * |(t : ℝ) - (s : ℝ)| ≤ |L| * δ2 :=
        mul_le_mul_of_nonneg_left (le_of_lt hst) (abs_nonneg L)
      _ = (|L| * ε * T.mu t) / (4 * (|L| + 1)) := by
        dsimp [δ2]
        ring
      _ ≤ ε * T.mu t / 4 := by
        have hdenpos : 0 < 4 * (|L| + 1) := by positivity
        rw [div_le_iff₀ hdenpos]
        nlinarith [abs_nonneg L, le_of_lt hε, le_of_lt hμpos]
  have hbound : |(f (T.sigma t) - f s) -
      L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
      ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    calc
      _ ≤ |f t - f s| + |L| * |(t : ℝ) - (s : ℝ)| := hineq
      _ ≤ ε * T.mu t / 4 + ε * T.mu t / 4 := by
        linarith [le_of_lt hfs', hLterm]
      _ = ε * T.mu t / 2 := by ring
      _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
        calc ε * T.mu t / 2 = ε * (T.mu t / 2) := by ring
          _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| :=
            mul_le_mul_of_nonneg_left (le_of_lt hsigt) (le_of_lt hε)
  exact hbound

private lemma tendsto_ratio_of_deltaDifferentiableAt (T : TimeScale)
    (f : T.carrier → ℝ) (t : T.carrier) (L : ℝ) (hσ : T.sigma t = t)
    (hL : IsDeltaDifferentiableAt T f t L) :
    Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L) := by
  rw [Metric.tendsto_nhdsWithin_nhds]
  intro ε hε
  have hε2 : 0 < ε / 2 := by positivity
  obtain ⟨δ, hδpos, hδ⟩ := hL.2 (ε / 2) hε2
  refine ⟨δ, hδpos, ?_⟩
  intro s hs hsδ
  have hst : s ≠ t := by
    simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hs
  have hsδ' : |(s : ℝ) - (t : ℝ)| < δ := by
    rw [Subtype.dist_eq, Real.dist_eq] at hsδ
    exact hsδ
  have hineq := hδ s hsδ'
  rw [hσ] at hineq
  have hts_ne : (t : ℝ) - (s : ℝ) ≠ 0 := by
    intro h
    have hts : (t : ℝ) = (s : ℝ) := sub_eq_zero.mp h
    exact hst (Subtype.ext hts).symm
  rw [Real.dist_eq]
  have hdiv : (f t - f s) / ((t : ℝ) - (s : ℝ)) - L =
      ((f t - f s) - L * ((t : ℝ) - (s : ℝ))) /
        ((t : ℝ) - (s : ℝ)) := by
    field_simp [hts_ne] <;> ring
  rw [hdiv, abs_div]
  have hdenpos : 0 < |(t : ℝ) - (s : ℝ)| := abs_pos.mpr hts_ne
  calc
    |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| /
        |(t : ℝ) - (s : ℝ)|
        ≤ ((ε / 2) * |(t : ℝ) - (s : ℝ)|) /
            |(t : ℝ) - (s : ℝ)| := by
          exact div_le_div_of_nonneg_right hineq (abs_nonneg _)
    _ = ε / 2 := by
      field_simp [ne_of_gt hdenpos]
    _ < ε := by linarith

private lemma deltaDifferentiableAt_of_tendsto_ratio (T : TimeScale)
    (f : T.carrier → ℝ) (t : T.carrier) (L : ℝ) (hκ : t ∈ kappa T)
    (hσ : T.sigma t = t)
    (hlim : Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
      (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) :
    IsDeltaDifferentiableAt T f t L := by
  refine ⟨hκ, ?_⟩
  intro ε hε
  rw [Metric.tendsto_nhdsWithin_nhds] at hlim
  obtain ⟨δ, hδpos, hδ⟩ := hlim ε hε
  refine ⟨δ, hδpos, ?_⟩
  intro s hs
  by_cases hst : s = t
  · subst hst
    simp [hσ]
  · have hmem : s ∈ ({t} : Set T.carrier)ᶜ := by
      simpa [Set.mem_compl_iff, Set.mem_singleton_iff] using hst
    have hsδ : dist s t < δ := by
      rw [Subtype.dist_eq, Real.dist_eq]
      exact hs
    have hratio := hδ hmem hsδ
    rw [Real.dist_eq] at hratio
    have hts_ne : (t : ℝ) - (s : ℝ) ≠ 0 := by
      intro h
      have hts : (t : ℝ) = (s : ℝ) := sub_eq_zero.mp h
      exact hst (Subtype.ext hts).symm
    have hpos : 0 < |(t : ℝ) - (s : ℝ)| := abs_pos.mpr hts_ne
    have hdiv : (f t - f s) / ((t : ℝ) - (s : ℝ)) - L =
        ((f t - f s) - L * ((t : ℝ) - (s : ℝ))) /
          ((t : ℝ) - (s : ℝ)) := by
      field_simp [hts_ne] <;> ring
    rw [hdiv, abs_div] at hratio
    have hmul : |(f t - f s) - L * ((t : ℝ) - (s : ℝ))| <
        ε * |(t : ℝ) - (s : ℝ)| :=
      (div_lt_iff₀ hpos).mp hratio
    rw [hσ]
    exact le_of_lt hmul

private lemma deltaDifferentiableAt_eq_sigma (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) (hL : IsDeltaDifferentiableAt T f t L) :
    f (T.sigma t) = f t + T.mu t * L := by
  have hX : |(f (T.sigma t) - f t) - L * T.mu t| = 0 := by
    apply le_antisymm
    · apply le_of_forall_pos_le_add
      intro η hη
      have hεpos : 0 < η / (|T.mu t| + 1) :=
        div_pos hη (by positivity)
      obtain ⟨δ, hδpos, hδ⟩ :=
        hL.2 (η / (|T.mu t| + 1)) hεpos
      have ht : |(t : ℝ) - (t : ℝ)| < δ := by simpa using hδpos
      have h := hδ t ht
      calc
        |(f (T.sigma t) - f t) - L * T.mu t|
            ≤ (η / (|T.mu t| + 1)) * |T.mu t| := by
          simpa [TimeScale.mu] using h
        _ ≤ η := by
          rw [div_mul_eq_mul_div]
          rw [div_le_iff₀ (by positivity : (0 : ℝ) < |T.mu t| + 1)]
          nlinarith [abs_nonneg (T.mu t), le_of_lt hη]
        _ = 0 + η := by ring
    · exact abs_nonneg _
  have hzero : (f (T.sigma t) - f t) - L * T.mu t = 0 :=
    abs_eq_zero.mp hX
  have hdiff : f (T.sigma t) - f t = L * T.mu t := by linarith
  calc
    f (T.sigma t) = f t + (f (T.sigma t) - f t) := by ring
    _ = f t + L * T.mu t := by rw [hdiff]
    _ = f t + T.mu t * L := by ring

theorem delta_differentiable_properties (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (hκ : t ∈ kappa T) :
    (IsDeltaDifferentiableAtSome T f t → ContinuousAt f t) ∧
    (ContinuousAt f t → RightScattered T t →
      IsDeltaDifferentiableAt T f t
        ((f (T.sigma t) - f t) / T.mu t)) ∧
    (RightDense T t →
      (IsDeltaDifferentiableAtSome T f t ↔
        ∃ L : ℝ, Filter.Tendsto
          (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L)) ∧
      (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
        Filter.Tendsto (fun s : T.carrier => (f t - f s) / ((t : ℝ) - (s : ℝ)))
          (nhdsWithin t (({t} : Set T.carrier)ᶜ)) (nhds L))) ∧
    (∀ L : ℝ, IsDeltaDifferentiableAt T f t L →
      f (T.sigma t) = f t + T.mu t * L) := by
  constructor
  · intro h
    rcases h with ⟨L, hL⟩
    exact continuousAt_of_deltaDifferentiableAt T f t L hL
  · constructor
    · intro hcont hrs
      exact deltaDifferentiableAt_of_continuousAt_rightScattered T f t hκ hcont hrs
    · constructor
      · intro hd
        have hσ : T.sigma t = t := hd.2
        constructor
        · constructor
          · rintro ⟨L, hL⟩
            exact ⟨L, tendsto_ratio_of_deltaDifferentiableAt T f t L hσ hL⟩
          · rintro ⟨L, hlim⟩
            exact ⟨L, deltaDifferentiableAt_of_tendsto_ratio T f t L hκ hσ hlim⟩
        · intro L hL
          exact tendsto_ratio_of_deltaDifferentiableAt T f t L hσ hL
      · intro L hL
        exact deltaDifferentiableAt_eq_sigma T f t L hL

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -83, col 8:
declaration uses `sorry`

warning at line 272, col 28:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 272, col 28:
'ring' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 315, col 30:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 315, col 30:
'ring' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 354, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.delta_differentiable_properties`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>
