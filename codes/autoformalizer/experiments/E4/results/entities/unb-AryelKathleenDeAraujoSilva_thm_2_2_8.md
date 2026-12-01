# unb-AryelKathleenDeAraujoSilva_thm_2_2_8

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_2_2_8.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 9 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
If $p \in \mathcal{P} \cap \mathcal{R}$, then

\begin{equation*}
e_{p}(\nu(t), t) \text { is independent of } t \in \mathbb{T} \tag{2.12}
\end{equation*}

and

\begin{equation*}
e_{p}(\nu(t), \nu(s))=e_{p}(t, s) \text { for all } s, t, \in \mathbb{T} \text {. } \tag{2.13}
\end{equation*}
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✔ | ✔ (other) | **✔** | $0.00461 |
| [no_context](#no_context) | ✔ (✔) | 1 | ✘ | ✘ (wrong object) | **✘** | $0.00925 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✘ (wrong object) | **✘** | $0.00465 |

Lean statements side by side:

<details>
<summary>full · **✔ ✔ ✔**</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.9]): if `p` is `ω`-periodic and regressive
rd-continuous, then `e_p(ν(t), t)` is independent of `t`, and
`e_p(ν(t), ν(s)) = e_p(t, s)` for all `s, t`, where `ν = σ^ω`. -/
theorem periodic_exponential_iteratedShift_properties
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω) (hpr : p ∈ R_rd T) :
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) t =
        timeScaleExp T p (iteratedShift T ω s) s) ∧
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T p t s) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✘</summary>

```lean
structure TimeScale where
  T : Type
  sigma : T → T
  mu : T → ℝ
  nuDelta : ℕ → T → ℝ
  IsRdContinuous : (T → ℝ) → Prop
  IsExponential : (T → ℝ) → (T → T → ℝ) → Prop

def iteratedShift (ts : TimeScale) (ω : ℕ) : ts.T → ts.T := ts.sigma^[ω]

def IsPeriodic (ts : TimeScale) (ω : ℕ) (p : ts.T → ℝ) : Prop :=
  ∀ t : ts.T, ts.nuDelta ω t * p (iteratedShift ts ω t) = p t

def IsRegressive (ts : TimeScale) (p : ts.T → ℝ) : Prop :=
  ∀ t : ts.T, 1 + ts.mu t * p t ≠ 0

theorem periodic_exponential_independent_and_shift_invariant
    (ts : TimeScale) (ω : ℕ) (p : ts.T → ℝ) (e_p : ts.T → ts.T → ℝ)
    (hP : IsPeriodic ts ω p)
    (hR : IsRegressive ts p)
    (hRd : ts.IsRdContinuous p)
    (he : ts.IsExponential p e_p) :
    (∀ t₁ t₂ : ts.T, e_p (iteratedShift ts ω t₁) t₁ = e_p (iteratedShift ts ω t₂) t₂) ∧
    (∀ s t : ts.T, e_p (iteratedShift ts ω t) (iteratedShift ts ω s) = e_p t s) := by
  sorry
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✘</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.9]): if `p` is `ω`-periodic and regressive
rd-continuous, then `e_p(ν(t), t)` is independent of `t`, and
`e_p(ν(t), ν(s)) = e_p(t, s)` for all `s, t`. -/
theorem omegaPeriodic_exponential_iteratedShift_properties
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω) (hpR : p ∈ R_rd T) :
    (∀ t s : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) t =
        timeScaleExp T p (iteratedShift T ω s) s) ∧
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T p t s) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.9]): if `p` is `ω`-periodic and regressive
rd-continuous, then `e_p(ν(t), t)` is independent of `t`, and
`e_p(ν(t), ν(s)) = e_p(t, s)` for all `s, t`, where `ν = σ^ω`. -/
theorem periodic_exponential_iteratedShift_properties
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω) (hpr : p ∈ R_rd T) :
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) t =
        timeScaleExp T p (iteratedShift T ω s) s) ∧
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T p t s) := by
  sorry

end TimeScale
```

CriticLean 32B: **✔** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
**Translation**

Let $\mathbb{T}$ be a time scale, and let $\omega \in \mathbb{N}$. Let $p : \mathbb{T} \to \mathbb{R}$ be a function such that:

- $p$ is $\omega$-periodic, i.e. $p \in \texttt{omegaPeriodicFunctions}\ \mathbb{T}\ \omega$, and
- $p$ is regressive and rd-continuous, i.e. $p \in R_{\text{rd}}\ \mathbb{T}$.

Let $\nu = \sigma^{\omega}$ denote the $\omega$-fold iterate of the forward jump operator $\sigma$, so $\nu(t) = \sigma^{\omega}(t)$ (this is `iteratedShift T ω t`). Let $e_p(\cdot,\cdot)$ denote the time-scale exponential function determined by $p$ (`timeScaleExp T p`). Then the following two statements hold.

1. For all $s, t \in \mathbb{T}$,
$$e_p(\nu(t), t) = e_p(\nu(s), s).$$
In other words, the function $t \mapsto e_p(\nu(t), t)$ is constant on $\mathbb{T}$.

2. For all $s, t \in \mathbb{T}$,
$$e_p(\nu(t), \nu(s)) = e_p(t, s).$$

The conjunction of (1) and (2) is the claim. This is the statement of [8, Theorem 4.9], as recorded in the docstring.

**Notes**

- The hypotheses are exactly those in the Lean declaration: $\omega$-periodicity of $p$ and membership of $p$ in $R_{\text{rd}}$. No further assumptions are used.
- I have translated the names of the Lean definitions (`omegaPeriodicFunctions`, `R_rd`, `iteratedShift`, `timeScaleExp`) by their evident meanings, since their definitions are not shown. The formal meanings should be checked against the library definitions.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

The two statements match in objects, hypotheses, and conclusion. Statement A's $\mathcal{P}\cap\mathcal{R}$ is $\omega$-periodic and regressive. Statement B adds rd-continuity, but in the standard setting (Bohner–Peterson) the regressive class $\mathcal{R}$ already consists of rd-continuous regressive functions, so $R_{\text{rd}}$ is the same class. The conclusion in B is the conjunction of constancy of $e_p(\nu(t),t)$ in $t$ (stated as equality for all $s,t$) and the identity $e_p(\nu(t),\nu(s))=e_p(t,s)$, which is exactly (2.12) and (2.13). The only residual point is that B fixes a particular $\omega\in\mathbb{N}$ rather than quantifying over periods, which is a presentational difference rather than a mathematical one. The "issue" field is therefore a placeholder; no substantive issue was found.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
structure TimeScale where
  T : Type
  sigma : T → T
  mu : T → ℝ
  nuDelta : ℕ → T → ℝ
  IsRdContinuous : (T → ℝ) → Prop
  IsExponential : (T → ℝ) → (T → T → ℝ) → Prop

def iteratedShift (ts : TimeScale) (ω : ℕ) : ts.T → ts.T := ts.sigma^[ω]

def IsPeriodic (ts : TimeScale) (ω : ℕ) (p : ts.T → ℝ) : Prop :=
  ∀ t : ts.T, ts.nuDelta ω t * p (iteratedShift ts ω t) = p t

def IsRegressive (ts : TimeScale) (p : ts.T → ℝ) : Prop :=
  ∀ t : ts.T, 1 + ts.mu t * p t ≠ 0

theorem periodic_exponential_independent_and_shift_invariant
    (ts : TimeScale) (ω : ℕ) (p : ts.T → ℝ) (e_p : ts.T → ts.T → ℝ)
    (hP : IsPeriodic ts ω p)
    (hR : IsRegressive ts p)
    (hRd : ts.IsRdContinuous p)
    (he : ts.IsExponential p e_p) :
    (∀ t₁ t₂ : ts.T, e_p (iteratedShift ts ω t₁) t₁ = e_p (iteratedShift ts ω t₂) t₂) ∧
    (∀ s t : ts.T, e_p (iteratedShift ts ω t) (iteratedShift ts ω s) = e_p t s) := by
  sorry
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
**Setting.** A time scale structure consists of:
- a set $\mathbb{T}$;
- a map $\sigma : \mathbb{T} \to \mathbb{T}$;
- a function $\mu : \mathbb{T} \to \mathbb{R}$;
- for each $\omega \in \mathbb{N}$, a function $\nu_\omega : \mathbb{T} \to \mathbb{R}$ (written `nuDelta ω t`);
- a predicate $\mathrm{IsRdContinuous}$ on functions $\mathbb{T} \to \mathbb{R}$;
- a predicate $\mathrm{IsExponential}$ on pairs $(p, e)$, where $p : \mathbb{T} \to \mathbb{R}$ and $e : \mathbb{T} \times \mathbb{T} \to \mathbb{R}$.

No axioms are imposed on these data beyond their types.

**Auxiliary notions.**
- $\sigma^\omega$ denotes the $\omega$-fold iterate of $\sigma$, with $\sigma^0 = \mathrm{id}$.
- A function $p : \mathbb{T} \to \mathbb{R}$ is **$\omega$-periodic** if $\nu_\omega(t)\,p(\sigma^\omega(t)) = p(t)$ for all $t \in \mathbb{T}$.
- A function $p : \mathbb{T} \to \mathbb{R}$ is **regressive** if $1 + \mu(t)\,p(t) \neq 0$ for all $t \in \mathbb{T}$.

**Theorem.** Let $\omega \in \mathbb{N}$, let $p : \mathbb{T} \to \mathbb{R}$, and let $e_p : \mathbb{T} \times \mathbb{T} \to \mathbb{R}$. Assume:
1. (hP) $p$ is $\omega$-periodic;
2. (hR) $p$ is regressive;
3. (hRd) $\mathrm{IsRdContinuous}(p)$ holds;
4. (he) $\mathrm{IsExponential}(p, e_p)$ holds.

Then both of the following hold:

1. **(Independence of base point.)** For all $t_1, t_2 \in \mathbb{T}$,
$$e_p(\sigma^\omega(t_1), t_1) = e_p(\sigma^\omega(t_2), t_2).$$
That is, the value of $e_p(\sigma^\omega(t), t)$ does not depend on $t$.

2. **(Shift invariance.)** For all $s, t \in \mathbb{T}$,
$$e_p(\sigma^\omega(t), \sigma^\omega(s)) = e_p(t, s).$$
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

Statement A is stated with the shift map $\nu$, while Statement B uses the iterate $\sigma^\omega$ and defines $\omega$-periodicity through $\nu_\omega$. Statement B also adds an rd-continuity hypothesis that A does not state explicitly. The "wrong object" label reflects the first and most substantive mismatch. The two conclusions otherwise match in form.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
structure TimeScale where
  T : Type
  sigma : T → T
  mu : T → ℝ
  nuDelta : ℕ → T → ℝ
  IsRdContinuous : (T → ℝ) → Prop
  IsExponential : (T → ℝ) → (T → T → ℝ) → Prop

def iteratedShift (ts : TimeScale) (ω : ℕ) : ts.T → ts.T := ts.sigma^[ω]

def IsPeriodic (ts : TimeScale) (ω : ℕ) (p : ts.T → ℝ) : Prop :=
  ∀ t : ts.T, ts.nuDelta ω t * p (iteratedShift ts ω t) = p t

def IsRegressive (ts : TimeScale) (p : ts.T → ℝ) : Prop :=
  ∀ t : ts.T, 1 + ts.mu t * p t ≠ 0

theorem periodic_exponential_independent_and_shift_invariant
    (ts : TimeScale) (ω : ℕ) (p : ts.T → ℝ) (e_p : ts.T → ts.T → ℝ)
    (hP : IsPeriodic ts ω p)
    (hR : IsRegressive ts p)
    (hRd : ts.IsRdContinuous p)
    (he : ts.IsExponential p e_p) :
    (∀ t₁ t₂ : ts.T, e_p (iteratedShift ts ω t₁) t₁ = e_p (iteratedShift ts ω t₂) t₂) ∧
    (∀ s t : ts.T, e_p (iteratedShift ts ω t) (iteratedShift ts ω s) = e_p t s) := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 17, col 8:
declaration uses `sorry`
```

- leansearch `time scale delta derivative exponential function regressive periodic` → `Circle.exp_sub_two_pi`, `Real.deriv_exp`, `Function.Periodic`, `Real.exp`, `Real.hasDerivAt_exp`, `hasDerivAt_exp`, `Real.iter_deriv_exp`, `Circle.periodic_exp`

- loogle `TimeScale` → (no hits) · error: unknown identifier 'TimeScale'

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.9]): if `p` is `ω`-periodic and regressive
rd-continuous, then `e_p(ν(t), t)` is independent of `t`, and
`e_p(ν(t), ν(s)) = e_p(t, s)` for all `s, t`. -/
theorem omegaPeriodic_exponential_iteratedShift_properties
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω) (hpR : p ∈ R_rd T) :
    (∀ t s : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) t =
        timeScaleExp T p (iteratedShift T ω s) s) ∧
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T p t s) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $\mathbb{T}$ be a time scale, with carrier set $T$ (so the variables $t, s$ range over points of $T$). Let $\omega \in \mathbb{N}$, and let $p : T \to \mathbb{R}$ be a function such that:

- $p \in \mathcal{P}_\omega(\mathbb{T})$, i.e. $p$ is $\omega$-periodic on $\mathbb{T}$ (the set `omegaPeriodicFunctions T ω`), and
- $p \in \mathcal{R}_{rd}(\mathbb{T})$, i.e. $p$ is regressive and rd-continuous on $\mathbb{T}$ (the set `R_rd T`).

Write $\sigma_\omega(t)$ for `iteratedShift T ω t`, the $\omega$-fold shift of $t$ on $\mathbb{T}$, and write $e_p(a, b)$ for `timeScaleExp T p a b`, the time-scale exponential function of $p$ evaluated at $a$ and $b$.

Then the following two statements hold:

1. **(Independence of $t$.)** For all $t, s \in T$,
$$e_p\big(\sigma_\omega(t),\, t\big) = e_p\big(\sigma_\omega(s),\, s\big).$$
Equivalently, the map $t \mapsto e_p(\sigma_\omega(t), t)$ is constant on $T$.

2. **(Shift invariance of the exponential.)** For all $s, t \in T$,
$$e_p\big(\sigma_\omega(t),\, \sigma_\omega(s)\big) = e_p(t, s).$$

**Notes on the translation.**
- The docstring writes the shift as $\nu(t)$, the backward jump operator, and the Lean name is `iteratedShift`. I have kept the generic notation $\sigma_\omega$ because the definition of `iteratedShift` was not given. If it is the $\omega$-fold backward shift $\nu^{\omega}$, substitute $\nu^{\omega}$ throughout.
- No hypotheses were added or removed. The conclusion is a conjunction of the two displayed equalities, quantified over all points of $T$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

Statement A concerns the single backward jump operator ν, while Statement B concerns the ω-fold iterated shift σ_ω (`iteratedShift`). The translation notes leave σ_ω undefined and do not confirm that it equals ν^ω, so the two statements may not be about the same map. Statement B also parametrizes periodicity by ω ∈ ℕ, whereas A uses the class 𝒫 without that parameter. The rest of the setup (regressive, rd-continuous, quantification over the time scale) lines up.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.9]): if `p` is `ω`-periodic and regressive
rd-continuous, then `e_p(ν(t), t)` is independent of `t`, and
`e_p(ν(t), ν(s)) = e_p(t, s)` for all `s, t`. -/
theorem omegaPeriodic_exponential_iteratedShift_properties
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω) (hpR : p ∈ R_rd T) :
    (∀ t s : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) t =
        timeScaleExp T p (iteratedShift T ω s) s) ∧
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T p t s) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1577, col 8:
declaration uses `sorry`

warning at line -1492, col 8:
declaration uses `sorry`

warning at line -1469, col 8:
declaration uses `sorry`

warning at line -1446, col 8:
declaration uses `sorry`

warning at line -1317, col 8:
declaration uses `sorry`

warning at line -1278, col 8:
declaration uses `sorry`

warning at line -1262, col 8:
declaration uses `sorry`

warning at line -1234, col 8:
declaration uses `sorry`

warning at line -1185, col 8:
declaration uses `sorry`

warning at line -1175, col 8:
declaration uses `sorry`

warning at line -1161, col 8:
declaration uses `sorry`

warning at line -1147, col 8:
declaration uses `sorry`

warning at line -1089, col 8:
declaration uses `sorry`

warning at line -976, col 8:
declaration uses `sorry`

warning at line -959, col 8:
declaration uses `sorry`

warning at line -939, col 8:
declaration uses `sorry`

warning at line -912, col 8:
declaration uses `sorry`

warning at line -889, col 8:
declaration uses `sorry`

warning at line -809, col 8:
declaration uses `sorry`

warning at line -789, col 8:
declaration uses `sorry`

warning at line -745, col 8:
declaration uses `sorry`

warning at line -693, col 8:
declaration uses `sorry`

warning at line -675, col 8:
declaration uses `sorry`

warning at line -631, col 8:
declaration uses `sorry`

warning at line -606, col 8:
declaration uses `sorry`

warning at line -548, col 8:
declaration uses `sorry`

warning at line -536, col 8:
declaration uses `sorry`

warning at line -460, col 8:
declaration uses `sorry`

warning at line -396, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -382, col 8:
declaration uses `sorry`

warning at line -332, col 8:
declaration uses `sorry`

warning at line -290, col 8:
declaration uses `sorry`

warning at line -240, col 8:
declaration uses `sorry`

warning at line -175, col 8:
declaration uses `sorry`

warning at line -159, col 8:
declaration uses `sorry`

warning at line -143, col 8:
declaration uses `sorry`

warning at line -119, col 8:
declaration uses `sorry`

warning at line -99, col 8:
declaration uses `sorry`

warning at line -76, col 8:
declaration uses `sorry`

warning at line -39, col 8:
declaration uses `sorry`

warning at line -27, col 8:
declaration uses `sorry`

warning at line -10, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **Semantic-Type** |
| outcome as logged | Partial Structural | semantic_type |
| status / stop reason | success / success | success / success |
| attempts | skeleton 1, goals 4 (4 solved) | 2 |
| cost | $0.20710 | $0.10177 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✘ |
| uses sorry | ✘ |
| axioms | — |
| errors (distinct) | Unknown constant `periodic_exponential_iteratedShift_properties` |

```lean
namespace TimeScale

theorem periodic_exponential_iteratedShift_properties
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω) (hpr : p ∈ R_rd T) :
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) t =
        timeScaleExp T p (iteratedShift T ω s) s) ∧
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T p t s) := by
  let h : T.carrier → ℝ :=
    fun t => timeScaleExp T p (iteratedShift T ω t) t
  let g : T.carrier → ℝ :=
    fun τ =>
      (T.mu (iteratedShift T ω τ) / T.mu τ) *
        iteratedShiftComp T ω p τ
  let c : T.carrier → ℝ := circleMinus T p p

  have hp' : IsOmegaPeriodic T ω p := by
    simpa [omegaPeriodicFunctions] using hp

  have hg : ∀ t : T.carrier, t ∈ kappa T → g t = p t := by
    intro t ht
    simpa [g] using hp' t ht

  have hgroup :=
    regressive_group_circle_operations_reformalized T p p hpr hpr
  have hc_zero : ∀ t : T.carrier, t ∈ kappa T → c t = 0 := by
    intro t ht
    simpa [c] using hgroup.1 t ht
  have hc_rd : c ∈ R_rd T := by
    simpa [c] using hgroup.2.2.1

  rcases time_scale_exponential_properties T p p hpr hpr with
    ⟨hzeroExp, hself, hsigma, hinv, hinvBoth, hmulExp, hplusExp,
      hminusExp, hderInv⟩

  have h_exp_ne_zero : ∀ a b : T.carrier, timeScaleExp T p a b ≠ 0 := by
    intro a b
    have hmul : timeScaleExp T p a b * timeScaleExp T p b a = 1 := by
      have h := hmulExp a b a
      simpa [hself a] using h
    intro hzero
    rw [hzero, zero_mul] at hmul
    exact zero_ne_one hmul

  have hceq : ∀ t s : T.carrier, timeScaleExp T c t s = 1 := by
    intro t s
    have h := hminusExp t s
    have hdiv : timeScaleExp T p t s / timeScaleExp T p t s = 1 :=
      div_self (h_exp_ne_zero t s)
    calc
      timeScaleExp T c t s =
          timeScaleExp T p t s / timeScaleExp T p t s := by
        simpa [c] using h.symm
      _ = 1 := hdiv

  have h_const_from : ∀ t0 : T.carrier, ∀ t : T.carrier, h t = h t0 := by
    intro t0
    have hquot := iteratedShift_exponential_quotient T ω p hpr t0
    have hder :
        ∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T h t (circleMinus T g p t * h t) := by
      intro t ht
      simpa [h, g] using hquot.1 t ht

    have hh_sol :
        ∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T h t (c t * h t) := by
      intro t ht
      have hder_t := hder t ht
      have hcg : circleMinus T g p t = c t := by
        have hcg' : circleMinus T g p t = circleMinus T p p t := by
          simp [circleMinus, circlePlus, circleNeg, hg t ht]
        simpa [c] using hcg'
      simpa [hcg] using hder_t

    let E : FirstOrderLinearDynamicEquation T := ⟨c⟩
    have hE : E.IsRegressive := by
      simpa [E, FirstOrderLinearDynamicEquation.IsRegressive] using hc_rd

    let y : T.carrier → ℝ := fun t => h t * (h t0)⁻¹
    have h0ne : h t0 ≠ 0 :=
      h_exp_ne_zero (iteratedShift T ω t0) t0
    have hy0 : y t0 = 1 := by
      dsimp [y]
      exact mul_inv_cancel₀ h0ne
    have hy :
        ∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T y t (E.p t * y t) := by
      intro t ht
      have hder_t := hh_sol t ht
      obtain ⟨htk, hder_t'⟩ := hder_t
      have hEp : E.p = c := rfl
      rw [hEp]
      refine ⟨htk, ?_⟩
      intro ε hε
      have hden : (0 : ℝ) < |(h t0)⁻¹| + 1 := by
        have := abs_nonneg ((h t0)⁻¹); linarith
      have hε' : 0 < ε / (|(h t0)⁻¹| + 1) := div_pos hε hden
      obtain ⟨δ, hδ, hbound⟩ := hder_t' (ε / (|(h t0)⁻¹| + 1)) hε'
      refine ⟨δ, hδ, ?_⟩
      intro s hs
      have hb := hbound s hs
      have hrewrite :
          y (T.sigma t) - y s - (c t * y t) * ((T.sigma t : ℝ) - (s : ℝ)) =
            (h t0)⁻¹ *
              (h (T.sigma t) - h s - (c t * h t) *
                ((T.sigma t : ℝ) - (s : ℝ))) := by
        simp only [y]
        ring
      rw [hrewrite, abs_mul]
      have hstep : |(h t0)⁻¹| * (ε / (|(h t0)⁻¹| + 1)) ≤ ε := by
        rw [show |(h t0)⁻¹| * (ε / (|(h t0)⁻¹| + 1)) =
              (|(h t0)⁻¹| * ε) / (|(h t0)⁻¹| + 1) by ring]
        rw [div_le_iff₀ hden]
        nlinarith [abs_nonneg ((h t0)⁻¹), hε.le]
      calc
        |(h t0)⁻¹| * |h (T.sigma t) - h s - (c t * h t) *
              ((T.sigma t : ℝ) - (s : ℝ))|
            ≤ |(h t0)⁻¹| *
                (ε / (|(h t0)⁻¹| + 1) * |(T.sigma t : ℝ) - (s : ℝ)|) :=
              mul_le_mul_of_nonneg_left hb (abs_nonneg _)
        _ = (|(h t0)⁻¹| * (ε / (|(h t0)⁻¹| + 1))) *
              |(T.sigma t : ℝ) - (s : ℝ)| := by ring
        _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| :=
              mul_le_mul_of_nonneg_right hstep (abs_nonneg _)

    have hy_eq :=
      unique_solution_regressive_linear_dynamic_equation T E hE t0 y hy0 hy

    intro t
    have hy1 : y t = 1 := by
      have h := hy_eq t
      simpa [E, hceq t t0] using h
    have hy1' : h t * (h t0)⁻¹ = 1 := by
      simpa [y] using hy1
    calc
      h t = h t * (h t0)⁻¹ * h t0 := by
        rw [mul_assoc, inv_mul_cancel₀ h0ne, mul_one]
      _ = 1 * h t0 := by rw [hy1']
      _ = h t0 := one_mul _

  constructor
  · intro s t
    exact h_const_from s t

  · intro s t
    have hquot_s := iteratedShift_exponential_quotient T ω p hpr s
    have hformula_s :
        ∀ t : T.carrier,
          h t = h s * timeScaleExp T g t s / timeScaleExp T p t s := by
      intro t
      simpa [h, g] using hquot_s.2 t

    have hconst : h t = h s := h_const_from s t
    have hformula_t := hformula_s t
    rw [hconst] at hformula_t

    have h0ne_s : h s ≠ 0 :=
      h_exp_ne_zero (iteratedShift T ω s) s
    have hne_ep : timeScaleExp T p t s ≠ 0 :=
      h_exp_ne_zero t s

    have hmul :
        h s * timeScaleExp T p t s =
          h s * timeScaleExp T g t s := by
      calc
        h s * timeScaleExp T p t s =
            (h s * timeScaleExp T g t s / timeScaleExp T p t s) *
              timeScaleExp T p t s := by
          rw [← hformula_t]
        _ = h s * timeScaleExp T g t s := by
          field_simp [hne_ep]

    have hpg : timeScaleExp T p t s = timeScaleExp T g t s :=
      mul_left_cancel₀ h0ne_s hmul

    have hcomp := iteratedShift_exponential_composition T ω p hpr
    calc
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
          timeScaleExp T g t s := by
        simpa [g] using hcomp s t
      _ = timeScaleExp T p t s := hpg.symm

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Invalid field `mul_const`: The environment does not contain `And.mul_const`, so it is not possible to project the field `mul_const` from an expression | 0 |
| 2 | ✔ | ✘ | ✘ | — | 5 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem periodic_exponential_iteratedShift_properties
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω) (hpr : p ∈ R_rd T) :
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) t =
        timeScaleExp T p (iteratedShift T ω s) s) ∧
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T p t s) := by
  let h : T.carrier → ℝ :=
    fun t => timeScaleExp T p (iteratedShift T ω t) t
  let g : T.carrier → ℝ :=
    fun τ =>
      (T.mu (iteratedShift T ω τ) / T.mu τ) *
        iteratedShiftComp T ω p τ
  let c : T.carrier → ℝ := circleMinus T p p

  have hp' : IsOmegaPeriodic T ω p := by
    simpa [omegaPeriodicFunctions] using hp

  have hg : ∀ t : T.carrier, t ∈ kappa T → g t = p t := by
    intro t ht
    simpa [g] using hp' t ht

  have hgroup :=
    regressive_group_circle_operations_reformalized T p p hpr hpr
  have hc_zero : ∀ t : T.carrier, t ∈ kappa T → c t = 0 := by
    intro t ht
    simpa [c] using hgroup.1 t ht
  have hc_rd : c ∈ R_rd T := by
    simpa [c] using hgroup.2.2.1

  rcases time_scale_exponential_properties T p p hpr hpr with
    ⟨hzeroExp, hself, hsigma, hinv, hinvBoth, hmulExp, hplusExp,
      hminusExp, hderInv⟩

  have h_exp_ne_zero : ∀ a b : T.carrier, timeScaleExp T p a b ≠ 0 := by
    intro a b
    have hmul : timeScaleExp T p a b * timeScaleExp T p b a = 1 := by
      have h := hmulExp a b a
      simpa [hself a] using h
    intro hzero
    rw [hzero, zero_mul] at hmul
    exact zero_ne_one hmul

  have hceq : ∀ t s : T.carrier, timeScaleExp T c t s = 1 := by
    intro t s
    have h := hminusExp t s
    have hdiv : timeScaleExp T p t s / timeScaleExp T p t s = 1 :=
      div_self (h_exp_ne_zero t s)
    calc
      timeScaleExp T c t s =
          timeScaleExp T p t s / timeScaleExp T p t s := by
        simpa [c] using h.symm
      _ = 1 := hdiv

  have h_const_from : ∀ t0 : T.carrier, ∀ t : T.carrier, h t = h t0 := by
    intro t0
    have hquot := iteratedShift_exponential_quotient T ω p hpr t0
    have hder :
        ∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T h t (circleMinus T g p t * h t) := by
      intro t ht
      simpa [h, g] using hquot.1 t ht

    have hh_sol :
        ∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T h t (c t * h t) := by
      intro t ht
      have hder_t := hder t ht
      have hcg : circleMinus T g p t = c t := by
        have hcg' : circleMinus T g p t = circleMinus T p p t := by
          simp [circleMinus, circlePlus, circleNeg, hg t ht]
        simpa [c] using hcg'
      simpa [hcg] using hder_t

    let E : FirstOrderLinearDynamicEquation T := ⟨c⟩
    have hE : E.IsRegressive := by
      simpa [E, FirstOrderLinearDynamicEquation.IsRegressive] using hc_rd

    let y : T.carrier → ℝ := fun t => h t * (h t0)⁻¹
    have h0ne : h t0 ≠ 0 :=
      h_exp_ne_zero (iteratedShift T ω t0) t0
    have hy0 : y t0 = 1 := by
      dsimp [y]
      exact mul_inv_cancel₀ h0ne
    have hy :
        ∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T y t (E.p t * y t) := by
      intro t ht
      have hder_t := hh_sol t ht
      have hcm := hder_t.mul_const (h t0)⁻¹
      simpa [y, E, mul_assoc, mul_comm, mul_left_comm] using hcm

    have hy_eq :=
      unique_solution_regressive_linear_dynamic_equation T E hE t0 y hy0 hy

    intro t
    have hy1 : y t = 1 := by
      have h := hy_eq t
      simpa [E, hceq t t0] using h
    have hy1' : h t * (h t0)⁻¹ = 1 := by
      simpa [y] using hy1
    calc
      h t = h t * (h t0)⁻¹ * h t0 := by
        rw [mul_assoc, inv_mul_cancel₀ h0ne, mul_one]
      _ = 1 * h t0 := by rw [hy1']
      _ = h t0 := one_mul _

  constructor
  · intro s t
    exact h_const_from s t

  · intro s t
    have hquot_s := iteratedShift_exponential_quotient T ω p hpr s
    have hformula_s :
        ∀ t : T.carrier,
          h t = h s * timeScaleExp T g t s / timeScaleExp T p t s := by
      intro t
      simpa [h, g] using hquot_s.2 t

    have hconst : h t = h s := h_const_from s t
    have hformula_t := hformula_s t
    rw [hconst] at hformula_t

    have h0ne_s : h s ≠ 0 :=
      h_exp_ne_zero (iteratedShift T ω s) s
    have hne_ep : timeScaleExp T p t s ≠ 0 :=
      h_exp_ne_zero t s

    have hmul :
        h s * timeScaleExp T p t s =
          h s * timeScaleExp T g t s := by
      calc
        h s * timeScaleExp T p t s =
            (h s * timeScaleExp T g t s / timeScaleExp T p t s) *
              timeScaleExp T p t s := by
          rw [← hformula_t]
        _ = h s * timeScaleExp T g t s := by
          field_simp [hne_ep]

    have hpg : timeScaleExp T p t s = timeScaleExp T g t s :=
      mul_left_cancel₀ h0ne_s hmul

    have hcomp := iteratedShift_exponential_composition T ω p hpr
    calc
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
          timeScaleExp T g t s := by
        simpa [g] using hcomp s t
      _ = timeScaleExp T p t s := hpg.symm

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 94, col 25:
Invalid field `mul_const`: The environment does not contain `And.mul_const`, so it is not possible to project the field `mul_const` from an expression
  hder_t
of type
  t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑t| < δ → |h (T.sigma t) - h s - c t * h t * (↑(T.sigma t) - ↑s)| ≤ ε * |↑(T.sigma t) - ↑s|
```

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem periodic_exponential_iteratedShift_properties
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω) (hpr : p ∈ R_rd T) :
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) t =
        timeScaleExp T p (iteratedShift T ω s) s) ∧
    (∀ s t : T.carrier,
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
        timeScaleExp T p t s) := by
  let h : T.carrier → ℝ :=
    fun t => timeScaleExp T p (iteratedShift T ω t) t
  let g : T.carrier → ℝ :=
    fun τ =>
      (T.mu (iteratedShift T ω τ) / T.mu τ) *
        iteratedShiftComp T ω p τ
  let c : T.carrier → ℝ := circleMinus T p p

  have hp' : IsOmegaPeriodic T ω p := by
    simpa [omegaPeriodicFunctions] using hp

  have hg : ∀ t : T.carrier, t ∈ kappa T → g t = p t := by
    intro t ht
    simpa [g] using hp' t ht

  have hgroup :=
    regressive_group_circle_operations_reformalized T p p hpr hpr
  have hc_zero : ∀ t : T.carrier, t ∈ kappa T → c t = 0 := by
    intro t ht
    simpa [c] using hgroup.1 t ht
  have hc_rd : c ∈ R_rd T := by
    simpa [c] using hgroup.2.2.1

  rcases time_scale_exponential_properties T p p hpr hpr with
    ⟨hzeroExp, hself, hsigma, hinv, hinvBoth, hmulExp, hplusExp,
      hminusExp, hderInv⟩

  have h_exp_ne_zero : ∀ a b : T.carrier, timeScaleExp T p a b ≠ 0 := by
    intro a b
    have hmul : timeScaleExp T p a b * timeScaleExp T p b a = 1 := by
      have h := hmulExp a b a
      simpa [hself a] using h
    intro hzero
    rw [hzero, zero_mul] at hmul
    exact zero_ne_one hmul

  have hceq : ∀ t s : T.carrier, timeScaleExp T c t s = 1 := by
    intro t s
    have h := hminusExp t s
    have hdiv : timeScaleExp T p t s / timeScaleExp T p t s = 1 :=
      div_self (h_exp_ne_zero t s)
    calc
      timeScaleExp T c t s =
          timeScaleExp T p t s / timeScaleExp T p t s := by
        simpa [c] using h.symm
      _ = 1 := hdiv

  have h_const_from : ∀ t0 : T.carrier, ∀ t : T.carrier, h t = h t0 := by
    intro t0
    have hquot := iteratedShift_exponential_quotient T ω p hpr t0
    have hder :
        ∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T h t (circleMinus T g p t * h t) := by
      intro t ht
      simpa [h, g] using hquot.1 t ht

    have hh_sol :
        ∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T h t (c t * h t) := by
      intro t ht
      have hder_t := hder t ht
      have hcg : circleMinus T g p t = c t := by
        have hcg' : circleMinus T g p t = circleMinus T p p t := by
          simp [circleMinus, circlePlus, circleNeg, hg t ht]
        simpa [c] using hcg'
      simpa [hcg] using hder_t

    let E : FirstOrderLinearDynamicEquation T := ⟨c⟩
    have hE : E.IsRegressive := by
      simpa [E, FirstOrderLinearDynamicEquation.IsRegressive] using hc_rd

    let y : T.carrier → ℝ := fun t => h t * (h t0)⁻¹
    have h0ne : h t0 ≠ 0 :=
      h_exp_ne_zero (iteratedShift T ω t0) t0
    have hy0 : y t0 = 1 := by
      dsimp [y]
      exact mul_inv_cancel₀ h0ne
    have hy :
        ∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T y t (E.p t * y t) := by
      intro t ht
      have hder_t := hh_sol t ht
      obtain ⟨htk, hder_t'⟩ := hder_t
      have hEp : E.p = c := rfl
      rw [hEp]
      refine ⟨htk, ?_⟩
      intro ε hε
      have hden : (0 : ℝ) < |(h t0)⁻¹| + 1 := by
        have := abs_nonneg ((h t0)⁻¹); linarith
      have hε' : 0 < ε / (|(h t0)⁻¹| + 1) := div_pos hε hden
      obtain ⟨δ, hδ, hbound⟩ := hder_t' (ε / (|(h t0)⁻¹| + 1)) hε'
      refine ⟨δ, hδ, ?_⟩
      intro s hs
      have hb := hbound s hs
      have hrewrite :
          y (T.sigma t) - y s - (c t * y t) * ((T.sigma t : ℝ) - (s : ℝ)) =
            (h t0)⁻¹ *
              (h (T.sigma t) - h s - (c t * h t) *
                ((T.sigma t : ℝ) - (s : ℝ))) := by
        simp only [y]
        ring
      rw [hrewrite, abs_mul]
      have hstep : |(h t0)⁻¹| * (ε / (|(h t0)⁻¹| + 1)) ≤ ε := by
        rw [show |(h t0)⁻¹| * (ε / (|(h t0)⁻¹| + 1)) =
              (|(h t0)⁻¹| * ε) / (|(h t0)⁻¹| + 1) by ring]
        rw [div_le_iff₀ hden]
        nlinarith [abs_nonneg ((h t0)⁻¹), hε.le]
      calc
        |(h t0)⁻¹| * |h (T.sigma t) - h s - (c t * h t) *
              ((T.sigma t : ℝ) - (s : ℝ))|
            ≤ |(h t0)⁻¹| *
                (ε / (|(h t0)⁻¹| + 1) * |(T.sigma t : ℝ) - (s : ℝ)|) :=
              mul_le_mul_of_nonneg_left hb (abs_nonneg _)
        _ = (|(h t0)⁻¹| * (ε / (|(h t0)⁻¹| + 1))) *
              |(T.sigma t : ℝ) - (s : ℝ)| := by ring
        _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| :=
              mul_le_mul_of_nonneg_right hstep (abs_nonneg _)

    have hy_eq :=
      unique_solution_regressive_linear_dynamic_equation T E hE t0 y hy0 hy

    intro t
    have hy1 : y t = 1 := by
      have h := hy_eq t
      simpa [E, hceq t t0] using h
    have hy1' : h t * (h t0)⁻¹ = 1 := by
      simpa [y] using hy1
    calc
      h t = h t * (h t0)⁻¹ * h t0 := by
        rw [mul_assoc, inv_mul_cancel₀ h0ne, mul_one]
      _ = 1 * h t0 := by rw [hy1']
      _ = h t0 := one_mul _

  constructor
  · intro s t
    exact h_const_from s t

  · intro s t
    have hquot_s := iteratedShift_exponential_quotient T ω p hpr s
    have hformula_s :
        ∀ t : T.carrier,
          h t = h s * timeScaleExp T g t s / timeScaleExp T p t s := by
      intro t
      simpa [h, g] using hquot_s.2 t

    have hconst : h t = h s := h_const_from s t
    have hformula_t := hformula_s t
    rw [hconst] at hformula_t

    have h0ne_s : h s ≠ 0 :=
      h_exp_ne_zero (iteratedShift T ω s) s
    have hne_ep : timeScaleExp T p t s ≠ 0 :=
      h_exp_ne_zero t s

    have hmul :
        h s * timeScaleExp T p t s =
          h s * timeScaleExp T g t s := by
      calc
        h s * timeScaleExp T p t s =
            (h s * timeScaleExp T g t s / timeScaleExp T p t s) *
              timeScaleExp T p t s := by
          rw [← hformula_t]
        _ = h s * timeScaleExp T g t s := by
          field_simp [hne_ep]

    have hpg : timeScaleExp T p t s = timeScaleExp T g t s :=
      mul_left_cancel₀ h0ne_s hmul

    have hcomp := iteratedShift_exponential_composition T ω p hpr
    calc
      timeScaleExp T p (iteratedShift T ω t) (iteratedShift T ω s) =
          timeScaleExp T g t s := by
        simpa [g] using hcomp s t
      _ = timeScaleExp T p t s := hpg.symm

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1579, col 8:
declaration uses `sorry`

warning at line -1494, col 8:
declaration uses `sorry`

warning at line -1471, col 8:
declaration uses `sorry`

warning at line -1448, col 8:
declaration uses `sorry`

warning at line -1319, col 8:
declaration uses `sorry`

warning at line -1280, col 8:
declaration uses `sorry`

warning at line -1264, col 8:
declaration uses `sorry`

warning at line -1236, col 8:
declaration uses `sorry`

warning at line -1187, col 8:
declaration uses `sorry`

warning at line -1177, col 8:
declaration uses `sorry`

warning at line -1163, col 8:
declaration uses `sorry`

warning at line -1149, col 8:
declaration uses `sorry`

warning at line -1091, col 8:
declaration uses `sorry`

warning at line -978, col 8:
declaration uses `sorry`

warning at line -961, col 8:
declaration uses `sorry`

warning at line -941, col 8:
declaration uses `sorry`

warning at line -914, col 8:
declaration uses `sorry`

warning at line -891, col 8:
declaration uses `sorry`

warning at line -811, col 8:
declaration uses `sorry`

warning at line -791, col 8:
declaration uses `sorry`

warning at line -747, col 8:
declaration uses `sorry`

warning at line -695, col 8:
declaration uses `sorry`

warning at line -677, col 8:
declaration uses `sorry`

warning at line -633, col 8:
declaration uses `sorry`

warning at line -608, col 8:
declaration uses `sorry`

warning at line -550, col 8:
declaration uses `sorry`

warning at line -538, col 8:
declaration uses `sorry`

warning at line -462, col 8:
declaration uses `sorry`

warning at line -398, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -384, col 8:
declaration uses `sorry`

warning at line -334, col 8:
declaration uses `sorry`

warning at line -292, col 8:
declaration uses `sorry`

warning at line -242, col 8:
declaration uses `sorry`

warning at line -177, col 8:
declaration uses `sorry`

warning at line -161, col 8:
declaration uses `sorry`

warning at line -145, col 8:
declaration uses `sorry`

warning at line -121, col 8:
declaration uses `sorry`

warning at line -101, col 8:
declaration uses `sorry`

warning at line -78, col 8:
declaration uses `sorry`

warning at line -41, col 8:
declaration uses `sorry`

warning at line -29, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 75, col 29:
This simp argument is unused:
  circlePlus

Hint: Omit it from the simp argument list.
  simp [circleMinus, circleP̵l̵u̵s̵,̵ ̵c̵i̵r̵c̵l̵e̵Neg, hg t ht]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`

warning at line 75, col 41:
This simp argument is unused:
  circleNeg

Hint: Omit it from the simp argument list.
  simp [circleMinus, circlePlus, c̵i̵r̵c̵l̵e̵N̵e̵g̵,̵ ̵hg t ht]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.periodic_exponential_iteratedShift_properties`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

- loogle `"IsDeltaDifferentiableAt"` → (no hits)

- leansearch `delta differentiable at constant multiple of function` → `Differentiable.fun_const_smul`, `DifferentiableAt.fun_const_smul`, `DifferentiableAt.mul_const`, `Differentiable.const_mul`, `deriv_const_smul`, `DifferentiableAt.const_mul`, `deriv_fun_const_smul`, `fderiv_const_mul`

- leansearch `IsDeltaDifferentiableAt multiplication constant real function time scale` → `DifferentiableAt.mul_const`, `DifferentiableOn.mul_const`, `Differentiable.const_mul`, `Differentiable.fun_const_smul`, `DifferentiableOn.const_mul`, `deriv_const_smul`, `DifferentiableAt.fun_const_smul`, `Differentiable.mul_const`

- loogle `"IsDeltaDifferentiableAt" _ _ _` → (no hits) · error: Function expected at
  "IsDeltaDifferentiableAt"
but this term has type
  String

Note: Expected a function because this term is being applied to the argument
  _

</details>
