# unb-AryelKathleenDeAraujoSilva_def_1_5_5

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 5 |
| PDF page / label / title | 48 / 1.5.5 / See [2, Definition 2.21] |
| section | 1.5 The Regressive Group |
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
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.5 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
For $h>0$, let $\xi_{h}: \mathbb{C}_{h} \rightarrow \mathbb{Z}_{h}$ be given by

$$
\xi_{h}(z)=\frac{1}{h} \log (1+z h),
$$

and for $h=0$, we define $\xi_{0}(z)=z$, for all $z \in \mathbb{C}$. Then if $p \in \mathcal{R}$, then we define the exponential function by

$$
e_{p}(t, s)=\exp \left(\int_{s}^{t} \xi_{\mu(\tau)}(p(\tau)) \Delta \tau\right) \quad \text { for } \quad s, t \in \mathbb{T}
$$
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, i.e. a closed and nonempty subset of $\mathbb{R}$.
$\mu(t)=\sigma(t)-t$ is the graininess function.
$\int_{a}^{b} x(t)\Delta t$ denotes the delta integral of $x$ from $a$ to $b$.
$\mathcal{R}$ denotes the set of regressive and rd-continuous functions.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The definition is from time-scale calculus and requires the delta integral, graininess μ, and Hilger exponential on time scales, none of which are present in Mathlib.

LeanSearch top hits: `Complex.exp_def`, `Complex.termCexp`, `NormedSpace.exp`, `Real.expMonoidHom`, `Complex.exp`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01099 |

### Final Lean code

```lean
namespace TimeScale

/-- The function `ξ_h` used in the definition of the time scale exponential:
`ξ_h(z) = (1/h) * log(1 + z*h)` for `h > 0`, and `ξ_0(z) = z`. -/
noncomputable def timeScaleXi (h z : ℝ) : ℝ :=
  if h = 0 then z else (1 / h) * Real.log (1 + z * h)

/-- The time scale exponential function `e_p(t, s)` defined by
`e_p(t, s) = exp(∫_s^t ξ_{μ(τ)}(p(τ)) Δτ)`. -/
noncomputable def timeScaleExp (T : TimeScale) (p : T.carrier → ℝ)
    (t s : T.carrier) : ℝ := by
  classical
  exact
    if h : ∃ F : T.carrier → ℝ,
        IsPreAntiderivative T F (fun τ : T.carrier => timeScaleXi (T.mu τ) (p τ)) then
      let F := Classical.choose h
      let hF := Classical.choose_spec h
      Real.exp (cauchyIntegral T (fun τ : T.carrier => timeScaleXi (T.mu τ) (p τ)) F hF s t)
    else
      1

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Translation

**Setting.** $\mathbb{T}$ is a time scale, a nonempty closed subset of $\mathbb{R}$. For $\tau \in \mathbb{T}$, $\mu(\tau)$ denotes the graininess at $\tau$, and $\mathbb{T}$ is identified with its carrier type. A function $p : \mathbb{T} \to \mathbb{R}$ is given.

**Namespace `TimeScale`.** The declarations below live in this namespace.

**1. The function $\xi_h$.** For $h, z \in \mathbb{R}$, define
$$
\xi_h(z) =
\begin{cases}
z, & \text{if } h = 0,\\[2pt]
\dfrac{1}{h}\,\log(1 + zh), & \text{if } h \neq 0.
\end{cases}
$$
The Lean definition `timeScaleXi` is stated for $h > 0$ in its docstring, but the code handles every $h \neq 0$ with the logarithm formula. The Lean function is `noncomputable`.

**2. The time scale exponential $e_p$.** Let $T$ be a time scale and $p : \mathbb{T} \to \mathbb{R}$. Write $f(\tau) = \xi_{\mu(\tau)}(p(\tau))$ for $\tau \in \mathbb{T}$. For $t, s \in \mathbb{T}$, the value $e_p(t,s)$ is defined as follows:

- If there exists a function $F : \mathbb{T} \to \mathbb{R}$ that is a pre-antiderivative of $f$ (`IsPreAntiderivative T F f`), then choose one such $F$, together with a proof $hF$ that it is a pre-antiderivative of $f$. Then
$$
e_p(t,s) = \exp\!\left( \int_s^t \xi_{\mu(\tau)}(p(\tau))\,\Delta\tau \right),
$$
where the integral is the Cauchy integral on $\mathbb{T}$ of $f$ determined by $F$ and $hF$ (`cauchyIntegral T f F hF s t`).
- Otherwise, $e_p(t,s) = 1$.

**Remarks on interpretation.** The Lean source does not include the definitions of `TimeScale`, `IsPreAntiderivative`, or `cauchyIntegral`, so the translation assumes their standard meanings:

- `IsPreAntiderivative T F f` means $F$ is differentiable on $\mathbb{T}$ in the delta sense with $F^{\Delta} = f$.
- `cauchyIntegral T f F hF s t` is the Cauchy delta-integral $\int_s^t f(\tau)\,\Delta\tau$, computed through the pre-antiderivative $F$. Under the usual fundamental theorem of time-scale calculus this equals $F(t) - F(s)$.

The translation adds no hypotheses and omits none. Because the pre-antiderivative is chosen with `Classical.choose`, the choice is arbitrary when several pre-antiderivatives exist, and the translation does not claim that the resulting value is independent of that choice.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

The two statements define $e_p$ differently. Statement A defines it directly as $\exp\left(\int_s^t \xi_{\mu(\tau)}(p(\tau))\,\Delta\tau\right)$. Statement B makes the value conditional: it uses a chosen pre-antiderivative when one exists and sets $e_p = 1$ otherwise. That fallback branch is not in A, and the integral in B is only well-defined up to the arbitrary choice of pre-antiderivative. The two statements also differ in domain: A has $z \in \mathbb{C}$ with $\xi_h$ defined for $h > 0$, while B works over $\mathbb{R}$ and extends $\xi_h$ to all $h \neq 0$.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- The function `ξ_h` used in the definition of the time scale exponential:
`ξ_h(z) = (1/h) * log(1 + z*h)` for `h > 0`, and `ξ_0(z) = z`. -/
noncomputable def timeScaleXi (h z : ℝ) : ℝ :=
  if h = 0 then z else (1 / h) * Real.log (1 + z * h)

/-- The time scale exponential function `e_p(t, s)` defined by
`e_p(t, s) = exp(∫_s^t ξ_{μ(τ)}(p(τ)) Δτ)`. -/
noncomputable def timeScaleExp (T : TimeScale) (p : T.carrier → ℝ)
    (t s : T.carrier) : ℝ := by
  classical
  exact
    if h : ∃ F : T.carrier → ℝ,
        IsPreAntiderivative T F (fun τ : T.carrier => timeScaleXi (T.mu τ) (p τ)) then
      let F := Classical.choose h
      let hF := Classical.choose_spec h
      Real.exp (cauchyIntegral T (fun τ : T.carrier => timeScaleXi (T.mu τ) (p τ)) F hF s t)
    else
      1

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -804, col 8:
declaration uses `sorry`

warning at line -719, col 8:
declaration uses `sorry`

warning at line -696, col 8:
declaration uses `sorry`

warning at line -673, col 8:
declaration uses `sorry`

warning at line -544, col 8:
declaration uses `sorry`

warning at line -505, col 8:
declaration uses `sorry`

warning at line -489, col 8:
declaration uses `sorry`

warning at line -461, col 8:
declaration uses `sorry`

warning at line -412, col 8:
declaration uses `sorry`

warning at line -402, col 8:
declaration uses `sorry`

warning at line -388, col 8:
declaration uses `sorry`

warning at line -374, col 8:
declaration uses `sorry`

warning at line -316, col 8:
declaration uses `sorry`

warning at line -203, col 8:
declaration uses `sorry`

warning at line -186, col 8:
declaration uses `sorry`

warning at line -166, col 8:
declaration uses `sorry`

warning at line -139, col 8:
declaration uses `sorry`

warning at line -116, col 8:
declaration uses `sorry`

warning at line -36, col 8:
declaration uses `sorry`

warning at line -16, col 8:
declaration uses `sorry`
```

</details>
