# unb-AryelKathleenDeAraujoSilva_thm_2_4_4

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 9 |
| PDF page / label / title | 68 / 2.4.4 / See [8, Theorem 6.4] |
| section | 2.4 Homogeneous Linear Dynamic Equation |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (wrong object) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.7142857142857143 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $a \in \mathcal{R}$ and assume (2.15). If

$$
\nu^{\Delta}\left(t_{0}\right) e_{a}\left(\nu\left(t_{0}\right), t_{0}\right)=1,
$$

then all solutions of (2.14) are $\omega$-periodic. Otherwise, no nontrivial solution of (2.14) is $\omega$ periodic.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathcal{R}$ is the set of regressive and rd-continuous functions.
$\nu(t)$ is the iterated shift operator.
$e_p(t,s)$ is the exponential function.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_thm_2_4_1](unb-AryelKathleenDeAraujoSilva_thm_2_4_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_thm_2_3_1](unb-AryelKathleenDeAraujoSilva_thm_2_3_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_thm_2_4_1](unb-AryelKathleenDeAraujoSilva_thm_2_4_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_thm_2_3_1](unb-AryelKathleenDeAraujoSilva_thm_2_3_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has generic periodic-function and integral-curve periodicity lemmas, but it lacks the specific time-scale/dynamic-equation setup (2.14), the exponential function e_a, and the ν^Δ derivative needed to state this theorem.

LeanSearch top hits: `Function.Periodic`, `IsMIntegralCurve.periodic_of_eq`, `Function.Periodic.eq`, `Function.IsPeriodicPt`, `Function.periodicPts`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00689 |

### Final Lean code

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 6.4]): Let `a ∈ R` and assume the homogeneous
linear dynamic equation `x^Δ = a(t)x`. If
`ν^Δ(t₀) e_a(ν(t₀), t₀) = 1`, then every solution is `ω`-periodic.
Otherwise, no nontrivial solution is `ω`-periodic. -/
theorem omegaPeriodic_solutions_iff_exponential_condition
    (T : TimeScale) (ω : ℕ) (a : T.carrier → ℝ)
    (ha : a ∈ R_rd T) (t0 : T.carrier) :
    ((T.mu (iteratedShift T ω t0) / T.mu t0) *
        timeScaleExp T a (iteratedShift T ω t0) t0 = 1 →
      ∀ x : T.carrier → ℝ,
        (∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T x t (a t * x t)) →
        x ∈ omegaPeriodicFunctions T ω) ∧
    ((T.mu (iteratedShift T ω t0) / T.mu t0) *
        timeScaleExp T a (iteratedShift T ω t0) t0 ≠ 1 →
      ∀ x : T.carrier → ℝ,
        (∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T x t (a t * x t)) →
        (∃ t : T.carrier, x t ≠ 0) →
        x ∉ omegaPeriodicFunctions T ω) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale with carrier set $T$, let $\omega \in \mathbb{N}$, let $t_0 \in T$, and let $a \in \mathcal{R}_{rd}(\mathbb{T})$, meaning $a : T \to \mathbb{R}$ is a regressive, rd-continuous function. Write $\mu$ for the graininess function, $e_a(\cdot,\cdot)$ for the time-scale exponential function, and $\sigma^{\omega}(t_0)$ for the iterated shift `iteratedShift T ω t0`. Set

$$
Q \;=\; \frac{\mu\big(\sigma^{\omega}(t_0)\big)}{\mu(t_0)}\; e_a\big(\sigma^{\omega}(t_0),\, t_0\big).
$$

Then the following two statements hold.

**(1)** If $Q = 1$, then every function $x : T \to \mathbb{R}$ such that for all $t \in \kappa(\mathbb{T})$, $x$ is delta-differentiable at $t$ and
$$x^{\Delta}(t) = a(t)\,x(t)$$
is $\omega$-periodic, i.e. $x \in \text{omegaPeriodicFunctions}\ \mathbb{T}\ \omega$.

**(2)** If $Q \neq 1$, then for every function $x : T \to \mathbb{R}$ such that for all $t \in \kappa(\mathbb{T})$, $x$ is delta-differentiable at $t$ with $x^{\Delta}(t) = a(t)\,x(t)$, and such that there exists $t \in T$ with $x(t) \neq 0$, the function $x$ is not $\omega$-periodic, i.e. $x \notin \text{omegaPeriodicFunctions}\ \mathbb{T}\ \omega$.

## Notes on the translation

- The Lean statement is a conjunction of two implications, matching the two cases of the docstring: the "if" case (1) and the "otherwise" case (2).
- $\kappa(\mathbb{T})$ is the time scale with its right endpoint removed, if one exists. The differential equation is required only at points of $\kappa(\mathbb{T})$, and "delta-differentiable at $t$" is understood as in `IsDeltaDifferentiableAt`.
- The docstring phrases the condition as $\nu^{\Delta}(t_0)\, e_a(\nu(t_0), t_0) = 1$ with $\nu$ the backward jump. The Lean hypothesis is instead written with $\mu$ and `iteratedShift T ω t0`. I have translated the Lean expression as written and have not reconciled it with the docstring.
- The hypothesis `ha : a ∈ R_rd T` is part of the statement and is kept as a standing assumption for both parts.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

The main problem is the central condition. Statement A uses ν^Δ(t₀) e_a(ν(t₀), t₀) = 1, which involves the backward jump ν and its delta derivative. Statement B instead uses Q = μ(σ^ω(t₀))/μ(t₀) · e_a(σ^ω(t₀), t₀) = 1, which involves the ω-fold forward shift and graininess. These are different quantities, so the two statements do not test the same condition. The translation notes already flag that the Lean expression was not reconciled with the docstring.

A second gap is that statement A relies on the standing assumption (2.15), which is not visibly reproduced in statement B. That could be a missing hypothesis, but the differing condition is the more fundamental mismatch.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 6.4]): Let `a ∈ R` and assume the homogeneous
linear dynamic equation `x^Δ = a(t)x`. If
`ν^Δ(t₀) e_a(ν(t₀), t₀) = 1`, then every solution is `ω`-periodic.
Otherwise, no nontrivial solution is `ω`-periodic. -/
theorem omegaPeriodic_solutions_iff_exponential_condition
    (T : TimeScale) (ω : ℕ) (a : T.carrier → ℝ)
    (ha : a ∈ R_rd T) (t0 : T.carrier) :
    ((T.mu (iteratedShift T ω t0) / T.mu t0) *
        timeScaleExp T a (iteratedShift T ω t0) t0 = 1 →
      ∀ x : T.carrier → ℝ,
        (∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T x t (a t * x t)) →
        x ∈ omegaPeriodicFunctions T ω) ∧
    ((T.mu (iteratedShift T ω t0) / T.mu t0) *
        timeScaleExp T a (iteratedShift T ω t0) t0 ≠ 1 →
      ∀ x : T.carrier → ℝ,
        (∀ t : T.carrier, t ∈ kappa T →
          IsDeltaDifferentiableAt T x t (a t * x t)) →
        (∃ t : T.carrier, x t ≠ 0) →
        x ∉ omegaPeriodicFunctions T ω) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1635, col 8:
declaration uses `sorry`

warning at line -1612, col 8:
declaration uses `sorry`

warning at line -1589, col 8:
declaration uses `sorry`

warning at line -1460, col 8:
declaration uses `sorry`

warning at line -1421, col 8:
declaration uses `sorry`

warning at line -1405, col 8:
declaration uses `sorry`

warning at line -1377, col 8:
declaration uses `sorry`

warning at line -1328, col 8:
declaration uses `sorry`

warning at line -1318, col 8:
declaration uses `sorry`

warning at line -1304, col 8:
declaration uses `sorry`

warning at line -1720, col 8:
declaration uses `sorry`

warning at line -1290, col 8:
declaration uses `sorry`

warning at line -1232, col 8:
declaration uses `sorry`

warning at line -1119, col 8:
declaration uses `sorry`

warning at line -1102, col 8:
declaration uses `sorry`

warning at line -1082, col 8:
declaration uses `sorry`

warning at line -1055, col 8:
declaration uses `sorry`

warning at line -1032, col 8:
declaration uses `sorry`

warning at line -952, col 8:
declaration uses `sorry`

warning at line -932, col 8:
declaration uses `sorry`

warning at line -888, col 8:
declaration uses `sorry`

warning at line -836, col 8:
declaration uses `sorry`

warning at line -818, col 8:
declaration uses `sorry`

warning at line -774, col 8:
declaration uses `sorry`

warning at line -749, col 8:
declaration uses `sorry`

warning at line -691, col 8:
declaration uses `sorry`

warning at line -679, col 8:
declaration uses `sorry`

warning at line -603, col 8:
declaration uses `sorry`

warning at line -539, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -525, col 8:
declaration uses `sorry`

warning at line -475, col 8:
declaration uses `sorry`

warning at line -433, col 8:
declaration uses `sorry`

warning at line -383, col 8:
declaration uses `sorry`

warning at line -318, col 8:
declaration uses `sorry`

warning at line -302, col 8:
declaration uses `sorry`

warning at line -286, col 8:
declaration uses `sorry`

warning at line -262, col 8:
declaration uses `sorry`

warning at line -242, col 8:
declaration uses `sorry`

warning at line -219, col 8:
declaration uses `sorry`

warning at line -182, col 8:
declaration uses `sorry`

warning at line -170, col 8:
declaration uses `sorry`

warning at line -153, col 8:
declaration uses `sorry`

warning at line -136, col 8:
declaration uses `sorry`

warning at line -117, col 8:
declaration uses `sorry`

warning at line -103, col 8:
declaration uses `sorry`

warning at line -83, col 8:
declaration uses `sorry`

warning at line -66, col 8:
declaration uses `sorry`

warning at line -44, col 8:
declaration uses `sorry`

warning at line -16, col 8:
declaration uses `sorry`

warning at line 7, col 8:
declaration uses `sorry`
```

</details>
