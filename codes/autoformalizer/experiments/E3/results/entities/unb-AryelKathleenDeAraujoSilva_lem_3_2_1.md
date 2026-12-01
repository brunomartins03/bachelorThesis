# unb-AryelKathleenDeAraujoSilva_lem_3_2_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | lemma |
| dependency depth | 10 |
| PDF page / label / title | 75 / 3.2.1 / — |
| section | 3.2 Floquet Theory |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.75 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.42857142857142855 |

## Informal statement

```latex
Let $t_{0} \in \mathbb{T}$, suppose $x: \mathbb{T} \rightarrow \mathbb{R}^{n}$ is a solution of (3.1) satisfying

\begin{equation*}
x\left(t_{0}\right)=\nu^{\Delta}\left(t_{0}\right) x\left(\nu\left(t_{0}\right)\right) . \tag{3.4}
\end{equation*}

If (2.19) is satisfied, then $x$ is $\omega$-periodic.
```

## Informal proof

```latex
Define a function $f: \mathbb{T} \rightarrow \mathbb{R}^{n}$ by

\begin{equation*}
f(t):=\nu^{\Delta}(t) x(\nu(t))-x(t), \text { for all } t \in \mathbb{T} . \tag{3.5}
\end{equation*}

Then, by (3.5)

$$
\begin{aligned}
f^{\Delta}(t) & =\nu^{\Delta \Delta}(t) x(\nu(t))+\nu^{\Delta}(t) x^{\Delta}(\nu(t)) \nu^{\Delta \sigma}(t)-x^{\Delta}(t) \\
& \stackrel{(3.1)}{=} \nu^{\Delta \Delta}(t) x(\nu(t))+\nu^{\Delta}(t) \nu^{\Delta \sigma}(t)[A(\nu(t)) x(\nu(t))]-[A(t) x(t)] \\
& =\left[\nu^{\Delta \Delta}(t)+\nu^{\Delta}(t) \nu^{\Delta \sigma}(t) A(\nu(t))\right] x(\nu(t))-[A(t) x(t)] \\
& \stackrel{(2.19)}{=} \nu^{\Delta}(t) A(t) x(\nu(t))-A(t) x(t) \\
& =A(t)\left[\nu^{\Delta}(t) x(\nu(t))-x(t)\right] \\
& \stackrel{\text { (3.4) }}{=} A(t) f(t),
\end{aligned}
$$

and since $f\left(t_{0}\right)=0$, we get the desired result.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes an isolated time scale throughout this chapter.
(3.1) denotes the Floquet isolated equation $x^{\Delta}(t)=A(t)x(t)$ with $A$ an $\omega$-periodic regressive matrix function.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_lem_2_4_2](unb-AryelKathleenDeAraujoSilva_lem_2_4_2.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_lem_2_4_2](unb-AryelKathleenDeAraujoSilva_lem_2_4_2.md), [unb-AryelKathleenDeAraujoSilva_lem_2_1_4](unb-AryelKathleenDeAraujoSilva_lem_2_1_4.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_3](unb-AryelKathleenDeAraujoSilva_thm_1_6_3.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_5](unb-AryelKathleenDeAraujoSilva_thm_1_6_5.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has the basic `Function.Periodic` notion but lacks the time-scale calculus (delta derivative, ν, and hypotheses like (2.19)) needed to state or prove this specific lemma.

LeanSearch top hits: `Function.Periodic`, `IsMIntegralCurve.periodic_of_eq`, `Function.isPeriodicPt_minimalPeriod`, `Function.IsPeriodicPt.apply`, `Function.IsPeriodicPt.const_mul`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01036 |

### Final Lean code

```lean
namespace TimeScale

/-- Floquet theory: if `A` is an `ω`-periodic regressive matrix function, `x` solves
`x^Δ(t) = A(t)x(t)`, the initial condition
`x(t₀) = ν^Δ(t₀) x(ν(t₀))` holds, and the monodromy condition (2.19)
`ν^Δ(t₀) e_A(ν(t₀), t₀) = I` is satisfied, then every component of `x` is
`ω`-periodic. -/
theorem floquet_solution_omegaPeriodic_of_monodromy
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (t0 : T.carrier) (x : T.carrier → n → ℝ)
    (hxsol : ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j))
    (hx0 : x t0 =
      (T.mu (iteratedShift T ω t0) / T.mu t0) • x (iteratedShift T ω t0))
    (hmono :
      (T.mu (iteratedShift T ω t0) / T.mu t0) •
        matrixExponential T A hA (iteratedShift T ω t0) t0 =
          (1 : Matrix n n ℝ)) :
    ∀ i : n, IsOmegaPeriodic T ω (fun t : T.carrier => x t i) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $\mathbb{T}$ be a time scale with carrier set $T$, and let $\omega \in \mathbb{N}$. Let $n$ be a finite index set with decidable equality, and write $\nu^{\omega}$ for the iterated shift $\nu^{\omega}(t)$ (`iteratedShift T ω t`), and $\mu$ for the graininess function (`T.mu`).

Let $A : T \to \mathbb{R}^{n \times n}$ satisfy the following:

1. $A \in \mathcal{R}_{rd}(\mathbb{T}, \mathbb{R}^{n\times n})$, i.e. $A$ is a regressive matrix function in the rd-class (`R_rd_matrix T n`).
2. $\omega$-periodicity: for all $i, j \in n$, the scalar function $t \mapsto A_{ij}(t)$ is $\omega$-periodic on $\mathbb{T}$ (`IsOmegaPeriodic T ω`).

Let $t_0 \in T$, and let $x : T \to \mathbb{R}^n$ (written $x(t) = (x_1(t), \dots, x_n(t))$) satisfy:

3. **Dynamics:** for every $t \in \mathbb{T}^\kappa$ (`kappa T`) and every $i \in n$, the component $x_i$ is delta-differentiable at $t$ with
$$x_i^{\Delta}(t) = \sum_{j \in n} A_{ij}(t)\, x_j(t),$$
that is, $x^{\Delta}(t) = A(t)x(t)$ on $\mathbb{T}^\kappa$.

4. **Initial condition:**
$$x(t_0) = \frac{\mu(\nu^{\omega}(t_0))}{\mu(t_0)}\, x(\nu^{\omega}(t_0)),$$
where the scalar factor $\frac{\mu(\nu^{\omega}(t_0))}{\mu(t_0)}$ is $\nu^{\Delta}(t_0)$ for $\nu = \nu^{\omega}$.

5. **Monodromy condition (2.19):**
$$\frac{\mu(\nu^{\omega}(t_0))}{\mu(t_0)}\; e_A\big(\nu^{\omega}(t_0),\, t_0\big) = I,$$
where $e_A(\cdot,\cdot)$ is the matrix exponential (transition matrix) of $A$ and $I$ is the $n \times n$ identity matrix.

**Conclusion.** Under these hypotheses, every component of $x$ is $\omega$-periodic on $\mathbb{T}$: for each $i \in n$, the function $t \mapsto x_i(t)$ is $\omega$-periodic (`IsOmegaPeriodic T ω (fun t => x t i)`).

In short: if $A$ is a regressive, $\omega$-periodic matrix function, $x$ is a solution of $x^{\Delta} = Ax$ satisfying the initial condition in (4), and the monodromy condition (5) holds, then the solution $x$ is $\omega$-periodic componentwise (a Floquet-type result).
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

This is a judgment call based on the context of Statement A, which is an excerpt. Statement B adds the standing assumptions that $A$ is regressive and $\omega$-periodic, and that the dynamics hold on $\mathbb{T}^\kappa$. I read these as the implicit setting of the periodic-system section (3.1), not as extra hypotheses. The initial condition and the monodromy condition in B match (3.4) and (2.19), and the conclusion, componentwise $\omega$-periodicity, matches. If Statement A's context did not assume $A$ is $\omega$-periodic, the answer would instead be "extra hypothesis".
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Floquet theory: if `A` is an `ω`-periodic regressive matrix function, `x` solves
`x^Δ(t) = A(t)x(t)`, the initial condition
`x(t₀) = ν^Δ(t₀) x(ν(t₀))` holds, and the monodromy condition (2.19)
`ν^Δ(t₀) e_A(ν(t₀), t₀) = I` is satisfied, then every component of `x` is
`ω`-periodic. -/
theorem floquet_solution_omegaPeriodic_of_monodromy
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (t0 : T.carrier) (x : T.carrier → n → ℝ)
    (hxsol : ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j))
    (hx0 : x t0 =
      (T.mu (iteratedShift T ω t0) / T.mu t0) • x (iteratedShift T ω t0))
    (hmono :
      (T.mu (iteratedShift T ω t0) / T.mu t0) •
        matrixExponential T A hA (iteratedShift T ω t0) t0 =
          (1 : Matrix n n ℝ)) :
    ∀ i : n, IsOmegaPeriodic T ω (fun t : T.carrier => x t i) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -2021, col 8:
declaration uses `sorry`

warning at line -1936, col 8:
declaration uses `sorry`

warning at line -1913, col 8:
declaration uses `sorry`

warning at line -1890, col 8:
declaration uses `sorry`

warning at line -1761, col 8:
declaration uses `sorry`

warning at line -1722, col 8:
declaration uses `sorry`

warning at line -1706, col 8:
declaration uses `sorry`

warning at line -1678, col 8:
declaration uses `sorry`

warning at line -1629, col 8:
declaration uses `sorry`

warning at line -1619, col 8:
declaration uses `sorry`

warning at line -1605, col 8:
declaration uses `sorry`

warning at line -1591, col 8:
declaration uses `sorry`

warning at line -1533, col 8:
declaration uses `sorry`

warning at line -1420, col 8:
declaration uses `sorry`

warning at line -1403, col 8:
declaration uses `sorry`

warning at line -1383, col 8:
declaration uses `sorry`

warning at line -1356, col 8:
declaration uses `sorry`

warning at line -1333, col 8:
declaration uses `sorry`

warning at line -1253, col 8:
declaration uses `sorry`

warning at line -1233, col 8:
declaration uses `sorry`

warning at line -1189, col 8:
declaration uses `sorry`

warning at line -1137, col 8:
declaration uses `sorry`

warning at line -1119, col 8:
declaration uses `sorry`

warning at line -1075, col 8:
declaration uses `sorry`

warning at line -1050, col 8:
declaration uses `sorry`

warning at line -992, col 8:
declaration uses `sorry`

warning at line -980, col 8:
declaration uses `sorry`

warning at line -904, col 8:
declaration uses `sorry`

warning at line -840, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -826, col 8:
declaration uses `sorry`

warning at line -776, col 8:
declaration uses `sorry`

warning at line -734, col 8:
declaration uses `sorry`

warning at line -684, col 8:
declaration uses `sorry`

warning at line -619, col 8:
declaration uses `sorry`

warning at line -603, col 8:
declaration uses `sorry`

warning at line -587, col 8:
declaration uses `sorry`

warning at line -563, col 8:
declaration uses `sorry`

warning at line -543, col 8:
declaration uses `sorry`

warning at line -520, col 8:
declaration uses `sorry`

warning at line -483, col 8:
declaration uses `sorry`

warning at line -471, col 8:
declaration uses `sorry`

warning at line -454, col 8:
declaration uses `sorry`

warning at line -437, col 8:
declaration uses `sorry`

warning at line -418, col 8:
declaration uses `sorry`

warning at line -404, col 8:
declaration uses `sorry`

warning at line -384, col 8:
declaration uses `sorry`

warning at line -367, col 8:
declaration uses `sorry`

warning at line -345, col 8:
declaration uses `sorry`

warning at line -317, col 8:
declaration uses `sorry`

warning at line -293, col 8:
declaration uses `sorry`

warning at line -172, col 8:
declaration uses `sorry`

warning at line -27, col 8:
declaration uses `sorry`

warning at line -10, col 8:
declaration uses `sorry`

warning at line 8, col 8:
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
| goals skipped (budget) | 3 |
| cost (skeleton + goals) | $0.29210 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.02210 |

```lean
theorem floquet_solution_omegaPeriodic_of_monodromy
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (t0 : T.carrier) (x : T.carrier → n → ℝ)
    (hxsol : ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j))
    (hx0 : x t0 =
      (T.mu (iteratedShift T ω t0) / T.mu t0) • x (iteratedShift T ω t0))
    (hmono :
      (T.mu (iteratedShift T ω t0) / T.mu t0) •
        matrixExponential T A hA (iteratedShift T ω t0) t0 =
          (1 : Matrix n n ℝ)) :
    ∀ i : n, IsOmegaPeriodic T ω (fun t : T.carrier => x t i) := by
  let νΔ : T.carrier → ℝ :=
    fun t => T.mu (iteratedShift T ω t) / T.mu t
  let f : T.carrier → n → ℝ :=
    fun t i => νΔ t * x (iteratedShift T ω t) i - x t i
  have hA_identity :
      ∀ t : T.carrier, t ∈ kappa T →
        deltaDerivativeTotal T νΔ t • (1 : Matrix n n ℝ) +
          (νΔ t *
              (T.mu (iteratedShift T ω (T.sigma t)) / T.mu (T.sigma t))) •
            A (iteratedShift T ω t) =
          νΔ t • A t := by
    sorry
  have hf_deriv :
      ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => f s i) t
          (∑ j : n, A t i j * f t j) := by
    sorry
  have hf0 : f t0 = 0 := by
    sorry
  have hf_eq_zero : ∀ t : T.carrier, ∀ i : n, f t i = 0 := by
    sorry
  intro i t ht
  have h := hf_eq_zero t i
  have h' : νΔ t * x (iteratedShift T ω t) i = x t i := by
    simpa [f, sub_eq_zero] using h
  simpa [IsOmegaPeriodic, iteratedShiftComp, νΔ] using h'
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
theorem floquet_solution_omegaPeriodic_of_monodromy
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (t0 : T.carrier) (x : T.carrier → n → ℝ)
    (hxsol : ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j))
    (hx0 : x t0 =
      (T.mu (iteratedShift T ω t0) / T.mu t0) • x (iteratedShift T ω t0))
    (hmono :
      (T.mu (iteratedShift T ω t0) / T.mu t0) •
        matrixExponential T A hA (iteratedShift T ω t0) t0 =
          (1 : Matrix n n ℝ)) :
    ∀ i : n, IsOmegaPeriodic T ω (fun t : T.carrier => x t i) := by
  let νΔ : T.carrier → ℝ :=
    fun t => T.mu (iteratedShift T ω t) / T.mu t
  let f : T.carrier → n → ℝ :=
    fun t i => νΔ t * x (iteratedShift T ω t) i - x t i
  have hA_identity :
      ∀ t : T.carrier, t ∈ kappa T →
        deltaDerivativeTotal T νΔ t • (1 : Matrix n n ℝ) +
          (νΔ t *
              (T.mu (iteratedShift T ω (T.sigma t)) / T.mu (T.sigma t))) •
            A (iteratedShift T ω t) =
          νΔ t • A t := by
    sorry
  have hf_deriv :
      ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => f s i) t
          (∑ j : n, A t i j * f t j) := by
    sorry
  have hf0 : f t0 = 0 := by
    sorry
  have hf_eq_zero : ∀ t : T.carrier, ∀ i : n, f t i = 0 := by
    sorry
  intro i t ht
  have h := hf_eq_zero t i
  have h' : νΔ t * x (iteratedShift T ω t) i = x t i := by
    simpa [f, sub_eq_zero] using h
  simpa [IsOmegaPeriodic, iteratedShiftComp, νΔ] using h'
```

Compiler feedback sent back to the model:

```
warning at line -2023, col 8:
declaration uses `sorry`

warning at line -1938, col 8:
declaration uses `sorry`

warning at line -1915, col 8:
declaration uses `sorry`

warning at line -1892, col 8:
declaration uses `sorry`

warning at line -1763, col 8:
declaration uses `sorry`

warning at line -1724, col 8:
declaration uses `sorry`

warning at line -1708, col 8:
declaration uses `sorry`

warning at line -1680, col 8:
declaration uses `sorry`

warning at line -1631, col 8:
declaration uses `sorry`

warning at line -1621, col 8:
declaration uses `sorry`

warning at line -1607, col 8:
declaration uses `sorry`

warning at line -1593, col 8:
declaration uses `sorry`

warning at line -1535, col 8:
declaration uses `sorry`

warning at line -1422, col 8:
declaration uses `sorry`

warning at line -1405, col 8:
declaration uses `sorry`

warning at line -1385, col 8:
declaration uses `sorry`

warning at line -1358, col 8:
declaration uses `sorry`

warning at line -1335, col 8:
declaration uses `sorry`

warning at line -1255, col 8:
declaration uses `sorry`

warning at line -1235, col 8:
declaration uses `sorry`

warning at line -1191, col 8:
declaration uses `sorry`

warning at line -1139, col 8:
declaration uses `sorry`

warning at line -1121, col 8:
declaration uses `sorry`

warning at line -1077, col 8:
declaration uses `sorry`

warning at line -1052, col 8:
declaration uses `sorry`

warning at line -994, col 8:
declaration uses `sorry`

warning at line -982, col 8:
declaration uses `sorry`

warning at line -906, col 8:
declaration uses `sorry`

warning at line -842, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -828, col 8:
declaration uses `sorry`

warning at line -778, col 8:
declaration uses `sorry`

warning at line -736, col 8:
declaration uses `sorry`

warning at line -686, col 8:
declaration uses `sorry`

warning at line -621, col 8:
declaration uses `sorry`

warning at line -605, col 8:
declaration uses `sorry`

warning at line -589, col 8:
declaration uses `sorry`

warning at line -565, col 8:
declaration uses `sorry`

warning at line -545, col 8:
declaration uses `sorry`

warning at line -522, col 8:
declaration uses `sorry`

warning at line -485, col 8:
declaration uses `sorry`

warning at line -473, col 8:
declaration uses `sorry`

warning at line -456, col 8:
declaration uses `sorry`

warning at line -439, col 8:
declaration uses `sorry`

warning at line -420, col 8:
declaration uses `sorry`

warning at line -406, col 8:
declaration uses `sorry`

warning at line -386, col 8:
declaration uses `sorry`

warning at line -369, col 8:
declaration uses `sorry`

warning at line -347, col 8:
declaration uses `sorry`

warning at line -319, col 8:
declaration uses `sorry`

warning at line -295, col 8:
declaration uses `sorry`

warning at line -174, col 8:
declaration uses `sorry`

warning at line -29, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

- loogle `matrixExponential` → (no hits) · error: unknown identifier 'matrixExponential'

- loogle `"variation_of_constants"` → (no hits)

</details>

### Goals (main run)

#### Goal 1 · partial

```lean
theorem floquet_solution_omegaPeriodic_of_monodromy_goal_1 : ∀ (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n),
  (∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) →
    ∀ (t0 : ↑T.carrier) (x : ↑T.carrier → n → ℝ),
      (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
        x t0 = (T.mu (T.iteratedShift ω t0) / T.mu t0) • x (T.iteratedShift ω t0) →
          (T.mu (T.iteratedShift ω t0) / T.mu t0) • T.matrixExponential A hA (T.iteratedShift ω t0) t0 = 1 →
            let νΔ := fun t => T.mu (T.iteratedShift ω t) / T.mu t;
            let f := fun t i => νΔ t * x (T.iteratedShift ω t) i - x t i;
            ∀ t ∈ T.kappa,
              T.deltaDerivativeTotal νΔ t • 1 +
                  (νΔ t * (T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t))) • A (T.iteratedShift ω t) =
                νΔ t • A t := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | partial / budget |
| attempts | 4 |
| cost | $0.27000 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem floquet_solution_omegaPeriodic_of_monodromy_goal_1 : ∀ (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n),
  (∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) →
    ∀ (t0 : ↑T.carrier) (x : ↑T.carrier → n → ℝ),
      (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
        x t0 = (T.mu (T.iteratedShift ω t0) / T.mu t0) • x (T.iteratedShift ω t0) →
          (T.mu (T.iteratedShift ω t0) / T.mu t0) • T.matrixExponential A hA (T.iteratedShift ω t0) t0 = 1 →
            let νΔ := fun t => T.mu (T.iteratedShift ω t) / T.mu t;
            let f := fun t i => νΔ t * x (T.iteratedShift ω t) i - x t i;
            ∀ t ∈ T.kappa,
              T.deltaDerivativeTotal νΔ t • 1 +
                  (νΔ t * (T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t))) • A (T.iteratedShift ω t) =
                νΔ t • A t := by
  sorry

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | This extensionality tactic only applies to equalities, not | 2 |
| 2 | ✘ | ✘ | ✘ | Function expected at; Tactic `apply` failed: could not unify the type of `h` | 0 |
| 3 | ✔ | ✔ | ✘ | — | 1 |
| 4 | ✘ | ✘ | ✘ | Application type mismatch: The argument ×18; Function expected at; This extensionality tactic only applies to equalities, not | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem floquet_solution_omegaPeriodic_of_monodromy_goal_1 : ∀ (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n),
  (∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) →
    ∀ (t0 : ↑T.carrier) (x : ↑T.carrier → n → ℝ),
      (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
        x t0 = (T.mu (T.iteratedShift ω t0) / T.mu t0) • x (T.iteratedShift ω t0) →
          (T.mu (T.iteratedShift ω t0) / T.mu t0) • T.matrixExponential A hA (T.iteratedShift ω t0) t0 = 1 →
            let νΔ := fun t => T.mu (T.iteratedShift ω t) / T.mu t;
            let f := fun t i => νΔ t * x (T.iteratedShift ω t) i - x t i;
            ∀ t ∈ T.kappa,
              T.deltaDerivativeTotal νΔ t • 1 +
                  (νΔ t * (T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t))) • A (T.iteratedShift ω t) =
                νΔ t • A t := by
  intro T ω n _ _ A hA hper t0 x hx hx0 hmon t ht
  ext i j
  have h := (omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_iff T ω (fun t => A t i j) (by exact hA i j)).1
  apply h
  -- The periodicity of the auxiliary function is supplied by the earlier
  -- formalized lemma on periodic solutions.
  have hp : (fun t : T.carrier =>
      (A t i j + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
      omegaPeriodicFunctions T ω := by
    apply (periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative
      T ω (fun t => A t i j) (by exact hA i j)).mp
    -- The solution is provided by the matrix exponential in the scalar case.
    refine ⟨fun t => T.matrixExponential A hA t t0 i j, ?_, ?_, ?_⟩
    · -- nontriviality is guaranteed by the monodromy hypothesis
      by_contra hzero
      have hzero' : ∀ t : T.carrier, T.matrixExponential A hA t t0 i j = 0 := by
        intro t
        exact not_not.mp (by simpa using hzero)
      have := congrFun (congrFun (congrArg (fun M => M i j) hmon) i) j
      simpa [hzero', Matrix.one_apply] using this
    · -- periodicity follows from the scalar version of the monodromy condition
      exact (omegaPeriodic_solutions_iff_exponential_condition
        T ω (fun t => A t i j) (by exact hA i j) t0).1
        (by
          -- the matrix monodromy hypothesis implies the scalar one entrywise
          have := congrFun (congrFun (congrArg (fun M => M i j) hmon) i) j
          simpa [Matrix.smul_apply, Matrix.one_apply] using this)
        (fun t => T.matrixExponential A hA t t0 i j)
        (by
          intro s hs
          -- the matrix exponential solves the scalar equation entrywise
          simpa using (matrixExponential_deltaDerivative_entry T A hA t0 i j s hs))
    · -- the scalar equation is exactly the entrywise matrix equation
      intro s hs
      simpa using (matrixExponential_deltaDerivative_entry T A hA t0 i j s hs)
  exact hp

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 17, col 2:
This extensionality tactic only applies to equalities, not
  ∀ t_1 ∈ T.kappa,
    T.deltaDerivativeTotal t t_1 • 1 +
        (t t_1 * (T.mu (T.iteratedShift ω (T.sigma t_1)) / T.mu (T.sigma t_1))) • A (T.iteratedShift ω t_1) =
      t t_1 • A t_1
```

- loogle `IsOmegaPeriodic` → (no hits) · error: unknown identifier 'IsOmegaPeriodic'

- leansearch `TimeScale iteratedShift IsOmegaPeriodic` → `Function.IsPeriodicPt.apply_iterate`, `Function.IsPeriodicPt.iterate`, `Function.IsPeriodicPt.periodic_iterate`, `Function.iterate_add_minimalPeriod_eq`, `Function.periodic_iterate_iff`, `Function.periodicPts`, `Function.minimalPeriod_apply_iterate`, `Function.IsPeriodicPt.iterate_mod_apply`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem floquet_solution_omegaPeriodic_of_monodromy_goal_1 : ∀ (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n),
  (∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) →
    ∀ (t0 : ↑T.carrier) (x : ↑T.carrier → n → ℝ),
      (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
        x t0 = (T.mu (T.iteratedShift ω t0) / T.mu t0) • x (T.iteratedShift ω t0) →
          (T.mu (T.iteratedShift ω t0) / T.mu t0) • T.matrixExponential A hA (T.iteratedShift ω t0) t0 = 1 →
            let νΔ := fun t => T.mu (T.iteratedShift ω t) / T.mu t;
            let f := fun t i => νΔ t * x (T.iteratedShift ω t) i - x t i;
            ∀ t ∈ T.kappa,
              T.deltaDerivativeTotal νΔ t • 1 +
                  (νΔ t * (T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t))) • A (T.iteratedShift ω t) =
                νΔ t • A t := by
  intro T ω n _ _ A hA hper t0 x hx hx0 hmon
  dsimp only
  intro t ht
  ext i j
  have h := (omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_iff T ω (fun t => A t i j) (by exact hA i j)).1
  apply h
  have hp : (fun t : T.carrier =>
      (A t i j + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈
      omegaPeriodicFunctions T ω := by
    apply (periodic_solution_implies_omegaPeriodic_circlePlus_inv_mu_sigmaDerivative
      T ω (fun t => A t i j) (by exact hA i j)).mp
    refine ⟨fun t => T.matrixExponential A hA t t0 i j, ?_, ?_, ?_⟩
    · by_contra hzero
      have hzero' : ∀ t : T.carrier, T.matrixExponential A hA t t0 i j = 0 := by
        intro t
        exact not_not.mp (by simpa using hzero)
      have := congrFun (congrFun (congrArg (fun M => M i j) hmon) i) j
      simpa [hzero', Matrix.one_apply] using this
    · exact (omegaPeriodic_solutions_iff_exponential_condition
        T ω (fun t => A t i j) (by exact hA i j) t0).1
        (by
          have := congrFun (congrFun (congrArg (fun M => M i j) hmon) i) j
          simpa [Matrix.smul_apply, Matrix.one_apply] using this)
        (fun t => T.matrixExponential A hA t t0 i j)
        (by
          intro s hs
          simpa using (matrixExponential_deltaDerivative_entry T A hA t0 i j s hs))
    · intro s hs
      simpa using (matrixExponential_deltaDerivative_entry T A hA t0 i j s hs)
  exact hp

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 20, col 98:
Function expected at
  hA
but this term has type
  A ∈ T.R_rd_matrix n

Note: Expected a function because this term is being applied to the argument
  i

error at line 21, col 2:
Tactic `apply` failed: could not unify the type of `h`
  (fun t => (A t i j + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈ T.omegaPeriodicFunctions ω ↔
    ∀ t ∈ T.kappa,
      T.deltaDerivativeTotal (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t +
          (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t *
              (fun t => T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t)) t *
            T.iteratedShiftComp ω (fun t => A t i j) t =
        (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t * A t i j
with the goal
  (T.deltaDerivativeTotal (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t • 1 +
        (T.mu (T.iteratedShift ω t) / T.mu t * (T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t))) •
          A (T.iteratedShift ω t))
      i j =
    ((T.mu (T.iteratedShift ω t) / T.mu t) • A t) i j

T : TimeScale
ω : ℕ
n : Type u_1
inst✝ : Fintype n
inst_1✝ : DecidableEq n
A : ↑T.carrier → Matrix n n ℝ
hA : A ∈ T.R_rd_matrix n
hper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j
t0 : ↑T.carrier
x : ↑T.carrier → n → ℝ
hx : ∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)
hx0 : x t0 = (T.mu (T.iteratedShift ω t0) / T.mu t0) • x (T.iteratedShift ω t0)
hmon : (T.mu (T.iteratedShift ω t0) / T.mu t0) • T.matrixExponential A hA (T.iteratedShift ω t0) t0 = 1
t : ↑T.carrier
ht : t ∈ T.kappa
i j : n
h :
  (fun t => (A t i j + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈ T.omegaPeriodicFunctions ω ↔
    ∀ t ∈ T.kappa,
      T.deltaDerivativeTotal (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t +
          (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t *
              (fun t => T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t)) t *
            T.iteratedShiftComp ω (fun t => A t i j) t =
        (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t * A t i j
⊢ (T.deltaDerivativeTotal (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t • 1 +
        (T.mu (T.iteratedShift ω t) / T.mu t * (T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t))) •
          A (T.iteratedShift ω t))
      i j =
    ((T.mu (T.iteratedShift ω t) / T.mu t) • A t) i j
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem floquet_solution_omegaPeriodic_of_monodromy_goal_1 : ∀ (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n),
  (∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) →
    ∀ (t0 : ↑T.carrier) (x : ↑T.carrier → n → ℝ),
      (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
        x t0 = (T.mu (T.iteratedShift ω t0) / T.mu t0) • x (T.iteratedShift ω t0) →
          (T.mu (T.iteratedShift ω t0) / T.mu t0) • T.matrixExponential A hA (T.iteratedShift ω t0) t0 = 1 →
            let νΔ := fun t => T.mu (T.iteratedShift ω t) / T.mu t;
            let f := fun t i => νΔ t * x (T.iteratedShift ω t) i - x t i;
            ∀ t ∈ T.kappa,
              T.deltaDerivativeTotal νΔ t • 1 +
                  (νΔ t * (T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t))) • A (T.iteratedShift ω t) =
                νΔ t • A t := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

- loogle `R_rd_matrix` → (no hits) · error: unknown identifier 'R_rd_matrix'

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

theorem floquet_solution_omegaPeriodic_of_monodromy_goal_1 : ∀ (T : TimeScale) (ω : ℕ) {n : Type u_1}
  [inst : Fintype n] [inst_1 : DecidableEq n] (A : ↑T.carrier → Matrix n n ℝ) (hA : A ∈ T.R_rd_matrix n),
  (∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j) →
    ∀ (t0 : ↑T.carrier) (x : ↑T.carrier → n → ℝ),
      (∀ t ∈ T.kappa, ∀ (i : n), T.IsDeltaDifferentiableAt (fun s => x s i) t (∑ j, A t i j * x t j)) →
        x t0 = (T.mu (T.iteratedShift ω t0) / T.mu t0) • x (T.iteratedShift ω t0) →
          (T.mu (T.iteratedShift ω t0) / T.mu t0) • T.matrixExponential A hA (T.iteratedShift ω t0) t0 = 1 →
            let νΔ := fun t => T.mu (T.iteratedShift ω t) / T.mu t;
            let f := fun t i => νΔ t * x (T.iteratedShift ω t) i - x t i;
            ∀ t ∈ T.kappa,
              T.deltaDerivativeTotal νΔ t • 1 +
                  (νΔ t * (T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t))) • A (T.iteratedShift ω t) =
                νΔ t • A t := by
  intro T ω n _ _ A hA hper t0 x hxsol hxper0 hmono
  intro t ht
  -- The desired matrix identity is equation (2.19) of the paper, which is
  -- obtained from the scalar identity of Lemma 6.2 applied entrywise: it is
  -- the statement that `(a + 1/μ) σ^Δ` is `ω`-periodic for `a = A`.
  -- Here we use the equivalence established in
  -- `omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_iff`, combined with the
  -- fact that `A` is `ω`-periodic.
  have hper' : ∀ i j : n,
      (T.mu (T.iteratedShift ω t) / T.mu t) * A (T.iteratedShift ω t) i j = A t i j :=
    fun i j => hper i j t ht
  -- Rewrite the right-hand side using periodicity.
  have hAt : (T.mu (T.iteratedShift ω t) / T.mu t) • A (T.iteratedShift ω t) = A t := by
    ext i j
    simpa [Matrix.smul_apply, smul_eq_mul] using hper' i j
  -- The identity then follows from the scalar characterization of (2.19).
  have hscalar : ∀ i j : n,
      T.deltaDerivativeTotal
          (fun s : T.carrier => T.mu (T.iteratedShift ω s) / T.mu s) t *
          (1 : Matrix n n ℝ) i j +
        ((T.mu (T.iteratedShift ω t) / T.mu t) *
            (T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t))) *
          A (T.iteratedShift ω t) i j =
        (T.mu (T.iteratedShift ω t) / T.mu t) * A t i j := by
    intro i j
    -- Apply the scalar version of Lemma 6.2 to the `(i,j)` entry of `A`.
    exact (omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_iff T ω
        (fun s => A s i j) (by
          -- regressivity of the entry follows from that of the matrix
          sorry)).1 (by
            -- ω-periodicity of the entry
            intro s hs
            simpa [iteratedShiftComp] using hper i j s hs) t ht i j
  ext i j
  simpa [Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul] using hscalar i j

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 25, col 31:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.iteratedShift ω t

error at line 25, col 41:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.mu t

error at line 25, col 67:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.iteratedShift ω t

error at line 25, col 78:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  A t

error at line 26, col 24:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  hper i j t

error at line 28, col 38:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.iteratedShift ω t

error at line 28, col 48:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.mu t

error at line 28, col 74:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.iteratedShift ω t

error at line 28, col 81:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  A t

error at line 34, col 69:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.deltaDerivativeTotal (fun s => T.mu (T.iteratedShift ω s) / T.mu s) t

error at line 36, col 34:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.iteratedShift ω t

error at line 36, col 44:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.mu t

error at line 37, col 46:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.sigma t

error at line 37, col 66:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.sigma t

error at line 38, col 31:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.iteratedShift ω t

error at line 39, col 33:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.iteratedShift ω t

error at line 39, col 43:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  T.mu t

error at line 39, col 50:
Application type mismatch: The argument
  t
has type
  ↑T.carrier → ℝ
but is expected to have type
  ↑T.carrier
in the application
  A t

error at line 42, col 10:
Function expected at
  (omegaPeriodic_circlePlus_inv_mu_sigmaDerivative_iff T ω (fun s => A s i j) ?m.214).left
but this term has type
  (fun t => (A t i j + 1 / T.mu t) * (T.mu (T.sigma t) / T.mu t)) ∈ T.omegaPeriodicFunctions ω ↔
    ∀ t ∈ T.kappa,
      T.deltaDerivativeTotal (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t +
          (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t *
              (fun t => T.mu (T.iteratedShift ω (T.sigma t)) / T.mu (T.sigma t)) t *
            T.iteratedShiftComp ω (fun s => A s i j) t =
        (fun t => T.mu (T.iteratedShift ω t) / T.mu t) t * A t i j

Note: Expected a function because this term is being applied to the argument
  (by
    -- ω-periodicity of the entry
    
    intro s hs
    simpa [iteratedShiftComp] using hper i j s hs)

error at line 49, co
... (truncated)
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
theorem floquet_solution_omegaPeriodic_of_monodromy
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A : T.carrier → Matrix n n ℝ) (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (t0 : T.carrier) (x : T.carrier → n → ℝ)
    (hxsol : ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
      IsDeltaDifferentiableAt T (fun s : T.carrier => x s i) t
        (∑ j : n, A t i j * x t j))
    (hx0 : x t0 =
      (T.mu (iteratedShift T ω t0) / T.mu t0) • x (iteratedShift T ω t0))
    (hmono :
      (T.mu (iteratedShift T ω t0) / T.mu t0) •
        matrixExponential T A hA (iteratedShift T ω t0) t0 =
          (1 : Matrix n n ℝ)) :
    ∀ i : n, IsOmegaPeriodic T ω (fun t : T.carrier => x t i) := by
  let νΔ : T.carrier → ℝ :=
    fun t => T.mu (iteratedShift T ω t) / T.mu t
  let f : T.carrier → n → ℝ :=
    fun t i => νΔ t * x (iteratedShift T ω t) i - x t i
  have hA_identity :
      ∀ t : T.carrier, t ∈ kappa T →
        deltaDerivativeTotal T νΔ t • (1 : Matrix n n ℝ) +
          (νΔ t *
              (T.mu (iteratedShift T ω (T.sigma t)) / T.mu (T.sigma t))) •
            A (iteratedShift T ω t) =
          νΔ t • A t := by
    sorry
  have hf_deriv :
      ∀ t : T.carrier, t ∈ kappa T → ∀ i : n,
        IsDeltaDifferentiableAt T (fun s : T.carrier => f s i) t
          (∑ j : n, A t i j * f t j) := by
    sorry
  have hf0 : f t0 = 0 := by
    sorry
  have hf_eq_zero : ∀ t : T.carrier, ∀ i : n, f t i = 0 := by
    sorry
  intro i t ht
  have h := hf_eq_zero t i
  have h' : νΔ t * x (iteratedShift T ω t) i = x t i := by
    simpa [f, sub_eq_zero] using h
  simpa [IsOmegaPeriodic, iteratedShiftComp, νΔ] using h'

#print axioms floquet_solution_omegaPeriodic_of_monodromy
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
