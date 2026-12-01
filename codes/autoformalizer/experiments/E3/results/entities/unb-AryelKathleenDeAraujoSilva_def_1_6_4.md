# unb-AryelKathleenDeAraujoSilva_def_1_6_4

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 4 |
| PDF page / label / title | 53 / 1.6.4 / Regressivity, see [2, Definition 5.5] |
| section | 1.6 Regressive Matrices |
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
An $n \times n$-matrix-valued function $A$ on a time scale $\mathbb{T}$ is called regressive provided

$$
I+\mu(t) A(t) \text { is invertible for all } t \in \mathbb{T}^{\kappa},
$$

and the class of all such regressive and rd-continuous matrices functions is denoted by

$$
\mathcal{R}=\mathcal{R}(\mathbb{T})=\mathcal{R}\left(\mathbb{T}, \mathcal{R}^{n \times n}\right) .
$$

We say that the system (1.5) is regressive provided $A \in \mathcal{R}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
$\mu(t)=\sigma(t)-t$ is the graininess function.
$\mathbb{T}^{\kappa}$ is the time scale with a left-scattered maximum removed, if it exists.
$I$ denotes the identity matrix.
Equation (1.5) denotes the linear system $y^{\Delta}=A(t)y$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The definition depends on time scales and delta/rd-continuity, which are not present in Mathlib, so this regressive matrix class cannot currently be built from existing Mathlib theory.

LeanSearch top hits: `Matrix`, `Continuous.matrix_adjugate`, `Matrix.termGL`, `Matrix.GeneralLinearGroup`, `Matrix.IsSymm`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01207 |

### Final Lean code

```lean
namespace TimeScale

/-- An `n × n` matrix-valued function `A` on a time scale `T` is regressive if
`I + μ(t) A(t)` is invertible for every `t ∈ T^κ`. -/
def IsRegressiveMatrix (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) : Prop :=
  ∀ t : T.carrier, t ∈ kappa T → IsUnit (1 + T.mu t • A t)

/-- The class `R(T) = R(T, ℝ^{n×n})` of regressive and rd-continuous
`n × n` matrix-valued functions on the time scale `T`. -/
def R_rd_matrix (T : TimeScale) (n : Type*) [Fintype n] [DecidableEq n] :
    Set (T.carrier → Matrix n n ℝ) :=
  {A | IsRegressiveMatrix T A ∧ IsMatrixRdContinuous T A}

end TimeScale
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale with carrier set $T$, let $\mathbb{T}^\kappa$ denote the set `kappa T`, and let $\mu(t)$ denote the graininess at $t$ (`T.mu t`). Let $n$ be a finite index set with decidable equality, and let $\mathbb{R}^{n\times n}$ denote the ring of real $n \times n$ matrices indexed by $n$. Let $I$ be the identity matrix.

**Definition 1 (regressive matrix-valued function).** For a function $A : T \to \mathbb{R}^{n\times n}$, we say $A$ is *regressive* if, for every $t \in \mathbb{T}^\kappa$, the matrix
$$I + \mu(t)\,A(t)$$
is a unit in the matrix ring $\mathbb{R}^{n\times n}$, i.e., it is invertible.

**Definition 2 (the class $\mathcal{R}(\mathbb{T})$).** For a time scale $\mathbb{T}$ and finite index set $n$, define
$$\mathcal{R}(\mathbb{T}) = \mathcal{R}(\mathbb{T}, \mathbb{R}^{n\times n}) = \{\, A : T \to \mathbb{R}^{n\times n} \;:\; A \text{ is regressive and rd-continuous} \,\},$$
where "rd-continuous" is the matrix-valued notion `IsMatrixRdContinuous`, which is not defined in the snippet and so is taken as given.

In words: $\mathcal{R}(\mathbb{T})$ is the set of all $n\times n$ real matrix-valued functions on $\mathbb{T}$ that are both regressive and rd-continuous.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements define the same objects under the same conditions. A regressive function is one for which $I+\mu(t)A(t)$ is invertible for all $t\in\mathbb{T}^\kappa$, and $\mathcal{R}(\mathbb{T})$ is the set of regressive, rd-continuous $n\times n$ matrix functions. In Lean, "unit in the matrix ring" is equivalent to invertibility, and rd-continuity is the same notion, just left undefined in the snippet.

The only difference is that Statement A also says "the system (1.5) is regressive provided $A\in\mathcal{R}$." Statement B omits this sentence, but it is a naming convention rather than a hypothesis or conclusion, so it does not change the mathematical content.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 3 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- An `n × n` matrix-valued function `A` on a time scale `T` is regressive if
`I + μ(t) A(t)` is invertible for every `t ∈ T^κ`. -/
def IsRegressiveMatrix (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) : Prop :=
  ∀ t : T.carrier, t ∈ kappa T → IsUnit (1 + T.mu t • A t)

/-- The class `R(T) = R(T, ℝ^{n×n})` of regressive and rd-continuous
`n × n` matrix-valued functions on the time scale `T`. -/
def R_rd_matrix (T : TimeScale) (n : Type*) [Fintype n] [DecidableEq n] :
    Set (T.carrier → Matrix n n ℝ) :=
  {A | IsRegressiveMatrix T A ∧ IsMatrixRdContinuous T A}

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1096, col 8:
declaration uses `sorry`

warning at line -1011, col 8:
declaration uses `sorry`

warning at line -988, col 8:
declaration uses `sorry`

warning at line -965, col 8:
declaration uses `sorry`

warning at line -836, col 8:
declaration uses `sorry`

warning at line -797, col 8:
declaration uses `sorry`

warning at line -781, col 8:
declaration uses `sorry`

warning at line -753, col 8:
declaration uses `sorry`

warning at line -704, col 8:
declaration uses `sorry`

warning at line -694, col 8:
declaration uses `sorry`

warning at line -680, col 8:
declaration uses `sorry`

warning at line -666, col 8:
declaration uses `sorry`

warning at line -608, col 8:
declaration uses `sorry`

warning at line -495, col 8:
declaration uses `sorry`

warning at line -478, col 8:
declaration uses `sorry`

warning at line -458, col 8:
declaration uses `sorry`

warning at line -431, col 8:
declaration uses `sorry`

warning at line -408, col 8:
declaration uses `sorry`

warning at line -328, col 8:
declaration uses `sorry`

warning at line -308, col 8:
declaration uses `sorry`

warning at line -264, col 8:
declaration uses `sorry`

warning at line -212, col 8:
declaration uses `sorry`

warning at line -194, col 8:
declaration uses `sorry`

warning at line -150, col 8:
declaration uses `sorry`

warning at line -125, col 8:
declaration uses `sorry`

warning at line -67, col 8:
declaration uses `sorry`

warning at line -55, col 8:
declaration uses `sorry`
```

- leansearch `matrix regressive time scale invertible identity plus graininess` → `Matrix.mul_inv_of_invertible`, `Matrix.inv_mul_of_invertible`, `Matrix.invertibleEquivDetInvertible`, `Matrix.invertibleOfDetInvertible`, `Matrix.diagonalInvertible`, `Matrix.nonsing_inv_mul`, `Matrix.invertibleAddMulMul'`, `Matrix.invertibleAddMulMul`

- loogle `IsUnit (1 + _ • _)` → (no hits)

- loogle `Matrix, IsUnit, one_add` → (no hits) · error: unknown identifier 'one_add'

</details>
