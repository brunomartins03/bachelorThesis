# unb-AryelKathleenDeAraujoSilva_thm_2_3_5

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_2_3_5.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 6 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
Assume $p, q \in \mathcal{P}$ and $\alpha, \beta \in \mathbb{R}$. Then

$$
\alpha p+\beta q \in \mathcal{P} \text { and } \mu p q \in \mathcal{P} .
$$

Moreover, if $\alpha+\mu(t) q(t) \neq 0$ for all $t \in \mathbb{T}$, then

$$
\frac{p}{\alpha+\mu p} \in \mathcal{P} .
$$
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (none) | **✘** | $0.00597 |
| [no_context](#no_context) | ✔ (✔) | 1 | ✘ | ✘ (missing hypothesis) | **✘** | $0.01245 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✘ (wrong object) | **✘** | $0.00701 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 5.6]): if `p, q` are `ω`-periodic and `α, β ∈ ℝ`,
then `α p + β q` and `μ p q` are `ω`-periodic. Moreover, if
`α + μ(t) q(t) ≠ 0` for all `t`, then `p / (α + μ p)` is `ω`-periodic. -/
theorem omegaPeriodicFunctions_linear_combination_product_and_division
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈
        omegaPeriodicFunctions T ω ∧
      (fun t : T.carrier => T.mu t * p t * q t) ∈
        omegaPeriodicFunctions T ω ∧
      ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
        (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
          omegaPeriodicFunctions T ω) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✘</summary>

```lean
universe u

structure IsolatedTimeScale where
  T : Type u
  sigma : T → T
  toReal : T → ℝ
  mu : T → ℝ
  mu_eq : ∀ t, mu t = toReal (sigma t) - toReal t
  nu : T → T
  nuDelta : T → ℝ

namespace IsolatedTimeScale

def PeriodicSet (𝕋 : IsolatedTimeScale) : Set (𝕋.T → ℝ) :=
  {p | ∀ t, 𝕋.nuDelta t * p (𝕋.nu t) = p t}

theorem periodic_linear_combination_and_mu_mul
    (𝕋 : IsolatedTimeScale) (p q : 𝕋.T → ℝ)
    (hp : p ∈ PeriodicSet 𝕋) (hq : q ∈ PeriodicSet 𝕋)
    (α β : ℝ) :
    (fun t => α * p t + β * q t) ∈ PeriodicSet 𝕋 ∧
    (fun t => 𝕋.mu t * p t * q t) ∈ PeriodicSet 𝕋 ∧
    ((∀ t, α + 𝕋.mu t * q t ≠ 0) →
      (fun t => p t / (α + 𝕋.mu t * p t)) ∈ PeriodicSet 𝕋) := by
  sorry

end IsolatedTimeScale
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✘</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 5.6]): if `p` and `q` are `ω`-periodic and
`α, β ∈ ℝ`, then `α p + β q` and `μ p q` are `ω`-periodic. Moreover, if
`α + μ(t) q(t) ≠ 0` for all `t`, then `p / (α + μ p)` is `ω`-periodic. -/
theorem omegaPeriodicFunctions_add_smul_mu_mul_and_div
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈ omegaPeriodicFunctions T ω ∧
    (fun t : T.carrier => T.mu t * p t * q t) ∈ omegaPeriodicFunctions T ω ∧
    ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
      (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
        omegaPeriodicFunctions T ω) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 5.6]): if `p, q` are `ω`-periodic and `α, β ∈ ℝ`,
then `α p + β q` and `μ p q` are `ω`-periodic. Moreover, if
`α + μ(t) q(t) ≠ 0` for all `t`, then `p / (α + μ p)` is `ω`-periodic. -/
theorem omegaPeriodicFunctions_linear_combination_product_and_division
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈
        omegaPeriodicFunctions T ω ∧
      (fun t : T.carrier => T.mu t * p t * q t) ∈
        omegaPeriodicFunctions T ω ∧
      ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
        (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
          omegaPeriodicFunctions T ω) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical reading

Let $\mathbb{T}$ be a time scale (the carrier of `T`), let $\mu:\mathbb{T}\to\mathbb{R}$ be its graininess function (`T.mu`), and let $\omega\in\mathbb{N}$. Write $\mathcal{P}_\omega(\mathbb{T})$ for `omegaPeriodicFunctions T ω`, the set of real-valued functions on $\mathbb{T}$ that are $\omega$-periodic in the sense defined in the library. I have not seen that definition, so I am not stating its exact form.

**Statement.** Let $p, q : \mathbb{T}\to\mathbb{R}$ with $p \in \mathcal{P}_\omega(\mathbb{T})$ and $q \in \mathcal{P}_\omega(\mathbb{T})$, and let $\alpha, \beta \in \mathbb{R}$. Then:

1. The function $t \mapsto \alpha\,p(t) + \beta\,q(t)$ belongs to $\mathcal{P}_\omega(\mathbb{T})$.
2. The function $t \mapsto \mu(t)\,p(t)\,q(t)$ belongs to $\mathcal{P}_\omega(\mathbb{T})$.
3. If $\alpha + \mu(t)\,q(t) \neq 0$ for every $t \in \mathbb{T}$, then the function $t \mapsto \dfrac{p(t)}{\alpha + \mu(t)\,p(t)}$ belongs to $\mathcal{P}_\omega(\mathbb{T})$.

The three conclusions are stated as a conjunction, and the hypothesis in (3) is an implication whose antecedent is the universally quantified condition on $\alpha + \mu q$.

## Remark on part (3)

The hypothesis in (3) constrains the denominator $\alpha + \mu(t)\,q(t)$, but the function being claimed periodic has denominator $\alpha + \mu(t)\,p(t)$. These are different expressions, so the hypothesis does not obviously guarantee that the denominator in the conclusion is nonzero. In Lean, division by zero yields $0$, so the statement is still well-formed, but mathematically the claim may not match the intended result. The docstring uses the same wording, so this may be a typo in the source. It is worth checking against the reference (Bohner–Peterson, Theorem 5.6), where the condition is normally imposed on the denominator actually being divided by.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

The two statements have the same structure: closure under linear combinations, closure under $\mu pq$, and closure under $p/(\alpha+\mu p)$ under a nonvanishing hypothesis. The denominator mismatch the remark flags is also in Statement A, since its hypothesis is on $\alpha+\mu q$ while the conclusion divides by $\alpha+\mu p$. So it does not separate the two. The one real difference is that Statement A leaves $\mathcal{P}$ undefined, while Statement B fixes it as $\omega$-periodic functions. I read $\mathcal{P}$ in A as that same periodic class, following the Bohner–Peterson context, which is an interpretation rather than something A states.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
universe u

structure IsolatedTimeScale where
  T : Type u
  sigma : T → T
  toReal : T → ℝ
  mu : T → ℝ
  mu_eq : ∀ t, mu t = toReal (sigma t) - toReal t
  nu : T → T
  nuDelta : T → ℝ

namespace IsolatedTimeScale

def PeriodicSet (𝕋 : IsolatedTimeScale) : Set (𝕋.T → ℝ) :=
  {p | ∀ t, 𝕋.nuDelta t * p (𝕋.nu t) = p t}

theorem periodic_linear_combination_and_mu_mul
    (𝕋 : IsolatedTimeScale) (p q : 𝕋.T → ℝ)
    (hp : p ∈ PeriodicSet 𝕋) (hq : q ∈ PeriodicSet 𝕋)
    (α β : ℝ) :
    (fun t => α * p t + β * q t) ∈ PeriodicSet 𝕋 ∧
    (fun t => 𝕋.mu t * p t * q t) ∈ PeriodicSet 𝕋 ∧
    ((∀ t, α + 𝕋.mu t * q t ≠ 0) →
      (fun t => p t / (α + 𝕋.mu t * p t)) ∈ PeriodicSet 𝕋) := by
  sorry

end IsolatedTimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: missing hypothesis

Lean back-translated to English by Haiku:

```markdown
## Structure and definitions

An **isolated time scale** $\mathbb{T}$ consists of:

- a type $T$ (in universe $u$) of time points;
- a map $\sigma : T \to T$ (the forward jump);
- a function $\rho_{\mathbb{R}} : T \to \mathbb{R}$, called `toReal`;
- a function $\mu : T \to \mathbb{R}$ satisfying, for all $t \in T$,
$$\mu(t) = \rho_{\mathbb{R}}(\sigma(t)) - \rho_{\mathbb{R}}(t);$$
- a map $\nu : T \to T$;
- a function $\nu_\Delta : T \to \mathbb{R}$ (`nuDelta`).

The **periodic set** of $\mathbb{T}$ is
$$\mathcal{P}(\mathbb{T}) = \{\, p : T \to \mathbb{R} \;\mid\; \forall t \in T,\ \nu_\Delta(t)\, p(\nu(t)) = p(t) \,\}.$$

## Theorem

Let $\mathbb{T}$ be an isolated time scale, let $p, q \in \mathcal{P}(\mathbb{T})$, and let $\alpha, \beta \in \mathbb{R}$. Then:

1. The function $t \mapsto \alpha\, p(t) + \beta\, q(t)$ lies in $\mathcal{P}(\mathbb{T})$.
2. The function $t \mapsto \mu(t)\, p(t)\, q(t)$ lies in $\mathcal{P}(\mathbb{T})$.
3. If $\alpha + \mu(t)\, q(t) \neq 0$ for all $t \in T$, then the function $t \mapsto \dfrac{p(t)}{\alpha + \mu(t)\, p(t)}$ lies in $\mathcal{P}(\mathbb{T})$.

Note that in part 3 the nonvanishing hypothesis is stated for $\alpha + \mu(t)\,q(t)$, while the denominator in the conclusion is $\alpha + \mu(t)\,p(t)$. As written, the hypothesis does not directly guarantee that the denominator is nonzero. I have kept the statement exactly as given.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

The two statements match in their conclusions and in the nonvanishing hypothesis, including the same mismatch between the hypothesis on $\alpha + \mu q$ and the denominator $\alpha + \mu p$. The difference is in the setting. Statement B's structure only fixes $\mu(t) = \rho_{\mathbb{R}}(\sigma(t)) - \rho_{\mathbb{R}}(t)$ and leaves $\nu$ and $\nu_\Delta$ unconstrained. Parts 2 and 3 need relations such as $\nu_\Delta(t)\,\mu(\nu(t)) = \mu(t)$ to hold for the products and quotients to lie in $\mathcal{P}$, and B does not assume them. Statement A presumably relies on such structure, so B as written is strictly more general and the conclusions can fail under B's hypotheses.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 4 |

<details>
<summary>attempt 1</summary>

```lean
universe u

structure IsolatedTimeScale where
  T : Type u
  sigma : T → T
  toReal : T → ℝ
  mu : T → ℝ
  mu_eq : ∀ t, mu t = toReal (sigma t) - toReal t
  nu : T → T
  nuDelta : T → ℝ

namespace IsolatedTimeScale

def PeriodicSet (𝕋 : IsolatedTimeScale) : Set (𝕋.T → ℝ) :=
  {p | ∀ t, 𝕋.nuDelta t * p (𝕋.nu t) = p t}

theorem periodic_linear_combination_and_mu_mul
    (𝕋 : IsolatedTimeScale) (p q : 𝕋.T → ℝ)
    (hp : p ∈ PeriodicSet 𝕋) (hq : q ∈ PeriodicSet 𝕋)
    (α β : ℝ) :
    (fun t => α * p t + β * q t) ∈ PeriodicSet 𝕋 ∧
    (fun t => 𝕋.mu t * p t * q t) ∈ PeriodicSet 𝕋 ∧
    ((∀ t, α + 𝕋.mu t * q t ≠ 0) →
      (fun t => p t / (α + 𝕋.mu t * p t)) ∈ PeriodicSet 𝕋) := by
  sorry

end IsolatedTimeScale
```

Compiler feedback sent back to the model:

```
warning at line 17, col 8:
declaration uses `sorry`
```

- loogle `TimeScale` → (no hits) · error: unknown identifier 'TimeScale'

- leansearch `time scale delta derivative periodic function` → `Function.Periodic`, `Function.Periodic.funext`, `Function.Periodic.nat_mul`, `Function.Periodic.const_mul`, `Function.Periodic.mul_const`, `Function.Periodic.sub_eq`, `Function.Periodic.sub_zsmul_eq`, `Function.Periodic.mul_const'`

- loogle `"delta" derivative` → (no hits) · error: Function expected at
  "delta"
but this term has type
  String

Note: Expected a function because this term is being applied to the argument
  derivative

- leansearch `time scale sigma graininess isolated point` → `PerfectSpace.not_isolated`, `MeasureTheory.IsStoppingTime`, `countable_setOf_isolated_right`, `Ordinal.IsAcc`, `MeasureTheory.IsStoppingTime.measurableSet_eq`, `MeasureTheory.IsStoppingTime.measurable'`, `DiscreteMeasurableSpace`, `countable_setOf_isolated_left_within` (dropped 1)

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 5.6]): if `p` and `q` are `ω`-periodic and
`α, β ∈ ℝ`, then `α p + β q` and `μ p q` are `ω`-periodic. Moreover, if
`α + μ(t) q(t) ≠ 0` for all `t`, then `p / (α + μ p)` is `ω`-periodic. -/
theorem omegaPeriodicFunctions_add_smul_mu_mul_and_div
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈ omegaPeriodicFunctions T ω ∧
    (fun t : T.carrier => T.mu t * p t * q t) ∈ omegaPeriodicFunctions T ω ∧
    ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
      (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
        omegaPeriodicFunctions T ω) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
## Statement

Let $\mathbb{T}$ be a time scale with graininess function $\mu(t) = \sigma(t) - t$, and let $\omega \in \mathbb{N}$. Let $p, q : \mathbb{T} \to \mathbb{R}$ be $\omega$-periodic functions, that is, $p, q \in$ `omegaPeriodicFunctions T ω`. Let $\alpha, \beta \in \mathbb{R}$. Then:

1. The function $t \mapsto \alpha\, p(t) + \beta\, q(t)$ is $\omega$-periodic.
2. The function $t \mapsto \mu(t)\, p(t)\, q(t)$ is $\omega$-periodic.
3. If $\alpha + \mu(t)\, q(t) \neq 0$ for all $t \in \mathbb{T}$, then the function $t \mapsto \dfrac{p(t)}{\alpha + \mu(t)\, p(t)}$ is $\omega$-periodic.

The conclusion is the conjunction of (1), (2), and the implication (3).

## Remarks

- The Lean library defines `omegaPeriodicFunctions T ω`, and I have assumed it means the functions $f : \mathbb{T} \to \mathbb{R}$ with $f(t+\omega) = f(t)$ for all $t \in \mathbb{T}$. Check the definition if you need the exact form.
- In part (3), the hypothesis involves $q$, but the denominator involves $p$: it is $\alpha + \mu(t)\,p(t)$, not $\alpha + \mu(t)\,q(t)$. The docstring has the same mismatch. I have kept the statement as written, since the task was to translate without changing hypotheses. As stated, the nonvanishing hypothesis does not guarantee that the denominator is nonzero. In Lean, division by zero returns $0$, so the expression is still defined.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

Statement A concerns the class $\mathcal{P}$ (the regressive-type functions, where closure under the operations is the claim), while Statement B concerns $\omega$-periodic functions. Statement B's hypotheses (that $p, q$ are $\omega$-periodic) and its conclusions (that the combinations are $\omega$-periodic) therefore differ from A's membership-in-$\mathcal{P}$ hypotheses and conclusions. The nonvanishing hypothesis in (3) is copied literally from A, so it is the same in both, but the objects it applies to are not.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem (See [8, Theorem 5.6]): if `p` and `q` are `ω`-periodic and
`α, β ∈ ℝ`, then `α p + β q` and `μ p q` are `ω`-periodic. Moreover, if
`α + μ(t) q(t) ≠ 0` for all `t`, then `p / (α + μ p)` is `ω`-periodic. -/
theorem omegaPeriodicFunctions_add_smul_mu_mul_and_div
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈ omegaPeriodicFunctions T ω ∧
    (fun t : T.carrier => T.mu t * p t * q t) ∈ omegaPeriodicFunctions T ω ∧
    ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
      (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
        omegaPeriodicFunctions T ω) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1610, col 8:
declaration uses `sorry`

warning at line -1525, col 8:
declaration uses `sorry`

warning at line -1502, col 8:
declaration uses `sorry`

warning at line -1479, col 8:
declaration uses `sorry`

warning at line -1350, col 8:
declaration uses `sorry`

warning at line -1311, col 8:
declaration uses `sorry`

warning at line -1295, col 8:
declaration uses `sorry`

warning at line -1267, col 8:
declaration uses `sorry`

warning at line -1218, col 8:
declaration uses `sorry`

warning at line -1208, col 8:
declaration uses `sorry`

warning at line -1194, col 8:
declaration uses `sorry`

warning at line -1180, col 8:
declaration uses `sorry`

warning at line -1122, col 8:
declaration uses `sorry`

warning at line -1009, col 8:
declaration uses `sorry`

warning at line -992, col 8:
declaration uses `sorry`

warning at line -972, col 8:
declaration uses `sorry`

warning at line -945, col 8:
declaration uses `sorry`

warning at line -922, col 8:
declaration uses `sorry`

warning at line -842, col 8:
declaration uses `sorry`

warning at line -822, col 8:
declaration uses `sorry`

warning at line -778, col 8:
declaration uses `sorry`

warning at line -726, col 8:
declaration uses `sorry`

warning at line -708, col 8:
declaration uses `sorry`

warning at line -664, col 8:
declaration uses `sorry`

warning at line -639, col 8:
declaration uses `sorry`

warning at line -581, col 8:
declaration uses `sorry`

warning at line -569, col 8:
declaration uses `sorry`

warning at line -493, col 8:
declaration uses `sorry`

warning at line -429, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -415, col 8:
declaration uses `sorry`

warning at line -365, col 8:
declaration uses `sorry`

warning at line -323, col 8:
declaration uses `sorry`

warning at line -273, col 8:
declaration uses `sorry`

warning at line -208, col 8:
declaration uses `sorry`

warning at line -192, col 8:
declaration uses `sorry`

warning at line -176, col 8:
declaration uses `sorry`

warning at line -152, col 8:
declaration uses `sorry`

warning at line -132, col 8:
declaration uses `sorry`

warning at line -109, col 8:
declaration uses `sorry`

warning at line -72, col 8:
declaration uses `sorry`

warning at line -60, col 8:
declaration uses `sorry`

warning at line -43, col 8:
declaration uses `sorry`

warning at line -26, col 8:
declaration uses `sorry`

warning at line -7, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Full Success** | **Full Success** |
| outcome as logged | proved | proved |
| status / stop reason | success / success | success / success |
| attempts | skeleton 1, goals 3 (3 solved) | 1 |
| cost | $0.09447 | $0.04524 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✔ |
| uses sorry | ✘ |
| axioms | propext, Classical.choice, Quot.sound |
| errors (distinct) | — |

```lean
lemma omegaPeriodic_linear_identity {m mν p pν q qν α β : ℝ}
    (hp : (mν / m) * pν = p) (hq : (mν / m) * qν = q) :
    (mν / m) * (α * pν + β * qν) = α * p + β * q := by
  calc
    (mν / m) * (α * pν + β * qν)
        = α * ((mν / m) * pν) + β * ((mν / m) * qν) := by ring
    _ = α * p + β * q := by rw [hp, hq]

lemma omegaPeriodic_mu_mul_identity {m mν p pν q qν : ℝ}
    (hp : (mν / m) * pν = p) (hq : (mν / m) * qν = q) :
    (mν / m) * (mν * pν * qν) = m * p * q := by
  by_cases hm : m = 0
  · have hp0 : p = 0 := by simpa [hm] using hp.symm
    have hq0 : q = 0 := by simpa [hm] using hq.symm
    simp [hm, hp0, hq0]
  · by_cases hmν : mν = 0
    · have hp0 : p = 0 := by simpa [hmν] using hp.symm
      have hq0 : q = 0 := by simpa [hmν] using hq.symm
      simp [hmν, hp0, hq0]
    · generalize hAdef : mν / m = A
      have hpA : A * pν = p := by simpa [hAdef] using hp
      have hqA : A * qν = q := by simpa [hAdef] using hq
      have hA : A * m = mν := by
        rw [← hAdef]
        exact div_mul_cancel₀ mν hm
      rw [← hpA, ← hqA, ← hA]
      ring

lemma omegaPeriodic_div_identity {m mν p pν α : ℝ}
    (hp : (mν / m) * pν = p) :
    (mν / m) * (pν / (α + mν * pν)) = p / (α + m * p) := by
  by_cases hm : m = 0
  · have hp0 : p = 0 := by simpa [hm] using hp.symm
    simp [hm, hp0]
  · rw [← hp]
    have hmul : m * ((mν / m) * pν) = mν * pν := by
      calc
        m * ((mν / m) * pν) = (mν / m) * m * pν := by ring
        _ = mν * pν := by rw [div_mul_cancel₀ mν hm]
    rw [hmul, mul_div_assoc]

theorem omegaPeriodicFunctions_linear_combination_product_and_division
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈
        omegaPeriodicFunctions T ω ∧
      (fun t : T.carrier => T.mu t * p t * q t) ∈
        omegaPeriodicFunctions T ω ∧
      ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
        (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
          omegaPeriodicFunctions T ω) := by
  simp only [omegaPeriodicFunctions, Set.mem_setOf_eq] at hp hq ⊢
  refine ⟨?_, ?_, ?_⟩
  · intro t ht
    have hp_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        p (iteratedShift T ω t) = p t := by
      simpa only [iteratedShiftComp_apply] using hp t ht
    have hq_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        q (iteratedShift T ω t) = q t := by
      simpa only [iteratedShiftComp_apply] using hq t ht
    simp only [iteratedShiftComp_apply]
    calc
      (T.mu (iteratedShift T ω t) / T.mu t) *
          (α * p (iteratedShift T ω t) + β * q (iteratedShift T ω t))
          = α * ((T.mu (iteratedShift T ω t) / T.mu t) *
                p (iteratedShift T ω t)) +
              β * ((T.mu (iteratedShift T ω t) / T.mu t) *
                q (iteratedShift T ω t)) := by ring
      _ = α * p t + β * q t := by rw [hp_t, hq_t]
  · intro t ht
    have hp_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        p (iteratedShift T ω t) = p t := by
      simpa only [iteratedShiftComp_apply] using hp t ht
    have hq_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        q (iteratedShift T ω t) = q t := by
      simpa only [iteratedShiftComp_apply] using hq t ht
    simp only [iteratedShiftComp_apply]
    exact omegaPeriodic_mu_mul_identity hp_t hq_t
  · intro _ t ht
    have hp_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        p (iteratedShift T ω t) = p t := by
      simpa only [iteratedShiftComp_apply] using hp t ht
    simp only [iteratedShiftComp_apply]
    exact omegaPeriodic_div_identity (α := α) hp_t
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
lemma omegaPeriodic_linear_identity {m mν p pν q qν α β : ℝ}
    (hp : (mν / m) * pν = p) (hq : (mν / m) * qν = q) :
    (mν / m) * (α * pν + β * qν) = α * p + β * q := by
  calc
    (mν / m) * (α * pν + β * qν)
        = α * ((mν / m) * pν) + β * ((mν / m) * qν) := by ring
    _ = α * p + β * q := by rw [hp, hq]

lemma omegaPeriodic_mu_mul_identity {m mν p pν q qν : ℝ}
    (hp : (mν / m) * pν = p) (hq : (mν / m) * qν = q) :
    (mν / m) * (mν * pν * qν) = m * p * q := by
  by_cases hm : m = 0
  · have hp0 : p = 0 := by simpa [hm] using hp.symm
    have hq0 : q = 0 := by simpa [hm] using hq.symm
    simp [hm, hp0, hq0]
  · by_cases hmν : mν = 0
    · have hp0 : p = 0 := by simpa [hmν] using hp.symm
      have hq0 : q = 0 := by simpa [hmν] using hq.symm
      simp [hmν, hp0, hq0]
    · generalize hAdef : mν / m = A
      have hpA : A * pν = p := by simpa [hAdef] using hp
      have hqA : A * qν = q := by simpa [hAdef] using hq
      have hA : A * m = mν := by
        rw [← hAdef]
        exact div_mul_cancel₀ mν hm
      rw [← hpA, ← hqA, ← hA]
      ring

lemma omegaPeriodic_div_identity {m mν p pν α : ℝ}
    (hp : (mν / m) * pν = p) :
    (mν / m) * (pν / (α + mν * pν)) = p / (α + m * p) := by
  by_cases hm : m = 0
  · have hp0 : p = 0 := by simpa [hm] using hp.symm
    simp [hm, hp0]
  · rw [← hp]
    have hmul : m * ((mν / m) * pν) = mν * pν := by
      calc
        m * ((mν / m) * pν) = (mν / m) * m * pν := by ring
        _ = mν * pν := by rw [div_mul_cancel₀ mν hm]
    rw [hmul, mul_div_assoc]

theorem omegaPeriodicFunctions_linear_combination_product_and_division
    (T : TimeScale) (ω : ℕ) (p q : T.carrier → ℝ) (α β : ℝ)
    (hp : p ∈ omegaPeriodicFunctions T ω)
    (hq : q ∈ omegaPeriodicFunctions T ω) :
    (fun t : T.carrier => α * p t + β * q t) ∈
        omegaPeriodicFunctions T ω ∧
      (fun t : T.carrier => T.mu t * p t * q t) ∈
        omegaPeriodicFunctions T ω ∧
      ((∀ t : T.carrier, α + T.mu t * q t ≠ 0) →
        (fun t : T.carrier => p t / (α + T.mu t * p t)) ∈
          omegaPeriodicFunctions T ω) := by
  simp only [omegaPeriodicFunctions, Set.mem_setOf_eq] at hp hq ⊢
  refine ⟨?_, ?_, ?_⟩
  · intro t ht
    have hp_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        p (iteratedShift T ω t) = p t := by
      simpa only [iteratedShiftComp_apply] using hp t ht
    have hq_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        q (iteratedShift T ω t) = q t := by
      simpa only [iteratedShiftComp_apply] using hq t ht
    simp only [iteratedShiftComp_apply]
    calc
      (T.mu (iteratedShift T ω t) / T.mu t) *
          (α * p (iteratedShift T ω t) + β * q (iteratedShift T ω t))
          = α * ((T.mu (iteratedShift T ω t) / T.mu t) *
                p (iteratedShift T ω t)) +
              β * ((T.mu (iteratedShift T ω t) / T.mu t) *
                q (iteratedShift T ω t)) := by ring
      _ = α * p t + β * q t := by rw [hp_t, hq_t]
  · intro t ht
    have hp_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        p (iteratedShift T ω t) = p t := by
      simpa only [iteratedShiftComp_apply] using hp t ht
    have hq_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        q (iteratedShift T ω t) = q t := by
      simpa only [iteratedShiftComp_apply] using hq t ht
    simp only [iteratedShiftComp_apply]
    exact omegaPeriodic_mu_mul_identity hp_t hq_t
  · intro _ t ht
    have hp_t : (T.mu (iteratedShift T ω t) / T.mu t) *
        p (iteratedShift T ω t) = p t := by
      simpa only [iteratedShiftComp_apply] using hp t ht
    simp only [iteratedShiftComp_apply]
    exact omegaPeriodic_div_identity (α := α) hp_t
```

Compiler feedback sent back to the model:

```
warning at line -1612, col 8:
declaration uses `sorry`

warning at line -1527, col 8:
declaration uses `sorry`

warning at line -1504, col 8:
declaration uses `sorry`

warning at line -1481, col 8:
declaration uses `sorry`

warning at line -1352, col 8:
declaration uses `sorry`

warning at line -1313, col 8:
declaration uses `sorry`

warning at line -1297, col 8:
declaration uses `sorry`

warning at line -1269, col 8:
declaration uses `sorry`

warning at line -1220, col 8:
declaration uses `sorry`

warning at line -1210, col 8:
declaration uses `sorry`

warning at line -1196, col 8:
declaration uses `sorry`

warning at line -1182, col 8:
declaration uses `sorry`

warning at line -1124, col 8:
declaration uses `sorry`

warning at line -1011, col 8:
declaration uses `sorry`

warning at line -994, col 8:
declaration uses `sorry`

warning at line -974, col 8:
declaration uses `sorry`

warning at line -947, col 8:
declaration uses `sorry`

warning at line -924, col 8:
declaration uses `sorry`

warning at line -844, col 8:
declaration uses `sorry`

warning at line -824, col 8:
declaration uses `sorry`

warning at line -780, col 8:
declaration uses `sorry`

warning at line -728, col 8:
declaration uses `sorry`

warning at line -710, col 8:
declaration uses `sorry`

warning at line -666, col 8:
declaration uses `sorry`

warning at line -641, col 8:
declaration uses `sorry`

warning at line -583, col 8:
declaration uses `sorry`

warning at line -571, col 8:
declaration uses `sorry`

warning at line -495, col 8:
declaration uses `sorry`

warning at line -431, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -417, col 8:
declaration uses `sorry`

warning at line -367, col 8:
declaration uses `sorry`

warning at line -325, col 8:
declaration uses `sorry`

warning at line -275, col 8:
declaration uses `sorry`

warning at line -210, col 8:
declaration uses `sorry`

warning at line -194, col 8:
declaration uses `sorry`

warning at line -178, col 8:
declaration uses `sorry`

warning at line -154, col 8:
declaration uses `sorry`

warning at line -134, col 8:
declaration uses `sorry`

warning at line -111, col 8:
declaration uses `sorry`

warning at line -74, col 8:
declaration uses `sorry`

warning at line -62, col 8:
declaration uses `sorry`

warning at line -45, col 8:
declaration uses `sorry`

warning at line -28, col 8:
declaration uses `sorry`

warning at line -9, col 8:
declaration uses `sorry`
```

- loogle `div_mul_cancel₀` → `div_mul_cancel₀`

- loogle `mul_div_assoc` → `mul_div_assoc`

</details>
