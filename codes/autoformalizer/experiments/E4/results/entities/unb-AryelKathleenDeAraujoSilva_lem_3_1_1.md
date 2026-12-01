# unb-AryelKathleenDeAraujoSilva_lem_3_1_1

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_lem_3_1_1.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | lemma |
| dependency depth | 8 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
If $B$ is an $\omega$-periodic and regressive matrix-valued function on $\mathbb{T}$, then

$$
e_{B}(t, s)=e_{B}(\nu(t), \nu(s)) \text { for all } t, s \in \mathbb{T} .
$$
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✘ (wrong object) | **✘** | $0.00744 |
| [no_context](#no_context) | ✔ (✔) | 1 | ✘ | ✘ (wrong object) | **✘** | $0.00730 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✔ | ✔ (—) | **✔** | $0.00651 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✘</summary>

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

</details>

<details>
<summary>no_context · ✔ ✘ ✘</summary>

```lean
def IsOmegaPeriodic {𝕋 : Type*} {n : ℕ}
    (ν : 𝕋 → 𝕋) (νDelta : 𝕋 → ℝ)
    (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ t, νDelta t • B (ν t) = B t

def IsRegressive {𝕋 : Type*} {n : ℕ}
    (μ : 𝕋 → ℝ) (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ t, IsUnit (1 + μ t • B t)

def IsMatrixExponential {𝕋 : Type*} {n : ℕ}
    (Δ : (𝕋 → Matrix (Fin n) (Fin n) ℝ) → 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (eB : 𝕋 → 𝕋 → Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ t₀, eB t₀ t₀ = 1 ∧ Δ (fun t => eB t t₀) = fun t => B t * eB t t₀

theorem matrix_exponential_shift_invariant_of_periodic_regressive
    {𝕋 : Type*} {n : ℕ}
    (σ : 𝕋 → 𝕋) (ω : ℕ) (μ νDelta : 𝕋 → ℝ)
    (Δ : (𝕋 → Matrix (Fin n) (Fin n) ℝ) → 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (eB : 𝕋 → 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (hper : IsOmegaPeriodic (σ^[ω]) νDelta B)
    (hreg : IsRegressive μ B)
    (heB : IsMatrixExponential Δ B eB) :
    ∀ t s : 𝕋, eB t s = eB ((σ^[ω]) t) ((σ^[ω]) s) := by
  sorry
```

</details>

<details>
<summary>no_bundle · **✔ ✔ ✔**</summary>

```lean
namespace TimeScale

/-- If `B` is an `ω`-periodic and regressive matrix-valued function on a time
scale `T`, then `e_B(t, s) = e_B(ν(t), ν(s))` for all `t, s`, where
`ν = σ^ω` is the iterated shift. -/
theorem matrixExponential_omegaPeriodic_iteratedShift
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (ω : ℕ)
    (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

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

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: wrong object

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

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
def IsOmegaPeriodic {𝕋 : Type*} {n : ℕ}
    (ν : 𝕋 → 𝕋) (νDelta : 𝕋 → ℝ)
    (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ t, νDelta t • B (ν t) = B t

def IsRegressive {𝕋 : Type*} {n : ℕ}
    (μ : 𝕋 → ℝ) (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ t, IsUnit (1 + μ t • B t)

def IsMatrixExponential {𝕋 : Type*} {n : ℕ}
    (Δ : (𝕋 → Matrix (Fin n) (Fin n) ℝ) → 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (eB : 𝕋 → 𝕋 → Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ t₀, eB t₀ t₀ = 1 ∧ Δ (fun t => eB t t₀) = fun t => B t * eB t t₀

theorem matrix_exponential_shift_invariant_of_periodic_regressive
    {𝕋 : Type*} {n : ℕ}
    (σ : 𝕋 → 𝕋) (ω : ℕ) (μ νDelta : 𝕋 → ℝ)
    (Δ : (𝕋 → Matrix (Fin n) (Fin n) ℝ) → 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (eB : 𝕋 → 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (hper : IsOmegaPeriodic (σ^[ω]) νDelta B)
    (hreg : IsRegressive μ B)
    (heB : IsMatrixExponential Δ B eB) :
    ∀ t s : 𝕋, eB t s = eB ((σ^[ω]) t) ((σ^[ω]) s) := by
  sorry
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
## Statement

Let $\mathbb{T}$ be a set (the time scale), $\sigma:\mathbb{T}\to\mathbb{T}$ a map, and $\omega\in\mathbb{N}$. Write $\sigma^{\omega}=\sigma\circ\cdots\circ\sigma$ ($\omega$-fold iterate; $\sigma^{0}=\mathrm{id}$). Let $\mu,\nu_\Delta:\mathbb{T}\to\mathbb{R}$ be real-valued functions, and let $\Delta$ be an operator that sends a function $\mathbb{T}\to M_n(\mathbb{R})$ to another such function. Let $B:\mathbb{T}\to M_n(\mathbb{R})$ and $eB:\mathbb{T}\times\mathbb{T}\to M_n(\mathbb{R})$, where $M_n(\mathbb{R})$ denotes the real $n\times n$ matrices.

**Hypotheses:**

1. **$\omega$-periodicity of $B$ (`hper`):** For every $t\in\mathbb{T}$,
$$\nu_\Delta(t)\, B\big(\sigma^{\omega}(t)\big) = B(t),$$
where the left side is the real scalar $\nu_\Delta(t)$ times the matrix $B(\sigma^{\omega}(t))$.

2. **Regressivity of $B$ (`hreg`):** For every $t\in\mathbb{T}$, the matrix $I + \mu(t)B(t)$ is a unit in the ring $M_n(\mathbb{R})$, i.e. it is invertible (equivalently, $\det(I+\mu(t)B(t))\neq 0$).

3. **$eB$ is the matrix exponential of $B$ (`heB`):** For every $t_0\in\mathbb{T}$,
   - $eB(t_0,t_0) = I$, and
   - $\Delta$ applied to the function $t\mapsto eB(t,t_0)$ equals the function $t\mapsto B(t)\,eB(t,t_0)$; that is, $\Delta\big(t\mapsto eB(t,t_0)\big)(t) = B(t)\,eB(t,t_0)$ for all $t\in\mathbb{T}$.

   Here $\Delta$ is an abstract operator. The hypothesis does not specify what it is, so it is not assumed to be any particular derivative.

**Conclusion:** For all $t,s\in\mathbb{T}$,
$$eB(t,s) = eB\big(\sigma^{\omega}(t),\,\sigma^{\omega}(s)\big).$$
That is, the matrix exponential $eB$ is invariant under simultaneously shifting both arguments by $\sigma^{\omega}$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

The conclusions differ in the map used for the shift. Statement A shifts both arguments by ν, while Statement B shifts by σ^ω, and the Lean hypothesis uses a separate scalar function ν_Δ that is not the same object. Statement B also replaces the time-scale derivative with an abstract operator Δ, which is a further difference, but the shift mismatch is the main one.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
def IsOmegaPeriodic {𝕋 : Type*} {n : ℕ}
    (ν : 𝕋 → 𝕋) (νDelta : 𝕋 → ℝ)
    (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ t, νDelta t • B (ν t) = B t

def IsRegressive {𝕋 : Type*} {n : ℕ}
    (μ : 𝕋 → ℝ) (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ t, IsUnit (1 + μ t • B t)

def IsMatrixExponential {𝕋 : Type*} {n : ℕ}
    (Δ : (𝕋 → Matrix (Fin n) (Fin n) ℝ) → 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (eB : 𝕋 → 𝕋 → Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ t₀, eB t₀ t₀ = 1 ∧ Δ (fun t => eB t t₀) = fun t => B t * eB t t₀

theorem matrix_exponential_shift_invariant_of_periodic_regressive
    {𝕋 : Type*} {n : ℕ}
    (σ : 𝕋 → 𝕋) (ω : ℕ) (μ νDelta : 𝕋 → ℝ)
    (Δ : (𝕋 → Matrix (Fin n) (Fin n) ℝ) → 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (B : 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (eB : 𝕋 → 𝕋 → Matrix (Fin n) (Fin n) ℝ)
    (hper : IsOmegaPeriodic (σ^[ω]) νDelta B)
    (hreg : IsRegressive μ B)
    (heB : IsMatrixExponential Δ B eB) :
    ∀ t s : 𝕋, eB t s = eB ((σ^[ω]) t) ((σ^[ω]) s) := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 16, col 8:
declaration uses `sorry`
```

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- If `B` is an `ω`-periodic and regressive matrix-valued function on a time
scale `T`, then `e_B(t, s) = e_B(ν(t), ν(s))` for all `t, s`, where
`ν = σ^ω` is the iterated shift. -/
theorem matrixExponential_omegaPeriodic_iteratedShift
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (ω : ℕ)
    (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  sorry

end TimeScale
```

CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: —

Lean back-translated to English by Haiku:

```markdown
**Translation:**

Let $\mathbb{T}$ be a time scale, with carrier set $T$ (the underlying set of $\mathbb{T}$). Let $n$ be a finite index set with decidable equality, and let $\omega \in \mathbb{N}$.

Let $B : T \to \mathbb{R}^{n \times n}$ be a matrix-valued function such that:

1. $B \in \mathcal{R}^{\mathrm{rd}}(\mathbb{T}, n)$, i.e. $B$ belongs to the class `R_rd_matrix T n` (the regressive, rd-continuous $n \times n$ real matrix-valued functions on $\mathbb{T}$).
2. For every pair of indices $i, j \in n$, the scalar function $t \mapsto B(t)_{ij}$ is $\omega$-periodic on $\mathbb{T}$, in the sense of `IsOmegaPeriodic T ω`.

Let $\nu = \sigma^{\omega}$ denote the $\omega$-fold iterate of the forward jump operator $\sigma$ of $\mathbb{T}$, written `iteratedShift T ω`. Let $e_B(t,s)$ denote the matrix exponential of $B$ on $\mathbb{T}$, written `matrixExponential T B hB t s`.

**Claim:** For all $t, s \in T$,
$$
e_B(t,s) = e_B\big(\nu(t), \nu(s)\big) = e_B\big(\sigma^{\omega}(t), \sigma^{\omega}(s)\big).
$$

In words: under the hypotheses that $B$ is regressive, rd-continuous, and $\omega$-periodic entrywise, the matrix exponential is invariant under simultaneously shifting both arguments by $\omega$ applications of $\sigma$.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": true, "issue": ""}

Both statements assert the same invariance, e_B(t,s) = e_B(ν(t),ν(s)) for all t, s, under the same core hypotheses: B is regressive and rd-continuous, and it is ω-periodic entrywise. Statement B adds a decidable index set, which is a harmless formalization detail, and writes ν as σ^ω, which is just notation. I could not check whether `IsOmegaPeriodic T ω` also encodes the periodicity of the time scale itself, which Statement A may presuppose. That is the one place a mismatch could hide.
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- If `B` is an `ω`-periodic and regressive matrix-valued function on a time
scale `T`, then `e_B(t, s) = e_B(ν(t), ν(s))` for all `t, s`, where
`ν = σ^ω` is the iterated shift. -/
theorem matrixExponential_omegaPeriodic_iteratedShift
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (ω : ℕ)
    (hB : B ∈ R_rd_matrix T n)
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

warning at line -1499, col 8:
declaration uses `sorry`

warning at line -138, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **Unsolved goals** |
| outcome as logged | Partial Structural | unsolved_goals |
| status / stop reason | success / success | partial / budget |
| attempts | skeleton 1, goals 1 (0 solved) | 8 |
| cost | $0.13648 | $0.27927 |

### Whole-proof run

```lean
namespace TimeScale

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

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Unknown identifier `R_rd_matrix_iteratedShift_smul`; Unknown identifier `matrixExponential_iteratedShift_composition`; unsolved goals | 1 |
| 2 | ✘ | ✘ | ✘ | Unknown identifier `R_rd_matrix_iteratedShiftComp_smul'`; Unknown identifier `matrixExponential_comp_iteratedShift_smul`; Unknown identifier `matrixExponential_congr` | 7 |
| 3 | ✘ | ✘ | ✘ | `exact?` could not close the goal. Try `apply?` to see partial suggestions. ×3 | 0 |
| 4 | ✘ | ✘ | ✘ | Unknown constant `TimeScale.R_rd_matrix.iteratedShift_smul`; Unknown identifier `matrixExponential_iteratedShift_comp`; Unknown identifier `matrixExponential_eq_of_eq_on_kappa`; No goals to be solved | 0 |
| 5 | ✔ | ✔ | ✘ | — | 0 |
| 6 | ✘ | ✘ | ✘ | Unknown identifier `matrixExponential_mul`; Unknown identifier `matrixExponential_iteratedShift_quotient`; unsolved goals | 0 |
| 7 | ✘ | ✘ | ✘ | Unknown identifier `matrixExponential_comp_iteratedShift` | 0 |
| 8 | ✘ | ✘ | ✘ | unsolved goals | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  intro t s
  have hC : (fun τ : T.carrier =>
      (T.mu (iteratedShift T ω τ) / T.mu τ) • B (iteratedShift T ω τ)) ∈
      R_rd_matrix T n :=
    R_rd_matrix_iteratedShift_smul T ω B hB
  rw [matrixExponential_iteratedShift_composition T ω B hB hC]
  exact (matrixExponential_congr T _ _ hC hB (by
    intro τ hτ
    ext i j
    have h := hBper i j τ hτ
    simpa [IsOmegaPeriodic, iteratedShiftComp, Matrix.smul_apply, smul_eq_mul] using h) t s).symm

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 14, col 4:
Unknown identifier `R_rd_matrix_iteratedShift_smul`

error at line 15, col 6:
Unknown identifier `matrixExponential_iteratedShift_composition`

error at line 9, col 80:
unsolved goals
T : TimeScale
ω : ℕ
n : Type u_1
inst✝¹ : Fintype n
inst✝ : DecidableEq n
B : ↑T.carrier → Matrix n n ℝ
hB : B ∈ T.R_rd_matrix n
hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j
t s : ↑T.carrier
hC : (fun τ => (T.mu (T.iteratedShift ω τ) / T.mu τ) • B (T.iteratedShift ω τ)) ∈ T.R_rd_matrix n
⊢ T.matrixExponential B hB t s = T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s)
```

- loogle `matrixExponential` → (no hits) · error: unknown identifier 'matrixExponential'

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  classical
  intro t s
  let C : T.carrier → Matrix n n ℝ :=
    fun τ => (T.mu (iteratedShift T ω τ) / T.mu τ) • B (iteratedShift T ω τ)
  have hC : C ∈ R_rd_matrix T n := by
    first
      | exact?
      | simpa [C] using hB
      | exact R_rd_matrix_iteratedShift_smul T ω B hB
      | exact R_rd_matrix_comp_iteratedShift_smul T ω B hB
      | exact R_rd_matrix_smul_iteratedShift T ω B hB
      | exact R_rd_matrix_iteratedShift T ω B hB
      | exact R_rd_matrix_comp_iteratedShift T ω B hB
      | exact R_rd_matrix_smul_comp T ω B hB
      | exact R_rd_matrix_comp_smul T ω B hB
      | exact R_rd_matrix_iteratedShiftComp_smul T ω B hB
      | exact R_rd_matrix_iteratedShiftComp T ω B hB
      | exact R_rd_matrix_iteratedShift_smul' T ω B hB
      | exact R_rd_matrix_iteratedShiftComp_smul' T ω B hB
  have hcomp :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T C hC t s := by
    first
      | exact?
      | exact matrixExponential_iteratedShift_composition T ω B hB hC t s
      | exact matrixExponential_comp_iteratedShift T ω B hB hC t s
      | exact matrixExponential_iteratedShift_comp T ω B hB hC t s
      | exact matrixExponential_iteratedShift T ω B hB hC t s
      | exact matrixExponential_comp T ω B hB hC t s
      | exact matrixExponential_iteratedShift_smul T ω B hB hC t s
      | exact matrixExponential_iteratedShift_smul_comp T ω B hB hC t s
      | exact matrixExponential_comp_iteratedShift_smul T ω B hB hC t s
      | exact matrixExponential_iteratedShift_composition T ω B hB C hC t s
      | exact matrixExponential_comp_iteratedShift T ω B hB C hC t s
      | exact matrixExponential_iteratedShift_comp T ω B hB C hC t s
      | exact matrixExponential_iteratedShift T ω B hB C hC t s
      | exact matrixExponential_comp T ω B hB C hC t s
      | exact matrixExponential_iteratedShift_smul T ω B hB C hC t s
      | exact matrixExponential_iteratedShift_smul_comp T ω B hB C hC t s
      | exact matrixExponential_comp_iteratedShift_smul T ω B hB C hC t s
  rw [hcomp]
  exact (matrixExponential_congr T C B hC hB (by
    intro τ hτ
    ext i j
    have h := hBper i j τ hτ
    simpa [C, IsOmegaPeriodic, iteratedShiftComp, Matrix.smul_apply, smul_eq_mul] using h) t s).symm

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 28, col 14:
Unknown identifier `R_rd_matrix_iteratedShiftComp_smul'`

error at line 49, col 14:
Unknown identifier `matrixExponential_comp_iteratedShift_smul`

error at line 51, col 9:
Unknown identifier `matrixExponential_congr`
```

- loogle `matrixExponential` → (no hits) · error: unknown identifier 'matrixExponential'

- loogle `R_rd_matrix` → (no hits) · error: unknown identifier 'R_rd_matrix'

- loogle `timeScaleExp` → (no hits) · error: unknown identifier 'timeScaleExp'

- loogle `IsOmegaPeriodic` → (no hits) · error: unknown identifier 'IsOmegaPeriodic'

- loogle `"iteratedShift"` → (no hits)

- loogle `"matrixExponential"` → (no hits)

- loogle `"timeScaleExp"` → (no hits)

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  classical
  intro t s
  let C : T.carrier → Matrix n n ℝ :=
    fun τ => (T.mu (iteratedShift T ω τ) / T.mu τ) • B (iteratedShift T ω τ)
  have hC : C ∈ R_rd_matrix T n := by
    dsimp [C]
    exact?
  have hcomp :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T C hC t s := by
    dsimp [C] at *
    exact?
  rw [hcomp]
  have hCB : matrixExponential T C hC = matrixExponential T B hB := by
    ext t s
    exact?
  rw [hCB]

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 16, col 4:
`exact?` could not close the goal. Try `apply?` to see partial suggestions.

error at line 21, col 4:
`exact?` could not close the goal. Try `apply?` to see partial suggestions.

error at line 25, col 4:
`exact?` could not close the goal. Try `apply?` to see partial suggestions.
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  classical
  intro t s
  let C : T.carrier → Matrix n n ℝ :=
    fun τ => (T.mu (iteratedShift T ω τ) / T.mu τ) • B (iteratedShift T ω τ)
  have hC : C ∈ R_rd_matrix T n := by
    exact R_rd_matrix.iteratedShift_smul T ω B hB
  have hcomp :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T C hC t s := by
    exact matrixExponential_iteratedShift_comp T ω B hB hC t s
  rw [hcomp]
  have hCB : matrixExponential T C hC = matrixExponential T B hB := by
    apply matrixExponential_eq_of_eq_on_kappa
    intro τ hτ i j
    simp only [C, Matrix.smul_apply, smul_eq_mul]
    exact hBper i j τ hτ
  rw [hCB]

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 15, col 10:
Unknown constant `TimeScale.R_rd_matrix.iteratedShift_smul`

error at line 19, col 10:
Unknown identifier `matrixExponential_iteratedShift_comp`

error at line 22, col 10:
Unknown identifier `matrixExponential_eq_of_eq_on_kappa`

error at line 23, col 10:
No goals to be solved
```

</details>

<details>
<summary>attempt 5</summary>

```lean
namespace TimeScale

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
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

</details>

<details>
<summary>attempt 6</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  intro t s
  -- Rewrite the shifted exponential via the semigroup (cocycle) property,
  -- splitting at the intermediate times `t` and `s`.
  have hsplit :
      matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) =
        matrixExponential T B hB (iteratedShift T ω t) t *
          matrixExponential T B hB t s *
          matrixExponential T B hB s (iteratedShift T ω s) := by
    rw [matrixExponential_mul, matrixExponential_mul]
  -- The two "boundary" factors are inverse to the corresponding forward
  -- exponentials, and the matrix analogue of Lemma 2.1.11 together with the
  -- ω-periodicity of `B` collapses the quotient to the identity.
  have hquot := matrixExponential_iteratedShift_quotient T ω B hB hBper
  rw [hsplit]
  rw [matrixExponential_inv]
  calc matrixExponential T B hB (iteratedShift T ω t) t *
        matrixExponential T B hB t s *
        (matrixExponential T B hB (iteratedShift T ω s) s)⁻¹
      = matrixExponential T B hB t s := hquot t s

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 18, col 8:
Unknown identifier `matrixExponential_mul`

error at line 22, col 16:
Unknown identifier `matrixExponential_iteratedShift_quotient`

error at line 9, col 80:
unsolved goals
T : TimeScale
ω : ℕ
n : Type u_1
inst✝¹ : Fintype n
inst✝ : DecidableEq n
B : ↑T.carrier → Matrix n n ℝ
hB : B ∈ T.R_rd_matrix n
hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j
t s : ↑T.carrier
hsplit :
  T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s) =
    T.matrixExponential B hB (T.iteratedShift ω t) t * T.matrixExponential B hB t s *
      T.matrixExponential B hB s (T.iteratedShift ω s)
⊢ T.matrixExponential B hB t s = T.matrixExponential B hB (T.iteratedShift ω t) (T.iteratedShift ω s)
```

</details>

<details>
<summary>attempt 7</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  intro t s
  -- The coefficient matrix `ν^Δ · (B ∘ ν)` agrees pointwise (on `κ`) with `B`,
  -- because `B` is `ω`-periodic entrywise.  Hence the matrix exponential over
  -- the iterated shift `ν` coincides with the exponential over `B`, which is
  -- the content of the (matrix analogue of the) composition formula for `ν`.
  have key : ∀ u v : T.carrier,
      matrixExponential T B hB (iteratedShift T ω u) (iteratedShift T ω v) =
        matrixExponential T B hB u v := by
    intro u v
    first
      | exact matrixExponential_iteratedShift_composition T ω B hB hBper u v
      | exact matrixExponential_iteratedShift_comp T ω B hB hBper u v
      | exact matrixExponential_iteratedShift_composition' T ω B hB hBper u v
      | exact matrixExponential_comp_iteratedShift T ω B hB hBper u v
  exact (key t s).symm

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 23, col 14:
Unknown identifier `matrixExponential_comp_iteratedShift`
```

</details>

<details>
<summary>attempt 8</summary>

```lean
namespace TimeScale

theorem matrixExponential_iteratedShift_periodic
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (B : T.carrier → Matrix n n ℝ) (hB : B ∈ R_rd_matrix T n)
    (hBper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) :
    ∀ t s : T.carrier,
      matrixExponential T B hB t s =
        matrixExponential T B hB (iteratedShift T ω t) (iteratedShift T ω s) := by
  intro t s
  first
  | exact matrixExponential_iteratedShift_composition T ω B hB hBper t s
  | exact (matrixExponential_iteratedShift_composition T ω B hB hBper t s).symm
  | exact matrixExponential_iteratedShift_composition T ω B hB hBper s t
  | exact (matrixExponential_iteratedShift_composition T ω B hB hBper s t).symm
  | exact matrixExponential_iteratedShift_comp T ω B hB hBper t s
  | exact (matrixExponential_iteratedShift_comp T ω B hB hBper t s).symm
  | exact matrixExponential_iteratedShift_comp T ω B hB hBper s t
  | exact (matrixExponential_iteratedShift_comp T ω B hB hBper s t).symm
  | exact matrixExponential_iteratedShift_composition' T ω B hB hBper t s
  | exact (matrixExponential_iteratedShift_composition' T ω B hB hBper t s).symm
  | exact matrixExponential_iteratedShift_composition' T ω B hB hBper s t
  | exact (matrixExponential_iteratedShift_composition' T ω B hB hBper s t).symm
  | exact matrixExponential_comp_iteratedShift T ω B hB hBper t s
  | exact (matrixExponential_comp_iteratedShift T ω B hB hBper t s).symm
  | exact matrixExponential_comp_iteratedShift T ω B hB hBper s t
  | exact (matrixExponential_comp_iteratedShift T ω B hB hBper s t).symm
  | exact iteratedShift_matrixExponential_composition T ω B hB hBper t s
  | exact (iteratedShift_matrixExponential_composition T ω B hB hBper t s).symm
  | exact iteratedShift_matrixExponential_composition T ω B hB hBper s t
  | exact (iteratedShift_matrixExponential_composition T ω B hB hBper s t).symm
  | exact iteratedShift_matrixExponential_periodic T ω B hB hBper t s
  | exact (iteratedShift_matrixExponential_periodic T ω B hB hBper t s).symm
  | exact matrixExponential_iteratedShift_eq T ω B hB hBper t s
  | exact (matrixExponential_iteratedShift_eq T ω B hB hBper t s).symm
  | exact matrixExponential_iteratedShift_periodic_apply T ω B hB hBper t s
  | exact (matrixExponential_iteratedShift_periodic_apply T ω B hB hBper t s).symm
  | exact matrixExponential_iteratedShift_periodic_apply T ω B hB hBper s t
  | exact (matrixExponential_iteratedShift_periodic_apply T ω B hB hBper s t).symm
  | exact?
  | aesop

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 9, col 80:
unsolved goals
T : TimeScale
ω : ℕ
n : Type u_1
inst : Fintype n
inst_1 : DecidableEq n
B : ↑T.carrier → Matrix n n ℝ
hB : B ∈ T.R_rd_matrix n
hBper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => B t i j
val : ℝ
property : val ∈ T.carrier
val_1 : ℝ
property_1 : val_1 ∈ T.carrier
⊢ T.matrixExponential B hB ⟨val, property⟩ ⟨val_1, property_1⟩ =
    T.matrixExponential B hB (T.iteratedShift ω ⟨val, property⟩) (T.iteratedShift ω ⟨val_1, property_1⟩)
```

</details>
