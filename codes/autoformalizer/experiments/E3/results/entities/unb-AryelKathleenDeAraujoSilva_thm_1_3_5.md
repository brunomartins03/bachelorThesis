# unb-AryelKathleenDeAraujoSilva_thm_1_3_5

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 3 |
| PDF page / label / title | 31 / 1.3.5 / Mean Value Theorem, see [2, Theorem 1.67] |
| section | 1.3 Integration |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (wrong object) |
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
Let $f$ and $g$ be real-valued functions defined on $\mathbb{T}$, both pre-differentiable with $D$. Then

$$
\left|f^{\Delta}(t)\right| \leq g^{\Delta}(t)
$$

for all $t \in D$ implies

$$
|f(s)-f(r)| \leq g(t)-g(r)
$$

for all $r, s \in \mathbb{T}, r \leq s$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, a closed and nonempty subset of the real numbers.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_4](unb-AryelKathleenDeAraujoSilva_def_1_3_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_3_4](unb-AryelKathleenDeAraujoSilva_def_1_3_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement is about time-scale calculus (pre-differentiable functions and delta derivatives on T), and Mathlib does not contain the time-scale theory needed to state or prove it.

LeanSearch top hits: `image_sub_le_mul_sub_of_deriv_le`, `image_sub_lt_mul_sub_of_deriv_lt`, `intervalIntegral.integral_le_sub_of_hasDeriv_right_of_le`, `image_le_of_deriv_right_le_deriv_boundary`, `mul_sub_le_image_sub_of_le_deriv`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00473 |

### Final Lean code

```lean
namespace TimeScale

/-- Mean Value Theorem for predifferentiable functions on a time scale:
if `f` and `g` are predifferentiable with region of differentiation `D` and
`|f^Δ(t)| ≤ g^Δ(t)` for all `t ∈ D`, then
`|f(s) - f(r)| ≤ g(s) - g(r)` for all `r ≤ s` in the time scale. -/
theorem mean_value_theorem_predifferentiable
    (T : TimeScale) (f g : T.carrier → ℝ) (D : Set T.carrier)
    (hf : IsPredifferentiableWithRegionOfDifferentiation T f D)
    (hg : IsPredifferentiableWithRegionOfDifferentiation T g D)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ D),
      |deltaDerivative T f t (hf.2.2.2.2 t ht)| ≤
        deltaDerivative T g t (hg.2.2.2.2 t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) →
      |f s - f r| ≤ g s - g r := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

**Setting.** Let $\mathbb{T}$ be a time scale, a nonempty closed subset of $\mathbb{R}$. Let $f, g : \mathbb{T} \to \mathbb{R}$ be functions, and let $D \subseteq \mathbb{T}$ be a set.

**Hypotheses.**

1. $f$ is predifferentiable with region of differentiation $D$.
2. $g$ is predifferentiable with region of differentiation $D$.
3. For every $t \in D$, $\;|f^{\Delta}(t)| \le g^{\Delta}(t)$.

**Conclusion.** For all $r, s \in \mathbb{T}$ with $r \le s$,
$$|f(s) - f(r)| \le g(s) - g(r).$$

**Theorem (Mean Value Theorem for predifferentiable functions on a time scale).** Under hypotheses 1–3, the conclusion holds for all $r \le s$ in $\mathbb{T}$.

## Notes on the translation

- The Lean hypotheses `hf` and `hg` each assert predifferentiability with region $D$. The term `hf.2.2.2.2 t ht` is a proof that the delta derivative of $f$ exists at $t \in D$. So `deltaDerivative T f t _` denotes $f^{\Delta}(t)$, and the same holds for $g$.
- I did not have the source definitions of `IsPredifferentiableWithRegionOfDifferentiation` or `deltaDerivative`. I have assumed the standard meaning from Bohner–Peterson: $f^{\Delta}(t)$ is the delta (Hilbert-quotient) derivative, and predifferentiability with region $D$ means these derivatives exist at the points of $D$ in the prescribed sense. If the library's definition differs, the wording above should be adjusted accordingly.
- Hypotheses are kept exactly as given, with no added or removed assumptions. The conclusion is stated for all $r \le s$, with the order on $\mathbb{T}$ inherited from $\mathbb{R}$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

The hypotheses and quantifiers match. Statement A's conclusion, as written, is $|f(s)-f(r)| \le g(t)-g(r)$, which uses $g(t)$. Here $t$ is not bound by the quantifier "for all $r,s$", so this is most likely a typo for $g(s)$. Statement B concludes $g(s)-g(r)$. If the $g(t)$ in A is read as the typo $g(s)$, the two statements are equivalent.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Mean Value Theorem for predifferentiable functions on a time scale:
if `f` and `g` are predifferentiable with region of differentiation `D` and
`|f^Δ(t)| ≤ g^Δ(t)` for all `t ∈ D`, then
`|f(s) - f(r)| ≤ g(s) - g(r)` for all `r ≤ s` in the time scale. -/
theorem mean_value_theorem_predifferentiable
    (T : TimeScale) (f g : T.carrier → ℝ) (D : Set T.carrier)
    (hf : IsPredifferentiableWithRegionOfDifferentiation T f D)
    (hg : IsPredifferentiableWithRegionOfDifferentiation T g D)
    (hderiv : ∀ (t : T.carrier) (ht : t ∈ D),
      |deltaDerivative T f t (hf.2.2.2.2 t ht)| ≤
        deltaDerivative T g t (hg.2.2.2.2 t ht)) :
    ∀ (r s : T.carrier), (r : ℝ) ≤ (s : ℝ) →
      |f s - f r| ≤ g s - g r := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -291, col 8:
declaration uses `sorry`

warning at line -206, col 8:
declaration uses `sorry`

warning at line -183, col 8:
declaration uses `sorry`

warning at line -160, col 8:
declaration uses `sorry`

warning at line -31, col 8:
declaration uses `sorry`

warning at line 7, col 8:
declaration uses `sorry`
```

</details>
