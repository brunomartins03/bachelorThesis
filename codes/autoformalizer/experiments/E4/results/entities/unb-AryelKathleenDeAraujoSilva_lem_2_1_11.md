# unb-AryelKathleenDeAraujoSilva_lem_2_1_11

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_lem_2_1_11.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | lemma |
| dependency depth | 7 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
Let $t_{0} \in \mathbb{T}$. For $f \in \mathcal{R}$, we have

\begin{equation*}
h(t):=e_{f}(\nu(t), t) \tag{2.6}
\end{equation*}

then

$$
h^{\Delta}(t)=\left(\left(\nu^{\Delta} f^{\nu}\right) \ominus f\right) h(t)
$$

and

\begin{equation*}
e_{f}(\nu(t), t)=e_{f}\left(\nu\left(t_{0}\right), t_{0}\right) \frac{e_{\nu^{\Delta} f^{\nu}}\left(t, t_{0}\right)}{e_{f}\left(t, t_{0}\right)}, \quad \forall t \in \mathbb{T} . \tag{2.7}
\end{equation*}
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (none) | **✘** | $0.00742 |
| [no_context](#no_context) | ✔ (✘) | 2 | ✘ | ✘ (wrong object) | **✘** | $0.01886 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✔ (other) | **✘** | $0.00642 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.9]): for the iterated shift `ν = σ^ω` and a regressive
rd-continuous function `f`, if `h(t) := e_f(ν(t), t)`, then
`h^Δ(t) = ((ν^Δ f^ν) ⊖ f)(t) h(t)`, and moreover
`e_f(ν(t), t) = e_f(ν(t₀), t₀) e_{ν^Δ f^ν}(t, t₀) / e_f(t, t₀)`. -/
theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✘</summary>

```lean
universe u

noncomputable section

variable {T : Type u}

structure TimeScale (T : Type u) where
  sigma : T → T
  mu : T → ℝ
  toReal : T → ℝ
  mu_pos : ∀ t, 0 < mu t
  exp : (T → ℝ) → T → T → ℝ
  IsRdContinuous : (T → ℝ) → Prop

def delta (ts : TimeScale T) (f : T → ℝ) (t : T) : ℝ :=
  (f (ts.sigma t) - f t) / ts.mu t

def nu (ts : TimeScale T) (ω : ℕ) : T → T :=
  Nat.iterate ts.sigma ω

def nuReal (ts : TimeScale T) (ω : ℕ) : T → ℝ :=
  fun t => ts.toReal (nu ts ω t)

def nuDelta (ts : TimeScale T) (ω : ℕ) : T → ℝ :=
  delta ts (nuReal ts ω)

def nuDeltaMulFnu (ts : TimeScale T) (ω : ℕ) (f : T → ℝ) : T → ℝ :=
  fun t => nuDelta ts ω t * f (nu ts ω t)

def circleMinus (ts : TimeScale T) (p q : T → ℝ) : T → ℝ :=
  fun t => (p t - q t) / (1 + ts.mu t * q t)

def Regressive (ts : TimeScale T) (f : T → ℝ) : Prop :=
  ∀ t, 1 + ts.mu t * f t ≠ 0

def InR (ts : TimeScale T) (f : T → ℝ) : Prop :=
  Regressive ts f ∧ ts.IsRdContinuous f

theorem lemma_3_9 (ts : TimeScale T) (ω : ℕ) (t0 : T) (f : T → ℝ) (hf : InR ts f) :
    (let h : T → ℝ := fun t => ts.exp f (nu ts ω t) t;
     (∀ t, delta ts h t = circleMinus ts (nuDeltaMulFnu ts ω f) f t * h t) ∧
     (∀ t, ts.exp f (nu ts ω t) t = ts.exp f (nu ts ω t0) t0 *
       ts.exp (nuDeltaMulFnu ts ω f) t t0 / ts.exp f t t0)) := by
  sorry

end
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.9]): if `f` is regressive and rd-continuous and
`ν = σ^ω` is an iterated shift, then for
`h(t) = e_f(ν(t), t)` one has
`h^Δ(t) = ((ν^Δ f^ν) ⊖ f)(t) h(t)`, and moreover
`e_f(ν(t), t) = e_f(ν(t₀), t₀) e_{ν^Δ f^ν}(t, t₀) / e_f(t, t₀)`. -/
theorem iteratedShift_exponential_deltaDerivative_and_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ) (hf : f ∈ R_rd T)
    (t0 : T.carrier) :
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => timeScaleExp T f (iteratedShift T ω s) s)
        t
        (circleMinus T
          (fun s : T.carrier =>
            (T.mu (iteratedShift T ω s) / T.mu s) *
              f (iteratedShift T ω s))
          f t *
          timeScaleExp T f (iteratedShift T ω t) t)) ∧
    (∀ t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) t =
        timeScaleExp T f (iteratedShift T ω t0) t0 *
          (timeScaleExp T
            (fun s : T.carrier =>
              (T.mu (iteratedShift T ω s) / T.mu s) *
                f (iteratedShift T ω s))
            t t0 /
            timeScaleExp T f t t0)) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.9]): for the iterated shift `ν = σ^ω` and a regressive
rd-continuous function `f`, if `h(t) := e_f(ν(t), t)`, then
`h^Δ(t) = ((ν^Δ f^ν) ⊖ f)(t) h(t)`, and moreover
`e_f(ν(t), t) = e_f(ν(t₀), t₀) e_{ν^Δ f^ν}(t, t₀) / e_f(t, t₀)`. -/
theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, with $\mathbb{T}^\kappa$ its set of points at which the delta derivative is defined. Let $\sigma$ be the forward jump operator, $\mu = \sigma - \mathrm{id}$ the graininess, and $\nu = \sigma^{\omega}$ the $\omega$-fold iterate of $\sigma$, for a fixed $\omega \in \mathbb{N}$.

Let $f : \mathbb{T} \to \mathbb{R}$ be regressive and rd-continuous, that is, $f \in \mathcal{R}_{\mathrm{rd}}(\mathbb{T})$. Let $t_0 \in \mathbb{T}$. Define two functions on $\mathbb{T}$:

- $h(t) = e_f(\nu(t), t)$, the time-scale exponential $e_f(\cdot,\cdot)$ evaluated at $(\nu(t), t)$.
- $g(\tau) = \dfrac{\mu(\nu(\tau))}{\mu(\tau)}\, f(\nu(\tau))$, which is $\nu^{\Delta}(\tau)\, f^{\nu}(\tau)$ with $f^{\nu} = f \circ \nu$.

Then the following two statements hold.

**(1) Delta derivative.** For every $t \in \mathbb{T}^\kappa$, $h$ is delta differentiable at $t$ with
$$
h^{\Delta}(t) = \big((g \ominus f)(t)\big)\, h(t),
$$
where $\ominus$ is the circle-minus operation $(a \ominus b)(t) = \dfrac{a(t) - b(t)}{1 + \mu(t)\, b(t)}$.

**(2) Exponential quotient identity.** For every $t \in \mathbb{T}$,
$$
e_f(\nu(t), t) = \frac{e_f(\nu(t_0), t_0)\; e_g(t, t_0)}{e_f(t, t_0)},
$$
i.e. $h(t) = h(t_0)\, e_g(t,t_0)/e_f(t,t_0)$.

## Notes on the translation

- The Lean file does not include the definitions of `TimeScale`, `R_rd`, `timeScaleExp`, `iteratedShift`, `iteratedShiftComp`, `circleMinus`, `IsDeltaDifferentiableAt`, or `kappa`. I have read them as their standard meanings in time-scale calculus, consistent with the docstring. The formula for $\ominus$ above is the standard one and assumes the usual regressivity condition $1 + \mu f \neq 0$.
- The hypotheses are exactly $f \in \mathcal{R}_{\mathrm{rd}}(\mathbb{T})$ and $t_0 \in \mathbb{T}$, together with the fixed $\omega \in \mathbb{N}$. The restriction $t \in \mathbb{T}^\kappa$ applies only to part (1), not to part (2).
- The statement is a conjunction of (1) and (2).
- The proof is left as `sorry` in the Lean code, so this is a statement only.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements concern the same objects and conclusions. The function $g(\tau) = \frac{\mu(\nu(\tau))}{\mu(\tau)} f(\nu(\tau))$ in B is exactly $\nu^{\Delta} f^{\nu}$ from A, since for $\nu = \sigma^{\omega}$ the derivative is $\nu^{\Delta}(\tau) = \mu(\nu(\tau))/\mu(\tau)$. The circle-minus operation, the delta derivative formula for $h$, and the exponential quotient identity all match, with the same quantifiers. The only differences are presentational: B makes explicit the rd-continuity hypothesis and the $\mathbb{T}^\kappa$ restriction on part (1), which A leaves implicit in its notation $\mathcal{R}$.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
universe u

noncomputable section

variable {T : Type u}

structure TimeScale (T : Type u) where
  sigma : T → T
  mu : T → ℝ
  toReal : T → ℝ
  mu_pos : ∀ t, 0 < mu t
  exp : (T → ℝ) → T → T → ℝ
  IsRdContinuous : (T → ℝ) → Prop

def delta (ts : TimeScale T) (f : T → ℝ) (t : T) : ℝ :=
  (f (ts.sigma t) - f t) / ts.mu t

def nu (ts : TimeScale T) (ω : ℕ) : T → T :=
  Nat.iterate ts.sigma ω

def nuReal (ts : TimeScale T) (ω : ℕ) : T → ℝ :=
  fun t => ts.toReal (nu ts ω t)

def nuDelta (ts : TimeScale T) (ω : ℕ) : T → ℝ :=
  delta ts (nuReal ts ω)

def nuDeltaMulFnu (ts : TimeScale T) (ω : ℕ) (f : T → ℝ) : T → ℝ :=
  fun t => nuDelta ts ω t * f (nu ts ω t)

def circleMinus (ts : TimeScale T) (p q : T → ℝ) : T → ℝ :=
  fun t => (p t - q t) / (1 + ts.mu t * q t)

def Regressive (ts : TimeScale T) (f : T → ℝ) : Prop :=
  ∀ t, 1 + ts.mu t * f t ≠ 0

def InR (ts : TimeScale T) (f : T → ℝ) : Prop :=
  Regressive ts f ∧ ts.IsRdContinuous f

theorem lemma_3_9 (ts : TimeScale T) (ω : ℕ) (t0 : T) (f : T → ℝ) (hf : InR ts f) :
    (let h : T → ℝ := fun t => ts.exp f (nu ts ω t) t;
     (∀ t, delta ts h t = circleMinus ts (nuDeltaMulFnu ts ω f) f t * h t) ∧
     (∀ t, ts.exp f (nu ts ω t) t = ts.exp f (nu ts ω t0) t0 *
       ts.exp (nuDeltaMulFnu ts ω f) t t0 / ts.exp f t t0)) := by
  sorry

end
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
## Mathematical reading of the Lean declaration

**Data.** Fix a type $T$ (universe $u$) and a structure $\mathbb{T}$ consisting of:
- a map $\sigma : T \to T$ (the forward jump),
- a function $\mu : T \to \mathbb{R}$ (the graininess) with $\mu(t) > 0$ for all $t \in T$,
- a map $\tau : T \to \mathbb{R}$ (the "toReal" embedding),
- a function $e : (T \to \mathbb{R}) \to T \to T \to \mathbb{R}$, written $e_p(t,s)$, which is an arbitrary given exponential-type function,
- a predicate $\mathrm{RdC}$ on functions $T \to \mathbb{R}$ (intended to mean rd-continuity).

No further axioms are assumed for $e$ or $\mathrm{RdC}$. In particular, the statement does not require that $e$ is the actual time-scale exponential.

**Definitions.**
- Delta-derivative: for $g : T \to \mathbb{R}$ and $t \in T$,
$$g^{\Delta}(t) = \frac{g(\sigma(t)) - g(t)}{\mu(t)}.$$
- Iterates: $\sigma^{\omega}$ is the $\omega$-fold iterate of $\sigma$, with $\sigma^{0} = \mathrm{id}$.
- $\tau_\omega(t) := \tau(\sigma^{\omega}(t))$, and $\nu\Delta_\omega := (\tau_\omega)^{\Delta}$. So $\nu\Delta_\omega(t) = \dfrac{\tau(\sigma^{\omega+1}(t)) - \tau(\sigma^{\omega}(t))}{\mu(t)}$.
- For $f : T \to \mathbb{R}$, define $g_{\omega,f}(t) := \nu\Delta_\omega(t)\cdot f(\sigma^{\omega}(t))$.
- Circle minus: for $p, q : T \to \mathbb{R}$,
$$(p \ominus q)(t) = \frac{p(t) - q(t)}{1 + \mu(t)\,q(t)}.$$
- $f$ is **regressive** if $1 + \mu(t) f(t) \neq 0$ for all $t \in T$.
- $f \in \mathcal{R}$ (written $\mathrm{InR}$) means: $f$ is regressive and $\mathrm{RdC}(f)$ holds.

**Theorem (lemma_3_9).** Let $\omega \in \mathbb{N}$, $t_0 \in T$, and let $f : T \to \mathbb{R}$ satisfy $f$ regressive and $\mathrm{RdC}(f)$. Define
$$h(t) := e_f(\sigma^{\omega}(t),\, t).$$
Then:

1. For all $t \in T$,
$$h^{\Delta}(t) = \big(g_{\omega,f} \ominus f\big)(t)\cdot h(t).$$

2. For all $t \in T$,
$$e_f(\sigma^{\omega}(t),\, t) = \frac{e_f(\sigma^{\omega}(t_0),\, t_0)\cdot e_{g_{\omega,f}}(t,\, t_0)}{e_f(t,\, t_0)}.$$

**Remarks on the Lean formalization.**
- The `let h := ...` in the statement is just the abbreviation $h(t) = e_f(\sigma^\omega(t), t)$ used in part 1.
- Division in Lean's `ℝ` is total with $x/0 = 0$. Part 2 divides by $e_f(t,t_0)$ with no hypothesis guaranteeing it is nonzero. Read literally, the statement uses this convention. A mathematically standard version would add the hypothesis $e_f(t,t_0) \neq 0$, but that is not part of the given statement, so it has not been added here.
- The proof is left as `sorry`, so the statement is not established by the given code.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

Statement B is not a faithful transcription of Statement A. In A, the time argument of the exponential is the real-valued function $\nu(t)$, and the derivative formula uses $\nu^\Delta f^\nu$. In B, the exponential is evaluated at the time-scale point $\sigma^\omega(t)$, the coefficient is $g_{\omega,f}(t)=\nu\Delta_\omega(t)\,f(\sigma^\omega(t))$ rather than $\nu^\Delta f^\nu$, and an extra parameter $\omega$ is introduced. B also takes $e$ as an arbitrary function with no axioms, so it is not the time-scale exponential. The missing hypothesis $e_f(t,t_0)\neq 0$ in part 2 is a further gap, but the main discrepancy is in the objects themselves.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Real.instDivInvMonoid', which is 'noncomputable' ×2; Unknown identifier `Function.iterate`; failed to compile definition, consider marking it as 'noncomputable' because it depends on 'delta', which is 'noncomputable'; failed to compile definition, consider marking it as 'noncomputable' because it depends on 'nuDelta', which is 'noncomputable' | 2 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
universe u

variable {T : Type u}

structure TimeScale (T : Type u) where
  sigma : T → T
  mu : T → ℝ
  toReal : T → ℝ
  mu_pos : ∀ t, 0 < mu t
  exp : (T → ℝ) → T → T → ℝ
  IsRdContinuous : (T → ℝ) → Prop

def delta (ts : TimeScale T) (f : T → ℝ) (t : T) : ℝ :=
  (f (ts.sigma t) - f t) / ts.mu t

def nu (ts : TimeScale T) (ω : ℕ) : T → T :=
  Function.iterate ts.sigma ω

def nuReal (ts : TimeScale T) (ω : ℕ) : T → ℝ :=
  fun t => ts.toReal (nu ts ω t)

def nuDelta (ts : TimeScale T) (ω : ℕ) : T → ℝ :=
  delta ts (nuReal ts ω)

def nuDeltaMulFnu (ts : TimeScale T) (ω : ℕ) (f : T → ℝ) : T → ℝ :=
  fun t => nuDelta ts ω t * f (nu ts ω t)

def circleMinus (ts : TimeScale T) (p q : T → ℝ) : T → ℝ :=
  fun t => (p t - q t) / (1 + ts.mu t * q t)

def Regressive (ts : TimeScale T) (f : T → ℝ) : Prop :=
  ∀ t, 1 + ts.mu t * f t ≠ 0

def InR (ts : TimeScale T) (f : T → ℝ) : Prop :=
  Regressive ts f ∧ ts.IsRdContinuous f

theorem lemma_3_9 (ts : TimeScale T) (ω : ℕ) (t0 : T) (f : T → ℝ) (hf : InR ts f) :
    (let h : T → ℝ := fun t => ts.exp f (nu ts ω t) t;
     (∀ t, delta ts h t = circleMinus ts (nuDeltaMulFnu ts ω f) f t * h t) ∧
     (∀ t, ts.exp f (nu ts ω t) t = ts.exp f (nu ts ω t0) t0 *
       ts.exp (nuDeltaMulFnu ts ω f) t t0 / ts.exp f t t0)) := by
  sorry
```

Compiler feedback sent back to the model:

```
error at line 13, col 4:
failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Real.instDivInvMonoid', which is 'noncomputable'

error at line 17, col 2:
Unknown identifier `Function.iterate`

error at line 22, col 4:
failed to compile definition, consider marking it as 'noncomputable' because it depends on 'delta', which is 'noncomputable'

error at line 25, col 4:
failed to compile definition, consider marking it as 'noncomputable' because it depends on 'nuDelta', which is 'noncomputable'

error at line 28, col 4:
failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Real.instDivInvMonoid', which is 'noncomputable'
```

- loogle `time scale` → (no hits) · error: Unknown identifier `time`

- leansearch `time scale delta derivative` → `fwdDiff_aux.fwdDiffₗ`, `sub_smul_dslope`, `Differential.logDeriv`, `dslope_same`, `deriv`, `lineDeriv`, `HasDerivAt`, `HasLineDerivAt` (dropped 1)

</details>

<details>
<summary>attempt 2</summary>

```lean
universe u

noncomputable section

variable {T : Type u}

structure TimeScale (T : Type u) where
  sigma : T → T
  mu : T → ℝ
  toReal : T → ℝ
  mu_pos : ∀ t, 0 < mu t
  exp : (T → ℝ) → T → T → ℝ
  IsRdContinuous : (T → ℝ) → Prop

def delta (ts : TimeScale T) (f : T → ℝ) (t : T) : ℝ :=
  (f (ts.sigma t) - f t) / ts.mu t

def nu (ts : TimeScale T) (ω : ℕ) : T → T :=
  Nat.iterate ts.sigma ω

def nuReal (ts : TimeScale T) (ω : ℕ) : T → ℝ :=
  fun t => ts.toReal (nu ts ω t)

def nuDelta (ts : TimeScale T) (ω : ℕ) : T → ℝ :=
  delta ts (nuReal ts ω)

def nuDeltaMulFnu (ts : TimeScale T) (ω : ℕ) (f : T → ℝ) : T → ℝ :=
  fun t => nuDelta ts ω t * f (nu ts ω t)

def circleMinus (ts : TimeScale T) (p q : T → ℝ) : T → ℝ :=
  fun t => (p t - q t) / (1 + ts.mu t * q t)

def Regressive (ts : TimeScale T) (f : T → ℝ) : Prop :=
  ∀ t, 1 + ts.mu t * f t ≠ 0

def InR (ts : TimeScale T) (f : T → ℝ) : Prop :=
  Regressive ts f ∧ ts.IsRdContinuous f

theorem lemma_3_9 (ts : TimeScale T) (ω : ℕ) (t0 : T) (f : T → ℝ) (hf : InR ts f) :
    (let h : T → ℝ := fun t => ts.exp f (nu ts ω t) t;
     (∀ t, delta ts h t = circleMinus ts (nuDeltaMulFnu ts ω f) f t * h t) ∧
     (∀ t, ts.exp f (nu ts ω t) t = ts.exp f (nu ts ω t0) t0 *
       ts.exp (nuDeltaMulFnu ts ω f) t t0 / ts.exp f t t0)) := by
  sorry

end
```

Compiler feedback sent back to the model:

```
warning at line 39, col 8:
declaration uses `sorry`
```

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.9]): if `f` is regressive and rd-continuous and
`ν = σ^ω` is an iterated shift, then for
`h(t) = e_f(ν(t), t)` one has
`h^Δ(t) = ((ν^Δ f^ν) ⊖ f)(t) h(t)`, and moreover
`e_f(ν(t), t) = e_f(ν(t₀), t₀) e_{ν^Δ f^ν}(t, t₀) / e_f(t, t₀)`. -/
theorem iteratedShift_exponential_deltaDerivative_and_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ) (hf : f ∈ R_rd T)
    (t0 : T.carrier) :
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => timeScaleExp T f (iteratedShift T ω s) s)
        t
        (circleMinus T
          (fun s : T.carrier =>
            (T.mu (iteratedShift T ω s) / T.mu s) *
              f (iteratedShift T ω s))
          f t *
          timeScaleExp T f (iteratedShift T ω t) t)) ∧
    (∀ t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) t =
        timeScaleExp T f (iteratedShift T ω t0) t0 *
          (timeScaleExp T
            (fun s : T.carrier =>
              (T.mu (iteratedShift T ω s) / T.mu s) *
                f (iteratedShift T ω s))
            t t0 /
            timeScaleExp T f t t0)) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale with carrier set $T$, and let $\omega \in \mathbb{N}$. Write $\nu = \sigma^{\omega}$ for the $\omega$-fold iterate of the forward jump operator $\sigma$, and let $\mu$ be the graininess function. Let $f : T \to \mathbb{R}$ be regressive and rd-continuous, i.e. $f \in \mathcal{R}_{rd}(\mathbb{T})$. Fix $t_0 \in T$.

Define
$$
g(s) := \frac{\mu(\nu(s))}{\mu(s)}\, f(\nu(s)), \qquad s \in T,
$$
which is the function $\nu^{\Delta} f^{\nu}$ in the source notation. Define $h(t) := e_f(\nu(t), t)$.

Then the following two statements hold.

**(1)** For every $t \in \mathbb{T}^{\kappa}$ (the points of $T$ that are not a maximum, so that $\sigma(t)$ is defined and the delta derivative makes sense), the function $h$ is delta-differentiable at $t$, and
$$
h^{\Delta}(t) = \big( g \ominus f \big)(t)\, h(t),
$$
where $a \ominus b$ denotes the circle-minus operation for regressive functions, $(a \ominus b)(t) = \dfrac{a(t) - b(t)}{1 + \mu(t)\, b(t)}$.

**(2)** For every $t \in T$,
$$
e_f(\nu(t), t) = e_f(\nu(t_0), t_0)\cdot \frac{e_g(t, t_0)}{e_f(t, t_0)}.
$$

## Remarks on the Lean statement

- The hypothesis `hf : f ∈ R_rd T` is the regressive and rd-continuous assumption on $f$.
- The first conjunct is restricted to $t \in \kappa(\mathbb{T})$, which is the standard domain on which the delta derivative is taken. The second conjunct holds for all $t \in T$.
- The definitions of `timeScaleExp`, `circleMinus`, `iteratedShift`, `kappa` and `IsDeltaDifferentiableAt` are not included in the snippet. I have read them as the standard objects: $e_f(\cdot,\cdot)$ is the time-scale exponential, $\ominus$ is circle-minus, $\sigma^{\omega}$ is the $\omega$-fold shift, and $\kappa$ gives $\mathbb{T}^{\kappa}$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

Both statements give the same identities: the delta derivative of $h(t)=e_f(\nu(t),t)$ equals $((\nu^\Delta f^\nu)\ominus f)\,h$, and $e_f(\nu(t),t)=e_f(\nu(t_0),t_0)\,e_{\nu^\Delta f^\nu}(t,t_0)/e_f(t,t_0)$. Lean's $g(s)=\mu(\nu(s))/\mu(s)\,f(\nu(s))$ is the source's $\nu^\Delta f^\nu$, provided that is the intended meaning of $\nu^\Delta$ for $\nu=\sigma^\omega$. I took that identification as given rather than verifying it from the source. The extra rd-continuity hypothesis is standard, since $\mathcal{R}$ is usually the regressive rd-continuous class. The restriction of part (1) to $\mathbb{T}^\kappa$ is just the domain on which the delta derivative exists.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.9]): if `f` is regressive and rd-continuous and
`ν = σ^ω` is an iterated shift, then for
`h(t) = e_f(ν(t), t)` one has
`h^Δ(t) = ((ν^Δ f^ν) ⊖ f)(t) h(t)`, and moreover
`e_f(ν(t), t) = e_f(ν(t₀), t₀) e_{ν^Δ f^ν}(t, t₀) / e_f(t, t₀)`. -/
theorem iteratedShift_exponential_deltaDerivative_and_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ) (hf : f ∈ R_rd T)
    (t0 : T.carrier) :
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => timeScaleExp T f (iteratedShift T ω s) s)
        t
        (circleMinus T
          (fun s : T.carrier =>
            (T.mu (iteratedShift T ω s) / T.mu s) *
              f (iteratedShift T ω s))
          f t *
          timeScaleExp T f (iteratedShift T ω t) t)) ∧
    (∀ t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) t =
        timeScaleExp T f (iteratedShift T ω t0) t0 *
          (timeScaleExp T
            (fun s : T.carrier =>
              (T.mu (iteratedShift T ω s) / T.mu s) *
                f (iteratedShift T ω s))
            t t0 /
            timeScaleExp T f t t0)) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1470, col 8:
declaration uses `sorry`

warning at line -1385, col 8:
declaration uses `sorry`

warning at line -1362, col 8:
declaration uses `sorry`

warning at line -1339, col 8:
declaration uses `sorry`

warning at line -1210, col 8:
declaration uses `sorry`

warning at line -1171, col 8:
declaration uses `sorry`

warning at line -1155, col 8:
declaration uses `sorry`

warning at line -1127, col 8:
declaration uses `sorry`

warning at line -1078, col 8:
declaration uses `sorry`

warning at line -1068, col 8:
declaration uses `sorry`

warning at line -1054, col 8:
declaration uses `sorry`

warning at line -1040, col 8:
declaration uses `sorry`

warning at line -982, col 8:
declaration uses `sorry`

warning at line -832, col 8:
declaration uses `sorry`

warning at line -805, col 8:
declaration uses `sorry`

warning at line -782, col 8:
declaration uses `sorry`

warning at line -702, col 8:
declaration uses `sorry`

warning at line -682, col 8:
declaration uses `sorry`

warning at line -638, col 8:
declaration uses `sorry`

warning at line -586, col 8:
declaration uses `sorry`

warning at line -568, col 8:
declaration uses `sorry`

warning at line -524, col 8:
declaration uses `sorry`

warning at line -499, col 8:
declaration uses `sorry`

warning at line -441, col 8:
declaration uses `sorry`

warning at line -429, col 8:
declaration uses `sorry`

warning at line -353, col 8:
declaration uses `sorry`

warning at line -289, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -225, col 8:
declaration uses `sorry`

warning at line -183, col 8:
declaration uses `sorry`

warning at line -133, col 8:
declaration uses `sorry`

warning at line -68, col 8:
declaration uses `sorry`

warning at line -52, col 8:
declaration uses `sorry`

warning at line -36, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 8, col 8:
declaration uses `sorry`

warning at line -869, col 8:
declaration uses `sorry`

warning at line -852, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **sorry left** |
| outcome as logged | Partial Structural | sorry_left |
| status / stop reason | success / success | partial / repetition |
| attempts | skeleton 1, goals 2 (1 solved) | 3 |
| cost | $0.27954 | $0.16692 |

### Whole-proof run

```lean
namespace TimeScale

theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  sorry

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 2 |
| 2 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |
| 3 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

- leansearch `TimeScale cauchyIntegral IsDeltaDifferentiableAt` → `Complex.circleIntegral_sub_inv_smul_of_differentiable_on_off_countable`, `DifferentiableOn.deriv_eq_smul_circleIntegral`, `Complex.differentiable_on_off_countable_deriv_eq_smul_circleIntegral`, `Complex.two_pi_I_inv_smul_circleIntegral_sub_inv_smul_of_differentiable_on_off_countable`, `intervalIntegral.differentiableOn_integral_of_continuous`, `Complex.circleIntegral_sub_inv_smul_of_differentiable_on_off_countable_aux`, `Complex.circleIntegral_sub_center_inv_smul_of_differentiable_on_off_countable`, `intervalIntegral.inv_smul_integral_comp_div_sub`

</details>

<details>
<summary>attempt 2</summary>

```lean
(empty)
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0)
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

</details>
