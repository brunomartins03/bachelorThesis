# unb-AryelKathleenDeAraujoSilva_thm_1_3_13

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 6 |
| PDF page / label / title | 35 / 1.3.13 / See [2, Theorem 1.77] |
| section | 1.3 Integration |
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
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.75 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.42857142857142855 |

## Informal statement

```latex
If $a, b, c \in \mathbb{T}, \alpha \in \mathbb{R}$, and $f, g \in C_{r d}$, then

\begin{itemize}
  \item[(i)] $\int_{a}^{b}[f(t)+g(t)] \Delta t=\int_{a}^{b} f(t) \Delta t+\int_{a}^{b} g(t) \Delta t$;
  \item[(ii)] $\int_{a}^{b}(\alpha f)(t) \Delta t=\alpha \int_{a}^{b} f(t) \Delta t$;
  \item[(iii)] $\int_{a}^{b} f(t) \Delta t=-\int_{b}^{a} f(t) \Delta t$;
  \item[(iv)] $\int_{a}^{b} f(t) \Delta t=\int_{a}^{c} f(t) \Delta t+\int_{c}^{b} f(t) \Delta t$;
  \item[(v)] $\int_{a}^{b} f(\sigma(t)) g^{\Delta} t \Delta t=(f g)(b)-(f g)(a)-\int_{a}^{b} f^{\Delta}(t) g(t) \Delta t$;
  \item[(vi)] $\int_{a}^{b} f(t) g^{\Delta}(t) \Delta t=(f g)(b)-(f g)(a)-\int_{a}^{b} f^{\Delta}(t) g(\sigma(t)) \Delta t$;
  \item[(vii)] $\int_{a}^{a} f(t) \Delta t=0$;
  \item[(viii)] If $|f(t)| \leq g(t)$ on $[a, b)$, then
$$
\left|\int_{a}^{b} f(t) \Delta t\right| \leq \int_{a}^{b} g(t) \Delta t
$$
  \item[(ix)] If $f(t) \geq 0$ for all $a \leq t<b$, then $\int_{a}^{b} f(t) \Delta t \geq 0$.
\end{itemize}
```

## Informal proof

```latex
Let $a, b, c \in \mathbb{T}, \alpha \in \mathbb{R}, f, g \in C_{\mathrm{rd}}$, and since $f, g \in C_{\mathrm{rd}}$, by Theorem 1.3.10, $f$ and $g$ have antiderivatives $F$ and $G$, respectively. This implies that:

\begin{itemize}
  \item[(i)] $F+G$ is an antiderivative of $f+g$, so that
$$
\begin{aligned}
\int_{a}^{b}[f(t)+g(t)] \Delta t & =(F+G)(b)-(F+G)(a) \\
& =F(b)-F(a)+G(b)-G(a) \\
& =\int_{a}^{b} f(t) \Delta t+\int_{a}^{b} g(t) \Delta t .
\end{aligned}
$$
\end{itemize}

(ii) Having $\alpha f(t)=(\alpha f)(t)$, we have that

$$
\begin{aligned}
\int_{a}^{b}|(\alpha f)(t)| \Delta t & =(\alpha F)(b)-(\alpha F)(a) \\
& =\alpha F(b)-\alpha F(a) \\
& =\alpha \int_{a}^{b} f(t) \Delta t .
\end{aligned}
$$

(iii) Let

$$
\int_{a}^{b} f(t) \Delta t=F(b)-F(a)
$$

Therefore,

$$
|F(b)-F(a)|=-|F(a)-F(b)|=-\int_{b}^{a} f(t) \Delta t .
$$

(iv) Let

$$
\int_{a}^{b} f(t) \Delta t=F(b)-F(a)=F(c)-F(a)+F(b)-F(c)=\int_{a}^{c} f(t) \Delta t+\int_{c}^{b} f(t) \Delta t,
$$

proving the result.\\
(v) By Theorem 1.2.7 (iii),

$$
(f g)^{\Delta}=f^{\Delta} g+f^{\sigma} g^{\Delta} .
$$

Integrating, we have

$$
\int_{a}^{b}(f g)^{\Delta}(t) \Delta t=\int_{a}^{b} f^{\Delta}(t) g(t) \Delta t+\int_{a}^{b} f^{\sigma}(t) g^{\Delta}(t) \Delta t .
$$

Since $f g$ is antiderivative of $f^{\sigma} g^{\Delta}+f^{\Delta} g$,

$$
\int_{a}^{b} f^{\sigma}(t) g^{\Delta}(t) \Delta t=(f g)(b)-(f g)(a)-\int_{a}^{b} f^{\Delta}(t) g(t) \Delta t .
$$

(vi) The proof of this item is very similar to the proof of the previous one. Thus, we omit it here.\\
(vii) Note that

$$
\int_{a}^{a} f(t) \Delta t=F(a)-F(a)=0
$$

proving the result.\\
(viii) Since $|f(t)| \leq g(t)$ on $[a, b)$, integrating both sides, we get

$$
\int_{a}^{b}|f(t)| \Delta t \leq \int_{a}^{b} g(t) \Delta t
$$

On the other hand, for $t \in[a, b)$, we have that $-|f(t)| \leq f(t) \leq|f(t)|$, integrating all the sides,

$$
\int_{a}^{b}-|f(t)| \Delta t \leq \int_{a}^{b} f(t) \Delta t \leq \int_{a}^{b}|f(t)| \Delta t .
$$

Therefore,

$$
\left|\int_{a}^{b} f(t) \Delta t\right| \leq \int_{a}^{b}|f(t)| \Delta t \leq \int_{a}^{b} g(t) \Delta t .
$$

Hence,

$$
\left|\int_{a}^{b} f(t) \Delta t\right| \leq \int_{a}^{b} g(t) \Delta t .
$$

(ix) Since $f(t) \geq 0, F^{\Delta}(t)=f(t) \geq 0$. Using Theorem 1.3.12, $F(t)$ is nondecreasing, then for $b>a$, we get:

$$
F(b)-F(a) \geq 0 \Longleftrightarrow \int_{a}^{b} f(t) \Delta t \geq 0,
$$

getting the desired result.
```

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
$C_{rd}$ denotes the set of all rd-continuous functions.
$\int_{a}^{b} x(t) \Delta t$ denotes the delta integral of $x$ from $a$ to $b$.
$\sigma$ denotes the forward jump operator.
$x^{\Delta}(t)$ denotes the delta derivative of $x$ at $t$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_8](unb-AryelKathleenDeAraujoSilva_def_1_3_8.md), [unb-AryelKathleenDeAraujoSilva_thm_1_3_10](unb-AryelKathleenDeAraujoSilva_thm_1_3_10.md), [unb-AryelKathleenDeAraujoSilva_thm_1_2_7](unb-AryelKathleenDeAraujoSilva_thm_1_2_7.md), [unb-AryelKathleenDeAraujoSilva_thm_1_3_12](unb-AryelKathleenDeAraujoSilva_thm_1_3_12.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_thm_1_3_10](unb-AryelKathleenDeAraujoSilva_thm_1_3_10.md), [unb-AryelKathleenDeAraujoSilva_thm_1_2_7](unb-AryelKathleenDeAraujoSilva_thm_1_2_7.md), [unb-AryelKathleenDeAraujoSilva_thm_1_3_12](unb-AryelKathleenDeAraujoSilva_thm_1_3_12.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: This is time-scale calculus (delta integrals, rd-continuous functions, sigma), which is not formalized in Mathlib; the closest hits are ordinary interval and torus integrals, so the required theory is absent.

LeanSearch top hits: `intervalIntegral.integral_add`, `intervalIntegral.integral_mul_deriv_eq_deriv_mul`, `torusIntegral_add`, `intervalIntegral.integral_deriv_mul_eq_sub`, `intervalIntegral.integral_deriv_mul_eq_sub_of_hasDerivWithinAt`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01470 |

### Final Lean code

```lean
namespace TimeScale

theorem cauchy_integral_properties
    (T : TimeScale) (f g : T.carrier → ℝ) (a b c : T.carrier) (α : ℝ)
    (hf : IsRdContinuous T f) (hg : IsRdContinuous T g) :
    (∀ (F G H : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g)
        (hH : IsPreAntiderivative T H (fun t : T.carrier => f t + g t)),
      cauchyIntegral T (fun t : T.carrier => f t + g t) H hH a b =
        cauchyIntegral T f F hF a b + cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f)
        (Fα : T.carrier → ℝ)
        (hFα : IsPreAntiderivative T Fα (fun t : T.carrier => α * f t)),
      cauchyIntegral T (fun t : T.carrier => α * f t) Fα hFα a b =
        α * cauchyIntegral T f F hF a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b = - cauchyIntegral T f F hF b a) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b =
        cauchyIntegral T f F hF a c + cauchyIntegral T f F hF c b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g t)),
      cauchyIntegral T
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g t) K hK a b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t))),
      cauchyIntegral T
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t)) K hK a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a a = 0) ∧
    (∀ (F G : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → |f t| ≤ g t) →
        |cauchyIntegral T f F hF a b| ≤ cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → 0 ≤ f t) →
        0 ≤ cauchyIntegral T f F hF a b) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: missing hypothesis

Lean back-translated to English by Haiku:

```markdown
## Setting

Let $\mathbb{T}$ be a time scale, a nonempty closed subset of $\mathbb{R}$. Here `T.carrier` is the underlying set of $\mathbb{T}$, and elements are compared through their real values. The forward jump operator is $\sigma:\mathbb{T}\to\mathbb{T}$, and $g^{\Delta}$ denotes the delta derivative (`deltaDerivativeTotal T`).

Let $f, g:\mathbb{T}\to\mathbb{R}$ be rd-continuous (`IsRdContinuous`), and let $a, b, c\in\mathbb{T}$ and $\alpha\in\mathbb{R}$.

For a function $h:\mathbb{T}\to\mathbb{R}$, a **pre-antiderivative** of $h$ is a function $H:\mathbb{T}\to\mathbb{R}$ with $H^{\Delta}=h$ (`IsPreAntiderivative T H h`). For a pre-antiderivative $F$ of $h$, the Cauchy integral $\int_a^b h(t)\,\Delta t$ (written `cauchyIntegral T h F hF a b`) is computed from $F$. I am assuming the library defines it as $F(b)-F(a)$. The notation suppresses the dependence on the chosen $F$ and on the proof that $F$ is a pre-antiderivative.

## Statement

The theorem assumes the hypotheses above and asserts that the following nine properties hold.

**(1) Additivity in the integrand.** For all $F, G, H:\mathbb{T}\to\mathbb{R}$ such that $F^\Delta = f$, $G^\Delta = g$, and $H^\Delta = f+g$:
$$\int_a^b \big(f(t)+g(t)\big)\,\Delta t = \int_a^b f(t)\,\Delta t + \int_a^b g(t)\,\Delta t.$$

**(2) Homogeneity.** For all $F$ with $F^\Delta=f$ and all $F_\alpha$ with $F_\alpha^\Delta = \alpha f$:
$$\int_a^b \alpha f(t)\,\Delta t = \alpha\int_a^b f(t)\,\Delta t.$$

**(3) Antisymmetry.** For all $F$ with $F^\Delta=f$:
$$\int_a^b f(t)\,\Delta t = -\int_b^a f(t)\,\Delta t.$$

**(4) Additivity over intervals.** For all $F$ with $F^\Delta=f$:
$$\int_a^b f(t)\,\Delta t = \int_a^c f(t)\,\Delta t + \int_c^b f(t)\,\Delta t.$$

**(5) Integration by parts (first form).** Let $H^\Delta = f(\sigma(t))\,g^\Delta(t)$ and $K^\Delta = f^\Delta(t)\,g(t)$. Then
$$\int_a^b f(\sigma(t))\,g^\Delta(t)\,\Delta t = f(b)g(b) - f(a)g(a) - \int_a^b f^\Delta(t)\,g(t)\,\Delta t.$$

**(6) Integration by parts (second form).** Let $H^\Delta = f(t)\,g^\Delta(t)$ and $K^\Delta = f^\Delta(t)\,g(\sigma(t))$. Then
$$\int_a^b f(t)\,g^\Delta(t)\,\Delta t = f(b)g(b) - f(a)g(a) - \int_a^b f^\Delta(t)\,g(\sigma(t))\,\Delta t.$$

**(7) Degenerate interval.** For all $F$ with $F^\Delta=f$:
$$\int_a^a f(t)\,\Delta t = 0.$$

**(8) Comparison.** For all $F, G$ with $F^\Delta=f$ and $G^\Delta=g$: if $|f(t)|\le g(t)$ for every $t\in\mathbb{T}$ with $a\le t<b$, then
$$\Big|\int_a^b f(t)\,\Delta t\Big| \le \int_a^b g(t)\,\Delta t.$$

**(9) Nonnegativity.** For all $F$ with $F^\Delta=f$: if $f(t)\ge 0$ for every $t\in\mathbb{T}$ with $a\le t<b$, then
$$\int_a^b f(t)\,\Delta t \ge 0.$$

The statement is the conjunction of (1) through (9). The hypotheses `hf : IsRdContinuous T f` and `hg : IsRdContinuous T g` are in force throughout, and each integral is taken with respect to a pre-antiderivative proof supplied as an argument.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

The nine properties correspond one-to-one with (i)–(ix), and the quantifiers and conclusions match. The mismatch is in (5) and (6). Those identities use $f^\Delta$ and $g^\Delta$, so they need $f$ and $g$ to be delta-differentiable with rd-continuous derivatives. Statement B assumes only that $f$ and $g$ are rd-continuous, so the integrands $f(\sigma(t))g^\Delta(t)$ and $f^\Delta(t)g(t)$ are not guaranteed to be defined or integrable. Statement A has the same gap as written ("$f,g\in C_{rd}$"), but the Lean statement makes it explicit enough to count as a missing hypothesis.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem cauchy_integral_properties
    (T : TimeScale) (f g : T.carrier → ℝ) (a b c : T.carrier) (α : ℝ)
    (hf : IsRdContinuous T f) (hg : IsRdContinuous T g) :
    (∀ (F G H : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g)
        (hH : IsPreAntiderivative T H (fun t : T.carrier => f t + g t)),
      cauchyIntegral T (fun t : T.carrier => f t + g t) H hH a b =
        cauchyIntegral T f F hF a b + cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f)
        (Fα : T.carrier → ℝ)
        (hFα : IsPreAntiderivative T Fα (fun t : T.carrier => α * f t)),
      cauchyIntegral T (fun t : T.carrier => α * f t) Fα hFα a b =
        α * cauchyIntegral T f F hF a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b = - cauchyIntegral T f F hF b a) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b =
        cauchyIntegral T f F hF a c + cauchyIntegral T f F hF c b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g t)),
      cauchyIntegral T
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g t) K hK a b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t))),
      cauchyIntegral T
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t)) K hK a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a a = 0) ∧
    (∀ (F G : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → |f t| ≤ g t) →
        |cauchyIntegral T f F hF a b| ≤ cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → 0 ≤ f t) →
        0 ≤ cauchyIntegral T f F hF a b) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -426, col 8:
declaration uses `sorry`

warning at line -341, col 8:
declaration uses `sorry`

warning at line -318, col 8:
declaration uses `sorry`

warning at line -295, col 8:
declaration uses `sorry`

warning at line -166, col 8:
declaration uses `sorry`

warning at line -127, col 8:
declaration uses `sorry`

warning at line -111, col 8:
declaration uses `sorry`

warning at line -83, col 8:
declaration uses `sorry`

warning at line -34, col 8:
declaration uses `sorry`

warning at line -24, col 8:
declaration uses `sorry`

warning at line -10, col 8:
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
| goals extracted / solved | 1 / 0 |
| goals not extracted | 0 |
| goals skipped (budget) | 8 |
| cost (skeleton + goals) | $0.19791 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01078 |

```lean
theorem cauchy_integral_properties
    (T : TimeScale) (f g : T.carrier → ℝ) (a b c : T.carrier) (α : ℝ)
    (hf : IsRdContinuous T f) (hg : IsRdContinuous T g) :
    (∀ (F G H : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g)
        (hH : IsPreAntiderivative T H (fun t : T.carrier => f t + g t)),
      cauchyIntegral T (fun t : T.carrier => f t + g t) H hH a b =
        cauchyIntegral T f F hF a b + cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f)
        (Fα : T.carrier → ℝ)
        (hFα : IsPreAntiderivative T Fα (fun t : T.carrier => α * f t)),
      cauchyIntegral T (fun t : T.carrier => α * f t) Fα hFα a b =
        α * cauchyIntegral T f F hF a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b = - cauchyIntegral T f F hF b a) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b =
        cauchyIntegral T f F hF a c + cauchyIntegral T f F hF c b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g t)),
      cauchyIntegral T
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g t) K hK a b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t))),
      cauchyIntegral T
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t)) K hK a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a a = 0) ∧
    (∀ (F G : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → |f t| ≤ g t) →
        |cauchyIntegral T f F hF a b| ≤ cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → 0 ≤ f t) →
        0 ≤ cauchyIntegral T f F hF a b) := by
  -- (i) additivity of the Cauchy integral
  have h_sum :
      ∀ (F G H : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g)
        (hH : IsPreAntiderivative T H (fun t : T.carrier => f t + g t)),
        cauchyIntegral T (fun t : T.carrier => f t + g t) H hH a b =
          cauchyIntegral T f F hF a b + cauchyIntegral T g G hG a b := by
    sorry
  -- (ii) homogeneity of the Cauchy integral
  have h_smul :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f)
        (Fα : T.carrier → ℝ)
        (hFα : IsPreAntiderivative T Fα (fun t : T.carrier => α * f t)),
        cauchyIntegral T (fun t : T.carrier => α * f t) Fα hFα a b =
          α * cauchyIntegral T f F hF a b := by
    sorry
  -- (iii) reversal of the limits of integration
  have h_neg :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        cauchyIntegral T f F hF a b = - cauchyIntegral T f F hF b a := by
    sorry
  -- (iv) additivity with respect to the interval of integration
  have h_add :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        cauchyIntegral T f F hF a b =
          cauchyIntegral T f F hF a c + cauchyIntegral T f F hF c b := by
    sorry
  -- (v) integration by parts, first form
  have h_ibp1 :
      ∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g t)),
        cauchyIntegral T
            (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t) H hH a b =
          f b * g b - f a * g a -
            cauchyIntegral T
              (fun t : T.carrier => deltaDerivativeTotal T f t * g t) K hK a b := by
    sorry
  -- (vi) integration by parts, second form
  have h_ibp2 :
      ∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t))),
        cauchyIntegral T
            (fun t : T.carrier => f t * deltaDerivativeTotal T g t) H hH a b =
          f b * g b - f a * g a -
            cauchyIntegral T
              (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t)) K hK a b := by
    sorry
  -- (vii) the integral over a single point vanishes
  have h_self :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        cauchyIntegral T f F hF a a = 0 := by
    sorry
  -- (viii) the integral is monotone with respect to the absolute value bound
  have h_abs :
      ∀ (F G : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g),
        (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → |f t| ≤ g t) →
          |cauchyIntegral T f F hF a b| ≤ cauchyIntegral T g G hG a b := by
    sorry
  -- (ix) a nonnegative integrand has nonnegative integral
  have h_nonneg :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → 0 ≤ f t) →
          0 ≤ cauchyIntegral T f F hF a b := by
    sorry
  exact ⟨h_sum, h_smul, h_neg, h_add, h_ibp1, h_ibp2, h_self, h_abs, h_nonneg⟩
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem cauchy_integral_properties
    (T : TimeScale) (f g : T.carrier → ℝ) (a b c : T.carrier) (α : ℝ)
    (hf : IsRdContinuous T f) (hg : IsRdContinuous T g) :
    (∀ (F G H : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g)
        (hH : IsPreAntiderivative T H (fun t : T.carrier => f t + g t)),
      cauchyIntegral T (fun t : T.carrier => f t + g t) H hH a b =
        cauchyIntegral T f F hF a b + cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f)
        (Fα : T.carrier → ℝ)
        (hFα : IsPreAntiderivative T Fα (fun t : T.carrier => α * f t)),
      cauchyIntegral T (fun t : T.carrier => α * f t) Fα hFα a b =
        α * cauchyIntegral T f F hF a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b = - cauchyIntegral T f F hF b a) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b =
        cauchyIntegral T f F hF a c + cauchyIntegral T f F hF c b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g t)),
      cauchyIntegral T
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g t) K hK a b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t))),
      cauchyIntegral T
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t)) K hK a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a a = 0) ∧
    (∀ (F G : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → |f t| ≤ g t) →
        |cauchyIntegral T f F hF a b| ≤ cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → 0 ≤ f t) →
        0 ≤ cauchyIntegral T f F hF a b) := by
  -- (i) additivity of the Cauchy integral
  have h_sum :
      ∀ (F G H : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g)
        (hH : IsPreAntiderivative T H (fun t : T.carrier => f t + g t)),
        cauchyIntegral T (fun t : T.carrier => f t + g t) H hH a b =
          cauchyIntegral T f F hF a b + cauchyIntegral T g G hG a b := by
    sorry
  -- (ii) homogeneity of the Cauchy integral
  have h_smul :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f)
        (Fα : T.carrier → ℝ)
        (hFα : IsPreAntiderivative T Fα (fun t : T.carrier => α * f t)),
        cauchyIntegral T (fun t : T.carrier => α * f t) Fα hFα a b =
          α * cauchyIntegral T f F hF a b := by
    sorry
  -- (iii) reversal of the limits of integration
  have h_neg :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        cauchyIntegral T f F hF a b = - cauchyIntegral T f F hF b a := by
    sorry
  -- (iv) additivity with respect to the interval of integration
  have h_add :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        cauchyIntegral T f F hF a b =
          cauchyIntegral T f F hF a c + cauchyIntegral T f F hF c b := by
    sorry
  -- (v) integration by parts, first form
  have h_ibp1 :
      ∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g t)),
        cauchyIntegral T
            (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t) H hH a b =
          f b * g b - f a * g a -
            cauchyIntegral T
              (fun t : T.carrier => deltaDerivativeTotal T f t * g t) K hK a b := by
    sorry
  -- (vi) integration by parts, second form
  have h_ibp2 :
      ∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t))),
        cauchyIntegral T
            (fun t : T.carrier => f t * deltaDerivativeTotal T g t) H hH a b =
          f b * g b - f a * g a -
            cauchyIntegral T
              (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t)) K hK a b := by
    sorry
  -- (vii) the integral over a single point vanishes
  have h_self :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        cauchyIntegral T f F hF a a = 0 := by
    sorry
  -- (viii) the integral is monotone with respect to the absolute value bound
  have h_abs :
      ∀ (F G : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g),
        (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → |f t| ≤ g t) →
          |cauchyIntegral T f F hF a b| ≤ cauchyIntegral T g G hG a b := by
    sorry
  -- (ix) a nonnegative integrand has nonnegative integral
  have h_nonneg :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → 0 ≤ f t) →
          0 ≤ cauchyIntegral T f F hF a b := by
    sorry
  exact ⟨h_sum, h_smul, h_neg, h_add, h_ibp1, h_ibp2, h_self, h_abs, h_nonneg⟩
```

Compiler feedback sent back to the model:

```
warning at line -343, col 8:
declaration uses `sorry`

warning at line -320, col 8:
declaration uses `sorry`

warning at line -297, col 8:
declaration uses `sorry`

warning at line -168, col 8:
declaration uses `sorry`

warning at line -129, col 8:
declaration uses `sorry`

warning at line -428, col 8:
declaration uses `sorry`

warning at line -113, col 8:
declaration uses `sorry`

warning at line -85, col 8:
declaration uses `sorry`

warning at line -36, col 8:
declaration uses `sorry`

warning at line -26, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · failed

```lean
theorem cauchy_integral_properties_goal_1 : ∀ (T : TimeScale) (f g : ↑T.carrier → ℝ)
  (a b : ↑T.carrier),
  T.IsRdContinuous f →
    T.IsRdContinuous g →
      ∀ (F G H : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F f) (hG : T.IsPreAntiderivative G g)
        (hH : T.IsPreAntiderivative H fun t => f t + g t),
        T.cauchyIntegral (fun t => f t + g t) H hH a b =
          T.cauchyIntegral f F hF a b + T.cauchyIntegral g G hG a b := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.18713 |

<details>
<summary>final code</summary>

```lean
namespace TimeScale

lemma exists_close_ne_sigma_of_nontrivial (T : TimeScale)
    (h_nontriv : ∃ x y : T.carrier, x ≠ y)
    (t : T.carrier) (hκ : t ∈ kappa T) {δ : ℝ} (hδ : 0 < δ) :
    ∃ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ ∧ T.sigma t ≠ s := by
  by_cases hσ : T.sigma t = t
  · by_cases hA : (T.carrier ∩ Set.Ioi (t : ℝ)).Nonempty
    · -- subcase 2a: points above t approach t
      have hsigma_val : (T.sigma t : ℝ) = sInf (T.carrier ∩ Set.Ioi (t : ℝ)) := by
        simp [sigma, hA]
      have hsInf : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) = (t : ℝ) := by
        rw [← hsigma_val]
        exact congrArg Subtype.val hσ
      have hex : ∃ y ∈ T.carrier ∩ Set.Ioi (t : ℝ), y < (t : ℝ) + δ := by
        by_contra h
        push_neg at h
        have hle : (t : ℝ) + δ ≤ sInf (T.carrier ∩ Set.Ioi (t : ℝ)) :=
          le_csInf hA h
        linarith
      rcases hex with ⟨y, hy, hy_lt⟩
      refine ⟨⟨y, hy.1⟩, ?_, ?_⟩
      · simp only [Subtype.coe_mk]
        rw [abs_lt]
        constructor
        · linarith [hy.2, hδ]
        · linarith [hy_lt]
      · intro heq
        have hs_eq_t : (⟨y, hy.1⟩ : T.carrier) = t := heq.symm.trans hσ
        have hy_eq : y = (t : ℝ) := congrArg Subtype.val hs_eq_t
        have hy_gt : (t : ℝ) < y := hy.2
        linarith
    · -- subcase 2b: t is a maximum
      have hmax : ∀ s : T.carrier, (s : ℝ) ≤ (t : ℝ) := by
        intro s
        by_contra h
        push_neg at h
        exact hA ⟨s, s.2, h⟩
      have hrho_ge : ¬ (T.rho t : ℝ) < (t : ℝ) := by
        intro hlt
        exact hκ ⟨hmax, hlt⟩
      have hrho_le : (T.rho t : ℝ) ≤ (t : ℝ) := by
        by_cases hB : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty
        · have hval : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
            simp [rho, hB]
          rw [hval]
          exact csSup_le hB (fun y hy => le_of_lt hy.2)
        · have hval : T.rho t = t := by
            simp [rho, hB]
          rw [hval]
      have hrho : (T.rho t : ℝ) = (t : ℝ) := le_antisymm hrho_le (le_of_not_gt hrho_ge)
      have hB : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
        rcases h_nontriv with ⟨x, y, hxy⟩
        have hz : ∃ z : T.carrier, z ≠ t := by
          by_cases hx : x = t
          · exact ⟨y, fun hy => hxy (hx.trans hy.symm)⟩
          · exact ⟨x, hx⟩
        rcases hz with ⟨z, hz⟩
        have hzlt : (z : ℝ) < (t : ℝ) := lt_of_le_of_ne (hmax z) (by
          intro h
          exact hz (Subtype.ext h))
        exact ⟨z, z.2, hzlt⟩
      have hrho_val : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
        simp [rho, hB]
      have hsSup : sSup (T.carrier ∩ Set.Iio (t : ℝ)) = (t : ℝ) := by
        rw [← hrho_val]
        exact hrho
      have hex : ∃ y ∈ T.carrier ∩ Set.Iio (t : ℝ), (t : ℝ) - δ < y := by
        by_contra h
        push_neg at h
        have hle : sSup (T.carrier ∩ Set.Iio (t : ℝ)) ≤ (t : ℝ) - δ :=
          csSup_le hB h
        linarith
      rcases hex with ⟨y, hy, hy_gt⟩
      refine ⟨⟨y, hy.1⟩, ?_, ?_⟩
      · simp only [Subtype.coe_mk]
        rw [abs_lt]
        constructor
        · linarith [hy_gt]
        · linarith [hy.2, hδ]
      · intro heq
        have hs_eq_t : (⟨y, hy.1⟩ : T.carrier) = t := heq.symm.trans hσ
        have hy_eq : y = (t : ℝ) := congrArg Subtype.val hs_eq_t
        have hy_lt : y < (t : ℝ) := hy.2
        linarith
  · exact ⟨t, by simpa using hδ, hσ⟩

lemma deltaDerivative_unique_of_nontrivial' (T : TimeScale)
    (h_nontriv : ∃ x y : T.carrier, x ≠ y)
    (f : T.carrier → ℝ) (t : T.carrier) (hκ : t ∈ kappa T)
    (L1 L2 : ℝ) (h1 : IsDeltaDifferentiableAt T f t L1)
    (h2 : IsDeltaDifferentiableAt T f t L2) :
    L1 = L2 := by
  by_contra hne
  have hne_abs : 0 < |L1 - L2| := abs_pos.mpr (sub_ne_zero.mpr hne)
  let ε : ℝ := |L1 - L2| / 4
  have hε_pos : 0 < ε := by
    dsimp [ε]
    linarith
  rcases h1 with ⟨hκ1, h1⟩
  rcases h2 with ⟨hκ2, h2⟩
  rcases h1 ε hε_pos with ⟨δ1, hδ1_pos, hδ1⟩
  rcases h2 ε hε_pos with ⟨δ2, hδ2_pos, hδ2⟩
  let δ : ℝ := min δ1 δ2
  have hδ_pos : 0 < δ := by
    dsimp [δ]
    exact lt_min hδ1_pos hδ2_pos
  rcases exists_close_ne_sigma_of_nontrivial T h_nontriv t hκ hδ_pos with
    ⟨s, hs_close, hs_ne⟩
  have hs_close' : |(s : ℝ) - (t : ℝ)| < min δ1 δ2 := by
    simpa [δ] using hs_close
  have hs_close1 : |(s : ℝ) - (t : ℝ)| < δ1 :=
    lt_of_lt_of_le hs_close' (min_le_left _ _)
  have hs_close2 : |(s : ℝ) - (t : ℝ)| < δ2 :=
    lt_of_lt_of_le hs_close' (min_le_right _ _)
  have hineq1 := hδ1 s hs_close1
  have hineq2 := hδ2 s hs_close2
  have hs_ne_real : (T.sigma t : ℝ) ≠ (s : ℝ) := by
    intro h
    exact hs_ne (Subtype.ext h)
  have hC_pos : 0 < |(T.sigma t : ℝ) - (s : ℝ)| :=
    abs_pos.mpr (sub_ne_zero.mpr hs_ne_real)
  have h_abs : |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)| ≤
      2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    calc
      |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)|
          = |(L1 - L2) * ((T.sigma t : ℝ) - (s : ℝ))| := by rw [abs_mul]
      _ = |((f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))) -
            ((f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ)))| := by
            congr 1
            ring
      _ ≤ |(f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))| +
            |(f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ))| := abs_sub _ _
      _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| + ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
            linarith [hineq1, hineq2]
      _ = 2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by ring
  have hL : |L1 - L2| ≤ 2 * ε := le_of_mul_le_mul_right h_abs hC_pos
  have hL' : |L1 - L2| ≤ |L1 - L2| / 2 := by
    calc
      |L1 - L2| ≤ 2 * ε := hL
      _ = |L1 - L2| / 2 := by dsimp [ε]; ring
  linarith

theorem cauchy_integral_properties_goal_1 : ∀ (T : TimeScale) (f g : ↑T.carrier → ℝ)
  (a b : ↑T.carrier),
  T.IsRdContinuous f →
    T.IsRdContinuous g →
      ∀ (F G H : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F f) (hG : T.IsPreAntiderivative G g)
        (hH : T.IsPreAntiderivative H fun t => f t + g t),
        T.cauchyIntegral (fun t => f t + g t) H hH a b =
          T.cauchyIntegral f F hF a b + T.cauchyIntegral g G hG a b := by
  intro T f g a b hf hg F G H hF hG hH
  rcases hF with ⟨D_F, hF_pred, hF_deriv⟩
  rcases hG with ⟨D_G, hG_pred, hG_deriv⟩
  rcases hH with ⟨D_H, hH_pred, hH_deriv⟩
  let D : Set T.carrier := D_H ∩ D_F ∩ D_G
  by_cases h_sing : ∀ x y : T.carrier, x = y
  · have hab : a = b := h_sing a b
    rw [← hab]
    simp [cauchyIntegral]
  · have h_nontriv : ∃ x y : T.carrier, x ≠ y := by
      push_neg at h_sing
      exact h_sing
    have hH_cont : Continuous H := hH_pred.1
    have hH_sub : D_H ⊆ kappa T := hH_pred.2.1
    have hH_count : (kappa T \ D_H).Countable := hH_pred.2.2.1
    have hH_rs : ∀ t, t ∈ kappa T \ D_H → ¬ RightScattered T t := hH_pred.2.2.2.1
    have hH_diff : ∀ t, t ∈ D_H → IsDeltaDifferentiableAtSome T H t := hH_pred.2.2.2.2
    have hF_cont : Continuous F := hF_pred.1
    have hF_sub : D_F ⊆ kappa T := hF_pred.2.1
    have hF_count : (kappa T \ D_F).Countable := hF_pred.2.2.1
    have hF_rs : ∀ t, t ∈ kappa T \ D_F → ¬ RightScattered T t := hF_pred.2.2.2.1
    have hF_diff : ∀ t, t ∈ D_F → IsDeltaDifferentiableAtSome T F t := hF_pred.2.2.2.2
    have hG_cont : Continuous G := hG_pred.1
    have hG_sub : D_G ⊆ kappa T := hG_pred.2.1
    have hG_count : (kappa T \ D_G).Countable := hG_pred.2.2.1
    have hG_rs : ∀ t, t ∈ kappa T \ D_G → ¬ RightScattered T t := hG_pred.2.2.2.1
    have hG_diff : ∀ t, t ∈ D_G → IsDeltaDifferentiableAtSome T G t := hG_pred.2.2.2.2
    have hD_sub : D ⊆ kappa T := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      exact hF_sub ht'.1.2
    have hD_count : (kappa T \ D).Countable := by
      apply Set.Countable.mono _ (hH_count.union (hF_count.union hG_count))
      intro t ht
      have htκ : t ∈ kappa T := ht.1
      have htD : t ∉ D := ht.2
      have hnot : t ∉ D_H ∨ t ∉ D_F ∨ t ∉ D_G := by
        dsimp [D] at htD
        simp only [Set.mem_inter_iff] at htD
        tauto
      rcases hnot with hH | hF | hG
      · exact Or.inl ⟨htκ, hH⟩
      · exact Or.inr (Or.inl ⟨htκ, hF⟩)
      · exact Or.inr (Or.inr ⟨htκ, hG⟩)
    have hD_rs : ∀ t, t ∈ kappa T \ D → ¬ RightScattered T t := by
      intro t ht
      have htκ : t ∈ kappa T := ht.1
      have htD : t ∉ D := ht.2
      have hnot : t ∉ D_H ∨ t ∉ D_F ∨ t ∉ D_G := by
        dsimp [D] at htD
        simp only [Set.mem_inter_iff] at htD
        tauto
      rcases hnot with hH | hF | hG
      · exact hH_rs t ⟨htκ, hH⟩
      · exact hF_rs t ⟨htκ, hF⟩
      · exact hG_rs t ⟨htκ, hG⟩
    have hH_pred_D : IsPredifferentiableWithRegionOfDifferentiation T H D := by
      refine ⟨hH_cont, hD_sub, hD_count, hD_rs, ?_⟩
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      exact hH_diff t ht'.1.1
    have hFG_cont : Continuous (fun s => F s + G s) := hF_cont.add hG_cont
    have hFG_diff : ∀ t, t ∈ D → IsDeltaDifferentiableAtSome T (fun s => F s + G s) t := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      have htF : t ∈ D_F := ht'.1.2
      have htG : t ∈ D_G := ht'.2
      have htκ : t ∈ kappa T := hF_sub htF
      rcases hF_diff t htF with ⟨Lf, hLf⟩
      rcases hG_diff t htG with ⟨Lg, hLg⟩
      exact ⟨Lf + Lg, (delta_differentiable_operations T F G t htκ Lf Lg hLf hLg).1⟩
    have hFG_pred_D : IsPredifferentiableWithRegionOfDifferentiation T (fun s => F s + G s) D :=
      ⟨hFG_cont, hD_sub, hD_count, hD_rs, hFG_diff⟩
    have hderiv_eq : ∀ (t : T.carrier) (ht : t ∈ D),
        deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) =
          deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      have htH : t ∈ D_H := ht'.1.1
      have htF : t ∈ D_F := ht'.1.2
      have htG : t ∈ D_G := ht'.2
      have htκ : t ∈ kappa T := hF_sub htF
      have hH_deriv_t : deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) = f t + g t := by
        rw [show hH_pred_D.2.2.2.2 t ht = hH_pred.2.2.2.2 t htH from Subsingleton.elim _ _]
        exact hH_deriv t htH
      have hFG_deriv_t :
          deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) = f t + g t := by
        have hF_deriv_t : deltaDerivative T F t (hF_diff t htF) = f t := hF_deriv t htF
        have hG_deriv_t : deltaDerivative T G t (hG_diff t htG) = g t := hG_deriv t htG
        have hF_diff_at : IsDeltaDifferentiableAt T F t (f t) := by
          have := deltaDerivative_spec T F t (hF_diff t htF)
          rwa [hF_deriv_t] at this
        have hG_diff_at : IsDeltaDifferentiableAt T G t (g t) := by
          have := deltaDerivative_spec T G t (hG_diff t htG)
          rwa [hG_deriv_t] at this
        have hsum_at : IsDeltaDifferentiableAt T (fun s => F s + G s) t (f t + g t) :=
          (delta_differentiable_operations T F G t htκ (f t) (g t) hF_diff_at hG_diff_at).1
        exact deltaDerivative_unique_of_nontrivial' T h_nontriv (fun s => F s + G s) t htκ
          (deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) (f t + g t)
          (deltaDerivative_spec T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) hsum_at
      rw [hH_deriv_t, hFG_deriv_t]
    have hcor :=
      (predifferentiable_corollary T H (fun s => F s + G s) D hH_pred_D hFG_pred_D).2.2
        hderiv_eq
    rcases hcor with ⟨C, hC⟩
    have hK : ∀ t, H t - (F t + G t) = -C := by
      intro t
      have := hC t
      linarith
    simp only [cauchyIntegral]
    have hb := hK b
    have ha := hK a
    linarith

end TimeScale
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | linarith failed to find a contradiction ×2; `simp` made no progress ×2; Application type mismatch: The argument ×5; No goals to be solved; Invalid field `mp`: The environment does not contain `Function.mp`, so it is not possible to project the field `mp` from an expression | 0 |
| 2 | ✘ | ✘ | ✘ | linarith failed to find a contradiction ×4; Application type mismatch: The argument ×2 | 4 |
| 3 | ✘ | ✘ | ✘ | linarith failed to find a contradiction ×4 | 0 |
| 4 | ✘ | ✘ | ✘ | linarith failed to find a contradiction ×2 | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

lemma eq_singleton_of_isolated_sigma_eq (T : TimeScale) (t : T.carrier)
    (hκ : t ∈ kappa T) (h_sigma : T.sigma t = t)
    (h_iso : ∃ δ > 0, ∀ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ → s = t) :
    ∀ s : T.carrier, s = t := by
  intro s
  by_contra hne
  have hne_real : (s : ℝ) ≠ (t : ℝ) := by
    intro h
    apply hne
    ext
    exact h
  rcases lt_or_gt_of_ne hne_real with hlt | hgt
  · have hB_nonempty : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := ⟨s, s.2, hlt⟩
    have hrho : T.rho t = ⟨sSup (T.carrier ∩ Set.Iio (t : ℝ)), T.sSup_Iio_mem t hB_nonempty⟩ := by
      simp [rho, hB_nonempty]
    rcases h_iso with ⟨δ, hδ_pos, hδ⟩
    have hB_bound : ∀ x ∈ T.carrier ∩ Set.Iio (t : ℝ), x ≤ (t : ℝ) - δ := by
      intro x hx
      have hxT : x ∈ T.carrier := hx.1
      have hxt : (x : ℝ) < (t : ℝ) := hx.2
      by_contra h
      push_neg at h
      have hx_gt : (x : ℝ) > (t : ℝ) - δ := by linarith
      have hx_abs : |(x : ℝ) - (t : ℝ)| < δ := by
        rw [abs_lt]
        constructor <;> linarith
      have hx_eq : x = t := hδ x hxT hx_abs
      linarith [hx_eq]
    have hSup_le : sSup (T.carrier ∩ Set.Iio (t : ℝ)) ≤ (t : ℝ) - δ := by
      apply csSup_le
      · exact hB_nonempty
      · intro x hx
        exact hB_bound x hx
    have hrho_lt : (T.rho t : ℝ) < (t : ℝ) := by
      rw [hrho]
      simp
      linarith
    have hno_gt : ∀ u : T.carrier, ¬((u : ℝ) > (t : ℝ)) := by
      intro u hu
      have hA_nonempty : (T.carrier ∩ Set.Ioi (t : ℝ)).Nonempty := ⟨u, u.2, hu⟩
      have hsigma : T.sigma t = ⟨sInf (T.carrier ∩ Set.Ioi (t : ℝ)), T.sInf_Ioi_mem t hA_nonempty⟩ := by
        simp [sigma, hA_nonempty]
      have hA_bound : ∀ x ∈ T.carrier ∩ Set.Ioi (t : ℝ), x ≥ (t : ℝ) + δ := by
        intro x hx
        have hxT : x ∈ T.carrier := hx.1
        have hxt : (x : ℝ) > (t : ℝ) := hx.2
        by_contra h
        push_neg at h
        have hx_lt : (x : ℝ) < (t : ℝ) + δ := by linarith
        have hx_abs : |(x : ℝ) - (t : ℝ)| < δ := by
          rw [abs_lt]
          constructor <;> linarith
        have hx_eq : x = t := hδ x hxT hx_abs
        linarith [hx_eq]
      have hInf_ge : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) ≥ (t : ℝ) + δ := by
        apply le_csInf
        · exact hA_nonempty
        · intro x hx
          exact hA_bound x hx
      have hsigma_gt : (T.sigma t : ℝ) > (t : ℝ) := by
        rw [hsigma]
        simp
        linarith
      rw [h_sigma] at hsigma_gt
      linarith
    have hmax : IsLeftScatteredMax T t := by
      constructor
      · intro u
        by_contra h
        push_neg at h
        exact hno_gt u h
      · exact hrho_lt
    exact hκ hmax
  · have hA_nonempty : (T.carrier ∩ Set.Ioi (t : ℝ)).Nonempty := ⟨s, s.2, hgt⟩
    have hsigma : T.sigma t = ⟨sInf (T.carrier ∩ Set.Ioi (t : ℝ)), T.sInf_Ioi_mem t hA_nonempty⟩ := by
      simp [sigma, hA_nonempty]
    rcases h_iso with ⟨δ, hδ_pos, hδ⟩
    have hA_bound : ∀ x ∈ T.carrier ∩ Set.Ioi (t : ℝ), x ≥ (t : ℝ) + δ := by
      intro x hx
      have hxT : x ∈ T.carrier := hx.1
      have hxt : (x : ℝ) > (t : ℝ) := hx.2
      by_contra h
      push_neg at h
      have hx_lt : (x : ℝ) < (t : ℝ) + δ := by linarith
      have hx_abs : |(x : ℝ) - (t : ℝ)| < δ := by
        rw [abs_lt]
        constructor <;> linarith
      have hx_eq : x = t := hδ x hxT hx_abs
      linarith [hx_eq]
    have hInf_ge : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) ≥ (t : ℝ) + δ := by
      apply le_csInf
      · exact hA_nonempty
      · intro x hx
        exact hA_bound x hx
    have hsigma_gt : (T.sigma t : ℝ) > (t : ℝ) := by
      rw [hsigma]
      simp
      linarith
    rw [h_sigma] at hsigma_gt
    linarith

lemma deltaDerivative_unique_of_nontrivial (T : TimeScale)
    (h_nontriv : ∃ x y : T.carrier, x ≠ y)
    (f : T.carrier → ℝ) (t : T.carrier) (hκ : t ∈ kappa T)
    (L1 L2 : ℝ) (h1 : IsDeltaDifferentiableAt T f t L1) (h2 : IsDeltaDifferentiableAt T f t L2) :
    L1 = L2 := by
  by_contra hne
  have hne_abs : |L1 - L2| > 0 := by
    apply abs_pos.mpr
    linarith
  let ε := |L1 - L2| / 4
  have hε_pos : ε > 0 := by linarith
  rcases h1 with ⟨hκ1, h1⟩
  rcases h2 with ⟨hκ2, h2⟩
  rcases h1 ε hε_pos with ⟨δ1, hδ1_pos, hδ1⟩
  rcases h2 ε hε_pos with ⟨δ2, hδ2_pos, hδ2⟩
  let δ := min δ1 δ2
  have hδ_pos : δ > 0 := lt_min hδ1_pos hδ2_pos
  have h_exists : ∃ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ ∧ (T.sigma t : ℝ) ≠ (s : ℝ) := by
    by_cases h_sigma : (T.sigma t : ℝ) = (t : ℝ)
    · by_cases h_iso : ∃ δ' > 0, ∀ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ' → s = t
      · rcases h_iso with ⟨δ', hδ'_pos, hδ'⟩
        have h_sing : ∀ s : T.carrier, s = t :=
          eq_singleton_of_isolated_sigma_eq T t hκ (by ext; exact h_sigma) ⟨δ', hδ'_pos, hδ'⟩
        rcases h_nontriv with ⟨x, y, hxy⟩
        have hx : x = t := h_sing x
        have hy : y = t := h_sing y
        exact (hxy (hx.trans hy.symm)).elim
      · push_neg at h_iso
        rcases h_iso δ hδ_pos with ⟨s, hs_close, hs_ne⟩
        use s
        constructor
        · exact hs_close
        · rw [h_sigma]
          exact fun h => hs_ne (Subtype.ext h)
    · use t
      constructor
      · simp [hδ_pos]
      · exact h_sigma
  rcases h_exists with ⟨s, hs_close, hs_ne⟩
  have hs_close1 : |(s : ℝ) - (t : ℝ)| < δ1 := lt_of_lt_of_le hs_close (min_le_left _ _)
  have hs_close2 : |(s : ℝ) - (t : ℝ)| < δ2 := lt_of_lt_of_le hs_close (min_le_right _ _)
  have hineq1 := hδ1 s hs_close1
  have hineq2 := hδ2 s hs_close2
  have hsigma_ne : (T.sigma t : ℝ) - (s : ℝ) ≠ 0 := sub_ne_zero.mpr hs_ne
  have h_abs : |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)| ≤ 2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    calc
      |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)|
          = |(L1 - L2) * ((T.sigma t : ℝ) - (s : ℝ))| := by rw [abs_mul]
      _ = |((f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))) -
            ((f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ)))| := by
            ring_nf
            rw [abs_sub_comm]
            congr 1
            ring
      _ ≤ |(f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))| +
            |(f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ))| := abs_sub _ _
      _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| + ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
            linarith [hineq1, hineq2]
      _ = 2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by ring
  have h_abs_pos : |(T.sigma t : ℝ) - (s : ℝ)| > 0 := abs_pos.mpr hsigma_ne
  have hL : |L1 - L2| ≤ 2 * ε := by
    have := (mul_le_mul_right h_abs_pos).mp h_abs
    exact this
  have hL' : |L1 - L2| ≤ |L1 - L2| / 2 := by
    calc
      |L1 - L2| ≤ 2 * ε := hL
      _ = 2 * (|L1 - L2| / 4) := rfl
      _ = |L1 - L2| / 2 := by ring
  linarith [hne_abs]

theorem cauchy_integral_properties_goal_1 : ∀ (T : TimeScale) (f g : ↑T.carrier → ℝ)
  (a b : ↑T.carrier),
  T.IsRdContinuous f →
    T.IsRdContinuous g →
      ∀ (F G H : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F f) (hG : T.IsPreAntiderivative G g)
        (hH : T.IsPreAntiderivative H fun t => f t + g t),
        T.cauchyIntegral (fun t => f t + g t) H hH a b =
          T.cauchyIntegral f F hF a b + T.cauchyIntegral g G hG a b := by
  intro T f g a b hf hg F G H hF hG hH
  rcases hF with ⟨D_F, hF_pred, hF_deriv⟩
  rcases hG with ⟨D_G, hG_pred, hG_deriv⟩
  rcases hH with ⟨D_H, hH_pred, hH_deriv⟩
  let D : Set T.carrier := D_H ∩ D_F ∩ D_G
  by_cases h_sing : ∀ x y : T.carrier, x = y
  · have hab : a = b := h_sing a b
    subst hab
    simp [cauchyIntegral]
  · have h_nontriv : ∃ x y : T.carrier, x ≠ y := by
      push_neg at h_sing
      exact h_sing
    have hH_cont : Continuous H := hH_pred.1
    have hH_sub : D_H ⊆ kappa T := hH_pred.2.1
    have hH_count : (kappa T \ D_H).Countable := hH_pred.2.2.1
    have hH_rs : ∀ t, t ∈ kappa T \ D_H → ¬ RightScattered T t := hH_pred.2.2.2.1
    have hH_diff : ∀ t, t ∈ D_H → IsDeltaDifferentiableAtSome T H t := hH_pred.2.2.2.2
    have hF_cont : Continuous F := hF_pred.1
    have hF_sub : D_F ⊆ kappa T := hF_pred.2.1
    have hF_count : (kappa T \ D_F).Countable := hF_pred.2.2.1
    have hF_rs : ∀ t, t ∈ kappa T \ D_F → ¬ RightScattered T t := hF_pred.2.2.2.1
    have hF_diff : ∀ t, t ∈ D_F → IsDeltaDifferentiableAtSome T F t := hF_pred.2.2.2.2
    have hG_cont : Continuous G := hG_pred.1
    have hG_sub : D_G ⊆ kappa T := hG_pred.2.1
    have hG_count : (kappa T \ D_G).Countable := hG_pred.2.2.1
    have hG_rs : ∀ t, t ∈ kappa T \ D_G → ¬ RightScattered T t := hG_pred.2.2.2.1
    have hG_diff : ∀ t, t ∈ D_G → IsDeltaDifferentiableAtSome T G t := hG_pred.2.2.2.2
    have hD_sub : D ⊆ kappa T := by
      intro t ht
      exact hF_sub (ht.1.2)
    have hD_count : (kappa T \ D).Countable := by
      apply Set.Countable.mono _ (hH_count.union (hF_count.union hG_count))
      intro t ht
      simp only [Set.mem_diff, Set.mem_inter_iff] at ht ⊢
      rcases ht with ⟨htκ, htD⟩
      simp only [not_and_or] at htD
      rcases htD with (htH | htF | htG)
      · exact Or.inl ⟨htκ, htH⟩
      · exact Or.inr (Or.inl ⟨htκ, htF⟩)
      · exact Or.inr (Or.inr ⟨htκ, htG⟩)
    have hD_rs : ∀ t, t ∈ kappa T \ D → ¬ RightScattered T t := by
      intro t ht
      simp only [Set.mem_diff, Set.mem_inter_iff] at ht
      rcases ht with ⟨htκ, htD⟩
      simp only [not_and_or] at htD
      rcases htD with (htH | htF | htG)
      · exact hH_rs t ⟨htκ, htH⟩
      · exact hF_rs t ⟨htκ, htF⟩
      · exact hG_rs t ⟨htκ, htG⟩
    have hH_pred_D : IsPredifferentiableWithRegionOfDifferentiation T H D := by
      refine ⟨hH_cont, hD_sub, hD_count, hD_rs, ?_⟩
      intro t ht
      exact hH_diff t (ht.1.1)
    have hFG_cont : Continuous (fun s => F s + G s) := hF_cont.add hG_cont
    have hFG_diff : ∀ t, t ∈ D → IsDeltaDifferentiableAtSome T (fun s => F s + G s) t := by
      intro t ht
      have htF : t ∈ D_F := ht.1.2
      have htG : t ∈ D_G := ht.2
      have htκ : t ∈ kappa T := hF_sub htF
      rcases hF_diff t htF with ⟨Lf, hLf⟩
      rcases hG_diff t htG with ⟨Lg, hLg⟩
      have hsum := (delta_differentiable_operations T F G t htκ Lf Lg hLf hLg).1
      exact ⟨Lf + Lg, hsum⟩
    have hFG_pred_D : IsPredifferentiableWithRegionOfDifferentiation T (fun s => F s + G s) D := by
      refine ⟨hFG_cont, hD_sub, hD_count, hD_rs, hFG_diff⟩
    have hderiv_eq : ∀ (t : T.carrier) (ht : t ∈ D),
        deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) =
          deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) := by
      intro t ht
      have htH : t ∈ D_H := ht.1.1
      have htF : t ∈ D_F := ht.1.2
      have htG : t ∈ D_G := ht.2
      have htκ : t ∈ kappa T := hF_sub htF
      have hH_deriv_t : deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) = f t + g t := by
        rw [show hH_pred_D.2.2.2.2 t ht = hH_pred.2.2.2.2 t htH from Subsingleton.elim _ _]
        exact hH_deriv t htH
      have hFG_deriv_t : deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) = f t + g t := by
        have hF_deriv_t : deltaDerivative T F t (hF_diff t htF) = f t := hF_deriv t htF
        have hG_deriv_t : deltaDerivative T G t (hG_diff t htG) = g t := hG_deriv t htG
        have hF_diff_at : IsDeltaDifferentiableAt T F t (f t) := by
          have := deltaDerivative_spec T F t (hF_diff t htF)
          rw [hF_deriv_t] at this
          exact this
        have hG_diff_at : IsDeltaDifferentiableAt T G t (g t) := by
          have := deltaDerivative_spec T G t (hG_diff t htG)
          rw [hG_deriv_t] at this
          exact this
        have hsum_at : IsDeltaDifferentiableAt T (fun s => F s + G s) t (f t + g t) :=
          (delta_differentiable_operations T F G t htκ (f t) (g t) hF_diff_at hG_diff_at).1
        exact deltaDerivative_unique_of_nontrivial T h_nontriv (fun s => F s + G s) t htκ
          (deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) (f t + g t)
          (deltaDerivative_spec T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) hsum_at
      rw [hH_deriv_t, hFG_deriv_t]
    have hcor := (predifferentiable_corollary T H (fun s => F s + G s) D hH_pred_D hFG_pred_D).2.2 hderiv_eq
    rcases hcor with ⟨C, hC⟩
    have hK : ∀ t, H t - (F t + G t) = -C := by
      intro t
      have := hC t
      linarith
    simp [cauchyIntegral]
    have hb := hK b
    have ha := hK a
    linarith

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 112, col 4:
linarith failed to find a contradiction
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
f : ↑T.carrier → ℝ
t : ↑T.carrier
hκ : t ∈ T.kappa
L1 L2 : ℝ
h1 : T.IsDeltaDifferentiableAt f t L1
h2 : T.IsDeltaDifferentiableAt f t L2
hne : ¬L1 = L2
a✝ : L1 - L2 = 0
⊢ False
failed

error at line 114, col 28:
linarith failed to find a contradiction
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
f : ↑T.carrier → ℝ
t : ↑T.carrier
hκ : t ∈ T.kappa
L1 L2 : ℝ
h1 : T.IsDeltaDifferentiableAt f t L1
h2 : T.IsDeltaDifferentiableAt f t L2
hne : ¬L1 = L2
hne_abs : |L1 - L2| > 0
ε : ℝ := |L1 - L2| / 4
a✝ : ε ≤ 0
⊢ False
failed

error at line 217, col 6:
`simp` made no progress

error at line 226, col 6:
`simp` made no progress

error at line 29, col 31:
Application type mismatch: The argument
  x
has type
  ℝ
but is expected to have type
  ↑T.carrier
in the application
  hδ x

error at line 137, col 44:
Application type mismatch: The argument
  h
has type
  ↑t = ↑s
but is expected to have type
  ↑s = ↑t
in the application
  Subtype.ext h

error at line 155, col 16:
No goals to be solved

error at line 165, col 41:
Invalid field `mp`: The environment does not contain `Function.mp`, so it is not possible to project the field `mp` from an expression
  mul_le_mul_right ?m.650
of type
  ∀ (a : ?m.644), a * ?m.648 ≤ a * ?m.649

error at line 165, col 30:
Application type mismatch: The argument
  h_abs_pos
has type
  |↑(T.sigma t) - ↑s| > 0
but is expected to have type
  ?m.648 ≤ ?m.649
in the application
  mul_le_mul_right h_abs_pos

error at line 55, col 33:
Application type mismatch: The argument
  x
has type
  ℝ
but is expected to have type
  ↑T.carrier
in the application
  hδ x

error at line 90, col 31:
Application type mismatch: The argument
  x
has type
  ℝ
but is expected to have type
  ↑T.carrier
in the application
  hδ x
```

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

lemma exists_close_ne_sigma_of_nontrivial (T : TimeScale)
    (h_nontriv : ∃ x y : T.carrier, x ≠ y)
    (t : T.carrier) (hκ : t ∈ kappa T) {δ : ℝ} (hδ : 0 < δ) :
    ∃ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ ∧ T.sigma t ≠ s := by
  by_cases hσ : T.sigma t = t
  · by_contra h
    push_neg at h
    have hiso : ∀ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ → s = t := by
      intro s hs
      have h' := h s hs
      rw [hσ] at h'
      exact h'.symm
    have hno_gt : ∀ u : T.carrier, ¬ (t : ℝ) < (u : ℝ) := by
      intro u hu
      have hA : (T.carrier ∩ Set.Ioi (t : ℝ)).Nonempty := ⟨u, u.2, hu⟩
      have hsigma_val : (T.sigma t : ℝ) = sInf (T.carrier ∩ Set.Ioi (t : ℝ)) := by
        simp [sigma, hA]
      have hsInf : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) = (t : ℝ) := by
        have := congrArg Subtype.val hσ
        simpa [hsigma_val] using this
      have hlow : (t : ℝ) + δ ≤ sInf (T.carrier ∩ Set.Ioi (t : ℝ)) := by
        apply le_csInf hA
        intro y hy
        by_contra hy_lt
        push_neg at hy_lt
        have hy_abs : |(y : ℝ) - (t : ℝ)| < δ := by
          rw [abs_lt]
          constructor <;> linarith [hy.2, hδ, hy_lt]
        have hy_eq : y = t := hiso y hy_abs
        linarith [hy_eq, hy.2]
      linarith [hlow, hsInf]
    have hx_lt : ∃ z : T.carrier, (z : ℝ) < (t : ℝ) := by
      rcases h_nontriv with ⟨x, y, hxy⟩
      have hxle : (x : ℝ) ≤ (t : ℝ) := le_of_not_gt (hno_gt x)
      have hyle : (y : ℝ) ≤ (t : ℝ) := le_of_not_gt (hno_gt y)
      by_cases hx : (x : ℝ) = (t : ℝ)
      · have hy_ne : (y : ℝ) ≠ (t : ℝ) := by
          intro hyeq
          apply hxy
          ext
          exact hx.trans hyeq.symm
        exact ⟨y, lt_of_le_of_ne hyle hy_ne⟩
      · exact ⟨x, lt_of_le_of_ne hxle hx⟩
    rcases hx_lt with ⟨z, hzlt⟩
    have hB : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := ⟨z, z.2, hzlt⟩
    have hB_bound : ∀ y ∈ T.carrier ∩ Set.Iio (t : ℝ), y ≤ (t : ℝ) - δ := by
      intro y hy
      by_contra hle
      push_neg at hle
      have hy_abs : |(y : ℝ) - (t : ℝ)| < δ := by
        rw [abs_lt]
        constructor <;> linarith [hle, hy.2, hδ]
      have hy_eq : y = t := hiso y hy_abs
      linarith [hy_eq, hy.2]
    have hSup_le : sSup (T.carrier ∩ Set.Iio (t : ℝ)) ≤ (t : ℝ) - δ :=
      csSup_le hB hB_bound
    have hrho_val : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
      simp [rho, hB]
    have hrho_lt : (T.rho t : ℝ) < (t : ℝ) := by
      rw [hrho_val]
      linarith
    have hmax : IsLeftScatteredMax T t := by
      refine ⟨?_, hrho_lt⟩
      intro s
      exact le_of_not_gt (hno_gt s)
    exact hκ hmax
  · exact ⟨t, by simpa using hδ, hσ⟩

lemma deltaDerivative_unique_of_nontrivial' (T : TimeScale)
    (h_nontriv : ∃ x y : T.carrier, x ≠ y)
    (f : T.carrier → ℝ) (t : T.carrier) (hκ : t ∈ kappa T)
    (L1 L2 : ℝ) (h1 : IsDeltaDifferentiableAt T f t L1)
    (h2 : IsDeltaDifferentiableAt T f t L2) :
    L1 = L2 := by
  by_contra hne
  have hne_abs : 0 < |L1 - L2| := abs_pos.mpr (sub_ne_zero.mpr hne)
  let ε : ℝ := |L1 - L2| / 4
  have hε_pos : 0 < ε := by
    dsimp [ε]
    linarith
  rcases h1 with ⟨hκ1, h1⟩
  rcases h2 with ⟨hκ2, h2⟩
  rcases h1 ε hε_pos with ⟨δ1, hδ1_pos, hδ1⟩
  rcases h2 ε hε_pos with ⟨δ2, hδ2_pos, hδ2⟩
  let δ : ℝ := min δ1 δ2
  have hδ_pos : 0 < δ := by
    dsimp [δ]
    exact lt_min hδ1_pos hδ2_pos
  rcases exists_close_ne_sigma_of_nontrivial T h_nontriv t hκ hδ_pos with
    ⟨s, hs_close, hs_ne⟩
  have hs_close' : |(s : ℝ) - (t : ℝ)| < min δ1 δ2 := by
    simpa [δ] using hs_close
  have hs_close1 : |(s : ℝ) - (t : ℝ)| < δ1 :=
    lt_of_lt_of_le hs_close' (min_le_left _ _)
  have hs_close2 : |(s : ℝ) - (t : ℝ)| < δ2 :=
    lt_of_lt_of_le hs_close' (min_le_right _ _)
  have hineq1 := hδ1 s hs_close1
  have hineq2 := hδ2 s hs_close2
  have hs_ne_real : (T.sigma t : ℝ) ≠ (s : ℝ) := by
    intro h
    exact hs_ne (Subtype.ext h)
  have hC_pos : 0 < |(T.sigma t : ℝ) - (s : ℝ)| :=
    abs_pos.mpr (sub_ne_zero.mpr hs_ne_real)
  have h_abs : |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)| ≤
      2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    calc
      |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)|
          = |(L1 - L2) * ((T.sigma t : ℝ) - (s : ℝ))| := by rw [abs_mul]
      _ = |((f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))) -
            ((f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ)))| := by
            congr 1
            ring
      _ ≤ |(f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))| +
            |(f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ))| := abs_sub _ _
      _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| + ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
            linarith [hineq1, hineq2]
      _ = 2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by ring
  have hL : |L1 - L2| ≤ 2 * ε := le_of_mul_le_mul_right h_abs hC_pos
  have hL' : |L1 - L2| ≤ |L1 - L2| / 2 := by
    calc
      |L1 - L2| ≤ 2 * ε := hL
      _ = |L1 - L2| / 2 := by dsimp [ε]; ring
  linarith

theorem cauchy_integral_properties_goal_1 : ∀ (T : TimeScale) (f g : ↑T.carrier → ℝ)
  (a b : ↑T.carrier),
  T.IsRdContinuous f →
    T.IsRdContinuous g →
      ∀ (F G H : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F f) (hG : T.IsPreAntiderivative G g)
        (hH : T.IsPreAntiderivative H fun t => f t + g t),
        T.cauchyIntegral (fun t => f t + g t) H hH a b =
          T.cauchyIntegral f F hF a b + T.cauchyIntegral g G hG a b := by
  intro T f g a b hf hg F G H hF hG hH
  rcases hF with ⟨D_F, hF_pred, hF_deriv⟩
  rcases hG with ⟨D_G, hG_pred, hG_deriv⟩
  rcases hH with ⟨D_H, hH_pred, hH_deriv⟩
  let D : Set T.carrier := D_H ∩ D_F ∩ D_G
  by_cases h_sing : ∀ x y : T.carrier, x = y
  · have hab : a = b := h_sing a b
    rw [← hab]
    simp [cauchyIntegral]
  · have h_nontriv : ∃ x y : T.carrier, x ≠ y := by
      push_neg at h_sing
      exact h_sing
    have hH_cont : Continuous H := hH_pred.1
    have hH_sub : D_H ⊆ kappa T := hH_pred.2.1
    have hH_count : (kappa T \ D_H).Countable := hH_pred.2.2.1
    have hH_rs : ∀ t, t ∈ kappa T \ D_H → ¬ RightScattered T t := hH_pred.2.2.2.1
    have hH_diff : ∀ t, t ∈ D_H → IsDeltaDifferentiableAtSome T H t := hH_pred.2.2.2.2
    have hF_cont : Continuous F := hF_pred.1
    have hF_sub : D_F ⊆ kappa T := hF_pred.2.1
    have hF_count : (kappa T \ D_F).Countable := hF_pred.2.2.1
    have hF_rs : ∀ t, t ∈ kappa T \ D_F → ¬ RightScattered T t := hF_pred.2.2.2.1
    have hF_diff : ∀ t, t ∈ D_F → IsDeltaDifferentiableAtSome T F t := hF_pred.2.2.2.2
    have hG_cont : Continuous G := hG_pred.1
    have hG_sub : D_G ⊆ kappa T := hG_pred.2.1
    have hG_count : (kappa T \ D_G).Countable := hG_pred.2.2.1
    have hG_rs : ∀ t, t ∈ kappa T \ D_G → ¬ RightScattered T t := hG_pred.2.2.2.1
    have hG_diff : ∀ t, t ∈ D_G → IsDeltaDifferentiableAtSome T G t := hG_pred.2.2.2.2
    have hD_sub : D ⊆ kappa T := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      exact hF_sub ht'.1.2
    have hD_count : (kappa T \ D).Countable := by
      apply Set.Countable.mono _ (hH_count.union (hF_count.union hG_count))
      intro t ht
      have htκ : t ∈ kappa T := ht.1
      have htD : t ∉ D := ht.2
      have hnot : t ∉ D_H ∨ t ∉ D_F ∨ t ∉ D_G := by
        dsimp [D] at htD
        simp only [Set.mem_inter_iff] at htD
        tauto
      rcases hnot with hH | hF | hG
      · exact Or.inl ⟨htκ, hH⟩
      · exact Or.inr (Or.inl ⟨htκ, hF⟩)
      · exact Or.inr (Or.inr ⟨htκ, hG⟩)
    have hD_rs : ∀ t, t ∈ kappa T \ D → ¬ RightScattered T t := by
      intro t ht
      have htκ : t ∈ kappa T := ht.1
      have htD : t ∉ D := ht.2
      have hnot : t ∉ D_H ∨ t ∉ D_F ∨ t ∉ D_G := by
        dsimp [D] at htD
        simp only [Set.mem_inter_iff] at htD
        tauto
      rcases hnot with hH | hF | hG
      · exact hH_rs t ⟨htκ, hH⟩
      · exact hF_rs t ⟨htκ, hF⟩
      · exact hG_rs t ⟨htκ, hG⟩
    have hH_pred_D : IsPredifferentiableWithRegionOfDifferentiation T H D := by
      refine ⟨hH_cont, hD_sub, hD_count, hD_rs, ?_⟩
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      exact hH_diff t ht'.1.1
    have hFG_cont : Continuous (fun s => F s + G s) := hF_cont.add hG_cont
    have hFG_diff : ∀ t, t ∈ D → IsDeltaDifferentiableAtSome T (fun s => F s + G s) t := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      have htF : t ∈ D_F := ht'.1.2
      have htG : t ∈ D_G := ht'.2
      have htκ : t ∈ kappa T := hF_sub htF
      rcases hF_diff t htF with ⟨Lf, hLf⟩
      rcases hG_diff t htG with ⟨Lg, hLg⟩
      exact ⟨Lf + Lg, (delta_differentiable_operations T F G t htκ Lf Lg hLf hLg).1⟩
    have hFG_pred_D : IsPredifferentiableWithRegionOfDifferentiation T (fun s => F s + G s) D :=
      ⟨hFG_cont, hD_sub, hD_count, hD_rs, hFG_diff⟩
    have hderiv_eq : ∀ (t : T.carrier) (ht : t ∈ D),
        deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) =
          deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      have htH : t ∈ D_H := ht'.1.1
      have htF : t ∈ D_F := ht'.1.2
      have htG : t ∈ D_G := ht'.2
      have htκ : t ∈ kappa T := hF_sub htF
      have hH_deriv_t : deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) = f t + g t := by
        rw [show hH_pred_D.2.2.2.2 t ht = hH_pred.2.2.2.2 t htH from Subsingleton.elim _ _]
        exact hH_deriv t htH
      have hFG_deriv_t :
          deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) = f t + g t := by
        have hF_deriv_t : deltaDerivative T F t (hF_diff t htF) = f t := hF_deriv t htF
        have hG_deriv_t : deltaDerivative T G t (hG_diff t htG) = g t := hG_deriv t htG
        have hF_diff_at : IsDeltaDifferentiableAt T F t (f t) := by
          have := deltaDerivative_spec T F t (hF_diff t htF)
          rwa [hF_deriv_t] at this
        have hG_diff_at : IsDeltaDifferentiableAt T G t (g t) := by
          have := deltaDerivative_spec T G t (hG_diff t htG)
          rwa [hG_deriv_t] at this
        have hsum_at : IsDeltaDifferentiableAt T (fun s => F s + G s) t (f t + g t) :=
          (delta_differentiable_operations T F G t htκ (f t) (g t) hF_diff_at hG_diff_at).1
        exact deltaDerivative_unique_of_nontrivial' T h_nontriv (fun s => F s + G s) t htκ
          (deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) (f t + g t)
          (deltaDerivative_spec T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) hsum_at
      rw [hH_deriv_t, hFG_deriv_t]
    have hcor :=
      (predifferentiable_corollary T H (fun s => F s + G s) D hH_pred_D hFG_pred_D).2.2
        hderiv_eq
    rcases hcor with ⟨C, hC⟩
    have hK : ∀ t, H t - (F t + G t) = -C := by
      intro t
      have := hC t
      linarith
    simp only [cauchyIntegral]
    have hb := hK b
    have ha := hK a
    linarith

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 30, col 26:
linarith failed to find a contradiction
case left
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
h : ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → T.sigma t = s
hiso : ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → s = t
u : ↑T.carrier
hu : ↑t < ↑u
hA : (T.carrier ∩ Set.Ioi ↑t).Nonempty
hsigma_val : ↑(T.sigma t) = sInf (T.carrier ∩ Set.Ioi ↑t)
hsInf : sInf (T.carrier ∩ Set.Ioi ↑t) = ↑t
y : ℝ
hy : y ∈ T.carrier ∩ Set.Ioi ↑t
hy_lt : y < ↑t + δ
a✝ : y - ↑t ≤ -δ
⊢ False
failed

error at line 31, col 35:
Application type mismatch: The argument
  y
has type
  ℝ
but is expected to have type
  ↑T.carrier
in the application
  hiso y

error at line 32, col 8:
linarith failed to find a contradiction
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
h : ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → T.sigma t = s
hiso : ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → s = t
u : ↑T.carrier
hu : ↑t < ↑u
hA : (T.carrier ∩ Set.Ioi ↑t).Nonempty
hsigma_val : ↑(T.sigma t) = sInf (T.carrier ∩ Set.Ioi ↑t)
hsInf : sInf (T.carrier ∩ Set.Ioi ↑t) = ↑t
y : ℝ
hy : y ∈ T.carrier ∩ Set.Ioi ↑t
hy_lt : y < ↑t + δ
hy_abs : |y - ↑t| < δ
hy_eq : y = ↑t
⊢ False
failed

error at line 54, col 24:
linarith failed to find a contradiction
case right
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
h : ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → T.sigma t = s
hiso : ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → s = t
hno_gt : ∀ (u : ↑T.carrier), ¬↑t < ↑u
z : ↑T.carrier
hzlt : ↑z < ↑t
hB : (T.carrier ∩ Set.Iio ↑t).Nonempty
y : ℝ
hy : y ∈ T.carrier ∩ Set.Iio ↑t
hle : ↑t - δ < y
a✝ : δ ≤ y - ↑t
⊢ False
failed

error at line 55, col 33:
Application type mismatch: The argument
  y
has type
  ℝ
but is expected to have type
  ↑T.carrier
in the application
  hiso y

error at line 56, col 6:
linarith failed to find a contradiction
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
h : ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → T.sigma t = s
hiso : ∀ (s : ↑T.carrier), |↑s - ↑t| < δ → s = t
hno_gt : ∀ (u : ↑T.carrier), ¬↑t < ↑u
z : ↑T.carrier
hzlt : ↑z < ↑t
hB : (T.carrier ∩ Set.Iio ↑t).Nonempty
y : ℝ
hy : y ∈ T.carrier ∩ Set.Iio ↑t
hle : ↑t - δ < y
hy_abs : |y - ↑t| < δ
hy_eq : y = ↑t
⊢ False
failed
```

- loogle `mul_le_mul_right` → `mul_le_mul_right`

- loogle `mul_le_mul_right'` → (no hits) · error: unknown identifier 'mul_le_mul_right''

- loogle `_ * _ ≤ _ * _ ↔ _ ≤ _` → `Nat.mul_le_mul_left_iff`, `Nat.mul_le_mul_right_iff`, `Nat.mul_self_le_mul_self_iff`, `Int.mul_le_mul_iff_of_pos_right`, `Int.mul_le_mul_left`, `Int.mul_le_mul_left_of_neg`, `Int.mul_le_mul_right`, `Int.mul_le_mul_right_of_neg`

- loogle `mul_le_mul_right₀` → (no hits) · error: unknown identifier 'mul_le_mul_right₀'

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

lemma exists_close_ne_sigma_of_nontrivial (T : TimeScale)
    (h_nontriv : ∃ x y : T.carrier, x ≠ y)
    (t : T.carrier) (hκ : t ∈ kappa T) {δ : ℝ} (hδ : 0 < δ) :
    ∃ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ ∧ T.sigma t ≠ s := by
  by_cases hσ : T.sigma t = t
  · by_cases hA : (T.carrier ∩ Set.Ioi (t : ℝ)).Nonempty
    · -- subcase 2a: points above t approach t
      have hsigma_val : (T.sigma t : ℝ) = sInf (T.carrier ∩ Set.Ioi (t : ℝ)) := by
        simp [sigma, hA]
      have hsInf : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) = (t : ℝ) := by
        rw [← hsigma_val]
        exact congrArg Subtype.val hσ
      have hex : ∃ y ∈ T.carrier ∩ Set.Ioi (t : ℝ), y < (t : ℝ) + δ := by
        by_contra h
        push_neg at h
        have hle : (t : ℝ) + δ ≤ sInf (T.carrier ∩ Set.Ioi (t : ℝ)) :=
          le_csInf hA h
        linarith
      rcases hex with ⟨y, hy, hy_lt⟩
      refine ⟨⟨y, hy.1⟩, ?_, ?_⟩
      · rw [abs_lt]
        constructor <;> linarith [hy.2]
      · intro heq
        have hs_eq_t : (⟨y, hy.1⟩ : T.carrier) = t := heq.symm.trans hσ
        have hy_eq : y = (t : ℝ) := congrArg Subtype.val hs_eq_t
        linarith [hy.2]
    · -- subcase 2b: t is a maximum
      have hmax : ∀ s : T.carrier, (s : ℝ) ≤ (t : ℝ) := by
        intro s
        by_contra h
        push_neg at h
        exact hA ⟨s, s.2, h⟩
      have hrho_ge : ¬ (T.rho t : ℝ) < (t : ℝ) := by
        intro hlt
        exact hκ ⟨hmax, hlt⟩
      have hrho_le : (T.rho t : ℝ) ≤ (t : ℝ) := by
        by_cases hB : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty
        · have hval : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
            simp [rho, hB]
          rw [hval]
          exact csSup_le hB (fun y hy => le_of_lt hy.2)
        · have hval : T.rho t = t := by
            simp [rho, hB]
          rw [hval]
      have hrho : (T.rho t : ℝ) = (t : ℝ) := le_antisymm hrho_le (le_of_not_gt hrho_ge)
      have hB : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
        rcases h_nontriv with ⟨x, y, hxy⟩
        have hz : ∃ z : T.carrier, z ≠ t := by
          by_cases hx : x = t
          · exact ⟨y, fun hy => hxy (hx.trans hy.symm)⟩
          · exact ⟨x, hx⟩
        rcases hz with ⟨z, hz⟩
        have hzlt : (z : ℝ) < (t : ℝ) := lt_of_le_of_ne (hmax z) (by
          intro h
          exact hz (Subtype.ext h))
        exact ⟨z, z.2, hzlt⟩
      have hrho_val : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
        simp [rho, hB]
      have hsSup : sSup (T.carrier ∩ Set.Iio (t : ℝ)) = (t : ℝ) := by
        rw [← hrho_val]
        exact hrho
      have hex : ∃ y ∈ T.carrier ∩ Set.Iio (t : ℝ), (t : ℝ) - δ < y := by
        by_contra h
        push_neg at h
        have hle : sSup (T.carrier ∩ Set.Iio (t : ℝ)) ≤ (t : ℝ) - δ :=
          csSup_le hB h
        linarith
      rcases hex with ⟨y, hy, hy_gt⟩
      refine ⟨⟨y, hy.1⟩, ?_, ?_⟩
      · rw [abs_lt]
        constructor <;> linarith [hy.2]
      · intro heq
        have hs_eq_t : (⟨y, hy.1⟩ : T.carrier) = t := heq.symm.trans hσ
        have hy_eq : y = (t : ℝ) := congrArg Subtype.val hs_eq_t
        linarith [hy.2]
  · exact ⟨t, by simpa using hδ, hσ⟩

lemma deltaDerivative_unique_of_nontrivial' (T : TimeScale)
    (h_nontriv : ∃ x y : T.carrier, x ≠ y)
    (f : T.carrier → ℝ) (t : T.carrier) (hκ : t ∈ kappa T)
    (L1 L2 : ℝ) (h1 : IsDeltaDifferentiableAt T f t L1)
    (h2 : IsDeltaDifferentiableAt T f t L2) :
    L1 = L2 := by
  by_contra hne
  have hne_abs : 0 < |L1 - L2| := abs_pos.mpr (sub_ne_zero.mpr hne)
  let ε : ℝ := |L1 - L2| / 4
  have hε_pos : 0 < ε := by
    dsimp [ε]
    linarith
  rcases h1 with ⟨hκ1, h1⟩
  rcases h2 with ⟨hκ2, h2⟩
  rcases h1 ε hε_pos with ⟨δ1, hδ1_pos, hδ1⟩
  rcases h2 ε hε_pos with ⟨δ2, hδ2_pos, hδ2⟩
  let δ : ℝ := min δ1 δ2
  have hδ_pos : 0 < δ := by
    dsimp [δ]
    exact lt_min hδ1_pos hδ2_pos
  rcases exists_close_ne_sigma_of_nontrivial T h_nontriv t hκ hδ_pos with
    ⟨s, hs_close, hs_ne⟩
  have hs_close' : |(s : ℝ) - (t : ℝ)| < min δ1 δ2 := by
    simpa [δ] using hs_close
  have hs_close1 : |(s : ℝ) - (t : ℝ)| < δ1 :=
    lt_of_lt_of_le hs_close' (min_le_left _ _)
  have hs_close2 : |(s : ℝ) - (t : ℝ)| < δ2 :=
    lt_of_lt_of_le hs_close' (min_le_right _ _)
  have hineq1 := hδ1 s hs_close1
  have hineq2 := hδ2 s hs_close2
  have hs_ne_real : (T.sigma t : ℝ) ≠ (s : ℝ) := by
    intro h
    exact hs_ne (Subtype.ext h)
  have hC_pos : 0 < |(T.sigma t : ℝ) - (s : ℝ)| :=
    abs_pos.mpr (sub_ne_zero.mpr hs_ne_real)
  have h_abs : |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)| ≤
      2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    calc
      |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)|
          = |(L1 - L2) * ((T.sigma t : ℝ) - (s : ℝ))| := by rw [abs_mul]
      _ = |((f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))) -
            ((f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ)))| := by
            congr 1
            ring
      _ ≤ |(f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))| +
            |(f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ))| := abs_sub _ _
      _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| + ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
            linarith [hineq1, hineq2]
      _ = 2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by ring
  have hL : |L1 - L2| ≤ 2 * ε := le_of_mul_le_mul_right h_abs hC_pos
  have hL' : |L1 - L2| ≤ |L1 - L2| / 2 := by
    calc
      |L1 - L2| ≤ 2 * ε := hL
      _ = |L1 - L2| / 2 := by dsimp [ε]; ring
  linarith

theorem cauchy_integral_properties_goal_1 : ∀ (T : TimeScale) (f g : ↑T.carrier → ℝ)
  (a b : ↑T.carrier),
  T.IsRdContinuous f →
    T.IsRdContinuous g →
      ∀ (F G H : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F f) (hG : T.IsPreAntiderivative G g)
        (hH : T.IsPreAntiderivative H fun t => f t + g t),
        T.cauchyIntegral (fun t => f t + g t) H hH a b =
          T.cauchyIntegral f F hF a b + T.cauchyIntegral g G hG a b := by
  intro T f g a b hf hg F G H hF hG hH
  rcases hF with ⟨D_F, hF_pred, hF_deriv⟩
  rcases hG with ⟨D_G, hG_pred, hG_deriv⟩
  rcases hH with ⟨D_H, hH_pred, hH_deriv⟩
  let D : Set T.carrier := D_H ∩ D_F ∩ D_G
  by_cases h_sing : ∀ x y : T.carrier, x = y
  · have hab : a = b := h_sing a b
    rw [← hab]
    simp [cauchyIntegral]
  · have h_nontriv : ∃ x y : T.carrier, x ≠ y := by
      push_neg at h_sing
      exact h_sing
    have hH_cont : Continuous H := hH_pred.1
    have hH_sub : D_H ⊆ kappa T := hH_pred.2.1
    have hH_count : (kappa T \ D_H).Countable := hH_pred.2.2.1
    have hH_rs : ∀ t, t ∈ kappa T \ D_H → ¬ RightScattered T t := hH_pred.2.2.2.1
    have hH_diff : ∀ t, t ∈ D_H → IsDeltaDifferentiableAtSome T H t := hH_pred.2.2.2.2
    have hF_cont : Continuous F := hF_pred.1
    have hF_sub : D_F ⊆ kappa T := hF_pred.2.1
    have hF_count : (kappa T \ D_F).Countable := hF_pred.2.2.1
    have hF_rs : ∀ t, t ∈ kappa T \ D_F → ¬ RightScattered T t := hF_pred.2.2.2.1
    have hF_diff : ∀ t, t ∈ D_F → IsDeltaDifferentiableAtSome T F t := hF_pred.2.2.2.2
    have hG_cont : Continuous G := hG_pred.1
    have hG_sub : D_G ⊆ kappa T := hG_pred.2.1
    have hG_count : (kappa T \ D_G).Countable := hG_pred.2.2.1
    have hG_rs : ∀ t, t ∈ kappa T \ D_G → ¬ RightScattered T t := hG_pred.2.2.2.1
    have hG_diff : ∀ t, t ∈ D_G → IsDeltaDifferentiableAtSome T G t := hG_pred.2.2.2.2
    have hD_sub : D ⊆ kappa T := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      exact hF_sub ht'.1.2
    have hD_count : (kappa T \ D).Countable := by
      apply Set.Countable.mono _ (hH_count.union (hF_count.union hG_count))
      intro t ht
      have htκ : t ∈ kappa T := ht.1
      have htD : t ∉ D := ht.2
      have hnot : t ∉ D_H ∨ t ∉ D_F ∨ t ∉ D_G := by
        dsimp [D] at htD
        simp only [Set.mem_inter_iff] at htD
        tauto
      rcases hnot with hH | hF | hG
      · exact Or.inl ⟨htκ, hH⟩
      · exact Or.inr (Or.inl ⟨htκ, hF⟩)
      · exact Or.inr (Or.inr ⟨htκ, hG⟩)
    have hD_rs : ∀ t, t ∈ kappa T \ D → ¬ RightScattered T t := by
      intro t ht
      have htκ : t ∈ kappa T := ht.1
      have htD : t ∉ D := ht.2
      have hnot : t ∉ D_H ∨ t ∉ D_F ∨ t ∉ D_G := by
        dsimp [D] at htD
        simp only [Set.mem_inter_iff] at htD
        tauto
      rcases hnot with hH | hF | hG
      · exact hH_rs t ⟨htκ, hH⟩
      · exact hF_rs t ⟨htκ, hF⟩
      · exact hG_rs t ⟨htκ, hG⟩
    have hH_pred_D : IsPredifferentiableWithRegionOfDifferentiation T H D := by
      refine ⟨hH_cont, hD_sub, hD_count, hD_rs, ?_⟩
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      exact hH_diff t ht'.1.1
    have hFG_cont : Continuous (fun s => F s + G s) := hF_cont.add hG_cont
    have hFG_diff : ∀ t, t ∈ D → IsDeltaDifferentiableAtSome T (fun s => F s + G s) t := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      have htF : t ∈ D_F := ht'.1.2
      have htG : t ∈ D_G := ht'.2
      have htκ : t ∈ kappa T := hF_sub htF
      rcases hF_diff t htF with ⟨Lf, hLf⟩
      rcases hG_diff t htG with ⟨Lg, hLg⟩
      exact ⟨Lf + Lg, (delta_differentiable_operations T F G t htκ Lf Lg hLf hLg).1⟩
    have hFG_pred_D : IsPredifferentiableWithRegionOfDifferentiation T (fun s => F s + G s) D :=
      ⟨hFG_cont, hD_sub, hD_count, hD_rs, hFG_diff⟩
    have hderiv_eq : ∀ (t : T.carrier) (ht : t ∈ D),
        deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) =
          deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      have htH : t ∈ D_H := ht'.1.1
      have htF : t ∈ D_F := ht'.1.2
      have htG : t ∈ D_G := ht'.2
      have htκ : t ∈ kappa T := hF_sub htF
      have hH_deriv_t : deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) = f t + g t := by
        rw [show hH_pred_D.2.2.2.2 t ht = hH_pred.2.2.2.2 t htH from Subsingleton.elim _ _]
        exact hH_deriv t htH
      have hFG_deriv_t :
          deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) = f t + g t := by
        have hF_deriv_t : deltaDerivative T F t (hF_diff t htF) = f t := hF_deriv t htF
        have hG_deriv_t : deltaDerivative T G t (hG_diff t htG) = g t := hG_deriv t htG
        have hF_diff_at : IsDeltaDifferentiableAt T F t (f t) := by
          have := deltaDerivative_spec T F t (hF_diff t htF)
          rwa [hF_deriv_t] at this
        have hG_diff_at : IsDeltaDifferentiableAt T G t (g t) := by
          have := deltaDerivative_spec T G t (hG_diff t htG)
          rwa [hG_deriv_t] at this
        have hsum_at : IsDeltaDifferentiableAt T (fun s => F s + G s) t (f t + g t) :=
          (delta_differentiable_operations T F G t htκ (f t) (g t) hF_diff_at hG_diff_at).1
        exact deltaDerivative_unique_of_nontrivial' T h_nontriv (fun s => F s + G s) t htκ
          (deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) (f t + g t)
          (deltaDerivative_spec T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) hsum_at
      rw [hH_deriv_t, hFG_deriv_t]
    have hcor :=
      (predifferentiable_corollary T H (fun s => F s + G s) D hH_pred_D hFG_pred_D).2.2
        hderiv_eq
    rcases hcor with ⟨C, hC⟩
    have hK : ∀ t, H t - (F t + G t) = -C := by
      intro t
      have := hC t
      linarith
    simp only [cauchyIntegral]
    have hb := hK b
    have ha := hK a
    linarith

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 24, col 24:
linarith failed to find a contradiction
case pos.refine_1.left
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
hA : (T.carrier ∩ Set.Ioi ↑t).Nonempty
hsigma_val : ↑(T.sigma t) = sInf (T.carrier ∩ Set.Ioi ↑t)
hsInf : sInf (T.carrier ∩ Set.Ioi ↑t) = ↑t
y : ℝ
hy : y ∈ T.carrier ∩ Set.Ioi ↑t
hy_lt : y < ↑t + δ
a✝ : ↑⟨y, ⋯⟩ - ↑t ≤ -δ
⊢ False
failed

error at line 28, col 8:
linarith failed to find a contradiction
case pos.refine_2
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
hA : (T.carrier ∩ Set.Ioi ↑t).Nonempty
hsigma_val : ↑(T.sigma t) = sInf (T.carrier ∩ Set.Ioi ↑t)
hsInf : sInf (T.carrier ∩ Set.Ioi ↑t) = ↑t
y : ℝ
hy : y ∈ T.carrier ∩ Set.Ioi ↑t
hy_lt : y < ↑t + δ
heq : T.sigma t = ⟨y, ⋯⟩
hs_eq_t : ⟨y, ⋯⟩ = t
hy_eq : y = ↑t
⊢ False
failed

error at line 73, col 24:
linarith failed to find a contradiction
case neg.refine_1.right
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
hA : ¬(T.carrier ∩ Set.Ioi ↑t).Nonempty
hmax : ∀ (s : ↑T.carrier), ↑s ≤ ↑t
hrho_ge : ¬↑(T.rho t) < ↑t
hrho_le : ↑(T.rho t) ≤ ↑t
hrho : ↑(T.rho t) = ↑t
hB : (T.carrier ∩ Set.Iio ↑t).Nonempty
hrho_val : ↑(T.rho t) = sSup (T.carrier ∩ Set.Iio ↑t)
hsSup : sSup (T.carrier ∩ Set.Iio ↑t) = ↑t
y : ℝ
hy : y ∈ T.carrier ∩ Set.Iio ↑t
hy_gt : ↑t - δ < y
a✝ : δ ≤ ↑⟨y, ⋯⟩ - ↑t
⊢ False
failed

error at line 77, col 8:
linarith failed to find a contradiction
case neg.refine_2
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
hA : ¬(T.carrier ∩ Set.Ioi ↑t).Nonempty
hmax : ∀ (s : ↑T.carrier), ↑s ≤ ↑t
hrho_ge : ¬↑(T.rho t) < ↑t
hrho_le : ↑(T.rho t) ≤ ↑t
hrho : ↑(T.rho t) = ↑t
hB : (T.carrier ∩ Set.Iio ↑t).Nonempty
hrho_val : ↑(T.rho t) = sSup (T.carrier ∩ Set.Iio ↑t)
hsSup : sSup (T.carrier ∩ Set.Iio ↑t) = ↑t
y : ℝ
hy : y ∈ T.carrier ∩ Set.Iio ↑t
hy_gt : ↑t - δ < y
heq : T.sigma t = ⟨y, ⋯⟩
hs_eq_t : ⟨y, ⋯⟩ = t
hy_eq : y = ↑t
⊢ False
failed
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

lemma exists_close_ne_sigma_of_nontrivial (T : TimeScale)
    (h_nontriv : ∃ x y : T.carrier, x ≠ y)
    (t : T.carrier) (hκ : t ∈ kappa T) {δ : ℝ} (hδ : 0 < δ) :
    ∃ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ ∧ T.sigma t ≠ s := by
  by_cases hσ : T.sigma t = t
  · by_cases hA : (T.carrier ∩ Set.Ioi (t : ℝ)).Nonempty
    · -- subcase 2a: points above t approach t
      have hsigma_val : (T.sigma t : ℝ) = sInf (T.carrier ∩ Set.Ioi (t : ℝ)) := by
        simp [sigma, hA]
      have hsInf : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) = (t : ℝ) := by
        rw [← hsigma_val]
        exact congrArg Subtype.val hσ
      have hex : ∃ y ∈ T.carrier ∩ Set.Ioi (t : ℝ), y < (t : ℝ) + δ := by
        by_contra h
        push_neg at h
        have hle : (t : ℝ) + δ ≤ sInf (T.carrier ∩ Set.Ioi (t : ℝ)) :=
          le_csInf hA h
        linarith
      rcases hex with ⟨y, hy, hy_lt⟩
      refine ⟨⟨y, hy.1⟩, ?_, ?_⟩
      · simp only [Subtype.coe_mk]
        rw [abs_lt]
        constructor
        · linarith [hy.2, hδ]
        · linarith [hy_lt]
      · intro heq
        have hs_eq_t : (⟨y, hy.1⟩ : T.carrier) = t := heq.symm.trans hσ
        have hy_eq : y = (t : ℝ) := congrArg Subtype.val hs_eq_t
        have hy_gt : (t : ℝ) < y := hy.2
        linarith
    · -- subcase 2b: t is a maximum
      have hmax : ∀ s : T.carrier, (s : ℝ) ≤ (t : ℝ) := by
        intro s
        by_contra h
        push_neg at h
        exact hA ⟨s, s.2, h⟩
      have hrho_ge : ¬ (T.rho t : ℝ) < (t : ℝ) := by
        intro hlt
        exact hκ ⟨hmax, hlt⟩
      have hrho_le : (T.rho t : ℝ) ≤ (t : ℝ) := by
        by_cases hB : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty
        · have hval : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
            simp [rho, hB]
          rw [hval]
          exact csSup_le hB (fun y hy => le_of_lt hy.2)
        · have hval : T.rho t = t := by
            simp [rho, hB]
          rw [hval]
      have hrho : (T.rho t : ℝ) = (t : ℝ) := le_antisymm hrho_le (le_of_not_gt hrho_ge)
      have hB : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
        rcases h_nontriv with ⟨x, y, hxy⟩
        have hz : ∃ z : T.carrier, z ≠ t := by
          by_cases hx : x = t
          · exact ⟨y, fun hy => hxy (hx.trans hy.symm)⟩
          · exact ⟨x, hx⟩
        rcases hz with ⟨z, hz⟩
        have hzlt : (z : ℝ) < (t : ℝ) := lt_of_le_of_ne (hmax z) (by
          intro h
          exact hz (Subtype.ext h))
        exact ⟨z, z.2, hzlt⟩
      have hrho_val : (T.rho t : ℝ) = sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
        simp [rho, hB]
      have hsSup : sSup (T.carrier ∩ Set.Iio (t : ℝ)) = (t : ℝ) := by
        rw [← hrho_val]
        exact hrho
      have hex : ∃ y ∈ T.carrier ∩ Set.Iio (t : ℝ), (t : ℝ) - δ < y := by
        by_contra h
        push_neg at h
        have hle : sSup (T.carrier ∩ Set.Iio (t : ℝ)) ≤ (t : ℝ) - δ :=
          csSup_le hB h
        linarith
      rcases hex with ⟨y, hy, hy_gt⟩
      refine ⟨⟨y, hy.1⟩, ?_, ?_⟩
      · simp only [Subtype.coe_mk]
        rw [abs_lt]
        constructor
        · linarith [hy_gt]
        · linarith [hy.2, hδ]
      · intro heq
        have hs_eq_t : (⟨y, hy.1⟩ : T.carrier) = t := heq.symm.trans hσ
        have hy_eq : y = (t : ℝ) := congrArg Subtype.val hs_eq_t
        have hy_lt : y < (t : ℝ) := hy.2
        linarith
  · exact ⟨t, by simpa using hδ, hσ⟩

lemma deltaDerivative_unique_of_nontrivial' (T : TimeScale)
    (h_nontriv : ∃ x y : T.carrier, x ≠ y)
    (f : T.carrier → ℝ) (t : T.carrier) (hκ : t ∈ kappa T)
    (L1 L2 : ℝ) (h1 : IsDeltaDifferentiableAt T f t L1)
    (h2 : IsDeltaDifferentiableAt T f t L2) :
    L1 = L2 := by
  by_contra hne
  have hne_abs : 0 < |L1 - L2| := abs_pos.mpr (sub_ne_zero.mpr hne)
  let ε : ℝ := |L1 - L2| / 4
  have hε_pos : 0 < ε := by
    dsimp [ε]
    linarith
  rcases h1 with ⟨hκ1, h1⟩
  rcases h2 with ⟨hκ2, h2⟩
  rcases h1 ε hε_pos with ⟨δ1, hδ1_pos, hδ1⟩
  rcases h2 ε hε_pos with ⟨δ2, hδ2_pos, hδ2⟩
  let δ : ℝ := min δ1 δ2
  have hδ_pos : 0 < δ := by
    dsimp [δ]
    exact lt_min hδ1_pos hδ2_pos
  rcases exists_close_ne_sigma_of_nontrivial T h_nontriv t hκ hδ_pos with
    ⟨s, hs_close, hs_ne⟩
  have hs_close' : |(s : ℝ) - (t : ℝ)| < min δ1 δ2 := by
    simpa [δ] using hs_close
  have hs_close1 : |(s : ℝ) - (t : ℝ)| < δ1 :=
    lt_of_lt_of_le hs_close' (min_le_left _ _)
  have hs_close2 : |(s : ℝ) - (t : ℝ)| < δ2 :=
    lt_of_lt_of_le hs_close' (min_le_right _ _)
  have hineq1 := hδ1 s hs_close1
  have hineq2 := hδ2 s hs_close2
  have hs_ne_real : (T.sigma t : ℝ) ≠ (s : ℝ) := by
    intro h
    exact hs_ne (Subtype.ext h)
  have hC_pos : 0 < |(T.sigma t : ℝ) - (s : ℝ)| :=
    abs_pos.mpr (sub_ne_zero.mpr hs_ne_real)
  have h_abs : |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)| ≤
      2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
    calc
      |L1 - L2| * |(T.sigma t : ℝ) - (s : ℝ)|
          = |(L1 - L2) * ((T.sigma t : ℝ) - (s : ℝ))| := by rw [abs_mul]
      _ = |((f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))) -
            ((f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ)))| := by
            congr 1
            ring
      _ ≤ |(f (T.sigma t) - f s) - L2 * ((T.sigma t : ℝ) - (s : ℝ))| +
            |(f (T.sigma t) - f s) - L1 * ((T.sigma t : ℝ) - (s : ℝ))| := abs_sub _ _
      _ ≤ ε * |(T.sigma t : ℝ) - (s : ℝ)| + ε * |(T.sigma t : ℝ) - (s : ℝ)| := by
            linarith [hineq1, hineq2]
      _ = 2 * ε * |(T.sigma t : ℝ) - (s : ℝ)| := by ring
  have hL : |L1 - L2| ≤ 2 * ε := le_of_mul_le_mul_right h_abs hC_pos
  have hL' : |L1 - L2| ≤ |L1 - L2| / 2 := by
    calc
      |L1 - L2| ≤ 2 * ε := hL
      _ = |L1 - L2| / 2 := by dsimp [ε]; ring
  linarith

theorem cauchy_integral_properties_goal_1 : ∀ (T : TimeScale) (f g : ↑T.carrier → ℝ)
  (a b : ↑T.carrier),
  T.IsRdContinuous f →
    T.IsRdContinuous g →
      ∀ (F G H : ↑T.carrier → ℝ) (hF : T.IsPreAntiderivative F f) (hG : T.IsPreAntiderivative G g)
        (hH : T.IsPreAntiderivative H fun t => f t + g t),
        T.cauchyIntegral (fun t => f t + g t) H hH a b =
          T.cauchyIntegral f F hF a b + T.cauchyIntegral g G hG a b := by
  intro T f g a b hf hg F G H hF hG hH
  rcases hF with ⟨D_F, hF_pred, hF_deriv⟩
  rcases hG with ⟨D_G, hG_pred, hG_deriv⟩
  rcases hH with ⟨D_H, hH_pred, hH_deriv⟩
  let D : Set T.carrier := D_H ∩ D_F ∩ D_G
  by_cases h_sing : ∀ x y : T.carrier, x = y
  · have hab : a = b := h_sing a b
    rw [← hab]
    simp [cauchyIntegral]
  · have h_nontriv : ∃ x y : T.carrier, x ≠ y := by
      push_neg at h_sing
      exact h_sing
    have hH_cont : Continuous H := hH_pred.1
    have hH_sub : D_H ⊆ kappa T := hH_pred.2.1
    have hH_count : (kappa T \ D_H).Countable := hH_pred.2.2.1
    have hH_rs : ∀ t, t ∈ kappa T \ D_H → ¬ RightScattered T t := hH_pred.2.2.2.1
    have hH_diff : ∀ t, t ∈ D_H → IsDeltaDifferentiableAtSome T H t := hH_pred.2.2.2.2
    have hF_cont : Continuous F := hF_pred.1
    have hF_sub : D_F ⊆ kappa T := hF_pred.2.1
    have hF_count : (kappa T \ D_F).Countable := hF_pred.2.2.1
    have hF_rs : ∀ t, t ∈ kappa T \ D_F → ¬ RightScattered T t := hF_pred.2.2.2.1
    have hF_diff : ∀ t, t ∈ D_F → IsDeltaDifferentiableAtSome T F t := hF_pred.2.2.2.2
    have hG_cont : Continuous G := hG_pred.1
    have hG_sub : D_G ⊆ kappa T := hG_pred.2.1
    have hG_count : (kappa T \ D_G).Countable := hG_pred.2.2.1
    have hG_rs : ∀ t, t ∈ kappa T \ D_G → ¬ RightScattered T t := hG_pred.2.2.2.1
    have hG_diff : ∀ t, t ∈ D_G → IsDeltaDifferentiableAtSome T G t := hG_pred.2.2.2.2
    have hD_sub : D ⊆ kappa T := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      exact hF_sub ht'.1.2
    have hD_count : (kappa T \ D).Countable := by
      apply Set.Countable.mono _ (hH_count.union (hF_count.union hG_count))
      intro t ht
      have htκ : t ∈ kappa T := ht.1
      have htD : t ∉ D := ht.2
      have hnot : t ∉ D_H ∨ t ∉ D_F ∨ t ∉ D_G := by
        dsimp [D] at htD
        simp only [Set.mem_inter_iff] at htD
        tauto
      rcases hnot with hH | hF | hG
      · exact Or.inl ⟨htκ, hH⟩
      · exact Or.inr (Or.inl ⟨htκ, hF⟩)
      · exact Or.inr (Or.inr ⟨htκ, hG⟩)
    have hD_rs : ∀ t, t ∈ kappa T \ D → ¬ RightScattered T t := by
      intro t ht
      have htκ : t ∈ kappa T := ht.1
      have htD : t ∉ D := ht.2
      have hnot : t ∉ D_H ∨ t ∉ D_F ∨ t ∉ D_G := by
        dsimp [D] at htD
        simp only [Set.mem_inter_iff] at htD
        tauto
      rcases hnot with hH | hF | hG
      · exact hH_rs t ⟨htκ, hH⟩
      · exact hF_rs t ⟨htκ, hF⟩
      · exact hG_rs t ⟨htκ, hG⟩
    have hH_pred_D : IsPredifferentiableWithRegionOfDifferentiation T H D := by
      refine ⟨hH_cont, hD_sub, hD_count, hD_rs, ?_⟩
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      exact hH_diff t ht'.1.1
    have hFG_cont : Continuous (fun s => F s + G s) := hF_cont.add hG_cont
    have hFG_diff : ∀ t, t ∈ D → IsDeltaDifferentiableAtSome T (fun s => F s + G s) t := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      have htF : t ∈ D_F := ht'.1.2
      have htG : t ∈ D_G := ht'.2
      have htκ : t ∈ kappa T := hF_sub htF
      rcases hF_diff t htF with ⟨Lf, hLf⟩
      rcases hG_diff t htG with ⟨Lg, hLg⟩
      exact ⟨Lf + Lg, (delta_differentiable_operations T F G t htκ Lf Lg hLf hLg).1⟩
    have hFG_pred_D : IsPredifferentiableWithRegionOfDifferentiation T (fun s => F s + G s) D :=
      ⟨hFG_cont, hD_sub, hD_count, hD_rs, hFG_diff⟩
    have hderiv_eq : ∀ (t : T.carrier) (ht : t ∈ D),
        deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) =
          deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) := by
      intro t ht
      have ht' : t ∈ D_H ∩ D_F ∩ D_G := by
        dsimp [D] at ht
        exact ht
      have htH : t ∈ D_H := ht'.1.1
      have htF : t ∈ D_F := ht'.1.2
      have htG : t ∈ D_G := ht'.2
      have htκ : t ∈ kappa T := hF_sub htF
      have hH_deriv_t : deltaDerivative T H t (hH_pred_D.2.2.2.2 t ht) = f t + g t := by
        rw [show hH_pred_D.2.2.2.2 t ht = hH_pred.2.2.2.2 t htH from Subsingleton.elim _ _]
        exact hH_deriv t htH
      have hFG_deriv_t :
          deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht) = f t + g t := by
        have hF_deriv_t : deltaDerivative T F t (hF_diff t htF) = f t := hF_deriv t htF
        have hG_deriv_t : deltaDerivative T G t (hG_diff t htG) = g t := hG_deriv t htG
        have hF_diff_at : IsDeltaDifferentiableAt T F t (f t) := by
          have := deltaDerivative_spec T F t (hF_diff t htF)
          rwa [hF_deriv_t] at this
        have hG_diff_at : IsDeltaDifferentiableAt T G t (g t) := by
          have := deltaDerivative_spec T G t (hG_diff t htG)
          rwa [hG_deriv_t] at this
        have hsum_at : IsDeltaDifferentiableAt T (fun s => F s + G s) t (f t + g t) :=
          (delta_differentiable_operations T F G t htκ (f t) (g t) hF_diff_at hG_diff_at).1
        exact deltaDerivative_unique_of_nontrivial' T h_nontriv (fun s => F s + G s) t htκ
          (deltaDerivative T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) (f t + g t)
          (deltaDerivative_spec T (fun s => F s + G s) t (hFG_pred_D.2.2.2.2 t ht)) hsum_at
      rw [hH_deriv_t, hFG_deriv_t]
    have hcor :=
      (predifferentiable_corollary T H (fun s => F s + G s) D hH_pred_D hFG_pred_D).2.2
        hderiv_eq
    rcases hcor with ⟨C, hC⟩
    have hK : ∀ t, H t - (F t + G t) = -C := by
      intro t
      have := hC t
      linarith
    simp only [cauchyIntegral]
    have hb := hK b
    have ha := hK a
    linarith

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 26, col 10:
linarith failed to find a contradiction
case pos.refine_1.left
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
hA : (T.carrier ∩ Set.Ioi ↑t).Nonempty
hsigma_val : ↑(T.sigma t) = sInf (T.carrier ∩ Set.Ioi ↑t)
hsInf : sInf (T.carrier ∩ Set.Ioi ↑t) = ↑t
y : ℝ
hy : y ∈ T.carrier ∩ Set.Ioi ↑t
hy_lt : y < ↑t + δ
a✝ : y - ↑t ≤ -δ
⊢ False
failed

error at line 80, col 10:
linarith failed to find a contradiction
case neg.refine_1.right
T : TimeScale
h_nontriv : ∃ x y, x ≠ y
t : ↑T.carrier
hκ : t ∈ T.kappa
δ : ℝ
hδ : 0 < δ
hσ : T.sigma t = t
hA : ¬(T.carrier ∩ Set.Ioi ↑t).Nonempty
hmax : ∀ (s : ↑T.carrier), ↑s ≤ ↑t
hrho_ge : ¬↑(T.rho t) < ↑t
hrho_le : ↑(T.rho t) ≤ ↑t
hrho : ↑(T.rho t) = ↑t
hB : (T.carrier ∩ Set.Iio ↑t).Nonempty
hrho_val : ↑(T.rho t) = sSup (T.carrier ∩ Set.Iio ↑t)
hsSup : sSup (T.carrier ∩ Set.Iio ↑t) = ↑t
y : ℝ
hy : y ∈ T.carrier ∩ Set.Iio ↑t
hy_gt : ↑t - δ < y
a✝ : δ ≤ y - ↑t
⊢ False
failed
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
theorem cauchy_integral_properties
    (T : TimeScale) (f g : T.carrier → ℝ) (a b c : T.carrier) (α : ℝ)
    (hf : IsRdContinuous T f) (hg : IsRdContinuous T g) :
    (∀ (F G H : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g)
        (hH : IsPreAntiderivative T H (fun t : T.carrier => f t + g t)),
      cauchyIntegral T (fun t : T.carrier => f t + g t) H hH a b =
        cauchyIntegral T f F hF a b + cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f)
        (Fα : T.carrier → ℝ)
        (hFα : IsPreAntiderivative T Fα (fun t : T.carrier => α * f t)),
      cauchyIntegral T (fun t : T.carrier => α * f t) Fα hFα a b =
        α * cauchyIntegral T f F hF a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b = - cauchyIntegral T f F hF b a) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a b =
        cauchyIntegral T f F hF a c + cauchyIntegral T f F hF c b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g t)),
      cauchyIntegral T
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g t) K hK a b) ∧
    (∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t))),
      cauchyIntegral T
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t) H hH a b =
        f b * g b - f a * g a -
          cauchyIntegral T
            (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t)) K hK a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      cauchyIntegral T f F hF a a = 0) ∧
    (∀ (F G : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → |f t| ≤ g t) →
        |cauchyIntegral T f F hF a b| ≤ cauchyIntegral T g G hG a b) ∧
    (∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
      (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → 0 ≤ f t) →
        0 ≤ cauchyIntegral T f F hF a b) := by
  -- (i) additivity of the Cauchy integral
  have h_sum :
      ∀ (F G H : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g)
        (hH : IsPreAntiderivative T H (fun t : T.carrier => f t + g t)),
        cauchyIntegral T (fun t : T.carrier => f t + g t) H hH a b =
          cauchyIntegral T f F hF a b + cauchyIntegral T g G hG a b := by
    sorry
  -- (ii) homogeneity of the Cauchy integral
  have h_smul :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f)
        (Fα : T.carrier → ℝ)
        (hFα : IsPreAntiderivative T Fα (fun t : T.carrier => α * f t)),
        cauchyIntegral T (fun t : T.carrier => α * f t) Fα hFα a b =
          α * cauchyIntegral T f F hF a b := by
    sorry
  -- (iii) reversal of the limits of integration
  have h_neg :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        cauchyIntegral T f F hF a b = - cauchyIntegral T f F hF b a := by
    sorry
  -- (iv) additivity with respect to the interval of integration
  have h_add :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        cauchyIntegral T f F hF a b =
          cauchyIntegral T f F hF a c + cauchyIntegral T f F hF c b := by
    sorry
  -- (v) integration by parts, first form
  have h_ibp1 :
      ∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g t)),
        cauchyIntegral T
            (fun t : T.carrier => f (T.sigma t) * deltaDerivativeTotal T g t) H hH a b =
          f b * g b - f a * g a -
            cauchyIntegral T
              (fun t : T.carrier => deltaDerivativeTotal T f t * g t) K hK a b := by
    sorry
  -- (vi) integration by parts, second form
  have h_ibp2 :
      ∀ (H : T.carrier → ℝ)
        (hH : IsPreAntiderivative T H
          (fun t : T.carrier => f t * deltaDerivativeTotal T g t))
        (K : T.carrier → ℝ)
        (hK : IsPreAntiderivative T K
          (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t))),
        cauchyIntegral T
            (fun t : T.carrier => f t * deltaDerivativeTotal T g t) H hH a b =
          f b * g b - f a * g a -
            cauchyIntegral T
              (fun t : T.carrier => deltaDerivativeTotal T f t * g (T.sigma t)) K hK a b := by
    sorry
  -- (vii) the integral over a single point vanishes
  have h_self :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        cauchyIntegral T f F hF a a = 0 := by
    sorry
  -- (viii) the integral is monotone with respect to the absolute value bound
  have h_abs :
      ∀ (F G : T.carrier → ℝ)
        (hF : IsPreAntiderivative T F f)
        (hG : IsPreAntiderivative T G g),
        (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → |f t| ≤ g t) →
          |cauchyIntegral T f F hF a b| ≤ cauchyIntegral T g G hG a b := by
    sorry
  -- (ix) a nonnegative integrand has nonnegative integral
  have h_nonneg :
      ∀ (F : T.carrier → ℝ) (hF : IsPreAntiderivative T F f),
        (∀ t : T.carrier, (a : ℝ) ≤ (t : ℝ) → (t : ℝ) < (b : ℝ) → 0 ≤ f t) →
          0 ≤ cauchyIntegral T f F hF a b := by
    sorry
  exact ⟨h_sum, h_smul, h_neg, h_add, h_ibp1, h_ibp2, h_self, h_abs, h_nonneg⟩

#print axioms cauchy_integral_properties
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
