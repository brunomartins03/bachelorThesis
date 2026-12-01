# unb-AryelKathleenDeAraujoSilva_thm_2_2_7

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_2_2_7.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 9 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
If $p \in \mathcal{P}$, then

\begin{equation*}
\int_{\nu(s)}^{\nu(t)} p(\tau) \Delta \tau=\int_{s}^{t} p(\tau) \Delta \tau \text { for all } s, t \in \mathbb{T} . \tag{2.11}
\end{equation*}
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (none) | **✘** | $0.00451 |
| [no_context](#no_context) | ✔ (✔) | 1 | ✘ | ✘ (wrong object) | **✘** | $0.00415 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✘ (wrong object) | **✘** | $0.00406 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.8]): if `p` is `ω`-periodic, then the delta
integral of `p` over the interval from `ν(s)` to `ν(t)` equals the delta
integral over the interval from `s` to `t`, where `ν = σ^ω`. -/
theorem omegaPeriodic_integral_iteratedShift_interval_invariant
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✘</summary>

```lean
namespace TimeScaleCalculus

/-- A time scale is a nonempty closed subset of the real line. -/
def IsTimeScale (T : Set ℝ) : Prop := T.Nonempty ∧ IsClosed T

/-- The underlying type of a time scale. -/
abbrev TimeScale (T : Set ℝ) := {x : ℝ // x ∈ T}

/-- A function `p` is `ν`-periodic if `ν^Δ(t) * p(ν(t)) = p(t)` for all `t`. -/
def IsPeriodic {T : Set ℝ}
    (ν : TimeScale T → TimeScale T)
    (νDelta : TimeScale T → ℝ)
    (p : TimeScale T → ℝ) : Prop :=
  ∀ t : TimeScale T, νDelta t * p (ν t) = p t

/-- If `p` is periodic with respect to the iterated shift `ν`, then the delta integral
of `p` over shifted endpoints is invariant. -/
theorem periodic_delta_integral_shift_invariant
    {T : Set ℝ} (hT : IsTimeScale T)
    (ν : TimeScale T → TimeScale T)
    (νDelta : TimeScale T → ℝ)
    (p : TimeScale T → ℝ)
    (deltaIntegral : TimeScale T → TimeScale T → (TimeScale T → ℝ) → ℝ)
    (hp : IsPeriodic ν νDelta p) :
    ∀ s t : TimeScale T,
      deltaIntegral (ν s) (ν t) p = deltaIntegral s t p := by
  sorry

end TimeScaleCalculus
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✘</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.8]): if `p` is `ω`-periodic, then
`∫_{ν(s)}^{ν(t)} p(τ) Δτ = ∫_s^t p(τ) Δτ` for all `s, t`. -/
theorem omegaPeriodic_integral_iteratedShift_endpoints
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.8]): if `p` is `ω`-periodic, then the delta
integral of `p` over the interval from `ν(s)` to `ν(t)` equals the delta
integral over the interval from `s` to `t`, where `ν = σ^ω`. -/
theorem omegaPeriodic_integral_iteratedShift_interval_invariant
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Theorem (Invariance of the delta integral under the iterated shift).** Let $\mathbb{T}$ be a time scale, let $\omega \in \mathbb{N}$, and let $p : \mathbb{T} \to \mathbb{R}$ be an $\omega$-periodic function on $\mathbb{T}$, i.e. $p \in \texttt{omegaPeriodicFunctions}\ \mathbb{T}\ \omega$. Let $F : \mathbb{T} \to \mathbb{R}$ be a pre-antiderivative of $p$ on $\mathbb{T}$ (the hypothesis $\texttt{IsPreAntiderivative}\ \mathbb{T}\ F\ p$), and write $\nu = \sigma^\omega$ for the $\omega$-fold iterate of the forward jump operator $\sigma$ on $\mathbb{T}$ (the map $\texttt{iteratedShift}\ \mathbb{T}\ \omega$).

Then for all $s, t \in \mathbb{T}$,
$$
\int_{\nu(s)}^{\nu(t)} p(\tau)\,\Delta\tau \;=\; \int_{s}^{t} p(\tau)\,\Delta\tau,
$$
where both sides are the delta (Cauchy) integral with respect to the pre-antiderivative $F$, as given by $\texttt{cauchyIntegral}\ \mathbb{T}\ p\ F\ hF$. In other words, the delta integral of $p$ over $[\nu(s), \nu(t)]$ equals its delta integral over $[s, t]$.

**Notes on the translation:**
- The names $\texttt{omegaPeriodicFunctions}$, $\texttt{iteratedShift}$, $\texttt{IsPreAntiderivative}$, and $\texttt{cauchyIntegral}$ are rendered according to the docstring's description. Their precise formal definitions are not shown here, so the translation relies on that description.
- The proof hypothesis `hF` is part of the data needed to form `cauchyIntegral`. It is not an extra assumption, so it is not stated separately.
- The statement is a universal quantification over $s, t \in \mathbb{T}$, and the equality is between real numbers.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements assert the same identity: the delta integral of an ω-periodic p over [ν(s), ν(t)] equals its delta integral over [s, t], for all s, t in 𝕋, with ν = σ^ω. The Lean version packages the integral as `cauchyIntegral` with an explicit pre-antiderivative F and proof hF. That is only a way of writing the standard delta integral, which does not depend on the choice of antiderivative, so it is not a genuine extra hypothesis.

This judgment relies on the docstring descriptions of `omegaPeriodicFunctions` and `iteratedShift`, since their formal definitions are not shown. If they differ from the paper's P and σ^ω, the verdict would change.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
namespace TimeScaleCalculus

/-- A time scale is a nonempty closed subset of the real line. -/
def IsTimeScale (T : Set ℝ) : Prop := T.Nonempty ∧ IsClosed T

/-- The underlying type of a time scale. -/
abbrev TimeScale (T : Set ℝ) := {x : ℝ // x ∈ T}

/-- A function `p` is `ν`-periodic if `ν^Δ(t) * p(ν(t)) = p(t)` for all `t`. -/
def IsPeriodic {T : Set ℝ}
    (ν : TimeScale T → TimeScale T)
    (νDelta : TimeScale T → ℝ)
    (p : TimeScale T → ℝ) : Prop :=
  ∀ t : TimeScale T, νDelta t * p (ν t) = p t

/-- If `p` is periodic with respect to the iterated shift `ν`, then the delta integral
of `p` over shifted endpoints is invariant. -/
theorem periodic_delta_integral_shift_invariant
    {T : Set ℝ} (hT : IsTimeScale T)
    (ν : TimeScale T → TimeScale T)
    (νDelta : TimeScale T → ℝ)
    (p : TimeScale T → ℝ)
    (deltaIntegral : TimeScale T → TimeScale T → (TimeScale T → ℝ) → ℝ)
    (hp : IsPeriodic ν νDelta p) :
    ∀ s t : TimeScale T,
      deltaIntegral (ν s) (ν t) p = deltaIntegral s t p := by
  sorry

end TimeScaleCalculus
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T} \subseteq \mathbb{R}$ be a nonempty closed set (a time scale). Let $\nu : \mathbb{T} \to \mathbb{T}$, $\nu^\Delta : \mathbb{T} \to \mathbb{R}$, and $p : \mathbb{T} \to \mathbb{R}$ be functions, and let $I : \mathbb{T} \times \mathbb{T} \times (\mathbb{T} \to \mathbb{R}) \to \mathbb{R}$ be an arbitrary function.

Assume that $p$ is $\nu$-periodic, meaning that
$$
\nu^\Delta(t)\, p(\nu(t)) = p(t) \qquad \text{for all } t \in \mathbb{T}.
$$

Then for all $s, t \in \mathbb{T}$,
$$
I\big(\nu(s), \nu(t), p\big) = I\big(s, t, p\big).
$$

## Remarks on the translation

- The notation $\nu^\Delta$ stands for the Lean variable `νDelta`. It is an arbitrary real-valued function on $\mathbb{T}$ and is not assumed to be a delta derivative of $\nu$.
- The Lean type `TimeScale T` is the subtype $\{x \in \mathbb{R} : x \in \mathbb{T}\}$, so the quantifiers range over points of $\mathbb{T}$.
- The hypothesis `hT : IsTimeScale T` is retained as "$\mathbb{T}$ is a nonempty closed subset of $\mathbb{R}$." The proof does not use it, but it is part of the statement.
- The map `deltaIntegral` is an unconstrained function. No hypotheses are imposed on it beyond its type, so the conclusion is a claim about every such $I$.
- The docstring describes $\nu$ as an "iterated shift," but the Lean declaration does not encode this. The formal statement only assumes $\nu : \mathbb{T} \to \mathbb{T}$ together with the periodicity identity above.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

Statement A is an identity about the specific Δ-integral of p, while Statement B concludes an equality for an arbitrary function I. Since I is unconstrained, the conclusion does not follow. For example, taking I(a, b, f) = a gives I(ν(s), ν(t), p) = ν(s) ≠ s = I(s, t, p) in general. Statement B also does not encode the integral at all, so it is not the same statement as A.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 3 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScaleCalculus

/-- A time scale is a nonempty closed subset of the real line. -/
def IsTimeScale (T : Set ℝ) : Prop := T.Nonempty ∧ IsClosed T

/-- The underlying type of a time scale. -/
abbrev TimeScale (T : Set ℝ) := {x : ℝ // x ∈ T}

/-- A function `p` is `ν`-periodic if `ν^Δ(t) * p(ν(t)) = p(t)` for all `t`. -/
def IsPeriodic {T : Set ℝ}
    (ν : TimeScale T → TimeScale T)
    (νDelta : TimeScale T → ℝ)
    (p : TimeScale T → ℝ) : Prop :=
  ∀ t : TimeScale T, νDelta t * p (ν t) = p t

/-- If `p` is periodic with respect to the iterated shift `ν`, then the delta integral
of `p` over shifted endpoints is invariant. -/
theorem periodic_delta_integral_shift_invariant
    {T : Set ℝ} (hT : IsTimeScale T)
    (ν : TimeScale T → TimeScale T)
    (νDelta : TimeScale T → ℝ)
    (p : TimeScale T → ℝ)
    (deltaIntegral : TimeScale T → TimeScale T → (TimeScale T → ℝ) → ℝ)
    (hp : IsPeriodic ν νDelta p) :
    ∀ s t : TimeScale T,
      deltaIntegral (ν s) (ν t) p = deltaIntegral s t p := by
  sorry

end TimeScaleCalculus
```

Compiler feedback sent back to the model:

```
warning at line 18, col 8:
declaration uses `sorry`
```

- leansearch `time scale delta integral periodic function` → `Function.Periodic`, `Function.Periodic.intervalIntegral_add_eq`, `AddCircle.intervalIntegral_preimage`, `Function.Periodic.intervalIntegral_add_zsmul_eq`, `Function.Periodic.intervalIntegral_add_eq_add`, `Function.Periodic.tendsto_atBot_intervalIntegral_of_pos`, `Function.Periodic.integral_le_sSup_add_zsmul_of_pos`, `Function.Periodic.zsmul_eq` (dropped 1)

- loogle `"TimeScale"` → (no hits)

- loogle `"deltaIntegral"` → (no hits)

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.8]): if `p` is `ω`-periodic, then
`∫_{ν(s)}^{ν(t)} p(τ) Δτ = ∫_s^t p(τ) Δτ` for all `s, t`. -/
theorem omegaPeriodic_integral_iteratedShift_endpoints
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, and let $\omega \in \mathbb{N}$. Let $p : \mathbb{T} \to \mathbb{R}$ be a function that belongs to the set $\texttt{omegaPeriodicFunctions}\ \mathbb{T}\ \omega$, that is, $p$ is $\omega$-periodic on $\mathbb{T}$ in the sense used by the library. Let $F : \mathbb{T} \to \mathbb{R}$ be a function that is a pre-antiderivative of $p$ on $\mathbb{T}$, as recorded by the hypothesis $hF$ (i.e. $\texttt{IsPreAntiderivative}\ \mathbb{T}\ F\ p$ holds).

Then for all $s, t \in \mathbb{T}$,
$$
\int_{\nu^{\omega}(s)}^{\nu^{\omega}(t)} p(\tau)\,\Delta\tau \;=\; \int_{s}^{t} p(\tau)\,\Delta\tau,
$$
where:

- $\nu^{\omega}$ denotes `iteratedShift T ω`, the $\omega$-fold iterate of the shift map on $\mathbb{T}$ used in the definition of $\omega$-periodicity.
- $\int_a^b p(\tau)\,\Delta\tau$ denotes `cauchyIntegral T p F hF a b`, the Cauchy (time-scale) integral of $p$ from $a$ to $b$, computed with the pre-antiderivative $F$ and its proof $hF$.

In words: for an $\omega$-periodic function $p$ on a time scale, with pre-antiderivative $F$, the integral of $p$ between the $\omega$-shifted endpoints $\nu^{\omega}(s)$ and $\nu^{\omega}(t)$ equals the integral between the original endpoints $s$ and $t$. The statement is Theorem 4.8 of reference [8] as cited in the docstring.

## Notes on the translation

- The statement is a universally quantified equality over $s, t \in \mathbb{T}$, with no further hypotheses beyond those listed (the time scale, $\omega$, $p$, its periodicity, $F$, and the pre-antiderivative property).
- The exact formulas for $\nu^{\omega}$, $\omega$-periodicity, and the Cauchy integral come from the surrounding Lean definitions, which were not included in the question. The descriptions above rely on their names and the docstring, so they should be checked against those definitions.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

Statement A shifts the endpoints by the single shift map ν, while Statement B uses the ω-fold iterate ν^ω (`iteratedShift T ω`). Statement B also makes the pre-antiderivative F and its proof hF explicit arguments of the Cauchy integral, which Statement A does not mention. The shift map and the periodicity notion are not defined in either statement, so I can only compare them by name and docstring. The clearest mismatch is ν versus ν^ω.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 4.8]): if `p` is `ω`-periodic, then
`∫_{ν(s)}^{ν(t)} p(τ) Δτ = ∫_s^t p(τ) Δτ` for all `s, t`. -/
theorem omegaPeriodic_integral_iteratedShift_endpoints
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1560, col 8:
declaration uses `sorry`

warning at line -1475, col 8:
declaration uses `sorry`

warning at line -1452, col 8:
declaration uses `sorry`

warning at line -1429, col 8:
declaration uses `sorry`

warning at line -1300, col 8:
declaration uses `sorry`

warning at line -1261, col 8:
declaration uses `sorry`

warning at line -1245, col 8:
declaration uses `sorry`

warning at line -1217, col 8:
declaration uses `sorry`

warning at line -1168, col 8:
declaration uses `sorry`

warning at line -1158, col 8:
declaration uses `sorry`

warning at line -1144, col 8:
declaration uses `sorry`

warning at line -1130, col 8:
declaration uses `sorry`

warning at line -1072, col 8:
declaration uses `sorry`

warning at line -959, col 8:
declaration uses `sorry`

warning at line -942, col 8:
declaration uses `sorry`

warning at line -922, col 8:
declaration uses `sorry`

warning at line -895, col 8:
declaration uses `sorry`

warning at line -872, col 8:
declaration uses `sorry`

warning at line -792, col 8:
declaration uses `sorry`

warning at line -772, col 8:
declaration uses `sorry`

warning at line -728, col 8:
declaration uses `sorry`

warning at line -676, col 8:
declaration uses `sorry`

warning at line -658, col 8:
declaration uses `sorry`

warning at line -614, col 8:
declaration uses `sorry`

warning at line -589, col 8:
declaration uses `sorry`

warning at line -531, col 8:
declaration uses `sorry`

warning at line -519, col 8:
declaration uses `sorry`

warning at line -443, col 8:
declaration uses `sorry`

warning at line -379, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -365, col 8:
declaration uses `sorry`

warning at line -315, col 8:
declaration uses `sorry`

warning at line -273, col 8:
declaration uses `sorry`

warning at line -223, col 8:
declaration uses `sorry`

warning at line -158, col 8:
declaration uses `sorry`

warning at line -142, col 8:
declaration uses `sorry`

warning at line -126, col 8:
declaration uses `sorry`

warning at line -102, col 8:
declaration uses `sorry`

warning at line -82, col 8:
declaration uses `sorry`

warning at line -59, col 8:
declaration uses `sorry`

warning at line -22, col 8:
declaration uses `sorry`

warning at line -10, col 8:
declaration uses `sorry`

warning at line 5, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Dependency-Compromised** | **Semantic-Type** |
| outcome as logged | proved | semantic_type |
| status / stop reason | success / success | success / success |
| attempts | skeleton 2, goals 3 (3 solved) | 1 |
| cost | $0.06314 | $0.01776 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✘ |
| uses sorry | ✘ |
| axioms | — |
| errors (distinct) | Unknown constant `omegaPeriodic_integral_iteratedShift_interval_invariant` |

```lean
namespace TimeScale

theorem omegaPeriodic_integral_iteratedShift_interval_invariant
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  intro s t
  have h := omegaPeriodic_integral_iteratedShift_independent T ω p hp F hF s t
  unfold cauchyIntegral at h ⊢
  linarith

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 4 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem omegaPeriodic_integral_iteratedShift_interval_invariant
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  intro s t
  have h := omegaPeriodic_integral_iteratedShift_independent T ω p hp F hF s t
  unfold cauchyIntegral at h ⊢
  linarith

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1562, col 8:
declaration uses `sorry`

warning at line -1477, col 8:
declaration uses `sorry`

warning at line -1454, col 8:
declaration uses `sorry`

warning at line -1431, col 8:
declaration uses `sorry`

warning at line -1302, col 8:
declaration uses `sorry`

warning at line -1263, col 8:
declaration uses `sorry`

warning at line -1247, col 8:
declaration uses `sorry`

warning at line -1219, col 8:
declaration uses `sorry`

warning at line -1170, col 8:
declaration uses `sorry`

warning at line -1160, col 8:
declaration uses `sorry`

warning at line -1146, col 8:
declaration uses `sorry`

warning at line -1132, col 8:
declaration uses `sorry`

warning at line -1074, col 8:
declaration uses `sorry`

warning at line -961, col 8:
declaration uses `sorry`

warning at line -944, col 8:
declaration uses `sorry`

warning at line -924, col 8:
declaration uses `sorry`

warning at line -897, col 8:
declaration uses `sorry`

warning at line -874, col 8:
declaration uses `sorry`

warning at line -794, col 8:
declaration uses `sorry`

warning at line -774, col 8:
declaration uses `sorry`

warning at line -730, col 8:
declaration uses `sorry`

warning at line -678, col 8:
declaration uses `sorry`

warning at line -660, col 8:
declaration uses `sorry`

warning at line -616, col 8:
declaration uses `sorry`

warning at line -591, col 8:
declaration uses `sorry`

warning at line -533, col 8:
declaration uses `sorry`

warning at line -521, col 8:
declaration uses `sorry`

warning at line -445, col 8:
declaration uses `sorry`

warning at line -381, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -367, col 8:
declaration uses `sorry`

warning at line -317, col 8:
declaration uses `sorry`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -225, col 8:
declaration uses `sorry`

warning at line -160, col 8:
declaration uses `sorry`

warning at line -144, col 8:
declaration uses `sorry`

warning at line -128, col 8:
declaration uses `sorry`

warning at line -104, col 8:
declaration uses `sorry`

warning at line -84, col 8:
declaration uses `sorry`

warning at line -61, col 8:
declaration uses `sorry`

warning at line -24, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.omegaPeriodic_integral_iteratedShift_interval_invariant`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

- loogle `cauchyIntegral` → (no hits) · error: unknown identifier 'cauchyIntegral'

- loogle `TimeScale.cauchyIntegral` → (no hits) · error: unknown identifier 'TimeScale.cauchyIntegral'

- leansearch `Cauchy delta integral additivity cauchyIntegral` → `curveIntegral_fun_add`, `curveIntegralFun_add`, `MeasureTheory.setToFun_add`, `VectorFourier.fourierIntegral_add`, `curveIntegral_add`, `intervalIntegral.integral_add_adjacent_intervals`, `curveIntegral_trans`, `intervalIntegral.integral_interval_add_Ioi`

- leansearch `cauchyIntegral a b = F b - F a time scale` → `intervalIntegral.integral_deriv_of_contDiffOn_uIcc`, `intervalIntegral.integral_eq_sub_of_hasDerivAt`, `intervalIntegral.integral_derivWithin_uIcc_of_contDiffOn_uIcc`, `DiffContOnCl.circleIntegral_sub_inv_smul`, `intervalIntegral.integral_deriv_eq_sub'`, `intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le`, `DiffContOnCl.two_pi_i_inv_smul_circleIntegral_sub_inv_smul`, `intervalIntegral.integral_deriv_of_contDiffOn_Icc`

</details>
