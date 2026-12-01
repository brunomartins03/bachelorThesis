# unb-AryelKathleenDeAraujoSilva_thm_3_1_2

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 8 |
| PDF page / label / title | 73 / 3.1.2 / — |
| section | 3.1 Periodic Functions |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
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
Let $t_{0} \in \mathbb{T}$ and $\omega \in \mathbb{N}$. If $C$ is a nonsingular $k \times k$ constant matrix, then there exists an $\omega$-periodic regressive matrix-valued function $B$ on $\mathbb{T}$ such that

$$
e_{B}\left(\nu\left(t_{0}\right), t_{0}\right)=C .
$$
```

## Informal proof

```latex
Let $\mu_{i}$ be the eigenvalues of $C, 1 \leq i \leq k$. For $p \in\{0,1,2, \ldots, \omega-2\}$, define

$$
R_{p}:=\left(\begin{array}{cccc}
J_{1} & 0 & \ldots & 0 \\
0 & J_{2} & \ddots & \vdots \\
\vdots & \ddots & \ddots & 0 \\
0 & \ldots & 0 & J_{n}
\end{array}\right)
$$

where either $J_{i}$ is the 1 × 1 matrix given by $J_{i}=\mu_{i}$ or

$$
J_{i}:=\left(\begin{array}{ccccc}
\mu_{i} & 1 & 0 & \ldots & 0 \\
0 & \mu_{i} & 1 & \ddots & \vdots \\
\vdots & \ddots & \ddots & \ddots & \vdots \\
\vdots & \ddots & \ddots & \mu_{i} & 1 \\
0 & \ldots & 0 & 0 & \mu_{i}
\end{array}\right)
$$

with $1 \leq i \leq k$.\\
Now, define

$$
R_{\omega-1}:=\frac{1}{\mu\left(\sigma^{\omega-1}\left(t_{0}\right)\right)}\left\{\prod_{k=0}^{\omega-2}\left(I+\mu\left(\sigma^{k}\left(t_{0}\right)\right) R_{k}\right)^{-1} C-I\right\} .
$$

Hence, we get:

$$
\mu\left(\sigma^{\omega-1}\left(t_{0}\right)\right) R_{\omega-1}+I=\prod_{k=0}^{\omega-2}\left(I+\mu\left(\sigma^{k}\left(t_{0}\right)\right) R_{k}\right)^{-1} C .
$$

This implies that

\begin{equation*}
\prod_{k=0}^{\omega-1}\left(I+\mu\left(\sigma^{k}\left(t_{0}\right)\right) R_{k}\right)=C, \tag{3.3}
\end{equation*}

where $\prod_{k=0}^{\omega-1}\left(I+\mu\left(\sigma^{k}\left(t_{0}\right)\right) R_{k}\right)$ is the product starting from the left to the right. Since $C$ is nonsingular, from (3.3), it follows that $R_{p}$ is regressive for all $p \in\{0,1,2, \ldots, \omega-1\}$.

We define:

$$
B\left(\nu^{m}\left(\sigma^{j}\left(t_{0}\right)\right)\right):=\frac{R_{j} \mu\left(\sigma^{j}\left(t_{0}\right)\right)}{\mu\left(\nu^{m}\left(\sigma^{j}\left(t_{0}\right)\right)\right)}
$$

for all $j \in\{0,1,2, \ldots, \omega-1\}$ and all $m \in \mathbb{N}_{0}$.\\
Let $t \in \mathbb{T}$ be such that $t \geq t_{0}$, then there exists $m \in \mathbb{N}_{0}$ and $j \in\{0,1,2, \ldots, \omega-1\}$ such that $t=\nu^{m-1}\left(\sigma^{j}\left(t_{0}\right)\right)$. Therefore, we get

$$
\begin{aligned}
\nu^{\Delta}(t) B(\nu(t)) & =\nu^{\Delta}\left(\nu^{m-1}\left(\sigma^{j}\left(t_{0}\right)\right)\right) B\left(\nu^{m}\left(\sigma^{j}\left(t_{0}\right)\right)\right) \\
& =\nu^{\Delta}\left(\nu^{m-1}\left(\sigma^{j}\left(t_{0}\right)\right)\right) \cdot \frac{R_{j} \mu\left(\sigma^{j}\left(t_{0}\right)\right)}{\mu\left(\nu^{m}\left(\sigma^{j}\left(t_{0}\right)\right)\right)} \\
& =\frac{\mu\left(\nu^{m}\left(\sigma^{j}\left(t_{0}\right)\right)\right)}{\mu\left(\nu^{m-1}\left(\sigma^{j}\left(t_{0}\right)\right)\right)} \cdot \frac{R_{j} \mu\left(\sigma^{j}\left(t_{0}\right)\right)}{\mu\left(\nu^{m}\left(\sigma^{j}\left(t_{0}\right)\right)\right)} \\
& =B\left(\nu^{m-1}\left(\sigma^{j}\left(t_{0}\right)\right)\right. \\
& =B(t),
\end{aligned}
$$

proving that $B$ is $\omega$-periodic. Also, for $t=\nu^{m-1}\left(\sigma^{j}\left(t_{0}\right)\right)$, we get

$$
\begin{aligned}
I+\mu(t) B(t) & =I+\mu\left(\nu^{m-1}\left(\sigma^{j}\left(t_{0}\right)\right)\right) \cdot B\left(\nu^{m-1}\left(\sigma^{j}\left(t_{0}\right)\right)\right) \\
& =I+\mu\left(\nu^{m}\left(\sigma^{j}\left(t_{0}\right)\right)\right) B\left(\nu^{m}\left(\sigma^{j}\left(t_{0}\right)\right)\right) \\
& =I+\mu\left(\sigma^{j}\left(t_{0}\right)\right) R_{j} \\
& \neq 0,
\end{aligned}
$$

since $R_{j}$ is regressive for each $j \in\{0, \ldots, \omega-1\}$ and using the $\omega$-periodicity of $B$. On the other hand,

$$
\begin{aligned}
e_{B}\left(\nu\left(t_{0}\right), t_{0}\right) & =\prod_{k=0}^{\omega-1}\left\{I+\mu\left(\sigma^{k}\left(t_{0}\right)\right) B\left(\sigma^{k}\left(t_{0}\right)\right)\right\} \\
& =\prod_{k=0}^{\omega-1}\left\{\left(I+\mu\left(\sigma^{k}\left(t_{0}\right)\right) \frac{\mu\left(\nu\left(\sigma^{k}\left(t_{0}\right)\right)\right)}{\mu\left(\sigma^{k}\left(t_{0}\right)\right)} \cdot B\left(\nu\left(\sigma^{k}\left(t_{0}\right)\right)\right)\right\}\right. \\
& =\prod_{k=0}^{\omega-1}\left\{I+\mu\left(\sigma^{k}\left(t_{0}\right)\right) R_{k}\right\} \\
& \stackrel{\text { (3.3) }}{=} C,
\end{aligned}
$$

proving the desired result.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes an isolated time scale.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_lem_2_1_3](unb-AryelKathleenDeAraujoSilva_lem_2_1_3.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_9](unb-AryelKathleenDeAraujoSilva_thm_1_6_9.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has basic periodic-function API but lacks time-scale theory, regressive matrix-valued functions, and dynamic exponential functions needed to state this result.

LeanSearch top hits: `Function.Periodic`, `Function.Periodic.nat_mul`, `Function.Periodic.nat_mul_sub_eq`, `Function.Periodic.const_inv_smul₀`, `Function.Periodic.eq`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01519 |

### Final Lean code

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 3.1]): for any nonsingular constant `k × k` matrix
`C`, there exists an `ω`-periodic regressive matrix-valued function `B` on `T`
such that the matrix exponential satisfies `e_B(ν(t₀), t₀) = C`. -/
theorem exists_omegaPeriodic_regressive_matrixExponential_eq
    (T : TimeScale) (ω : ℕ) {k : Type*} [Fintype k] [DecidableEq k]
    (t0 : T.carrier) (C : Matrix k k ℝ) (hC : IsUnit C) :
    ∃ B : T.carrier → Matrix k k ℝ,
      ∃ hB : B ∈ R_rd_matrix T k,
        (∀ i j : k, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
          matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $\mathbb{T}$ be a time scale (with carrier set $T$), let $\omega \in \mathbb{N}$, let $k$ be a finite type with decidable equality, and let $t_0 \in \mathbb{T}$. Let $C$ be a real $k \times k$ matrix that is invertible (a unit in the matrix ring). Then there exists a matrix-valued function $B : \mathbb{T} \to \mathbb{R}^{k \times k}$ such that:

1. $B$ is regressive and rd-continuous on $\mathbb{T}$, i.e. $B \in \mathcal{R}^{\mathrm{rd}}_{\text{matrix}}(\mathbb{T}, k)$.
2. $B$ is $\omega$-periodic on $\mathbb{T}$ entrywise: for all $i, j \in k$, the scalar function $t \mapsto B(t)_{ij}$ is $\omega$-periodic on $\mathbb{T}$.
3. The matrix exponential $e_B$ of $B$ satisfies
$$e_B\big(\text{iteratedShift}_{\omega}(t_0),\, t_0\big) = C,$$
where $\text{iteratedShift}_{\omega}(t_0)$ denotes the point obtained by applying the time-scale shift operator $\omega$ times to $t_0$ (the docstring writes this as $\nu(t_0)$, the backward jump, so the exact shift direction should be checked against the Lean definition of `iteratedShift`).

Here $e_B(t,s)$ is the matrix exponential defined by $B$ in the usual time-scale sense: it is the unique matrix-valued solution of $X^{\Delta}(t) = B(t)X(t)$ with $X(s) = I$. Regressivity of $B$ is what guarantees that this solution exists and is unique.

**Remark.** The statement is a cited result (Theorem 3.1 in reference [8]), and the Lean declaration is stated with `sorry`, so it is unproved here.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

The main mismatch is the evaluation point in the conclusion. Statement A requires $e_B(\nu(t_0), t_0) = C$, where $\nu$ is the backward jump. Statement B requires $e_B(\text{iteratedShift}_\omega(t_0), t_0) = C$, which applies the time-scale shift $\omega$ times to $t_0$. The Lean docstring itself notes this discrepancy and says the shift direction should be checked. Since $\nu(t_0)$ and an $\omega$-fold shift of $t_0$ are generally different points, the conclusions are not the same. The extra explicit rd-continuity requirement in B is a secondary difference.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 6 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 3.1]): for any nonsingular constant `k × k` matrix
`C`, there exists an `ω`-periodic regressive matrix-valued function `B` on `T`
such that the matrix exponential satisfies `e_B(ν(t₀), t₀) = C`. -/
theorem exists_omegaPeriodic_regressive_matrixExponential_eq
    (T : TimeScale) (ω : ℕ) {k : Type*} [Fintype k] [DecidableEq k]
    (t0 : T.carrier) (C : Matrix k k ℝ) (hC : IsUnit C) :
    ∃ B : T.carrier → Matrix k k ℝ,
      ∃ hB : B ∈ R_rd_matrix T k,
        (∀ i j : k, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
          matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -2004, col 8:
declaration uses `sorry`

warning at line -1919, col 8:
declaration uses `sorry`

warning at line -1896, col 8:
declaration uses `sorry`

warning at line -1873, col 8:
declaration uses `sorry`

warning at line -1744, col 8:
declaration uses `sorry`

warning at line -1705, col 8:
declaration uses `sorry`

warning at line -1689, col 8:
declaration uses `sorry`

warning at line -1661, col 8:
declaration uses `sorry`

warning at line -1612, col 8:
declaration uses `sorry`

warning at line -1602, col 8:
declaration uses `sorry`

warning at line -1588, col 8:
declaration uses `sorry`

warning at line -1574, col 8:
declaration uses `sorry`

warning at line -1516, col 8:
declaration uses `sorry`

warning at line -1403, col 8:
declaration uses `sorry`

warning at line -1386, col 8:
declaration uses `sorry`

warning at line -1366, col 8:
declaration uses `sorry`

warning at line -1339, col 8:
declaration uses `sorry`

warning at line -1316, col 8:
declaration uses `sorry`

warning at line -1236, col 8:
declaration uses `sorry`

warning at line -1216, col 8:
declaration uses `sorry`

warning at line -1172, col 8:
declaration uses `sorry`

warning at line -1120, col 8:
declaration uses `sorry`

warning at line -1102, col 8:
declaration uses `sorry`

warning at line -1058, col 8:
declaration uses `sorry`

warning at line -1033, col 8:
declaration uses `sorry`

warning at line -975, col 8:
declaration uses `sorry`

warning at line -963, col 8:
declaration uses `sorry`

warning at line -887, col 8:
declaration uses `sorry`

warning at line -823, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -809, col 8:
declaration uses `sorry`

warning at line -759, col 8:
declaration uses `sorry`

warning at line -717, col 8:
declaration uses `sorry`

warning at line -667, col 8:
declaration uses `sorry`

warning at line -602, col 8:
declaration uses `sorry`

warning at line -586, col 8:
declaration uses `sorry`

warning at line -570, col 8:
declaration uses `sorry`

warning at line -546, col 8:
declaration uses `sorry`

warning at line -526, col 8:
declaration uses `sorry`

warning at line -503, col 8:
declaration uses `sorry`

warning at line -466, col 8:
declaration uses `sorry`

warning at line -454, col 8:
declaration uses `sorry`

warning at line -437, col 8:
declaration uses `sorry`

warning at line -420, col 8:
declaration uses `sorry`

warning at line -401, col 8:
declaration uses `sorry`

warning at line -387, col 8:
declaration uses `sorry`

warning at line -367, col 8:
declaration uses `sorry`

warning at line -350, col 8:
declaration uses `sorry`

warning at line -328, col 8:
declaration uses `sorry`

warning at line -300, col 8:
declaration uses `sorry`

warning at line -276, col 8:
declaration uses `sorry`

warning at line -155, col 8:
declaration uses `sorry`

warning at line -10, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

- loogle `Matrix.det_ne_zero, IsUnit` → (no hits) · error: unknown identifier 'Matrix.det_ne_zero'

- loogle `IsUnit Matrix.det` → (no hits)

- leansearch `matrix nonsingular iff determinant nonzero IsUnit` → `Matrix.isUnit_iff_isUnit_det`, `Matrix.invertibleOfIsUnitDet`, `Matrix.nondegenerate_iff_det_ne_zero`, `Matrix.isUnits_det_units`, `Matrix.GeneralLinearGroup.det_ne_zero`, `Matrix.invertibleEquivDetInvertible`, `Matrix.invertibleEquivDetInvertible_apply`, `Matrix.nondegenerate_of_det_ne_zero`

- loogle `matrixExponential` → (no hits) · error: unknown identifier 'matrixExponential'

- loogle `R_rd_matrix` → (no hits) · error: unknown identifier 'R_rd_matrix'

- loogle `IsOmegaPeriodic` → (no hits) · error: unknown identifier 'IsOmegaPeriodic'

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
| cost (skeleton + goals) | $0.14667 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01086 |

```lean
namespace TimeScale

theorem exists_omegaPeriodic_regressive_matrixExponential_eq
    (T : TimeScale) (ω : ℕ) {k : Type*} [Fintype k] [DecidableEq k]
    (t0 : T.carrier) (C : Matrix k k ℝ) (hC : IsUnit C) :
    ∃ B : T.carrier → Matrix k k ℝ,
      ∃ hB : B ∈ R_rd_matrix T k,
        (∀ i j : k, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
          matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
  classical
  have hR_exists :
      ∃ R : ℕ → Matrix k k ℝ,
        (∀ p : ℕ, p < ω →
          IsUnit ((1 : Matrix k k ℝ) +
            T.mu ((T.sigma)^[p] t0) • R p)) ∧
        ((List.range ω).map
          (fun p : ℕ =>
            (1 : Matrix k k ℝ) + T.mu ((T.sigma)^[p] t0) • R p)).prod = C := by
    sorry
  have hB_from_R :
      ∀ R : ℕ → Matrix k k ℝ,
        (∀ p : ℕ, p < ω →
          IsUnit ((1 : Matrix k k ℝ) +
            T.mu ((T.sigma)^[p] t0) • R p)) →
        ((List.range ω).map
          (fun p : ℕ =>
            (1 : Matrix k k ℝ) + T.mu ((T.sigma)^[p] t0) • R p)).prod = C →
        ∃ B : T.carrier → Matrix k k ℝ,
          ∃ hB : B ∈ R_rd_matrix T k,
            (∀ i j : k, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
              matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
    sorry
  obtain ⟨R, hRreg, hRprod⟩ := hR_exists
  exact hB_from_R R hRreg hRprod

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem exists_omegaPeriodic_regressive_matrixExponential_eq
    (T : TimeScale) (ω : ℕ) {k : Type*} [Fintype k] [DecidableEq k]
    (t0 : T.carrier) (C : Matrix k k ℝ) (hC : IsUnit C) :
    ∃ B : T.carrier → Matrix k k ℝ,
      ∃ hB : B ∈ R_rd_matrix T k,
        (∀ i j : k, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
          matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
  classical
  have hR_exists :
      ∃ R : ℕ → Matrix k k ℝ,
        (∀ p : ℕ, p < ω →
          IsUnit ((1 : Matrix k k ℝ) +
            T.mu ((T.sigma)^[p] t0) • R p)) ∧
        ((List.range ω).map
          (fun p : ℕ =>
            (1 : Matrix k k ℝ) + T.mu ((T.sigma)^[p] t0) • R p)).prod = C := by
    sorry
  have hB_from_R :
      ∀ R : ℕ → Matrix k k ℝ,
        (∀ p : ℕ, p < ω →
          IsUnit ((1 : Matrix k k ℝ) +
            T.mu ((T.sigma)^[p] t0) • R p)) →
        ((List.range ω).map
          (fun p : ℕ =>
            (1 : Matrix k k ℝ) + T.mu ((T.sigma)^[p] t0) • R p)).prod = C →
        ∃ B : T.carrier → Matrix k k ℝ,
          ∃ hB : B ∈ R_rd_matrix T k,
            (∀ i j : k, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
              matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
    sorry
  obtain ⟨R, hRreg, hRprod⟩ := hR_exists
  exact hB_from_R R hRreg hRprod

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -2006, col 8:
declaration uses `sorry`

warning at line -1921, col 8:
declaration uses `sorry`

warning at line -1898, col 8:
declaration uses `sorry`

warning at line -1875, col 8:
declaration uses `sorry`

warning at line -1746, col 8:
declaration uses `sorry`

warning at line -1707, col 8:
declaration uses `sorry`

warning at line -1691, col 8:
declaration uses `sorry`

warning at line -1663, col 8:
declaration uses `sorry`

warning at line -1614, col 8:
declaration uses `sorry`

warning at line -1604, col 8:
declaration uses `sorry`

warning at line -1590, col 8:
declaration uses `sorry`

warning at line -1576, col 8:
declaration uses `sorry`

warning at line -1518, col 8:
declaration uses `sorry`

warning at line -1405, col 8:
declaration uses `sorry`

warning at line -1388, col 8:
declaration uses `sorry`

warning at line -1368, col 8:
declaration uses `sorry`

warning at line -1341, col 8:
declaration uses `sorry`

warning at line -1318, col 8:
declaration uses `sorry`

warning at line -1238, col 8:
declaration uses `sorry`

warning at line -1218, col 8:
declaration uses `sorry`

warning at line -1174, col 8:
declaration uses `sorry`

warning at line -1122, col 8:
declaration uses `sorry`

warning at line -1104, col 8:
declaration uses `sorry`

warning at line -1060, col 8:
declaration uses `sorry`

warning at line -1035, col 8:
declaration uses `sorry`

warning at line -977, col 8:
declaration uses `sorry`

warning at line -965, col 8:
declaration uses `sorry`

warning at line -889, col 8:
declaration uses `sorry`

warning at line -825, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -811, col 8:
declaration uses `sorry`

warning at line -761, col 8:
declaration uses `sorry`

warning at line -719, col 8:
declaration uses `sorry`

warning at line -669, col 8:
declaration uses `sorry`

warning at line -604, col 8:
declaration uses `sorry`

warning at line -588, col 8:
declaration uses `sorry`

warning at line -572, col 8:
declaration uses `sorry`

warning at line -548, col 8:
declaration uses `sorry`

warning at line -528, col 8:
declaration uses `sorry`

warning at line -505, col 8:
declaration uses `sorry`

warning at line -468, col 8:
declaration uses `sorry`

warning at line -456, col 8:
declaration uses `sorry`

warning at line -439, col 8:
declaration uses `sorry`

warning at line -422, col 8:
declaration uses `sorry`

warning at line -403, col 8:
declaration uses `sorry`

warning at line -389, col 8:
declaration uses `sorry`

warning at line -369, col 8:
declaration uses `sorry`

warning at line -352, col 8:
declaration uses `sorry`

warning at line -330, col 8:
declaration uses `sorry`

warning at line -302, col 8:
declaration uses `sorry`

warning at line -278, col 8:
declaration uses `sorry`

warning at line -157, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.exists_omegaPeriodic_regressive_matrixExponential_eq`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

### Goals (main run)

#### Goal 1 · failed

```lean
theorem exists_omegaPeriodic_regressive_matrixExponential_eq_goal_1 (T : TimeScale)
  (ω : ℕ) {k : Type u_1} [inst : Fintype k] [inst_1 : DecidableEq k] (t0 : ↑T.carrier) (C : Matrix k k ℝ)
  (hC : IsUnit C) :
  ∃ R,
    (∀ p < ω, IsUnit (1 + T.mu (T.sigma^[p] t0) • R p)) ∧
      (List.map (fun p => 1 + T.mu (T.sigma^[p] t0) • R p) (List.range ω)).prod = C := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.13581 |

<details>
<summary>final code</summary>

```lean
theorem exists_omegaPeriodic_regressive_matrixExponential_eq_goal_1 (T : TimeScale)
  (ω : ℕ) {k : Type u_1} [inst : Fintype k] [inst_1 : DecidableEq k] (t0 : ↑T.carrier) (C : Matrix k k ℝ)
  (hC : IsUnit C) :
  ∃ R : ℕ → Matrix k k ℝ,
    (∀ p < ω, IsUnit (1 + T.mu (T.sigma^[p] t0) • R p)) ∧
      (List.map (fun p => 1 + T.mu (T.sigma^[p] t0) • R p) (List.range ω)).prod = C := by
  classical
  sorry
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Function expected at ×2; stuck at solving universe constraint ×2 | 2 |
| 2 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |
| 3 | ✘ | ✘ | ✘ | Function expected at ×2 | 1 |
| 4 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem exists_omegaPeriodic_regressive_matrixExponential_eq_goal_1 (T : TimeScale)
  (ω : ℕ) {k : Type u_1} [inst : Fintype k] [inst_1 : DecidableEq k] (t0 : ↑T.carrier) (C : Matrix k k ℝ)
  (hC : IsUnit C) :
  ∃ R,
    (∀ p < ω, IsUnit (1 + T.mu (T.sigma^[p] t0) • R p)) ∧
      (List.map (fun p => 1 + T.mu (T.sigma^[p] t0) • R p) (List.range ω)).prod = C := by
  classical
  refine ⟨fun _ => 0, ?_, ?_⟩
  · intro p hp
    exact isUnit_one
  · simp
```

Compiler feedback sent back to the model:

```
error at line 5, col 50:
Function expected at
  R
but this term has type
  ?m.3

Note: Expected a function because this term is being applied to the argument
  p

error at line 6, col 54:
Function expected at
  R
but this term has type
  ?m.3

Note: Expected a function because this term is being applied to the argument
  p

error at line 8, col 9:
stuck at solving universe constraint
  u_2 =?= max 1 ?u.56
while trying to unify
  ?m.109 T ω t0 C hC → ℕ : Sort (max 1 ?u.56)
with
  ?m.109 T ω t0 C hC → ℕ : Sort (max 1 ?u.56)

error at line 6, col 84:
stuck at solving universe constraint
  u_2 =?= max 1 ?u.56
while trying to unify
  ?m.109 T ω t0 C hC → ℕ : Sort (max 1 ?u.56)
with
  ?m.109 T ω t0 C hC → ℕ : Sort (max 1 ?u.56)
```

- loogle `TimeScale.mu` → (no hits) · error: unknown identifier 'TimeScale.mu'

- leansearch `TimeScale mu graininess` → `HasUnitSpeedOn`, `Monotone.linearGrowthInf_comp_mul`, `hasDerivAt_gronwallBound_shift`, `gauge`, `MeasureTheory.IsStoppingTime`, `IsUnifLocDoublingMeasure.scalingScaleOf_pos`, `gronwallBound`, `MeasureTheory.IsStoppingTime.measurableSpace_le_of_le` (dropped 2)

</details>

<details>
<summary>attempt 2</summary>

```lean
(empty)
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem exists_omegaPeriodic_regressive_matrixExponential_eq_goal_1 (T : TimeScale)
  (ω : ℕ) {k : Type u_1} [inst : Fintype k] [inst_1 : DecidableEq k] (t0 : ↑T.carrier) (C : Matrix k k ℝ)
  (hC : IsUnit C) :
  ∃ R,
    (∀ p < ω, IsUnit (1 + T.mu (T.sigma^[p] t0) • R p)) ∧
      (List.map (fun p => 1 + T.mu (T.sigma^[p] t0) • R p) (List.range ω)).prod = C
```

</details>

<details>
<summary>attempt 3</summary>

```lean
theorem exists_omegaPeriodic_regressive_matrixExponential_eq_goal_1 (T : TimeScale)
  (ω : ℕ) {k : Type u_1} [inst : Fintype k] [inst_1 : DecidableEq k] (t0 : ↑T.carrier) (C : Matrix k k ℝ)
  (hC : IsUnit C) :
  ∃ R,
    (∀ p < ω, IsUnit (1 + T.mu (T.sigma^[p] t0) • R p)) ∧
      (List.map (fun p => 1 + T.mu (T.sigma^[p] t0) • R p) (List.range ω)).prod = C := by
  classical
  sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 50:
Function expected at
  R
but this term has type
  ?m.3

Note: Expected a function because this term is being applied to the argument
  p

error at line 6, col 54:
Function expected at
  R
but this term has type
  ?m.3

Note: Expected a function because this term is being applied to the argument
  p
```

- loogle `IsUnit.eq_one` → `IsUnit.eq_one`

</details>

<details>
<summary>attempt 4</summary>

```lean
theorem exists_omegaPeriodic_regressive_matrixExponential_eq_goal_1 (T : TimeScale)
  (ω : ℕ) {k : Type u_1} [inst : Fintype k] [inst_1 : DecidableEq k] (t0 : ↑T.carrier) (C : Matrix k k ℝ)
  (hC : IsUnit C) :
  ∃ R : ℕ → Matrix k k ℝ,
    (∀ p < ω, IsUnit (1 + T.mu (T.sigma^[p] t0) • R p)) ∧
      (List.map (fun p => 1 + T.mu (T.sigma^[p] t0) • R p) (List.range ω)).prod = C := by
  classical
  sorry
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem exists_omegaPeriodic_regressive_matrixExponential_eq_goal_1 (T : TimeScale)
  (ω : ℕ) {k : Type u_1} [inst : Fintype k] [inst_1 : DecidableEq k] (t0 : ↑T.carrier) (C : Matrix k k ℝ)
  (hC : IsUnit C) :
  ∃ R,
    (∀ p < ω, IsUnit (1 + T.mu (T.sigma^[p] t0) • R p)) ∧
      (List.map (fun p => 1 + T.mu (T.sigma^[p] t0) • R p) (List.range ω)).prod = C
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
theorem exists_omegaPeriodic_regressive_matrixExponential_eq
    (T : TimeScale) (ω : ℕ) {k : Type*} [Fintype k] [DecidableEq k]
    (t0 : T.carrier) (C : Matrix k k ℝ) (hC : IsUnit C) :
    ∃ B : T.carrier → Matrix k k ℝ,
      ∃ hB : B ∈ R_rd_matrix T k,
        (∀ i j : k, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
          matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
  classical
  have hR_exists :
      ∃ R : ℕ → Matrix k k ℝ,
        (∀ p : ℕ, p < ω →
          IsUnit ((1 : Matrix k k ℝ) +
            T.mu ((T.sigma)^[p] t0) • R p)) ∧
        ((List.range ω).map
          (fun p : ℕ =>
            (1 : Matrix k k ℝ) + T.mu ((T.sigma)^[p] t0) • R p)).prod = C := by
    sorry
  have hB_from_R :
      ∀ R : ℕ → Matrix k k ℝ,
        (∀ p : ℕ, p < ω →
          IsUnit ((1 : Matrix k k ℝ) +
            T.mu ((T.sigma)^[p] t0) • R p)) →
        ((List.range ω).map
          (fun p : ℕ =>
            (1 : Matrix k k ℝ) + T.mu ((T.sigma)^[p] t0) • R p)).prod = C →
        ∃ B : T.carrier → Matrix k k ℝ,
          ∃ hB : B ∈ R_rd_matrix T k,
            (∀ i j : k, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
              matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
    sorry
  obtain ⟨R, hRreg, hRprod⟩ := hR_exists
  exact hB_from_R R hRreg hRprod

#print axioms exists_omegaPeriodic_regressive_matrixExponential_eq
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
