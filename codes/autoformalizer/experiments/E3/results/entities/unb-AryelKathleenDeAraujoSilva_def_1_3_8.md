# unb-AryelKathleenDeAraujoSilva_def_1_3_8

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 4 |
| PDF page / label / title | 33 / 1.3.8 / See [2, Definition 1.71] |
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
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.3333333333333333 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Assume $f: \mathbb{T} \rightarrow \mathbb{R}$ is a regulated function. Any function $F$ defined as in Theorem 1.3.5 is called a pre-antiderivative of $f$. We define the indefinite integral of a regulated function $f$ by

$$
\int f(t) \Delta t=F(t)+C,
$$

where $C$ is an arbitrary constant and $F$ is a pre-antiderivative of $f$. We define the Cauchy $\Delta$-integral by

$$
\int_{r}^{s} f(t) \Delta t=F(s)-F(r)
$$

for all $r, s \in \mathbb{T}$. A function $F$ is called an antiderivative of $f: \mathbb{T} \rightarrow \mathbb{R}$ provided

$$
F^{\Delta}(t)=f(t)
$$

holds for all $t \in \mathbb{T}^{\kappa}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
$\mathbb{T}^{\kappa}$ is $\mathbb{T}$ with a left-scattered maximum removed if it exists, and $\mathbb{T}$ otherwise.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_thm_1_3_5](unb-AryelKathleenDeAraujoSilva_thm_1_3_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_1](unb-AryelKathleenDeAraujoSilva_def_1_3_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_thm_1_3_5](unb-AryelKathleenDeAraujoSilva_thm_1_3_5.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_1](unb-AryelKathleenDeAraujoSilva_def_1_3_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_thm_1_3_5](unb-AryelKathleenDeAraujoSilva_thm_1_3_5.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not currently develop time-scale calculus (regulated functions, Δ-derivatives, or Cauchy Δ-integrals on arbitrary T ⊆ ℝ), so this definition requires theory absent from Mathlib.

LeanSearch top hits: `Continuous.deriv_integral`, `has_antideriv_at_fourier_neg`, `Function.Periodic.intervalIntegral_add_eq_add`, `AntitoneOn.integral_le_sum`, `intervalIntegral.integral_deriv_of_contDiffOn_uIcc`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00501 |

### Final Lean code

```lean
namespace TimeScale

/-- A pre-antiderivative of a regulated function `f`: a function `F` for which
there is a region of differentiation `D` such that `F` is predifferentiable
with region `D` and `F^Δ(t) = f(t)` for all `t ∈ D`. -/
def IsPreAntiderivative (T : TimeScale) (F f : T.carrier → ℝ) : Prop :=
  ∃ D : Set T.carrier,
    ∃ hF : IsPredifferentiableWithRegionOfDifferentiation T F D,
      ∀ (t : T.carrier) (ht : t ∈ D),
        deltaDerivative T F t (hF.2.2.2.2 t ht) = f t

/-- The indefinite delta integral of `f`: the family of all functions of the
form `F + C`, where `F` is a pre-antiderivative of `f` and `C` is an arbitrary
real constant. -/
def indefiniteIntegral (T : TimeScale) (f : T.carrier → ℝ) :
    Set (T.carrier → ℝ) :=
  {G | ∃ (F : T.carrier → ℝ) (C : ℝ),
    IsPreAntiderivative T F f ∧ ∀ t : T.carrier, G t = F t + C}

/-- The Cauchy delta integral `∫_r^s f(t) Δt = F(s) - F(r)`, where `F` is a
pre-antiderivative of `f`. -/
noncomputable def cauchyIntegral (T : TimeScale) (f : T.carrier → ℝ)
    (F : T.carrier → ℝ) (_hF : IsPreAntiderivative T F f)
    (r s : T.carrier) : ℝ :=
  F s - F r

/-- An antiderivative of `f`: a function `F` which is delta differentiable on
`T^κ` and whose delta derivative equals `f` at every point of `T^κ`. -/
def IsAntiderivative (T : TimeScale) (F f : T.carrier → ℝ) : Prop :=
  ∃ hF : IsDeltaDifferentiableOnKappa T F,
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      deltaDerivative T F t (hF t ht) = f t

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: missing hypothesis

Lean back-translated to English by Haiku:

```markdown
# Translation

Throughout, $\mathbb{T}$ is a time scale (a nonempty closed subset of $\mathbb{R}$), $\mathbb{T}^\kappa$ denotes its κ-modification (the Lean `kappa T`), and $F^\Delta(t)$ denotes the delta derivative of $F$ at $t$. The Lean names `IsPredifferentiableWithRegionOfDifferentiation` and `IsDeltaDifferentiableOnKappa` refer to the library's own definitions, which I have rendered as "predifferentiable with region $D$" and "delta differentiable on $\mathbb{T}^\kappa$."

**Definition (pre-antiderivative).** For functions $F, f : \mathbb{T} \to \mathbb{R}$, we say $F$ is a *pre-antiderivative* of $f$, written $\texttt{IsPreAntiderivative}(\mathbb{T}, F, f)$, if there exists a set $D \subseteq \mathbb{T}$ such that:

1. $F$ is predifferentiable with region of differentiation $D$ (this is the witness $hF$), and
2. for every $t \in D$, the delta derivative of $F$ at $t$ (computed using the differentiability of $F$ at $t$ supplied by $hF$) equals $f(t)$, i.e. $F^\Delta(t) = f(t)$.

**Definition (indefinite delta integral).** For $f : \mathbb{T} \to \mathbb{R}$, the indefinite integral of $f$ is the set
$$\{\, G : \mathbb{T} \to \mathbb{R} \;\mid\; \exists\, F : \mathbb{T}\to\mathbb{R},\ \exists\, C \in \mathbb{R},\ \ F \text{ is a pre-antiderivative of } f \text{ and } G(t) = F(t) + C \text{ for all } t \in \mathbb{T} \,\}.$$
That is, it is the family of all functions $F + C$, where $F$ is a pre-antiderivative of $f$ and $C$ is an arbitrary real constant.

**Definition (Cauchy delta integral).** Let $F : \mathbb{T} \to \mathbb{R}$ with a proof $hF$ that $F$ is a pre-antiderivative of $f$. For $r, s \in \mathbb{T}$, the Cauchy integral is
$$\int_r^s f(t)\,\Delta t := F(s) - F(r).$$
The proof $hF$ is used only as a hypothesis in the definition and does not enter the formula itself.

**Definition (antiderivative).** $F$ is an *antiderivative* of $f$, written $\texttt{IsAntiderivative}(\mathbb{T}, F, f)$, if there exists a proof that $F$ is delta differentiable on $\mathbb{T}^\kappa$ such that, for every $t \in \mathbb{T}^\kappa$, the delta derivative satisfies $F^\Delta(t) = f(t)$.

Equivalently, $F$ is delta differentiable at every point of $\mathbb{T}^\kappa$ and $F^\Delta(t) = f(t)$ for all $t \in \mathbb{T}^\kappa$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

The main mismatch is in the definition of pre-antiderivative. In Statement A, a pre-antiderivative comes from Theorem 1.3.5, which gives a function F with F^Δ = f on all of 𝕋^κ (and F is continuous). In Statement B, the witness set D ⊆ 𝕋 is arbitrary: it need not equal 𝕋^κ, and it may be empty. So B's class of pre-antiderivatives is strictly larger, and the indefinite integral and Cauchy integral built on it do not match A's objects. B also drops the standing assumption that f is regulated, which A uses to ensure a pre-antiderivative exists.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- A pre-antiderivative of a regulated function `f`: a function `F` for which
there is a region of differentiation `D` such that `F` is predifferentiable
with region `D` and `F^Δ(t) = f(t)` for all `t ∈ D`. -/
def IsPreAntiderivative (T : TimeScale) (F f : T.carrier → ℝ) : Prop :=
  ∃ D : Set T.carrier,
    ∃ hF : IsPredifferentiableWithRegionOfDifferentiation T F D,
      ∀ (t : T.carrier) (ht : t ∈ D),
        deltaDerivative T F t (hF.2.2.2.2 t ht) = f t

/-- The indefinite delta integral of `f`: the family of all functions of the
form `F + C`, where `F` is a pre-antiderivative of `f` and `C` is an arbitrary
real constant. -/
def indefiniteIntegral (T : TimeScale) (f : T.carrier → ℝ) :
    Set (T.carrier → ℝ) :=
  {G | ∃ (F : T.carrier → ℝ) (C : ℝ),
    IsPreAntiderivative T F f ∧ ∀ t : T.carrier, G t = F t + C}

/-- The Cauchy delta integral `∫_r^s f(t) Δt = F(s) - F(r)`, where `F` is a
pre-antiderivative of `f`. -/
noncomputable def cauchyIntegral (T : TimeScale) (f : T.carrier → ℝ)
    (F : T.carrier → ℝ) (_hF : IsPreAntiderivative T F f)
    (r s : T.carrier) : ℝ :=
  F s - F r

/-- An antiderivative of `f`: a function `F` which is delta differentiable on
`T^κ` and whose delta derivative equals `f` at every point of `T^κ`. -/
def IsAntiderivative (T : TimeScale) (F f : T.carrier → ℝ) : Prop :=
  ∃ hF : IsDeltaDifferentiableOnKappa T F,
    ∀ (t : T.carrier) (ht : t ∈ kappa T),
      deltaDerivative T F t (hF t ht) = f t

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -352, col 8:
declaration uses `sorry`

warning at line -267, col 8:
declaration uses `sorry`

warning at line -244, col 8:
declaration uses `sorry`

warning at line -221, col 8:
declaration uses `sorry`

warning at line -92, col 8:
declaration uses `sorry`

warning at line -53, col 8:
declaration uses `sorry`

warning at line -37, col 8:
declaration uses `sorry`

warning at line -9, col 8:
declaration uses `sorry`
```

</details>
