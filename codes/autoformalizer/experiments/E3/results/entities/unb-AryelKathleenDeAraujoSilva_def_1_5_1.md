# unb-AryelKathleenDeAraujoSilva_def_1_5_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 3 |
| PDF page / label / title | 46 / 1.5.1 / See [2, Definition 2.25] |
| section | 1.5 The Regressive Group |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (none) |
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
A function $p: \mathbb{T} \rightarrow \mathbb{R}$ is called regressive provided

$$
1+\mu(t) p(t) \neq 0, \text { for all } t \in \mathbb{T}^{\kappa}
$$

We will denote the set of regressive and rd-continuous functions $p: \mathbb{T} \rightarrow \mathbb{R}$ by
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, a nonempty closed subset of $\mathbb{R}$.
$\mu(t)$ is the graininess function defined by $\mu(t)=\sigma(t)-t$.
$\mathbb{T}^{\kappa}$ is obtained from $\mathbb{T}$ by removing its left-scattered maximum if it exists.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not appear to contain a theory of time scales, graininess, rd-continuity, or regressive functions, and the listed declarations are unrelated to this definition.

LeanSearch top hits: `StieltjesFunction`, `RCLike.continuous_re`, `Function.HasTemperateGrowth`, `StieltjesFunction.toFun`, `IsRightRegular`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00496 |

### Final Lean code

```lean
namespace TimeScale

/-- A function `p : T → ℝ` is regressive if `1 + μ(t) p(t) ≠ 0` for all
`t ∈ T^κ`. -/
def IsRegressive (T : TimeScale) (p : T.carrier → ℝ) : Prop :=
  ∀ t : T.carrier, t ∈ kappa T → 1 + T.mu t * p t ≠ 0

/-- The set `R(T) = R(T, ℝ)` of regressive and rd-continuous functions
`p : T → ℝ`. -/
def R_rd (T : TimeScale) : Set (T.carrier → ℝ) :=
  {p | IsRegressive T p ∧ IsRdContinuous T p}

end TimeScale
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Definitions (Lean `TimeScale` namespace)**

Let $\mathbb{T}$ denote the carrier of a time scale $T$, let $\mathbb{T}^\kappa$ denote `kappa T`, let $\mu : \mathbb{T} \to \mathbb{R}$ denote the graininess `T.mu`, and let "rd-continuous" mean `IsRdContinuous T`.

**Regressive functions.** A function $p : \mathbb{T} \to \mathbb{R}$ is *regressive* (`IsRegressive T p`) if for every $t \in \mathbb{T}$ with $t \in \mathbb{T}^\kappa$,
$$1 + \mu(t)\,p(t) \neq 0.$$

**The set $\mathcal{R}_{\mathrm{rd}}(T)$.** `R_rd T` is the set
$$\mathcal{R}_{\mathrm{rd}}(T) = \{\, p : \mathbb{T} \to \mathbb{R} \;\mid\; p \text{ is regressive and } p \text{ is rd-continuous} \,\}.$$
That is, $\mathcal{R}_{\mathrm{rd}}(T)$ consists of exactly those functions $p:\mathbb{T}\to\mathbb{R}$ that satisfy both the regressivity condition above and rd-continuity on $T$. No further hypotheses are imposed.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements define regressivity the same way: $1+\mu(t)p(t)\neq 0$ for $t\in\mathbb{T}^\kappa$. Statement B's "for every $t\in\mathbb{T}$ with $t\in\mathbb{T}^\kappa$" is the same condition, since $\mathbb{T}^\kappa\subseteq\mathbb{T}$. Both also take $\mathcal{R}_{\mathrm{rd}}$ to be the regressive, rd-continuous functions with no extra hypotheses. Statement A is truncated mid-sentence, so its wording is incomplete, but the mathematical content it does state matches B.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- A function `p : T → ℝ` is regressive if `1 + μ(t) p(t) ≠ 0` for all
`t ∈ T^κ`. -/
def IsRegressive (T : TimeScale) (p : T.carrier → ℝ) : Prop :=
  ∀ t : T.carrier, t ∈ kappa T → 1 + T.mu t * p t ≠ 0

/-- The set `R(T) = R(T, ℝ)` of regressive and rd-continuous functions
`p : T → ℝ`. -/
def R_rd (T : TimeScale) : Set (T.carrier → ℝ) :=
  {p | IsRegressive T p ∧ IsRdContinuous T p}

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -713, col 8:
declaration uses `sorry`

warning at line -628, col 8:
declaration uses `sorry`

warning at line -605, col 8:
declaration uses `sorry`

warning at line -582, col 8:
declaration uses `sorry`

warning at line -453, col 8:
declaration uses `sorry`

warning at line -414, col 8:
declaration uses `sorry`

warning at line -398, col 8:
declaration uses `sorry`

warning at line -370, col 8:
declaration uses `sorry`

warning at line -321, col 8:
declaration uses `sorry`

warning at line -311, col 8:
declaration uses `sorry`

warning at line -297, col 8:
declaration uses `sorry`

warning at line -283, col 8:
declaration uses `sorry`

warning at line -225, col 8:
declaration uses `sorry`

warning at line -112, col 8:
declaration uses `sorry`

warning at line -95, col 8:
declaration uses `sorry`

warning at line -75, col 8:
declaration uses `sorry`

warning at line -48, col 8:
declaration uses `sorry`

warning at line -25, col 8:
declaration uses `sorry`
```

</details>
