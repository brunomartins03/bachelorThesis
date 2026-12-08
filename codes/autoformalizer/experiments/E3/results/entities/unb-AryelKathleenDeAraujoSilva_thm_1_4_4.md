# unb-AryelKathleenDeAraujoSilva_thm_1_4_4

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 2 |
| PDF page / label / title | 41 / 1.4.4 / Chain Rule, see [2, Theorem 1.90] |
| section | 1.4 Chain Rules |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✔ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 1.0 |

## Informal statement

```latex
Let $f: \mathbb{R} \rightarrow \mathbb{R}$ be continuously differentiable and suppose $g: \mathbb{T} \rightarrow \mathbb{R}$ is delta differentiable. Then $f \circ g: \mathbb{T} \rightarrow \mathbb{R}$ is delta differentiable and the formula

$$
(f \circ g)^{\Delta}(t)=\left\{\int_{0}^{1} f^{\prime}\left(g(t)+h \mu(t) g^{\Delta}(t)\right) d h\right\} g^{\Delta}(t)
$$

holds.
```

## Informal proof

```latex
First, of all we apply the Substitution rule from calculus to find

$$
\begin{aligned}
f(g(\sigma(t)))-f(g(t)) & =\int_{g(t)}^{g(\sigma(t))} f^{\prime}(\tau) d \tau \\
& =[g(\sigma(t))-g(t)] \int_{0}^{1} f^{\prime}(h g(\sigma(t))+(1-h) g(t)) d h
\end{aligned}
$$

Let $t \in \mathbb{T}^{\kappa}$ and $\epsilon>0$ be given. Since $g$ is $\Delta$-differentiable at $t$, there exists a neighborhood $U_{1}$ of $t$ such that

$$
\left|g(\sigma(t))-g(s)-g^{\Delta}(t)(\sigma(t)-s)\right| \leq \epsilon^{*}|\sigma(t)-s| \quad \text { for all } \quad s \in U_{1} .
$$

where

$$
\epsilon^{*}=\frac{\epsilon}{1+2 \int_{0}^{1}\left|f^{\prime}(h g(\sigma(t))+(1-h) g(t))\right| d h}
$$

Furthermore, since $f^{\prime}$ is continuous on $\mathbb{R}$, so it is uniformly continuous on closed subsets of $\mathbb{R}$, and hence there exists a neighborhood $U_{2}$ of $t$ such that

$$
\left|f^{\prime}(h g(\sigma(t))+(1-h) g(s))-f^{\prime}(h g(\sigma(t))+(1-h) g(t))\right| \leq \frac{\epsilon}{2\left(\epsilon^{*}+\left|g^{\Delta}(t)\right|\right)} \text { for all } s \in U_{2} \text {. }
$$

Also, note that

$$
|h g(\sigma(t))+(1-h) g(s)-(h g(\sigma(t))+(1-h) g(t))|=(1-h)|g(s)-g(t)| \leq|g(s)-g(t)|
$$

holds for all $0 \leq h \leq 1$. Defining $U=U_{1} \cap U_{2}$ and leting $s \in U$. We put

$$
\alpha=h g(\sigma(t))+(1-h) g(s) \quad \text { and } \quad \beta=h g(\sigma(t))+(1-h) g(t) .
$$

Then, we have

$$
\begin{aligned}
& \left|(f \circ g)(\sigma(t))-(f \circ g)(s)-(\sigma(t)-s) g^{\Delta}(t) \int_{0}^{1} f^{\prime}(\beta) d h\right| \\
& =\left|[g(\sigma(t))-g(s)] \int_{0}^{1} f^{\prime}(\alpha) d h-(\sigma(t)-s) g^{\Delta}(t) \int_{0}^{1} f^{\prime}(\beta) d h\right| \\
& =\left|\left[g(\sigma(t))-g(s)-(\sigma(t)-s) g^{\Delta}(t)\right] \int_{0}^{1} f^{\prime}(\alpha) d h+(\sigma(t)-s) g^{\Delta}(t) \int_{0}^{1}\left(f^{\prime}(\alpha)-f^{\prime}(\beta)\right) d h\right| \\
& \leq\left|g(\sigma(t))-g(s)-(\sigma(t)-s) g^{\Delta}(t)\right| \int_{0}^{1}\left|f^{\prime}(\alpha)\right| d h+|\sigma(t)-s|\left|g^{\Delta}(t)\right| \int_{0}^{1}\left|f^{\prime}(\alpha)-f^{\prime}(\beta)\right| d h \\
& \leq \epsilon^{*}|\sigma(t)-s| \int_{0}^{1}\left|f^{\prime}(\alpha)\right| d h+|\sigma(t)-s|\left|g^{\Delta}(t)\right| \int_{0}^{1}\left|f^{\prime}(\alpha)-f^{\prime}(\beta)\right| d h \\
& \leq \epsilon^{*}|\sigma(t)-s| \int_{0}^{1}\left|f^{\prime}(\beta)\right| d h+\left|\epsilon^{*}+\left|g^{\Delta}(t)\right|\right| \sigma(t)-s\left|\int_{0}^{1}\right| f^{\prime}(\alpha)-f^{\prime}(\beta) \mid d h \\
& \leq \frac{\epsilon}{2}|\sigma(t)-s|+\frac{\epsilon}{2}|\sigma(t)-s| \\
& =\epsilon|\sigma(t)-s| .
\end{aligned}
$$

Thus, $f \circ g$ is $\Delta$-differentiable at $t$ and the derivative is as claimed above.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, a nonempty closed subset of $\mathbb{R}$.
$\mu(t)=\sigma(t)-t$ is the graininess function.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not appear to formalize time scales, delta differentiability, or the time-scale chain rule, and the listed real-analysis chain rules cannot express the delta derivative with graininess μ.

LeanSearch top hits: `derivWithin.scomp`, `fderiv_comp'`, `deriv.scomp_of_eq`, `ContDiff.comp_contDiffAt`, `HasDerivAt.scomp`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00459 |

### Final Lean code

```lean
namespace TimeScale

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}\subseteq\mathbb{R}$ be a time scale, with underlying set $\mathbb{T}$ (`T.carrier`). Write $\sigma$ for the forward jump operator, $\mu(t)=\sigma(t)-t$ for the graininess (`T.mu t`), and $\mathbb{T}^\kappa$ for `kappa T`. Let $g:\mathbb{T}\to\mathbb{R}$ and let $f:\mathbb{R}\to\mathbb{R}$ be continuously differentiable (`ContDiff ℝ 1 f`).

**Hypothesis:** $g$ is $\Delta$-differentiable at every point of $\mathbb{T}^\kappa$ (`IsDeltaDifferentiableOnKappa T g`), and $g^\Delta(t)$ denotes the $\Delta$-derivative (`deltaDerivative T g t _`).

**Conclusion:** For every $t\in\mathbb{T}^\kappa$, the composition $f\circ g:\mathbb{T}\to\mathbb{R}$ is $\Delta$-differentiable at $t$, and

$$
(f\circ g)^\Delta(t)=\left(\int_0^1 f'\bigl(g(t)+h\,\mu(t)\,g^\Delta(t)\bigr)\,dh\right)\cdot g^\Delta(t).
$$

Here $f'$ is the ordinary derivative of $f$ (`deriv f`), and the integral is the Riemann integral over $[0,1]$ of the continuous function $h\mapsto f'(g(t)+h\,\mu(t)\,g^\Delta(t))$.

In words: for every right-scattered-or-dense point $t$ of the time scale where $g$ is $\Delta$-differentiable, $f\circ g$ is $\Delta$-differentiable at $t$, and its $\Delta$-derivative is the average of $f'$ over the segment between $g(t)$ and $g(t)+\mu(t)g^\Delta(t)=g(\sigma(t))$ (in the linear approximation), multiplied by $g^\Delta(t)$. This is the integral form of the time-scale chain rule (Pötzsche's chain rule).

**Note:** The Lean code does not show the definitions of `TimeScale`, `kappa`, `IsDeltaDifferentiableAt`, and `deltaDerivative`. The description above assumes the standard definitions from time-scale calculus. The statement has no extra hypotheses beyond those in the declaration.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements assume the same things: $f$ is continuously differentiable on $\mathbb{R}$, and $g$ is Δ-differentiable at the points of $\mathbb{T}^\kappa$, which is the standard reading of "delta differentiable" on a time scale. Both conclude that $f\circ g$ is Δ-differentiable at those points with the same Pötzsche-type formula, and the integrand is continuous, so the Riemann integral is well defined. The Lean version makes explicit the pointwise quantifier over $\mathbb{T}^\kappa$ that statement A leaves implicit.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -614, col 8:
declaration uses `sorry`

warning at line -529, col 8:
declaration uses `sorry`

warning at line -506, col 8:
declaration uses `sorry`

warning at line -483, col 8:
declaration uses `sorry`

warning at line -354, col 8:
declaration uses `sorry`

warning at line -315, col 8:
declaration uses `sorry`

warning at line -299, col 8:
declaration uses `sorry`

warning at line -271, col 8:
declaration uses `sorry`

warning at line -222, col 8:
declaration uses `sorry`

warning at line -212, col 8:
declaration uses `sorry`

warning at line -198, col 8:
declaration uses `sorry`

warning at line -184, col 8:
declaration uses `sorry`

warning at line -126, col 8:
declaration uses `sorry`

warning at line -13, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`
```

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Partial Structural** |
| outcome, with the finish pass | **Partial Structural** |
| outcome as logged by the run (before reassembly) | Partial Structural |
| goals extracted / solved | 2 / 2 |
| goals not extracted | 3 |
| goals skipped (budget) | 0 |
| cost (skeleton + goals) | $0.08548 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00886 |

```lean
namespace TimeScale

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  intro t ht
  have hsubst :
      f (g (T.sigma t)) - f (g t) =
        ∫ τ in (g t)..(g (T.sigma t)), deriv f τ := by
    sorry
  have hsubst_param :
      f (g (T.sigma t)) - f (g t) =
        (g (T.sigma t) - g t) *
          ∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * (g (T.sigma t) - g t)) := by
    sorry
  have hsigma_g :
      g (T.sigma t) = g t + T.mu t * deltaDerivative T g t (hg t ht) := by
    sorry
  have hderiv_formula :
      (∫ h in (0 : ℝ)..1,
          deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) =
        ∫ h in (0 : ℝ)..1,
          deriv f ((g t) + h * (g (T.sigma t) - g t)) := by
    sorry
  have hmain :
      ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
        ∀ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ →
          |(f (g (T.sigma t)) - f (g s)) -
              ((∫ h in (0 : ℝ)..1,
                  deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
                deltaDerivative T g t (hg t ht)) *
              ((T.sigma t : ℝ) - (s : ℝ))| ≤
            ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    sorry
  exact ⟨ht, hmain⟩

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

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  intro t ht
  have hsubst :
      f (g (T.sigma t)) - f (g t) =
        ∫ τ in (g t)..(g (T.sigma t)), deriv f τ := by
    sorry
  have hsubst_param :
      f (g (T.sigma t)) - f (g t) =
        (g (T.sigma t) - g t) *
          ∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * (g (T.sigma t) - g t)) := by
    sorry
  have hsigma_g :
      g (T.sigma t) = g t + T.mu t * deltaDerivative T g t (hg t ht) := by
    sorry
  have hderiv_formula :
      (∫ h in (0 : ℝ)..1,
          deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) =
        ∫ h in (0 : ℝ)..1,
          deriv f ((g t) + h * (g (T.sigma t) - g t)) := by
    sorry
  have hmain :
      ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
        ∀ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ →
          |(f (g (T.sigma t)) - f (g s)) -
              ((∫ h in (0 : ℝ)..1,
                  deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
                deltaDerivative T g t (hg t ht)) *
              ((T.sigma t : ℝ) - (s : ℝ))| ≤
            ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    sorry
  exact ⟨ht, hmain⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -616, col 8:
declaration uses `sorry`

warning at line -531, col 8:
declaration uses `sorry`

warning at line -508, col 8:
declaration uses `sorry`

warning at line -485, col 8:
declaration uses `sorry`

warning at line -356, col 8:
declaration uses `sorry`

warning at line -317, col 8:
declaration uses `sorry`

warning at line -301, col 8:
declaration uses `sorry`

warning at line -273, col 8:
declaration uses `sorry`

warning at line -224, col 8:
declaration uses `sorry`

warning at line -214, col 8:
declaration uses `sorry`

warning at line -200, col 8:
declaration uses `sorry`

warning at line -186, col 8:
declaration uses `sorry`

warning at line -128, col 8:
declaration uses `sorry`

warning at line -15, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.chain_rule_integral_form`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

### Goals (main run)

#### Goal 1 · success

```lean
theorem chain_rule_integral_form_goal_1 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa) :
  f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01029 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

theorem chain_rule_integral_form_goal_1 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa) :
  f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ := by
  exact (intervalIntegral.integral_deriv_of_contDiffOn_uIcc
    (f := f) (a := g t) (b := g (T.sigma t)) hf.contDiffOn).symm

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 3 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem chain_rule_integral_form_goal_1 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa) :
  f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ := by
  exact (intervalIntegral.integral_deriv_of_contDiffOn_uIcc
    (f := f) (a := g t) (b := g (T.sigma t)) hf.contDiffOn).symm

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -618, col 8:
declaration uses `sorry`

warning at line -533, col 8:
declaration uses `sorry`

warning at line -510, col 8:
declaration uses `sorry`

warning at line -487, col 8:
declaration uses `sorry`

warning at line -358, col 8:
declaration uses `sorry`

warning at line -319, col 8:
declaration uses `sorry`

warning at line -303, col 8:
declaration uses `sorry`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -226, col 8:
declaration uses `sorry`

warning at line -216, col 8:
declaration uses `sorry`

warning at line -202, col 8:
declaration uses `sorry`

warning at line -188, col 8:
declaration uses `sorry`

warning at line -130, col 8:
declaration uses `sorry`

warning at line -17, col 8:
declaration uses `sorry`

warning at line 4, col 25:
Variable name `hg` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 4, col 82:
Variable name `ht` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.TimeScale.chain_rule_integral_form_goal_1`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

- loogle `ContDiff ℝ 1 f -> ∫ x in a..b, deriv f x = f b - f a` → (no hits) · error: Unknown identifier `f`

- loogle `intervalIntegral.integral_deriv_eq_sub` → `intervalIntegral.integral_deriv_eq_sub`

- leansearch `fundamental theorem of calculus integral of derivative equals difference for continuously differentiable function` → `intervalIntegral.integral_derivWithin_uIcc_of_contDiffOn_uIcc`, `intervalIntegral.integral_derivWithin_Icc_of_contDiffOn_Icc`, `intervalIntegral.integral_deriv_of_contDiffOn_uIcc`, `intervalIntegral.integral_deriv_of_contDiffOn_Icc`, `intervalIntegral.integral_eq_sub_of_hasDeriv_right_of_le`, `intervalIntegral.integral_deriv_eq_sub`, `intervalIntegral.integral_eq_sub_of_hasDeriv_right`, `intervalIntegral.integral_unitInterval_deriv_eq_sub`

</details>

#### Goal 2 · success

```lean
theorem chain_rule_integral_form_goal_2 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa)
  (hsubst : f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ) :
  f (g (T.sigma t)) - f (g t) =
    (g (T.sigma t) - g t) * ∫ (h : ℝ) in 0..1, deriv f (g t + h * (g (T.sigma t) - g t)) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 3 |
| cost | $0.06633 |

<details>
<summary>final code</summary>

```lean
theorem chain_rule_integral_form_goal_2 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa)
  (hsubst : f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ) :
  f (g (T.sigma t)) - f (g t) =
    (g (T.sigma t) - g t) * ∫ (h : ℝ) in 0..1, deriv f (g t + h * (g (T.sigma t) - g t)) := by
  set a : ℝ := g t with ha
  set b : ℝ := g (T.sigma t) with hb
  have hsubst' : f b - f a = ∫ τ : ℝ in a..b, deriv f τ := by
    simpa [ha, hb] using hsubst
  rw [hsubst']
  by_cases hc : b - a = 0
  · have hba : b = a := sub_eq_zero.mp hc
    simp [hba]
  · have h := intervalIntegral.integral_comp_mul_add
        (a := (0 : ℝ)) (b := (1 : ℝ)) (c := b - a)
        (fun x : ℝ => deriv f x) hc a
    have h' : (∫ x : ℝ in (0 : ℝ)..(1 : ℝ),
        deriv f (a + x * (b - a))) =
        (b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x := by
      calc
        (∫ x : ℝ in (0 : ℝ)..(1 : ℝ), deriv f (a + x * (b - a)))
            = ∫ x : ℝ in (0 : ℝ)..(1 : ℝ),
                deriv f ((b - a) * x + a) := by
              apply intervalIntegral.integral_congr
              intro x hx
              change deriv f (a + x * (b - a)) =
                deriv f ((b - a) * x + a)
              rw [show a + x * (b - a) = (b - a) * x + a by ring]
        _ = (b - a)⁻¹ • ∫ x : ℝ in ((b - a) * 0 + a)..((b - a) * 1 + a),
                deriv f x := h
        _ = (b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x := by
              simp only [mul_zero, zero_add, mul_one, sub_add_cancel, smul_eq_mul]
    calc
      (∫ x : ℝ in a..b, deriv f x)
          = (b - a) * ((b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x) := by
              rw [← mul_assoc, mul_inv_cancel₀ hc, one_mul]
      _ = (b - a) * ∫ x : ℝ in (0 : ℝ)..(1 : ℝ),
              deriv f (a + x * (b - a)) := by
              rw [h']
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | don't know how to synthesize implicit argument `b`; don't know how to synthesize implicit argument `a`; failed to infer `have` declaration type; Tactic `rewrite` failed: Did not find an occurrence of the pattern | 4 |
| 2 | ✘ | ✘ | ✘ | Tactic `rewrite` failed: Did not find an occurrence of the pattern | 0 |
| 3 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem chain_rule_integral_form_goal_2 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa)
  (hsubst : f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ) :
  f (g (T.sigma t)) - f (g t) =
    (g (T.sigma t) - g t) * ∫ (h : ℝ) in 0..1, deriv f (g t + h * (g (T.sigma t) - g t)) := by
  rw [hsubst]
  by_cases hAB : g (T.sigma t) - g t = 0
  · have hBA : g (T.sigma t) = g t := sub_eq_zero.mp hAB
    simp [hBA]
  · have hInt :
        (∫ h : ℝ in (0 : ℝ)..1,
          deriv f (g t + h * (g (T.sigma t) - g t))) =
        (g (T.sigma t) - g t)⁻¹ *
          ∫ τ : ℝ in g t..g (T.sigma t), deriv f τ := by
      have h := intervalIntegral.integral_comp_mul_add
        (fun x : ℝ => deriv f x) hAB (g t)
      calc
        (∫ h : ℝ in (0 : ℝ)..1,
            deriv f (g t + h * (g (T.sigma t) - g t)))
            = ∫ h : ℝ in (0 : ℝ)..1,
                deriv f ((g (T.sigma t) - g t) * h + g t) := by
              apply intervalIntegral.integral_congr
              intro h hh
              ring
        _ = (g (T.sigma t) - g t)⁻¹ •
              ∫ τ : ℝ in g t..g (T.sigma t), deriv f τ := by
              simpa only [smul_eq_mul, zero_mul, one_mul, zero_add,
                sub_add_cancel] using h
        _ = (g (T.sigma t) - g t)⁻¹ *
              ∫ τ : ℝ in g t..g (T.sigma t), deriv f τ := by
              rw [smul_eq_mul]
    rw [hInt]
    rw [mul_assoc, mul_inv_cancel₀ hAB, one_mul]
```

Compiler feedback sent back to the model:

```
error at line 15, col 16:
don't know how to synthesize implicit argument `b`
  @intervalIntegral.integral_comp_mul_add ℝ Real.normedAddCommGroup RCLike.toInnerProductSpaceReal.toNormedSpace ?m.156
    ?m.157 (g (T.sigma t) - g t) (fun x => deriv f x) hAB (g t)
context:
T : TimeScale
g : ↑T.carrier → ℝ
f : ℝ → ℝ
hf : ContDiff ℝ 1 f
hg : T.IsDeltaDifferentiableOnKappa g
t : ↑T.carrier
ht : t ∈ T.kappa
hsubst : f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ
hAB : ¬g (T.sigma t) - g t = 0
⊢ ℝ

error at line 15, col 16:
don't know how to synthesize implicit argument `a`
  @intervalIntegral.integral_comp_mul_add ℝ Real.normedAddCommGroup RCLike.toInnerProductSpaceReal.toNormedSpace ?m.156
    ?m.157 (g (T.sigma t) - g t) (fun x => deriv f x) hAB (g t)
context:
T : TimeScale
g : ↑T.carrier → ℝ
f : ℝ → ℝ
hf : ContDiff ℝ 1 f
hg : T.IsDeltaDifferentiableOnKappa g
t : ↑T.carrier
ht : t ∈ T.kappa
hsubst : f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ
hAB : ¬g (T.sigma t) - g t = 0
⊢ ℝ

error at line 15, col 11:
failed to infer `have` declaration type

error at line 33, col 8:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  ?a * ?b * ?c
in the target expression
  ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ =
    (g (T.sigma t) - g t) * ((g (T.sigma t) - g t)⁻¹ * ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ)

case neg
T : TimeScale
g : ↑T.carrier → ℝ
f : ℝ → ℝ
hf : ContDiff ℝ 1 f
hg : T.IsDeltaDifferentiableOnKappa g
t : ↑T.carrier
ht : t ∈ T.kappa
hsubst : f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ
hAB : ¬g (T.sigma t) - g t = 0
hInt :
  ∫ (h : ℝ) in 0..1, deriv f (g t + h * (g (T.sigma t) - g t)) =
    (g (T.sigma t) - g t)⁻¹ * ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ
⊢ ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ =
    (g (T.sigma t) - g t) * ((g (T.sigma t) - g t)⁻¹ * ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ)
```

- loogle `intervalIntegral.integral_comp_mul_add` → `intervalIntegral.integral_comp_mul_add`

- loogle `∫ x in a..b, f (c + x * d) =` → (no hits) · error: <input>:1:28: unexpected end of input

- loogle `intervalIntegral.integral_congr` → `intervalIntegral.integral_congr`

- loogle `intervalIntegral.integral_comp_mul_add deriv` → (no hits)

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem chain_rule_integral_form_goal_2 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa)
  (hsubst : f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ) :
  f (g (T.sigma t)) - f (g t) =
    (g (T.sigma t) - g t) * ∫ (h : ℝ) in 0..1, deriv f (g t + h * (g (T.sigma t) - g t)) := by
  set a : ℝ := g t with ha
  set b : ℝ := g (T.sigma t) with hb
  have hsubst' : f b - f a = ∫ τ : ℝ in a..b, deriv f τ := by
    simpa [ha, hb] using hsubst
  rw [hsubst']
  by_cases hc : b - a = 0
  · have hba : b = a := sub_eq_zero.mp hc
    rw [hba]
    simp
  · have h := intervalIntegral.integral_comp_mul_add (a := (0 : ℝ)) (b := (1 : ℝ))
        (c := b - a) (fun x : ℝ => deriv f x) hc a
    have h' : (∫ x : ℝ in (0 : ℝ)..(1 : ℝ), deriv f (a + x * (b - a))) =
        (b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x := by
      calc
        (∫ x : ℝ in (0 : ℝ)..(1 : ℝ), deriv f (a + x * (b - a)))
            = ∫ x : ℝ in (0 : ℝ)..(1 : ℝ), deriv f ((b - a) * x + a) := by
              apply intervalIntegral.integral_congr
              intro x hx
              rw [show a + x * (b - a) = (b - a) * x + a by ring]
        _ = (b - a)⁻¹ • ∫ x : ℝ in ((b - a) * 0 + a)..((b - a) * 1 + a), deriv f x := h
        _ = (b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x := by
              simp only [mul_zero, zero_add, mul_one, sub_add_cancel, smul_eq_mul]
    calc
      (∫ x : ℝ in a..b, deriv f x)
          = (b - a) * ((b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x) := by
              rw [← mul_assoc, mul_inv_cancel₀ hc, one_mul]
      _ = (b - a) * ∫ x : ℝ in (0 : ℝ)..(1 : ℝ), deriv f (a + x * (b - a)) := by
              rw [← h']
```

Compiler feedback sent back to the model:

```
error at line 24, col 18:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  a + x * (b - a)
in the target expression
  (fun x => deriv f (a + x * (b - a))) x = (fun x => deriv f ((b - a) * x + a)) x

T : TimeScale
g : ↑T.carrier → ℝ
f : ℝ → ℝ
hf : ContDiff ℝ 1 f
hg : T.IsDeltaDifferentiableOnKappa g
t : ↑T.carrier
ht : t ∈ T.kappa
a : ℝ := g t
ha : a = g t
b : ℝ := g (T.sigma t)
hsubst : f b - f a = ∫ (τ : ℝ) in a..b, deriv f τ
hb : b = g (T.sigma t)
hsubst' : f b - f a = ∫ (τ : ℝ) in a..b, deriv f τ
hc : ¬b - a = 0
h : ∫ (x : ℝ) in 0..1, deriv f ((b - a) * x + a) = (b - a)⁻¹ • ∫ (x : ℝ) in (b - a) * 0 + a..(b - a) * 1 + a, deriv f x
x : ℝ
hx : x ∈ Set.uIcc 0 1
⊢ (fun x => deriv f (a + x * (b - a))) x = (fun x => deriv f ((b - a) * x + a)) x
```

</details>

<details>
<summary>attempt 3</summary>

```lean
theorem chain_rule_integral_form_goal_2 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa)
  (hsubst : f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ) :
  f (g (T.sigma t)) - f (g t) =
    (g (T.sigma t) - g t) * ∫ (h : ℝ) in 0..1, deriv f (g t + h * (g (T.sigma t) - g t)) := by
  set a : ℝ := g t with ha
  set b : ℝ := g (T.sigma t) with hb
  have hsubst' : f b - f a = ∫ τ : ℝ in a..b, deriv f τ := by
    simpa [ha, hb] using hsubst
  rw [hsubst']
  by_cases hc : b - a = 0
  · have hba : b = a := sub_eq_zero.mp hc
    simp [hba]
  · have h := intervalIntegral.integral_comp_mul_add
        (a := (0 : ℝ)) (b := (1 : ℝ)) (c := b - a)
        (fun x : ℝ => deriv f x) hc a
    have h' : (∫ x : ℝ in (0 : ℝ)..(1 : ℝ),
        deriv f (a + x * (b - a))) =
        (b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x := by
      calc
        (∫ x : ℝ in (0 : ℝ)..(1 : ℝ), deriv f (a + x * (b - a)))
            = ∫ x : ℝ in (0 : ℝ)..(1 : ℝ),
                deriv f ((b - a) * x + a) := by
              apply intervalIntegral.integral_congr
              intro x hx
              change deriv f (a + x * (b - a)) =
                deriv f ((b - a) * x + a)
              rw [show a + x * (b - a) = (b - a) * x + a by ring]
        _ = (b - a)⁻¹ • ∫ x : ℝ in ((b - a) * 0 + a)..((b - a) * 1 + a),
                deriv f x := h
        _ = (b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x := by
              simp only [mul_zero, zero_add, mul_one, sub_add_cancel, smul_eq_mul]
    calc
      (∫ x : ℝ in a..b, deriv f x)
          = (b - a) * ((b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x) := by
              rw [← mul_assoc, mul_inv_cancel₀ hc, one_mul]
      _ = (b - a) * ∫ x : ℝ in (0 : ℝ)..(1 : ℝ),
              deriv f (a + x * (b - a)) := by
              rw [h']
```

Compiler feedback sent back to the model:

```
warning at line -618, col 8:
declaration uses `sorry`

warning at line -533, col 8:
declaration uses `sorry`

warning at line -510, col 8:
declaration uses `sorry`

warning at line -487, col 8:
declaration uses `sorry`

warning at line -358, col 8:
declaration uses `sorry`

warning at line -319, col 8:
declaration uses `sorry`

warning at line -303, col 8:
declaration uses `sorry`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -226, col 8:
declaration uses `sorry`

warning at line -216, col 8:
declaration uses `sorry`

warning at line -202, col 8:
declaration uses `sorry`

warning at line -188, col 8:
declaration uses `sorry`

warning at line -130, col 8:
declaration uses `sorry`

warning at line -17, col 8:
declaration uses `sorry`

warning at line 2, col 3:
Variable name `hf` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 2, col 25:
Variable name `hg` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 2, col 82:
Variable name `ht` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 1, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.chain_rule_integral_form_goal_2`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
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
namespace Goal_1

theorem chain_rule_integral_form_goal_1 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa) :
  f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ := by
  exact (intervalIntegral.integral_deriv_of_contDiffOn_uIcc
    (f := f) (a := g t) (b := g (T.sigma t)) hf.contDiffOn).symm

end Goal_1

namespace Goal_2

theorem chain_rule_integral_form_goal_2 (T : TimeScale) (g : ↑T.carrier → ℝ) (f : ℝ → ℝ)
  (hf : ContDiff ℝ 1 f) (hg : T.IsDeltaDifferentiableOnKappa g) (t : ↑T.carrier) (ht : t ∈ T.kappa)
  (hsubst : f (g (T.sigma t)) - f (g t) = ∫ (τ : ℝ) in g t..g (T.sigma t), deriv f τ) :
  f (g (T.sigma t)) - f (g t) =
    (g (T.sigma t) - g t) * ∫ (h : ℝ) in 0..1, deriv f (g t + h * (g (T.sigma t) - g t)) := by
  set a : ℝ := g t with ha
  set b : ℝ := g (T.sigma t) with hb
  have hsubst' : f b - f a = ∫ τ : ℝ in a..b, deriv f τ := by
    simpa [ha, hb] using hsubst
  rw [hsubst']
  by_cases hc : b - a = 0
  · have hba : b = a := sub_eq_zero.mp hc
    simp [hba]
  · have h := intervalIntegral.integral_comp_mul_add
        (a := (0 : ℝ)) (b := (1 : ℝ)) (c := b - a)
        (fun x : ℝ => deriv f x) hc a
    have h' : (∫ x : ℝ in (0 : ℝ)..(1 : ℝ),
        deriv f (a + x * (b - a))) =
        (b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x := by
      calc
        (∫ x : ℝ in (0 : ℝ)..(1 : ℝ), deriv f (a + x * (b - a)))
            = ∫ x : ℝ in (0 : ℝ)..(1 : ℝ),
                deriv f ((b - a) * x + a) := by
              apply intervalIntegral.integral_congr
              intro x hx
              change deriv f (a + x * (b - a)) =
                deriv f ((b - a) * x + a)
              rw [show a + x * (b - a) = (b - a) * x + a by ring]
        _ = (b - a)⁻¹ • ∫ x : ℝ in ((b - a) * 0 + a)..((b - a) * 1 + a),
                deriv f x := h
        _ = (b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x := by
              simp only [mul_zero, zero_add, mul_one, sub_add_cancel, smul_eq_mul]
    calc
      (∫ x : ℝ in a..b, deriv f x)
          = (b - a) * ((b - a)⁻¹ * ∫ x : ℝ in a..b, deriv f x) := by
              rw [← mul_assoc, mul_inv_cancel₀ hc, one_mul]
      _ = (b - a) * ∫ x : ℝ in (0 : ℝ)..(1 : ℝ),
              deriv f (a + x * (b - a)) := by
              rw [h']

end Goal_2

theorem chain_rule_integral_form
    (T : TimeScale) (g : T.carrier → ℝ) (f : ℝ → ℝ)
    (hf : ContDiff ℝ 1 f)
    (hg : IsDeltaDifferentiableOnKappa T g) :
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T (fun s : T.carrier => f (g s)) t
        ((∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
          deltaDerivative T g t (hg t ht)) := by
  intro t ht
  have hsubst :
      f (g (T.sigma t)) - f (g t) =
        ∫ τ in (g t)..(g (T.sigma t)), deriv f τ := by
    (first | (apply Goal_1.chain_rule_integral_form_goal_1 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_1.chain_rule_integral_form_goal_1])
  have hsubst_param :
      f (g (T.sigma t)) - f (g t) =
        (g (T.sigma t) - g t) *
          ∫ h in (0 : ℝ)..1,
            deriv f ((g t) + h * (g (T.sigma t) - g t)) := by
    (first | (apply Goal_2.chain_rule_integral_form_goal_2 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_2.chain_rule_integral_form_goal_2])
  have hsigma_g :
      g (T.sigma t) = g t + T.mu t * deltaDerivative T g t (hg t ht) := by
    sorry
  have hderiv_formula :
      (∫ h in (0 : ℝ)..1,
          deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) =
        ∫ h in (0 : ℝ)..1,
          deriv f ((g t) + h * (g (T.sigma t) - g t)) := by
    sorry
  have hmain :
      ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
        ∀ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ →
          |(f (g (T.sigma t)) - f (g s)) -
              ((∫ h in (0 : ℝ)..1,
                  deriv f ((g t) + h * T.mu t * deltaDerivative T g t (hg t ht))) *
                deltaDerivative T g t (hg t ht)) *
              ((T.sigma t : ℝ) - (s : ℝ))| ≤
            ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    sorry
  exact ⟨ht, hmain⟩

#print axioms chain_rule_integral_form
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
