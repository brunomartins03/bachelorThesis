# unb-AryelKathleenDeAraujoSilva_thm_1_5_6

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 6 |
| PDF page / label / title | 48 / 1.5.6 / See [2, Theorem 2.36] |
| section | 1.5 The Regressive Group |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ? |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
If $p, q \in \mathcal{R}$, then

\begin{itemize}
  \item[(i)] $e_{0}(t, s) \equiv 1$ and $e_{p}(t, t) \equiv 1$;
  \item[(ii)] $e_{p}(\sigma(t), s)=(1+\mu(t) p(t)) e_{p}(t, s)$;
  \item[(iii)] $\frac{1}{e_{p}(t, s)}=e_{\ominus p}(t, s)$;
\end{itemize}

\begin{itemize}
  \item[(iv)] $e_{p}(t, s)=\frac{1}{e_{p}(s, t)}=e_{\ominus p}(s, t)$;
  \item[(v)] $e_{p}(t, s) e_{p}(s, r)=e_{p}(t, r)$;
  \item[(vi)] $e_{p}(t, s) e_{q}(t, s)=e_{p \oplus q}(t, s)$;
  \item[(vii)] $\frac{e_{p}(t, s)}{e_{q}(t, s)}=e_{p \ominus q}(t, s)$;
  \item[(viii)] $\left(\frac{1}{e_{p}(\cdot, s)}\right)^{\Delta}=-\frac{p(t)}{e_{p}^{\sigma}(\cdot, s)}$.
\end{itemize}
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ 表示一个时间尺度。
$\sigma$ 表示前跳算子。
$\mu$ 表示粒度函数。
$x^{\Delta}$ 表示 $x$ 的 delta 导数。
$\mathcal{R}$ 表示回归且 rd-连续函数的集合。
$\oplus$ 表示圈加。
$\ominus$ 表示圈减。
$e_{p}(t,s)$ 表示指数函数。
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_2](unb-AryelKathleenDeAraujoSilva_def_1_5_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_1](unb-AryelKathleenDeAraujoSilva_def_1_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_2](unb-AryelKathleenDeAraujoSilva_def_1_5_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_5_5](unb-AryelKathleenDeAraujoSilva_def_1_5_5.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The theorem concerns time-scale exponentials and delta derivatives, a theory not present in Mathlib, and the closest matches are only unrelated real exponential lemmas.

LeanSearch top hits: `Real.exp_eq_exp_ℝ`, `EReal.expOrderIso_symm`, `Real.exp_neg`, `Real.exp_sub`, `Real.instDivInvMonoid`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00924 |

### Final Lean code

```lean
namespace TimeScale

theorem time_scale_exponential_properties
    (T : TimeScale) (p q : T.carrier → ℝ)
    (hp : p ∈ R_rd T) (hq : q ∈ R_rd T) :
    (∀ s t : T.carrier, timeScaleExp T (fun _ => (0 : ℝ)) t s = 1) ∧
    (∀ t : T.carrier, timeScaleExp T p t t = 1) ∧
    (∀ t s : T.carrier,
      timeScaleExp T p (T.sigma t) s =
        (1 + T.mu t * p t) * timeScaleExp T p t s) ∧
    (∀ t s : T.carrier,
      (timeScaleExp T p t s)⁻¹ = timeScaleExp T (circleNeg T p) t s) ∧
    (∀ t s : T.carrier,
      timeScaleExp T p t s = (timeScaleExp T p s t)⁻¹ ∧
      timeScaleExp T p t s = timeScaleExp T (circleNeg T p) s t) ∧
    (∀ t s r : T.carrier,
      timeScaleExp T p t s * timeScaleExp T p s r =
        timeScaleExp T p t r) ∧
    (∀ t s : T.carrier,
      timeScaleExp T p t s * timeScaleExp T q t s =
        timeScaleExp T (circlePlus T p q) t s) ∧
    (∀ t s : T.carrier,
      timeScaleExp T p t s / timeScaleExp T q t s =
        timeScaleExp T (circleMinus T p q) t s) ∧
    (∀ s : T.carrier, ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T
        (fun u : T.carrier => (timeScaleExp T p u s)⁻¹) t
        (- p t / timeScaleExp T p (T.sigma t) s)) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Theorem (time-scale exponential properties).** Let $\mathbb{T}$ be a time scale, with carrier set $\mathbb{T}$, forward jump operator $\sigma$, and graininess $\mu$. Let $p, q : \mathbb{T} \to \mathbb{R}$ be functions with $p \in \mathcal{R}_{\mathrm{rd}}(\mathbb{T})$ and $q \in \mathcal{R}_{\mathrm{rd}}(\mathbb{T})$, that is, $p$ and $q$ are regressive and rd-continuous. Write $e_p(t,s)$ for the time-scale exponential function, $\ominus p$ for the negated function $\ominus p = -p/(1+\mu p)$, $p \oplus q$ and $p \ominus q$ for the circle-plus and circle-minus operations, and $\mathbb{T}^\kappa$ for the set $\kappa(\mathbb{T})$. Then the following hold.

1. For all $s, t \in \mathbb{T}$, $e_0(t,s) = 1$, where $0$ is the zero function.
2. For all $t \in \mathbb{T}$, $e_p(t,t) = 1$.
3. For all $t, s \in \mathbb{T}$, $e_p(\sigma(t), s) = (1 + \mu(t)\,p(t))\, e_p(t,s)$.
4. For all $t, s \in \mathbb{T}$, $\dfrac{1}{e_p(t,s)} = e_{\ominus p}(t,s)$.
5. For all $t, s \in \mathbb{T}$, $e_p(t,s) = \dfrac{1}{e_p(s,t)}$ and $e_p(t,s) = e_{\ominus p}(s,t)$.
6. For all $t, s, r \in \mathbb{T}$, $e_p(t,s)\, e_p(s,r) = e_p(t,r)$.
7. For all $t, s \in \mathbb{T}$, $e_p(t,s)\, e_q(t,s) = e_{p \oplus q}(t,s)$.
8. For all $t, s \in \mathbb{T}$, $\dfrac{e_p(t,s)}{e_q(t,s)} = e_{p \ominus q}(t,s)$.
9. For all $s \in \mathbb{T}$ and all $t \in \mathbb{T}^\kappa$, the function $u \mapsto \dfrac{1}{e_p(u,s)}$ is $\Delta$-differentiable at $t$, with $\Delta$-derivative
$$\frac{-p(t)}{e_p(\sigma(t), s)}.$$

The theorem is the conjunction of these nine statements.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

The two statements match on objects, hypotheses, conclusions, and quantifiers. Statement B splits items (iv) and (viii) of A into separate parts, and it makes explicit the domain $t \in \mathbb{T}^\kappa$ that the $\Delta$-derivative in (viii) implicitly requires. The "issue" field has no value for "no difference," so I used "none," which falls outside the listed options.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem time_scale_exponential_properties
    (T : TimeScale) (p q : T.carrier → ℝ)
    (hp : p ∈ R_rd T) (hq : q ∈ R_rd T) :
    (∀ s t : T.carrier, timeScaleExp T (fun _ => (0 : ℝ)) t s = 1) ∧
    (∀ t : T.carrier, timeScaleExp T p t t = 1) ∧
    (∀ t s : T.carrier,
      timeScaleExp T p (T.sigma t) s =
        (1 + T.mu t * p t) * timeScaleExp T p t s) ∧
    (∀ t s : T.carrier,
      (timeScaleExp T p t s)⁻¹ = timeScaleExp T (circleNeg T p) t s) ∧
    (∀ t s : T.carrier,
      timeScaleExp T p t s = (timeScaleExp T p s t)⁻¹ ∧
      timeScaleExp T p t s = timeScaleExp T (circleNeg T p) s t) ∧
    (∀ t s r : T.carrier,
      timeScaleExp T p t s * timeScaleExp T p s r =
        timeScaleExp T p t r) ∧
    (∀ t s : T.carrier,
      timeScaleExp T p t s * timeScaleExp T q t s =
        timeScaleExp T (circlePlus T p q) t s) ∧
    (∀ t s : T.carrier,
      timeScaleExp T p t s / timeScaleExp T q t s =
        timeScaleExp T (circleMinus T p q) t s) ∧
    (∀ s : T.carrier, ∀ t : T.carrier, t ∈ kappa T →
      IsDeltaDifferentiableAt T
        (fun u : T.carrier => (timeScaleExp T p u s)⁻¹) t
        (- p t / timeScaleExp T p (T.sigma t) s)) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -828, col 8:
declaration uses `sorry`

warning at line -743, col 8:
declaration uses `sorry`

warning at line -720, col 8:
declaration uses `sorry`

warning at line -697, col 8:
declaration uses `sorry`

warning at line -568, col 8:
declaration uses `sorry`

warning at line -529, col 8:
declaration uses `sorry`

warning at line -513, col 8:
declaration uses `sorry`

warning at line -485, col 8:
declaration uses `sorry`

warning at line -436, col 8:
declaration uses `sorry`

warning at line -426, col 8:
declaration uses `sorry`

warning at line -412, col 8:
declaration uses `sorry`

warning at line -398, col 8:
declaration uses `sorry`

warning at line -340, col 8:
declaration uses `sorry`

warning at line -227, col 8:
declaration uses `sorry`

warning at line -210, col 8:
declaration uses `sorry`

warning at line -190, col 8:
declaration uses `sorry`

warning at line -163, col 8:
declaration uses `sorry`

warning at line -140, col 8:
declaration uses `sorry`

warning at line -60, col 8:
declaration uses `sorry`

warning at line -40, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`
```

</details>
