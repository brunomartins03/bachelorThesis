# unb-AryelKathleenDeAraujoSilva_thm_2_3_5

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 6 |
| PDF page / label / title | 64 / 2.3.5 / See [8, Theorem 5.6] |
| section | 2.3 Examples |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | Full Success / Full Success |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | no |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 1.0 |

## Informal statement

```latex
Assume $p, q \in \mathcal{P}$ and $\alpha, \beta \in \mathbb{R}$. Then

$$
\alpha p+\beta q \in \mathcal{P} \text { and } \mu p q \in \mathcal{P} .
$$

Moreover, if $\alpha+\mu(t) q(t) \neq 0$ for all $t \in \mathbb{T}$, then

$$
\frac{p}{\alpha+\mu p} \in \mathcal{P} .
$$
```

## Informal proof

```latex
Suppose $p, q \in \mathcal{P}_{\omega}$, and $\alpha, \beta \in \mathbb{R}$, then

$$
[\mu(\alpha p+\beta q)]^{\nu}=\mu^{\nu}(\alpha p+\beta q)^{\nu}=\alpha \mu^{\nu} p^{\nu}+\beta \mu^{\nu} q^{\nu}=\alpha \mu p+\beta \mu q=\mu(\alpha p+\beta q)
$$

and

$$
[\mu(\mu p q)]^{\nu}=\mu^{\nu}(\mu p q)^{\nu}=(\mu p)^{\nu}(\mu q)^{\nu}=(\mu p)(\mu q)=\mu(\mu p q),
$$

that is, $\mu(\alpha p+\beta q) \in \mathcal{P}_{\omega}$ and $\mu(\mu p q) \in \mathcal{P}_{\omega}$, by Remark 2.2.2. If $\alpha+\mu(t) q(t) \neq 0$ for all $t \in \mathbb{T}$, we get

$$
\left[\mu \frac{p}{\alpha+\mu q}\right]^{\nu}=\mu^{\nu}\left(\frac{p}{\alpha+\mu q}\right)^{\nu}=\mu^{\nu} \frac{p^{\nu}}{\alpha+(\mu q)^{\nu}}=\frac{(\mu p)^{\nu}}{\alpha+(\mu q)^{\nu}}=\frac{\mu p}{\alpha+\mu q}=\mu \frac{p}{\alpha+\mu q},
$$

implying that $\frac{p}{\alpha+\mu q} \in \mathcal{P}$.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes an isolated time scale.
$\mu(t)=\sigma(t)-t$ is the graininess function.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_2](unb-AryelKathleenDeAraujoSilva_def_2_1_2.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement concerns time-scale calculus and a class P of functions with graininess μ, which is not present in Mathlib, and the listed Lp/convex-cone declarations are unrelated.

LeanSearch top hits: `ConvexCone.instAddMemClass`, `lp.mem_lp_const_smul`, `MeasureTheory.MemLp.const_smul'`, `MeasureTheory.MemLp.const_mul`, `Memℓp.const_smul`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00597 |

### Final Lean code

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 5.6]): if `p, q` are `ω`-periodic and `α, β ∈ ℝ`,
then `α p + β q` and `μ p q` are `ω`-periodic. Moreover, if
`α + μ(t) q(t) ≠ 0` for all `t`, then `p / (α + μ p)` is `ω`-periodic. -/
theorem omegaPeriodicFunctions_linear_combination_product_and_division
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈
        omegaPeriodicFunctions T ω ∧
      (fun t : T.carrier => T.mu t * p t * q t) ∈
        omegaPeriodicFunctions T ω ∧
      ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
        (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
          omegaPeriodicFunctions T ω) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical reading

Let $\mathbb{T}$ be a time scale (the carrier of `T`), let $\mu:\mathbb{T}\to\mathbb{R}$ be its graininess function (`T.mu`), and let $\omega\in\mathbb{N}$. Write $\mathcal{P}_\omega(\mathbb{T})$ for `omegaPeriodicFunctions T ω`, the set of real-valued functions on $\mathbb{T}$ that are $\omega$-periodic in the sense defined in the library. I have not seen that definition, so I am not stating its exact form.

**Statement.** Let $p, q : \mathbb{T}\to\mathbb{R}$ with $p \in \mathcal{P}_\omega(\mathbb{T})$ and $q \in \mathcal{P}_\omega(\mathbb{T})$, and let $\alpha, \beta \in \mathbb{R}$. Then:

1. The function $t \mapsto \alpha\,p(t) + \beta\,q(t)$ belongs to $\mathcal{P}_\omega(\mathbb{T})$.
2. The function $t \mapsto \mu(t)\,p(t)\,q(t)$ belongs to $\mathcal{P}_\omega(\mathbb{T})$.
3. If $\alpha + \mu(t)\,q(t) \neq 0$ for every $t \in \mathbb{T}$, then the function $t \mapsto \dfrac{p(t)}{\alpha + \mu(t)\,p(t)}$ belongs to $\mathcal{P}_\omega(\mathbb{T})$.

The three conclusions are stated as a conjunction, and the hypothesis in (3) is an implication whose antecedent is the universally quantified condition on $\alpha + \mu q$.

## Remark on part (3)

The hypothesis in (3) constrains the denominator $\alpha + \mu(t)\,q(t)$, but the function being claimed periodic has denominator $\alpha + \mu(t)\,p(t)$. These are different expressions, so the hypothesis does not obviously guarantee that the denominator in the conclusion is nonzero. In Lean, division by zero yields $0$, so the statement is still well-formed, but mathematically the claim may not match the intended result. The docstring uses the same wording, so this may be a typo in the source. It is worth checking against the reference (Bohner–Peterson, Theorem 5.6), where the condition is normally imposed on the denominator actually being divided by.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

The two statements have the same structure: closure under linear combinations, closure under $\mu pq$, and closure under $p/(\alpha+\mu p)$ under a nonvanishing hypothesis. The denominator mismatch the remark flags is also in Statement A, since its hypothesis is on $\alpha+\mu q$ while the conclusion divides by $\alpha+\mu p$. So it does not separate the two. The one real difference is that Statement A leaves $\mathcal{P}$ undefined, while Statement B fixes it as $\omega$-periodic functions. I read $\mathcal{P}$ in A as that same periodic class, following the Bohner–Peterson context, which is an interpretation rather than something A states.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 5.6]): if `p, q` are `ω`-periodic and `α, β ∈ ℝ`,
then `α p + β q` and `μ p q` are `ω`-periodic. Moreover, if
`α + μ(t) q(t) ≠ 0` for all `t`, then `p / (α + μ p)` is `ω`-periodic. -/
theorem omegaPeriodicFunctions_linear_combination_product_and_division
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈
        omegaPeriodicFunctions T ω ∧
      (fun t : T.carrier => T.mu t * p t * q t) ∈
        omegaPeriodicFunctions T ω ∧
      ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
        (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
          omegaPeriodicFunctions T ω) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1610, col 8:
declaration uses `sorry`

warning at line -1525, col 8:
declaration uses `sorry`

warning at line -1502, col 8:
declaration uses `sorry`

warning at line -1479, col 8:
declaration uses `sorry`

warning at line -1350, col 8:
declaration uses `sorry`

warning at line -1311, col 8:
declaration uses `sorry`

warning at line -1295, col 8:
declaration uses `sorry`

warning at line -1267, col 8:
declaration uses `sorry`

warning at line -1218, col 8:
declaration uses `sorry`

warning at line -1208, col 8:
declaration uses `sorry`

warning at line -1194, col 8:
declaration uses `sorry`

warning at line -1180, col 8:
declaration uses `sorry`

warning at line -1122, col 8:
declaration uses `sorry`

warning at line -1009, col 8:
declaration uses `sorry`

warning at line -992, col 8:
declaration uses `sorry`

warning at line -972, col 8:
declaration uses `sorry`

warning at line -945, col 8:
declaration uses `sorry`

warning at line -922, col 8:
declaration uses `sorry`

warning at line -842, col 8:
declaration uses `sorry`

warning at line -822, col 8:
declaration uses `sorry`

warning at line -778, col 8:
declaration uses `sorry`

warning at line -726, col 8:
declaration uses `sorry`

warning at line -708, col 8:
declaration uses `sorry`

warning at line -664, col 8:
declaration uses `sorry`

warning at line -639, col 8:
declaration uses `sorry`

warning at line -581, col 8:
declaration uses `sorry`

warning at line -569, col 8:
declaration uses `sorry`

warning at line -493, col 8:
declaration uses `sorry`

warning at line -429, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -415, col 8:
declaration uses `sorry`

warning at line -365, col 8:
declaration uses `sorry`

warning at line -323, col 8:
declaration uses `sorry`

warning at line -273, col 8:
declaration uses `sorry`

warning at line -208, col 8:
declaration uses `sorry`

warning at line -192, col 8:
declaration uses `sorry`

warning at line -176, col 8:
declaration uses `sorry`

warning at line -152, col 8:
declaration uses `sorry`

warning at line -132, col 8:
declaration uses `sorry`

warning at line -109, col 8:
declaration uses `sorry`

warning at line -72, col 8:
declaration uses `sorry`

warning at line -60, col 8:
declaration uses `sorry`

warning at line -43, col 8:
declaration uses `sorry`

warning at line -26, col 8:
declaration uses `sorry`

warning at line -7, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Full Success** |
| outcome, with the finish pass | **Full Success** |
| outcome as logged by the run (before reassembly) | proved |
| goals extracted / solved | 3 / 3 |
| goals not extracted | 0 |
| goals skipped (budget) | 0 |
| cost (skeleton + goals) | $0.09447 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01196 |

```lean
theorem omegaPeriodicFunctions_linear_combination_product_and_division
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈
        omegaPeriodicFunctions T ω ∧
      (fun t : T.carrier => T.mu t * p t * q t) ∈
        omegaPeriodicFunctions T ω ∧
      ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
        (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
          omegaPeriodicFunctions T ω) := by
  have hlin : (fun t : T.carrier => α * p t + β * q t) ∈
      omegaPeriodicFunctions T ω := by
    sorry
  have hprod : (fun t : T.carrier => T.mu t * p t * q t) ∈
      omegaPeriodicFunctions T ω := by
    sorry
  have hdiv : ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
      (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
        omegaPeriodicFunctions T ω) := by
    sorry
  exact ⟨hlin, hprod, hdiv⟩
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem omegaPeriodicFunctions_linear_combination_product_and_division
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈
        omegaPeriodicFunctions T ω ∧
      (fun t : T.carrier => T.mu t * p t * q t) ∈
        omegaPeriodicFunctions T ω ∧
      ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
        (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
          omegaPeriodicFunctions T ω) := by
  have hlin : (fun t : T.carrier => α * p t + β * q t) ∈
      omegaPeriodicFunctions T ω := by
    sorry
  have hprod : (fun t : T.carrier => T.mu t * p t * q t) ∈
      omegaPeriodicFunctions T ω := by
    sorry
  have hdiv : ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
      (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
        omegaPeriodicFunctions T ω) := by
    sorry
  exact ⟨hlin, hprod, hdiv⟩
```

Compiler feedback sent back to the model:

```
warning at line -1612, col 8:
declaration uses `sorry`

warning at line -1527, col 8:
declaration uses `sorry`

warning at line -1504, col 8:
declaration uses `sorry`

warning at line -1481, col 8:
declaration uses `sorry`

warning at line -1352, col 8:
declaration uses `sorry`

warning at line -1313, col 8:
declaration uses `sorry`

warning at line -1297, col 8:
declaration uses `sorry`

warning at line -1269, col 8:
declaration uses `sorry`

warning at line -1220, col 8:
declaration uses `sorry`

warning at line -1210, col 8:
declaration uses `sorry`

warning at line -1196, col 8:
declaration uses `sorry`

warning at line -1182, col 8:
declaration uses `sorry`

warning at line -1124, col 8:
declaration uses `sorry`

warning at line -1011, col 8:
declaration uses `sorry`

warning at line -994, col 8:
declaration uses `sorry`

warning at line -974, col 8:
declaration uses `sorry`

warning at line -947, col 8:
declaration uses `sorry`

warning at line -924, col 8:
declaration uses `sorry`

warning at line -844, col 8:
declaration uses `sorry`

warning at line -824, col 8:
declaration uses `sorry`

warning at line -780, col 8:
declaration uses `sorry`

warning at line -728, col 8:
declaration uses `sorry`

warning at line -710, col 8:
declaration uses `sorry`

warning at line -666, col 8:
declaration uses `sorry`

warning at line -641, col 8:
declaration uses `sorry`

warning at line -583, col 8:
declaration uses `sorry`

warning at line -571, col 8:
declaration uses `sorry`

warning at line -495, col 8:
declaration uses `sorry`

warning at line -431, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -417, col 8:
declaration uses `sorry`

warning at line -367, col 8:
declaration uses `sorry`

warning at line -325, col 8:
declaration uses `sorry`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -210, col 8:
declaration uses `sorry`

warning at line -194, col 8:
declaration uses `sorry`

warning at line -178, col 8:
declaration uses `sorry`

warning at line -154, col 8:
declaration uses `sorry`

warning at line -134, col 8:
declaration uses `sorry`

warning at line -111, col 8:
declaration uses `sorry`

warning at line -74, col 8:
declaration uses `sorry`

warning at line -62, col 8:
declaration uses `sorry`

warning at line -45, col 8:
declaration uses `sorry`

warning at line -28, col 8:
declaration uses `sorry`

warning at line -9, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · success

```lean
theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_1 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω) :
  (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00907 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_1 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω) :
  (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω := by
  change IsOmegaPeriodic T ω (fun t => α * p t + β * q t)
  intro t ht
  have hp' := hp t ht
  have hq' := hq t ht
  simp only [iteratedShiftComp_apply] at hp' hq'
  simp only [iteratedShiftComp_apply]
  calc
    (T.mu (iteratedShift T ω t) / T.mu t) *
        (α * p (iteratedShift T ω t) + β * q (iteratedShift T ω t))
        = α * ((T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t)) +
          β * ((T.mu (iteratedShift T ω t) / T.mu t) * q (iteratedShift T ω t)) := by ring
    _ = α * p t + β * q t := by rw [hp', hq']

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

theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_1 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω) :
  (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω := by
  change IsOmegaPeriodic T ω (fun t => α * p t + β * q t)
  intro t ht
  have hp' := hp t ht
  have hq' := hq t ht
  simp only [iteratedShiftComp_apply] at hp' hq'
  simp only [iteratedShiftComp_apply]
  calc
    (T.mu (iteratedShift T ω t) / T.mu t) *
        (α * p (iteratedShift T ω t) + β * q (iteratedShift T ω t))
        = α * ((T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t)) +
          β * ((T.mu (iteratedShift T ω t) / T.mu t) * q (iteratedShift T ω t)) := by ring
    _ = α * p t + β * q t := by rw [hp', hq']

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1612, col 8:
declaration uses `sorry`

warning at line -1527, col 8:
declaration uses `sorry`

warning at line -1504, col 8:
declaration uses `sorry`

warning at line -1481, col 8:
declaration uses `sorry`

warning at line -1352, col 8:
declaration uses `sorry`

warning at line -1313, col 8:
declaration uses `sorry`

warning at line -1297, col 8:
declaration uses `sorry`

warning at line -1269, col 8:
declaration uses `sorry`

warning at line -1220, col 8:
declaration uses `sorry`

warning at line -1210, col 8:
declaration uses `sorry`

warning at line -1196, col 8:
declaration uses `sorry`

warning at line -1182, col 8:
declaration uses `sorry`

warning at line -1124, col 8:
declaration uses `sorry`

warning at line -1011, col 8:
declaration uses `sorry`

warning at line -994, col 8:
declaration uses `sorry`

warning at line -974, col 8:
declaration uses `sorry`

warning at line -947, col 8:
declaration uses `sorry`

warning at line -924, col 8:
declaration uses `sorry`

warning at line -844, col 8:
declaration uses `sorry`

warning at line -824, col 8:
declaration uses `sorry`

warning at line -780, col 8:
declaration uses `sorry`

warning at line -728, col 8:
declaration uses `sorry`

warning at line -710, col 8:
declaration uses `sorry`

warning at line -666, col 8:
declaration uses `sorry`

warning at line -641, col 8:
declaration uses `sorry`

warning at line -583, col 8:
declaration uses `sorry`

warning at line -571, col 8:
declaration uses `sorry`

warning at line -495, col 8:
declaration uses `sorry`

warning at line -431, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -417, col 8:
declaration uses `sorry`

warning at line -367, col 8:
declaration uses `sorry`

warning at line -325, col 8:
declaration uses `sorry`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -210, col 8:
declaration uses `sorry`

warning at line -194, col 8:
declaration uses `sorry`

warning at line -178, col 8:
declaration uses `sorry`

warning at line -154, col 8:
declaration uses `sorry`

warning at line -134, col 8:
declaration uses `sorry`

warning at line -111, col 8:
declaration uses `sorry`

warning at line -74, col 8:
declaration uses `sorry`

warning at line -62, col 8:
declaration uses `sorry`

warning at line -45, col 8:
declaration uses `sorry`

warning at line -28, col 8:
declaration uses `sorry`

warning at line -9, col 8:
declaration uses `sorry`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.omegaPeriodicFunctions_linear_combination_product_and_division_goal_1`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

#### Goal 2 · success

```lean
theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_2 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω) :
  (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.02839 |

<details>
<summary>final code</summary>

```lean
theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_2 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω) :
  (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω := by
  intro t ht
  simp only [TimeScale.omegaPeriodicFunctions, TimeScale.IsOmegaPeriodic,
    TimeScale.iteratedShiftComp] at hp hq ⊢
  by_cases hmut : T.mu t = 0
  · have hp0 : p t = 0 := by
      have := hp t ht
      rw [hmut] at this
      simpa using this.symm
    have hq0 : q t = 0 := by
      have := hq t ht
      rw [hmut] at this
      simpa using this.symm
    rw [hp0, hq0]
    simp [hmut]
  · have hp_eq :
        T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t) =
          T.mu t * p t := by
      have := hp t ht
      field_simp [hmut] at this
      ring_nf at this ⊢
      exact this
    have hq_eq :
        T.mu (TimeScale.iteratedShift T ω t) * q (TimeScale.iteratedShift T ω t) =
          T.mu t * q t := by
      have := hq t ht
      field_simp [hmut] at this
      ring_nf at this ⊢
      exact this
    calc
      T.mu (TimeScale.iteratedShift T ω t) / T.mu t *
          (T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t) *
            q (TimeScale.iteratedShift T ω t))
          = (T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t)) *
              (T.mu (TimeScale.iteratedShift T ω t) * q (TimeScale.iteratedShift T ω t)) /
                T.mu t := by ring
      _ = (T.mu t * p t) * (T.mu t * q t) / T.mu t := by rw [hp_eq, hq_eq]
      _ = T.mu t * p t * q t := by
          field_simp [hmut]
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | No goals to be solved | 0 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_2 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω) :
  (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω := by
  intro t ht
  simp only [TimeScale.omegaPeriodicFunctions, TimeScale.IsOmegaPeriodic,
    TimeScale.iteratedShiftComp] at hp hq ⊢
  by_cases hmut : T.mu t = 0
  · have hp0 : p t = 0 := by
      have := hp t ht
      rw [hmut] at this
      simpa using this.symm
    have hq0 : q t = 0 := by
      have := hq t ht
      rw [hmut] at this
      simpa using this.symm
    rw [hp0, hq0]
    simp [hmut]
  · have hp_eq :
        T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t) =
          T.mu t * p t := by
      have := hp t ht
      field_simp [hmut] at this
      ring_nf at this ⊢
      exact this
    have hq_eq :
        T.mu (TimeScale.iteratedShift T ω t) * q (TimeScale.iteratedShift T ω t) =
          T.mu t * q t := by
      have := hq t ht
      field_simp [hmut] at this
      ring_nf at this ⊢
      exact this
    calc
      T.mu (TimeScale.iteratedShift T ω t) / T.mu t *
          (T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t) *
            q (TimeScale.iteratedShift T ω t))
          = (T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t)) *
              (T.mu (TimeScale.iteratedShift T ω t) * q (TimeScale.iteratedShift T ω t)) /
                T.mu t := by ring
      _ = (T.mu t * p t) * (T.mu t * q t) / T.mu t := by rw [hp_eq, hq_eq]
      _ = T.mu t * p t * q t := by
          field_simp [hmut]
          ring
```

Compiler feedback sent back to the model:

```
error at line 43, col 10:
No goals to be solved
```

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_2 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω) :
  (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω := by
  intro t ht
  simp only [TimeScale.omegaPeriodicFunctions, TimeScale.IsOmegaPeriodic,
    TimeScale.iteratedShiftComp] at hp hq ⊢
  by_cases hmut : T.mu t = 0
  · have hp0 : p t = 0 := by
      have := hp t ht
      rw [hmut] at this
      simpa using this.symm
    have hq0 : q t = 0 := by
      have := hq t ht
      rw [hmut] at this
      simpa using this.symm
    rw [hp0, hq0]
    simp [hmut]
  · have hp_eq :
        T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t) =
          T.mu t * p t := by
      have := hp t ht
      field_simp [hmut] at this
      ring_nf at this ⊢
      exact this
    have hq_eq :
        T.mu (TimeScale.iteratedShift T ω t) * q (TimeScale.iteratedShift T ω t) =
          T.mu t * q t := by
      have := hq t ht
      field_simp [hmut] at this
      ring_nf at this ⊢
      exact this
    calc
      T.mu (TimeScale.iteratedShift T ω t) / T.mu t *
          (T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t) *
            q (TimeScale.iteratedShift T ω t))
          = (T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t)) *
              (T.mu (TimeScale.iteratedShift T ω t) * q (TimeScale.iteratedShift T ω t)) /
                T.mu t := by ring
      _ = (T.mu t * p t) * (T.mu t * q t) / T.mu t := by rw [hp_eq, hq_eq]
      _ = T.mu t * p t * q t := by
          field_simp [hmut]
```

Compiler feedback sent back to the model:

```
warning at line -1612, col 8:
declaration uses `sorry`

warning at line -1527, col 8:
declaration uses `sorry`

warning at line -1504, col 8:
declaration uses `sorry`

warning at line -1481, col 8:
declaration uses `sorry`

warning at line -1352, col 8:
declaration uses `sorry`

warning at line -1313, col 8:
declaration uses `sorry`

warning at line -1297, col 8:
declaration uses `sorry`

warning at line -1269, col 8:
declaration uses `sorry`

warning at line -1220, col 8:
declaration uses `sorry`

warning at line -1210, col 8:
declaration uses `sorry`

warning at line -1196, col 8:
declaration uses `sorry`

warning at line -1182, col 8:
declaration uses `sorry`

warning at line -1124, col 8:
declaration uses `sorry`

warning at line -1011, col 8:
declaration uses `sorry`

warning at line -994, col 8:
declaration uses `sorry`

warning at line -974, col 8:
declaration uses `sorry`

warning at line -947, col 8:
declaration uses `sorry`

warning at line -924, col 8:
declaration uses `sorry`

warning at line -844, col 8:
declaration uses `sorry`

warning at line -824, col 8:
declaration uses `sorry`

warning at line -780, col 8:
declaration uses `sorry`

warning at line -728, col 8:
declaration uses `sorry`

warning at line -710, col 8:
declaration uses `sorry`

warning at line -666, col 8:
declaration uses `sorry`

warning at line -641, col 8:
declaration uses `sorry`

warning at line -583, col 8:
declaration uses `sorry`

warning at line -571, col 8:
declaration uses `sorry`

warning at line -495, col 8:
declaration uses `sorry`

warning at line -431, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -417, col 8:
declaration uses `sorry`

warning at line -367, col 8:
declaration uses `sorry`

warning at line -325, col 8:
declaration uses `sorry`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -194, col 8:
declaration uses `sorry`

warning at line -210, col 8:
declaration uses `sorry`

warning at line -178, col 8:
declaration uses `sorry`

warning at line -154, col 8:
declaration uses `sorry`

warning at line -134, col 8:
declaration uses `sorry`

warning at line -111, col 8:
declaration uses `sorry`

warning at line -74, col 8:
declaration uses `sorry`

warning at line -62, col 8:
declaration uses `sorry`

warning at line -45, col 8:
declaration uses `sorry`

warning at line -28, col 8:
declaration uses `sorry`

warning at line -9, col 8:
declaration uses `sorry`

warning at line 3, col 3:
Variable name `hlin` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`
```

</details>

#### Goal 3 · success

```lean
theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_3 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω)
  (hprod : (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω) :
  (∀ (t : ↑T.carrier), α + T.mu t * q t ≠ 0) → (fun t => p t / (α + T.mu t * p t)) ∈ T.omegaPeriodicFunctions ω := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.04505 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_3 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω)
  (hprod : (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω) :
  (∀ (t : ↑T.carrier), α + T.mu t * q t ≠ 0) → (fun t => p t / (α + T.mu t * p t)) ∈ T.omegaPeriodicFunctions ω := by
  intro hden
  change IsOmegaPeriodic T ω (fun t => p t / (α + T.mu t * p t))
  intro t ht
  simp only [iteratedShiftComp, Function.comp_apply]
  have hp' : IsOmegaPeriodic T ω p := hp
  have hp_t : (T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t) = p t := by
    have h := hp' t ht
    simpa [IsOmegaPeriodic, iteratedShiftComp] using h
  by_cases hm : T.mu t = 0
  · have hp0 : p t = 0 := by
      simpa [hm] using hp_t.symm
    simp [hm, hp0]
  · have hMP : T.mu (iteratedShift T ω t) * p (iteratedShift T ω t) = T.mu t * p t := by
      have h := congrArg (fun x => x * T.mu t) hp_t
      field_simp [hm] at h
      nlinarith [h]
    calc
      (T.mu (iteratedShift T ω t) / T.mu t) *
          (p (iteratedShift T ω t) /
            (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)))
          = ((T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t)) /
              (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)) := by
              rw [mul_div_assoc]
      _ = p t / (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)) := by
              rw [hp_t]
      _ = p t / (α + T.mu t * p t) := by
              rw [hMP]

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Failed to rewrite using equation theorems for `IsOmegaPeriodic` | 4 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_3 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω)
  (hprod : (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω) :
  (∀ (t : ↑T.carrier), α + T.mu t * q t ≠ 0) → (fun t => p t / (α + T.mu t * p t)) ∈ T.omegaPeriodicFunctions ω := by
  intro hden
  have hp_periodic : IsOmegaPeriodic T ω p := by
    simpa [omegaPeriodicFunctions] using hp
  rw [omegaPeriodicFunctions, IsOmegaPeriodic]
  intro t ht
  simp only [iteratedShiftComp, Function.comp_apply]
  have hp_t :
      (T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t) = p t := by
    simpa [IsOmegaPeriodic, iteratedShiftComp] using hp_periodic t ht
  by_cases hm : T.mu t = 0
  · have hp0 : p t = 0 := by
      simpa [hm] using hp_t.symm
    simp [hm, hp0]
  · have hd : α + T.mu t * p t =
        α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t) := by
      rw [← hp_t]
      field_simp [hm]
      ring
    calc
      (T.mu (iteratedShift T ω t) / T.mu t) *
          (p (iteratedShift T ω t) /
            (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)))
          = (T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t) /
              (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)) := by
              rw [mul_div_assoc]
      _ = p t / (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)) := by
              rw [← hp_t]
      _ = p t / (α + T.mu t * p t) := by
              rw [hd]

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 11, col 30:
Failed to rewrite using equation theorems for `IsOmegaPeriodic`
```

- loogle `T.mu _ ≠ 0 kappa` → (no hits) · error: Unknown identifier `T.mu`

- loogle `kappa T` → (no hits) · error: Unknown identifier `kappa`

- leansearch `time scale kappa mu nonzero` → `MeasureTheory.integrable_smul_iff`, `IsUnifLocDoublingMeasure.scalingScaleOf_pos`, `MeasureTheory.Measure.mutuallySingular_compProd_left_iff`, `ProbabilityTheory.Kernel.instNeZeroMeasureCoeSectROfProdMk`, `MeasureTheory.Measure.comp_smul`, `MeasureTheory.Measure.rnDeriv_smul_right_of_ne_top'`, `MeasureTheory.nullMeasurableSet_smul_measure_iff`, `IsUnifLocDoublingMeasure.scalingConstantOf.congr_simp`

- loogle `mul_div_assoc` → `mul_div_assoc`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_3 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω)
  (hprod : (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω) :
  (∀ (t : ↑T.carrier), α + T.mu t * q t ≠ 0) → (fun t => p t / (α + T.mu t * p t)) ∈ T.omegaPeriodicFunctions ω := by
  intro hden
  change IsOmegaPeriodic T ω (fun t => p t / (α + T.mu t * p t))
  intro t ht
  simp only [iteratedShiftComp, Function.comp_apply]
  have hp' : IsOmegaPeriodic T ω p := hp
  have hp_t : (T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t) = p t := by
    have h := hp' t ht
    simpa [IsOmegaPeriodic, iteratedShiftComp] using h
  by_cases hm : T.mu t = 0
  · have hp0 : p t = 0 := by
      simpa [hm] using hp_t.symm
    simp [hm, hp0]
  · have hMP : T.mu (iteratedShift T ω t) * p (iteratedShift T ω t) = T.mu t * p t := by
      have h := congrArg (fun x => x * T.mu t) hp_t
      field_simp [hm] at h
      nlinarith [h]
    calc
      (T.mu (iteratedShift T ω t) / T.mu t) *
          (p (iteratedShift T ω t) /
            (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)))
          = ((T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t)) /
              (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)) := by
              rw [mul_div_assoc]
      _ = p t / (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)) := by
              rw [hp_t]
      _ = p t / (α + T.mu t * p t) := by
              rw [hMP]

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1612, col 8:
declaration uses `sorry`

warning at line -1527, col 8:
declaration uses `sorry`

warning at line -1504, col 8:
declaration uses `sorry`

warning at line -1481, col 8:
declaration uses `sorry`

warning at line -1352, col 8:
declaration uses `sorry`

warning at line -1313, col 8:
declaration uses `sorry`

warning at line -1297, col 8:
declaration uses `sorry`

warning at line -1269, col 8:
declaration uses `sorry`

warning at line -1220, col 8:
declaration uses `sorry`

warning at line -1210, col 8:
declaration uses `sorry`

warning at line -1196, col 8:
declaration uses `sorry`

warning at line -1182, col 8:
declaration uses `sorry`

warning at line -1124, col 8:
declaration uses `sorry`

warning at line -1011, col 8:
declaration uses `sorry`

warning at line -994, col 8:
declaration uses `sorry`

warning at line -974, col 8:
declaration uses `sorry`

warning at line -947, col 8:
declaration uses `sorry`

warning at line -924, col 8:
declaration uses `sorry`

warning at line -844, col 8:
declaration uses `sorry`

warning at line -824, col 8:
declaration uses `sorry`

warning at line -780, col 8:
declaration uses `sorry`

warning at line -728, col 8:
declaration uses `sorry`

warning at line -710, col 8:
declaration uses `sorry`

warning at line -666, col 8:
declaration uses `sorry`

warning at line -641, col 8:
declaration uses `sorry`

warning at line -583, col 8:
declaration uses `sorry`

warning at line -571, col 8:
declaration uses `sorry`

warning at line -495, col 8:
declaration uses `sorry`

warning at line -431, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -417, col 8:
declaration uses `sorry`

warning at line -367, col 8:
declaration uses `sorry`

warning at line -325, col 8:
declaration uses `sorry`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -210, col 8:
declaration uses `sorry`

warning at line -194, col 8:
declaration uses `sorry`

warning at line -178, col 8:
declaration uses `sorry`

warning at line -154, col 8:
declaration uses `sorry`

warning at line -134, col 8:
declaration uses `sorry`

warning at line -111, col 8:
declaration uses `sorry`

warning at line -74, col 8:
declaration uses `sorry`

warning at line -62, col 8:
declaration uses `sorry`

warning at line -45, col 8:
declaration uses `sorry`

warning at line -28, col 8:
declaration uses `sorry`

warning at line -9, col 8:
declaration uses `sorry`

warning at line 4, col 74:
Variable name `hq` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 5, col 3:
Variable name `hlin` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 6, col 3:
Variable name `hprod` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.omegaPeriodicFunctions_linear_combination_product_and_division_goal_3`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

### Assembled proof, main run

From `runs/proofs_assembled_main.jsonl` (reassembled from the logged goals; this is what the main-run outcome is based on).

| field | value |
|---|---|
| compiles | ✔ |
| uses sorry | ✘ |
| timed out | ✘ |
| axioms | propext, Classical.choice, Quot.sound |
| errors (distinct) | — |

<details>
<summary>assembled Lean file</summary>

```lean
namespace Goal_1

theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_1 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω) :
  (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω := by
  change IsOmegaPeriodic T ω (fun t => α * p t + β * q t)
  intro t ht
  have hp' := hp t ht
  have hq' := hq t ht
  simp only [iteratedShiftComp_apply] at hp' hq'
  simp only [iteratedShiftComp_apply]
  calc
    (T.mu (iteratedShift T ω t) / T.mu t) *
        (α * p (iteratedShift T ω t) + β * q (iteratedShift T ω t))
        = α * ((T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t)) +
          β * ((T.mu (iteratedShift T ω t) / T.mu t) * q (iteratedShift T ω t)) := by ring
    _ = α * p t + β * q t := by rw [hp', hq']

end Goal_1

namespace Goal_2

theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_2 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω) :
  (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω := by
  intro t ht
  simp only [TimeScale.omegaPeriodicFunctions, TimeScale.IsOmegaPeriodic,
    TimeScale.iteratedShiftComp] at hp hq ⊢
  by_cases hmut : T.mu t = 0
  · have hp0 : p t = 0 := by
      have := hp t ht
      rw [hmut] at this
      simpa using this.symm
    have hq0 : q t = 0 := by
      have := hq t ht
      rw [hmut] at this
      simpa using this.symm
    rw [hp0, hq0]
    simp [hmut]
  · have hp_eq :
        T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t) =
          T.mu t * p t := by
      have := hp t ht
      field_simp [hmut] at this
      ring_nf at this ⊢
      exact this
    have hq_eq :
        T.mu (TimeScale.iteratedShift T ω t) * q (TimeScale.iteratedShift T ω t) =
          T.mu t * q t := by
      have := hq t ht
      field_simp [hmut] at this
      ring_nf at this ⊢
      exact this
    calc
      T.mu (TimeScale.iteratedShift T ω t) / T.mu t *
          (T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t) *
            q (TimeScale.iteratedShift T ω t))
          = (T.mu (TimeScale.iteratedShift T ω t) * p (TimeScale.iteratedShift T ω t)) *
              (T.mu (TimeScale.iteratedShift T ω t) * q (TimeScale.iteratedShift T ω t)) /
                T.mu t := by ring
      _ = (T.mu t * p t) * (T.mu t * q t) / T.mu t := by rw [hp_eq, hq_eq]
      _ = T.mu t * p t * q t := by
          field_simp [hmut]

end Goal_2

namespace Goal_3

theorem omegaPeriodicFunctions_linear_combination_product_and_division_goal_3 (T : TimeScale) (ω : ℕ)
  (p q : ↑T.carrier → ℝ) (α β : ℝ) (hp : p ∈ T.omegaPeriodicFunctions ω) (hq : q ∈ T.omegaPeriodicFunctions ω)
  (hlin : (fun t => α * p t + β * q t) ∈ T.omegaPeriodicFunctions ω)
  (hprod : (fun t => T.mu t * p t * q t) ∈ T.omegaPeriodicFunctions ω) :
  (∀ (t : ↑T.carrier), α + T.mu t * q t ≠ 0) → (fun t => p t / (α + T.mu t * p t)) ∈ T.omegaPeriodicFunctions ω := by
  intro hden
  change IsOmegaPeriodic T ω (fun t => p t / (α + T.mu t * p t))
  intro t ht
  simp only [iteratedShiftComp, Function.comp_apply]
  have hp' : IsOmegaPeriodic T ω p := hp
  have hp_t : (T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t) = p t := by
    have h := hp' t ht
    simpa [IsOmegaPeriodic, iteratedShiftComp] using h
  by_cases hm : T.mu t = 0
  · have hp0 : p t = 0 := by
      simpa [hm] using hp_t.symm
    simp [hm, hp0]
  · have hMP : T.mu (iteratedShift T ω t) * p (iteratedShift T ω t) = T.mu t * p t := by
      have h := congrArg (fun x => x * T.mu t) hp_t
      field_simp [hm] at h
      nlinarith [h]
    calc
      (T.mu (iteratedShift T ω t) / T.mu t) *
          (p (iteratedShift T ω t) /
            (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)))
          = ((T.mu (iteratedShift T ω t) / T.mu t) * p (iteratedShift T ω t)) /
              (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)) := by
              rw [mul_div_assoc]
      _ = p t / (α + T.mu (iteratedShift T ω t) * p (iteratedShift T ω t)) := by
              rw [hp_t]
      _ = p t / (α + T.mu t * p t) := by
              rw [hMP]

end Goal_3

theorem omegaPeriodicFunctions_linear_combination_product_and_division
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈
        omegaPeriodicFunctions T ω ∧
      (fun t : T.carrier => T.mu t * p t * q t) ∈
        omegaPeriodicFunctions T ω ∧
      ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
        (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
          omegaPeriodicFunctions T ω) := by
  have hlin : (fun t : T.carrier => α * p t + β * q t) ∈
      omegaPeriodicFunctions T ω := by
    (first | (apply Goal_1.omegaPeriodicFunctions_linear_combination_product_and_division_goal_1 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_1.omegaPeriodicFunctions_linear_combination_product_and_division_goal_1])
  have hprod : (fun t : T.carrier => T.mu t * p t * q t) ∈
      omegaPeriodicFunctions T ω := by
    (first | (apply Goal_2.omegaPeriodicFunctions_linear_combination_product_and_division_goal_2 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_2.omegaPeriodicFunctions_linear_combination_product_and_division_goal_2])
  have hdiv : ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
      (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
        omegaPeriodicFunctions T ω) := by
    (first | (apply Goal_3.omegaPeriodicFunctions_linear_combination_product_and_division_goal_3 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_3.omegaPeriodicFunctions_linear_combination_product_and_division_goal_3])
  exact ⟨hlin, hprod, hdiv⟩

#print axioms omegaPeriodicFunctions_linear_combination_product_and_division
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
