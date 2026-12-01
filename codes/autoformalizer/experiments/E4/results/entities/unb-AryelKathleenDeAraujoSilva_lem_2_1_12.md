# unb-AryelKathleenDeAraujoSilva_lem_2_1_12

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_lem_2_1_12.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | lemma |
| dependency depth | 8 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
For $f \in \mathcal{R}$, we have

\begin{equation*}
e_{f}(\nu(t), \nu(s))=e_{\nu^{\Delta} f^{\nu}}(t, s), \quad \forall s, t \in \mathbb{T} . \tag{2.8}
\end{equation*}
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✘ (other) | **✘** | $0.00507 |
| [no_context](#no_context) | ✔ (✘) | 2 | ✘ | ✘ (missing hypothesis) | **✘** | $0.01292 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✔ (none) | **✘** | $0.00441 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✘</summary>

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.10]): for `f ∈ R`, the iterated shift `ν = σ^ω`
satisfies
`e_f(ν(t), ν(s)) = e_{ν^Δ f^ν}(t, s)` for all `s, t`. -/
theorem iteratedShift_exponential_composition
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) :
    ∀ s t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T
          (fun τ : T.carrier =>
            (T.mu (iteratedShift T ω τ) / T.mu τ) *
              iteratedShiftComp T ω f τ)
          t s := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✘</summary>

```lean
universe u

structure IsolatedTimeScale where
  T : Type u
  sigma : T → T
  mu : T → ℝ
  delta : (T → ℝ) → T → ℝ
  deltaMap : (T → T) → T → ℝ
  exp : (T → ℝ) → T → T → ℝ
  R : Set (T → ℝ)

def iteratedShift (TS : IsolatedTimeScale.{u}) (ω : ℕ) : TS.T → TS.T :=
  fun t => TS.sigma^[ω] t

def iteratedShiftDeltaMul (TS : IsolatedTimeScale.{u}) (ω : ℕ)
    (f : TS.T → ℝ) : TS.T → ℝ :=
  fun t => TS.deltaMap (iteratedShift TS ω) t * f (iteratedShift TS ω t)

theorem exp_iterated_shift
    (TS : IsolatedTimeScale.{u}) (ω : ℕ) (f : TS.T → ℝ)
    (hf : f ∈ TS.R) :
    ∀ s t : TS.T,
      TS.exp f (iteratedShift TS ω t) (iteratedShift TS ω s)
        = TS.exp (iteratedShiftDeltaMul TS ω f) t s := by
  sorry
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.10]): for a regressive rd-continuous function `f` and
the iterated shift `ν = σ^ω`, one has
`e_f(ν(t), ν(s)) = e_{ν^Δ f^ν}(t, s)` for all `s, t`. -/
theorem iteratedShift_exponential_comp
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) :
    ∀ s t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T
          (fun τ : T.carrier =>
            (T.mu (iteratedShift T ω τ) / T.mu τ) *
              iteratedShiftComp T ω f τ)
          t s := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.10]): for `f ∈ R`, the iterated shift `ν = σ^ω`
satisfies
`e_f(ν(t), ν(s)) = e_{ν^Δ f^ν}(t, s)` for all `s, t`. -/
theorem iteratedShift_exponential_composition
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) :
    ∀ s t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T
          (fun τ : T.carrier =>
            (T.mu (iteratedShift T ω τ) / T.mu τ) *
              iteratedShiftComp T ω f τ)
          t s := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale with carrier set $T$. For $\tau \in T$, write $\mu(\tau)$ for the graininess $\mu(\tau) = \sigma(\tau) - \tau$, where $\sigma$ is the forward jump operator. Let $\omega \in \mathbb{N}$, and let $\nu = \sigma^{\omega}$ be the $\omega$-fold iterate of $\sigma$, so $\nu(\tau) = \sigma^{\omega}(\tau)$.

**Theorem.** Let $f : T \to \mathbb{R}$ be a function with $f \in \mathcal{R}_{\mathrm{rd}}(\mathbb{T})$, that is, $f$ is a regressive rd-continuous function on $\mathbb{T}$. Then for all $s, t \in T$,

$$
e_f\big(\nu(t),\, \nu(s)\big) \;=\; e_{g}(t,\, s),
$$

where $e_f(\cdot,\cdot)$ denotes the time-scale exponential function determined by $f$, and $g : T \to \mathbb{R}$ is the function

$$
g(\tau) \;=\; \frac{\mu(\nu(\tau))}{\mu(\tau)}\, f(\nu(\tau)), \qquad \tau \in T.
$$

In the notation of the source, $f^{\nu}(\tau) = f(\nu(\tau))$ and $\nu^{\Delta}(\tau) = \mu(\nu(\tau))/\mu(\tau)$, so $g = \nu^{\Delta} f^{\nu}$. This is the statement $e_f(\nu(t),\nu(s)) = e_{\nu^\Delta f^\nu}(t,s)$ for all $s, t$.

## Notes on the translation

- The Lean definitions of `TimeScale`, `iteratedShift`, `iteratedShiftComp`, `timeScaleExp`, `R_rd`, and `T.mu` were not provided. I have read them in their standard meanings: `iteratedShift T ω` is $\sigma^\omega$, `iteratedShiftComp T ω f` is $f \circ \sigma^\omega$, and `T.mu` is the graininess $\mu$. If any of these differ in the source, the translation should be adjusted.
- The factor $\mu(\nu(\tau))/\mu(\tau)$ requires $\mu(\tau) \neq 0$. In Lean, division by zero yields $0$, so at points with $\mu(\tau) = 0$ the formal right-hand side uses the value $0$ for this factor. The mathematical statement above implicitly assumes $\mu(\tau) > 0$ there, or else that the convention is taken into account. This is worth checking against the source.
- No hypotheses beyond $f \in \mathcal{R}_{\mathrm{rd}}$ are imposed on $\omega$, $s$, or $t$; the statement holds for all $\omega \in \mathbb{N}$ and all $s, t \in T$, as the Lean declaration says.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": false, "issue": "other"}

The two statements agree on the objects and the main identity. Statement B gives the same formula for $\nu^\Delta$ and the same $f^\nu$ as the source, and both quantify over all $s,t$ with $f$ regressive and rd-continuous. The mismatch is at points where $\mu(\tau)=0$. There $\nu(\tau)=\tau$, so the factor $\mu(\nu(\tau))/\mu(\tau)$ is $0/0$. Lean sets it to $0$, but the source's $\nu^\Delta$ is not defined by that quotient there, so the formal statement fixes a convention the source does not state. This is a well-definedness issue rather than a clean match, so I judge the two not equivalent.
```

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
universe u

structure IsolatedTimeScale where
  T : Type u
  sigma : T → T
  mu : T → ℝ
  delta : (T → ℝ) → T → ℝ
  deltaMap : (T → T) → T → ℝ
  exp : (T → ℝ) → T → T → ℝ
  R : Set (T → ℝ)

def iteratedShift (TS : IsolatedTimeScale.{u}) (ω : ℕ) : TS.T → TS.T :=
  fun t => TS.sigma^[ω] t

def iteratedShiftDeltaMul (TS : IsolatedTimeScale.{u}) (ω : ℕ)
    (f : TS.T → ℝ) : TS.T → ℝ :=
  fun t => TS.deltaMap (iteratedShift TS ω) t * f (iteratedShift TS ω t)

theorem exp_iterated_shift
    (TS : IsolatedTimeScale.{u}) (ω : ℕ) (f : TS.T → ℝ)
    (hf : f ∈ TS.R) :
    ∀ s t : TS.T,
      TS.exp f (iteratedShift TS ω t) (iteratedShift TS ω s)
        = TS.exp (iteratedShiftDeltaMul TS ω f) t s := by
  sorry
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: missing hypothesis

Lean back-translated to English by Haiku:

```markdown
## Translation

Let $\mathcal{T}$ be a type in universe $u$, and let the following data be given:

- a map $\sigma : \mathcal{T} \to \mathcal{T}$,
- a map $\mu : \mathcal{T} \to \mathbb{R}$,
- a map $\delta : (\mathcal{T} \to \mathbb{R}) \to \mathcal{T} \to \mathbb{R}$,
- a map $\delta_{\text{map}} : (\mathcal{T} \to \mathcal{T}) \to \mathcal{T} \to \mathbb{R}$,
- a map $\exp : (\mathcal{T} \to \mathbb{R}) \to \mathcal{T} \to \mathcal{T} \to \mathbb{R}$,
- a set $R \subseteq (\mathcal{T} \to \mathbb{R})$.

No further hypotheses are imposed on this data. For $n \in \mathbb{N}$, let $\sigma^n$ denote the $n$-fold iterate of $\sigma$, with $\sigma^0 = \mathrm{id}_{\mathcal{T}}$ and $\sigma^{n+1} = \sigma \circ \sigma^n$.

For $n \in \mathbb{N}$ and $f : \mathcal{T} \to \mathbb{R}$, define the function $\Delta_n f : \mathcal{T} \to \mathbb{R}$ by
$$(\Delta_n f)(t) = \delta_{\text{map}}(\sigma^n)(t)\cdot f(\sigma^n(t)).$$

**Theorem (exp_iterated_shift).** Let $n \in \mathbb{N}$ and let $f : \mathcal{T} \to \mathbb{R}$ satisfy $f \in R$. Then for all $s, t \in \mathcal{T}$,
$$\exp(f)\big(\sigma^n(t),\, \sigma^n(s)\big) = \exp(\Delta_n f)(t,\, s).$$

Here $\mu$ and $\delta$ do not appear in the statement, and the hypothesis is used only through $f \in R$. The conclusion does not assert that $\Delta_n f$ belongs to $R$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A is a theorem about time scales, where $e_f$ is the time-scale exponential, $\nu$ is a shift, and $\mathcal{R}$ is the set of regressive functions. Statement B abstracts this to arbitrary maps $\sigma$, $\delta$, $\delta_{\text{map}}$, $\exp$ and an arbitrary set $R$, with no hypotheses imposed. The identity in B is therefore not a faithful translation: without the defining properties of the time-scale exponential, the delta derivative, and the regressive class, the conclusion does not follow. The objects and the form of the identity match, but the hypotheses that make A true have been dropped.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | Unknown identifier `Function.iterate` | 4 |
| 2 | ✔ | ✔ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
universe u

structure IsolatedTimeScale where
  T : Type u
  sigma : T → T
  mu : T → ℝ
  delta : (T → ℝ) → T → ℝ
  deltaMap : (T → T) → T → ℝ
  exp : (T → ℝ) → T → T → ℝ
  R : Set (T → ℝ)

def iteratedShift (TS : IsolatedTimeScale.{u}) (ω : ℕ) : TS.T → TS.T :=
  Function.iterate TS.sigma ω

def iteratedShiftDeltaMul (TS : IsolatedTimeScale.{u}) (ω : ℕ)
    (f : TS.T → ℝ) : TS.T → ℝ :=
  fun t => TS.deltaMap (iteratedShift TS ω) t * f (iteratedShift TS ω t)

theorem exp_iterated_shift
    (TS : IsolatedTimeScale.{u}) (ω : ℕ) (f : TS.T → ℝ)
    (hf : f ∈ TS.R) :
    ∀ s t : TS.T,
      TS.exp f (iteratedShift TS ω t) (iteratedShift TS ω s)
        = TS.exp (iteratedShiftDeltaMul TS ω f) t s := by
  sorry
```

Compiler feedback sent back to the model:

```
error at line 13, col 2:
Unknown identifier `Function.iterate`
```

- leansearch `time scale delta derivative Hilger` → `Differential.logDeriv`, `deriv.star`, `HasFDerivAt`, `fwdDiff_aux.fwdDiffₗ`, `deriv`, `HasDerivAt`, `dslope_same`, `DifferentiableOn.of_dslope`

- leansearch `time scale exponential function regressive` → `Real.exp`, `Real.termRexp`, `Real.expMonoidHom`, `Complex.exp`, `EReal.expHomeomorph_apply`, `ExpGrowth.expGrowthSup_exp`, `Real.expPartialHomeomorph_apply`, `EReal.exp_monotone`

- loogle `"TimeScale"` → (no hits)

- loogle `"Hilger"` → (no hits)

</details>

<details>
<summary>attempt 2</summary>

```lean
universe u

structure IsolatedTimeScale where
  T : Type u
  sigma : T → T
  mu : T → ℝ
  delta : (T → ℝ) → T → ℝ
  deltaMap : (T → T) → T → ℝ
  exp : (T → ℝ) → T → T → ℝ
  R : Set (T → ℝ)

def iteratedShift (TS : IsolatedTimeScale.{u}) (ω : ℕ) : TS.T → TS.T :=
  fun t => TS.sigma^[ω] t

def iteratedShiftDeltaMul (TS : IsolatedTimeScale.{u}) (ω : ℕ)
    (f : TS.T → ℝ) : TS.T → ℝ :=
  fun t => TS.deltaMap (iteratedShift TS ω) t * f (iteratedShift TS ω t)

theorem exp_iterated_shift
    (TS : IsolatedTimeScale.{u}) (ω : ℕ) (f : TS.T → ℝ)
    (hf : f ∈ TS.R) :
    ∀ s t : TS.T,
      TS.exp f (iteratedShift TS ω t) (iteratedShift TS ω s)
        = TS.exp (iteratedShiftDeltaMul TS ω f) t s := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 19, col 8:
declaration uses `sorry`
```

- loogle `Nat.iterate` → `Nat.iterate`, `Function.Commute.iterate_self`, `Function.Commute.self_iterate`, `Function.iterate_id`, `Function.iterate_one`, `Function.Bijective.iterate`, `Function.Commute.iterate_iterate_self`, `Function.Injective.iterate`

- loogle `Function.iterate` → (no hits) · error: unknown identifier 'Function.iterate'

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.10]): for a regressive rd-continuous function `f` and
the iterated shift `ν = σ^ω`, one has
`e_f(ν(t), ν(s)) = e_{ν^Δ f^ν}(t, s)` for all `s, t`. -/
theorem iteratedShift_exponential_comp
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) :
    ∀ s t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T
          (fun τ : T.carrier =>
            (T.mu (iteratedShift T ω τ) / T.mu τ) *
              iteratedShiftComp T ω f τ)
          t s := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, with forward jump operator $\sigma$ and graininess $\mu(\tau)=\sigma(\tau)-\tau$. Let $\omega\in\mathbb{N}$, and let $\nu=\sigma^{\omega}$ denote the $\omega$-fold iterate of $\sigma$. Let $f:\mathbb{T}\to\mathbb{R}$ be a function with $f\in\mathcal{R}_{\mathrm{rd}}(\mathbb{T})$, that is, $f$ is regressive and rd-continuous.

**Claim.** For all $s,t\in\mathbb{T}$,
$$
e_f\big(\nu(t),\,\nu(s)\big)\;=\; e_{g}(t,s),
$$
where $e_h(t,s)$ denotes the time-scale exponential function of $h$, and $g:\mathbb{T}\to\mathbb{R}$ is the function
$$
g(\tau)=\frac{\mu(\nu(\tau))}{\mu(\tau)}\, f^{\nu}(\tau),\qquad \tau\in\mathbb{T}.
$$
Here $f^{\nu}$ denotes the composition $f\circ\nu$, so $f^{\nu}(\tau)=f(\sigma^{\omega}(\tau))$, and the factor $\mu(\nu(\tau))/\mu(\tau)$ is the delta derivative $\nu^{\Delta}(\tau)$ of the iterated shift. Thus $g=\nu^{\Delta}\,f^{\nu}$, and the statement can be written $e_f(\nu(t),\nu(s)) = e_{\nu^{\Delta}f^{\nu}}(t,s)$.

This is Lemma 3.10 in reference [8]. No hypotheses beyond $f\in\mathcal{R}_{\mathrm{rd}}(\mathbb{T})$ are stated in the Lean declaration.

**Caveat on the notation.** The identification of `iteratedShiftComp T ω f` with $f\circ\sigma^{\omega}$ and of the ratio `T.mu (iteratedShift T ω τ) / T.mu τ` with $\nu^{\Delta}(\tau)$ is inferred from the names and the docstring. The Lean source does not define these objects, so the reading above is an interpretation.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements assert the same identity under the same hypothesis $f\in\mathcal{R}$. The Lean object $g(\tau)=\frac{\mu(\nu(\tau))}{\mu(\tau)}f^{\nu}(\tau)$ matches $\nu^{\Delta}f^{\nu}$, since $(\sigma^\omega)^\Delta(\tau)=\mu(\sigma^\omega(\tau))/\mu(\tau)$. On $\mathbb{Z}$ with $\mu=1$, both sides reduce to $\prod_{k=s}^{t-1}(1+f(k+\omega))$, which is consistent with the claim.

One caveat: at right-dense points ($\mu(\tau)=0$), the Lean ratio becomes $0/0$, which is conventionally $0$, whereas the true delta derivative may differ. This does not affect the exponential, because those points contribute a factor of $1$ and have zero measure. I treat it as a non-issue rather than a mismatch, though it is the one place where the formal and informal objects are not literally identical.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.10]): for a regressive rd-continuous function `f` and
the iterated shift `ν = σ^ω`, one has
`e_f(ν(t), ν(s)) = e_{ν^Δ f^ν}(t, s)` for all `s, t`. -/
theorem iteratedShift_exponential_comp
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) :
    ∀ s t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T
          (fun τ : T.carrier =>
            (T.mu (iteratedShift T ω τ) / T.mu τ) *
              iteratedShiftComp T ω f τ)
          t s := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1494, col 8:
declaration uses `sorry`

warning at line -1409, col 8:
declaration uses `sorry`

warning at line -1386, col 8:
declaration uses `sorry`

warning at line -1363, col 8:
declaration uses `sorry`

warning at line -1234, col 8:
declaration uses `sorry`

warning at line -1195, col 8:
declaration uses `sorry`

warning at line -1179, col 8:
declaration uses `sorry`

warning at line -1151, col 8:
declaration uses `sorry`

warning at line -1102, col 8:
declaration uses `sorry`

warning at line -1092, col 8:
declaration uses `sorry`

warning at line -1078, col 8:
declaration uses `sorry`

warning at line -1064, col 8:
declaration uses `sorry`

warning at line -1006, col 8:
declaration uses `sorry`

warning at line -893, col 8:
declaration uses `sorry`

warning at line -876, col 8:
declaration uses `sorry`

warning at line -856, col 8:
declaration uses `sorry`

warning at line -829, col 8:
declaration uses `sorry`

warning at line -806, col 8:
declaration uses `sorry`

warning at line -726, col 8:
declaration uses `sorry`

warning at line -706, col 8:
declaration uses `sorry`

warning at line -662, col 8:
declaration uses `sorry`

warning at line -610, col 8:
declaration uses `sorry`

warning at line -592, col 8:
declaration uses `sorry`

warning at line -548, col 8:
declaration uses `sorry`

warning at line -523, col 8:
declaration uses `sorry`

warning at line -465, col 8:
declaration uses `sorry`

warning at line -453, col 8:
declaration uses `sorry`

warning at line -377, col 8:
declaration uses `sorry`

warning at line -313, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -299, col 8:
declaration uses `sorry`

warning at line -249, col 8:
declaration uses `sorry`

warning at line -207, col 8:
declaration uses `sorry`

warning at line -157, col 8:
declaration uses `sorry`

warning at line -92, col 8:
declaration uses `sorry`

warning at line -76, col 8:
declaration uses `sorry`

warning at line -60, col 8:
declaration uses `sorry`

warning at line -36, col 8:
declaration uses `sorry`

warning at line -16, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Dependency-Compromised** | **Semantic-Type** |
| outcome as logged | proved | semantic_type |
| status / stop reason | success / success | success / success |
| attempts | skeleton 2, goals 5 (5 solved) | 3 |
| cost | $0.07819 | $0.03575 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✘ |
| uses sorry | ✘ |
| axioms | — |
| errors (distinct) | Unknown constant `iteratedShift_exponential_composition` |

```lean
namespace TimeScale

lemma timeScaleExp_ne_zero (T : TimeScale) (p : T.carrier → ℝ) (t s : T.carrier) :
    timeScaleExp T p t s ≠ 0 := by
  unfold timeScaleExp
  split
  · exact ne_of_gt (Real.exp_pos _)
  · norm_num

theorem iteratedShift_exponential_composition
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) :
    ∀ s t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T
          (fun τ : T.carrier =>
            (T.mu (iteratedShift T ω τ) / T.mu τ) *
              iteratedShiftComp T ω f τ)
          t s := by
  intro s t
  let g : T.carrier → ℝ :=
    fun τ => (T.mu (iteratedShift T ω τ) / T.mu τ) * iteratedShiftComp T ω f τ
  let h : T.carrier → ℝ :=
    fun u => timeScaleExp T f (iteratedShift T ω u) u
  change timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
    timeScaleExp T g t s
  rcases time_scale_exponential_properties T f f hf hf with
    ⟨h0, h11, hsigma, hinv, hpair, hsem, hprod, hquot, hderiv⟩
  have hcalc :
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s =
        h t * timeScaleExp T f t s := by
    calc
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s
          = timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) *
              timeScaleExp T f (iteratedShift T ω s) s := by simp only [h]
      _ = timeScaleExp T f (iteratedShift T ω t) s := hsem _ _ _
      _ = timeScaleExp T f (iteratedShift T ω t) t * timeScaleExp T f t s :=
            (hsem _ _ _).symm
      _ = h t * timeScaleExp T f t s := by simp only [h]
  have hquot_t : h t = h s * timeScaleExp T g t s / timeScaleExp T f t s := by
    simpa only [h, g] using (iteratedShift_exponential_quotient T ω f hf s).2 t
  have hhs : h s ≠ 0 := by
    simpa only [h] using timeScaleExp_ne_zero T f (iteratedShift T ω s) s
  have hE : timeScaleExp T f t s ≠ 0 := timeScaleExp_ne_zero T f t s
  have hstep : h t * timeScaleExp T f t s = h s * timeScaleExp T g t s := by
    rw [hquot_t]
    field_simp [hE]
  have hmul : timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s
      = timeScaleExp T g t s * h s := by
    rw [hcalc, hstep, mul_comm]
  exact mul_right_cancel₀ hhs hmul

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | No goals to be solved ×2 | 0 |
| 2 | ✘ | ✘ | ✘ | unsolved goals | 0 |
| 3 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

lemma timeScaleExp_ne_zero (T : TimeScale) (p : T.carrier → ℝ) (t s : T.carrier) :
    timeScaleExp T p t s ≠ 0 := by
  unfold timeScaleExp
  split
  · exact ne_of_gt (Real.exp_pos _)
  · norm_num

theorem iteratedShift_exponential_composition
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) :
    ∀ s t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T
          (fun τ : T.carrier =>
            (T.mu (iteratedShift T ω τ) / T.mu τ) *
              iteratedShiftComp T ω f τ)
          t s := by
  intro s t
  let g : T.carrier → ℝ :=
    fun τ => (T.mu (iteratedShift T ω τ) / T.mu τ) * iteratedShiftComp T ω f τ
  let h : T.carrier → ℝ :=
    fun u => timeScaleExp T f (iteratedShift T ω u) u
  change timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
    timeScaleExp T g t s
  rcases time_scale_exponential_properties T f f hf hf with
    ⟨h0, h11, hsigma, hinv, hpair, hsem, hprod, hquot, hderiv⟩
  have hcalc :
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s =
        h t * timeScaleExp T f t s := by
    calc
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s
          = timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) *
              timeScaleExp T f (iteratedShift T ω s) s := by simp only [h]
      _ = timeScaleExp T f (iteratedShift T ω t) s := hsem _ _ _
      _ = timeScaleExp T f (iteratedShift T ω t) t * timeScaleExp T f t s :=
            (hsem _ _ _).symm
      _ = h t * timeScaleExp T f t s := by simp only [h]
  have hquot_t : h t = h s * timeScaleExp T g t s / timeScaleExp T f t s := by
    simpa only [h, g] using (iteratedShift_exponential_quotient T ω f hf s).2 t
  have hhs : h s ≠ 0 := by
    simpa only [h] using timeScaleExp_ne_zero T f (iteratedShift T ω s) s
  have hnonzero : timeScaleExp T f t s ≠ 0 := timeScaleExp_ne_zero T f t s
  calc
    timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s)
        = timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s / h s := by
            field_simp [hhs]; ring
    _ = (h t * timeScaleExp T f t s) / h s := by rw [hcalc]
    _ = ((h s * timeScaleExp T g t s / timeScaleExp T f t s) *
            timeScaleExp T f t s) / h s := by rw [hquot_t]
    _ = timeScaleExp T g t s := by
          field_simp [hnonzero, hhs]
          ring

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 48, col 30:
No goals to be solved

error at line 54, col 10:
No goals to be solved
```

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

lemma timeScaleExp_ne_zero (T : TimeScale) (p : T.carrier → ℝ) (t s : T.carrier) :
    timeScaleExp T p t s ≠ 0 := by
  unfold timeScaleExp
  split
  · exact ne_of_gt (Real.exp_pos _)
  · norm_num

theorem iteratedShift_exponential_composition
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) :
    ∀ s t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T
          (fun τ : T.carrier =>
            (T.mu (iteratedShift T ω τ) / T.mu τ) *
              iteratedShiftComp T ω f τ)
          t s := by
  intro s t
  let g : T.carrier → ℝ :=
    fun τ => (T.mu (iteratedShift T ω τ) / T.mu τ) * iteratedShiftComp T ω f τ
  let h : T.carrier → ℝ :=
    fun u => timeScaleExp T f (iteratedShift T ω u) u
  change timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
    timeScaleExp T g t s
  rcases time_scale_exponential_properties T f f hf hf with
    ⟨h0, h11, hsigma, hinv, hpair, hsem, hprod, hquot, hderiv⟩
  have hcalc :
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s =
        h t * timeScaleExp T f t s := by
    calc
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s
          = timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) *
              timeScaleExp T f (iteratedShift T ω s) s := by simp only [h]
      _ = timeScaleExp T f (iteratedShift T ω t) s := hsem _ _ _
      _ = timeScaleExp T f (iteratedShift T ω t) t * timeScaleExp T f t s :=
            (hsem _ _ _).symm
      _ = h t * timeScaleExp T f t s := by simp only [h]
  have hquot_t : h t = h s * timeScaleExp T g t s / timeScaleExp T f t s := by
    simpa only [h, g] using (iteratedShift_exponential_quotient T ω f hf s).2 t
  have hhs : h s ≠ 0 := by
    simpa only [h] using timeScaleExp_ne_zero T f (iteratedShift T ω s) s
  have hE : timeScaleExp T f t s ≠ 0 := timeScaleExp_ne_zero T f t s
  have hstep : h t * timeScaleExp T f t s = h s * timeScaleExp T g t s := by
    rw [hquot_t]
    field_simp [hE]
  have hmul : timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s
      = timeScaleExp T g t s * h s := by
    rw [hcalc, hstep]
  exact mul_right_cancel₀ hhs hmul

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 49, col 38:
unsolved goals
T : TimeScale
ω : ℕ
f : ↑T.carrier → ℝ
hf : f ∈ T.R_rd
s t : ↑T.carrier
g : ↑T.carrier → ℝ := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ
h : ↑T.carrier → ℝ := fun u => T.timeScaleExp f (T.iteratedShift ω u) u
h0 : ∀ (s t : ↑T.carrier), T.timeScaleExp (fun x => 0) t s = 1
h11 : ∀ (t : ↑T.carrier), T.timeScaleExp f t t = 1
hsigma : ∀ (t s : ↑T.carrier), T.timeScaleExp f (T.sigma t) s = (1 + T.mu t * f t) * T.timeScaleExp f t s
hinv : ∀ (t s : ↑T.carrier), (T.timeScaleExp f t s)⁻¹ = T.timeScaleExp (T.circleNeg f) t s
hpair :
  ∀ (t s : ↑T.carrier),
    T.timeScaleExp f t s = (T.timeScaleExp f s t)⁻¹ ∧ T.timeScaleExp f t s = T.timeScaleExp (T.circleNeg f) s t
hsem : ∀ (t s r : ↑T.carrier), T.timeScaleExp f t s * T.timeScaleExp f s r = T.timeScaleExp f t r
hprod : ∀ (t s : ↑T.carrier), T.timeScaleExp f t s * T.timeScaleExp f t s = T.timeScaleExp (T.circlePlus f f) t s
hquot : ∀ (t s : ↑T.carrier), T.timeScaleExp f t s / T.timeScaleExp f t s = T.timeScaleExp (T.circleMinus f f) t s
hderiv :
  ∀ (s t : ↑T.carrier),
    t ∈ T.kappa →
      T.IsDeltaDifferentiableAt (fun u => (T.timeScaleExp f u s)⁻¹) t (-f t / T.timeScaleExp f (T.sigma t) s)
hcalc : T.timeScaleExp f (T.iteratedShift ω t) (T.iteratedShift ω s) * h s = h t * T.timeScaleExp f t s
hquot_t : h t = h s * T.timeScaleExp g t s / T.timeScaleExp f t s
hhs : h s ≠ 0
hE : T.timeScaleExp f t s ≠ 0
hstep : h t * T.timeScaleExp f t s = h s * T.timeScaleExp g t s
⊢ h s * T.timeScaleExp g t s = T.timeScaleExp g t s * h s
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

lemma timeScaleExp_ne_zero (T : TimeScale) (p : T.carrier → ℝ) (t s : T.carrier) :
    timeScaleExp T p t s ≠ 0 := by
  unfold timeScaleExp
  split
  · exact ne_of_gt (Real.exp_pos _)
  · norm_num

theorem iteratedShift_exponential_composition
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) :
    ∀ s t : T.carrier,
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T
          (fun τ : T.carrier =>
            (T.mu (iteratedShift T ω τ) / T.mu τ) *
              iteratedShiftComp T ω f τ)
          t s := by
  intro s t
  let g : T.carrier → ℝ :=
    fun τ => (T.mu (iteratedShift T ω τ) / T.mu τ) * iteratedShiftComp T ω f τ
  let h : T.carrier → ℝ :=
    fun u => timeScaleExp T f (iteratedShift T ω u) u
  change timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) =
    timeScaleExp T g t s
  rcases time_scale_exponential_properties T f f hf hf with
    ⟨h0, h11, hsigma, hinv, hpair, hsem, hprod, hquot, hderiv⟩
  have hcalc :
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s =
        h t * timeScaleExp T f t s := by
    calc
      timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s
          = timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) *
              timeScaleExp T f (iteratedShift T ω s) s := by simp only [h]
      _ = timeScaleExp T f (iteratedShift T ω t) s := hsem _ _ _
      _ = timeScaleExp T f (iteratedShift T ω t) t * timeScaleExp T f t s :=
            (hsem _ _ _).symm
      _ = h t * timeScaleExp T f t s := by simp only [h]
  have hquot_t : h t = h s * timeScaleExp T g t s / timeScaleExp T f t s := by
    simpa only [h, g] using (iteratedShift_exponential_quotient T ω f hf s).2 t
  have hhs : h s ≠ 0 := by
    simpa only [h] using timeScaleExp_ne_zero T f (iteratedShift T ω s) s
  have hE : timeScaleExp T f t s ≠ 0 := timeScaleExp_ne_zero T f t s
  have hstep : h t * timeScaleExp T f t s = h s * timeScaleExp T g t s := by
    rw [hquot_t]
    field_simp [hE]
  have hmul : timeScaleExp T f (iteratedShift T ω t) (iteratedShift T ω s) * h s
      = timeScaleExp T g t s * h s := by
    rw [hcalc, hstep, mul_comm]
  exact mul_right_cancel₀ hhs hmul

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1496, col 8:
declaration uses `sorry`

warning at line -1411, col 8:
declaration uses `sorry`

warning at line -1388, col 8:
declaration uses `sorry`

warning at line -1365, col 8:
declaration uses `sorry`

warning at line -1236, col 8:
declaration uses `sorry`

warning at line -1197, col 8:
declaration uses `sorry`

warning at line -1181, col 8:
declaration uses `sorry`

warning at line -1153, col 8:
declaration uses `sorry`

warning at line -1104, col 8:
declaration uses `sorry`

warning at line -1094, col 8:
declaration uses `sorry`

warning at line -1080, col 8:
declaration uses `sorry`

warning at line -1066, col 8:
declaration uses `sorry`

warning at line -1008, col 8:
declaration uses `sorry`

warning at line -895, col 8:
declaration uses `sorry`

warning at line -878, col 8:
declaration uses `sorry`

warning at line -858, col 8:
declaration uses `sorry`

warning at line -831, col 8:
declaration uses `sorry`

warning at line -808, col 8:
declaration uses `sorry`

warning at line -728, col 8:
declaration uses `sorry`

warning at line -708, col 8:
declaration uses `sorry`

warning at line -664, col 8:
declaration uses `sorry`

warning at line -612, col 8:
declaration uses `sorry`

warning at line -594, col 8:
declaration uses `sorry`

warning at line -550, col 8:
declaration uses `sorry`

warning at line -525, col 8:
declaration uses `sorry`

warning at line -467, col 8:
declaration uses `sorry`

warning at line -455, col 8:
declaration uses `sorry`

warning at line -379, col 8:
declaration uses `sorry`

warning at line -315, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -301, col 8:
declaration uses `sorry`

warning at line -251, col 8:
declaration uses `sorry`

warning at line -209, col 8:
declaration uses `sorry`

warning at line -159, col 8:
declaration uses `sorry`

warning at line -94, col 8:
declaration uses `sorry`

warning at line -78, col 8:
declaration uses `sorry`

warning at line -62, col 8:
declaration uses `sorry`

warning at line -38, col 8:
declaration uses `sorry`

warning at line -18, col 8:
declaration uses `sorry`

warning at line 3, col 6:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.timeScaleExp_ne_zero`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`

warning at line 10, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.iteratedShift_exponential_composition`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>
