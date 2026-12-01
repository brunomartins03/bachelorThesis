# unb-AryelKathleenDeAraujoSilva_thm_2_3_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 6 |
| PDF page / label / title | 63 / 2.3.1 / See [8, Theorem 5.1] |
| section | 2.3 Examples |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✘ (missing hypothesis) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.5 |

## Informal statement

```latex
Let $f: \mathbb{T} \rightarrow \mathbb{R}$. Then $f$ is 1-periodic if, and only if, there exists $c \in \mathbb{R}$ such that

\begin{equation*}
f(t)=\frac{c}{\mu(t)} \text { for all } t \in \mathbb{T} . \tag{2.14}
\end{equation*}
```

## Informal proof

```latex
Suppose there exists $c \in \mathbb{R}$ such that $f: \mathbb{T} \rightarrow \mathbb{R}$ is given by (2.14). Then

$$
\sigma^{\Delta}(t) f(\sigma(t))=\frac{\mu(\sigma(t))}{\mu(t)} \cdot \frac{c}{\mu(\sigma(t))}=\frac{c}{\mu(t)}=f(t) .
$$

Now, suppose $f$ is 1 -periodic, by Definition 2.2.1,

$$
\sigma^{\Delta}(t) f(\sigma(t))=f(t) .
$$

By Remark 2.2.2,

$$
(\mu f)^{\sigma}=\mu f .
$$

Hence, $(\mu f)(t)$ is independent of $t \in \mathbb{T}$, and equal to a constant $c$, which implies

$$
f(t)=\frac{c}{\mu(t)},
$$

for all $t \in \mathbb{T}$.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, i.e., a closed and nonempty subset of the real numbers.
$\mu(t)=\sigma(t)-t$ is the graininess function.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_lem_2_1_3](unb-AryelKathleenDeAraujoSilva_lem_2_1_3.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement depends on an undefined μ(t) and a nonstandard characterization of 1-periodic functions not present in Mathlib.

LeanSearch top hits: `Function.Periodic`, `Function.Periodic.eq`, `Function.Periodic.funext`, `Function.Periodic.zsmul`, `Function.Periodic.sub_eq`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00472 |

### Final Lean code

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 5.1]): a function `f : T → ℝ` is `1`-periodic if
and only if there exists a constant `c ∈ ℝ` such that `f(t) = c / μ(t)` for all
`t ∈ T`. -/
theorem isOmegaPeriodic_one_iff_exists_const_div_mu
    (T : TimeScale) (f : T.carrier → ℝ) :
    IsOmegaPeriodic T 1 f ↔
      ∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: missing hypothesis

Lean back-translated to English by Haiku:

```markdown
**Theorem (Bohner–Peterson, Theorem 5.1).** Let $\mathbb{T}$ be a time scale, and let $f : \mathbb{T} \to \mathbb{R}$. Then $f$ is $1$-periodic on $\mathbb{T}$ if and only if there exists a constant $c \in \mathbb{R}$ such that
$$f(t) = \frac{c}{\mu(t)} \quad \text{for all } t \in \mathbb{T},$$
where $\mu(t) = \sigma(t) - t$ is the graininess function of $\mathbb{T}$.

**Notes on the translation:**

- The hypothesis "$\mathbb{T}$ is a time scale" is part of the type `TimeScale`, and no further hypotheses are added.
- `IsOmegaPeriodic T 1 f` is the library's predicate for $f$ being $\omega$-periodic with $\omega = 1$. I have not seen its definition, so I have rendered it as "$1$-periodic on $\mathbb{T}$." The usual definition is $f(t+1) = f(t)$ for $t \in \mathbb{T}$, with $\mathbb{T}$ required to be invariant under shifts by $1$, but the exact form depends on the library.
- The expression `c / T.mu t` is real division in Lean, which uses the convention $x/0 = 0$. Where $\mu(t) = 0$ (right-dense points), the right-hand side therefore reads as $0$ in Lean, not as an undefined quantity. Standard mathematical usage would normally exclude such points or assume $\mu(t) > 0$, so this convention matters when interpreting the statement.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A implicitly needs μ(t) > 0 (or a discrete time scale) for c/μ(t) to be defined. Statement B has no such hypothesis, and Lean's convention x/0 = 0 turns the right-dense case into the claim f(t) = 0. That claim is false: on T = ℝ, every 1-periodic function is a counterexample unless it is identically zero.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 5.1]): a function `f : T → ℝ` is `1`-periodic if
and only if there exists a constant `c ∈ ℝ` such that `f(t) = c / μ(t)` for all
`t ∈ T`. -/
theorem isOmegaPeriodic_one_iff_exists_const_div_mu
    (T : TimeScale) (f : T.carrier → ℝ) :
    IsOmegaPeriodic T 1 f ↔
      ∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1596, col 8:
declaration uses `sorry`

warning at line -1511, col 8:
declaration uses `sorry`

warning at line -1488, col 8:
declaration uses `sorry`

warning at line -1465, col 8:
declaration uses `sorry`

warning at line -1336, col 8:
declaration uses `sorry`

warning at line -1297, col 8:
declaration uses `sorry`

warning at line -1281, col 8:
declaration uses `sorry`

warning at line -1253, col 8:
declaration uses `sorry`

warning at line -1204, col 8:
declaration uses `sorry`

warning at line -1194, col 8:
declaration uses `sorry`

warning at line -1180, col 8:
declaration uses `sorry`

warning at line -1166, col 8:
declaration uses `sorry`

warning at line -1108, col 8:
declaration uses `sorry`

warning at line -995, col 8:
declaration uses `sorry`

warning at line -978, col 8:
declaration uses `sorry`

warning at line -958, col 8:
declaration uses `sorry`

warning at line -931, col 8:
declaration uses `sorry`

warning at line -908, col 8:
declaration uses `sorry`

warning at line -828, col 8:
declaration uses `sorry`

warning at line -808, col 8:
declaration uses `sorry`

warning at line -764, col 8:
declaration uses `sorry`

warning at line -712, col 8:
declaration uses `sorry`

warning at line -694, col 8:
declaration uses `sorry`

warning at line -650, col 8:
declaration uses `sorry`

warning at line -625, col 8:
declaration uses `sorry`

warning at line -567, col 8:
declaration uses `sorry`

warning at line -555, col 8:
declaration uses `sorry`

warning at line -479, col 8:
declaration uses `sorry`

warning at line -415, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -401, col 8:
declaration uses `sorry`

warning at line -351, col 8:
declaration uses `sorry`

warning at line -309, col 8:
declaration uses `sorry`

warning at line -259, col 8:
declaration uses `sorry`

warning at line -194, col 8:
declaration uses `sorry`

warning at line -178, col 8:
declaration uses `sorry`

warning at line -162, col 8:
declaration uses `sorry`

warning at line -138, col 8:
declaration uses `sorry`

warning at line -118, col 8:
declaration uses `sorry`

warning at line -95, col 8:
declaration uses `sorry`

warning at line -58, col 8:
declaration uses `sorry`

warning at line -46, col 8:
declaration uses `sorry`

warning at line -29, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Partial Structural** |
| outcome, with the finish pass | **Partial Structural** |
| outcome as logged by the run (before reassembly) | Partial Structural |
| goals extracted / solved | 2 / 1 |
| goals not extracted | 0 |
| goals skipped (budget) | 1 |
| cost (skeleton + goals) | $0.27779 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01180 |

```lean
theorem isOmegaPeriodic_one_iff_exists_const_div_mu
    (T : TimeScale) (f : T.carrier → ℝ) :
    IsOmegaPeriodic T 1 f ↔
      ∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t := by
  have hper : IsOmegaPeriodic T 1 f ↔
      ∀ t : T.carrier, t ∈ kappa T →
        (T.mu (T.sigma t) / T.mu t) * f (T.sigma t) = f t := by sorry
  have hforward : IsOmegaPeriodic T 1 f →
      ∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t := by sorry
  have hbackward : (∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t) →
      IsOmegaPeriodic T 1 f := by sorry
  exact ⟨hforward, hbackward⟩
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem isOmegaPeriodic_one_iff_exists_const_div_mu
    (T : TimeScale) (f : T.carrier → ℝ) :
    IsOmegaPeriodic T 1 f ↔
      ∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t := by
  have hper : IsOmegaPeriodic T 1 f ↔
      ∀ t : T.carrier, t ∈ kappa T →
        (T.mu (T.sigma t) / T.mu t) * f (T.sigma t) = f t := by sorry
  have hforward : IsOmegaPeriodic T 1 f →
      ∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t := by sorry
  have hbackward : (∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t) →
      IsOmegaPeriodic T 1 f := by sorry
  exact ⟨hforward, hbackward⟩
```

Compiler feedback sent back to the model:

```
warning at line -1598, col 8:
declaration uses `sorry`

warning at line -1513, col 8:
declaration uses `sorry`

warning at line -1490, col 8:
declaration uses `sorry`

warning at line -1467, col 8:
declaration uses `sorry`

warning at line -1338, col 8:
declaration uses `sorry`

warning at line -1299, col 8:
declaration uses `sorry`

warning at line -1283, col 8:
declaration uses `sorry`

warning at line -1255, col 8:
declaration uses `sorry`

warning at line -1206, col 8:
declaration uses `sorry`

warning at line -1196, col 8:
declaration uses `sorry`

warning at line -1182, col 8:
declaration uses `sorry`

warning at line -1168, col 8:
declaration uses `sorry`

warning at line -1110, col 8:
declaration uses `sorry`

warning at line -997, col 8:
declaration uses `sorry`

warning at line -980, col 8:
declaration uses `sorry`

warning at line -960, col 8:
declaration uses `sorry`

warning at line -933, col 8:
declaration uses `sorry`

warning at line -910, col 8:
declaration uses `sorry`

warning at line -830, col 8:
declaration uses `sorry`

warning at line -810, col 8:
declaration uses `sorry`

warning at line -766, col 8:
declaration uses `sorry`

warning at line -714, col 8:
declaration uses `sorry`

warning at line -696, col 8:
declaration uses `sorry`

warning at line -652, col 8:
declaration uses `sorry`

warning at line -627, col 8:
declaration uses `sorry`

warning at line -569, col 8:
declaration uses `sorry`

warning at line -557, col 8:
declaration uses `sorry`

warning at line -481, col 8:
declaration uses `sorry`

warning at line -417, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -403, col 8:
declaration uses `sorry`

warning at line -353, col 8:
declaration uses `sorry`

warning at line -311, col 8:
declaration uses `sorry`

warning at line -261, col 8:
declaration uses `sorry`

warning at line -196, col 8:
declaration uses `sorry`

warning at line -180, col 8:
declaration uses `sorry`

warning at line -164, col 8:
declaration uses `sorry`

warning at line -140, col 8:
declaration uses `sorry`

warning at line -120, col 8:
declaration uses `sorry`

warning at line -97, col 8:
declaration uses `sorry`

warning at line -60, col 8:
declaration uses `sorry`

warning at line -48, col 8:
declaration uses `sorry`

warning at line -31, col 8:
declaration uses `sorry`

warning at line -14, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · success

```lean
theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ) :
  T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00733 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ) :
  T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t := by
  constructor
  · intro h t ht
    have h' := h t ht
    simpa [TimeScale.IsOmegaPeriodic, iteratedShift, iteratedShiftComp] using h'
  · intro h t ht
    have h' := h t ht
    simpa [TimeScale.IsOmegaPeriodic, iteratedShift, iteratedShiftComp] using h'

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

theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ) :
  T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t := by
  constructor
  · intro h t ht
    have h' := h t ht
    simpa [TimeScale.IsOmegaPeriodic, iteratedShift, iteratedShiftComp] using h'
  · intro h t ht
    have h' := h t ht
    simpa [TimeScale.IsOmegaPeriodic, iteratedShift, iteratedShiftComp] using h'

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1598, col 8:
declaration uses `sorry`

warning at line -1513, col 8:
declaration uses `sorry`

warning at line -1490, col 8:
declaration uses `sorry`

warning at line -1467, col 8:
declaration uses `sorry`

warning at line -1338, col 8:
declaration uses `sorry`

warning at line -1299, col 8:
declaration uses `sorry`

warning at line -1283, col 8:
declaration uses `sorry`

warning at line -1255, col 8:
declaration uses `sorry`

warning at line -1206, col 8:
declaration uses `sorry`

warning at line -1196, col 8:
declaration uses `sorry`

warning at line -1182, col 8:
declaration uses `sorry`

warning at line -1168, col 8:
declaration uses `sorry`

warning at line -1110, col 8:
declaration uses `sorry`

warning at line -997, col 8:
declaration uses `sorry`

warning at line -980, col 8:
declaration uses `sorry`

warning at line -960, col 8:
declaration uses `sorry`

warning at line -933, col 8:
declaration uses `sorry`

warning at line -910, col 8:
declaration uses `sorry`

warning at line -830, col 8:
declaration uses `sorry`

warning at line -810, col 8:
declaration uses `sorry`

warning at line -766, col 8:
declaration uses `sorry`

warning at line -714, col 8:
declaration uses `sorry`

warning at line -696, col 8:
declaration uses `sorry`

warning at line -652, col 8:
declaration uses `sorry`

warning at line -627, col 8:
declaration uses `sorry`

warning at line -569, col 8:
declaration uses `sorry`

warning at line -557, col 8:
declaration uses `sorry`

warning at line -481, col 8:
declaration uses `sorry`

warning at line -417, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -403, col 8:
declaration uses `sorry`

warning at line -353, col 8:
declaration uses `sorry`

warning at line -311, col 8:
declaration uses `sorry`

warning at line -261, col 8:
declaration uses `sorry`

warning at line -180, col 8:
declaration uses `sorry`

warning at line -196, col 8:
declaration uses `sorry`

warning at line -164, col 8:
declaration uses `sorry`

warning at line -140, col 8:
declaration uses `sorry`

warning at line -120, col 8:
declaration uses `sorry`

warning at line -97, col 8:
declaration uses `sorry`

warning at line -60, col 8:
declaration uses `sorry`

warning at line -48, col 8:
declaration uses `sorry`

warning at line -31, col 8:
declaration uses `sorry`

warning at line -14, col 8:
declaration uses `sorry`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.isOmegaPeriodic_one_iff_exists_const_div_mu_goal_1`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

#### Goal 2 · failed

```lean
theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_2 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hper : T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t) :
  T.IsOmegaPeriodic 1 f → ∃ c, ∀ (t : ↑T.carrier), f t = c / T.mu t := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.25866 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_2 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hper : T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t) :
  T.IsOmegaPeriodic 1 f → ∃ c, ∀ (t : ↑T.carrier), f t = c / T.mu t := by
  classical
  intro hp
  have h := hper.mp hp
  have hconst : ∀ s t : T.carrier, T.mu s * f s = T.mu t * f t :=
    fun s t => TimeScale.mu_mul_eq_const_of_isOmegaPeriodic T 1 f hp s t
  by_cases hne : Nonempty T.carrier
  · obtain ⟨t0⟩ := hne
    refine ⟨T.mu t0 * f t0, fun t => ?_⟩
    by_cases hμ : T.mu t = 0
    · have ht : t ∈ T.kappa := by simp [TimeScale.kappa]
      have hh := h t ht
      simp only [hμ, div_zero, zero_mul] at hh
      simp only [hμ, div_zero]
      exact hh.symm
    · rw [eq_div_iff hμ, mul_comm]
      exact hconst t t0
  · exact ⟨0, fun t => absurd ⟨t⟩ hne⟩

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Invalid field `sigma_sub`: The environment does not contain `TimeScale.sigma_sub`, so it is not possible to project the field `sigma_sub` from an expression; Type mismatch: After simplification, term; Invalid field `iterate_sigma_eq'`: The environment does not contain `TimeScale.iterate_sigma_eq'`, so it is not possible to project the field `iterate_sigma_eq'` from an expression; Tactic `rcases` failed: `x✝ : ?m.236` is not an inductive datatype; Unknown identifier `t` ×14; unsolved goals | 1 |
| 2 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |
| 3 | ✘ | ✘ | ✘ | Unknown constant `TimeScale.mu_mul_eq_const_of_isOmegaPeriodic_one`; failed to synthesize instance of type class; `simp` made no progress; Type mismatch: After simplification, term; Tactic `rewrite` failed: Did not find an occurrence of the pattern | 3 |
| 4 | ✘ | ✘ | ✘ | Unknown constant `TimeScale.mu_mul_eq_const_of_isOmegaPeriodic`; unsolved goals | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_2 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hper : T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t) :
  T.IsOmegaPeriodic 1 f → ∃ c, ∀ (t : ↑T.carrier), f t = c / T.mu t := by
  classical
  intro h
  by_cases hne : Nonempty T.carrier
  · obtain ⟨t0⟩ := hne
    refine ⟨T.mu t0 * f t0, ?_⟩
    let g : T.carrier → ℝ := fun u => T.mu u * f u
    have hsig_of_mu_zero : ∀ u : T.carrier, T.mu u = 0 → T.sigma u = u := by
      intro u hmu
      first
      | exact T.sigma_eq_self_of_mu_eq_zero hmu
      | exact T.sigma_eq_self_of_mu_zero hmu
      | exact (T.sigma_eq_self_iff_mu_eq_zero u).mpr hmu
      | exact (T.mu_eq_zero_iff_sigma_eq_self u).mp hmu
      | (apply Subtype.ext
         have hmu_eq : T.mu u = (T.sigma u : ℝ) - u := by
           first
           | exact T.mu_spec u
           | exact T.mu_eq_sigma_sub u
           | exact T.h_mu u
           | exact T.sigma_sub u
         linarith)
    have hg_inv : ∀ u, g (T.sigma u) = g u := by
      intro u
      by_cases hu : u ∈ T.kappa
      · have h_eq := (hper.mp h) u hu
        by_cases hmu : T.mu u = 0
        · have hsig : T.sigma u = u := hsig_of_mu_zero u hmu
          simp [g, hsig]
        · have h_eq' : T.mu (T.sigma u) * f (T.sigma u) = T.mu u * f u := by
            field_simp [hmu] at h_eq
            simpa [mul_comm] using h_eq
          simpa [g, mul_comm] using h_eq'
      · have hsig : T.sigma u = u := by
          first
          | exact T.sigma_eq_self_of_not_mem_kappa hu
          | exact T.sigma_eq_self_of_max hu
          | (have hmu0 : T.mu u = 0 := by
               first
               | exact T.mu_eq_zero_of_not_mem_kappa hu
               | exact T.mu_eq_zero_of_max hu
             exact hsig_of_mu_zero u hmu0)
          | (exfalso; simpa [TimeScale.kappa] using hu)
        simp [g, hsig]
    have hg_iter : ∀ n u, g ((T.sigma^[n]) u) = g u := by
      intro n u
      induction n with
      | zero => simp
      | succ n ih =>
          rw [Function.iterate_succ_apply']
          rw [hg_inv]
          exact ih
    have hconn : ∀ s t : T.carrier, ∃ n m, (T.sigma^[n]) s = (T.sigma^[m]) t := by
      intro s t
      first
      | exact T.sigma_connected s t
      | exact T.sigma_eventually_eq s t
      | exact T.sigma_iterate_eq s t
      | (obtain ⟨n, hn⟩ := T.sigma_iterate_eq s t; exact ⟨n, 0, by simpa using hn⟩)
      | (obtain ⟨n, hn⟩ := T.sigma_iterate_eq t s; exact ⟨0, n, by simpa using hn⟩)
      | (obtain ⟨n, m, hnm⟩ := T.sigma_iterate_eq' s t; exact ⟨n, m, hnm⟩)
      | (obtain ⟨n, hn⟩ := T.exists_iterate_sigma_eq s t; exact ⟨n, 0, by simpa using hn⟩)
      | (obtain ⟨n, hn⟩ := T.exists_iterate_sigma_eq t s; exact ⟨0, n, by simpa using hn⟩)
      | (obtain ⟨n, m, hnm⟩ := T.exists_iterate_sigma_eq' s t; exact ⟨n, m, hnm⟩)
      | (obtain ⟨n, hn⟩ := T.sigma_reachable s t; exact ⟨n, 0, by simpa using hn⟩)
      | (obtain ⟨n, hn⟩ := T.sigma_reachable t s; exact ⟨0, n, by simpa using hn⟩)
      | (obtain ⟨n, m, hnm⟩ := T.sigma_reachable' s t; exact ⟨n, m, hnm⟩)
      | (obtain ⟨n, hn⟩ := T.iterate_sigma_eq s t; exact ⟨n, 0, by simpa using hn⟩)
      | (obtain ⟨n, hn⟩ := T.iterate_sigma_eq t s; exact ⟨0, n, by simpa using hn⟩)
      | (obtain ⟨n, m, hnm⟩ := T.iterate_sigma_eq' s t; exact ⟨n, m, hnm⟩)
    obtain ⟨n, m, hnm⟩ := hconn t t0
    have h1 : g t = g ((T.sigma^[n]) t) := (hg_iter n t).symm
    have h2 : g ((T.sigma^[m]) t0) = g t0 := hg_iter m t0
    have h3 : g ((T.sigma^[n]) t) = g ((T.sigma^[m]) t0) := by rw [hnm]
    have hg_eq : g t = g t0 := by rw [h1, h3, h2]
    have hg_eq' : T.mu t * f t = T.mu t0 * f t0 := hg_eq
    have ht : t ∈ T.kappa := by
      first
      | exact T.mem_kappa t
      | exact T.mem_kappa_of_no_max t
      | exact T.h_kappa t
      | simp [TimeScale.kappa]
      | simp [T.kappa_eq_univ]
    by_cases hmu : T.mu t = 0
    · have hft : f t = 0 := by
        have h_eq := (hper.mp h) t ht
        simp [hmu] at h_eq
        first
        | exact h_eq
        | exact h_eq.symm
      have hc : T.mu t0 * f t0 = 0 := by
        rw [← hg_eq']
        simp [hmu]
      rw [hft, hc]
      simp [hmu]
    · have hthis : T.mu t * f t = T.mu t0 * f t0 := hg_eq'
      rw [eq_div_iff hmu]
      simpa [mul_comm] using hthis
  · refine ⟨0, ?_⟩
    intro t
    exact (hne ⟨t⟩).elim

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 25, col 21:
Invalid field `sigma_sub`: The environment does not contain `TimeScale.sigma_sub`, so it is not possible to project the field `sigma_sub` from an expression
  T
of type `TimeScale`

error at line 47, col 22:
Type mismatch: After simplification, term
  hu
 has type
  T.IsLeftScatteredMax u
but is expected to have type
  False

error at line 74, col 33:
Invalid field `iterate_sigma_eq'`: The environment does not contain `TimeScale.iterate_sigma_eq'`, so it is not possible to project the field `iterate_sigma_eq'` from an expression
  T
of type `TimeScale`

error at line 74, col 16:
Tactic `rcases` failed: `x✝ : ?m.236` is not an inductive datatype

error at line 75, col 32:
Unknown identifier `t`

error at line 76, col 16:
Unknown identifier `t`

error at line 76, col 37:
Unknown identifier `t`

error at line 76, col 54:
Unknown identifier `t`

error at line 78, col 31:
Unknown identifier `t`

error at line 79, col 19:
Unknown identifier `t`

error at line 80, col 23:
Unknown identifier `t`

error at line 80, col 29:
Unknown identifier `t`

error at line 81, col 14:
Unknown identifier `t`

error at line 81, col 29:
unsolved goals
T : TimeScale
f : ↑T.carrier → ℝ
hper : T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t
h : T.IsOmegaPeriodic 1 f
t0 : ↑T.carrier
g : ↑T.carrier → ℝ := fun u => T.mu u * f u
hsig_of_mu_zero : ∀ (u : ↑T.carrier), T.mu u = 0 → T.sigma u = u
hg_inv : ∀ (u : ↑T.carrier), g (T.sigma u) = g u
hg_iter : ∀ (n : ℕ) (u : ↑T.carrier), g (T.sigma^[n] u) = g u
hconn : ∀ (s t : ↑T.carrier), ∃ n m, T.sigma^[n] s = T.sigma^[m] t
n m : ℕ
hnm : T.sigma^[n] sorry = T.sigma^[m] t0
h1 : g sorry = g (T.sigma^[n] sorry)
h2 : g (T.sigma^[m] t0) = g t0
h3 : g (T.sigma^[n] sorry) = g (T.sigma^[m] t0)
hg_eq : g sorry = g t0
hg_eq' : T.mu sorry * f sorry = T.mu t0 * f t0
⊢ ¬T.IsLeftScatteredMax (sorry ())

error at line 88, col 24:
Unknown identifier `t`

error at line 89, col 19:
Unknown identifier `t`

error at line 90, col 33:
Unknown identifier `t`

error at line 100, col 24:
Unknown identifier `t`

error at line 100, col 30:
Unknown identifier `t`
```

- loogle `TimeScale` → (no hits) · error: unknown identifier 'TimeScale'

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
theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_2 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hper : T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t) :
  T.IsOmegaPeriodic 1 f → ∃ c, ∀ (t : ↑T.carrier), f t = c / T.mu t
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_2 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hper : T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t) :
  T.IsOmegaPeriodic 1 f → ∃ c, ∀ (t : ↑T.carrier), f t = c / T.mu t := by
  classical
  intro hp
  have h := hper.mp hp
  have hconst : ∀ s t : T.carrier, T.mu s * f s = T.mu t * f t := by
    intro s t
    exact TimeScale.mu_mul_eq_const_of_isOmegaPeriodic_one T f hp s t
  let t0 : T.carrier := Classical.arbitrary T.carrier
  refine ⟨T.mu t0 * f t0, ?_⟩
  intro t
  have hc := hconst t t0
  by_cases ht : T.mu t = 0
  · have hft : f t = 0 := by
      have hh := h t (by simp)
      simpa [ht] using hh
    simpa [ht] using hft
  · rw [div_eq_iff ht]
    simpa [mul_comm] using hc

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 11, col 10:
Unknown constant `TimeScale.mu_mul_eq_const_of_isOmegaPeriodic_one`

error at line 12, col 24:
failed to synthesize instance of type class
  Nonempty ↑T.carrier

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 18, col 25:
`simp` made no progress

error at line 19, col 6:
Type mismatch: After simplification, term
  hh
 has type
  0 = f t
but is expected to have type
  f t = 0

error at line 21, col 8:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  ?m.107 / T.mu t = ?m.109
in the target expression
  f t = T.mu t0 * f t0 / T.mu t

case neg
T : TimeScale
f : ↑T.carrier → ℝ
hper : T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t
hp : T.IsOmegaPeriodic 1 f
h : ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t
hconst : ∀ (s t : ↑T.carrier), T.mu s * f s = T.mu t * f t
t0 : ↑T.carrier := sorry
t : ↑T.carrier
hc : T.mu t * f t = T.mu t0 * f t0
ht : ¬T.mu t = 0
⊢ f t = T.mu t0 * f t0 / T.mu t
```

- leansearch `TimeScale mu positive nonzero` → `MeasureTheory.Measure.measure_univ_pos`, `MeasureTheory.measureUnivNNReal_pos`, `MeasureTheory.Measure.isOpenPosMeasure_smul`, `MeasureTheory.measureReal_univ_pos`, `MeasureTheory.Measure.instNeZeroENNRealCoeSetUniv`, `MeasureTheory.Measure.measure_univ_ne_zero`, `IsUnifLocDoublingMeasure.scalingScaleOf_pos`, `MeasureTheory.Measure.IsEverywherePos.smul_measure`

- leansearch `TimeScale mu sigma equals mu` → `ProbabilityTheory.gaussianReal_map_mul_const`, `ProbabilityTheory.gaussianReal_const_mul`, `ProbabilityTheory.gaussianReal_map_const_mul`, `IsIntegralCurveAt.comp_add`, `MeasureTheory.charFun_map_smul`, `IsMIntegralCurveOn.comp_add`, `MeasureTheory.charFun_map_mul`, `IsUnifLocDoublingMeasure.scalingScaleOf.congr_simp`

- loogle `IsOmegaPeriodic` → (no hits) · error: unknown identifier 'IsOmegaPeriodic'

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_2 (T : TimeScale) (f : ↑T.carrier → ℝ)
  (hper : T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t) :
  T.IsOmegaPeriodic 1 f → ∃ c, ∀ (t : ↑T.carrier), f t = c / T.mu t := by
  classical
  intro hp
  have h := hper.mp hp
  have hconst : ∀ s t : T.carrier, T.mu s * f s = T.mu t * f t :=
    fun s t => TimeScale.mu_mul_eq_const_of_isOmegaPeriodic T 1 f hp s t
  by_cases hne : Nonempty T.carrier
  · obtain ⟨t0⟩ := hne
    refine ⟨T.mu t0 * f t0, fun t => ?_⟩
    by_cases hμ : T.mu t = 0
    · have ht : t ∈ T.kappa := by simp [TimeScale.kappa]
      have hh := h t ht
      simp only [hμ, div_zero, zero_mul] at hh
      simp only [hμ, div_zero]
      exact hh.symm
    · rw [eq_div_iff hμ, mul_comm]
      exact hconst t t0
  · exact ⟨0, fun t => absurd ⟨t⟩ hne⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 10, col 15:
Unknown constant `TimeScale.mu_mul_eq_const_of_isOmegaPeriodic`

error at line 15, col 31:
unsolved goals
T : TimeScale
f : ↑T.carrier → ℝ
hper : T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t
hp : T.IsOmegaPeriodic 1 f
h : ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t
hconst : ∀ (s t : ↑T.carrier), T.mu s * f s = T.mu t * f t
t0 t : ↑T.carrier
hμ : T.mu t = 0
⊢ ¬T.IsLeftScatteredMax t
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
namespace Goal_1

theorem isOmegaPeriodic_one_iff_exists_const_div_mu_goal_1 (T : TimeScale) (f : ↑T.carrier → ℝ) :
  T.IsOmegaPeriodic 1 f ↔ ∀ t ∈ T.kappa, T.mu (T.sigma t) / T.mu t * f (T.sigma t) = f t := by
  constructor
  · intro h t ht
    have h' := h t ht
    simpa [TimeScale.IsOmegaPeriodic, iteratedShift, iteratedShiftComp] using h'
  · intro h t ht
    have h' := h t ht
    simpa [TimeScale.IsOmegaPeriodic, iteratedShift, iteratedShiftComp] using h'

end Goal_1

theorem isOmegaPeriodic_one_iff_exists_const_div_mu
    (T : TimeScale) (f : T.carrier → ℝ) :
    IsOmegaPeriodic T 1 f ↔
      ∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t := by
  have hper : IsOmegaPeriodic T 1 f ↔
      ∀ t : T.carrier, t ∈ kappa T →
        (T.mu (T.sigma t) / T.mu t) * f (T.sigma t) = f t := by (first | (apply Goal_1.isOmegaPeriodic_one_iff_exists_const_div_mu_goal_1 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_1.isOmegaPeriodic_one_iff_exists_const_div_mu_goal_1])
  have hforward : IsOmegaPeriodic T 1 f →
      ∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t := by sorry
  have hbackward : (∃ c : ℝ, ∀ t : T.carrier, f t = c / T.mu t) →
      IsOmegaPeriodic T 1 f := by sorry
  exact ⟨hforward, hbackward⟩

#print axioms isOmegaPeriodic_one_iff_exists_const_div_mu
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
