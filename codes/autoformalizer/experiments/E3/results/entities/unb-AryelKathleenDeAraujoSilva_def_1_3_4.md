# unb-AryelKathleenDeAraujoSilva_def_1_3_4

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 2 |
| PDF page / label / title | 31 / 1.3.4 / See [2, Definition 1.62] |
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
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✔ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
A continuous function $f: \mathbb{T} \rightarrow \mathbb{R}$ is called predifferentiable with region of differentiation $D$, provided $D \subset \mathbb{T}^{\kappa}, \mathbb{T}^{\kappa} \backslash D$ is countable and contains no right-scattered elements of $\mathbb{T}$, and $f$ is differentiable at each $t \in D$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, a closed and nonempty subset of the real numbers.
$\mathbb{T}^{\kappa}$ is $\mathbb{T}$ with its left-scattered maximum removed if it exists, and $\mathbb{T}$ otherwise.
A point $t$ is right-scattered if $t<\sigma(t)$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib lacks time-scale calculus notions such as right-scattered elements and the kappa operator needed to define predifferentiability.

LeanSearch top hits: `DifferentiableOn.of_dslope`, `DifferentiableAt`, `DifferentiableWithinAt`, `Differentiable`, `DifferentiableOn`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00366 |

### Final Lean code

```lean
namespace TimeScale

/-- A continuous function `f : T → ℝ` is predifferentiable with region of
differentiation `D` if `D ⊆ T^κ`, the complement `T^κ \ D` is countable and
contains no right-scattered points of `T`, and `f` is delta differentiable at
every point of `D`. -/
def IsPredifferentiableWithRegionOfDifferentiation (T : TimeScale)
    (f : T.carrier → ℝ) (D : Set T.carrier) : Prop :=
  Continuous f ∧
    D ⊆ kappa T ∧
    (kappa T \ D).Countable ∧
    (∀ t : T.carrier, t ∈ kappa T \ D → ¬ RightScattered T t) ∧
    ∀ t : T.carrier, t ∈ D → IsDeltaDifferentiableAtSome T f t

end TimeScale
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
**Translation**

Let $\mathbb{T}$ be a time scale, with underlying set $\mathbb{T}$ (`T.carrier`), and let $\mathbb{T}^\kappa$ denote its $\kappa$-modification (`kappa T`). Let $f:\mathbb{T}\to\mathbb{R}$ and $D\subseteq\mathbb{T}$. Then the predicate $\texttt{IsPredifferentiableWithRegionOfDifferentiation}(\mathbb{T}, f, D)$ holds precisely when all of the following are true:

1. $f$ is continuous on $\mathbb{T}$.
2. $D\subseteq\mathbb{T}^\kappa$.
3. The set $\mathbb{T}^\kappa\setminus D$ is countable.
4. For every $t\in\mathbb{T}^\kappa\setminus D$, the point $t$ is not right-scattered in $\mathbb{T}$.
5. For every $t\in D$, $f$ is delta differentiable at $t$ (that is, $f$ has a delta derivative at $t$ in the sense of `IsDeltaDifferentiableAtSome`).

The predicate is the conjunction of conditions 1 through 5.

**Notes on the translation**

- The docstring describes the fourth condition as "$\mathbb{T}^\kappa\setminus D$ contains no right-scattered points." The Lean code states it as "every point of $\mathbb{T}^\kappa\setminus D$ is not right-scattered," which is the same claim.
- I have read `IsDeltaDifferentiableAtSome T f t` as "$f$ is delta differentiable at $t$ for some value of the delta derivative," i.e. the existence of a delta derivative at $t$. I have not added any further hypotheses.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

Both statements require the same five things: $f$ is continuous, $D \subseteq \mathbb{T}^\kappa$, $\mathbb{T}^\kappa \setminus D$ is countable, no point of $\mathbb{T}^\kappa \setminus D$ is right-scattered, and $f$ is delta differentiable at each point of $D$. Statement A leaves "differentiable" unspecified, and Statement B pins it to delta differentiability, which is the intended meaning in a time-scale setting. The "issue" field is set to "other" only because the sole difference is this clarification of the differentiability notion, not a real gap in the hypotheses.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- A continuous function `f : T → ℝ` is predifferentiable with region of
differentiation `D` if `D ⊆ T^κ`, the complement `T^κ \ D` is countable and
contains no right-scattered points of `T`, and `f` is delta differentiable at
every point of `D`. -/
def IsPredifferentiableWithRegionOfDifferentiation (T : TimeScale)
    (f : T.carrier → ℝ) (D : Set T.carrier) : Prop :=
  Continuous f ∧
    D ⊆ kappa T ∧
    (kappa T \ D).Countable ∧
    (∀ t : T.carrier, t ∈ kappa T \ D → ¬ RightScattered T t) ∧
    ∀ t : T.carrier, t ∈ D → IsDeltaDifferentiableAtSome T f t

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -274, col 8:
declaration uses `sorry`

warning at line -189, col 8:
declaration uses `sorry`

warning at line -166, col 8:
declaration uses `sorry`

warning at line -143, col 8:
declaration uses `sorry`

warning at line -14, col 8:
declaration uses `sorry`
```

</details>
