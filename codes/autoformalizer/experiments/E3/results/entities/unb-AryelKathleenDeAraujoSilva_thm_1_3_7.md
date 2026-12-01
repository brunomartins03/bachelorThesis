# unb-AryelKathleenDeAraujoSilva_thm_1_3_7

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 3 |
| PDF page / label / title | 32 / 1.3.7 / Existence of Pre-Antiderivatives, see [2, Theorem 1.70] |
| section | 1.3 Integration |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✔** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $f$ be regulated. Then there exists a function $F$ which is pre-differentiable with region of differentiation $D$
such that

$$
F^{\Delta}(t)=f(t)
$$

hold for all $t \in D$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

None.

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_1](unb-AryelKathleenDeAraujoSilva_def_1_3_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_4](unb-AryelKathleenDeAraujoSilva_def_1_3_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_1](unb-AryelKathleenDeAraujoSilva_def_1_3_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_4](unb-AryelKathleenDeAraujoSilva_def_1_3_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib lacks the notions of pre-differentiable functions, regions of differentiation, and the generalized derivative F^Δ needed for this regulated-function primitive theorem.

LeanSearch top hits: `LocallyIntegrable.ae_hasDerivAt_integral`, `intervalIntegral.differentiableOn_integral_of_continuous`, `Convex.exists_forall_hasDerivWithinAt`, `intervalIntegral.differentiable_integral_of_continuous`, `LocallyBoundedVariationOn.ae_differentiableWithinAt_of_mem`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00375 |

### Final Lean code

```lean
namespace TimeScale

/-- Existence of Pre-Antiderivatives: every regulated function has a
pre-antiderivative whose delta derivative agrees with it on its region of
differentiation. -/
theorem exists_pre_antiderivative
    (T : TimeScale) (f : T.carrier → ℝ) (hf : IsRegulated T f) :
    ∃ (F : T.carrier → ℝ) (D : Set T.carrier)
      (hF : IsPredifferentiableWithRegionOfDifferentiation T F D),
      ∀ (t : T.carrier) (ht : t ∈ D),
        deltaDerivative T F t (hF.2.2.2.2 t ht) = f t := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $\mathbb{T}$ be a time scale with carrier set $T$, and let $f : T \to \mathbb{R}$ be regulated on $\mathbb{T}$. Then there exist a function $F : T \to \mathbb{R}$ and a subset $D \subseteq T$ such that:

1. $F$ is predifferentiable on $\mathbb{T}$ with region of differentiation $D$. This is the hypothesis $\text{hF}$, which packages the conditions defining predifferentiability with region $D$.
2. For every $t \in D$, the delta derivative of $F$ at $t$ equals $f(t)$:
$$F^{\Delta}(t) = f(t) \qquad \text{for all } t \in D.$$

The proof of part 2 uses the witness $\text{hF}$ (specifically its component $\text{hF}.2.2.2.2$) to certify that the delta derivative $F^{\Delta}(t)$ exists at each $t \in D$, so the equation is meaningful there.

In short: every regulated function $f$ on a time scale admits a pre-antiderivative $F$, meaning $F$ is predifferentiable with some region of differentiation $D$, and $F^{\Delta} = f$ on $D$.

**Caveat.** I have not seen the Lean definitions of `IsRegulated`, `IsPredifferentiableWithRegionOfDifferentiation`, and `deltaDerivative`. The translation relies on their names and on the projection `hF.2.2.2.2` supplying existence of the delta derivative on $D$. If those definitions differ from this reading, the precise wording of items 1 and 2 would need adjusting.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

Statement B matches A's mathematical content: both assert that a regulated $f$ has an antiderivative $F$ that is predifferentiable on some region $D$ with $F^{\Delta} = f$ on $D$. The "issue" field is set to "other" only because the mismatch is one of presentation, not content. Item 1 is labelled as the hypothesis `hF` even though it appears as part of the existential conclusion. If the Lean theorem actually takes `hF` as an input hypothesis, the statement would be different and weaker. The stated reading treats it as part of the conclusion, and I've assumed that. This also depends on the unseen Lean definitions, as the caveat notes.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Existence of Pre-Antiderivatives: every regulated function has a
pre-antiderivative whose delta derivative agrees with it on its region of
differentiation. -/
theorem exists_pre_antiderivative
    (T : TimeScale) (f : T.carrier → ℝ) (hf : IsRegulated T f) :
    ∃ (F : T.carrier → ℝ) (D : Set T.carrier)
      (hF : IsPredifferentiableWithRegionOfDifferentiation T F D),
      ∀ (t : T.carrier) (ht : t ∈ D),
        deltaDerivative T F t (hF.2.2.2.2 t ht) = f t := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -336, col 8:
declaration uses `sorry`

warning at line -251, col 8:
declaration uses `sorry`

warning at line -228, col 8:
declaration uses `sorry`

warning at line -205, col 8:
declaration uses `sorry`

warning at line -76, col 8:
declaration uses `sorry`

warning at line -37, col 8:
declaration uses `sorry`

warning at line -21, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>
