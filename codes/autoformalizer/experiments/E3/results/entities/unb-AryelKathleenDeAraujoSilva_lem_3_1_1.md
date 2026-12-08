# unb-AryelKathleenDeAraujoSilva_lem_3_1_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | lemma |
| dependency depth | 8 |
| PDF page / label / title | 73 / 3.1.1 / — |
| section | 3.1 Periodic Functions |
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
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.6666666666666666 |

## Informal statement

```latex
If $B$ is an $\omega$-periodic and regressive matrix-valued function on $\mathbb{T}$, then

$$
e_{B}(t, s)=e_{B}(\nu(t), \nu(s)) \text { for all } t, s \in \mathbb{T} .
$$
```

## Informal proof

```latex
Using the semigroup property, exponential properties and Lemma 2.1.11, we get

$$
\begin{aligned}
e_{B}(\nu(t), \nu(s)) & =e_{B}(\nu(t), t) e_{B}(t, s) e_{B}(s, \nu(s)) \\
& =\frac{e_{B}(\nu(t), t)}{e_{B}(\nu(s), s)} e_{B}(t, s) \\
& =\frac{e_{\nu^{\Delta}}(t, s)}{e_{B}(t, s)} e_{B}(t, s) \\
& =e_{\nu^{\Delta} B^{\nu}}(t, s) \\
& =e_{B}(t, s),
\end{aligned}
$$

since $B$ is $\omega$-periodic.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes an isolated time scale throughout this chapter.
$\nu(t)$ denotes the iterated shift operator.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_lem_2_1_11](unb-AryelKathleenDeAraujoSilva_lem_2_1_11.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_9](unb-AryelKathleenDeAraujoSilva_thm_1_6_9.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_lem_2_1_11](unb-AryelKathleenDeAraujoSilva_lem_2_1_11.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not have the theory of time-scale exponential functions, regressive matrix-valued functions, or the periodicity identity stated here.

LeanSearch top hits: `Function.Periodic.add_const`, `Function.Periodic`, `Function.Periodic.sub_eq'`, `Function.Periodic.sub_eq`, `Function.Periodic.sub_zsmul_eq`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00744 |

### Final Lean code

```lean
namespace TimeScale

/-- If `B` is an `ω`-periodic and regressive matrix-valued function on `T`,
then the matrix exponential satisfies
`e_B(t, s) = e_B(ν(t), ν(s))` for all `t, s`. -/
theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
**Theorem.** Let $\mathbb{T}$ be a time scale, let $\omega \in \mathbb{N}$, and let $n$ be a finite type with decidable equality. Let $B : \mathbb{T} \to \mathbb{R}^{n \times n}$ be a matrix-valued function such that:

1. $B$ belongs to $\mathcal{R}_{\mathrm{rd}}(\mathbb{T}, n)$, the class of regressive, rd-continuous matrix-valued functions on $\mathbb{T}$.
2. For every pair of indices $i, j \in n$, the scalar function $t \mapsto B_{ij}(t)$ is $\omega$-periodic on $\mathbb{T}$.

Then for all $t, s \in \mathbb{T}$,
$$
e_B(t,s) = e_B\big(\text{iteratedShift}_{\mathbb{T},\omega}(t),\ \text{iteratedShift}_{\mathbb{T},\omega}(s)\big),
$$
where $e_B(\cdot,\cdot)$ is the matrix exponential of $B$ on $\mathbb{T}$ and $\text{iteratedShift}_{\mathbb{T},\omega}$ is the map on $\mathbb{T}$ associated with the $\omega$-fold shift.

**Remark on notation.** The docstring writes the right-hand side as $e_B(\nu(t), \nu(s))$, but the Lean statement uses `iteratedShift T ω`. I have translated the formal statement as written. I have not verified that `iteratedShift T ω` agrees with the $\nu$ of the docstring, since its definition is not given here.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

Statement A concludes with $\nu$, while Statement B uses $\text{iteratedShift}_{\mathbb{T},\omega}$. The Lean definition of `iteratedShift` is not given, so I cannot confirm it is the same map as $\nu$. The other differences (entrywise periodicity versus matrix periodicity, and the extra formalization assumptions $\omega \in \mathbb{N}$ and $n$ finite with decidable equality) look like faithful encodings rather than substantive changes.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- If `B` is an `ω`-periodic and regressive matrix-valued function on `T`,
then the matrix exponential satisfies
`e_B(t, s) = e_B(ν(t), ν(s))` for all `t, s`. -/
theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1987, col 8:
declaration uses `sorry`

warning at line -1902, col 8:
declaration uses `sorry`

warning at line -1879, col 8:
declaration uses `sorry`

warning at line -1856, col 8:
declaration uses `sorry`

warning at line -1727, col 8:
declaration uses `sorry`

warning at line -1688, col 8:
declaration uses `sorry`

warning at line -1672, col 8:
declaration uses `sorry`

warning at line -1644, col 8:
declaration uses `sorry`

warning at line -1595, col 8:
declaration uses `sorry`

warning at line -1585, col 8:
declaration uses `sorry`

warning at line -1571, col 8:
declaration uses `sorry`

warning at line -1557, col 8:
declaration uses `sorry`

warning at line -1499, col 8:
declaration uses `sorry`

warning at line -1386, col 8:
declaration uses `sorry`

warning at line -1369, col 8:
declaration uses `sorry`

warning at line -1349, col 8:
declaration uses `sorry`

warning at line -1322, col 8:
declaration uses `sorry`

warning at line -1299, col 8:
declaration uses `sorry`

warning at line -1219, col 8:
declaration uses `sorry`

warning at line -1199, col 8:
declaration uses `sorry`

warning at line -1155, col 8:
declaration uses `sorry`

warning at line -1103, col 8:
declaration uses `sorry`

warning at line -1085, col 8:
declaration uses `sorry`

warning at line -1041, col 8:
declaration uses `sorry`

warning at line -1016, col 8:
declaration uses `sorry`

warning at line -958, col 8:
declaration uses `sorry`

warning at line -946, col 8:
declaration uses `sorry`

warning at line -870, col 8:
declaration uses `sorry`

warning at line -806, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -792, col 8:
declaration uses `sorry`

warning at line -742, col 8:
declaration uses `sorry`

warning at line -700, col 8:
declaration uses `sorry`

warning at line -650, col 8:
declaration uses `sorry`

warning at line -585, col 8:
declaration uses `sorry`

warning at line -569, col 8:
declaration uses `sorry`

warning at line -553, col 8:
declaration uses `sorry`

warning at line -529, col 8:
declaration uses `sorry`

warning at line -509, col 8:
declaration uses `sorry`

warning at line -486, col 8:
declaration uses `sorry`

warning at line -449, col 8:
declaration uses `sorry`

warning at line -437, col 8:
declaration uses `sorry`

warning at line -420, col 8:
declaration uses `sorry`

warning at line -403, col 8:
declaration uses `sorry`

warning at line -384, col 8:
declaration uses `sorry`

warning at line -370, col 8:
declaration uses `sorry`

warning at line -350, col 8:
declaration uses `sorry`

warning at line -333, col 8:
declaration uses `sorry`

warning at line -311, col 8:
declaration uses `sorry`

warning at line -283, col 8:
declaration uses `sorry`

warning at line -259, col 8:
declaration uses `sorry`

warning at line -138, col 8:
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
| goals extracted / solved | 1 / 0 |
| goals not extracted | 0 |
| goals skipped (budget) | 1 |
| cost (skeleton + goals) | $0.13648 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01392 |

```lean
theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  intro t s
  have h_semigroup :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T B hB (iteratedShift T ω t) t *
          matrixExponential T B hB t s *
          matrixExponential T B hB s (iteratedShift T ω s) := by
    sorry
  have h_periodic :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T B hB t s := by
    sorry
  exact h_periodic.symm
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  intro t s
  have h_semigroup :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T B hB (iteratedShift T ω t) t *
          matrixExponential T B hB t s *
          matrixExponential T B hB s (iteratedShift T ω s) := by
    sorry
  have h_periodic :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T B hB t s := by
    sorry
  exact h_periodic.symm
```

Compiler feedback sent back to the model:

```
warning at line -1989, col 8:
declaration uses `sorry`

warning at line -1904, col 8:
declaration uses `sorry`

warning at line -1881, col 8:
declaration uses `sorry`

warning at line -1858, col 8:
declaration uses `sorry`

warning at line -1729, col 8:
declaration uses `sorry`

warning at line -1690, col 8:
declaration uses `sorry`

warning at line -1674, col 8:
declaration uses `sorry`

warning at line -1646, col 8:
declaration uses `sorry`

warning at line -1597, col 8:
declaration uses `sorry`

warning at line -1587, col 8:
declaration uses `sorry`

warning at line -1573, col 8:
declaration uses `sorry`

warning at line -1559, col 8:
declaration uses `sorry`

warning at line -1501, col 8:
declaration uses `sorry`

warning at line -1388, col 8:
declaration uses `sorry`

warning at line -1371, col 8:
declaration uses `sorry`

warning at line -1351, col 8:
declaration uses `sorry`

warning at line -1324, col 8:
declaration uses `sorry`

warning at line -1301, col 8:
declaration uses `sorry`

warning at line -1221, col 8:
declaration uses `sorry`

warning at line -1201, col 8:
declaration uses `sorry`

warning at line -1157, col 8:
declaration uses `sorry`

warning at line -1105, col 8:
declaration uses `sorry`

warning at line -1087, col 8:
declaration uses `sorry`

warning at line -1043, col 8:
declaration uses `sorry`

warning at line -1018, col 8:
declaration uses `sorry`

warning at line -960, col 8:
declaration uses `sorry`

warning at line -948, col 8:
declaration uses `sorry`

warning at line -872, col 8:
declaration uses `sorry`

warning at line -808, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -794, col 8:
declaration uses `sorry`

warning at line -744, col 8:
declaration uses `sorry`

warning at line -702, col 8:
declaration uses `sorry`

warning at line -652, col 8:
declaration uses `sorry`

warning at line -587, col 8:
declaration uses `sorry`

warning at line -571, col 8:
declaration uses `sorry`

warning at line -555, col 8:
declaration uses `sorry`

warning at line -531, col 8:
declaration uses `sorry`

warning at line -511, col 8:
declaration uses `sorry`

warning at line -488, col 8:
declaration uses `sorry`

warning at line -451, col 8:
declaration uses `sorry`

warning at line -439, col 8:
declaration uses `sorry`

warning at line -422, col 8:
declaration uses `sorry`

warning at line -405, col 8:
declaration uses `sorry`

warning at line -386, col 8:
declaration uses `sorry`

warning at line -372, col 8:
declaration uses `sorry`

warning at line -352, col 8:
declaration uses `sorry`

warning at line -335, col 8:
declaration uses `sorry`

warning at line -313, col 8:
declaration uses `sorry`

warning at line -285, col 8:
declaration uses `sorry`

warning at line -261, col 8:
declaration uses `sorry`

warning at line -140, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · failed

```lean
theorem matrixExponential_iteratedShift_periodic_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (B : ↑T.carrier → Matrix n n ℝ) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j) (t s : ↑T.carrier) :
  T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
    T.matrixExponential B hB (T.iteratedShift ω t) t * T.matrixExponential B hB t s *
      T.matrixExponential B hB s (T.iteratedShift ω s) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.12256 |

<details>
<summary>final code</summary>

```lean
open TimeScale

theorem matrixExponential_iteratedShift_periodic_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (B : ↑T.carrier → Matrix n n ℝ) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j) (t s : ↑T.carrier) :
  T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
    T.matrixExponential B hB (T.iteratedShift ω t) t * T.matrixExponential B hB t s *
      T.matrixExponential B hB s (T.iteratedShift ω s) := by
  first
  | rw [matrixExponential_trans T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_trans T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_trans T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_trans T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_trans T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_trans T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_trans T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_trans T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_trans' T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_trans' T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_trans' T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_trans' T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_trans' T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_trans' T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_trans' T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_trans' T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_comp T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_comp T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_comp T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_comp T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_comp T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_comp T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_comp T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_comp T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_composition T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_composition T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_composition T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_composition T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_composition T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_composition T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_composition T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_composition T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_mul T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_mul T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_mul T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_mul T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_mul T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_mul T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_mul T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_mul T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_mul_eq T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_mul_eq T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_mul_eq T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_mul_eq T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_mul_eq T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_mul_eq T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_mul_eq T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_mul_eq T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_transitivity T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_transitivity T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_transitivity T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_transitivity T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_transitivity T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_transitivity T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_transitivity T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_transitivity T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_semigroup T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_semigroup T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_semigroup T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_semigroup T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_semigroup T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_semigroup T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_semigroup T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_semigroup T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_cocycle T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_cocycle T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_cocycle T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_cocycle T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_cocycle T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_cocycle T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_cocycle T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_cocycle T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | simp only [mul_assoc, matrixExponential]
  | rfl
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Unknown identifier `matrixExponential_trans`; unsolved goals | 1 |
| 2 | ✘ | ✘ | ✘ | `exact?` could not close the goal. Try `apply?` to see partial suggestions. ×2 | 3 |
| 3 | ✘ | ✘ | ✘ | Unknown identifier `matrixExponential_trans`; unsolved goals | 0 |
| 4 | ✘ | ✘ | ✘ | unsolved goals | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (B : ↑T.carrier → Matrix n n ℝ) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j) (t s : ↑T.carrier) :
  T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
    T.matrixExponential B hB (T.iteratedShift ω t) t * T.matrixExponential B hB t s *
      T.matrixExponential B hB s (T.iteratedShift ω s) := by
  simp only [matrixExponential_trans, mul_assoc]

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 9, col 13:
Unknown identifier `matrixExponential_trans`

error at line 8, col 58:
unsolved goals
T : TimeScale
ω : ℕ
n : Type u_1
inst : Fintype n
inst_1 : DecidableEq n
B : ↑T.carrier → Matrix n n ℝ
hB : B ∈ T.R_rd_matrix n
hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j
t s : ↑T.carrier
⊢ T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
    T.matrixExponential B hB (T.iteratedShift ω t) t *
      (T.matrixExponential B hB t s * T.matrixExponential B hB s (T.iteratedShift ω s))
```

- loogle `matrixExponential` → (no hits) · error: unknown identifier 'matrixExponential'

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (B : ↑T.carrier → Matrix n n ℝ) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j) (t s : ↑T.carrier) :
  T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
    T.matrixExponential B hB (T.iteratedShift ω t) t * T.matrixExponential B hB t s *
      T.matrixExponential B hB s (T.iteratedShift ω s) := by
  have h1 : T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
      T.matrixExponential B hB (T.iteratedShift ω t) t *
        T.matrixExponential B hB t (T.iteratedShift ω s) := by
    exact?
  have h2 : T.matrixExponential B hB t (T.iteratedShift ω s) =
      T.matrixExponential B hB t s *
        T.matrixExponential B hB s (T.iteratedShift ω s) := by
    exact?
  rw [h1, h2, mul_assoc]

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 12, col 4:
`exact?` could not close the goal. Try `apply?` to see partial suggestions.

error at line 16, col 4:
`exact?` could not close the goal. Try `apply?` to see partial suggestions.
```

- loogle `TimeScale.matrixExponential` → (no hits) · error: unknown identifier 'TimeScale.matrixExponential'

- leansearch `matrix exponential semigroup property time scale` → `Matrix.exp_add_of_commute`, `Matrix.exp_zsmul`, `Matrix.exp_nsmul`, `Matrix.exp_sum_of_commute`, `Matrix.exp_neg`, `Matrix.exp_units_conj`, `Matrix.exp_diagonal`, `Matrix.exp_blockDiagonal`

- leansearch `matrixExponential_trans` → `Matrix.exp_transpose`, `Matrix.transpose_pow`, `Matrix.exp_nsmul`, `Matrix.transpose_zpow`, `Matrix.exp_add_of_commute`, `Matrix.exp_conj`, `Matrix.exp_zsmul`, `Matrix.exp_units_conj`

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (B : ↑T.carrier → Matrix n n ℝ) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j) (t s : ↑T.carrier) :
  T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
    T.matrixExponential B hB (T.iteratedShift ω t) t * T.matrixExponential B hB t s *
      T.matrixExponential B hB s (T.iteratedShift ω s) := by
  rw [mul_assoc]
  first
    | rw [← matrixExponential_trans T B hB t s (T.iteratedShift ω s)]
    | rw [matrixExponential_trans T B hB t s (T.iteratedShift ω s)]
  first
    | rw [← matrixExponential_trans T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]
    | rw [matrixExponential_trans T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 12, col 10:
Unknown identifier `matrixExponential_trans`

error at line 8, col 58:
unsolved goals
T : TimeScale
ω : ℕ
n : Type u_1
inst : Fintype n
inst_1 : DecidableEq n
B : ↑T.carrier → Matrix n n ℝ
hB : B ∈ T.R_rd_matrix n
hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j
t s : ↑T.carrier
⊢ T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
    T.matrixExponential B hB (T.iteratedShift ω t) t *
      (T.matrixExponential B hB t s * T.matrixExponential B hB s (T.iteratedShift ω s))
```

</details>

<details>
<summary>attempt 4</summary>

```lean
open TimeScale

theorem matrixExponential_iteratedShift_periodic_goal_1 (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (B : ↑T.carrier → Matrix n n ℝ) (hB : B ∈ T.R_rd_matrix n)
  (hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j) (t s : ↑T.carrier) :
  T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
    T.matrixExponential B hB (T.iteratedShift ω t) t * T.matrixExponential B hB t s *
      T.matrixExponential B hB s (T.iteratedShift ω s) := by
  first
  | rw [matrixExponential_trans T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_trans T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_trans T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_trans T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_trans T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_trans T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_trans T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_trans T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_trans' T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_trans' T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_trans' T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_trans' T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_trans' T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_trans' T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_trans' T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_trans' T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_comp T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_comp T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_comp T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_comp T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_comp T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_comp T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_comp T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_comp T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_composition T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_composition T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_composition T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_composition T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_composition T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_composition T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_composition T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_composition T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_mul T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_mul T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_mul T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_mul T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_mul T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_mul T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_mul T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_mul T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_mul_eq T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_mul_eq T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_mul_eq T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_mul_eq T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_mul_eq T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_mul_eq T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_mul_eq T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_mul_eq T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_transitivity T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_transitivity T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_transitivity T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_transitivity T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_transitivity T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_transitivity T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_transitivity T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_transitivity T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_semigroup T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_semigroup T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_semigroup T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_semigroup T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_semigroup T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_semigroup T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_semigroup T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_semigroup T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [matrixExponential_cocycle T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [matrixExponential_cocycle T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [← matrixExponential_cocycle T B hB (T.iteratedShift ω t) t (T.iteratedShift ω s)]; rw [← matrixExponential_cocycle T B hB t s (T.iteratedShift ω s)]; simp only [mul_assoc]
  | rw [matrixExponential_cocycle T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [matrixExponential_cocycle T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | rw [← matrixExponential_cocycle T B hB (T.iteratedShift ω t) (T.iteratedShift ω s) t]; rw [← matrixExponential_cocycle T B hB t (T.iteratedShift ω s) s]; simp only [mul_assoc]
  | simp only [mul_assoc, matrixExponential]
  | rfl
```

Compiler feedback sent back to the model:

```
error at line 8, col 58:
unsolved goals
T : TimeScale
ω : ℕ
n : Type u_1
inst : Fintype n
inst_1 : DecidableEq n
B : ↑T.carrier → Matrix n n ℝ
hB : B ∈ T.R_rd_matrix n
hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j
t s : ↑T.carrier
⊢ (if h : ∃ Y, T.IsMatrixExponential B (T.iteratedShift ω t) Y then Classical.choose h else 0) (T.iteratedShift ω s) =
    (if h : ∃ Y, T.IsMatrixExponential B (T.iteratedShift ω t) Y then Classical.choose h else 0) t *
      ((if h : ∃ Y, T.IsMatrixExponential B t Y then Classical.choose h else 0) s *
        (if h : ∃ Y, T.IsMatrixExponential B s Y then Classical.choose h else 0) (T.iteratedShift ω s))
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
theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  intro t s
  have h_semigroup :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T B hB (iteratedShift T ω t) t *
          matrixExponential T B hB t s *
          matrixExponential T B hB s (iteratedShift T ω s) := by
    sorry
  have h_periodic :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T B hB t s := by
    sorry
  exact h_periodic.symm

#print axioms matrixExponential_iteratedShift_periodic
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
