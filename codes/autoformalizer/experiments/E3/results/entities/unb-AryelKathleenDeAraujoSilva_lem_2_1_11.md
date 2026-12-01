# unb-AryelKathleenDeAraujoSilva_lem_2_1_11

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | lemma |
| dependency depth | 7 |
| PDF page / label / title | 59 / 2.1.11 / See [8, Lemma 3.9] |
| section | 2.1 Iterated Shifts |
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
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.6363636363636364 |

## Informal statement

```latex
Let $t_{0} \in \mathbb{T}$. For $f \in \mathcal{R}$, we have

\begin{equation*}
h(t):=e_{f}(\nu(t), t) \tag{2.6}
\end{equation*}

then

$$
h^{\Delta}(t)=\left(\left(\nu^{\Delta} f^{\nu}\right) \ominus f\right) h(t)
$$

and

\begin{equation*}
e_{f}(\nu(t), t)=e_{f}\left(\nu\left(t_{0}\right), t_{0}\right) \frac{e_{\nu^{\Delta} f^{\nu}}\left(t, t_{0}\right)}{e_{f}\left(t, t_{0}\right)}, \quad \forall t \in \mathbb{T} . \tag{2.7}
\end{equation*}
```

## Informal proof

```latex
Let

$$
h(t):=e_{f}(\nu(t), t) .
$$

By the semigroup property,

$$
\begin{aligned}
h(t) & =e_{f}\left(\nu(t), t_{0}\right) e_{f}\left(t_{0}, t\right) \\
& =e_{f}\left(\nu(t), t_{0}\right) e_{\ominus f}\left(t, t_{0}\right) .
\end{aligned}
$$

Using the product and chain rules, we get

$$
\begin{aligned}
h^{\Delta}(t) & =\left[\left(\nu(t), t_{0}\right)^{\Delta} e_{f}\left(\nu(t), t_{0}\right)\right][(1+\mu(t))(\ominus f)(t)] e_{\ominus f}\left(t, t_{0}\right)+e_{f}\left(\nu(t), t_{0}\right)\left[(\ominus f)(t) e_{\ominus f}\left(t, t_{0}\right)\right] \\
& =\nu^{\Delta}(t) f(\nu(t)) e_{f}\left(\nu(t), t_{0}\right)(1+\mu(t)(\ominus f)(t)) e_{\ominus f}\left(t, t_{0}\right)+e_{f}\left(\nu(t), t_{0}\right)(\ominus f)(t) e_{\ominus f}\left(t, t_{0}\right) \\
& =e_{f}\left(\nu(t), t_{0}\right)\left(e_{\ominus f}\left(t, t_{0}\right)\left[\nu^{\Delta}(t) f(\nu(t))(1+\mu(t)(\ominus f)(t))\right]+e_{f}\left(\nu(t), t_{0}\right) e_{\ominus f}\left(t, t_{0}\right)(\ominus f)(t)\right. \\
& =h(t)\left(\nu^{\Delta}(t) f(\nu(t))(1+\mu(t)(\ominus f)(t))+h(t)(\ominus f)(t)\right. \\
& =h(t)\left[\nu^{\Delta}(t) f(\nu(t))(1+\mu(t)(\ominus f)(t))+(\ominus f)(t)\right] \\
& =h(t) \frac{\nu^{\Delta}(t) f(\nu(t))-f(t)}{1+\mu(t) f(t)} \\
& =h(t)\left(\nu^{\Delta} f(\nu(t)) \ominus f\right)(t) \\
& =h(t)\left(\nu^{\Delta} f^{\nu} \ominus f\right)(t),
\end{aligned}
$$

proving (2.6). To see (2.7), we get from (2.6) that

$$
h(t)=e_{\nu^{\Delta} f^{\nu} \ominus f}\left(t, t_{0}\right) h\left(t_{0}\right)=e_{\nu^{\Delta} f^{\nu} \ominus f}\left(t, t_{0}\right) \cdot e_{f}\left(\nu\left(t_{0}\right), t_{0}\right) .
$$

Hence,

$$
e_{f}(\nu(t), t)=e_{f}\left(\nu\left(t_{0}\right), t_{0}\right) \cdot \frac{e_{\nu^{\Delta} f}\left(t, t_{0}\right)}{e_{f}\left(t, t_{0}\right)}
$$

proving (2.7).
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale; in Chapter 2 it is an isolated time scale.
$\mathcal{R}$ denotes the set of regressive and rd-continuous functions.
$\nu(t)$ denotes the iterated shift operator.
$e_{p}(t,s)$ denotes the exponential function.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_2](unb-AryelKathleenDeAraujoSilva_def_1_5_2.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_2](unb-AryelKathleenDeAraujoSilva_def_2_1_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_2](unb-AryelKathleenDeAraujoSilva_def_1_5_2.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_2](unb-AryelKathleenDeAraujoSilva_def_2_1_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_thm_1_5_6](unb-AryelKathleenDeAraujoSilva_thm_1_5_6.md), [unb-AryelKathleenDeAraujoSilva_thm_1_5_8](unb-AryelKathleenDeAraujoSilva_thm_1_5_8.md), [unb-AryelKathleenDeAraujoSilva_thm_1_2_7](unb-AryelKathleenDeAraujoSilva_thm_1_2_7.md), [unb-AryelKathleenDeAraujoSilva_thm_1_4_2](unb-AryelKathleenDeAraujoSilva_thm_1_4_2.md), [unb-AryelKathleenDeAraujoSilva_lem_2_1_4](unb-AryelKathleenDeAraujoSilva_lem_2_1_4.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement concerns time-scale exponential functions and delta derivatives, which are not formalized in Mathlib; the found declarations only cover ordinary real/complex exponential derivatives.

LeanSearch top hits: `deriv_exp`, `fderiv_exp`, `HasStrictDerivAt.exp`, `deriv_cexp`, `HasDerivAt.exp`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00742 |

### Final Lean code

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.9]): for the iterated shift `ν = σ^ω` and a regressive
rd-continuous function `f`, if `h(t) := e_f(ν(t), t)`, then
`h^Δ(t) = ((ν^Δ f^ν) ⊖ f)(t) h(t)`, and moreover
`e_f(ν(t), t) = e_f(ν(t₀), t₀) e_{ν^Δ f^ν}(t, t₀) / e_f(t, t₀)`. -/
theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, with $\mathbb{T}^\kappa$ its set of points at which the delta derivative is defined. Let $\sigma$ be the forward jump operator, $\mu = \sigma - \mathrm{id}$ the graininess, and $\nu = \sigma^{\omega}$ the $\omega$-fold iterate of $\sigma$, for a fixed $\omega \in \mathbb{N}$.

Let $f : \mathbb{T} \to \mathbb{R}$ be regressive and rd-continuous, that is, $f \in \mathcal{R}_{\mathrm{rd}}(\mathbb{T})$. Let $t_0 \in \mathbb{T}$. Define two functions on $\mathbb{T}$:

- $h(t) = e_f(\nu(t), t)$, the time-scale exponential $e_f(\cdot,\cdot)$ evaluated at $(\nu(t), t)$.
- $g(\tau) = \dfrac{\mu(\nu(\tau))}{\mu(\tau)}\, f(\nu(\tau))$, which is $\nu^{\Delta}(\tau)\, f^{\nu}(\tau)$ with $f^{\nu} = f \circ \nu$.

Then the following two statements hold.

**(1) Delta derivative.** For every $t \in \mathbb{T}^\kappa$, $h$ is delta differentiable at $t$ with
$$
h^{\Delta}(t) = \big((g \ominus f)(t)\big)\, h(t),
$$
where $\ominus$ is the circle-minus operation $(a \ominus b)(t) = \dfrac{a(t) - b(t)}{1 + \mu(t)\, b(t)}$.

**(2) Exponential quotient identity.** For every $t \in \mathbb{T}$,
$$
e_f(\nu(t), t) = \frac{e_f(\nu(t_0), t_0)\; e_g(t, t_0)}{e_f(t, t_0)},
$$
i.e. $h(t) = h(t_0)\, e_g(t,t_0)/e_f(t,t_0)$.

## Notes on the translation

- The Lean file does not include the definitions of `TimeScale`, `R_rd`, `timeScaleExp`, `iteratedShift`, `iteratedShiftComp`, `circleMinus`, `IsDeltaDifferentiableAt`, or `kappa`. I have read them as their standard meanings in time-scale calculus, consistent with the docstring. The formula for $\ominus$ above is the standard one and assumes the usual regressivity condition $1 + \mu f \neq 0$.
- The hypotheses are exactly $f \in \mathcal{R}_{\mathrm{rd}}(\mathbb{T})$ and $t_0 \in \mathbb{T}$, together with the fixed $\omega \in \mathbb{N}$. The restriction $t \in \mathbb{T}^\kappa$ applies only to part (1), not to part (2).
- The statement is a conjunction of (1) and (2).
- The proof is left as `sorry` in the Lean code, so this is a statement only.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements concern the same objects and conclusions. The function $g(\tau) = \frac{\mu(\nu(\tau))}{\mu(\tau)} f(\nu(\tau))$ in B is exactly $\nu^{\Delta} f^{\nu}$ from A, since for $\nu = \sigma^{\omega}$ the derivative is $\nu^{\Delta}(\tau) = \mu(\nu(\tau))/\mu(\tau)$. The circle-minus operation, the delta derivative formula for $h$, and the exponential quotient identity all match, with the same quantifiers. The only differences are presentational: B makes explicit the rd-continuity hypothesis and the $\mathbb{T}^\kappa$ restriction on part (1), which A leaves implicit in its notation $\mathcal{R}$.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.9]): for the iterated shift `ν = σ^ω` and a regressive
rd-continuous function `f`, if `h(t) := e_f(ν(t), t)`, then
`h^Δ(t) = ((ν^Δ f^ν) ⊖ f)(t) h(t)`, and moreover
`e_f(ν(t), t) = e_f(ν(t₀), t₀) e_{ν^Δ f^ν}(t, t₀) / e_f(t, t₀)`. -/
theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1470, col 8:
declaration uses `sorry`

warning at line -1385, col 8:
declaration uses `sorry`

warning at line -1362, col 8:
declaration uses `sorry`

warning at line -1339, col 8:
declaration uses `sorry`

warning at line -1210, col 8:
declaration uses `sorry`

warning at line -1171, col 8:
declaration uses `sorry`

warning at line -1155, col 8:
declaration uses `sorry`

warning at line -1127, col 8:
declaration uses `sorry`

warning at line -1078, col 8:
declaration uses `sorry`

warning at line -1068, col 8:
declaration uses `sorry`

warning at line -1054, col 8:
declaration uses `sorry`

warning at line -1040, col 8:
declaration uses `sorry`

warning at line -982, col 8:
declaration uses `sorry`

warning at line -869, col 8:
declaration uses `sorry`

warning at line -852, col 8:
declaration uses `sorry`

warning at line -832, col 8:
declaration uses `sorry`

warning at line -805, col 8:
declaration uses `sorry`

warning at line -782, col 8:
declaration uses `sorry`

warning at line -702, col 8:
declaration uses `sorry`

warning at line -682, col 8:
declaration uses `sorry`

warning at line -638, col 8:
declaration uses `sorry`

warning at line -586, col 8:
declaration uses `sorry`

warning at line -568, col 8:
declaration uses `sorry`

warning at line -524, col 8:
declaration uses `sorry`

warning at line -499, col 8:
declaration uses `sorry`

warning at line -441, col 8:
declaration uses `sorry`

warning at line -429, col 8:
declaration uses `sorry`

warning at line -353, col 8:
declaration uses `sorry`

warning at line -289, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -225, col 8:
declaration uses `sorry`

warning at line -183, col 8:
declaration uses `sorry`

warning at line -133, col 8:
declaration uses `sorry`

warning at line -68, col 8:
declaration uses `sorry`

warning at line -52, col 8:
declaration uses `sorry`

warning at line -36, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 7, col 8:
declaration uses `sorry`
```

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Partial Structural** |
| outcome, with the finish pass | **Partial Structural** |
| outcome as logged by the run (before reassembly) | Partial Structural |
| goals extracted / solved | 2 / 1 |
| goals not extracted | 0 |
| goals skipped (budget) | 1 |
| cost (skeleton + goals) | $0.27954 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01050 |

```lean
namespace TimeScale

theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  let h : T.carrier → ℝ :=
    fun t => timeScaleExp T f (iteratedShift T ω t) t
  let g : T.carrier → ℝ :=
    fun τ =>
      (T.mu (iteratedShift T ω τ) / T.mu τ) *
        iteratedShiftComp T ω f τ
  have h_semigroup :
      ∀ t : T.carrier,
        h t = timeScaleExp T f (iteratedShift T ω t) t0 *
          timeScaleExp T (circleNeg T f) t t0 := by
    sorry
  have h_delta :
      ∀ (t : T.carrier) (ht : t ∈ kappa T),
        IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t) := by
    sorry
  have h_quotient :
      ∀ t : T.carrier,
        h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0 := by
    sorry
  exact ⟨h_delta, h_quotient⟩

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

theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  let h : T.carrier → ℝ :=
    fun t => timeScaleExp T f (iteratedShift T ω t) t
  let g : T.carrier → ℝ :=
    fun τ =>
      (T.mu (iteratedShift T ω τ) / T.mu τ) *
        iteratedShiftComp T ω f τ
  have h_semigroup :
      ∀ t : T.carrier,
        h t = timeScaleExp T f (iteratedShift T ω t) t0 *
          timeScaleExp T (circleNeg T f) t t0 := by
    sorry
  have h_delta :
      ∀ (t : T.carrier) (ht : t ∈ kappa T),
        IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t) := by
    sorry
  have h_quotient :
      ∀ t : T.carrier,
        h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0 := by
    sorry
  exact ⟨h_delta, h_quotient⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1472, col 8:
declaration uses `sorry`

warning at line -1387, col 8:
declaration uses `sorry`

warning at line -1364, col 8:
declaration uses `sorry`

warning at line -1341, col 8:
declaration uses `sorry`

warning at line -1212, col 8:
declaration uses `sorry`

warning at line -1173, col 8:
declaration uses `sorry`

warning at line -1157, col 8:
declaration uses `sorry`

warning at line -1129, col 8:
declaration uses `sorry`

warning at line -1080, col 8:
declaration uses `sorry`

warning at line -1070, col 8:
declaration uses `sorry`

warning at line -1056, col 8:
declaration uses `sorry`

warning at line -1042, col 8:
declaration uses `sorry`

warning at line -984, col 8:
declaration uses `sorry`

warning at line -871, col 8:
declaration uses `sorry`

warning at line -854, col 8:
declaration uses `sorry`

warning at line -834, col 8:
declaration uses `sorry`

warning at line -807, col 8:
declaration uses `sorry`

warning at line -784, col 8:
declaration uses `sorry`

warning at line -704, col 8:
declaration uses `sorry`

warning at line -684, col 8:
declaration uses `sorry`

warning at line -640, col 8:
declaration uses `sorry`

warning at line -588, col 8:
declaration uses `sorry`

warning at line -570, col 8:
declaration uses `sorry`

warning at line -526, col 8:
declaration uses `sorry`

warning at line -501, col 8:
declaration uses `sorry`

warning at line -443, col 8:
declaration uses `sorry`

warning at line -431, col 8:
declaration uses `sorry`

warning at line -355, col 8:
declaration uses `sorry`

warning at line -291, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -277, col 8:
declaration uses `sorry`

warning at line -227, col 8:
declaration uses `sorry`

warning at line -185, col 8:
declaration uses `sorry`

warning at line -135, col 8:
declaration uses `sorry`

warning at line -70, col 8:
declaration uses `sorry`

warning at line -54, col 8:
declaration uses `sorry`

warning at line -38, col 8:
declaration uses `sorry`

warning at line -14, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.iteratedShift_exponential_quotient`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

### Goals (main run)

#### Goal 1 · success

```lean
theorem iteratedShift_exponential_quotient_goal_1 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      ∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0 := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01900 |

<details>
<summary>final code</summary>

```lean
theorem iteratedShift_exponential_quotient_goal_1 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      ∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0 := by
  intro T ω f hf t0
  dsimp only
  intro t
  have hprops := time_scale_exponential_properties T f f hf hf
  obtain ⟨_, _, _, _, h5, h6, _, _, _⟩ := hprops
  calc
    timeScaleExp T f (iteratedShift T ω t) t
        = timeScaleExp T f (iteratedShift T ω t) t0 *
            timeScaleExp T f t0 t := (h6 (iteratedShift T ω t) t0 t).symm
    _ = timeScaleExp T f (iteratedShift T ω t) t0 *
            timeScaleExp T (circleNeg T f) t t0 := by rw [(h5 t0 t).2]
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem iteratedShift_exponential_quotient_goal_1 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      ∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0 := by
  intro T ω f hf t0
  dsimp only
  intro t
  have hprops := time_scale_exponential_properties T f f hf hf
  obtain ⟨_, _, _, _, h5, h6, _, _, _⟩ := hprops
  calc
    timeScaleExp T f (iteratedShift T ω t) t
        = timeScaleExp T f (iteratedShift T ω t) t0 *
            timeScaleExp T f t0 t := (h6 (iteratedShift T ω t) t0 t).symm
    _ = timeScaleExp T f (iteratedShift T ω t) t0 *
            timeScaleExp T (circleNeg T f) t t0 := by rw [(h5 t0 t).2]
```

Compiler feedback sent back to the model:

```
warning at line -1474, col 8:
declaration uses `sorry`

warning at line -1389, col 8:
declaration uses `sorry`

warning at line -1366, col 8:
declaration uses `sorry`

warning at line -1343, col 8:
declaration uses `sorry`

warning at line -1214, col 8:
declaration uses `sorry`

warning at line -1175, col 8:
declaration uses `sorry`

warning at line -1159, col 8:
declaration uses `sorry`

warning at line -1131, col 8:
declaration uses `sorry`

warning at line -1082, col 8:
declaration uses `sorry`

warning at line -1072, col 8:
declaration uses `sorry`

warning at line -1058, col 8:
declaration uses `sorry`

warning at line -1044, col 8:
declaration uses `sorry`

warning at line -986, col 8:
declaration uses `sorry`

warning at line -873, col 8:
declaration uses `sorry`

warning at line -856, col 8:
declaration uses `sorry`

warning at line -836, col 8:
declaration uses `sorry`

warning at line -809, col 8:
declaration uses `sorry`

warning at line -786, col 8:
declaration uses `sorry`

warning at line -706, col 8:
declaration uses `sorry`

warning at line -686, col 8:
declaration uses `sorry`

warning at line -642, col 8:
declaration uses `sorry`

warning at line -590, col 8:
declaration uses `sorry`

warning at line -572, col 8:
declaration uses `sorry`

warning at line -528, col 8:
declaration uses `sorry`

warning at line -503, col 8:
declaration uses `sorry`

warning at line -445, col 8:
declaration uses `sorry`

warning at line -433, col 8:
declaration uses `sorry`

warning at line -357, col 8:
declaration uses `sorry`

warning at line -293, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -279, col 8:
declaration uses `sorry`

warning at line -229, col 8:
declaration uses `sorry`

warning at line -187, col 8:
declaration uses `sorry`

warning at line -137, col 8:
declaration uses `sorry`

warning at line -72, col 8:
declaration uses `sorry`

warning at line -56, col 8:
declaration uses `sorry`

warning at line -40, col 8:
declaration uses `sorry`

warning at line -16, col 8:
declaration uses `sorry`

warning at line 5, col 10:
Variable name `g` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 1, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.iteratedShift_exponential_quotient_goal_1`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

#### Goal 2 · failed

```lean
theorem iteratedShift_exponential_quotient_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      (∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0) →
        ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt h t (T.circleMinus g f t * h t) := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.25004 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

namespace TimeScale

theorem iteratedShift_exponential_quotient_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      (∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0) →
        ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt h t (T.circleMinus g f t * h t) := by
  intro T ω f hf t0
  dsimp only
  intro hh t ht
  let A : T.carrier → ℝ := fun u => timeScaleExp T f (T.iteratedShift ω u) t0
  let B : T.carrier → ℝ := fun u => (timeScaleExp T f u t0)⁻¹
  let A' : ℝ := T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * A t)
  let B' : ℝ := - f t / timeScaleExp T f (T.sigma t) t0
  have hshift : T.iteratedShift ω (T.sigma t) = T.sigma (T.iteratedShift ω t) := by
    have := congrFun (sigma_comp_iteratedShift T ω) t
    simpa [Function.comp_apply] using this.symm
  have hA_sigma : A (T.sigma t) =
      (1 + T.mu (T.iteratedShift ω t) * f (T.iteratedShift ω t)) * A t := by
    simp only [A]
    rw [hshift]
    exact (time_scale_exponential_properties T f f hf hf).2.2.1 (T.iteratedShift ω t) t0
  have hB_sigma : B (T.sigma t) = (1 / (1 + T.mu t * f t)) * B t := by
    simp only [B]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, mul_inv]
    simp only [one_div]
  have hB'_eq : B' = circleNeg T f t * B t := by
    simp only [B', B, circleNeg]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, div_eq_mul_inv, div_eq_mul_inv, mul_inv]
    ring
  have hA : IsDeltaDifferentiableAt T A t A' := by
    have hcomp := iteratedShift_comp_deltaDerivative T ω
        (fun u => timeScaleExp T f u t0) t ht
        (f (T.iteratedShift ω t) * timeScaleExp T f (T.iteratedShift ω t) t0)
        (by
          by_cases h : T.iteratedShift ω t ∈ T.kappa
          · exact (exponential_solves_regressive_linear_dynamic_equation T ⟨f⟩ hf t0).2
              (T.iteratedShift ω t) h
          · exact IsDeltaDifferentiableAt.of_not_mem_kappa h)
    dsimp only [A, A']
    exact hcomp
  have hB : IsDeltaDifferentiableAt T B t B' := by
    simpa only [B, B'] using (time_scale_exponential_properties T f f hf hf).2.2.2.2.2.2.2.2 t0 t ht
  have hp : IsDeltaDifferentiableAt T (fun u => A u * B u) t
      (A' * B t + A (T.sigma t) * B') :=
    hA.mul hB
  have hprod : IsDeltaDifferentiableAt T (fun u => A u * B u) t
      (circleMinus T
        (fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ)
        f t * (A t * B t)) := by
    convert hp using 1
    by_cases hμ : T.mu t = 0
    · have hσ : T.sigma t = t := by
        apply Subtype.ext
        have := hμ
        simp [TimeScale.mu] at this
        linarith
      simp only [A, B, A', B', circleMinus, iteratedShiftComp_apply, hμ, hσ,
        div_eq_mul_inv]
      ring
    · have hden : 1 + T.mu t * f t ≠ 0 := hf.1 t ht
      simp only [A', B', circleMinus, circleNeg, hA_sigma, hB_sigma, hB'_eq,
        iteratedShiftComp_apply]
      field_simp [hμ, hden]
      ring
  have h_eq : (fun t => timeScaleExp T f (T.iteratedShift ω t) t) = fun u => A u * B u := by
    funext u
    rw [hh u]
    simp only [A, B]
    rw [← (time_scale_exponential_properties T f f hf hf).2.2.2.1 u t0]
  rw [h_eq]
  exact hprod

end TimeScale

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | No goals to be solved; unsolved goals ×2; Type mismatch: After simplification, term; Invalid field `mul`: The environment does not contain `And.mul`, so it is not possible to project the field `mul` from an expression | 4 |
| 2 | ✘ | ✘ | ✘ | Unknown identifier `iteratedShift_mem_kappa`; Type mismatch: After simplification, term; Unknown constant `TimeScale.IsDeltaDifferentiableAt.mul` | 0 |
| 3 | ✘ | ✘ | ✘ | Unknown identifier `isDeltaDifferentiableAt_of_not_mem_kappa`; Type mismatch: After simplification, term; Unknown identifier `isDeltaDifferentiableAt_mul` | 0 |
| 4 | ✘ | ✘ | ✘ | Unknown constant `TimeScale.IsDeltaDifferentiableAt.of_not_mem_kappa`; Invalid field `mul`: The environment does not contain `And.mul`, so it is not possible to project the field `mul` from an expression; Type mismatch | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

namespace TimeScale

theorem iteratedShift_exponential_quotient_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      (∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0) →
        ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt h t (T.circleMinus g f t * h t) := by
  intro T ω f hf t0
  dsimp only
  intro hh t ht
  let A : T.carrier → ℝ := fun u => timeScaleExp T f (T.iteratedShift ω u) t0
  let B : T.carrier → ℝ := fun u => (timeScaleExp T f u t0)⁻¹
  let A' : ℝ := T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * A t)
  let B' : ℝ := - f t / timeScaleExp T f (T.sigma t) t0
  have hshift : T.iteratedShift ω (T.sigma t) = T.sigma (T.iteratedShift ω t) := by
    have := congrFun (sigma_comp_iteratedShift T ω) t
    simpa [Function.comp_apply] using this.symm
  have hA_sigma : A (T.sigma t) =
      (1 + T.mu (T.iteratedShift ω t) * f (T.iteratedShift ω t)) * A t := by
    simp only [A]
    rw [hshift]
    exact (time_scale_exponential_properties T f f hf hf).2.2.1 (T.iteratedShift ω t) t0
  have hB_sigma : B (T.sigma t) = (1 / (1 + T.mu t * f t)) * B t := by
    simp only [B]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, mul_inv]
    simp only [one_div]
    ring
  have hB'_eq : B' = circleNeg T f t * B t := by
    simp only [B', B, circleNeg]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, div_eq_mul_inv, div_eq_mul_inv, mul_inv]
    ring
  have hA : IsDeltaDifferentiableAt T A t A' := by
    have hcomp := iteratedShift_comp_deltaDerivative T ω
        (fun u => timeScaleExp T f u t0) t ht
        (f (T.iteratedShift ω t) * timeScaleExp T f (T.iteratedShift ω t) t0)
        (by
          exact (exponential_solves_regressive_linear_dynamic_equation T ⟨f⟩ hf t0).2
            (T.iteratedShift ω t) (by simp [TimeScale.kappa]))
    simpa [A, A', iteratedShiftComp] using hcomp
  have hB_inv := (time_scale_exponential_properties T f f hf hf).2.2.2.2.2.2.2.2 t0 t ht
  have hB : IsDeltaDifferentiableAt T B t B' := by
    simpa [B, B'] using hB_inv
  have hp : IsDeltaDifferentiableAt T (fun u => A u * B u) t _ := hA.mul hB
  have hAB : (fun u => timeScaleExp T f (T.iteratedShift ω u) u) =
      fun u => A u * B u := by
    funext u
    rw [hh u]
    simp only [A, B]
    congr 1
    have h5 := (time_scale_exponential_properties T f f hf hf).2.2.2.2.1 t0 u
    exact h5.2.symm.trans h5.1
  have hprod : IsDeltaDifferentiableAt T (fun u => A u * B u) t
      (circleMinus T
        (fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ)
        f t * (A t * B t)) := by
    convert hp using 1
    by_cases hμ : T.mu t = 0
    · have hσ : T.sigma t = t := by
        apply Subtype.ext
        have := hμ
        simp [TimeScale.mu] at this
        linarith
      simp only [A, B, A', B', circleMinus, iteratedShiftComp_apply, hμ, hσ,
        div_eq_mul_inv]
      ring
    · have hden : 1 + T.mu t * f t ≠ 0 := hf.1 t ht
      simp only [A', B', circleMinus, circleNeg, hA_sigma, hB_sigma, hB'_eq,
        iteratedShiftComp_apply]
      field_simp [hμ, hden]
      ring
  rw [hAB]
  rw [congrFun hAB t]
  exact hprod

end TimeScale

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 32, col 4:
No goals to be solved

error at line 44, col 35:
unsolved goals
T : TimeScale
ω : ℕ
f : ↑T.carrier → ℝ
hf : f ∈ T.R_rd
t0 : ↑T.carrier
hh :
  ∀ (t : ↑T.carrier),
    T.timeScaleExp f (T.iteratedShift ω t) t =
      T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0
t : ↑T.carrier
ht : t ∈ T.kappa
A : ↑T.carrier → ℝ := fun u => T.timeScaleExp f (T.iteratedShift ω u) t0
B : ↑T.carrier → ℝ := fun u => (T.timeScaleExp f u t0)⁻¹
A' : ℝ := T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * A t)
B' : ℝ := -f t / T.timeScaleExp f (T.sigma t) t0
hshift : T.iteratedShift ω (T.sigma t) = T.sigma (T.iteratedShift ω t)
hA_sigma : A (T.sigma t) = (1 + T.mu (T.iteratedShift ω t) * f (T.iteratedShift ω t)) * A t
hB_sigma : B (T.sigma t) = 1 / (1 + T.mu t * f t) * B t
hB'_eq : B' = T.circleNeg f t * B t
⊢ ¬T.IsLeftScatteredMax (T.iteratedShift ω t)

error at line 45, col 4:
Type mismatch: After simplification, term
  hcomp
 has type
  T.IsDeltaDifferentiableAt ((fun u => T.timeScaleExp f u t0) ∘ T.iteratedShift ω) t
    (T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * T.timeScaleExp f (T.iteratedShift ω t) t0))
but is expected to have type
  T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp f (T.iteratedShift ω u) t0) t
    (T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * T.timeScaleExp f (T.iteratedShift ω t) t0))

error at line 49, col 69:
Invalid field `mul`: The environment does not contain `And.mul`, so it is not possible to project the field `mul` from an expression
  hA
of type
  t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑t| < δ → |A (T.sigma t) - A s - A' * (↑(T.sigma t) - ↑s)| ≤ ε * |↑(T.sigma t) - ↑s|

error at line 11, col 84:
unsolved goals
T : TimeScale
ω : ℕ
f : ↑T.carrier → ℝ
hf : f ∈ T.R_rd
t0 : ↑T.carrier
hh :
  ∀ (t : ↑T.carrier),
    T.timeScaleExp f (T.iteratedShift ω t) t =
      T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0
t : ↑T.carrier
ht : t ∈ T.kappa
A : ↑T.carrier → ℝ := fun u => T.timeScaleExp f (T.iteratedShift ω u) t0
B : ↑T.carrier → ℝ := fun u => (T.timeScaleExp f u t0)⁻¹
A' : ℝ := T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * A t)
B' : ℝ := -f t / T.timeScaleExp f (T.sigma t) t0
hshift : T.iteratedShift ω (T.sigma t) = T.sigma (T.iteratedShift ω t)
hA_sigma : A (T.sigma t) = (1 + T.mu (T.iteratedShift ω t) * f (T.iteratedShift ω t)) * A t
hB_sigma : B (T.sigma t) = 1 / (1 + T.mu t * f t) * B t
hB'_eq : B' = T.circleNeg f t * B t
hA : T.IsDeltaDifferentiableAt A t A'
hB_inv : T.IsDeltaDifferentiableAt (fun u => (T.timeScaleExp f u t0)⁻¹) t (-f t / T.timeScaleExp f (T.sigma t) t0)
hB : T.IsDeltaDifferentiableAt B t B'
⊢ T.IsDeltaDifferentiableAt (fun t => T.timeScaleExp f (T.iteratedShift ω t) t) t
    (T.circleMinus (fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ) f t *
      T.timeScaleExp f (T.iteratedShift ω t) t)
```

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

- leansearch `time scale delta derivative product rule` → `deriv_smul`, `HasDerivAt.fun_mul`, `HasStrictDerivAt.smul`, `HasDerivAt.clm_apply`, `deriv_mul`, `HasStrictDerivAt.fun_finset_prod`, `HasDerivAt.smul`, `HasStrictDerivAt.fun_mul`

- loogle `timeScaleExp` → (no hits) · error: unknown identifier 'timeScaleExp'

- leansearch `time scale exponential function derivative regressive` → `hasDerivAt_exp`, `Real.hasDerivAt_exp`, `Real.deriv_exp`, `hasStrictDerivAt_exp`, `Real.hasStrictDerivAt_exp`, `deriv_exp`, `ProbabilityTheory.hasDerivAt_neg_exp_mul_exp`, `HasDerivWithinAt.exp`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

namespace TimeScale

theorem iteratedShift_exponential_quotient_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      (∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0) →
        ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt h t (T.circleMinus g f t * h t) := by
  intro T ω f hf t0
  dsimp only
  intro hh t ht
  let A : T.carrier → ℝ := fun u => timeScaleExp T f (T.iteratedShift ω u) t0
  let B : T.carrier → ℝ := fun u => (timeScaleExp T f u t0)⁻¹
  let A' : ℝ := T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * A t)
  let B' : ℝ := - f t / timeScaleExp T f (T.sigma t) t0
  have hshift : T.iteratedShift ω (T.sigma t) = T.sigma (T.iteratedShift ω t) := by
    have := congrFun (sigma_comp_iteratedShift T ω) t
    simpa [Function.comp_apply] using this.symm
  have hA_sigma : A (T.sigma t) =
      (1 + T.mu (T.iteratedShift ω t) * f (T.iteratedShift ω t)) * A t := by
    simp only [A]
    rw [hshift]
    exact (time_scale_exponential_properties T f f hf hf).2.2.1 (T.iteratedShift ω t) t0
  have hB_sigma : B (T.sigma t) = (1 / (1 + T.mu t * f t)) * B t := by
    simp only [B]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, mul_inv]
    simp only [one_div]
  have hB'_eq : B' = circleNeg T f t * B t := by
    simp only [B', B, circleNeg]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, div_eq_mul_inv, div_eq_mul_inv, mul_inv]
    ring
  have hν : T.iteratedShift ω t ∈ T.kappa := by
    -- This is the questionable step. We assume the iterated shift maps kappa into kappa.
    -- In the formalization there may be a lemma for this.
    exact iteratedShift_mem_kappa T ω t ht
  have hA : IsDeltaDifferentiableAt T A t A' := by
    have hcomp := iteratedShift_comp_deltaDerivative T ω
        (fun u => timeScaleExp T f u t0) t ht
        (f (T.iteratedShift ω t) * timeScaleExp T f (T.iteratedShift ω t) t0)
        (by
          exact (exponential_solves_regressive_linear_dynamic_equation T ⟨f⟩ hf t0).2
            (T.iteratedShift ω t) hν)
    simpa [A, A', iteratedShiftComp] using hcomp
  have hB_inv := (time_scale_exponential_properties T f f hf hf).2.2.2.2.2.2.2.2 t0 t ht
  have hB : IsDeltaDifferentiableAt T B t B' := by
    simpa [B, B'] using hB_inv
  have hp : IsDeltaDifferentiableAt T (fun u => A u * B u) t
      (A' * B t + A (T.sigma t) * B') :=
    IsDeltaDifferentiableAt.mul hA hB
  have hAB : (fun u => timeScaleExp T f (T.iteratedShift ω u) u) =
      fun u => A u * B u := by
    funext u
    rw [hh u]
    simp only [A, B]
    congr 1
    have h5 := (time_scale_exponential_properties T f f hf hf).2.2.2.2.1 t0 u
    exact h5.2.symm.trans h5.1
  have hprod : IsDeltaDifferentiableAt T (fun u => A u * B u) t
      (circleMinus T
        (fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ)
        f t * (A t * B t)) := by
    convert hp using 1
    by_cases hμ : T.mu t = 0
    · have hσ : T.sigma t = t := by
        apply Subtype.ext
        have := hμ
        simp [TimeScale.mu] at this
        linarith
      simp only [A, B, A', B', circleMinus, iteratedShiftComp_apply, hμ, hσ,
        div_eq_mul_inv]
      ring
    · have hden : 1 + T.mu t * f t ≠ 0 := hf.1 t ht
      simp only [A', B', circleMinus, circleNeg, hA_sigma, hB_sigma, hB'_eq,
        iteratedShiftComp_apply]
      field_simp [hμ, hden]
      ring
  rw [hAB]
  rw [congrFun hAB t]
  exact hprod

end TimeScale

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 40, col 10:
Unknown identifier `iteratedShift_mem_kappa`

error at line 48, col 4:
Type mismatch: After simplification, term
  hcomp
 has type
  T.IsDeltaDifferentiableAt ((fun u => T.timeScaleExp f u t0) ∘ T.iteratedShift ω) t
    (T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * T.timeScaleExp f (T.iteratedShift ω t) t0))
but is expected to have type
  T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp f (T.iteratedShift ω u) t0) t
    (T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * T.timeScaleExp f (T.iteratedShift ω t) t0))

error at line 54, col 4:
Unknown constant `TimeScale.IsDeltaDifferentiableAt.mul`
```

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

namespace TimeScale

theorem iteratedShift_exponential_quotient_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      (∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0) →
        ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt h t (T.circleMinus g f t * h t) := by
  intro T ω f hf t0
  dsimp only
  intro hh t ht
  let A : T.carrier → ℝ := fun u => timeScaleExp T f (T.iteratedShift ω u) t0
  let B : T.carrier → ℝ := fun u => (timeScaleExp T f u t0)⁻¹
  let A' : ℝ := T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * A t)
  let B' : ℝ := - f t / timeScaleExp T f (T.sigma t) t0
  have hshift : T.iteratedShift ω (T.sigma t) = T.sigma (T.iteratedShift ω t) := by
    have := congrFun (sigma_comp_iteratedShift T ω) t
    simpa [Function.comp_apply] using this.symm
  have hA_sigma : A (T.sigma t) =
      (1 + T.mu (T.iteratedShift ω t) * f (T.iteratedShift ω t)) * A t := by
    simp only [A]
    rw [hshift]
    exact (time_scale_exponential_properties T f f hf hf).2.2.1 (T.iteratedShift ω t) t0
  have hB_sigma : B (T.sigma t) = (1 / (1 + T.mu t * f t)) * B t := by
    simp only [B]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, mul_inv]
    simp only [one_div]
  have hB'_eq : B' = circleNeg T f t * B t := by
    simp only [B', B, circleNeg]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, div_eq_mul_inv, div_eq_mul_inv, mul_inv]
    ring
  have hA : IsDeltaDifferentiableAt T A t A' := by
    have hcomp := iteratedShift_comp_deltaDerivative T ω
        (fun u => timeScaleExp T f u t0) t ht
        (f (T.iteratedShift ω t) * timeScaleExp T f (T.iteratedShift ω t) t0)
        (by
          by_cases h : T.iteratedShift ω t ∈ T.kappa
          · exact (exponential_solves_regressive_linear_dynamic_equation T ⟨f⟩ hf t0).2
              (T.iteratedShift ω t) h
          · exact isDeltaDifferentiableAt_of_not_mem_kappa T _ _ _ h)
    simpa [A, A', iteratedShiftComp, Function.comp_apply] using hcomp
  have hB_inv := (time_scale_exponential_properties T f f hf hf).2.2.2.2.2.2.2.2 t0 t ht
  have hB : IsDeltaDifferentiableAt T B t B' := by
    simpa [B, B'] using hB_inv
  have hp : IsDeltaDifferentiableAt T (fun u => A u * B u) t
      (A' * B t + A (T.sigma t) * B') :=
    isDeltaDifferentiableAt_mul hA hB
  have hAB : (fun u => timeScaleExp T f (T.iteratedShift ω u) u) =
      fun u => A u * B u := by
    funext u
    rw [hh u]
    simp only [A, B]
    congr 1
    have h5 := (time_scale_exponential_properties T f f hf hf).2.2.2.2.1 t0 u
    exact h5.2.symm.trans h5.1
  have hprod : IsDeltaDifferentiableAt T (fun u => A u * B u) t
      (circleMinus T
        (fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ)
        f t * (A t * B t)) := by
    convert hp using 1
    by_cases hμ : T.mu t = 0
    · have hσ : T.sigma t = t := by
        apply Subtype.ext
        have := hμ
        simp [TimeScale.mu] at this
        linarith
      simp only [A, B, A', B', circleMinus, iteratedShiftComp_apply, hμ, hσ,
        div_eq_mul_inv]
      ring
    · have hden : 1 + T.mu t * f t ≠ 0 := hf.1 t ht
      simp only [A', B', circleMinus, circleNeg, hA_sigma, hB_sigma, hB'_eq,
        iteratedShiftComp_apply]
      field_simp [hμ, hden]
      ring
  rw [hAB]
  rw [congrFun hAB t]
  exact hprod

end TimeScale

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 45, col 18:
Unknown identifier `isDeltaDifferentiableAt_of_not_mem_kappa`

error at line 46, col 4:
Type mismatch: After simplification, term
  hcomp
 has type
  T.IsDeltaDifferentiableAt ((fun u => T.timeScaleExp f u t0) ∘ T.iteratedShift ω) t
    (T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * T.timeScaleExp f (T.iteratedShift ω t) t0))
but is expected to have type
  T.IsDeltaDifferentiableAt (fun u => T.timeScaleExp f (T.iteratedShift ω u) t0) t
    (T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * T.timeScaleExp f (T.iteratedShift ω t) t0))

error at line 52, col 4:
Unknown identifier `isDeltaDifferentiableAt_mul`
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

namespace TimeScale

theorem iteratedShift_exponential_quotient_goal_2 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      (∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0) →
        ∀ t ∈ T.kappa, T.IsDeltaDifferentiableAt h t (T.circleMinus g f t * h t) := by
  intro T ω f hf t0
  dsimp only
  intro hh t ht
  let A : T.carrier → ℝ := fun u => timeScaleExp T f (T.iteratedShift ω u) t0
  let B : T.carrier → ℝ := fun u => (timeScaleExp T f u t0)⁻¹
  let A' : ℝ := T.mu (T.iteratedShift ω t) / T.mu t * (f (T.iteratedShift ω t) * A t)
  let B' : ℝ := - f t / timeScaleExp T f (T.sigma t) t0
  have hshift : T.iteratedShift ω (T.sigma t) = T.sigma (T.iteratedShift ω t) := by
    have := congrFun (sigma_comp_iteratedShift T ω) t
    simpa [Function.comp_apply] using this.symm
  have hA_sigma : A (T.sigma t) =
      (1 + T.mu (T.iteratedShift ω t) * f (T.iteratedShift ω t)) * A t := by
    simp only [A]
    rw [hshift]
    exact (time_scale_exponential_properties T f f hf hf).2.2.1 (T.iteratedShift ω t) t0
  have hB_sigma : B (T.sigma t) = (1 / (1 + T.mu t * f t)) * B t := by
    simp only [B]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, mul_inv]
    simp only [one_div]
  have hB'_eq : B' = circleNeg T f t * B t := by
    simp only [B', B, circleNeg]
    have h3 := (time_scale_exponential_properties T f f hf hf).2.2.1 t t0
    rw [h3, div_eq_mul_inv, div_eq_mul_inv, mul_inv]
    ring
  have hA : IsDeltaDifferentiableAt T A t A' := by
    have hcomp := iteratedShift_comp_deltaDerivative T ω
        (fun u => timeScaleExp T f u t0) t ht
        (f (T.iteratedShift ω t) * timeScaleExp T f (T.iteratedShift ω t) t0)
        (by
          by_cases h : T.iteratedShift ω t ∈ T.kappa
          · exact (exponential_solves_regressive_linear_dynamic_equation T ⟨f⟩ hf t0).2
              (T.iteratedShift ω t) h
          · exact IsDeltaDifferentiableAt.of_not_mem_kappa h)
    dsimp only [A, A']
    exact hcomp
  have hB : IsDeltaDifferentiableAt T B t B' := by
    simpa only [B, B'] using (time_scale_exponential_properties T f f hf hf).2.2.2.2.2.2.2.2 t0 t ht
  have hp : IsDeltaDifferentiableAt T (fun u => A u * B u) t
      (A' * B t + A (T.sigma t) * B') :=
    hA.mul hB
  have hprod : IsDeltaDifferentiableAt T (fun u => A u * B u) t
      (circleMinus T
        (fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ)
        f t * (A t * B t)) := by
    convert hp using 1
    by_cases hμ : T.mu t = 0
    · have hσ : T.sigma t = t := by
        apply Subtype.ext
        have := hμ
        simp [TimeScale.mu] at this
        linarith
      simp only [A, B, A', B', circleMinus, iteratedShiftComp_apply, hμ, hσ,
        div_eq_mul_inv]
      ring
    · have hden : 1 + T.mu t * f t ≠ 0 := hf.1 t ht
      simp only [A', B', circleMinus, circleNeg, hA_sigma, hB_sigma, hB'_eq,
        iteratedShiftComp_apply]
      field_simp [hμ, hden]
      ring
  have h_eq : (fun t => timeScaleExp T f (T.iteratedShift ω t) t) = fun u => A u * B u := by
    funext u
    rw [hh u]
    simp only [A, B]
    rw [← (time_scale_exponential_properties T f f hf hf).2.2.2.1 u t0]
  rw [h_eq]
  exact hprod

end TimeScale

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 45, col 18:
Unknown constant `TimeScale.IsDeltaDifferentiableAt.of_not_mem_kappa`

error at line 52, col 7:
Invalid field `mul`: The environment does not contain `And.mul`, so it is not possible to project the field `mul` from an expression
  hA
of type
  t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑t| < δ → |A (T.sigma t) - A s - A' * (↑(T.sigma t) - ↑s)| ≤ ε * |↑(T.sigma t) - ↑s|

error at line 78, col 2:
Type mismatch
  hprod
has type
  T.IsDeltaDifferentiableAt (fun u => A u * B u) t
    (T.circleMinus (fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ) f t * (A t * B t))
but is expected to have type
  T.IsDeltaDifferentiableAt (fun u => A u * B u) t
    (T.circleMinus (fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ) f t *
      T.timeScaleExp f (T.iteratedShift ω t) t)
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

theorem iteratedShift_exponential_quotient_goal_1 : ∀ (T : TimeScale) (ω : ℕ),
  ∀ f ∈ T.R_rd,
    ∀ (t0 : ↑T.carrier),
      let h := fun t => T.timeScaleExp f (T.iteratedShift ω t) t;
      let g := fun τ => T.mu (T.iteratedShift ω τ) / T.mu τ * T.iteratedShiftComp ω f τ;
      ∀ (t : ↑T.carrier), h t = T.timeScaleExp f (T.iteratedShift ω t) t0 * T.timeScaleExp (T.circleNeg f) t t0 := by
  intro T ω f hf t0
  dsimp only
  intro t
  have hprops := time_scale_exponential_properties T f f hf hf
  obtain ⟨_, _, _, _, h5, h6, _, _, _⟩ := hprops
  calc
    timeScaleExp T f (iteratedShift T ω t) t
        = timeScaleExp T f (iteratedShift T ω t) t0 *
            timeScaleExp T f t0 t := (h6 (iteratedShift T ω t) t0 t).symm
    _ = timeScaleExp T f (iteratedShift T ω t) t0 *
            timeScaleExp T (circleNeg T f) t t0 := by rw [(h5 t0 t).2]

end Goal_1

theorem iteratedShift_exponential_quotient
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (hf : f ∈ R_rd T) (t0 : T.carrier) :
    let h : T.carrier → ℝ :=
      fun t => timeScaleExp T f (iteratedShift T ω t) t
    let g : T.carrier → ℝ :=
      fun τ =>
        (T.mu (iteratedShift T ω τ) / T.mu τ) *
          iteratedShiftComp T ω f τ
    (∀ (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t)) ∧
    (∀ t : T.carrier,
      h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0) := by
  let h : T.carrier → ℝ :=
    fun t => timeScaleExp T f (iteratedShift T ω t) t
  let g : T.carrier → ℝ :=
    fun τ =>
      (T.mu (iteratedShift T ω τ) / T.mu τ) *
        iteratedShiftComp T ω f τ
  have h_semigroup :
      ∀ t : T.carrier,
        h t = timeScaleExp T f (iteratedShift T ω t) t0 *
          timeScaleExp T (circleNeg T f) t t0 := by
    (first | (apply Goal_1.iteratedShift_exponential_quotient_goal_1 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_1.iteratedShift_exponential_quotient_goal_1])
  have h_delta :
      ∀ (t : T.carrier) (ht : t ∈ kappa T),
        IsDeltaDifferentiableAt T h t (circleMinus T g f t * h t) := by
    sorry
  have h_quotient :
      ∀ t : T.carrier,
        h t = h t0 * timeScaleExp T g t t0 / timeScaleExp T f t t0 := by
    sorry
  exact ⟨h_delta, h_quotient⟩

#print axioms iteratedShift_exponential_quotient
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
