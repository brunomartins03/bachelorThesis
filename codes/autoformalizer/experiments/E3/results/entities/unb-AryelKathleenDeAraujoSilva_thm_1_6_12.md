# unb-AryelKathleenDeAraujoSilva_thm_1_6_12

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 6 |
| PDF page / label / title | 55 / 1.6.12 / Liouville's Formula, see [2, Theorem 5.28] |
| section | 1.6 Regressive Matrices |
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
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $A$ be a 2 × 2 regressive matrix-valued function on $\mathbb{T}$. Assume $X$ is a matrix-valued solution of

$$
X^{\Delta}=A(t) X, t \in \mathbb{T} .
$$

Then $X$ satisfies

\begin{equation*}
\operatorname{det} X(t)=e_{\operatorname{tr} A+\mu \operatorname{det} A}\left(t, t_{0}\right) \operatorname{det} X\left(t_{0}\right), \quad t \in \mathbb{T}, \tag{1.11}
\end{equation*}

where $\operatorname{tr} A$ and $\operatorname{det} A$ denote the trace and the determinant of $A$, respectively.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
A time scale is a closed and nonempty subset of the real numbers, denoted by $\mathbb{T}$.
The graininess function is defined by $\mu(t)=\sigma(t)-t$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement concerns time-scale dynamic equations and the regressive exponential, for which Mathlib has no underlying theory, and the provided declarations only cover finite 2×2 matrix trace/determinant identities.

LeanSearch top hits: `Matrix.discr_fin_two`, `Matrix.charpoly_fin_two`, `Matrix.det`, `Matrix.discr_of_card_eq_two`, `Matrix.charpoly_of_card_eq_two`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01056 |

### Final Lean code

```lean
namespace TimeScale

/-- Liouville's formula for a `2 × 2` regressive matrix-valued function `A`:
if `X` is a matrix-valued solution of `X^Δ = A(t) X`, then
`det X(t) = e_{tr A + μ det A}(t, t₀) det X(t₀)`. -/
theorem liouville_formula_two_by_two
    (T : TimeScale) (A X : T.carrier → Matrix (Fin 2) (Fin 2) ℝ)
    (hA : A ∈ R_rd_matrix T (Fin 2))
    (hX : IsMatrixDeltaDifferentiableOnKappa T X)
    (hXsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T X hX t ht = A t * X t)
    (t0 : T.carrier) :
    ∀ t : T.carrier,
      Matrix.det (X t) =
        timeScaleExp T
          (fun τ : T.carrier =>
            Matrix.trace (A τ) + T.mu τ * Matrix.det (A τ))
          t t0 * Matrix.det (X t0) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, with $\mu(t)$ its graininess function and $\mathbb{T}^\kappa$ the set $\mathbb{T}$ with its maximal point removed (when such a point exists). Let $A, X : \mathbb{T} \to \mathbb{R}^{2\times 2}$ be matrix-valued functions, and let $t_0 \in \mathbb{T}$.

Assume:

1. $A \in \mathcal{R}^{\mathrm{rd}}(\mathbb{T}, \mathbb{R}^{2\times 2})$, i.e. $A$ belongs to the class of $2\times 2$ real matrix-valued functions on $\mathbb{T}$ that are regressive and rd-continuous.
2. $X$ is delta-differentiable at every point $t \in \mathbb{T}^\kappa$.
3. For every $t \in \mathbb{T}^\kappa$, the delta derivative satisfies
$$X^{\Delta}(t) = A(t)\,X(t).$$

**Conclusion:** For every $t \in \mathbb{T}$,
$$\det X(t) = e_{\,\operatorname{tr}A + \mu\det A}(t, t_0)\,\det X(t_0),$$
where $e_p(\cdot,\cdot)$ denotes the time-scale exponential function and $p(\tau) = \operatorname{tr}A(\tau) + \mu(\tau)\det A(\tau)$ is the scalar function defined pointwise on $\mathbb{T}$.

In words: any solution $X$ of the matrix dynamic equation $X^\Delta = AX$ has determinant that evolves by the scalar exponential of $\operatorname{tr}A + \mu\det A$, which is Liouville's formula on time scales for $2\times 2$ regressive systems.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements concern the same objects: a $2\times 2$ regressive, rd-continuous matrix function $A$ and a solution $X$ of $X^\Delta = AX$. Both conclude $\det X(t) = e_{\operatorname{tr}A+\mu\det A}(t,t_0)\det X(t_0)$ for all $t\in\mathbb{T}$. Statement B's extra precision (differentiability only on $\mathbb{T}^\kappa$, where the delta derivative is defined) is the standard convention and matches the implicit setting of Statement A. Statement B's rd-continuity requirement is part of the usual definition of the regressive class $\mathcal{R}$, so it does not add a hypothesis beyond A's.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 1 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Liouville's formula for a `2 × 2` regressive matrix-valued function `A`:
if `X` is a matrix-valued solution of `X^Δ = A(t) X`, then
`det X(t) = e_{tr A + μ det A}(t, t₀) det X(t₀)`. -/
theorem liouville_formula_two_by_two
    (T : TimeScale) (A X : T.carrier → Matrix (Fin 2) (Fin 2) ℝ)
    (hA : A ∈ R_rd_matrix T (Fin 2))
    (hX : IsMatrixDeltaDifferentiableOnKappa T X)
    (hXsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T X hX t ht = A t * X t)
    (t0 : T.carrier) :
    ∀ t : T.carrier,
      Matrix.det (X t) =
        timeScaleExp T
          (fun τ : T.carrier =>
            Matrix.trace (A τ) + T.mu τ * Matrix.det (A τ))
          t t0 * Matrix.det (X t0) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1330, col 8:
declaration uses `sorry`

warning at line -1245, col 8:
declaration uses `sorry`

warning at line -1222, col 8:
declaration uses `sorry`

warning at line -1199, col 8:
declaration uses `sorry`

warning at line -1070, col 8:
declaration uses `sorry`

warning at line -1031, col 8:
declaration uses `sorry`

warning at line -1015, col 8:
declaration uses `sorry`

warning at line -987, col 8:
declaration uses `sorry`

warning at line -938, col 8:
declaration uses `sorry`

warning at line -928, col 8:
declaration uses `sorry`

warning at line -914, col 8:
declaration uses `sorry`

warning at line -900, col 8:
declaration uses `sorry`

warning at line -842, col 8:
declaration uses `sorry`

warning at line -729, col 8:
declaration uses `sorry`

warning at line -712, col 8:
declaration uses `sorry`

warning at line -692, col 8:
declaration uses `sorry`

warning at line -665, col 8:
declaration uses `sorry`

warning at line -642, col 8:
declaration uses `sorry`

warning at line -562, col 8:
declaration uses `sorry`

warning at line -542, col 8:
declaration uses `sorry`

warning at line -498, col 8:
declaration uses `sorry`

warning at line -446, col 8:
declaration uses `sorry`

warning at line -428, col 8:
declaration uses `sorry`

warning at line -384, col 8:
declaration uses `sorry`

warning at line -359, col 8:
declaration uses `sorry`

warning at line -301, col 8:
declaration uses `sorry`

warning at line -289, col 8:
declaration uses `sorry`

warning at line -213, col 8:
declaration uses `sorry`

warning at line -149, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -135, col 8:
declaration uses `sorry`

warning at line -85, col 8:
declaration uses `sorry`

warning at line -43, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

- loogle `Matrix.det, Matrix.trace` → `Matrix.coeff_det_one_add_X_smul_one`, `Matrix.charpoly_of_card_eq_two`, `Matrix.charpoly_fin_two`, `Matrix.det_one_add_smul`, `Matrix.derivative_det_one_add_X_smul`, `Matrix.derivative_det_one_add_X_smul_aux`, `Matrix.det_one_add_X_smul`, `Matrix.discr_of_card_eq_two`

</details>
