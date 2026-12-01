# unb-AryelKathleenDeAraujoSilva_thm_1_3_12

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 5 |
| PDF page / label / title | 35 / 1.3.12 / See [2, Theorem 1.76] |
| section | 1.3 Integration |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.6666666666666666 |

## Informal statement

```latex
If $f \in C_{r d}$ and $f^{\Delta} \geq 0$, then $f$ is nondecreasing.
```

## Informal proof

```latex
Let $f^{\Delta} \geq 0$ on $[a, b] \cap \mathbb{T}$ and let $s, t \in \mathbb{T}$, with $a \leq s \leq t \leq b$. Then

$$
f(t)=f(s)+\int_{s}^{t} f^{\Delta}(\tau) \Delta \tau \geq f(s),
$$

proving the result.
```

## Notation (from Stage A)

```latex
$C_{r d}$ denotes the set of all rd-continuous functions.
$f^{\Delta}$ denotes the delta derivative of $f$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not have time-scale calculus (rd-continuous functions and delta derivatives), so this monotonicity theorem for time scales is not available and would require new theory.

LeanSearch top hits: `monotone_of_deriv_nonneg`, `monotone_of_hasDerivAt_nonneg`, `HasDerivAt.nonneg_of_monotone`, `antitone_of_deriv_nonpos`, `antitone_of_hasDerivAt_nonpos`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00435 |

### Final Lean code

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

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: other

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

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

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

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Partial Structural** |
| outcome, with the finish pass | **Partial Structural** |
| outcome as logged by the run (before reassembly) | Partial Structural |
| goals extracted / solved | 2 / 0 |
| goals not extracted | 0 |
| goals skipped (budget) | 0 |
| cost (skeleton + goals) | $0.18076 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.01530 |

```lean
theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  have hf_pred : IsPredifferentiableWithRegionOfDifferentiation T f (kappa T) := by
    sorry
  have hMVT : ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) →
      |f s - f r| ≤ f s - f r := by
    sorry
  intro r s hrs
  have h := hMVT r s hrs
  have hnonneg : 0 ≤ f s - f r := by
    have h0 : 0 ≤ |f s - f r| := abs_nonneg (f s - f r)
    linarith
  linarith
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | unexpected token 'namespace'; expected 'lemma' | 0 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  have hf_pred : IsPredifferentiableWithRegionOfDifferentiation T f (kappa T) := by
    sorry
  have hMVT : ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) →
      |f s - f r| ≤ f s - f r := by
    sorry
  intro r s hrs
  have h := hMVT r s hrs
  have hnonneg : 0 ≤ f s - f r := by
    have h0 : 0 ≤ |f s - f r| := abs_nonneg (f s - f r)
    linarith
  linarith

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line -1, col 74:
unexpected token 'namespace'; expected 'lemma'
```

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  have hf_pred : IsPredifferentiableWithRegionOfDifferentiation T f (kappa T) := by
    sorry
  have hMVT : ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) →
      |f s - f r| ≤ f s - f r := by
    sorry
  intro r s hrs
  have h := hMVT r s hrs
  have hnonneg : 0 ≤ f s - f r := by
    have h0 : 0 ≤ |f s - f r| := abs_nonneg (f s - f r)
    linarith
  linarith
```

Compiler feedback sent back to the model:

```
warning at line -415, col 8:
declaration uses `sorry`

warning at line -330, col 8:
declaration uses `sorry`

warning at line -307, col 8:
declaration uses `sorry`

warning at line -284, col 8:
declaration uses `sorry`

warning at line -155, col 8:
declaration uses `sorry`

warning at line -116, col 8:
declaration uses `sorry`

warning at line -100, col 8:
declaration uses `sorry`

warning at line -72, col 8:
declaration uses `sorry`

warning at line -23, col 8:
declaration uses `sorry`

warning at line -13, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · failed

```lean
theorem nondecreasing_of_nonneg_delta_derivative_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hf_rd : T.IsRdContinuous f) (hf_diff : T.IsDeltaDifferentiableOnKappa f)
  (hderiv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) :
  T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.08766 |

<details>
<summary>final code</summary>

```lean
lemma singleton_mem_nhds_of_isLeftScatteredMax (T : TimeScale) {t : T.carrier}
    (h : IsLeftScatteredMax T t) : ({t} : Set T.carrier) ∈ nhds t := by
  have hnonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra hne
    have hrho : T.rho t = t := by
      simp [rho, hne]
    have hval : (T.rho t : ℝ) = (t : ℝ) := congrArg Subtype.val hrho
    linarith [h.2, hval]
  have hrho_eq : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    simp [rho, hnonempty]
  have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) := by
    refine ⟨(t : ℝ), ?_⟩
    rintro x ⟨_, hx⟩
    exact le_of_lt hx
  have hpre_eq :
      {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} = {t} := by
    ext s
    constructor
    · intro hs
      have hsrho : (T.rho t : ℝ) < (s : ℝ) := hs
      have hle_st : (s : ℝ) ≤ (t : ℝ) := h.1 s
      have hnot_lt : ¬ (s : ℝ) < (t : ℝ) := by
        intro hlt
        have hsle : (s : ℝ) ≤ (T.rho t : ℝ) := by
          rw [hrho_eq]
          exact le_csSup hbdd ⟨s.2, hlt⟩
        linarith
      have heq : (s : ℝ) = (t : ℝ) :=
        le_antisymm hle_st (le_of_not_gt hnot_lt)
      exact Set.mem_singleton_iff.mpr (Subtype.ext heq)
    · intro hs
      rw [Set.mem_singleton_iff] at hs
      subst hs
      exact h.2
  have hnhds :
      {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} ∈ nhds t := by
    have hcont : ContinuousAt (fun s : T.carrier => (s : ℝ)) t :=
      continuous_subtype_val.continuousAt
    exact hcont.preimage_mem_nhds (isOpen_Ioi.mem_nhds h.2)
  rw [hpre_eq] at hnhds
  exact hnhds

theorem nondecreasing_of_nonneg_delta_derivative_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hf_rd : T.IsRdContinuous f) (hf_diff : T.IsDeltaDifferentiableOnKappa f)
  (hderiv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t (hf_diff t ht)) :
  T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa := by
  dsimp [IsPredifferentiableWithRegionOfDifferentiation]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [continuous_iff_continuousAt]
    intro t
    by_cases ht : t ∈ T.kappa
    · exact (T.delta_differentiable_properties f t ht).1 (hf_diff t ht)
    · have hmax : IsLeftScatteredMax T t := by
        by_contra h
        exact ht (by simpa [kappa] using h)
      have hnhds : ({t} : Set T.carrier) ∈ nhds t :=
        singleton_mem_nhds_of_isLeftScatteredMax T hmax
      simp only [ContinuousAt, Filter.Tendsto]
      intro U hU
      rw [Filter.mem_map]
      refine Filter.mem_of_superset hnhds ?_
      intro s hs
      rw [Set.mem_singleton_iff] at hs
      subst hs
      exact mem_of_mem_nhds hU
  · intro x hx
    exact hx
  · simp
  · intro t ht
    rw [Set.mem_diff] at ht
    exact (ht.2 ht.1).elim
  · intro t ht
    exact hf_diff t ht
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | unexpected token 'namespace'; expected 'lemma'; don't know how to synthesize placeholder for argument `h`; Type mismatch: After simplification, term; Unknown constant `Filter.mem_of_mem_nhds` | 4 |
| 2 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |
| 3 | ✘ | ✘ | ✘ | unexpected token 'namespace'; expected 'lemma'; don't know how to synthesize placeholder for argument `h`; Application type mismatch: The argument | 0 |
| 4 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem nondecreasing_of_nonneg_delta_derivative_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hf_rd : T.IsRdContinuous f) (hf_diff : T.IsDeltaDifferentiableOnKappa f)
  (hderiv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) :
  T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa := by
  dsimp [IsPredifferentiableWithRegionOfDifferentiation]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [continuous_iff_continuousAt]
    intro t
    by_cases ht : t ∈ T.kappa
    · exact (T.delta_differentiable_properties f t ht).1 (hf_diff t ht)
    · have hmax : IsLeftScatteredMax T t := by
        by_contra h
        exact ht (by simpa [kappa] using h)
      have hnonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
        by_contra h
        have hrho : (T.rho t : ℝ) = (t : ℝ) := by
          have : T.rho t = t := by simp [rho, h]
          exact congrArg Subtype.val this
        linarith [hmax.2, hrho]
      have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) := by
        refine ⟨(t : ℝ), ?_⟩
        rintro x ⟨_, hx⟩
        exact le_of_lt hx
      have hrho_eq : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
        simp [rho, hnonempty]
      have hle_rho : ∀ (s : T.carrier), (s : ℝ) < (t : ℝ) → (s : ℝ) ≤ (T.rho t : ℝ) := by
        intro s hst
        rw [hrho_eq]
        exact le_csSup hbdd ⟨s.2, hst⟩
      have hpre_eq : {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} = ({t} : Set T.carrier) := by
        ext s
        constructor
        · intro hs
          have hsr : (T.rho t : ℝ) < (s : ℝ) := by simpa using hs
          have hle_st : (s : ℝ) ≤ (t : ℝ) := hmax.1 s
          have hnot_lt : ¬ (s : ℝ) < (t : ℝ) := by
            intro hlt
            have hsle : (s : ℝ) ≤ (T.rho t : ℝ) := hle_rho s hlt
            linarith
          have heq : (s : ℝ) = (t : ℝ) := le_antisymm hle_st (le_of_not_gt hnot_lt)
          exact Set.mem_singleton_iff.mpr (Subtype.ext heq)
        · intro hs
          rw [Set.mem_singleton_iff] at hs
          subst hs
          simpa using hmax.2
      have hnhds : ({t} : Set T.carrier) ∈ nhds t := by
        have hcont_val : ContinuousAt (fun s : T.carrier => (s : ℝ)) t :=
          continuous_subtype_val.continuousAt
        have hnhds_Ioi : Set.Ioi (T.rho t : ℝ) ∈ nhds (t : ℝ) :=
          isOpen_Ioi.mem_nhds hmax.2
        have hpre_nhds : {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} ∈ nhds t :=
          hcont_val.preimage_mem_nhds hnhds_Ioi
        simpa [hpre_eq] using hpre_nhds
      change ∀ U ∈ nhds (f t), f ⁻¹' U ∈ nhds t
      intro U hU
      have htU : f t ∈ U := Filter.mem_of_mem_nhds hU
      have hsub : ({t} : Set T.carrier) ⊆ f ⁻¹' U := by
        intro s hs
        rw [Set.mem_singleton_iff] at hs
        subst hs
        exact htU
      exact Filter.mem_of_superset hnhds hsub
  · intro x hx
    exact hx
  · simp
  · intro t ht
    rw [Set.mem_diff] at ht
    exact (ht.2 ht.1).elim
  · intro t ht
    exact hf_diff t ht

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line -1, col 74:
unexpected token 'namespace'; expected 'lemma'

error at line 5, col 77:
don't know how to synthesize placeholder for argument `h`
context:
T : TimeScale
f : ↑T.carrier → ℝ
hf_rd : T.IsRdContinuous f
hf_diff : T.IsDeltaDifferentiableOnKappa f
t : ↑T.carrier
ht : t ∈ T.kappa
⊢ T.IsDeltaDifferentiableAtSome f t

Note: All parameter types and holes (e.g., `_`) in the header of a theorem are resolved before the proof is processed; information from the proof cannot be used to infer what these values should be

error at line 55, col 8:
Type mismatch: After simplification, term
  hpre_nhds
 has type
  {s | T.rho t < s} ∈ nhds t
but is expected to have type
  {t} ∈ nhds t

error at line 58, col 28:
Unknown constant `Filter.mem_of_mem_nhds`
```

- loogle `continuous_iff_continuousAt` → `continuous_iff_continuousAt`

- loogle `IsOpen.mem_nhds` → `IsOpen.mem_nhds`

- loogle `isOpen_induced_iff` → `isOpen_induced_iff`

- loogle `ContinuousAt.preimage_mem_nhds` → `ContinuousAt.preimage_mem_nhds`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

lemma singleton_mem_nhds_of_isLeftScatteredMax (T : TimeScale) {t : T.carrier}
    (h : IsLeftScatteredMax T t) : ({t} : Set T.carrier) ∈ nhds t := by
  have hnonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra hne
    have hrho : T.rho t = t := by
      simp [rho, hne]
    have hval : (T.rho t : ℝ) = (t : ℝ) := congrArg Subtype.val hrho
    linarith [h.2, hval]
  have hrho_eq : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    simp [rho, hnonempty]
  have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) := by
    refine ⟨(t : ℝ), ?_⟩
    rintro x ⟨_, hx⟩
    exact le_of_lt hx
  have hpre_eq :
      {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} = {t} := by
    ext s
    constructor
    · intro hs
      have hsrho : (T.rho t : ℝ) < (s : ℝ) := hs
      have hle_st : (s : ℝ) ≤ (t : ℝ) := h.1 s
      have hnot_lt : ¬ (s : ℝ) < (t : ℝ) := by
        intro hlt
        have hsle : (s : ℝ) ≤ (T.rho t : ℝ) := by
          rw [hrho_eq]
          exact le_csSup hbdd ⟨s.2, hlt⟩
        linarith
      have heq : (s : ℝ) = (t : ℝ) :=
        le_antisymm hle_st (le_of_not_gt hnot_lt)
      exact Set.mem_singleton_iff.mpr (Subtype.ext heq)
    · intro hs
      rw [Set.mem_singleton_iff] at hs
      subst hs
      exact h.2
  have hnhds :
      {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} ∈ nhds t := by
    have hcont : ContinuousAt (fun s : T.carrier => (s : ℝ)) t :=
      continuous_subtype_val.continuousAt
    exact hcont.preimage_mem_nhds (isOpen_Ioi.mem_nhds h.2)
  rw [hpre_eq] at hnhds
  exact hnhds

theorem nondecreasing_of_nonneg_delta_derivative_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hf_rd : T.IsRdContinuous f) (hf_diff : T.IsDeltaDifferentiableOnKappa f)
  (hderiv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t (hf_diff t ht)) :
  T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa := by
  dsimp [IsPredifferentiableWithRegionOfDifferentiation]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [continuous_iff_continuousAt]
    intro t
    by_cases ht : t ∈ T.kappa
    · exact (T.delta_differentiable_properties f t ht).1 (hf_diff t ht)
    · have hmax : IsLeftScatteredMax T t := by
        by_contra h
        exact ht (by simpa [kappa] using h)
      have hnhds : ({t} : Set T.carrier) ∈ nhds t :=
        singleton_mem_nhds_of_isLeftScatteredMax T hmax
      rw [ContinuousAt]
      intro U hU
      have htU : f t ∈ U := mem_of_mem_nhds hU
      have hsub : ({t} : Set T.carrier) ⊆ f ⁻¹' U := by
        intro s hs
        rw [Set.mem_singleton_iff] at hs
        subst hs
        exact htU
      exact Filter.mem_of_superset hnhds hsub
  · intro x hx
    exact hx
  · simp
  · intro t ht
    rw [Set.mem_diff] at ht
    exact (ht.2 ht.1).elim
  · intro t ht
    exact hf_diff t ht

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem nondecreasing_of_nonneg_delta_derivative_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hf_rd : T.IsRdContinuous f) (hf_diff : T.IsDeltaDifferentiableOnKappa f)
  (hderiv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) :
  T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

lemma singleton_mem_nhds_of_isLeftScatteredMax (T : TimeScale) {t : T.carrier}
    (h : IsLeftScatteredMax T t) : ({t} : Set T.carrier) ∈ nhds t := by
  have hnonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra hne
    have hrho : T.rho t = t := by
      simp [rho, hne]
    have hval : (T.rho t : ℝ) = (t : ℝ) := congrArg Subtype.val hrho
    linarith [h.2, hval]
  have hrho_eq : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    simp [rho, hnonempty]
  have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) := by
    refine ⟨(t : ℝ), ?_⟩
    rintro x ⟨_, hx⟩
    exact le_of_lt hx
  have hpre_eq :
      {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} = {t} := by
    ext s
    constructor
    · intro hs
      have hsrho : (T.rho t : ℝ) < (s : ℝ) := hs
      have hle_st : (s : ℝ) ≤ (t : ℝ) := h.1 s
      have hnot_lt : ¬ (s : ℝ) < (t : ℝ) := by
        intro hlt
        have hsle : (s : ℝ) ≤ (T.rho t : ℝ) := by
          rw [hrho_eq]
          exact le_csSup hbdd ⟨s.2, hlt⟩
        linarith
      have heq : (s : ℝ) = (t : ℝ) :=
        le_antisymm hle_st (le_of_not_gt hnot_lt)
      exact Set.mem_singleton_iff.mpr (Subtype.ext heq)
    · intro hs
      rw [Set.mem_singleton_iff] at hs
      subst hs
      exact h.2
  have hnhds :
      {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} ∈ nhds t := by
    have hcont : ContinuousAt (fun s : T.carrier => (s : ℝ)) t :=
      continuous_subtype_val.continuousAt
    exact hcont.preimage_mem_nhds (isOpen_Ioi.mem_nhds h.2)
  rw [hpre_eq] at hnhds
  exact hnhds

theorem nondecreasing_of_nonneg_delta_derivative_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hf_rd : T.IsRdContinuous f) (hf_diff : T.IsDeltaDifferentiableOnKappa f)
  (hderiv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) :
  T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa := by
  dsimp [IsPredifferentiableWithRegionOfDifferentiation]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [continuous_iff_continuousAt]
    intro t
    by_cases ht : t ∈ T.kappa
    · exact (T.delta_differentiable_properties f t ht).1 (hf_diff t ht)
    · have hmax : IsLeftScatteredMax T t := by
        by_contra h
        exact ht (by simpa [kappa] using h)
      have hnhds : ({t} : Set T.carrier) ∈ nhds t :=
        singleton_mem_nhds_of_isLeftScatteredMax T hmax
      simp only [ContinuousAt, Filter.Tendsto]
      intro U hU
      have htU : f t ∈ U := mem_of_mem_nhds hU
      have hsub : ({t} : Set T.carrier) ⊆ f ⁻¹' U := by
        intro s hs
        rw [Set.mem_singleton_iff] at hs
        subst hs
        exact htU
      exact Filter.mem_of_superset hnhds hsub
  · intro x hx
    exact hx
  · simp
  · intro t ht
    rw [Set.mem_diff] at ht
    exact (ht.2 ht.1).elim
  · intro t ht
    exact hf_diff t ht

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line -1, col 74:
unexpected token 'namespace'; expected 'lemma'

error at line 47, col 77:
don't know how to synthesize placeholder for argument `h`
context:
T : TimeScale
f : ↑T.carrier → ℝ
hf_rd : T.IsRdContinuous f
hf_diff : T.IsDeltaDifferentiableOnKappa f
t : ↑T.carrier
ht : t ∈ T.kappa
⊢ T.IsDeltaDifferentiableAtSome f t

Note: All parameter types and holes (e.g., `_`) in the header of a theorem are resolved before the proof is processed; information from the proof cannot be used to infer what these values should be

error at line 68, col 41:
Application type mismatch: The argument
  hsub
has type
  {t} ⊆ f ⁻¹' U
but is expected to have type
  ?m.118 ⊆ U
in the application
  Filter.mem_of_superset ?m.120 hsub
```

</details>

<details>
<summary>attempt 4</summary>

```lean
lemma singleton_mem_nhds_of_isLeftScatteredMax (T : TimeScale) {t : T.carrier}
    (h : IsLeftScatteredMax T t) : ({t} : Set T.carrier) ∈ nhds t := by
  have hnonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra hne
    have hrho : T.rho t = t := by
      simp [rho, hne]
    have hval : (T.rho t : ℝ) = (t : ℝ) := congrArg Subtype.val hrho
    linarith [h.2, hval]
  have hrho_eq : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    simp [rho, hnonempty]
  have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) := by
    refine ⟨(t : ℝ), ?_⟩
    rintro x ⟨_, hx⟩
    exact le_of_lt hx
  have hpre_eq :
      {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} = {t} := by
    ext s
    constructor
    · intro hs
      have hsrho : (T.rho t : ℝ) < (s : ℝ) := hs
      have hle_st : (s : ℝ) ≤ (t : ℝ) := h.1 s
      have hnot_lt : ¬ (s : ℝ) < (t : ℝ) := by
        intro hlt
        have hsle : (s : ℝ) ≤ (T.rho t : ℝ) := by
          rw [hrho_eq]
          exact le_csSup hbdd ⟨s.2, hlt⟩
        linarith
      have heq : (s : ℝ) = (t : ℝ) :=
        le_antisymm hle_st (le_of_not_gt hnot_lt)
      exact Set.mem_singleton_iff.mpr (Subtype.ext heq)
    · intro hs
      rw [Set.mem_singleton_iff] at hs
      subst hs
      exact h.2
  have hnhds :
      {s : T.carrier | (s : ℝ) ∈ Set.Ioi (T.rho t : ℝ)} ∈ nhds t := by
    have hcont : ContinuousAt (fun s : T.carrier => (s : ℝ)) t :=
      continuous_subtype_val.continuousAt
    exact hcont.preimage_mem_nhds (isOpen_Ioi.mem_nhds h.2)
  rw [hpre_eq] at hnhds
  exact hnhds

theorem nondecreasing_of_nonneg_delta_derivative_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hf_rd : T.IsRdContinuous f) (hf_diff : T.IsDeltaDifferentiableOnKappa f)
  (hderiv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t (hf_diff t ht)) :
  T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa := by
  dsimp [IsPredifferentiableWithRegionOfDifferentiation]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [continuous_iff_continuousAt]
    intro t
    by_cases ht : t ∈ T.kappa
    · exact (T.delta_differentiable_properties f t ht).1 (hf_diff t ht)
    · have hmax : IsLeftScatteredMax T t := by
        by_contra h
        exact ht (by simpa [kappa] using h)
      have hnhds : ({t} : Set T.carrier) ∈ nhds t :=
        singleton_mem_nhds_of_isLeftScatteredMax T hmax
      simp only [ContinuousAt, Filter.Tendsto]
      intro U hU
      rw [Filter.mem_map]
      refine Filter.mem_of_superset hnhds ?_
      intro s hs
      rw [Set.mem_singleton_iff] at hs
      subst hs
      exact mem_of_mem_nhds hU
  · intro x hx
    exact hx
  · simp
  · intro t ht
    rw [Set.mem_diff] at ht
    exact (ht.2 ht.1).elim
  · intro t ht
    exact hf_diff t ht
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem nondecreasing_of_nonneg_delta_derivative_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hf_rd : T.IsRdContinuous f) (hf_diff : T.IsDeltaDifferentiableOnKappa f)
  (hderiv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) :
  T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa
```

</details>

#### Goal 2 · failed

```lean
theorem nondecreasing_of_nonneg_delta_derivative_goal_2 : ∀ (T : TimeScale) (f : ↑T.carrier → ℝ),
  T.IsRdContinuous f →
    ∀ (hf_diff : T.IsDeltaDifferentiableOnKappa f),
      (∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) →
        T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa →
          ∀ (r s : ↑T.carrier), ↑r ≤ ↑s → |f s - f r| ≤ f s - f r := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.07780 |

<details>
<summary>final code</summary>

```lean
theorem nondecreasing_of_nonneg_delta_derivative_goal_2 : ∀ (T : TimeScale) (f : ↑T.carrier → ℝ),
  T.IsRdContinuous f →
    ∀ (hf_diff : T.IsDeltaDifferentiableOnKappa f),
      (∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t (hf_diff t ht)) →
        T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa →
          ∀ (r s : ↑T.carrier), ↑r ≤ ↑s → |f s - f r| ≤ f s - f r := by
  intro T f _ hf_diff h_nonneg h_prediff r s hrs
  have h_nonneg' : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa),
      0 ≤ T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) := by
    intro t ht
    have h1 : h_prediff.2.2.2.2 t ht = hf_diff t ht := Subsingleton.elim _ _
    rw [h1]
    exact h_nonneg t ht
  have h_deriv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa),
      |T.deltaDerivative f t (h_prediff.2.2.2.2 t ht)| ≤
        T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) := by
    intro t ht
    rw [abs_of_nonneg (h_nonneg' t ht)]
  exact mean_value_theorem_predifferentiable T f f T.kappa h_prediff h_prediff h_deriv r s hrs
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | unexpected token 'namespace'; expected 'lemma'; don't know how to synthesize placeholder for argument `h`; No goals to be solved ×2 | 0 |
| 2 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |
| 3 | ✘ | ✘ | ✘ | don't know how to synthesize placeholder for argument `h` | 0 |
| 4 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem nondecreasing_of_nonneg_delta_derivative_goal_2 : ∀ (T : TimeScale) (f : ↑T.carrier → ℝ),
  T.IsRdContinuous f →
    ∀ (hf_diff : T.IsDeltaDifferentiableOnKappa f),
      (∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) →
        T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa →
          ∀ (r s : ↑T.carrier), ↑r ≤ ↑s → |f s - f r| ≤ f s - f r := by
  intro T f h_rd hf_diff h_nonneg h_prediff r s hrs
  have h_deriv : ∀ (t : T.carrier) (ht : t ∈ T.kappa),
      |T.deltaDerivative f t (h_prediff.2.2.2.2 t ht)| ≤
        T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) := by
    intro t ht
    have h_nonneg_t : 0 ≤ T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) := by
      convert h_nonneg t ht
      exact Subsingleton.elim _ _
    rw [abs_of_nonneg h_nonneg_t]
    exact le_refl _
  exact mean_value_theorem_predifferentiable T f f T.kappa h_prediff h_prediff h_deriv r s hrs

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line -1, col 74:
unexpected token 'namespace'; expected 'lemma'

error at line 6, col 72:
don't know how to synthesize placeholder for argument `h`
context:
T : TimeScale
f : ↑T.carrier → ℝ
hf_diff : T.IsDeltaDifferentiableOnKappa f
t : ↑T.carrier
ht : t ∈ T.kappa
⊢ T.IsDeltaDifferentiableAtSome f t

Note: All parameter types and holes (e.g., `_`) in the header of a theorem are resolved before the proof is processed; information from the proof cannot be used to infer what these values should be

error at line 16, col 6:
No goals to be solved

error at line 18, col 4:
No goals to be solved
```

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem nondecreasing_of_nonneg_delta_derivative_goal_2 : ∀ (T : TimeScale) (f : ↑T.carrier → ℝ),
  T.IsRdContinuous f →
    ∀ (hf_diff : T.IsDeltaDifferentiableOnKappa f),
      (∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t (hf_diff t ht)) →
        T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa →
          ∀ (r s : ↑T.carrier), ↑r ≤ ↑s → |f s - f r| ≤ f s - f r := by
  intro T f _ hf_diff h_nonneg h_prediff r s hrs
  have h_deriv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa),
      |T.deltaDerivative f t (h_prediff.2.2.2.2 t ht)| ≤
        T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) := by
    intro t ht
    have h_eq : T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) =
        T.deltaDerivative f t (hf_diff t ht) :=
      congrArg (T.deltaDerivative f t)
        (Subsingleton.elim (h_prediff.2.2.2.2 t ht) (hf_diff t ht))
    have h_nonneg_t : 0 ≤ T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) := by
      rw [h_eq]
      exact h_nonneg t ht
    exact le_of_eq (abs_of_nonneg h_nonneg_t)
  exact mean_value_theorem_predifferentiable T f f T.kappa h_prediff h_prediff h_deriv r s hrs
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem nondecreasing_of_nonneg_delta_derivative_goal_2 : ∀ (T : TimeScale) (f : ↑T.carrier → ℝ),
  T.IsRdContinuous f →
    ∀ (hf_diff : T.IsDeltaDifferentiableOnKappa f),
      (∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) →
        T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa →
          ∀ (r s : ↑T.carrier), ↑r ≤ ↑s → |f s - f r| ≤ f s - f r
```

</details>

<details>
<summary>attempt 3</summary>

```lean
theorem nondecreasing_of_nonneg_delta_derivative_goal_2 : ∀ (T : TimeScale) (f : ↑T.carrier → ℝ),
  T.IsRdContinuous f →
    ∀ (hf_diff : T.IsDeltaDifferentiableOnKappa f),
      (∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) →
        T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa →
          ∀ (r s : ↑T.carrier), ↑r ≤ ↑s → |f s - f r| ≤ f s - f r := by
  intro T f _ hf_diff h_nonneg h_prediff r s hrs
  have h_deriv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa),
      |T.deltaDerivative f t (h_prediff.2.2.2.2 t ht)| ≤
        T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) := by
    intro t ht
    have h_nonneg_t : 0 ≤ T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) :=
      h_nonneg t ht
    exact le_of_eq (abs_of_nonneg h_nonneg_t)
  exact mean_value_theorem_predifferentiable T f f T.kappa h_prediff h_prediff h_deriv r s hrs
```

Compiler feedback sent back to the model:

```
error at line 4, col 72:
don't know how to synthesize placeholder for argument `h`
context:
T : TimeScale
f : ↑T.carrier → ℝ
hf_diff : T.IsDeltaDifferentiableOnKappa f
t : ↑T.carrier
ht : t ∈ T.kappa
⊢ T.IsDeltaDifferentiableAtSome f t

Note: All parameter types and holes (e.g., `_`) in the header of a theorem are resolved before the proof is processed; information from the proof cannot be used to infer what these values should be
```

</details>

<details>
<summary>attempt 4</summary>

```lean
theorem nondecreasing_of_nonneg_delta_derivative_goal_2 : ∀ (T : TimeScale) (f : ↑T.carrier → ℝ),
  T.IsRdContinuous f →
    ∀ (hf_diff : T.IsDeltaDifferentiableOnKappa f),
      (∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t (hf_diff t ht)) →
        T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa →
          ∀ (r s : ↑T.carrier), ↑r ≤ ↑s → |f s - f r| ≤ f s - f r := by
  intro T f _ hf_diff h_nonneg h_prediff r s hrs
  have h_nonneg' : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa),
      0 ≤ T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) := by
    intro t ht
    have h1 : h_prediff.2.2.2.2 t ht = hf_diff t ht := Subsingleton.elim _ _
    rw [h1]
    exact h_nonneg t ht
  have h_deriv : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa),
      |T.deltaDerivative f t (h_prediff.2.2.2.2 t ht)| ≤
        T.deltaDerivative f t (h_prediff.2.2.2.2 t ht) := by
    intro t ht
    rw [abs_of_nonneg (h_nonneg' t ht)]
  exact mean_value_theorem_predifferentiable T f f T.kappa h_prediff h_prediff h_deriv r s hrs
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem nondecreasing_of_nonneg_delta_derivative_goal_2 : ∀ (T : TimeScale) (f : ↑T.carrier → ℝ),
  T.IsRdContinuous f →
    ∀ (hf_diff : T.IsDeltaDifferentiableOnKappa f),
      (∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), 0 ≤ T.deltaDerivative f t ⋯) →
        T.IsPredifferentiableWithRegionOfDifferentiation f T.kappa →
          ∀ (r s : ↑T.carrier), ↑r ≤ ↑s → |f s - f r| ≤ f s - f r
```

</details>

### Assembled proof, main run

From `runs/proofs_assembled_main.jsonl` (reassembled from the logged goals; this is what the main-run outcome is based on).

| field | value |
|---|---|
| compiles | ✔ |
| uses sorry | ✔ |
| timed out | ✘ |
| axioms | propext, sorryAx, Classical.choice, Quot.sound |
| errors (distinct) | — |

<details>
<summary>assembled Lean file</summary>

```lean
theorem nondecreasing_of_nonneg_delta_derivative
    (T : TimeScale) (f : T.carrier → ℝ)
    (hf_rd : IsRdContinuous T f)
    (hf_diff : IsDeltaDifferentiableOnKappa T f)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      0 ≤ deltaDerivative T f t (hf_diff t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) → f r ≤ f s := by
  have hf_pred : IsPredifferentiableWithRegionOfDifferentiation T f (kappa T) := by
    sorry
  have hMVT : ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) →
      |f s - f r| ≤ f s - f r := by
    sorry
  intro r s hrs
  have h := hMVT r s hrs
  have hnonneg : 0 ≤ f s - f r := by
    have h0 : 0 ≤ |f s - f r| := abs_nonneg (f s - f r)
    linarith
  linarith

#print axioms nondecreasing_of_nonneg_delta_derivative
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
