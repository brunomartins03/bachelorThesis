# unb-AryelKathleenDeAraujoSilva_thm_1_6_2

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 4 |
| PDF page / label / title | 52 / 1.6.2 / See [2, Theorem 5.2] |
| section | 1.6 Regressive Matrices |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✘ (extra hypothesis) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
If $A$ is $\Delta$-differentiable at $t \in \mathbb{T}^{\kappa}$, then $A^{\sigma}(t)=$ $A(t)+\mu(t) A^{\Delta}(t)$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, a closed nonempty subset of $\mathbb{R}$.
$\mu(t):=\sigma(t)-t$ is the graininess function.
$\mathbb{T}^{\kappa}$ is $\mathbb{T}$ with its left-scattered maximum removed, if it exists, and $\mathbb{T}$ otherwise.
For a function $f$, $f^{\sigma}(t)=f(\sigma(t))$; for matrices this is entrywise.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement concerns time-scale calculus (Δ-differentiability, forward jump σ, and graininess μ), which is not formalized in Mathlib; the closest dslope results are about ordinary derivatives and do not build this theory.

LeanSearch top hits: `DifferentiableWithinAt.of_dslope`, `continuousAt_dslope_same`, `DifferentiableOn.of_dslope`, `sub_smul_dslope`, `DifferentiableAt.of_dslope`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00499 |

### Final Lean code

```lean
namespace TimeScale

/-- If an `m × n` matrix-valued function `A` is delta differentiable on
`T^κ`, then for every `t ∈ T^κ`,
`A^σ(t) = A(t) + μ(t) A^Δ(t)`, where `A^σ` is taken entrywise. -/
theorem matrix_sigma_eq_self_add_mu_smul_derivative
    (T : TimeScale) {m n : Type*} (A : T.carrier → Matrix m n ℝ)
    (hA : IsMatrixDeltaDifferentiableOnKappa T A)
    (t : T.carrier) (ht : t ∈ kappa T) :
    A (T.sigma t) = A t + T.mu t • matrixDeltaDerivative T A hA t ht := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: extra hypothesis

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $\mathbb{T}$ be a time scale, with $\sigma$ its forward jump operator and $\mu(t) = \sigma(t) - t$ its graininess function. Let $m, n$ be index types, and let $A : \mathbb{T} \to \mathbb{R}^{m \times n}$ be a function from $\mathbb{T}$ to real $m \times n$ matrices. Assume that $A$ is delta differentiable on $\mathbb{T}^\kappa$ (this is the hypothesis `hA`). Then for every $t \in \mathbb{T}^\kappa$ (this is the membership hypothesis `ht`),

$$
A(\sigma(t)) = A(t) + \mu(t)\, A^{\Delta}(t),
$$

where $A^{\Delta}(t)$ is the delta derivative of $A$ at $t$ (`matrixDeltaDerivative T A hA t ht`), and $\mu(t)$ multiplies the matrix $A^{\Delta}(t)$ as a scalar. The equation is an equality of $m \times n$ matrices, so it holds entrywise.

**Notes on the translation.** The Lean declaration does not include the definitions of `IsMatrixDeltaDifferentiableOnKappa`, `kappa`, and `matrixDeltaDerivative`, so I have read them in their standard senses: $\mathbb{T}^\kappa$ is the $\kappa$-modified time scale, and $A^{\Delta}$ is the entrywise delta derivative. The derivative takes the differentiability proof `hA` and the point-membership proof `ht` as arguments, but these only witness that the derivative exists and do not change its value. The statement has no further hypotheses. The statement is also a theorem to be proved; the Lean proof is currently `sorry`.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "extra hypothesis"}
```

The conclusion is the same identity, $A(\sigma(t)) = A(t) + \mu(t)A^{\Delta}(t)$, and it is proved at a single point $t \in \mathbb{T}^\kappa$. Statement A assumes only differentiability at that point. Statement B assumes differentiability on all of $\mathbb{T}^\kappa$, which is strictly stronger. So B is a special case of A rather than an equivalent statement.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- If an `m × n` matrix-valued function `A` is delta differentiable on
`T^κ`, then for every `t ∈ T^κ`,
`A^σ(t) = A(t) + μ(t) A^Δ(t)`, where `A^σ` is taken entrywise. -/
theorem matrix_sigma_eq_self_add_mu_smul_derivative
    (T : TimeScale) {m n : Type*} (A : T.carrier → Matrix m n ℝ)
    (hA : IsMatrixDeltaDifferentiableOnKappa T A)
    (t : T.carrier) (ht : t ∈ kappa T) :
    A (T.sigma t) = A t + T.mu t • matrixDeltaDerivative T A hA t ht := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1022, col 8:
declaration uses `sorry`

warning at line -937, col 8:
declaration uses `sorry`

warning at line -914, col 8:
declaration uses `sorry`

warning at line -891, col 8:
declaration uses `sorry`

warning at line -762, col 8:
declaration uses `sorry`

warning at line -723, col 8:
declaration uses `sorry`

warning at line -707, col 8:
declaration uses `sorry`

warning at line -679, col 8:
declaration uses `sorry`

warning at line -630, col 8:
declaration uses `sorry`

warning at line -620, col 8:
declaration uses `sorry`

warning at line -606, col 8:
declaration uses `sorry`

warning at line -592, col 8:
declaration uses `sorry`

warning at line -534, col 8:
declaration uses `sorry`

warning at line -421, col 8:
declaration uses `sorry`

warning at line -404, col 8:
declaration uses `sorry`

warning at line -384, col 8:
declaration uses `sorry`

warning at line -357, col 8:
declaration uses `sorry`

warning at line -334, col 8:
declaration uses `sorry`

warning at line -254, col 8:
declaration uses `sorry`

warning at line -234, col 8:
declaration uses `sorry`

warning at line -190, col 8:
declaration uses `sorry`

warning at line -138, col 8:
declaration uses `sorry`

warning at line -120, col 8:
declaration uses `sorry`

warning at line -76, col 8:
declaration uses `sorry`

warning at line -51, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>
