# unb-AryelKathleenDeAraujoSilva_def_1_2_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 1 |
| PDF page / label / title | 18 / 1.2.1 / See [2, Definition 1.10] |
| section | 1.2 Delta-derivatives |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ? |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✔ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | buildable |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Assume $f: \mathbb{T} \rightarrow \mathbb{R}$ is a function and let $t \in \mathbb{T}^{\kappa}$, define $f^{\Delta}(t)$ to be the number with the property that given any $\epsilon>0$, there is a neighborhood $U$ of $t$ (i.e. $U=(t-\delta, t+\delta) \cap \mathbb{T}$ for some $\delta>0)$ such that

$$
\left|[f(\sigma(t))-f(s)]-f^{\Delta}(t)[\sigma(t)-s]\right| \leq \epsilon|\sigma(t)-s| \text { for all } s \in U \text {. }
$$

We call $f^{\Delta}(t)$ the delta (or Hilger) derivative of $f$ at $t$.
We say that $f$ is delta (or Hilger) differentiable on $\mathbb{T}^{\kappa}$ provided $f^{\Delta}(t)$ exists for all $t \in \mathbb{T}^{\kappa}$, and the function $f^{\Delta}: \mathbb{T}^{\kappa} \rightarrow \mathbb{R}$ is called the (delta) derivative of $f$ on $\mathbb{T}^{\kappa}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, i.e. a closed and nonempty subset of the real numbers.
$\mathbb{T}^{\kappa}$ is $\mathbb{T}$ with its left-scattered maximum removed, or $\mathbb{T}$ if no such maximum exists.
$\sigma$ denotes the forward jump operator.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**buildable**: Mathlib lacks time-scale calculus, but the definition can be formalized directly using sets, filters/nhdsWithin, and real absolute-value inequalities.

LeanSearch top hits: `DifferentiableOn.of_dslope`, `HasDerivWithinAt`, `derivWithin`, `hasDerivWithinAt_iff_isLittleO`, `HasFDerivWithinAt`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00801 |

### Final Lean code

```lean
namespace TimeScale

/-- A point `t` of a time scale is a left-scattered maximum if it is the maximum
of the time scale and its backward jump is strictly smaller than `t`. -/
def IsLeftScatteredMax (T : TimeScale) (t : T.carrier) : Prop :=
  (∀ s : T.carrier, (s : ℝ) ≤ (t : ℝ)) ∧ (T.rho t : ℝ) < (t : ℝ)

/-- The set `T^κ`: the time scale with its left-scattered maximum removed, if it
exists, and the whole time scale otherwise. -/
def kappa (T : TimeScale) : Set T.carrier :=
  {t | ¬ IsLeftScatteredMax T t}

/-- `f` has delta derivative `L` at `t ∈ T^κ`. -/
def IsDeltaDifferentiableAt (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) : Prop :=
  t ∈ kappa T ∧
    ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
      ∀ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ →
        |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
          ε * |(T.sigma t : ℝ) - (s : ℝ)|

/-- `f` is delta differentiable at `t` if some delta derivative exists. -/
def IsDeltaDifferentiableAtSome (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) : Prop :=
  ∃ L : ℝ, IsDeltaDifferentiableAt T f t L

/-- The delta derivative of `f` at `t`, when it exists. -/
noncomputable def deltaDerivative (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (h : IsDeltaDifferentiableAtSome T f t) : ℝ :=
  Classical.choose h

lemma deltaDerivative_spec (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (h : IsDeltaDifferentiableAtSome T f t) :
    IsDeltaDifferentiableAt T f t (deltaDerivative T f t h) := by
  simpa [deltaDerivative] using Classical.choose_spec h

/-- `f` is delta differentiable on `T^κ`. -/
def IsDeltaDifferentiableOnKappa (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  ∀ t : T.carrier, t ∈ kappa T → IsDeltaDifferentiableAtSome T f t

/-- The delta derivative function on `T^κ`. -/
noncomputable def deltaDerivativeOnKappa (T : TimeScale) (f : T.carrier → ℝ)
    (h : IsDeltaDifferentiableOnKappa T f) : kappa T → ℝ :=
  fun t => deltaDerivative T f t.1 (h t.1 t.2)

lemma deltaDerivativeOnKappa_spec (T : TimeScale) (f : T.carrier → ℝ)
    (h : IsDeltaDifferentiableOnKappa T f) (t : kappa T) :
    IsDeltaDifferentiableAt T f t.1 (deltaDerivativeOnKappa T f h t) := by
  simpa [deltaDerivativeOnKappa] using
    deltaDerivative_spec T f t.1 (h t.1 t.2)

end TimeScale
```

### Judges

- CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Translation

Throughout, $\mathbb{T}$ denotes the time scale `T` (a closed subset of $\mathbb{R}$, with `T.carrier` its underlying set), $\sigma$ denotes the forward jump operator `T.sigma` and $\rho$ the backward jump operator `T.rho`. Each $t \in \mathbb{T}$ is regarded as a real number when compared with real quantities.

**Definition (left-scattered maximum).** A point $t \in \mathbb{T}$ is a *left-scattered maximum* if
1. $t$ is the maximum of $\mathbb{T}$, i.e. $s \le t$ for all $s \in \mathbb{T}$, and
2. $\rho(t) < t$.

Write $\mathrm{IsLeftScatteredMax}(\mathbb{T}, t)$ for this property.

**Definition ($\mathbb{T}^\kappa$).** $\mathbb{T}^\kappa = \{\, t \in \mathbb{T} : t \text{ is not a left-scattered maximum} \,\}$. That is, $\mathbb{T}^\kappa$ is $\mathbb{T}$ with its left-scattered maximum removed if one exists, and equals $\mathbb{T}$ otherwise.

**Definition (delta derivative at a point).** For $f : \mathbb{T} \to \mathbb{R}$, $t \in \mathbb{T}$ and $L \in \mathbb{R}$, the statement $\mathrm{IsDeltaDifferentiableAt}(\mathbb{T}, f, t, L)$ means
$$t \in \mathbb{T}^\kappa \quad\text{and}\quad \forall \varepsilon > 0,\ \exists \delta > 0,\ \forall s \in \mathbb{T}:\ |s - t| < \delta \implies \big| (f(\sigma(t)) - f(s)) - L\,(\sigma(t) - s) \big| \le \varepsilon\, |\sigma(t) - s|.$$
In this case $L$ is called the delta derivative of $f$ at $t$.

**Definition (delta differentiable at $t$).** $\mathrm{IsDeltaDifferentiableAtSome}(\mathbb{T}, f, t)$ means there exists $L \in \mathbb{R}$ with $\mathrm{IsDeltaDifferentiableAt}(\mathbb{T}, f, t, L)$.

**Definition (delta derivative value).** Given a proof $h$ that $f$ is delta differentiable at $t$ in the above sense, $\mathrm{deltaDerivative}(\mathbb{T}, f, t, h)$ is a chosen real number $L$ (obtained via `Classical.choose`) for which $\mathrm{IsDeltaDifferentiableAt}(\mathbb{T}, f, t, L)$ holds.

**Lemma (`deltaDerivative_spec`).** If $h$ is a proof that $f$ is delta differentiable at $t$, then $\mathrm{IsDeltaDifferentiableAt}(\mathbb{T}, f, t, \mathrm{deltaDerivative}(\mathbb{T}, f, t, h))$ holds. In other words, the chosen value is indeed a delta derivative at $t$.

**Definition (delta differentiable on $\mathbb{T}^\kappa$).** $\mathrm{IsDeltaDifferentiableOnKappa}(\mathbb{T}, f)$ means that for every $t \in \mathbb{T}$ with $t \in \mathbb{T}^\kappa$, $f$ is delta differentiable at $t$ (in the sense of $\mathrm{IsDeltaDifferentiableAtSome}$).

**Definition (delta derivative function on $\mathbb{T}^\kappa$).** Given a proof $h$ that $f$ is delta differentiable on $\mathbb{T}^\kappa$, $\mathrm{deltaDerivativeOnKappa}(\mathbb{T}, f, h)$ is the function $\mathbb{T}^\kappa \to \mathbb{R}$ sending each $t \in \mathbb{T}^\kappa$ to $\mathrm{deltaDerivative}(\mathbb{T}, f, t, h(t))$.

**Lemma (`deltaDerivativeOnKappa_spec`).** If $h$ is a proof that $f$ is delta differentiable on $\mathbb{T}^\kappa$, then for every $t \in \mathbb{T}^\kappa$,
$$\mathrm{IsDeltaDifferentiableAt}\big(\mathbb{T}, f, t, \mathrm{deltaDerivativeOnKappa}(\mathbb{T}, f, h)(t)\big)$$
holds. That is, the function $\mathrm{deltaDerivativeOnKappa}$ assigns to each $t \in \mathbb{T}^\kappa$ a genuine delta derivative of $f$ at $t$.

All definitions and lemmas are in the namespace `TimeScale`. No hypotheses beyond those stated in the declarations have been added or removed.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

Statement B matches Statement A mathematically. The neighborhoods $U=(t-\delta,t+\delta)\cap\mathbb{T}$ in A are exactly the sets $\{s\in\mathbb{T}: |s-t|<\delta\}$ in B. The inequality, the quantifiers over $\varepsilon$ and $\delta$, and the requirement $t\in\mathbb{T}^\kappa$ all agree. The "issue" field is set to "other" only because the Lean version is phrased through `Classical.choose`, which is a presentation difference rather than a mathematical one.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- A point `t` of a time scale is a left-scattered maximum if it is the maximum
of the time scale and its backward jump is strictly smaller than `t`. -/
def IsLeftScatteredMax (T : TimeScale) (t : T.carrier) : Prop :=
  (∀ s : T.carrier, (s : ℝ) ≤ (t : ℝ)) ∧ (T.rho t : ℝ) < (t : ℝ)

/-- The set `T^κ`: the time scale with its left-scattered maximum removed, if it
exists, and the whole time scale otherwise. -/
def kappa (T : TimeScale) : Set T.carrier :=
  {t | ¬ IsLeftScatteredMax T t}

/-- `f` has delta derivative `L` at `t ∈ T^κ`. -/
def IsDeltaDifferentiableAt (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (L : ℝ) : Prop :=
  t ∈ kappa T ∧
    ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
      ∀ s : T.carrier, |(s : ℝ) - (t : ℝ)| < δ →
        |(f (T.sigma t) - f s) - L * ((T.sigma t : ℝ) - (s : ℝ))| ≤
          ε * |(T.sigma t : ℝ) - (s : ℝ)|

/-- `f` is delta differentiable at `t` if some delta derivative exists. -/
def IsDeltaDifferentiableAtSome (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) : Prop :=
  ∃ L : ℝ, IsDeltaDifferentiableAt T f t L

/-- The delta derivative of `f` at `t`, when it exists. -/
noncomputable def deltaDerivative (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (h : IsDeltaDifferentiableAtSome T f t) : ℝ :=
  Classical.choose h

lemma deltaDerivative_spec (T : TimeScale) (f : T.carrier → ℝ)
    (t : T.carrier) (h : IsDeltaDifferentiableAtSome T f t) :
    IsDeltaDifferentiableAt T f t (deltaDerivative T f t h) := by
  simpa [deltaDerivative] using Classical.choose_spec h

/-- `f` is delta differentiable on `T^κ`. -/
def IsDeltaDifferentiableOnKappa (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  ∀ t : T.carrier, t ∈ kappa T → IsDeltaDifferentiableAtSome T f t

/-- The delta derivative function on `T^κ`. -/
noncomputable def deltaDerivativeOnKappa (T : TimeScale) (f : T.carrier → ℝ)
    (h : IsDeltaDifferentiableOnKappa T f) : kappa T → ℝ :=
  fun t => deltaDerivative T f t.1 (h t.1 t.2)

lemma deltaDerivativeOnKappa_spec (T : TimeScale) (f : T.carrier → ℝ)
    (h : IsDeltaDifferentiableOnKappa T f) (t : kappa T) :
    IsDeltaDifferentiableAt T f t.1 (deltaDerivativeOnKappa T f h t) := by
  simpa [deltaDerivativeOnKappa] using
    deltaDerivative_spec T f t.1 (h t.1 t.2)

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -15, col 8:
declaration uses `sorry`
```

</details>
