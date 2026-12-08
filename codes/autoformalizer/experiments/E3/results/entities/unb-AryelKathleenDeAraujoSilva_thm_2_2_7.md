# unb-AryelKathleenDeAraujoSilva_thm_2_2_7

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 9 |
| PDF page / label / title | 62 / 2.2.7 / See [8, Theorem 4.8] |
| section | 2.2 Periodicity |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Dependency-Compromised / Dependency-Compromised |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.8 |

## Informal statement

```latex
If $p \in \mathcal{P}$, then

\begin{equation*}
\int_{\nu(s)}^{\nu(t)} p(\tau) \Delta \tau=\int_{s}^{t} p(\tau) \Delta \tau \text { for all } s, t \in \mathbb{T} . \tag{2.11}
\end{equation*}
```

## Informal proof

```latex
Let $p \in \mathcal{P}$. Hence,

$$
\int_{\nu(s)}^{\nu(t)} p(\tau) \Delta \tau=\int_{\nu(s)}^{s} p(\tau) \Delta \tau+\int_{s}^{t} p(\tau) \Delta \tau+\int_{t}^{\nu(t)} p(\tau) \Delta \tau .
$$

By Theorem 2.2.6,

$$
\int_{t}^{\nu(t)} p(\tau) \Delta \tau=C \text { and } \int_{\nu(s)}^{s} p(\tau) \Delta \tau=-\int_{s}^{\nu(s)} p(\tau) \Delta \tau=-C .
$$

Then,

$$
\int_{\nu(s)}^{\nu(t)} p(\tau) \Delta \tau=\int_{s}^{t} p(\tau) \Delta \tau,
$$

getting the property (2.11).
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, a closed and nonempty subset of the real numbers.
$\nu(t)$ denotes the iterated shift operator.
$\mathcal{P}$ denotes the set of all periodic functions.
$\int_a^b x(t)\Delta t$ denotes the delta integral of $x$ from $a$ to $b$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_thm_2_2_6](unb-AryelKathleenDeAraujoSilva_thm_2_2_6.md), [unb-AryelKathleenDeAraujoSilva_thm_1_3_13](unb-AryelKathleenDeAraujoSilva_thm_1_3_13.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_thm_2_2_6](unb-AryelKathleenDeAraujoSilva_thm_2_2_6.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not contain time-scale calculus (delta integrals, jump operators, or the class P), so this theorem requires missing theory.

LeanSearch top hits: `Function.Periodic.intervalIntegral_add_eq`, `AddCircle.intervalIntegral_preimage`, `Function.Periodic.intervalIntegrable₀`, `Function.Periodic.intervalIntegrable`, `Function.Periodic.intervalIntegral_add_eq_add`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00451 |

### Final Lean code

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

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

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

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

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

warning at line 6, col 8:
declaration uses `sorry`
```

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Dependency-Compromised** |
| outcome, with the finish pass | **Dependency-Compromised** |
| outcome as logged by the run (before reassembly) | proved |
| goals extracted / solved | 3 / 3 |
| goals not extracted | 0 |
| goals skipped (budget) | 0 |
| cost (skeleton + goals) | $0.06314 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.02405 |

```lean
theorem omegaPeriodic_integral_iteratedShift_interval_invariant
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  -- By Theorem 2.2.6 the integral over `[a, ν a]` is independent of `a`.
  have h_indep : ∀ a b : T.carrier,
      cauchyIntegral T p F hF a (iteratedShift T ω a) =
        cauchyIntegral T p F hF b (iteratedShift T ω b) := by
    sorry
  -- The Cauchy Δ-integral changes sign when the endpoints are swapped.
  have h_rev : ∀ a b : T.carrier,
      cauchyIntegral T p F hF a b = - cauchyIntegral T p F hF b a := by
    sorry
  -- Additivity of the Cauchy Δ-integral over adjacent intervals.
  have h_split : ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF (iteratedShift T ω s) s +
          cauchyIntegral T p F hF s t +
          cauchyIntegral T p F hF t (iteratedShift T ω t) := by
    sorry
  intro s t
  rw [h_split s t, h_rev (iteratedShift T ω s) s, h_indep t s]
  ring
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 2 |
| 2 | ✔ | ✔ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
theorem omegaPeriodic_integral_iteratedShift_interval_invariant
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  -- By Theorem 2.2.6 the integral over `[a, ν a]` is independent of `a`.
  have h_indep : ∀ a b : T.carrier,
      cauchyIntegral T p F hF a (iteratedShift T ω a) =
        cauchyIntegral T p F hF b (iteratedShift T ω b) := by
    sorry
  -- The Cauchy Δ-integral changes sign when the endpoints are swapped.
  have h_rev : ∀ a b : T.carrier,
      cauchyIntegral T p F hF a b = - cauchyIntegral T p F hF b a := by
    sorry
  -- Additivity of the Cauchy Δ-integral over adjacent intervals.
  have h_split : ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF (iteratedShift T ω s) s +
          cauchyIntegral T p F hF s t +
          cauchyIntegral T p F hF t (iteratedShift T ω t) := by
    sorry
  intro s t
  rw [h_split s t, h_rev (iteratedShift T ω s) s, h_indep t s]
  ring
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem omegaPeriodic_integral_iteratedShift_interval_invariant
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t
```

- loogle `cauchyIntegral` → (no hits) · error: unknown identifier 'cauchyIntegral'

- leansearch `cauchy integral additive over adjacent intervals` → `intervalIntegral.integral_interval_add_Ioi`, `intervalIntegral.sum_integral_adjacent_intervals`, `intervalIntegral.integral_add_adjacent_intervals`, `intervalIntegral.integral_interval_add_Ioi'`, `intervalIntegral.sum_integral_adjacent_intervals_Ico`, `curveIntegral_trans`, `intervalIntegral.integral_interval_sub_left`, `intervalIntegral.integral_add_adjacent_intervals_cancel`

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem omegaPeriodic_integral_iteratedShift_interval_invariant
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  -- By Theorem 2.2.6 the integral over `[a, ν a]` is independent of `a`.
  have h_indep : ∀ a b : T.carrier,
      cauchyIntegral T p F hF a (iteratedShift T ω a) =
        cauchyIntegral T p F hF b (iteratedShift T ω b) := by
    sorry
  -- The Cauchy Δ-integral changes sign when the endpoints are swapped.
  have h_rev : ∀ a b : T.carrier,
      cauchyIntegral T p F hF a b = - cauchyIntegral T p F hF b a := by
    sorry
  -- Additivity of the Cauchy Δ-integral over adjacent intervals.
  have h_split : ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF (iteratedShift T ω s) s +
          cauchyIntegral T p F hF s t +
          cauchyIntegral T p F hF t (iteratedShift T ω t) := by
    sorry
  intro s t
  rw [h_split s t, h_rev (iteratedShift T ω s) s, h_indep t s]
  ring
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

warning at line 1, col 8:
declaration uses `sorry`
```

- loogle `IsPreAntiderivative` → (no hits) · error: unknown identifier 'IsPreAntiderivative'

- leansearch `cauchy delta integral equals pre-antiderivative at endpoints difference` → `intervalIntegral.integral_eq_sub_of_hasDerivAt`, `intervalIntegral.integral_eq_sub_of_hasDerivAt_of_tendsto`, `intervalIntegral.integral_derivWithin_uIcc_of_contDiffOn_uIcc`, `intervalIntegral.integral_deriv_eq_sub`, `intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le`, `intervalIntegral.integral_derivWithin_Icc_of_contDiffOn_Icc`, `intervalIntegral.integral_deriv_of_contDiffOn_uIcc`, `intervalIntegral.integral_interval_sub_left`

</details>

### Goals (main run)

#### Goal 1 · success

```lean
theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_1 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p) (a b : ↑T.carrier),
      T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00571 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_1 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p) (a b : ↑T.carrier),
      T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b) := by
  intro T ω p hp F hF a b
  exact omegaPeriodic_integral_iteratedShift_independent T ω p hp F hF b a

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_1 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p) (a b : ↑T.carrier),
      T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b) := by
  intro T ω p hp F hF a b
  exact omegaPeriodic_integral_iteratedShift_independent T ω p hp F hF b a

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1477, col 8:
declaration uses `sorry`

warning at line -1454, col 8:
declaration uses `sorry`

warning at line -1431, col 8:
declaration uses `sorry`

warning at line -1302, col 8:
declaration uses `sorry`

warning at line -1562, col 8:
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
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.omegaPeriodic_integral_iteratedShift_interval_invariant_goal_1`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

#### Goal 2 · success

```lean
theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p),
      (∀ (a b : ↑T.carrier),
          T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b)) →
        ∀ (a b : ↑T.carrier), T.cauchyIntegral p F hF a b = -T.cauchyIntegral p F hF b a := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01364 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p),
      (∀ (a b : ↑T.carrier),
          T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b)) →
        ∀ (a b : ↑T.carrier), T.cauchyIntegral p F hF a b = -T.cauchyIntegral p F hF b a := by
  intro T ω p hp F hF _ a b
  simp only [cauchyIntegral]
  ring

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p),
      (∀ (a b : ↑T.carrier),
          T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b)) →
        ∀ (a b : ↑T.carrier), T.cauchyIntegral p F hF a b = -T.cauchyIntegral p F hF b a := by
  intro T ω p hp F hF _ a b
  simp only [cauchyIntegral]
  ring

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
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.omegaPeriodic_integral_iteratedShift_interval_invariant_goal_2`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

- loogle `cauchyIntegral` → (no hits) · error: unknown identifier 'cauchyIntegral'

- leansearch `Cauchy integral additive over intervals on time scale` → `intervalIntegral.integral_add_adjacent_intervals`, `intervalIntegral.integral_interval_add_Ioi`, `intervalIntegral.integral_interval_add_Ioi'`, `intervalIntegral.sum_integral_adjacent_intervals`, `intervalIntegral.integral_add`, `intervalIntegral.integral_Iic_add_Ioi`, `intervalIntegral.integral_interval_sub_left`, `curveIntegral_fun_add`

</details>

#### Goal 3 · success

```lean
theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_3 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p),
      (∀ (a b : ↑T.carrier),
          T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b)) →
        (∀ (a b : ↑T.carrier), T.cauchyIntegral p F hF a b = -T.cauchyIntegral p F hF b a) →
          ∀ (s t : ↑T.carrier),
            T.cauchyIntegral p F hF (T.iteratedShift ω s) (T.iteratedShift ω t) =
              T.cauchyIntegral p F hF (T.iteratedShift ω s) s + T.cauchyIntegral p F hF s t +
                T.cauchyIntegral p F hF t (T.iteratedShift ω t) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01974 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_3 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p),
      (∀ (a b : ↑T.carrier),
          T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b)) →
        (∀ (a b : ↑T.carrier), T.cauchyIntegral p F hF a b = -T.cauchyIntegral p F hF b a) →
          ∀ (s t : ↑T.carrier),
            T.cauchyIntegral p F hF (T.iteratedShift ω s) (T.iteratedShift ω t) =
              T.cauchyIntegral p F hF (T.iteratedShift ω s) s + T.cauchyIntegral p F hF s t +
                T.cauchyIntegral p F hF t (T.iteratedShift ω t) := by
  intro T ω p hp F hF hconst hanti s t
  unfold cauchyIntegral
  ring

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_3 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p),
      (∀ (a b : ↑T.carrier),
          T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b)) →
        (∀ (a b : ↑T.carrier), T.cauchyIntegral p F hF a b = -T.cauchyIntegral p F hF b a) →
          ∀ (s t : ↑T.carrier),
            T.cauchyIntegral p F hF (T.iteratedShift ω s) (T.iteratedShift ω t) =
              T.cauchyIntegral p F hF (T.iteratedShift ω s) s + T.cauchyIntegral p F hF s t +
                T.cauchyIntegral p F hF t (T.iteratedShift ω t) := by
  intro T ω p hp F hF hconst hanti s t
  unfold cauchyIntegral
  ring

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
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.omegaPeriodic_integral_iteratedShift_interval_invariant_goal_3`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

- loogle `cauchyIntegral` → (no hits) · error: unknown identifier 'cauchyIntegral'

- loogle `TimeScale.cauchyIntegral` → (no hits) · error: unknown identifier 'TimeScale.cauchyIntegral'

</details>

### Assembled proof, main run

From `runs/proofs_assembled_main.jsonl` (reassembled from the logged goals; this is what the main-run outcome is based on).

| field | value |
|---|---|
| compiles | ✔ |
| uses sorry | ✘ |
| timed out | ✘ |
| axioms | propext, sorryAx, Classical.choice, Quot.sound |
| errors (distinct) | — |

<details>
<summary>assembled Lean file</summary>

```lean
namespace Goal_1

theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_1 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p) (a b : ↑T.carrier),
      T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b) := by
  intro T ω p hp F hF a b
  exact omegaPeriodic_integral_iteratedShift_independent T ω p hp F hF b a

end Goal_1

namespace Goal_2

theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p),
      (∀ (a b : ↑T.carrier),
          T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b)) →
        ∀ (a b : ↑T.carrier), T.cauchyIntegral p F hF a b = -T.cauchyIntegral p F hF b a := by
  intro T ω p hp F hF _ a b
  simp only [cauchyIntegral]
  ring

end Goal_2

namespace Goal_3

theorem omegaPeriodic_integral_iteratedShift_interval_invariant_goal_3 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ p ∈ T.omegaPeriodicFunctions ω,
    ∀ (F : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F p),
      (∀ (a b : ↑T.carrier),
          T.cauchyIntegral p F hF a (T.iteratedShift ω a) = T.cauchyIntegral p F hF b (T.iteratedShift ω b)) →
        (∀ (a b : ↑T.carrier), T.cauchyIntegral p F hF a b = -T.cauchyIntegral p F hF b a) →
          ∀ (s t : ↑T.carrier),
            T.cauchyIntegral p F hF (T.iteratedShift ω s) (T.iteratedShift ω t) =
              T.cauchyIntegral p F hF (T.iteratedShift ω s) s + T.cauchyIntegral p F hF s t +
                T.cauchyIntegral p F hF t (T.iteratedShift ω t) := by
  intro T ω p hp F hF hconst hanti s t
  unfold cauchyIntegral
  ring

end Goal_3

theorem omegaPeriodic_integral_iteratedShift_interval_invariant
    (T : TimeScale) (ω : ℕ) (p : T.carrier → ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F p) :
    ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF s t := by
  -- By Theorem 2.2.6 the integral over `[a, ν a]` is independent of `a`.
  have h_indep : ∀ a b : T.carrier,
      cauchyIntegral T p F hF a (iteratedShift T ω a) =
        cauchyIntegral T p F hF b (iteratedShift T ω b) := by
    (first | (apply Goal_1.omegaPeriodic_integral_iteratedShift_interval_invariant_goal_1 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_1.omegaPeriodic_integral_iteratedShift_interval_invariant_goal_1])
  -- The Cauchy Δ-integral changes sign when the endpoints are swapped.
  have h_rev : ∀ a b : T.carrier,
      cauchyIntegral T p F hF a b = - cauchyIntegral T p F hF b a := by
    (first | (apply Goal_2.omegaPeriodic_integral_iteratedShift_interval_invariant_goal_2 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_2.omegaPeriodic_integral_iteratedShift_interval_invariant_goal_2])
  -- Additivity of the Cauchy Δ-integral over adjacent intervals.
  have h_split : ∀ s t : T.carrier,
      cauchyIntegral T p F hF (iteratedShift T ω s) (iteratedShift T ω t) =
        cauchyIntegral T p F hF (iteratedShift T ω s) s +
          cauchyIntegral T p F hF s t +
          cauchyIntegral T p F hF t (iteratedShift T ω t) := by
    (first | (apply Goal_3.omegaPeriodic_integral_iteratedShift_interval_invariant_goal_3 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_3.omegaPeriodic_integral_iteratedShift_interval_invariant_goal_3])
  intro s t
  rw [h_split s t, h_rev (iteratedShift T ω s) s, h_indep t s]
  ring

#print axioms omegaPeriodic_integral_iteratedShift_interval_invariant
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
