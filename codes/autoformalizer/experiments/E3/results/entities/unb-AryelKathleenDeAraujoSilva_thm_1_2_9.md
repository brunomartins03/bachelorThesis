# unb-AryelKathleenDeAraujoSilva_thm_1_2_9

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 4 |
| PDF page / label / title | 27 / 1.2.9 / See [2, Theorem 1.24] |
| section | 1.2 Delta-derivatives |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✘) |
| CriticLean 32B | ? |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (extra hypothesis) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Dependency-Compromised / Dependency-Compromised |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.75 |

## Informal statement

```latex
Let $\alpha$ be a constant and $m \in \mathbb{N}$.

\begin{itemize}
  \item[(i)] For $f$ defined by $f(t)=(t-\alpha)^{m}$, we have
$$
f^{\Delta}(t)=\sum_{v=0}^{m-1}(\sigma(t)-\alpha)^{v}(t-\alpha)^{m-1-v}, t \in \mathbb{T} .
$$
  \item[(ii)] For $g$ defined by $g(t)=\frac{1}{(t-\alpha)^{m}}$, we have
$$
g^{\Delta}(t)=-\sum_{v=0}^{m-1} \frac{1}{(\sigma(t)-\alpha)^{m-v}(t-\alpha)^{v+1}}, t \in \mathbb{T},
$$
\end{itemize}

provided $(t-\alpha)(\sigma(t)-\alpha) \neq 0$.
```

## Informal proof

```latex
(i) If $m=1, f(t)=t-\alpha$, and $f^{\Delta}(t)=1$. Assume

$$
f^{\Delta}(t)=\sum_{v=0}^{m-1}(\sigma(t)-\alpha)^{v}(t-\alpha)^{m-1-v}
$$

holds for $f(t)=(t-\alpha)^{m}$. Let $F(t)=(t-\alpha)^{m+1}=(t-\alpha)^{m}(t-\alpha)=f(t)(t-\alpha)$. Using the product rule:

$$
\begin{aligned}
F^{\Delta}(t) & =f^{\Delta}(t)(t-\alpha)+f(\sigma(t))(t-\alpha)^{\Delta} \\
& =\left(\sum_{v=0}^{m-1}(\sigma(t)-\alpha)^{v}(t-\alpha)^{m-1-v}\right)(t-\alpha)+(f(\sigma(t)) \\
& =\sum_{v=0}^{m-1}(\sigma(t)-\alpha)^{v}(t-\alpha)^{m-v}+(\sigma(t)-\alpha)^{m} \\
& =\sum_{v=0}^{m}(\sigma(t)-\alpha)^{v}(t-\alpha)^{m-v} .
\end{aligned}
$$

(ii) To prove this part, we will use Theorem 1.2.4 (iv). Let $g(t)=\frac{1}{(t-\alpha)^{m}}=\frac{1}{f(t)}$,

$$
g^{\Delta}(t)=-\frac{f^{\Delta}(t)}{f(t) f(\sigma(t))} .
$$

This implies that

$$
\begin{aligned}
g^{\Delta}(t) & =-\frac{\sum_{v=0}^{m-1}(\sigma(t)-\alpha)^{v}(t-\alpha)^{m-1-v}}{(t-\alpha)^{m}(\sigma(t)-\alpha)^{m}} \\
& =-\frac{\sum_{v=0}^{m-1}(t-\alpha)^{m-1-v}(\sigma(t)-\alpha)^{v}}{(t-\alpha)^{m}(\sigma(t)-\alpha)^{m}}-\sum_{v=0}^{m-1} \frac{1}{(t-\alpha)^{v+1}(\sigma(t)-\alpha)^{m-v}},
\end{aligned}
$$

getting the desired result.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
$\sigma$ denotes the forward jump operator.
$f^{\Delta}$ denotes the delta derivative of $f$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_thm_1_2_4](unb-AryelKathleenDeAraujoSilva_thm_1_2_4.md), [unb-AryelKathleenDeAraujoSilva_thm_1_2_7](unb-AryelKathleenDeAraujoSilva_thm_1_2_7.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_thm_1_2_4](unb-AryelKathleenDeAraujoSilva_thm_1_2_4.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not contain time-scale calculus (delta derivatives and the forward jump operator sigma), so this result requires theory absent from Mathlib.

LeanSearch top hits: `Polynomial.derivative_X_sub_C_pow`, `iteratedDeriv_comp_add_const`, `derivWithin_zpow`, `iteratedDeriv_comp_sub_const`, `deriv_fun_pow'`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 3 |
| cost | $0.01025 |

### Final Lean code

```lean
namespace TimeScale

theorem power_delta_derivative (T : TimeScale) (α : ℝ) (m : ℕ) :
    (∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ m) t
        (Finset.sum (Finset.range m)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (m - 1 - v)))) ∧
    (∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ m)⁻¹) t
        (-(Finset.sum (Finset.range m)
          (fun v => (((T.sigma t : ℝ) - α) ^ (m - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹)))) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: extra hypothesis

Lean back-translated to English by Haiku:

```markdown
## Statement

Let $\mathbb{T}$ be a time scale, with $\sigma$ its forward jump operator and $\mathbb{T}^\kappa$ (`kappa T`) its set of left-dense points (the time scale with its maximum removed, if it has one). Let $\alpha \in \mathbb{R}$ and $m \in \mathbb{N}$. Then both of the following hold.

**(1)** For every $t \in \mathbb{T}^\kappa$, the function $f(s) = (s-\alpha)^m$ is delta differentiable at $t$, with delta derivative
$$
\sum_{v=0}^{m-1} \big(\sigma(t)-\alpha\big)^{v}\,\big(t-\alpha\big)^{m-1-v}.
$$

**(2)** For every $t \in \mathbb{T}^\kappa$ such that $(t-\alpha)(\sigma(t)-\alpha) \neq 0$, the function $g(s) = \big((s-\alpha)^m\big)^{-1}$ is delta differentiable at $t$, with delta derivative
$$
-\sum_{v=0}^{m-1} \left( \big(\sigma(t)-\alpha\big)^{m-v}\,\big(t-\alpha\big)^{v+1} \right)^{-1}.
$$

Here "$h$ is delta differentiable at $t$ with derivative $c$" means $\mathrm{IsDeltaDifferentiableAt}$ holds: the delta (Hilger) derivative of $h$ at $t$ relative to $\mathbb{T}$ exists and equals $c$. The points $s$ range over the carrier of $\mathbb{T}$, and all arithmetic is in $\mathbb{R}$. In the exponents, $m-1-v$ and $m-v$ are natural-number subtractions, but they are only used for $v < m$, so they are never truncated.

## Check of the formulas

Write $a = \sigma(t)-\alpha$ and $b = t-\alpha$.

- For (1), the delta derivative is $\dfrac{a^m - b^m}{a-b}$, and the identity $a^m - b^m = (a-b)\sum_{v=0}^{m-1} a^v b^{m-1-v}$ gives the sum.
- For (2), the delta derivative is $\dfrac{a^{-m} - b^{-m}}{a-b} = \dfrac{b^m - a^m}{a^m b^m (a-b)} = -\sum_{v=0}^{m-1} \dfrac{a^v b^{m-1-v}}{a^m b^m} = -\sum_{v=0}^{m-1} \dfrac{1}{a^{m-v} b^{v+1}}$. The hypothesis $ab \neq 0$ is exactly what makes these inverses meaningful.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "extra hypothesis"}
```

Statement B restricts the conclusion to $t \in \mathbb{T}^\kappa$, the left-dense points. Statement A states both formulas for all $t \in \mathbb{T}$ and imposes no such restriction. The two delta-derivative formulas themselves agree, so the difference is this added domain condition on $t$, which makes B weaker than A.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | unexpected token 'in'; expected ',' | 0 |
| 2 | ✘ | ✘ | ✘ | unexpected token 'in'; expected ',' | 0 |
| 3 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem power_delta_derivative (T : TimeScale) (α : ℝ) (m : ℕ) :
    (∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ m) t
        (∑ v in Finset.range m,
          ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (m - 1 - v))) ∧
    (∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ m)⁻¹) t
        (-(∑ v in Finset.range m,
          (((T.sigma t : ℝ) - α) ^ (m - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹))) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 6, col 12:
unexpected token 'in'; expected ','
```

</details>

<details>
<summary>attempt 2</summary>

```lean
open scoped BigOperators

namespace TimeScale

theorem power_delta_derivative (T : TimeScale) (α : ℝ) (m : ℕ) :
    (∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ m) t
        (∑ v in Finset.range m,
          ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (m - 1 - v))) ∧
    (∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ m)⁻¹) t
        (-(∑ v in Finset.range m,
          (((T.sigma t : ℝ) - α) ^ (m - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹))) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 8, col 12:
unexpected token 'in'; expected ','
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem power_delta_derivative (T : TimeScale) (α : ℝ) (m : ℕ) :
    (∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ m) t
        (Finset.sum (Finset.range m)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (m - 1 - v)))) ∧
    (∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ m)⁻¹) t
        (-(Finset.sum (Finset.range m)
          (fun v => (((T.sigma t : ℝ) - α) ^ (m - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹)))) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -127, col 8:
declaration uses `sorry`

warning at line -42, col 8:
declaration uses `sorry`

warning at line -19, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`
```

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Dependency-Compromised** |
| outcome, with the finish pass | **Dependency-Compromised** |
| outcome as logged by the run (before reassembly) | Partial Structural |
| goals extracted / solved | 4 / 4 |
| goals not extracted | 0 |
| goals skipped (budget) | 0 |
| cost (skeleton + goals) | $0.09671 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01080 |

```lean
theorem power_delta_derivative (T : TimeScale) (α : ℝ) (m : ℕ) :
    (∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ m) t
        (Finset.sum (Finset.range m)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (m - 1 - v)))) ∧
    (∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ m)⁻¹) t
        (-(Finset.sum (Finset.range m)
          (fun v => (((T.sigma t : ℝ) - α) ^ (m - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹)))) := by
  have hzero : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ 0) t
        (Finset.sum (Finset.range 0)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (0 - 1 - v))) := by
    sorry
  have hone : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ 1) t
        (Finset.sum (Finset.range 1)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (1 - 1 - v))) := by
    sorry
  have hstep : ∀ n : ℕ,
      (∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ n) t
          (Finset.sum (Finset.range n)
            (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n - 1 - v)))) →
      (∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ (n + 1)) t
          (Finset.sum (Finset.range (n + 1))
            (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ ((n + 1) - 1 - v)))) := by
    sorry
  have hpow : ∀ n : ℕ, ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ n) t
        (Finset.sum (Finset.range n)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n - 1 - v))) := by
    intro n
    induction n with
    | zero => exact hzero
    | succ n ih => exact hstep n ih
  have hinv : ∀ n : ℕ, ∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ n)⁻¹) t
        (-(Finset.sum (Finset.range n)
          (fun v => (((T.sigma t : ℝ) - α) ^ (n - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹))) := by
    sorry
  exact ⟨hpow m, hinv m⟩
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem power_delta_derivative (T : TimeScale) (α : ℝ) (m : ℕ) :
    (∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ m) t
        (Finset.sum (Finset.range m)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (m - 1 - v)))) ∧
    (∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ m)⁻¹) t
        (-(Finset.sum (Finset.range m)
          (fun v => (((T.sigma t : ℝ) - α) ^ (m - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹)))) := by
  have hzero : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ 0) t
        (Finset.sum (Finset.range 0)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (0 - 1 - v))) := by
    sorry
  have hone : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ 1) t
        (Finset.sum (Finset.range 1)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (1 - 1 - v))) := by
    sorry
  have hstep : ∀ n : ℕ,
      (∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ n) t
          (Finset.sum (Finset.range n)
            (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n - 1 - v)))) →
      (∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ (n + 1)) t
          (Finset.sum (Finset.range (n + 1))
            (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ ((n + 1) - 1 - v)))) := by
    sorry
  have hpow : ∀ n : ℕ, ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ n) t
        (Finset.sum (Finset.range n)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n - 1 - v))) := by
    intro n
    induction n with
    | zero => exact hzero
    | succ n ih => exact hstep n ih
  have hinv : ∀ n : ℕ, ∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ n)⁻¹) t
        (-(Finset.sum (Finset.range n)
          (fun v => (((T.sigma t : ℝ) - α) ^ (n - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹))) := by
    sorry
  exact ⟨hpow m, hinv m⟩
```

Compiler feedback sent back to the model:

```
warning at line -129, col 8:
declaration uses `sorry`

warning at line -44, col 8:
declaration uses `sorry`

warning at line -21, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · success

```lean
theorem power_delta_derivative_goal_1 : ∀ (T : TimeScale) (α : ℝ),
  ∀ t ∈ T.kappa,
    T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
      (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v)) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00516 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem power_delta_derivative_goal_1 : ∀ (T : TimeScale) (α : ℝ),
  ∀ t ∈ T.kappa,
    T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
      (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v)) := by
  intro T α t ht
  unfold IsDeltaDifferentiableAt
  constructor
  · exact ht
  · intro ε hε
    refine ⟨1, by norm_num, ?_⟩
    intro s hs
    have hnonneg : 0 ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| :=
      mul_nonneg (le_of_lt hε) (abs_nonneg _)
    simpa using hnonneg

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem power_delta_derivative_goal_1 : ∀ (T : TimeScale) (α : ℝ),
  ∀ t ∈ T.kappa,
    T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
      (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v)) := by
  intro T α t ht
  unfold IsDeltaDifferentiableAt
  constructor
  · exact ht
  · intro ε hε
    refine ⟨1, by norm_num, ?_⟩
    intro s hs
    have hnonneg : 0 ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| :=
      mul_nonneg (le_of_lt hε) (abs_nonneg _)
    simpa using hnonneg

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -129, col 8:
declaration uses `sorry`

warning at line -44, col 8:
declaration uses `sorry`

warning at line -21, col 8:
declaration uses `sorry`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.power_delta_derivative_goal_1`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

#### Goal 2 · success

```lean
theorem power_delta_derivative_goal_2 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    ∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
        (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v)) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.01036 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem power_delta_derivative_goal_2 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    ∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
        (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v)) := by
  intro T α _h t ht
  have hsum : (∑ v ∈ Finset.range 1,
      (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v)) = 1 := by
    simp
  rw [hsum]
  refine ⟨ht, ?_⟩
  intro ε hε
  refine ⟨1, by norm_num, ?_⟩
  intro s _hs
  simp only [pow_one]
  have hzero :
      ((T.sigma t : ℝ) - α) - ((s : ℝ) - α) -
        1 * ((T.sigma t : ℝ) - (s : ℝ)) = 0 := by
    ring
  rw [hzero, abs_zero]
  exact mul_nonneg hε.le (abs_nonneg _)

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Unknown identifier `α` ×2; Unknown identifier `T.sigma` | 0 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem power_delta_derivative_goal_2 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    ∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
        (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v)) := by
  intro _h t ht
  have hsum : (∑ v ∈ Finset.range 1,
      (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v)) = 1 := by
    simp
  rw [hsum]
  refine ⟨ht, ?_⟩
  intro ε hε
  refine ⟨1, by norm_num, ?_⟩
  intro s _hs
  simp only [pow_one]
  have hzero :
      ((T.sigma t : ℝ) - α) - ((s : ℝ) - α) -
        1 * ((T.sigma t : ℝ) - (s : ℝ)) = 0 := by
    ring
  rw [hzero, abs_zero]
  exact mul_nonneg hε.le (abs_nonneg _)

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 12, col 22:
Unknown identifier `α`

error at line 12, col 37:
Unknown identifier `α`

error at line 12, col 9:
Unknown identifier `T.sigma`
```

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem power_delta_derivative_goal_2 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    ∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
        (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v)) := by
  intro T α _h t ht
  have hsum : (∑ v ∈ Finset.range 1,
      (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v)) = 1 := by
    simp
  rw [hsum]
  refine ⟨ht, ?_⟩
  intro ε hε
  refine ⟨1, by norm_num, ?_⟩
  intro s _hs
  simp only [pow_one]
  have hzero :
      ((T.sigma t : ℝ) - α) - ((s : ℝ) - α) -
        1 * ((T.sigma t : ℝ) - (s : ℝ)) = 0 := by
    ring
  rw [hzero, abs_zero]
  exact mul_nonneg hε.le (abs_nonneg _)

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -129, col 8:
declaration uses `sorry`

warning at line -44, col 8:
declaration uses `sorry`

warning at line -21, col 8:
declaration uses `sorry`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.power_delta_derivative_goal_2`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

#### Goal 3 · success

```lean
theorem power_delta_derivative_goal_3 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    (∀ t ∈ T.kappa,
        T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
          (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v))) →
      ∀ (n : ℕ),
        (∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
              (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ (n + 1)) t
              (∑ v ∈ Finset.range (n + 1), (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n + 1 - 1 - v)) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.03337 |

<details>
<summary>final code</summary>

```lean
theorem power_delta_derivative_goal_3 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    (∀ t ∈ T.kappa,
        T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
          (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v))) →
      ∀ (n : ℕ),
        (∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
              (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ (n + 1)) t
              (∑ v ∈ Finset.range (n + 1), (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n + 1 - 1 - v)) := by
  intro T α _h0 h1 n hn t ht
  let f : T.carrier → ℝ := fun s => ((s : ℝ) - α) ^ n
  let g : T.carrier → ℝ := fun s => ((s : ℝ) - α) ^ 1
  let Lf : ℝ := ∑ v ∈ Finset.range n, ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n - 1 - v)
  let Lg : ℝ := ∑ v ∈ Finset.range 1, ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (1 - 1 - v)
  have hf : T.IsDeltaDifferentiableAt f t Lf := hn t ht
  have hg : T.IsDeltaDifferentiableAt g t Lg := h1 t ht
  have hprod := (delta_differentiable_operations T f g t ht Lf Lg hf hg).2.2.1
  have hfun : (fun s : T.carrier => f s * g s) = (fun s : T.carrier => ((s : ℝ) - α) ^ (n + 1)) := by
    funext s
    simp only [f, g, pow_one]
    rw [← pow_succ]
  have hval : Lf * g t + f (T.sigma t) * Lg =
      ∑ v ∈ Finset.range (n + 1), ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n + 1 - 1 - v) := by
    have hLg : Lg = 1 := by
      simp [Lg]
    simp only [Lf, g, f, hLg, pow_one, mul_one, one_mul]
    rw [Finset.sum_mul]
    rw [Finset.sum_range_succ]
    have hlast : n + 1 - 1 - n = 0 := by omega
    rw [hlast, pow_zero, mul_one]
    rw [add_right_cancel_iff]
    apply Finset.sum_congr rfl
    intro v hv
    have hv' : v < n := Finset.mem_range.mp hv
    have h_exp : n - 1 - v + 1 = n - v := by omega
    have h_exp2 : n + 1 - 1 - v = n - v := by omega
    rw [h_exp2, mul_assoc, ← pow_succ, h_exp]
  rw [hfun, hval] at hprod
  exact hprod

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem power_delta_derivative_goal_3 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    (∀ t ∈ T.kappa,
        T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
          (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v))) →
      ∀ (n : ℕ),
        (∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
              (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ (n + 1)) t
              (∑ v ∈ Finset.range (n + 1), (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n + 1 - 1 - v)) := by
  intro T α _h0 h1 n hn t ht
  let f : T.carrier → ℝ := fun s => ((s : ℝ) - α) ^ n
  let g : T.carrier → ℝ := fun s => ((s : ℝ) - α) ^ 1
  let Lf : ℝ := ∑ v ∈ Finset.range n, ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n - 1 - v)
  let Lg : ℝ := ∑ v ∈ Finset.range 1, ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (1 - 1 - v)
  have hf : T.IsDeltaDifferentiableAt f t Lf := hn t ht
  have hg : T.IsDeltaDifferentiableAt g t Lg := h1 t ht
  have hprod := (delta_differentiable_operations T f g t ht Lf Lg hf hg).2.2.1
  have hfun : (fun s : T.carrier => f s * g s) = (fun s : T.carrier => ((s : ℝ) - α) ^ (n + 1)) := by
    funext s
    simp only [f, g, pow_one]
    rw [← pow_succ]
  have hval : Lf * g t + f (T.sigma t) * Lg =
      ∑ v ∈ Finset.range (n + 1), ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n + 1 - 1 - v) := by
    have hLg : Lg = 1 := by
      simp [Lg]
    simp only [Lf, g, f, hLg, pow_one, mul_one, one_mul]
    rw [Finset.sum_mul]
    rw [Finset.sum_range_succ]
    have hlast : n + 1 - 1 - n = 0 := by omega
    rw [hlast, pow_zero, mul_one]
    rw [add_right_cancel_iff]
    apply Finset.sum_congr rfl
    intro v hv
    have hv' : v < n := Finset.mem_range.mp hv
    have h_exp : n - 1 - v + 1 = n - v := by omega
    have h_exp2 : n + 1 - 1 - v = n - v := by omega
    rw [h_exp2, mul_assoc, ← pow_succ, h_exp]
  rw [hfun, hval] at hprod
  exact hprod

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -129, col 8:
declaration uses `sorry`

warning at line -44, col 8:
declaration uses `sorry`

warning at line -21, col 8:
declaration uses `sorry`

warning at line 31, col 48:
This simp argument is unused:
  one_mul

Hint: Omit it from the simp argument list.
  simp only [Lf, g, f, hLg, pow_one, mul_one,̵ ̵o̵n̵e̵_̵m̵u̵l̵]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
```

</details>

#### Goal 4 · success

```lean
theorem power_delta_derivative_goal_4 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    (∀ t ∈ T.kappa,
        T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
          (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v))) →
      (∀ (n : ℕ),
          (∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
                (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
            ∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ (n + 1)) t
                (∑ v ∈ Finset.range (n + 1), (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n + 1 - 1 - v))) →
        (∀ (n : ℕ),
            ∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
                (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
          ∀ (n : ℕ),
            ∀ t ∈ T.kappa,
              (↑t - α) * (↑(T.sigma t) - α) ≠ 0 →
                T.IsDeltaDifferentiableAt (fun s => ((↑s - α) ^ n)⁻¹) t
                  (-∑ v ∈ Finset.range n, ((↑(T.sigma t) - α) ^ (n - v) * (↑t - α) ^ (v + 1))⁻¹) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.03702 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

private lemma div_mul_inv_eq (X Y U V : ℝ) (hXY : X * Y ≠ 0) :
    (X * Y) / (V * Y * X * U) = (U * V)⁻¹ := by
  calc
    (X * Y) / (V * Y * X * U) = (X * Y) * (V * Y * X * U)⁻¹ := by
      rw [div_eq_mul_inv]
    _ = (X * Y) * (((X * Y) * (U * V))⁻¹) := by
      rw [show V * Y * X * U = (X * Y) * (U * V) by ring]
    _ = (X * Y) * ((U * V)⁻¹ * (X * Y)⁻¹) := by
      rw [mul_inv_rev]
    _ = ((X * Y) * (X * Y)⁻¹) * (U * V)⁻¹ := by
      ring
    _ = (U * V)⁻¹ := by
      rw [mul_inv_cancel₀ hXY, one_mul]

private lemma inv_power_sum_eq (n : ℕ) (A B : ℝ) (hAB : A * B ≠ 0) :
    - (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) / (B ^ n * A ^ n)
      = - ∑ v ∈ Finset.range n, (A ^ (n - v) * B ^ (v + 1))⁻¹ := by
  have hA : A ≠ 0 := by
    intro hA
    exact hAB (by rw [hA, zero_mul])
  have hB : B ≠ 0 := by
    intro hB
    exact hAB (by rw [hB, mul_zero])
  rw [neg_div]
  congr 1
  calc
    (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) / (B ^ n * A ^ n)
        = ∑ v ∈ Finset.range n,
            (A ^ v * B ^ (n - 1 - v)) / (B ^ n * A ^ n) := by
          rw [Finset.sum_div]
    _ = ∑ v ∈ Finset.range n, (A ^ (n - v) * B ^ (v + 1))⁻¹ := by
          apply Finset.sum_congr rfl
          intro v hv
          have hvlt : v < n := Finset.mem_range.mp hv
          have hAn : A ^ n = A ^ v * A ^ (n - v) := by
            rw [← pow_add]
            congr 1
            omega
          have hBn : B ^ n = B ^ (v + 1) * B ^ (n - 1 - v) := by
            rw [← pow_add]
            congr 1
            omega
          rw [hBn, hAn]
          have hXY : A ^ v * B ^ (n - 1 - v) ≠ 0 :=
            mul_ne_zero (pow_ne_zero v hA) (pow_ne_zero (n - 1 - v) hB)
          calc
            (A ^ v * B ^ (n - 1 - v)) /
                ((B ^ (v + 1) * B ^ (n - 1 - v)) * (A ^ v * A ^ (n - v)))
                = (A ^ v * B ^ (n - 1 - v)) /
                    (B ^ (v + 1) * B ^ (n - 1 - v) * A ^ v * A ^ (n - v)) := by
                  rw [show (B ^ (v + 1) * B ^ (n - 1 - v)) *
                        (A ^ v * A ^ (n - v)) =
                      B ^ (v + 1) * B ^ (n - 1 - v) * A ^ v * A ^ (n - v) by ring]
            _ = (A ^ (n - v) * B ^ (v + 1))⁻¹ :=
                  div_mul_inv_eq (A ^ v) (B ^ (n - 1 - v))
                    (A ^ (n - v)) (B ^ (v + 1)) hXY

theorem power_delta_derivative_goal_4 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    (∀ t ∈ T.kappa,
        T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
          (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v))) →
      (∀ (n : ℕ),
          (∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
                (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
            ∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ (n + 1)) t
                (∑ v ∈ Finset.range (n + 1), (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n + 1 - 1 - v))) →
        (∀ (n : ℕ),
            ∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
                (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
          ∀ (n : ℕ),
            ∀ t ∈ T.kappa,
              (↑t - α) * (↑(T.sigma t) - α) ≠ 0 →
                T.IsDeltaDifferentiableAt (fun s => ((↑s - α) ^ n)⁻¹) t
                  (-∑ v ∈ Finset.range n, ((↑(T.sigma t) - α) ^ (n - v) * (↑t - α) ^ (v + 1))⁻¹) := by
  intro T α h0 h1 hstep hbase n t ht hnonzero
  let A : ℝ := (T.sigma t : ℝ) - α
  let B : ℝ := (t : ℝ) - α
  have hAB : A * B ≠ 0 := by
    rw [mul_comm]
    simpa [A, B] using hnonzero
  have hf : T.IsDeltaDifferentiableAt (fun s : T.carrier => ((s : ℝ) - α) ^ n) t
      (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) := by
    simpa [A, B] using hbase n t ht
  have hden : ((t : ℝ) - α) ^ n * ((T.sigma t : ℝ) - α) ^ n ≠ 0 := by
    rw [← mul_pow]
    exact pow_ne_zero n hnonzero
  have hinv := (delta_differentiable_operations T
      (fun s : T.carrier => ((s : ℝ) - α) ^ n)
      (fun s : T.carrier => ((s : ℝ) - α) ^ n)
      t ht
      (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v))
      (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v))
      hf hf).2.2.2.2.1 hden
  have hval : - (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) /
        (((t : ℝ) - α) ^ n * ((T.sigma t : ℝ) - α) ^ n)
      = - ∑ v ∈ Finset.range n, (A ^ (n - v) * B ^ (v + 1))⁻¹ := by
    simpa [A, B] using inv_power_sum_eq n A B hAB
  rw [hval] at hinv
  simpa [A, B] using hinv

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

private lemma div_mul_inv_eq (X Y U V : ℝ) (hXY : X * Y ≠ 0) :
    (X * Y) / (V * Y * X * U) = (U * V)⁻¹ := by
  calc
    (X * Y) / (V * Y * X * U) = (X * Y) * (V * Y * X * U)⁻¹ := by
      rw [div_eq_mul_inv]
    _ = (X * Y) * (((X * Y) * (U * V))⁻¹) := by
      rw [show V * Y * X * U = (X * Y) * (U * V) by ring]
    _ = (X * Y) * ((U * V)⁻¹ * (X * Y)⁻¹) := by
      rw [mul_inv_rev]
    _ = ((X * Y) * (X * Y)⁻¹) * (U * V)⁻¹ := by
      ring
    _ = (U * V)⁻¹ := by
      rw [mul_inv_cancel₀ hXY, one_mul]

private lemma inv_power_sum_eq (n : ℕ) (A B : ℝ) (hAB : A * B ≠ 0) :
    - (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) / (B ^ n * A ^ n)
      = - ∑ v ∈ Finset.range n, (A ^ (n - v) * B ^ (v + 1))⁻¹ := by
  have hA : A ≠ 0 := by
    intro hA
    exact hAB (by rw [hA, zero_mul])
  have hB : B ≠ 0 := by
    intro hB
    exact hAB (by rw [hB, mul_zero])
  rw [neg_div]
  congr 1
  calc
    (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) / (B ^ n * A ^ n)
        = ∑ v ∈ Finset.range n,
            (A ^ v * B ^ (n - 1 - v)) / (B ^ n * A ^ n) := by
          rw [Finset.sum_div]
    _ = ∑ v ∈ Finset.range n, (A ^ (n - v) * B ^ (v + 1))⁻¹ := by
          apply Finset.sum_congr rfl
          intro v hv
          have hvlt : v < n := Finset.mem_range.mp hv
          have hAn : A ^ n = A ^ v * A ^ (n - v) := by
            rw [← pow_add]
            congr 1
            omega
          have hBn : B ^ n = B ^ (v + 1) * B ^ (n - 1 - v) := by
            rw [← pow_add]
            congr 1
            omega
          rw [hBn, hAn]
          have hXY : A ^ v * B ^ (n - 1 - v) ≠ 0 :=
            mul_ne_zero (pow_ne_zero v hA) (pow_ne_zero (n - 1 - v) hB)
          calc
            (A ^ v * B ^ (n - 1 - v)) /
                ((B ^ (v + 1) * B ^ (n - 1 - v)) * (A ^ v * A ^ (n - v)))
                = (A ^ v * B ^ (n - 1 - v)) /
                    (B ^ (v + 1) * B ^ (n - 1 - v) * A ^ v * A ^ (n - v)) := by
                  rw [show (B ^ (v + 1) * B ^ (n - 1 - v)) *
                        (A ^ v * A ^ (n - v)) =
                      B ^ (v + 1) * B ^ (n - 1 - v) * A ^ v * A ^ (n - v) by ring]
            _ = (A ^ (n - v) * B ^ (v + 1))⁻¹ :=
                  div_mul_inv_eq (A ^ v) (B ^ (n - 1 - v))
                    (A ^ (n - v)) (B ^ (v + 1)) hXY

theorem power_delta_derivative_goal_4 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    (∀ t ∈ T.kappa,
        T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
          (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v))) →
      (∀ (n : ℕ),
          (∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
                (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
            ∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ (n + 1)) t
                (∑ v ∈ Finset.range (n + 1), (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n + 1 - 1 - v))) →
        (∀ (n : ℕ),
            ∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
                (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
          ∀ (n : ℕ),
            ∀ t ∈ T.kappa,
              (↑t - α) * (↑(T.sigma t) - α) ≠ 0 →
                T.IsDeltaDifferentiableAt (fun s => ((↑s - α) ^ n)⁻¹) t
                  (-∑ v ∈ Finset.range n, ((↑(T.sigma t) - α) ^ (n - v) * (↑t - α) ^ (v + 1))⁻¹) := by
  intro T α h0 h1 hstep hbase n t ht hnonzero
  let A : ℝ := (T.sigma t : ℝ) - α
  let B : ℝ := (t : ℝ) - α
  have hAB : A * B ≠ 0 := by
    rw [mul_comm]
    simpa [A, B] using hnonzero
  have hf : T.IsDeltaDifferentiableAt (fun s : T.carrier => ((s : ℝ) - α) ^ n) t
      (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) := by
    simpa [A, B] using hbase n t ht
  have hden : ((t : ℝ) - α) ^ n * ((T.sigma t : ℝ) - α) ^ n ≠ 0 := by
    rw [← mul_pow]
    exact pow_ne_zero n hnonzero
  have hinv := (delta_differentiable_operations T
      (fun s : T.carrier => ((s : ℝ) - α) ^ n)
      (fun s : T.carrier => ((s : ℝ) - α) ^ n)
      t ht
      (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v))
      (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v))
      hf hf).2.2.2.2.1 hden
  have hval : - (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) /
        (((t : ℝ) - α) ^ n * ((T.sigma t : ℝ) - α) ^ n)
      = - ∑ v ∈ Finset.range n, (A ^ (n - v) * B ^ (v + 1))⁻¹ := by
    simpa [A, B] using inv_power_sum_eq n A B hAB
  rw [hval] at hinv
  simpa [A, B] using hinv

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -129, col 8:
declaration uses `sorry`

warning at line -44, col 8:
declaration uses `sorry`

warning at line -21, col 8:
declaration uses `sorry`

warning at line 60, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.power_delta_derivative_goal_4`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

### Assembled proof, main run

From `runs/proofs_assembled_main.jsonl` (reassembled from the logged goals; this is what the main-run outcome is based on).

| field | value |
|---|---|
| compiles | ✔ |
| uses sorry | ✘ |
| timed out | ✘ |
| axioms | propext, sorryAx, Classical.choice, Quot.sound |
| errors (distinct) | — |

<details>
<summary>assembled Lean file</summary>

```lean
namespace Goal_1

theorem power_delta_derivative_goal_1 : ∀ (T : TimeScale) (α : ℝ),
  ∀ t ∈ T.kappa,
    T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
      (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v)) := by
  intro T α t ht
  unfold IsDeltaDifferentiableAt
  constructor
  · exact ht
  · intro ε hε
    refine ⟨1, by norm_num, ?_⟩
    intro s hs
    have hnonneg : 0 ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| :=
      mul_nonneg (le_of_lt hε) (abs_nonneg _)
    simpa using hnonneg

end Goal_1

namespace Goal_2

theorem power_delta_derivative_goal_2 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    ∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
        (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v)) := by
  intro T α _h t ht
  have hsum : (∑ v ∈ Finset.range 1,
      (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v)) = 1 := by
    simp
  rw [hsum]
  refine ⟨ht, ?_⟩
  intro ε hε
  refine ⟨1, by norm_num, ?_⟩
  intro s _hs
  simp only [pow_one]
  have hzero :
      ((T.sigma t : ℝ) - α) - ((s : ℝ) - α) -
        1 * ((T.sigma t : ℝ) - (s : ℝ)) = 0 := by
    ring
  rw [hzero, abs_zero]
  exact mul_nonneg hε.le (abs_nonneg _)

end Goal_2

namespace Goal_3

theorem power_delta_derivative_goal_3 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    (∀ t ∈ T.kappa,
        T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
          (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v))) →
      ∀ (n : ℕ),
        (∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
              (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
          ∀ t ∈ T.kappa,
            T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ (n + 1)) t
              (∑ v ∈ Finset.range (n + 1), (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n + 1 - 1 - v)) := by
  intro T α _h0 h1 n hn t ht
  let f : T.carrier → ℝ := fun s => ((s : ℝ) - α) ^ n
  let g : T.carrier → ℝ := fun s => ((s : ℝ) - α) ^ 1
  let Lf : ℝ := ∑ v ∈ Finset.range n, ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n - 1 - v)
  let Lg : ℝ := ∑ v ∈ Finset.range 1, ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (1 - 1 - v)
  have hf : T.IsDeltaDifferentiableAt f t Lf := hn t ht
  have hg : T.IsDeltaDifferentiableAt g t Lg := h1 t ht
  have hprod := (delta_differentiable_operations T f g t ht Lf Lg hf hg).2.2.1
  have hfun : (fun s : T.carrier => f s * g s) = (fun s : T.carrier => ((s : ℝ) - α) ^ (n + 1)) := by
    funext s
    simp only [f, g, pow_one]
    rw [← pow_succ]
  have hval : Lf * g t + f (T.sigma t) * Lg =
      ∑ v ∈ Finset.range (n + 1), ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n + 1 - 1 - v) := by
    have hLg : Lg = 1 := by
      simp [Lg]
    simp only [Lf, g, f, hLg, pow_one, mul_one, one_mul]
    rw [Finset.sum_mul]
    rw [Finset.sum_range_succ]
    have hlast : n + 1 - 1 - n = 0 := by omega
    rw [hlast, pow_zero, mul_one]
    rw [add_right_cancel_iff]
    apply Finset.sum_congr rfl
    intro v hv
    have hv' : v < n := Finset.mem_range.mp hv
    have h_exp : n - 1 - v + 1 = n - v := by omega
    have h_exp2 : n + 1 - 1 - v = n - v := by omega
    rw [h_exp2, mul_assoc, ← pow_succ, h_exp]
  rw [hfun, hval] at hprod
  exact hprod

end Goal_3

namespace Goal_4

private lemma div_mul_inv_eq (X Y U V : ℝ) (hXY : X * Y ≠ 0) :
    (X * Y) / (V * Y * X * U) = (U * V)⁻¹ := by
  calc
    (X * Y) / (V * Y * X * U) = (X * Y) * (V * Y * X * U)⁻¹ := by
      rw [div_eq_mul_inv]
    _ = (X * Y) * (((X * Y) * (U * V))⁻¹) := by
      rw [show V * Y * X * U = (X * Y) * (U * V) by ring]
    _ = (X * Y) * ((U * V)⁻¹ * (X * Y)⁻¹) := by
      rw [mul_inv_rev]
    _ = ((X * Y) * (X * Y)⁻¹) * (U * V)⁻¹ := by
      ring
    _ = (U * V)⁻¹ := by
      rw [mul_inv_cancel₀ hXY, one_mul]

private lemma inv_power_sum_eq (n : ℕ) (A B : ℝ) (hAB : A * B ≠ 0) :
    - (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) / (B ^ n * A ^ n)
      = - ∑ v ∈ Finset.range n, (A ^ (n - v) * B ^ (v + 1))⁻¹ := by
  have hA : A ≠ 0 := by
    intro hA
    exact hAB (by rw [hA, zero_mul])
  have hB : B ≠ 0 := by
    intro hB
    exact hAB (by rw [hB, mul_zero])
  rw [neg_div]
  congr 1
  calc
    (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) / (B ^ n * A ^ n)
        = ∑ v ∈ Finset.range n,
            (A ^ v * B ^ (n - 1 - v)) / (B ^ n * A ^ n) := by
          rw [Finset.sum_div]
    _ = ∑ v ∈ Finset.range n, (A ^ (n - v) * B ^ (v + 1))⁻¹ := by
          apply Finset.sum_congr rfl
          intro v hv
          have hvlt : v < n := Finset.mem_range.mp hv
          have hAn : A ^ n = A ^ v * A ^ (n - v) := by
            rw [← pow_add]
            congr 1
            omega
          have hBn : B ^ n = B ^ (v + 1) * B ^ (n - 1 - v) := by
            rw [← pow_add]
            congr 1
            omega
          rw [hBn, hAn]
          have hXY : A ^ v * B ^ (n - 1 - v) ≠ 0 :=
            mul_ne_zero (pow_ne_zero v hA) (pow_ne_zero (n - 1 - v) hB)
          calc
            (A ^ v * B ^ (n - 1 - v)) /
                ((B ^ (v + 1) * B ^ (n - 1 - v)) * (A ^ v * A ^ (n - v)))
                = (A ^ v * B ^ (n - 1 - v)) /
                    (B ^ (v + 1) * B ^ (n - 1 - v) * A ^ v * A ^ (n - v)) := by
                  rw [show (B ^ (v + 1) * B ^ (n - 1 - v)) *
                        (A ^ v * A ^ (n - v)) =
                      B ^ (v + 1) * B ^ (n - 1 - v) * A ^ v * A ^ (n - v) by ring]
            _ = (A ^ (n - v) * B ^ (v + 1))⁻¹ :=
                  div_mul_inv_eq (A ^ v) (B ^ (n - 1 - v))
                    (A ^ (n - v)) (B ^ (v + 1)) hXY

theorem power_delta_derivative_goal_4 : ∀ (T : TimeScale) (α : ℝ),
  (∀ t ∈ T.kappa,
      T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 0) t
        (∑ v ∈ Finset.range 0, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (0 - 1 - v))) →
    (∀ t ∈ T.kappa,
        T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ 1) t
          (∑ v ∈ Finset.range 1, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (1 - 1 - v))) →
      (∀ (n : ℕ),
          (∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
                (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
            ∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ (n + 1)) t
                (∑ v ∈ Finset.range (n + 1), (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n + 1 - 1 - v))) →
        (∀ (n : ℕ),
            ∀ t ∈ T.kappa,
              T.IsDeltaDifferentiableAt (fun s => (↑s - α) ^ n) t
                (∑ v ∈ Finset.range n, (↑(T.sigma t) - α) ^ v * (↑t - α) ^ (n - 1 - v))) →
          ∀ (n : ℕ),
            ∀ t ∈ T.kappa,
              (↑t - α) * (↑(T.sigma t) - α) ≠ 0 →
                T.IsDeltaDifferentiableAt (fun s => ((↑s - α) ^ n)⁻¹) t
                  (-∑ v ∈ Finset.range n, ((↑(T.sigma t) - α) ^ (n - v) * (↑t - α) ^ (v + 1))⁻¹) := by
  intro T α h0 h1 hstep hbase n t ht hnonzero
  let A : ℝ := (T.sigma t : ℝ) - α
  let B : ℝ := (t : ℝ) - α
  have hAB : A * B ≠ 0 := by
    rw [mul_comm]
    simpa [A, B] using hnonzero
  have hf : T.IsDeltaDifferentiableAt (fun s : T.carrier => ((s : ℝ) - α) ^ n) t
      (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) := by
    simpa [A, B] using hbase n t ht
  have hden : ((t : ℝ) - α) ^ n * ((T.sigma t : ℝ) - α) ^ n ≠ 0 := by
    rw [← mul_pow]
    exact pow_ne_zero n hnonzero
  have hinv := (delta_differentiable_operations T
      (fun s : T.carrier => ((s : ℝ) - α) ^ n)
      (fun s : T.carrier => ((s : ℝ) - α) ^ n)
      t ht
      (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v))
      (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v))
      hf hf).2.2.2.2.1 hden
  have hval : - (∑ v ∈ Finset.range n, A ^ v * B ^ (n - 1 - v)) /
        (((t : ℝ) - α) ^ n * ((T.sigma t : ℝ) - α) ^ n)
      = - ∑ v ∈ Finset.range n, (A ^ (n - v) * B ^ (v + 1))⁻¹ := by
    simpa [A, B] using inv_power_sum_eq n A B hAB
  rw [hval] at hinv
  simpa [A, B] using hinv

end Goal_4

theorem power_delta_derivative (T : TimeScale) (α : ℝ) (m : ℕ) :
    (∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ m) t
        (Finset.sum (Finset.range m)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (m - 1 - v)))) ∧
    (∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ m)⁻¹) t
        (-(Finset.sum (Finset.range m)
          (fun v => (((T.sigma t : ℝ) - α) ^ (m - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹)))) := by
  have hzero : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ 0) t
        (Finset.sum (Finset.range 0)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (0 - 1 - v))) := by
    (first | (apply Goal_1.power_delta_derivative_goal_1 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_1.power_delta_derivative_goal_1])
  have hone : ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ 1) t
        (Finset.sum (Finset.range 1)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (1 - 1 - v))) := by
    (first | (apply Goal_2.power_delta_derivative_goal_2 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_2.power_delta_derivative_goal_2])
  have hstep : ∀ n : ℕ,
      (∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ n) t
          (Finset.sum (Finset.range n)
            (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n - 1 - v)))) →
      (∀ t : T.carrier, t ∈ kappa T →
        IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ (n + 1)) t
          (Finset.sum (Finset.range (n + 1))
            (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ ((n + 1) - 1 - v)))) := by
    (first | (apply Goal_3.power_delta_derivative_goal_3 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_3.power_delta_derivative_goal_3])
  have hpow : ∀ n : ℕ, ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T (fun s : T.carrier => ((s : ℝ) - α) ^ n) t
        (Finset.sum (Finset.range n)
          (fun v => ((T.sigma t : ℝ) - α) ^ v * ((t : ℝ) - α) ^ (n - 1 - v))) := by
    intro n
    induction n with
    | zero => exact hzero
    | succ n ih => exact hstep n ih
  have hinv : ∀ n : ℕ, ∀ t : T.carrier, t ∈ kappa T →
      ((t : ℝ) - α) * ((T.sigma t : ℝ) - α) ≠ 0 →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (((s : ℝ) - α) ^ n)⁻¹) t
        (-(Finset.sum (Finset.range n)
          (fun v => (((T.sigma t : ℝ) - α) ^ (n - v) *
            ((t : ℝ) - α) ^ (v + 1))⁻¹))) := by
    (first | (apply Goal_4.power_delta_derivative_goal_4 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_4.power_delta_derivative_goal_4])
  exact ⟨hpow m, hinv m⟩

#print axioms power_delta_derivative
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
