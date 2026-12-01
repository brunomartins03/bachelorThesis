# unb-AryelKathleenDeAraujoSilva_thm_1_4_8

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 2 |
| PDF page / label / title | 45 / 1.4.8 / Derivative of the Inverse, see [2, Theorem 1.97] |
| section | 1.4 Chain Rules |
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
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Assume $\nu: \mathbb{T} \rightarrow \mathbb{R}$ is strictly increasing and $\tilde{\mathbb{T}}:=\nu(\mathbb{T})$ is a time scale. Then

$$
\frac{1}{\nu^{\Delta}}=\left(\nu^{-1}\right)^{\tilde{\Delta}} \circ \nu
$$

at points where $\nu^{\Delta}$ is different from zero.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ is a time scale.
$\nu:\mathbb{T}\to\mathbb{R}$ is strictly increasing with $\tilde{\mathbb{T}}=\nu(\mathbb{T})$ also a time scale, and $\tilde{\Delta}$ denotes the delta derivative on $\tilde{\mathbb{T}}$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib lacks time-scale calculus definitions such as the delta derivative and time scales, so the stated result is not currently formalized and would require substantial missing theory.

LeanSearch top hits: `OpenPartialHomeomorph.hasStrictDerivAt_symm`, `HasStrictDerivAt.to_localInverse`, `DifferentiableOn.fun_inv`, `derivWithin_inv'`, `OpenPartialHomeomorph.hasDerivAt_symm`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01661 |

### Final Lean code

```lean
namespace TimeScale

/-- Derivative of the inverse for a strictly increasing time-scale map `ν`:
if `ν` is delta differentiable at `t` with nonzero derivative `Lν`, then the
inverse map `ν⁻¹ : ν(T) → T` is delta differentiable at `ν t` with derivative
`(Lν)⁻¹`. -/
theorem delta_derivative_inverse
    (T Ttilde : TimeScale) (ν : T.carrier → ℝ)
    (νinv : Ttilde.carrier → T.carrier)
    (hν_mono : StrictMono ν)
    (hν_range : Ttilde.carrier = Set.range ν)
    (hνinv : ∀ y : Ttilde.carrier, ν (νinv y) = (y : ℝ))
    (t : T.carrier) (ht : t ∈ kappa T) (Lν : ℝ)
    (hν_diff : IsDeltaDifferentiableAt T (fun s : T.carrier => ν s) t Lν)
    (hLν : Lν ≠ 0) :
    IsDeltaDifferentiableAt Ttilde
      (fun y : Ttilde.carrier => (νinv y : ℝ))
      ⟨ν t, by rw [hν_range]; exact ⟨t, rfl⟩⟩ (Lν)⁻¹ := by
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

**Setting.** $\mathbb{T}$ and $\tilde{\mathbb{T}}$ are time scales, i.e. nonempty closed subsets of $\mathbb{R}$. For a time scale $\mathbb{T}$, $\mathbb{T}^\kappa$ denotes $\mathbb{T}$ with its maximum removed if $\mathbb{T}$ has one, and $\mathbb{T}$ itself otherwise.

**Hypotheses.**

1. $\nu : \mathbb{T} \to \mathbb{R}$ is strictly increasing.
2. $\tilde{\mathbb{T}} = \nu(\mathbb{T})$, the image (range) of $\nu$.
3. $\nu^{-1} : \tilde{\mathbb{T}} \to \mathbb{T}$ is a map satisfying $\nu(\nu^{-1}(y)) = y$ for every $y \in \tilde{\mathbb{T}}$. Since $\nu$ is strictly increasing, this makes $\nu^{-1}$ the inverse of $\nu : \mathbb{T} \to \tilde{\mathbb{T}}$.
4. $t \in \mathbb{T}^\kappa$.
5. $L_\nu \in \mathbb{R}$ and $\nu$ is delta differentiable at $t$ (relative to $\mathbb{T}$) with delta derivative $L_\nu$.
6. $L_\nu \neq 0$.

**Conclusion.** The point $\nu(t)$ belongs to $\tilde{\mathbb{T}}$, because $\tilde{\mathbb{T}} = \nu(\mathbb{T})$ and $t \in \mathbb{T}$. The inverse map $\nu^{-1}$ is delta differentiable at $\nu(t)$ (relative to $\tilde{\mathbb{T}}$), with delta derivative
$$
(\nu^{-1})^{\Delta}(\nu(t)) = \frac{1}{L_\nu} = (L_\nu)^{-1}.
$$

In the Lean statement, the point $\nu(t)$ is written as the element $\langle \nu t,\ \cdots \rangle$ of $\tilde{\mathbb{T}}$, where the membership proof uses `hν_range`. The statement says that the function $y \mapsto \nu^{-1}(y)$, viewed as a real-valued function on $\tilde{\mathbb{T}}$, is delta differentiable at $\nu(t)$ with derivative $(L_\nu)^{-1}$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements say the same thing: if $\nu$ is strictly increasing with $\tilde{\mathbb{T}} = \nu(\mathbb{T})$, and $\nu$ is delta differentiable at $t$ with $\nu^\Delta(t) = L_\nu \neq 0$, then $\nu^{-1}$ has delta derivative $1/L_\nu$ at $\nu(t)$. Statement B makes explicit what A leaves implicit: the hypotheses $t \in \mathbb{T}^\kappa$ and $L_\nu \neq 0$, and the differentiability of the inverse, which A's identity presupposes.

This is a judgment call. B's conclusion explicitly asserts differentiability of $\nu^{-1}$ at $\nu(t)$, which A's equation does not state outright. I judged that to be the same content, since the identity only has meaning if the inverse is differentiable there.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 1 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Derivative of the inverse for a strictly increasing time-scale map `ν`:
if `ν` is delta differentiable at `t` with nonzero derivative `Lν`, then the
inverse map `ν⁻¹ : ν(T) → T` is delta differentiable at `ν t` with derivative
`(Lν)⁻¹`. -/
theorem delta_derivative_inverse
    (T Ttilde : TimeScale) (ν : T.carrier → ℝ)
    (νinv : Ttilde.carrier → T.carrier)
    (hν_mono : StrictMono ν)
    (hν_range : Ttilde.carrier = Set.range ν)
    (hνinv : ∀ y : Ttilde.carrier, ν (νinv y) = (y : ℝ))
    (t : T.carrier) (ht : t ∈ kappa T) (Lν : ℝ)
    (hν_diff : IsDeltaDifferentiableAt T (fun s : T.carrier => ν s) t Lν)
    (hLν : Lν ≠ 0) :
    IsDeltaDifferentiableAt Ttilde
      (fun y : Ttilde.carrier => (νinv y : ℝ))
      ⟨ν t, by rw [hν_range]; exact ⟨t, rfl⟩⟩ (Lν)⁻¹ := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -657, col 8:
declaration uses `sorry`

warning at line -572, col 8:
declaration uses `sorry`

warning at line -549, col 8:
declaration uses `sorry`

warning at line -526, col 8:
declaration uses `sorry`

warning at line -397, col 8:
declaration uses `sorry`

warning at line -358, col 8:
declaration uses `sorry`

warning at line -342, col 8:
declaration uses `sorry`

warning at line -314, col 8:
declaration uses `sorry`

warning at line -265, col 8:
declaration uses `sorry`

warning at line -255, col 8:
declaration uses `sorry`

warning at line -241, col 8:
declaration uses `sorry`

warning at line -227, col 8:
declaration uses `sorry`

warning at line -169, col 8:
declaration uses `sorry`

warning at line -56, col 8:
declaration uses `sorry`

warning at line -39, col 8:
declaration uses `sorry`

warning at line -19, col 8:
declaration uses `sorry`

warning at line 7, col 8:
declaration uses `sorry`
```

- loogle `Function.invFun` → `Function.invFun`, `Function.invFun_surjective`, `Function.apply_invFun_apply`, `Function.leftInverse_invFun`, `Function.rightInverse_invFun`, `Function.invFun_comp`, `Function.invFun_eq`, `Function.invFun_eq_of_injective_of_rightInverse`

</details>
