# unb-AryelKathleenDeAraujoSilva_thm_1_5_8

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 6 |
| PDF page / label / title | 49 / 1.5.8 / See [2, Theorem 2.33] |
| section | 1.5 The Regressive Group |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (weaker conclusion) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.75 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Suppose $y^{\Delta}=p(t) y$ is regressive and fix $t_{0} \in \mathbb{T}$. Then $e_{p}\left(\cdot, t_{0}\right)$ is a solution of the initial value problem

$$
y^{\Delta}=p(t) y, \quad y\left(t_{0}\right)=1
$$

on $\mathbb{T}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
The delta derivative of $x$ is denoted by $x^{\Delta}(t)$.
The exponential function is denoted by $e_{p}(t,s)$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_5_7](unb-AryelKathleenDeAraujoSilva_def_1_5_7.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_5_7](unb-AryelKathleenDeAraujoSilva_def_1_5_7.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib lacks the theory of time-scale calculus (delta derivative, regressive functions, and the time-scale exponential), so this theorem is not present or buildable from existing Mathlib declarations.

LeanSearch top hits: `LinearRecurrence.is_sol_iff_mem_solSpace`, `IsPicardLindelof.of_contDiffAt_one`, `LinearRecurrence.toInit`, `Real.expPartialHomeomorph_apply`, `LinearRecurrence.IsSolution`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00477 |

### Final Lean code

```lean
namespace TimeScale

/-- If the first-order linear dynamic equation `y^Δ = p(t) y` is regressive,
then for fixed `t₀` the exponential function `e_p(·, t₀)` solves the initial
value problem `y^Δ = p(t) y`, `y(t₀) = 1`. -/
theorem exponential_solves_regressive_linear_dynamic_equation
    (T : TimeScale) (E : FirstOrderLinearDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) :
    timeScaleExp T E.p t0 t0 = 1 ∧
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T
          (fun u : T.carrier => timeScaleExp T E.p u t0) t
          (E.p t * timeScaleExp T E.p t t0) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: weaker conclusion

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, and let $E$ be a first-order linear dynamic equation on $\mathbb{T}$ with coefficient function $p$, so $E$ is the equation $y^{\Delta} = p(t)\,y$. Write $\sigma$ for the forward jump operator and $\mu(t) = \sigma(t) - t$ for the graininess. Write $\mathbb{T}^{\kappa}$ for $\kappa(\mathbb{T})$, the time scale with its right endpoint removed if $\mathbb{T}$ has one.

**Hypotheses:**

- **(hE)** $E$ is regressive, which is the formalization's `E.IsRegressive`. In the standard convention this means $1 + \mu(t)\,p(t) \neq 0$ for all $t \in \mathbb{T}^{\kappa}$.
- **(t₀)** $t_0 \in \mathbb{T}$ is fixed.

**Conclusion:** Let $e_p(\cdot, t_0)$ denote the exponential function `timeScaleExp T E.p · t0`. Then:

1. $e_p(t_0, t_0) = 1$.
2. For every $t \in \mathbb{T}^{\kappa}$, the function $u \mapsto e_p(u, t_0)$ is delta-differentiable at $t$, with delta derivative
$$\frac{\Delta}{\Delta t}\, e_p(t, t_0) = p(t)\, e_p(t, t_0).$$

Together, (1) and (2) say that $e_p(\cdot, t_0)$ solves the initial value problem $y^{\Delta} = p(t)\,y$, $y(t_0) = 1$, on $\mathbb{T}^{\kappa}$.

## Notes on the translation

- The Lean declaration does not state any regularity hypothesis on $p$, such as rd-continuity. None is included above, since the instruction was not to add hypotheses. Any such assumption would be built into the definitions of `FirstOrderLinearDynamicEquation` or `timeScaleExp` in the source library.
- I have assumed the standard Bohner–Peterson definitions for `IsRegressive`, `timeScaleExp`, `kappa`, and `IsDeltaDifferentiableAt`. The exact definitions in the source file were not provided, so these readings should be checked against them.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": false, "issue": "weaker conclusion"}

The main difference is the domain of the conclusion. Statement A says $e_p(\cdot, t_0)$ solves the initial value problem on $\mathbb{T}$. Statement B only asserts delta-differentiability and the equation for $t \in \mathbb{T}^{\kappa}$. The two agree on the hypotheses (regressivity, fixed $t_0 \in \mathbb{T}$) and on the initial condition. A's "on $\mathbb{T}$" is likely loose wording for the standard textbook result, since the delta derivative is not defined at a right-scattered maximum. Even so, B's conclusion is formally weaker as written, so I judge them not equivalent.
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- If the first-order linear dynamic equation `y^Δ = p(t) y` is regressive,
then for fixed `t₀` the exponential function `e_p(·, t₀)` solves the initial
value problem `y^Δ = p(t) y`, `y(t₀) = 1`. -/
theorem exponential_solves_regressive_linear_dynamic_equation
    (T : TimeScale) (E : FirstOrderLinearDynamicEquation T)
    (hE : E.IsRegressive) (t0 : T.carrier) :
    timeScaleExp T E.p t0 t0 = 1 ∧
      ∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T
          (fun u : T.carrier => timeScaleExp T E.p u t0) t
          (E.p t * timeScaleExp T E.p t t0) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -877, col 8:
declaration uses `sorry`

warning at line -792, col 8:
declaration uses `sorry`

warning at line -769, col 8:
declaration uses `sorry`

warning at line -746, col 8:
declaration uses `sorry`

warning at line -617, col 8:
declaration uses `sorry`

warning at line -578, col 8:
declaration uses `sorry`

warning at line -562, col 8:
declaration uses `sorry`

warning at line -534, col 8:
declaration uses `sorry`

warning at line -485, col 8:
declaration uses `sorry`

warning at line -475, col 8:
declaration uses `sorry`

warning at line -461, col 8:
declaration uses `sorry`

warning at line -447, col 8:
declaration uses `sorry`

warning at line -389, col 8:
declaration uses `sorry`

warning at line -276, col 8:
declaration uses `sorry`

warning at line -259, col 8:
declaration uses `sorry`

warning at line -239, col 8:
declaration uses `sorry`

warning at line -212, col 8:
declaration uses `sorry`

warning at line -189, col 8:
declaration uses `sorry`

warning at line -109, col 8:
declaration uses `sorry`

warning at line -89, col 8:
declaration uses `sorry`

warning at line -45, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>
