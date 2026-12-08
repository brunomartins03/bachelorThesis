# unb-AryelKathleenDeAraujoSilva_def_1_6_7

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 6 |
| PDF page / label / title | 54 / 1.6.7 / Matrix Exponential Function, see [2, Definition 5.18] |
| section | 1.6 Regressive Matrices |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (weaker conclusion) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.5 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $t_{0} \in \mathbb{T}$ and assume that $A \in \mathcal{R}$ is an $n \times n$-matrix-valued function. The unique matrix-valued solution of the IVP

$$
Y^{\Delta}=A(t) Y, \quad Y\left(t_{0}\right)=I,
$$

where $I$ denotes as usual the $n \times n$-identity matrix, is called the matrix exponential function (at $t_{0}$ ), and it is denoted by $e_{A}\left(\cdot, t_{0}\right)$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, a closed and nonempty subset of the real numbers.
The superscript $\Delta$ denotes the delta derivative on a time scale.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_5](unb-AryelKathleenDeAraujoSilva_thm_1_6_5.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_5](unb-AryelKathleenDeAraujoSilva_thm_1_6_5.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: This is the time-scale matrix exponential (fundamental matrix for a delta-differential IVP), which is not present in Mathlib and cannot be built from the listed standard matrix exponential declarations.

LeanSearch top hits: `Matrix.exp_units_conj'`, `Real.termRexp`, `Matrix.exp_nsmul`, `Real.exp`, `Matrix.exp_conj'`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.02564 |

### Final Lean code

```lean
namespace TimeScale

/-- A matrix-valued function `Y` is the matrix exponential function at `t₀`
associated with a matrix-valued coefficient function `A` if it solves the
initial value problem `Y^Δ = A(t) Y`, `Y(t₀) = I`. -/
def IsMatrixExponential (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (t0 : T.carrier)
    (Y : T.carrier → Matrix n n ℝ) : Prop :=
  Y t0 = 1 ∧
    ∀ (t : T.carrier), t ∈ kappa T → ∀ i j : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => Y s i j) t
        (∑ k : n, A t i k * Y t k j)

/-- The matrix exponential function `e_A(·, t₀)`: the unique matrix-valued
solution of `Y^Δ = A(t) Y`, `Y(t₀) = I`, for a regressive rd-continuous
matrix-valued function `A`. -/
noncomputable def matrixExponential (T : TimeScale) {n : Type*}
    [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (hA : A ∈ R_rd_matrix T n)
    (t0 : T.carrier) : T.carrier → Matrix n n ℝ := by
  classical
  exact
    if h : ∃ Y : T.carrier → Matrix n n ℝ, IsMatrixExponential T A t0 Y then
      Classical.choose h
    else
      0

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: weaker conclusion

Lean back-translated to English by Haiku:

```markdown
## Setting

Let $\mathbb{T}$ be a time scale with carrier set $T$, and let $\mathbb{T}^\kappa$ denote the set $\mathrm{kappa}(\mathbb{T})$ (the time scale with its right-scattered maximum removed, if any). Let $n$ be a finite index set with decidable equality, and let $\mathrm{Matrix}\ n\ n\ \mathbb{R}$ be the space of real $n \times n$ matrices, with $\mathbf{1} = I$ the identity matrix.

## Definition 1: `IsMatrixExponential`

For $A : T \to \mathbb{R}^{n\times n}$, $t_0 \in T$, and $Y : T \to \mathbb{R}^{n\times n}$, the predicate $\mathrm{IsMatrixExponential}(\mathbb{T}, A, t_0, Y)$ holds if and only if:

1. $Y(t_0) = I$, and
2. for every $t \in \mathbb{T}^\kappa$ and every pair of indices $i, j \in n$, the scalar function $s \mapsto Y(s)_{ij}$ is $\Delta$-differentiable at $t$, with $\Delta$-derivative
$$
Y^{\Delta}(t)_{ij} = \sum_{k \in n} A(t)_{ik}\, Y(t)_{kj}.
$$

Equivalently, $Y^\Delta(t) = A(t)\,Y(t)$ for all $t \in \mathbb{T}^\kappa$, entrywise, together with the initial condition $Y(t_0) = I$.

## Definition 2: `matrixExponential`

Let $A : T \to \mathbb{R}^{n\times n}$ be an element of `R_rd_matrix T n`, which I read as the set of regressive, rd-continuous matrix-valued functions on $\mathbb{T}$, and let $t_0 \in T$. The function $e_A(\cdot, t_0) : T \to \mathbb{R}^{n\times n}$ is defined as follows:

- If there exists some $Y : T \to \mathbb{R}^{n\times n}$ with $\mathrm{IsMatrixExponential}(\mathbb{T}, A, t_0, Y)$, then $e_A(\cdot, t_0)$ is a chosen such $Y$.
- Otherwise, $e_A(\cdot, t_0)$ is the zero function.

The docstring describes $e_A(\cdot, t_0)$ as the *unique* solution of the initial value problem. The declaration itself does not prove existence or uniqueness; it only specifies a choice. The intended meaning of the object is therefore the unique solution, and that identification relies on a separate existence and uniqueness result for regressive rd-continuous $A$ that is not part of this code.

## Assumptions about undefined names

The Lean snippet does not define `TimeScale`, `kappa`, `IsDeltaDifferentiableAt`, or `R_rd_matrix`. The translation above assumes their standard meanings: $\mathbb{T}^\kappa$ is the $\kappa$-modified time scale, $\Delta$-differentiability is taken with the value given as the derivative, and `R_rd_matrix` is the class of regressive rd-continuous matrix functions.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "weaker conclusion"}
```

Statement A asserts that the IVP $Y^\Delta = A(t)Y$, $Y(t_0) = I$ has a unique solution and defines $e_A(\cdot, t_0)$ as that solution. Statement B only specifies a predicate and a choice function: it picks some $Y$ satisfying the predicate if one exists, and otherwise returns zero. It never proves existence or uniqueness, so the uniqueness claim that makes A's object well defined is absent. The zero fallback is also a different object from anything A describes. The docstring's "unique solution" reading depends on an external result that the Lean code does not contain.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- A matrix-valued function `Y` is the matrix exponential function at `t₀`
associated with a matrix-valued coefficient function `A` if it solves the
initial value problem `Y^Δ = A(t) Y`, `Y(t₀) = I`. -/
def IsMatrixExponential (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (t0 : T.carrier)
    (Y : T.carrier → Matrix n n ℝ) : Prop :=
  Y t0 = 1 ∧
    ∀ (t : T.carrier), t ∈ kappa T → ∀ i j : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => Y s i j) t
        (∑ k : n, A t i k * Y t k j)

/-- The matrix exponential function `e_A(·, t₀)`: the unique matrix-valued
solution of `Y^Δ = A(t) Y`, `Y(t₀) = I`, for a regressive rd-continuous
matrix-valued function `A`. -/
noncomputable def matrixExponential (T : TimeScale) {n : Type*}
    [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (hA : A ∈ R_rd_matrix T n)
    (t0 : T.carrier) : T.carrier → Matrix n n ℝ := by
  classical
  exact
    if h : ∃ Y : T.carrier → Matrix n n ℝ, IsMatrixExponential T A t0 Y then
      Classical.choose h
    else
      0

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1161, col 8:
declaration uses `sorry`

warning at line -1076, col 8:
declaration uses `sorry`

warning at line -1053, col 8:
declaration uses `sorry`

warning at line -1030, col 8:
declaration uses `sorry`

warning at line -901, col 8:
declaration uses `sorry`

warning at line -862, col 8:
declaration uses `sorry`

warning at line -846, col 8:
declaration uses `sorry`

warning at line -818, col 8:
declaration uses `sorry`

warning at line -769, col 8:
declaration uses `sorry`

warning at line -759, col 8:
declaration uses `sorry`

warning at line -745, col 8:
declaration uses `sorry`

warning at line -731, col 8:
declaration uses `sorry`

warning at line -673, col 8:
declaration uses `sorry`

warning at line -560, col 8:
declaration uses `sorry`

warning at line -543, col 8:
declaration uses `sorry`

warning at line -523, col 8:
declaration uses `sorry`

warning at line -496, col 8:
declaration uses `sorry`

warning at line -473, col 8:
declaration uses `sorry`

warning at line -393, col 8:
declaration uses `sorry`

warning at line -373, col 8:
declaration uses `sorry`

warning at line -329, col 8:
declaration uses `sorry`

warning at line -277, col 8:
declaration uses `sorry`

warning at line -259, col 8:
declaration uses `sorry`

warning at line -215, col 8:
declaration uses `sorry`

warning at line -190, col 8:
declaration uses `sorry`

warning at line -132, col 8:
declaration uses `sorry`

warning at line -120, col 8:
declaration uses `sorry`

warning at line -44, col 8:
declaration uses `sorry`

warning at line 19, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`
```

- loogle `IsRdContinuous` → (no hits) · error: unknown identifier 'IsRdContinuous'

- loogle `"IsRdContinuous" "const"` → (no hits) · error: Function expected at
  "IsRdContinuous"
but this term has type
  String

Note: Expected a function because this term is being applied to the argument
  "const"

- loogle `"IsRdContinuous" "zero"` → (no hits) · error: Function expected at
  "IsRdContinuous"
but this term has type
  String

Note: Expected a function because this term is being applied to the argument
  "zero"

- leansearch `rd-continuous constant function on a time scale` → `StieltjesFunction.const`, `continuous_of_const`, `BoundedContinuousFunction.const`, `SemicontinuousWithinAt.const`, `upperSemicontinuousOn_const`, `continuousWithinAt_const`, `continuousOn_const`, `continuousOn_const_smul_iff₀`

- leansearch `IsRdContinuous zero function` → `continuous_zero`, `ContinuousMap.zero_apply`, `ContinuousMap.instZero`, `ZeroAtInftyContinuousMap.zero_apply`, `ContinuousMapZero.instZero`, `ContinuousMapZero.coe_zero`, `HolderWith.zero`, `BoundedContinuousFunction.instZero`

- leansearch `time scale rd-continuous constant` → `StieltjesFunction.const`, `ODE.FunSpace.continuous_compProj`, `continuousOn_const`, `StieltjesFunction.const_apply`, `HasConstantSpeedOnWith`, `contDiffAt_const`, `contDiffOn_const`, `ContinuousLinearMap.const`

- loogle `HasLeftLimitAt` → (no hits) · error: unknown identifier 'HasLeftLimitAt'

- loogle `RightDense` → (no hits) · error: unknown identifier 'RightDense'

</details>
