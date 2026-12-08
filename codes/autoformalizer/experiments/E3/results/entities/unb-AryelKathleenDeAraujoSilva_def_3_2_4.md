# unb-AryelKathleenDeAraujoSilva_def_3_2_4

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 5 |
| PDF page / label / title | 78 / 3.2.4 / — |
| section | 3.2 Floquet Theory |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (missing hypothesis) |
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
Let $\Phi$ be a fundamental matrix for (3.1) and $t_{0} \in \mathbb{T}$. The eigenvalues of

$$
\nu^{\Delta}\left(t_{0}\right) \Phi^{-1}\left(t_{0}\right) \Phi\left(\nu\left(t_{0}\right)\right)
$$

are called the Floquet multipliers of (3.4).
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
A fundamental matrix for (3.1) is a nonsingular matrix-valued solution of x^Δ=A(t)x.
(3.1) denotes the Floquet isolated equation x^Δ(t)=A(t)x(t) on the isolated time scale T.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has eigenvalues and matrices, but it lacks time-scale calculus notions such as fundamental matrices, delta derivatives, and the forward jump operator needed to define Floquet multipliers.

LeanSearch top hits: `Module.End.Eigenvalues`, `Matrix.charpoly`, `Module.End.HasEigenvalue`, `Module.End.HasEigenvector`, `Matrix.IsHermitian.eigenvalues₀`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.02925 |

### Final Lean code

```lean
namespace TimeScale

/-- The monodromy matrix associated with a matrix-valued function `Φ` and a
point `t₀`, namely
`ν^Δ(t₀) Φ(t₀)⁻¹ Φ(ν(t₀))`, where `ν = σ^ω`. -/
noncomputable def floquetMonodromyMatrix
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (Φ : T.carrier → Matrix n n ℝ) (t0 : T.carrier) : Matrix n n ℝ :=
  (T.mu (iteratedShift T ω t0) / T.mu t0) •
    (Φ t0)⁻¹ * Φ (iteratedShift T ω t0)

/-- The Floquet multipliers of the isolated Floquet equation
`x^Δ(t) = A(t) x(t)`: the complex eigenvalues of the monodromy matrix
`ν^Δ(t₀) Φ(t₀)⁻¹ Φ(ν(t₀))`, where `Φ` is a fundamental matrix and
`ν = σ^ω`. -/
noncomputable def floquetMultipliers
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (Φ : T.carrier → Matrix n n ℝ) (t0 : T.carrier) : Set ℂ :=
  spectrum ℂ ((floquetMonodromyMatrix T ω Φ t0).map Complex.ofReal)

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: missing hypothesis

Lean back-translated to English by Haiku:

```markdown
## Translation

**Setting.** Let $\mathbb{T}$ be a time scale, with forward jump operator $\sigma$ and graininess $\mu(t) = \sigma(t) - t$. For $\omega \in \mathbb{N}$, let $\sigma^\omega$ denote the $\omega$-fold iterate of $\sigma$, and write $\nu = \sigma^\omega$. Let $n$ be a finite type with decidable equality, and let $\Phi : \mathbb{T} \to \mathbb{R}^{n \times n}$ be a matrix-valued function on $\mathbb{T}$.

**Definition 1 (Floquet monodromy matrix).** For $t_0 \in \mathbb{T}$, define

$$
M_{\omega}(t_0) \;=\; \frac{\mu(\sigma^\omega(t_0))}{\mu(t_0)}\,\Phi(t_0)^{-1}\,\Phi(\sigma^\omega(t_0)) \;\in\; \mathbb{R}^{n \times n}.
$$

Here the scalar factor is the real number $\mu(\sigma^\omega(t_0))/\mu(t_0)$, the product $\Phi(t_0)^{-1}\Phi(\sigma^\omega(t_0))$ is matrix multiplication, and the scalar multiplies the matrix entrywise. The docstring describes this as $\nu^\Delta(t_0)\,\Phi(t_0)^{-1}\Phi(\nu(t_0))$, where $\nu = \sigma^\omega$.

**Definition 2 (Floquet multipliers).** For $t_0 \in \mathbb{T}$, the Floquet multiplier set is

$$
\operatorname{Floquet}_\omega(t_0) \;=\; \sigma_{\mathbb{C}}\big(M_{\omega}(t_0)\big) \;\subseteq\; \mathbb{C},
$$

where $\sigma_{\mathbb{C}}(\cdot)$ is the spectrum over $\mathbb{C}$. That is, $M_{\omega}(t_0)$ is viewed as a complex matrix via the entrywise inclusion $\mathbb{R} \hookrightarrow \mathbb{C}$, and the set consists of all $\lambda \in \mathbb{C}$ such that $\lambda I - M_{\omega}(t_0)$ is not invertible over $\mathbb{C}$. Equivalently, it is the set of complex roots of $\det(\lambda I - M_{\omega}(t_0)) = 0$, i.e. the complex eigenvalues of the monodromy matrix. The docstring describes these as the Floquet multipliers of the isolated Floquet equation $x^\Delta(t) = A(t)x(t)$, where $\Phi$ is a fundamental matrix and $\nu = \sigma^\omega$.

## Conventions to be aware of

The Lean definitions use Lean's conventions for real division and matrix inversion, so the statement matches the mathematical one only where these are well-defined:

- Division by $\mu(t_0)$ is the field division in $\mathbb{R}$. If $\mu(t_0) = 0$, Lean returns $0$ for the quotient, which is not the usual mathematical convention.
- $(\Phi(t_0))^{-1}$ is Lean's `Matrix.inv`. This is the true inverse when $\Phi(t_0)$ is invertible. If it is not invertible, Lean returns a junk value rather than signaling an error. The intended setting is that $\Phi$ is a fundamental matrix, so $\Phi(t_0)$ is invertible.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A assumes $\Phi$ is a fundamental matrix for (3.1), and Statement B drops that hypothesis. Statement B also replaces $\nu^\Delta(t_0)$ with the ratio $\mu(\sigma^\omega(t_0))/\mu(t_0)$, which agrees with the derivative only when $\mu(t_0) \neq 0$. At right-dense $t_0$ the Lean quotient returns $0$, which can differ from the true derivative. The eigenvalue/spectrum part matches.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- The monodromy matrix associated with a matrix-valued function `Φ` and a
point `t₀`, namely
`ν^Δ(t₀) Φ(t₀)⁻¹ Φ(ν(t₀))`, where `ν = σ^ω`. -/
noncomputable def floquetMonodromyMatrix
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (Φ : T.carrier → Matrix n n ℝ) (t0 : T.carrier) : Matrix n n ℝ :=
  (T.mu (iteratedShift T ω t0) / T.mu t0) •
    (Φ t0)⁻¹ * Φ (iteratedShift T ω t0)

/-- The Floquet multipliers of the isolated Floquet equation
`x^Δ(t) = A(t) x(t)`: the complex eigenvalues of the monodromy matrix
`ν^Δ(t₀) Φ(t₀)⁻¹ Φ(ν(t₀))`, where `Φ` is a fundamental matrix and
`ν = σ^ω`. -/
noncomputable def floquetMultipliers
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (Φ : T.carrier → Matrix n n ℝ) (t0 : T.carrier) : Set ℂ :=
  spectrum ℂ ((floquetMonodromyMatrix T ω Φ t0).map Complex.ofReal)

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -2115, col 8:
declaration uses `sorry`

warning at line -2030, col 8:
declaration uses `sorry`

warning at line -2007, col 8:
declaration uses `sorry`

warning at line -1984, col 8:
declaration uses `sorry`

warning at line -1855, col 8:
declaration uses `sorry`

warning at line -1816, col 8:
declaration uses `sorry`

warning at line -1800, col 8:
declaration uses `sorry`

warning at line -1772, col 8:
declaration uses `sorry`

warning at line -1723, col 8:
declaration uses `sorry`

warning at line -1713, col 8:
declaration uses `sorry`

warning at line -1699, col 8:
declaration uses `sorry`

warning at line -1685, col 8:
declaration uses `sorry`

warning at line -1627, col 8:
declaration uses `sorry`

warning at line -1514, col 8:
declaration uses `sorry`

warning at line -1497, col 8:
declaration uses `sorry`

warning at line -1477, col 8:
declaration uses `sorry`

warning at line -1450, col 8:
declaration uses `sorry`

warning at line -1427, col 8:
declaration uses `sorry`

warning at line -1347, col 8:
declaration uses `sorry`

warning at line -1327, col 8:
declaration uses `sorry`

warning at line -1283, col 8:
declaration uses `sorry`

warning at line -1231, col 8:
declaration uses `sorry`

warning at line -1213, col 8:
declaration uses `sorry`

warning at line -1169, col 8:
declaration uses `sorry`

warning at line -1144, col 8:
declaration uses `sorry`

warning at line -1086, col 8:
declaration uses `sorry`

warning at line -1074, col 8:
declaration uses `sorry`

warning at line -998, col 8:
declaration uses `sorry`

warning at line -934, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -920, col 8:
declaration uses `sorry`

warning at line -870, col 8:
declaration uses `sorry`

warning at line -828, col 8:
declaration uses `sorry`

warning at line -778, col 8:
declaration uses `sorry`

warning at line -713, col 8:
declaration uses `sorry`

warning at line -697, col 8:
declaration uses `sorry`

warning at line -681, col 8:
declaration uses `sorry`

warning at line -657, col 8:
declaration uses `sorry`

warning at line -637, col 8:
declaration uses `sorry`

warning at line -614, col 8:
declaration uses `sorry`

warning at line -577, col 8:
declaration uses `sorry`

warning at line -565, col 8:
declaration uses `sorry`

warning at line -548, col 8:
declaration uses `sorry`

warning at line -531, col 8:
declaration uses `sorry`

warning at line -512, col 8:
declaration uses `sorry`

warning at line -498, col 8:
declaration uses `sorry`

warning at line -478, col 8:
declaration uses `sorry`

warning at line -461, col 8:
declaration uses `sorry`

warning at line -439, col 8:
declaration uses `sorry`

warning at line -411, col 8:
declaration uses `sorry`

warning at line -387, col 8:
declaration uses `sorry`

warning at line -266, col 8:
declaration uses `sorry`

warning at line -121, col 8:
declaration uses `sorry`

warning at line -104, col 8:
declaration uses `sorry`

warning at line -85, col 8:
declaration uses `sorry`

warning at line -59, col 8:
declaration uses `sorry`

warning at line -26, col 8:
declaration uses `sorry`
```

- loogle `Matrix.HasEigenvalue` → (no hits) · error: unknown identifier 'Matrix.HasEigenvalue'

- leansearch `eigenvalues of a matrix as a set` → `Module.End.Eigenvalues`, `Matrix.instFiniteSpectrum`, `Module.End.hasEigenvalue_iff_mem_spectrum`, `Module.End.finite_spectrum`, `Matrix.finite_spectrum`, `Module.End.instInhabitedEigenvaluesOfIsAlgClosedOfFiniteDimensionalOfNontrivial`, `Matrix.IsHermitian.eigenvalues`, `Matrix.IsHermitian.eigenvalues₀` (dropped 1)

- loogle `spectrum _ (Matrix _ _ _)` → (no hits)

- leansearch `Matrix spectrum eigenvalues complexification real matrix` → `Matrix.IsHermitian.spectrum_eq_image_range`, `Matrix.finite_real_spectrum`, `IsSelfAdjoint.coe_mem_spectrum_complex`, `Module.End.hasEigenvalue_iff_mem_spectrum`, `Matrix.IsHermitian.spectrum_real_eq_range_eigenvalues`, `Matrix.IsHermitian.eigenvalues_mem_spectrum_real`, `Matrix.mem_spectrum_iff_isRoot_charpoly`, `IsSelfAdjoint.val_re_map_spectrum` (dropped 1)

- loogle `Matrix.map Complex.ofReal` → `Matrix.map_id`, `Matrix.map_id'`, `Matrix.map_involutive`, `Matrix.map_apply`, `Matrix.map_injective`, `Matrix.col_map`, `Matrix.row_map`, `Matrix.transpose_map`

- loogle `Matrix.charpoly_map` → `Matrix.charpoly_map`

- leansearch `real matrix complex eigenvalues map complex ofReal spectrum` → `IsSelfAdjoint.val_re_map_spectrum`, `IsSelfAdjoint.coe_mem_spectrum_complex`, `SpectrumRestricts.real_iff`, `Matrix.IsHermitian.spectrum_eq_image_range`, `Matrix.finite_real_spectrum`, `LinearMap.spectrum_toMatrix`, `IsSelfAdjoint.mem_spectrum_eq_re`, `selfAdjoint.val_re_map_spectrum` (dropped 1)

- loogle `Complex.ofReal` → `Complex.ofReal`, `Complex.ofReal_injective`, `Complex.ofReal_re`, `Complex.ofReal_im`, `Complex.ofReal_intCast`, `Complex.ofReal_natCast`, `Complex.ofReal_nnratCast`, `Complex.ofReal_ratCast`

</details>
