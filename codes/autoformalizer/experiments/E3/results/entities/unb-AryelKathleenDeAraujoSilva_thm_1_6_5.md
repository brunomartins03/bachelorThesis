# unb-AryelKathleenDeAraujoSilva_thm_1_6_5

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 5 |
| PDF page / label / title | 53 / 1.6.5 / Existence and Uniqueness Theorem, see [2, Theorem 5.8] |
| section | 1.6 Regressive Matrices |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ? |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.75 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $A \in \mathcal{R}$ be an $n \times n$-matrix-valued function on $\mathbb{T}$ and suppose that $f: \mathbb{T} \rightarrow \mathbb{R}^{n}$ is $r d$-continuous. Let $t_{0} \in \mathbb{T}$ and $y_{0} \in \mathbb{R}^{n}$. Then the initial value problem

$$
y^{\Delta}=A(t) y+f(t), \quad y\left(t_{0}\right)=y_{0}
$$

has a unique solution $y: \mathbb{T} \rightarrow \mathbb{R}^{n}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement concerns dynamic equations and Δ-continuity on a time scale T, while the closest Mathlib results are only for ordinary differential equations on real intervals and no time-scale calculus theory is present.

LeanSearch top hits: `ODE_solution_unique`, `ODE_solution_unique_of_mem_Icc_right`, `IsPicardLindelof.exists_forall_mem_closedBall_eq_hasDerivWithinAt_lipschitzOnWith`, `ODE_solution_unique_univ`, `IsPicardLindelof.of_contDiffAt_one`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00843 |

### Final Lean code

```lean
namespace TimeScale

theorem matrix_existence_and_uniqueness
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (f : T.carrier → n → ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hf : ∀ i : n, IsRdContinuous T (fun t : T.carrier => f t i))
    (t0 : T.carrier) (y0 : n → ℝ) :
    ∃! y : T.carrier → n → ℝ,
      y t0 = y0 ∧
        ∀ (t : T.carrier), t ∈ kappa T →
          ∀ i : n,
            IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
              ((Finset.univ.sum (fun j : n => A t i j * y t j)) + f t i) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale with carrier set $T$, and let $\mathbb{T}^\kappa$ denote $\texttt{kappa}\,\mathbb{T}$. Let $n$ be a finite index type with decidable equality. Let $A : T \to \mathbb{R}^{n \times n}$ and $f : T \to \mathbb{R}^n$ satisfy:

- $A \in \texttt{R\_rd\_matrix}\ \mathbb{T}\ n$, i.e., $A$ belongs to the class of regressive, rd-continuous matrix-valued functions on $\mathbb{T}$.
- For each $i \in n$, the component $t \mapsto f(t)_i$ is rd-continuous on $\mathbb{T}$.

Let $t_0 \in T$ and $y_0 \in \mathbb{R}^n$. Then there exists exactly one function $y : T \to \mathbb{R}^n$ such that:

1. **Initial condition:** $y(t_0) = y_0$.
2. **Dynamics:** for every $t \in \mathbb{T}^\kappa$ and every $i \in n$, the function $s \mapsto y(s)_i$ is delta differentiable at $t$, and
$$y^{\Delta}_i(t) = \sum_{j \in n} A(t)_{ij}\, y(t)_j + f(t)_i.$$

In vector form, the second condition is $y^{\Delta}(t) = A(t)\,y(t) + f(t)$ for all $t \in \mathbb{T}^\kappa$.

## Notes

- The uniqueness claim is over all functions $y : T \to \mathbb{R}^n$ satisfying conditions 1 and 2. No additional regularity is assumed of $y$ beyond what condition 2 itself requires.
- The definitions of `R_rd_matrix`, `IsRdContinuous`, `IsDeltaDifferentiableAt`, and `kappa` are not shown. The reading above assumes the standard meanings from time-scale calculus: regressivity together with rd-continuity for `R_rd_matrix`, rd-continuity for `IsRdContinuous`, delta differentiability at $t$ in the usual limit sense, and $\mathbb{T}^\kappa$ for `kappa`.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

Both statements assert existence and uniqueness of a solution to the same linear initial value problem $y^\Delta = A(t)y + f(t)$, $y(t_0)=y_0$, under the same hypotheses: $A$ regressive and rd-continuous, and $f$ rd-continuous. The only differences are presentational. Statement B states rd-continuity of $f$ componentwise, which is equivalent to rd-continuity of the vector-valued $f$ in $\mathbb{R}^n$. Statement B also spells out the dynamics condition on $\mathbb{T}^\kappa$ and the uniqueness quantifier over all $y: T \to \mathbb{R}^n$, which is the standard reading of A. I found no substantive mismatch, so the "issue" field is a placeholder.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem matrix_existence_and_uniqueness
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (f : T.carrier → n → ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hf : ∀ i : n, IsRdContinuous T (fun t : T.carrier => f t i))
    (t0 : T.carrier) (y0 : n → ℝ) :
    ∃! y : T.carrier → n → ℝ,
      y t0 = y0 ∧
        ∀ (t : T.carrier), t ∈ kappa T →
          ∀ i : n,
            IsDeltaDifferentiableAt T (fun s : T.carrier => y s i) t
              ((Finset.univ.sum (fun j : n => A t i j * y t j)) + f t i) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1028, col 8:
declaration uses `sorry`

warning at line -1005, col 8:
declaration uses `sorry`

warning at line -982, col 8:
declaration uses `sorry`

warning at line -853, col 8:
declaration uses `sorry`

warning at line -814, col 8:
declaration uses `sorry`

warning at line -798, col 8:
declaration uses `sorry`

warning at line -770, col 8:
declaration uses `sorry`

warning at line -721, col 8:
declaration uses `sorry`

warning at line -711, col 8:
declaration uses `sorry`

warning at line -697, col 8:
declaration uses `sorry`

warning at line -1113, col 8:
declaration uses `sorry`

warning at line -683, col 8:
declaration uses `sorry`

warning at line -625, col 8:
declaration uses `sorry`

warning at line -512, col 8:
declaration uses `sorry`

warning at line -495, col 8:
declaration uses `sorry`

warning at line -475, col 8:
declaration uses `sorry`

warning at line -448, col 8:
declaration uses `sorry`

warning at line -425, col 8:
declaration uses `sorry`

warning at line -345, col 8:
declaration uses `sorry`

warning at line -325, col 8:
declaration uses `sorry`

warning at line -281, col 8:
declaration uses `sorry`

warning at line -229, col 8:
declaration uses `sorry`

warning at line -211, col 8:
declaration uses `sorry`

warning at line -167, col 8:
declaration uses `sorry`

warning at line -142, col 8:
declaration uses `sorry`

warning at line -84, col 8:
declaration uses `sorry`

warning at line -72, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`
```

</details>
