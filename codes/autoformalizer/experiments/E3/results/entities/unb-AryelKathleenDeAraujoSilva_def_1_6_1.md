# unb-AryelKathleenDeAraujoSilva_def_1_6_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 3 |
| PDF page / label / title | 52 / 1.6.1 / See [2, Definition 5.1] |
| section | 1.6 Regressive Matrices |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (other) |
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
Let $A$ be an $m \times n$-matrix-valued function on $\mathbb{T}$. We say that $A$ is $\boldsymbol{r} \boldsymbol{d}$-continuous on $\mathbb{T}$ if each entry of $A$ is $r d$-continuous on $\mathbb{T}$, and the class of all such rd-continuous $m \times n$-matrix-valued functions on $\mathbb{T}$ is denoted, similar to the scalar case, by

$$
\mathbb{C}_{r d}=\mathbb{C}_{r d}(\mathbb{T})=\mathbb{C}_{r d}\left(\mathbb{T}, \mathbb{R}^{m \times n}\right) .
$$

We say that $A$ is $\Delta$-differentiable on $\mathbb{T}$ provided each entry of $A$ is $\Delta$-differentiable on $\mathbb{T}$, and in this case, we put

$$
A^{\Delta}=\left(a_{i j}^{\Delta}\right)_{1 \leq i \leq m, 1 \leq j \leq n}, \quad \text { where } \quad A=\left(a_{i j}\right)_{1 \leq i \leq m, 1 \leq j \leq n} .
$$
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
$\Delta$ denotes the delta (Hilger) derivative on a time scale.
$C_{rd}$ denotes the set of rd-continuous functions in the scalar case.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has continuity for matrix-valued functions, but it lacks time-scale theory, rd-continuity, and Delta differentiability, so this definition is not present or buildable without substantial missing theory.

LeanSearch top hits: `Continuous.matrix_elem`, `Continuous.matrix_map`, `continuous_matrix`, `Matrix.uniformContinuous`, `Continuous.matrix_fromBlocks`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01855 |

### Final Lean code

```lean
namespace TimeScale

/-- An `m × n` matrix-valued function `A : T → ℝ^{m×n}` is rd-continuous if each
of its entries is an rd-continuous scalar function on the time scale `T`. -/
def IsMatrixRdContinuous (T : TimeScale) {m n : Type*}
    (A : T.carrier → Matrix m n ℝ) : Prop :=
  ∀ (i : m) (j : n), IsRdContinuous T (fun t : T.carrier => A t i j)

/-- The class `C_rd(T, ℝ^{m×n})` of rd-continuous `m × n` matrix-valued
functions on the time scale `T`. -/
def MatrixC_rd (T : TimeScale) (m n : Type*) :
    Set (T.carrier → Matrix m n ℝ) :=
  {A | IsMatrixRdContinuous T A}

/-- An `m × n` matrix-valued function `A : T → ℝ^{m×n}` is delta differentiable
on `T^κ` if each of its entries is delta differentiable on `T^κ`. -/
def IsMatrixDeltaDifferentiableOnKappa (T : TimeScale) {m n : Type*}
    (A : T.carrier → Matrix m n ℝ) : Prop :=
  ∀ (i : m) (j : n),
    IsDeltaDifferentiableOnKappa T (fun t : T.carrier => A t i j)

/-- The delta derivative `A^Δ` of an entrywise delta-differentiable
matrix-valued function `A`, defined entrywise on `T^κ` by
`(A^Δ(t))_{ij} = (a_{ij})^Δ(t)`. -/
noncomputable def matrixDeltaDerivative (T : TimeScale) {m n : Type*}
    (A : T.carrier → Matrix m n ℝ)
    (hA : IsMatrixDeltaDifferentiableOnKappa T A)
    (t : T.carrier) (ht : t ∈ kappa T) : Matrix m n ℝ :=
  fun i j => deltaDerivative T (fun s : T.carrier => A s i j) t (hA i j t ht)

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Translation

**Setting.** Let $\mathbb{T}$ be a time scale, and let $m$ and $n$ be index types, so that $\mathbb{R}^{m\times n}$ denotes the real $m\times n$ matrices. Throughout, $\mathbb{T}^\kappa$ denotes the set $\mathbb{T}^\kappa = \mathbb{T}\setminus(\rho(\sup\mathbb{T}), \sup\mathbb{T}]$ (the "kappa" set, $\mathbb{T}$ with its left-scattered maximum removed, if present).

**1. Matrix rd-continuity.** A function $A : \mathbb{T} \to \mathbb{R}^{m\times n}$ is *rd-continuous* if, for every $i \in m$ and every $j \in n$, the scalar function
$$t \mapsto A(t)_{ij}$$
is rd-continuous on $\mathbb{T}$. That is, each entry of $A$ is an rd-continuous scalar function on $\mathbb{T}$.

**2. The class $C_{\mathrm{rd}}(\mathbb{T}, \mathbb{R}^{m\times n})$.** This is the set of all functions $A : \mathbb{T} \to \mathbb{R}^{m\times n}$ that are matrix rd-continuous in the sense of (1). Formally, $\mathrm{MatrixC\_rd}(\mathbb{T}, m, n) = \{A : \mathbb{T} \to \mathbb{R}^{m\times n} \mid A \text{ is rd-continuous}\}$.

**3. Matrix delta differentiability on $\mathbb{T}^\kappa$.** A function $A : \mathbb{T} \to \mathbb{R}^{m\times n}$ is *delta differentiable on $\mathbb{T}^\kappa$* if, for every $i \in m$ and $j \in n$, the scalar function $t \mapsto A(t)_{ij}$ is delta differentiable on $\mathbb{T}^\kappa$.

**4. The matrix delta derivative.** Let $A : \mathbb{T} \to \mathbb{R}^{m\times n}$ be a function together with a proof $hA$ that it is entrywise delta differentiable on $\mathbb{T}^\kappa$. For a point $t \in \mathbb{T}$ with $t \in \mathbb{T}^\kappa$ (the proof being $ht$), the matrix delta derivative $A^\Delta(t) \in \mathbb{R}^{m\times n}$ is defined entrywise by
$$\bigl(A^\Delta(t)\bigr)_{ij} = \bigl(a_{ij}\bigr)^\Delta(t),$$
where $a_{ij}(s) = A(s)_{ij}$ and $(a_{ij})^\Delta(t)$ is the delta derivative of the scalar function $a_{ij}$ at $t$. The existence of each entrywise derivative at $t$ is supplied by $hA$ at indices $(i,j)$ and point $t$ (with membership proof $ht$).

## Summary of the Lean names

| Lean | Mathematical meaning |
|---|---|
| `IsMatrixRdContinuous T A` | every entry of $A$ is rd-continuous on $\mathbb{T}$ |
| `MatrixC_rd T m n` | the set $C_{\mathrm{rd}}(\mathbb{T}, \mathbb{R}^{m\times n})$ |
| `IsMatrixDeltaDifferentiableOnKappa T A` | every entry of $A$ is delta differentiable on $\mathbb{T}^\kappa$ |
| `matrixDeltaDerivative T A hA t ht` | the matrix $A^\Delta(t)$, with $(A^\Delta(t))_{ij} = (a_{ij})^\Delta(t)$, for $t \in \mathbb{T}^\kappa$ |

The notions `IsRdContinuous`, `IsDeltaDifferentiableOnKappa`, `deltaDerivative`, and `kappa` are used but not defined in this snippet. The translation takes them to mean the standard scalar notions on time scales.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

The two statements match on rd-continuity and on the class $C_{\mathrm{rd}}$. They differ in the domain of differentiability. Statement A requires $\Delta$-differentiability on all of $\mathbb{T}$ and defines $A^\Delta$ there. Statement B requires differentiability only on $\mathbb{T}^\kappa$ and defines $A^\Delta(t)$ only for $t \in \mathbb{T}^\kappa$. This is a domain mismatch that the "issue" categories don't name directly, so I've used "other."
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- An `m × n` matrix-valued function `A : T → ℝ^{m×n}` is rd-continuous if each
of its entries is an rd-continuous scalar function on the time scale `T`. -/
def IsMatrixRdContinuous (T : TimeScale) {m n : Type*}
    (A : T.carrier → Matrix m n ℝ) : Prop :=
  ∀ (i : m) (j : n), IsRdContinuous T (fun t : T.carrier => A t i j)

/-- The class `C_rd(T, ℝ^{m×n})` of rd-continuous `m × n` matrix-valued
functions on the time scale `T`. -/
def MatrixC_rd (T : TimeScale) (m n : Type*) :
    Set (T.carrier → Matrix m n ℝ) :=
  {A | IsMatrixRdContinuous T A}

/-- An `m × n` matrix-valued function `A : T → ℝ^{m×n}` is delta differentiable
on `T^κ` if each of its entries is delta differentiable on `T^κ`. -/
def IsMatrixDeltaDifferentiableOnKappa (T : TimeScale) {m n : Type*}
    (A : T.carrier → Matrix m n ℝ) : Prop :=
  ∀ (i : m) (j : n),
    IsDeltaDifferentiableOnKappa T (fun t : T.carrier => A t i j)

/-- The delta derivative `A^Δ` of an entrywise delta-differentiable
matrix-valued function `A`, defined entrywise on `T^κ` by
`(A^Δ(t))_{ij} = (a_{ij})^Δ(t)`. -/
noncomputable def matrixDeltaDerivative (T : TimeScale) {m n : Type*}
    (A : T.carrier → Matrix m n ℝ)
    (hA : IsMatrixDeltaDifferentiableOnKappa T A)
    (t : T.carrier) (ht : t ∈ kappa T) : Matrix m n ℝ :=
  fun i j => deltaDerivative T (fun s : T.carrier => A s i j) t (hA i j t ht)

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -989, col 8:
declaration uses `sorry`

warning at line -904, col 8:
declaration uses `sorry`

warning at line -881, col 8:
declaration uses `sorry`

warning at line -858, col 8:
declaration uses `sorry`

warning at line -729, col 8:
declaration uses `sorry`

warning at line -690, col 8:
declaration uses `sorry`

warning at line -674, col 8:
declaration uses `sorry`

warning at line -646, col 8:
declaration uses `sorry`

warning at line -597, col 8:
declaration uses `sorry`

warning at line -587, col 8:
declaration uses `sorry`

warning at line -573, col 8:
declaration uses `sorry`

warning at line -559, col 8:
declaration uses `sorry`

warning at line -501, col 8:
declaration uses `sorry`

warning at line -388, col 8:
declaration uses `sorry`

warning at line -371, col 8:
declaration uses `sorry`

warning at line -351, col 8:
declaration uses `sorry`

warning at line -324, col 8:
declaration uses `sorry`

warning at line -301, col 8:
declaration uses `sorry`

warning at line -157, col 8:
declaration uses `sorry`

warning at line -221, col 8:
declaration uses `sorry`

warning at line -201, col 8:
declaration uses `sorry`

warning at line -105, col 8:
declaration uses `sorry`

warning at line -87, col 8:
declaration uses `sorry`

warning at line -43, col 8:
declaration uses `sorry`

warning at line -18, col 8:
declaration uses `sorry`
```

- loogle `"RdContinuous" Matrix` → (no hits) · error: Function expected at
  "RdContinuous"
but this term has type
  String

Note: Expected a function because this term is being applied to the argument
  Matrix

- loogle `"RdContinuous"` → `LeftOrdContinuous`, `RightOrdContinuous`, `LeftOrdContinuous.id`, `RightOrdContinuous.id`, `LeftOrdContinuous.mono`, `RightOrdContinuous.mono`, `LeftOrdContinuous.iterate`, `RightOrdContinuous.iterate` (dropped 2)

</details>
