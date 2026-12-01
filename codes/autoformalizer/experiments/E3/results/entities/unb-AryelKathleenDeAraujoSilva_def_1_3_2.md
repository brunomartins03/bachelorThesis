# unb-AryelKathleenDeAraujoSilva_def_1_3_2

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 2 |
| PDF page / label / title | 30 / 1.3.2 / See [2, Definition 1.58] |
| section | 1.3 Integration |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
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
A function $f: \mathbb{T} \rightarrow \mathbb{R}$ is called rd-continuous provided it is continuous at right-dense points in $\mathbb{T}$ and its left-sided limits exist (finite) at left-dense points in $\mathbb{T}$. The set of rd-continuous functions $f: \mathbb{T} \rightarrow \mathbb{R}$ will be denoted here by

$$
C_{r d}=C_{r d}(\mathbb{T})=C_{r d}(\mathbb{T}, \mathbb{R}) .
$$

The set of functions $f: \mathbb{T} \rightarrow \mathbb{R}$ that are $\Delta$-differentiable and whose derivative is $r d$-continuous is denoted by

$$
C_{r d}^{1}=C_{r d}^{1}(\mathbb{T})=C_{r d}^{1}(\mathbb{T}, \mathbb{R}) .
$$
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, i.e. a closed and nonempty subset of $\mathbb{R}$.
A point $t\in\mathbb{T}$ is right-dense if $t<\sup\mathbb{T}$ and $t=\sigma(t)$.
A point $t\in\mathbb{T}$ is left-dense if $t>\inf\mathbb{T}$ and $\rho(t)=t$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has generic continuity and differentiability but lacks the time-scale notions of right/left-dense points, rd-continuity, and Δ-differentiability needed for this definition.

LeanSearch top hits: `ContMDiffOn`, `Differentiable`, `StieltjesFunction.mk`, `ContDiffOn`, `ContDiffAt`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00459 |

### Final Lean code

```lean
namespace TimeScale

/-- A function `f : T → ℝ` is rd-continuous if it is continuous at every
right-dense point of `T` and has finite left-sided limits at every left-dense
point of `T`. -/
def IsRdContinuous (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, RightDense T t → ContinuousAt f t) ∧
    ∀ t : T.carrier, LeftDense T t → HasLeftLimitAt T f t

/-- The set `C_rd(T)` of rd-continuous functions `T → ℝ`. -/
def C_rd (T : TimeScale) : Set (T.carrier → ℝ) :=
  {f | IsRdContinuous T f}

/-- The set `C_rd^1(T)` of delta-differentiable functions whose delta
derivative is rd-continuous.  The total extension `deltaDerivativeTotal` is
used to view the derivative, which is naturally defined on `T^κ`, as a
function on all of `T`; its values outside `T^κ` do not affect rd-continuity. -/
def C_rd_one (T : TimeScale) : Set (T.carrier → ℝ) :=
  {f | IsDeltaDifferentiableOnKappa T f ∧
    IsRdContinuous T (deltaDerivativeTotal T f)}

end TimeScale
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: extra hypothesis

Lean back-translated to English by Haiku:

```markdown
## Translation

Let $\mathbb{T}$ be a time scale, with the standard notions from time-scale calculus. Write $\mathbb{T}^\kappa$ for $\mathbb{T}$ with its maximum removed if $\mathbb{T}$ has one, and $\mathbb{T}$ carries the subspace topology from $\mathbb{R}$.

**1. rd-continuity.** A function $f:\mathbb{T}\to\mathbb{R}$ is **rd-continuous** (`IsRdContinuous`) if both of the following hold:

- (a) for every right-dense point $t\in\mathbb{T}$, $f$ is continuous at $t$ (as a function on $\mathbb{T}$);
- (b) for every left-dense point $t\in\mathbb{T}$, the left-sided limit of $f$ at $t$ exists and is finite, i.e. $\lim_{s\to t^-,\ s\in\mathbb{T}} f(s)$ exists in $\mathbb{R}$ (`HasLeftLimitAt`).

**2. The set $C_{\mathrm{rd}}(\mathbb{T})$.** This is the set of all rd-continuous functions:
$$
C_{\mathrm{rd}}(\mathbb{T}) = \{\, f:\mathbb{T}\to\mathbb{R} \;\mid\; f \text{ is rd-continuous} \,\}.
$$

**3. The set $C^1_{\mathrm{rd}}(\mathbb{T})$.** This is the set of all functions $f:\mathbb{T}\to\mathbb{R}$ such that:

- $f$ is delta-differentiable on $\mathbb{T}^\kappa$ (`IsDeltaDifferentiableOnKappa`), and
- the total extension $f^{\Delta}_{\text{tot}}:\mathbb{T}\to\mathbb{R}$ of the delta derivative (`deltaDerivativeTotal`) is rd-continuous.

Here $f^{\Delta}_{\text{tot}}$ equals the delta derivative $f^\Delta$ on $\mathbb{T}^\kappa$, and takes some fixed convention on $\mathbb{T}\setminus\mathbb{T}^\kappa$. In symbols:
$$
C^1_{\mathrm{rd}}(\mathbb{T}) = \{\, f:\mathbb{T}\to\mathbb{R} \;\mid\; f \text{ is delta-differentiable on } \mathbb{T}^\kappa \text{ and } f^{\Delta}_{\text{tot}} \in C_{\mathrm{rd}}(\mathbb{T}) \,\}.
$$

The docstring states that the values of the extension outside $\mathbb{T}^\kappa$ do not affect rd-continuity. I have not verified that claim; the translation simply takes the definition as written.

**Caveat:** the Lean source does not include the definitions of `TimeScale`, `RightDense`, `LeftDense`, `HasLeftLimitAt`, `IsDeltaDifferentiableOnKappa`, or `deltaDerivativeTotal`. The descriptions above use their standard meanings from Bohner–Peterson time-scale calculus, and they should be checked against the actual Lean definitions if those differ.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "extra hypothesis"}
```

Statement A requires the delta derivative to be rd-continuous on $\mathbb{T}^\kappa$. Statement B requires the total extension $f^\Delta_{\text{tot}}$ to be rd-continuous on all of $\mathbb{T}$. If $\mathbb{T}$ has a maximum $m$, then $m$ is right-dense and is excluded from $\mathbb{T}^\kappa$. When $m$ is also left-dense, rd-continuity of the extension at $m$ requires $f^\Delta_{\text{tot}}(m)$ to equal the left limit there. So B imposes a constraint on the convention value at $m$ that A does not. This contradicts the docstring's claim that the extension's values outside $\mathbb{T}^\kappa$ do not affect rd-continuity.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- A function `f : T → ℝ` is rd-continuous if it is continuous at every
right-dense point of `T` and has finite left-sided limits at every left-dense
point of `T`. -/
def IsRdContinuous (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, RightDense T t → ContinuousAt f t) ∧
    ∀ t : T.carrier, LeftDense T t → HasLeftLimitAt T f t

/-- The set `C_rd(T)` of rd-continuous functions `T → ℝ`. -/
def C_rd (T : TimeScale) : Set (T.carrier → ℝ) :=
  {f | IsRdContinuous T f}

/-- The set `C_rd^1(T)` of delta-differentiable functions whose delta
derivative is rd-continuous.  The total extension `deltaDerivativeTotal` is
used to view the derivative, which is naturally defined on `T^κ`, as a
function on all of `T`; its values outside `T^κ` do not affect rd-continuity. -/
def C_rd_one (T : TimeScale) : Set (T.carrier → ℝ) :=
  {f | IsDeltaDifferentiableOnKappa T f ∧
    IsRdContinuous T (deltaDerivativeTotal T f)}

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -232, col 8:
declaration uses `sorry`

warning at line -147, col 8:
declaration uses `sorry`

warning at line -124, col 8:
declaration uses `sorry`

warning at line -101, col 8:
declaration uses `sorry`
```

</details>
