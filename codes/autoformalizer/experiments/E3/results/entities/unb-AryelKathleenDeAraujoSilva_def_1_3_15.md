# unb-AryelKathleenDeAraujoSilva_def_1_3_15

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 5 |
| PDF page / label / title | 38 / 1.3.15 / See [2, Definition 1.82] |
| section | 1.3 Integration |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✘) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.5 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
If $a \in \mathbb{T}, \sup \mathbb{T}=\infty$, and $f$ is $r d$-continuous on $[a, \infty)$, then we define the improper integral by

$$
\int_{a}^{\infty} f(t) \Delta t:=\lim _{b \rightarrow \infty} \int_{a}^{b} f(t) \Delta t
$$

provided this limit exists, and we say that the improper integral converges in this case. If this limit does not exist, then we say that the improper integral diverges.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, i.e., a closed and nonempty subset of the real numbers.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not currently have a theory of time scales, rd-continuity, or delta integrals, so this definition cannot be built directly from the listed real-analysis declarations.

LeanSearch top hits: `MeasureTheory.intervalIntegral_tendsto_integral`, `MeasureTheory.integral_comp_mul_deriv_Ioi`, `MeasureTheory.intervalIntegral_tendsto_integral_Ioi`, `MeasureTheory.integral_Ioi_of_hasDerivAt_of_tendsto'`, `MeasureTheory.integral_Ioi_deriv_mul_eq_sub`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.01200 |

### Final Lean code

```lean
namespace TimeScale

/-- `f` is rd-continuous on the right ray `[a, ∞)` of the time scale: it is
continuous at right-dense points of the ray and has finite left-sided limits at
left-dense points of the ray. -/
def IsRdContinuousOnRightRay (T : TimeScale) (f : T.carrier → ℝ)
    (a : T.carrier) : Prop :=
  (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → RightDense T t → ContinuousAt f t) ∧
    ∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → LeftDense T t → HasLeftLimitAt T f t

/-- The improper delta integral `∫_a^∞ f(t) Δt` converges if `sup T = ∞`,
`f` is rd-continuous on `[a, ∞)`, and the Cauchy integrals
`∫_a^b f(t) Δt` have a finite limit as `b → ∞` through the time scale. -/
def ImproperIntegralConverges (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier) : Prop :=
  ¬ BddAbove T.carrier ∧
    IsRdContinuousOnRightRay T f a ∧
    ∃ L : ℝ,
      Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
        Filter.atTop (nhds L)

/-- The improper delta integral `∫_a^∞ f(t) Δt` diverges if it does not
converge in the sense of `ImproperIntegralConverges`. -/
def ImproperIntegralDiverges (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier) : Prop :=
  ¬ ImproperIntegralConverges T f F hF a

/-- The value of the improper delta integral `∫_a^∞ f(t) Δt`, defined as the
limit of the Cauchy integrals `∫_a^b f(t) Δt` as `b → ∞` through the time
scale when this limit exists, and set to `0` otherwise. -/
noncomputable def improperIntegral (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier) : ℝ := by
  classical
  exact
    if h : ∃ L : ℝ,
        Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
          Filter.atTop (nhds L) then
      Classical.choose h
    else
      0

/-- When the improper integral converges, `improperIntegral` is indeed the
limit of the Cauchy integrals as the upper endpoint tends to infinity. -/
lemma improperIntegral_spec (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier)
    (hconv : ImproperIntegralConverges T f F hF a) :
    Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
      Filter.atTop (nhds (improperIntegral T f F hF a)) := by
  obtain ⟨-, -, L, hL⟩ := hconv
  have hex : ∃ L : ℝ,
      Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
        Filter.atTop (nhds L) := ⟨L, hL⟩
  have hchoose := Classical.choose_spec hex
  simpa [improperIntegral, dif_pos hex] using hchoose

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Setting

Let $\mathbb{T}$ be a time scale, with $T$ its carrier (a subset of $\mathbb{R}$). Let $f, F : T \to \mathbb{R}$, and let $a \in T$. The hypothesis $hF$ says that $F$ is a pre-antiderivative of $f$ on $T$, in the sense of the (unshown) predicate `IsPreAntiderivative`. The Cauchy integral $\int_a^b f(t)\,\Delta t$ for $a, b \in T$ is written $I(b)$ and is `cauchyIntegral T f F hF a b`.

## Definition 1: `IsRdContinuousOnRightRay`

$f$ is **rd-continuous on $[a,\infty)_{\mathbb{T}}$** if:

1. For every $t \in T$ with $a \le t$ and $t$ right-dense, $f$ is continuous at $t$.
2. For every $t \in T$ with $a \le t$ and $t$ left-dense, $f$ has a finite left-sided limit at $t$ (`HasLeftLimitAt T f t`).

## Definition 2: `ImproperIntegralConverges`

The improper delta integral $\int_a^\infty f(t)\,\Delta t$ **converges** if all of the following hold:

1. $T$ is unbounded above (i.e., $\neg\,\mathrm{BddAbove}\; T$, so $\sup T = \infty$).
2. $f$ is rd-continuous on $[a,\infty)_{\mathbb{T}}$ in the sense of Definition 1.
3. There exists $L \in \mathbb{R}$ such that $I(b) \to L$ as $b \to \infty$ through $T$. Explicitly, for every $\varepsilon > 0$ there is $b_0 \in T$ such that $|I(b) - L| < \varepsilon$ for all $b \in T$ with $b \ge b_0$.

## Definition 3: `ImproperIntegralDiverges`

The improper integral **diverges** if it does not converge, i.e., $\neg\,\mathrm{ImproperIntegralConverges}(\dots)$.

## Definition 4: `improperIntegral`

This defines a real number $\int_a^\infty f(t)\,\Delta t$ by:

- If there exists $L \in \mathbb{R}$ with $I(b) \to L$ as $b \to \infty$ in $T$, then the value is a chosen such $L$ (via `Classical.choose`).
- Otherwise, the value is $0$.

## Lemma: `improperIntegral_spec`

**Claim.** Assume $\int_a^\infty f(t)\,\Delta t$ converges in the sense of Definition 2. Then $I(b) \to \text{improperIntegral}(T, f, F, hF, a)$ as $b \to \infty$ through $T$.

**Proof idea (as formalized).** From the hypothesis, extract the limit $L$ with $I(b) \to L$. The existence of such an $L$ means the existential in the definition of `improperIntegral` is satisfied, so the chosen value tends to $I(b)$. The other two conjuncts of convergence (unboundedness and rd-continuity) are not used.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Statement A defines the improper integral as the limit of the Cauchy integrals when that limit exists, under the standing hypotheses that $\sup\mathbb{T}=\infty$ and $f$ is rd-continuous. Statement B is a lemma that, when the convergence predicate holds, $I(b)$ tends to the value returned by `improperIntegral`. Its convergence hypothesis includes the same unboundedness and rd-continuity conditions as A's standing assumptions, plus the existence of a limit. The two unused conjuncts do not change the content. The chosen value is a genuine limit, and it is unique because $\mathbb{R}$ is Hausdorff and $\mathbb{T}$ is unbounded above, so it agrees with A's limit. The conclusion matches A's definition in the convergent case.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | failed to synthesize instance of type class; Invalid `⟨...⟩` notation: The expected type of this term could not be determined | 0 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- `f` is rd-continuous on the right ray `[a, ∞)` of the time scale: it is
continuous at right-dense points of the ray and has finite left-sided limits at
left-dense points of the ray. -/
def IsRdContinuousOnRightRay (T : TimeScale) (f : T.carrier → ℝ)
    (a : T.carrier) : Prop :=
  (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → RightDense T t → ContinuousAt f t) ∧
    ∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → LeftDense T t → HasLeftLimitAt T f t

/-- The improper delta integral `∫_a^∞ f(t) Δt` converges if `sup T = ∞`,
`f` is rd-continuous on `[a, ∞)`, and the Cauchy integrals
`∫_a^b f(t) Δt` have a finite limit as `b → ∞` through the time scale. -/
def ImproperIntegralConverges (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier) : Prop :=
  ¬ BddAbove T.carrier ∧
    IsRdContinuousOnRightRay T f a ∧
    ∃ L : ℝ,
      Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
        Filter.atTop (nhds L)

/-- The improper delta integral `∫_a^∞ f(t) Δt` diverges if it does not
converge in the sense of `ImproperIntegralConverges`. -/
def ImproperIntegralDiverges (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier) : Prop :=
  ¬ ImproperIntegralConverges T f F hF a

/-- The value of the improper delta integral `∫_a^∞ f(t) Δt`, defined as the
limit of the Cauchy integrals `∫_a^b f(t) Δt` as `b → ∞` through the time
scale when this limit exists, and set to `0` otherwise. -/
noncomputable def improperIntegral (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier) : ℝ :=
  if h : ∃ L : ℝ,
      Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
        Filter.atTop (nhds L) then
    Classical.choose h
  else
    0

/-- When the improper integral converges, `improperIntegral` is indeed the
limit of the Cauchy integrals as the upper endpoint tends to infinity. -/
lemma improperIntegral_spec (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier)
    (hconv : ImproperIntegralConverges T f F hF a) :
    Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
      Filter.atTop (nhds (improperIntegral T f F hF a)) := by
  obtain ⟨-, -, L, hL⟩ := hconv
  simpa [improperIntegral, dif_pos ⟨L, hL⟩] using
    (Classical.choose_spec (⟨L, hL⟩ : ∃ L : ℝ,
      Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
        Filter.atTop (nhds L)))

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 33, col 2:
failed to synthesize instance of type class
  Decidable (∃ L, Filter.Tendsto (fun b => T.cauchyIntegral f F hF a b) Filter.atTop (nhds L))

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 48, col 35:
Invalid `⟨...⟩` notation: The expected type of this term could not be determined
```

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

/-- `f` is rd-continuous on the right ray `[a, ∞)` of the time scale: it is
continuous at right-dense points of the ray and has finite left-sided limits at
left-dense points of the ray. -/
def IsRdContinuousOnRightRay (T : TimeScale) (f : T.carrier → ℝ)
    (a : T.carrier) : Prop :=
  (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → RightDense T t → ContinuousAt f t) ∧
    ∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → LeftDense T t → HasLeftLimitAt T f t

/-- The improper delta integral `∫_a^∞ f(t) Δt` converges if `sup T = ∞`,
`f` is rd-continuous on `[a, ∞)`, and the Cauchy integrals
`∫_a^b f(t) Δt` have a finite limit as `b → ∞` through the time scale. -/
def ImproperIntegralConverges (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier) : Prop :=
  ¬ BddAbove T.carrier ∧
    IsRdContinuousOnRightRay T f a ∧
    ∃ L : ℝ,
      Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
        Filter.atTop (nhds L)

/-- The improper delta integral `∫_a^∞ f(t) Δt` diverges if it does not
converge in the sense of `ImproperIntegralConverges`. -/
def ImproperIntegralDiverges (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier) : Prop :=
  ¬ ImproperIntegralConverges T f F hF a

/-- The value of the improper delta integral `∫_a^∞ f(t) Δt`, defined as the
limit of the Cauchy integrals `∫_a^b f(t) Δt` as `b → ∞` through the time
scale when this limit exists, and set to `0` otherwise. -/
noncomputable def improperIntegral (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier) : ℝ := by
  classical
  exact
    if h : ∃ L : ℝ,
        Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
          Filter.atTop (nhds L) then
      Classical.choose h
    else
      0

/-- When the improper integral converges, `improperIntegral` is indeed the
limit of the Cauchy integrals as the upper endpoint tends to infinity. -/
lemma improperIntegral_spec (T : TimeScale) (f F : T.carrier → ℝ)
    (hF : IsPreAntiderivative T F f) (a : T.carrier)
    (hconv : ImproperIntegralConverges T f F hF a) :
    Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
      Filter.atTop (nhds (improperIntegral T f F hF a)) := by
  obtain ⟨-, -, L, hL⟩ := hconv
  have hex : ∃ L : ℝ,
      Filter.Tendsto (fun b : T.carrier => cauchyIntegral T f F hF a b)
        Filter.atTop (nhds L) := ⟨L, hL⟩
  have hchoose := Classical.choose_spec hex
  simpa [improperIntegral, dif_pos hex] using hchoose

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -539, col 8:
declaration uses `sorry`

warning at line -454, col 8:
declaration uses `sorry`

warning at line -431, col 8:
declaration uses `sorry`

warning at line -408, col 8:
declaration uses `sorry`

warning at line -279, col 8:
declaration uses `sorry`

warning at line -240, col 8:
declaration uses `sorry`

warning at line -224, col 8:
declaration uses `sorry`

warning at line -196, col 8:
declaration uses `sorry`

warning at line -147, col 8:
declaration uses `sorry`

warning at line -137, col 8:
declaration uses `sorry`

warning at line -123, col 8:
declaration uses `sorry`

warning at line -109, col 8:
declaration uses `sorry`

warning at line -51, col 8:
declaration uses `sorry`
```

</details>
