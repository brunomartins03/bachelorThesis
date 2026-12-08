# unb-AryelKathleenDeAraujoSilva_lem_2_1_4

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_lem_2_1_4.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | lemma |
| dependency depth | 6 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
For $f: \mathbb{T} \rightarrow \mathbb{R}$, we have

\begin{equation*}
f^{\nu \Delta}=\nu^{\Delta} f^{\Delta \nu} . \tag{2.2}
\end{equation*}
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✘ (other) | **✘** | $0.01688 |
| [no_context](#no_context) | ✔ (✘) | 2 | ? | ✘ (missing hypothesis) | **✘** | $0.01499 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✘ (extra hypothesis) | **✘** | $0.01077 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✘</summary>

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.2]): for the iterated shift `ν = σ^ω`, one has
`(f ∘ ν)^Δ(t) = ν^Δ(t) · f^Δ(ν(t))`, where
`ν^Δ(t) = μ(ν(t)) / μ(t)`. -/
theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ? ✘</summary>

```lean
noncomputable section

namespace IteratedShift

/-- The iterated shift `σ^ω`, i.e. `σ` composed with itself `ω` times. -/
def iteratedShift {α : Type*} (σ : α → α) (ω : ℕ) : α → α :=
  Nat.iterate σ ω

/-- The delta (Hilger) derivative, written explicitly as a difference quotient,
which is valid on an isolated time scale. -/
def deltaDeriv {T : Set ℝ} (σ : T → T) (f : T → ℝ) : T → ℝ :=
  fun t => (f (σ t) - f t) / ((σ t : ℝ) - (t : ℝ))

/-- Lemma (See [8, Lemma 3.2]): for `f : 𝕋 → ℝ`, we have
`f^{νΔ} = ν^Δ · f^{Δν}`, where `ν = σ^ω` is the iterated shift. -/
theorem iteratedShift_delta_rule {T : Set ℝ} (σ : T → T) (ω : ℕ) (f : T → ℝ) :
    deltaDeriv σ (fun t => f (iteratedShift σ ω t)) =
      fun t => deltaDeriv σ (fun s => ((iteratedShift σ ω s : T) : ℝ)) t *
        deltaDeriv σ f (iteratedShift σ ω t) := by
  sorry

end IteratedShift
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✘</summary>

```lean
namespace TimeScale

/-- Chain rule for an iterated shift `ν = σ^ω`: if `f` is delta differentiable
at `ν(t)` with derivative `L`, then `f^ν = f ∘ ν` is delta differentiable at
`t` with derivative `ν^Δ(t) · L`, where `ν^Δ(t) = μ(ν(t)) / μ(t)`. -/
theorem iteratedShiftComp_delta_derivative_chain_rule
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Lemma (See [8, Lemma 3.2]): for the iterated shift `ν = σ^ω`, one has
`(f ∘ ν)^Δ(t) = ν^Δ(t) · f^Δ(ν(t))`, where
`ν^Δ(t) = μ(ν(t)) / μ(t)`. -/
theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $\mathbb{T}$ be a time scale, and let $\omega \in \mathbb{N}$. Let $\nu = \sigma^{\omega}$ denote the $\omega$-fold iterate of the forward jump operator $\sigma$, so $\nu(t) = \sigma^{\omega}(t)$. Let $\mu$ denote the graininess function of $\mathbb{T}$. Let $f : \mathbb{T} \to \mathbb{R}$, let $t \in \kappa(\mathbb{T})$, and let $L \in \mathbb{R}$. Suppose that $f$ is $\Delta$-differentiable at the point $\nu(t)$ with $\Delta$-derivative $L$.

Then the composition $f \circ \nu$ is $\Delta$-differentiable at $t$, and its $\Delta$-derivative there is
$$
(f\circ\nu)^{\Delta}(t) = \frac{\mu(\nu(t))}{\mu(t)}\, L .
$$

**Remarks on the translation.**

- The conclusion is the chain-rule identity $(f\circ\nu)^{\Delta}(t) = \nu^{\Delta}(t)\, f^{\Delta}(\nu(t))$, using $\nu^{\Delta}(t) = \mu(\nu(t))/\mu(t)$, with $f^{\Delta}(\nu(t))$ replaced by $L$.
- The Lean names `kappa`, `iteratedShift`, `iteratedShiftComp`, and `IsDeltaDifferentiableAt` are not defined in the snippet. I have read them as $\kappa(\mathbb{T})$, $\nu=\sigma^\omega$, $f\mapsto f\circ\nu$, and "has $\Delta$-derivative at the point" respectively. If their definitions differ from these standard meanings, the translation should be adjusted accordingly.
- No hypotheses were added or removed. In particular, the hypothesis $t \in \kappa(\mathbb{T})$ is retained as stated.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

Statement B asserts the value $\frac{\mu(\nu(t))}{\mu(t)}L$, which is only meaningful when $\mu(t) \neq 0$. The hypothesis $t \in \kappa(\mathbb{T})$ does not exclude right-dense $t$, where $\mu(t) = 0$. There $\nu(t) = t$ and $\nu^\Delta(t) = 1$, not $\mu(\nu(t))/\mu(t)$. In Lean's convention $x/0 = 0$, so B would claim the derivative is $0$ when it should be $L$. Statement A is a general identity between derivatives and does not contain this division-by-zero problem, so the two are not mathematically equivalent.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
noncomputable section

namespace IteratedShift

/-- The iterated shift `σ^ω`, i.e. `σ` composed with itself `ω` times. -/
def iteratedShift {α : Type*} (σ : α → α) (ω : ℕ) : α → α :=
  Nat.iterate σ ω

/-- The delta (Hilger) derivative, written explicitly as a difference quotient,
which is valid on an isolated time scale. -/
def deltaDeriv {T : Set ℝ} (σ : T → T) (f : T → ℝ) : T → ℝ :=
  fun t => (f (σ t) - f t) / ((σ t : ℝ) - (t : ℝ))

/-- Lemma (See [8, Lemma 3.2]): for `f : 𝕋 → ℝ`, we have
`f^{νΔ} = ν^Δ · f^{Δν}`, where `ν = σ^ω` is the iterated shift. -/
theorem iteratedShift_delta_rule {T : Set ℝ} (σ : T → T) (ω : ℕ) (f : T → ℝ) :
    deltaDeriv σ (fun t => f (iteratedShift σ ω t)) =
      fun t => deltaDeriv σ (fun s => ((iteratedShift σ ω s : T) : ℝ)) t *
        deltaDeriv σ f (iteratedShift σ ω t) := by
  sorry

end IteratedShift
```

CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: missing hypothesis

Lean back-translated to English by Haiku:

```markdown
## Statement

Let $\mathbb{T} \subseteq \mathbb{R}$ be a set, and let $\sigma : \mathbb{T} \to \mathbb{T}$ be a map. For $\omega \in \mathbb{N}$, let $\nu = \sigma^{\omega}$ be the $\omega$-fold composition of $\sigma$ with itself, with $\sigma^0 = \mathrm{id}_{\mathbb{T}}$. Define the difference quotient

$$
(D g)(t) \;=\; \frac{g(\sigma(t)) - g(t)}{\sigma(t) - t}, \qquad t \in \mathbb{T},
$$

for any function $g : \mathbb{T} \to \mathbb{R}$. Here $\sigma(t)$ is regarded as a real number, and division follows Lean's convention $x/0 = 0$.

**Claim.** For every $\omega \in \mathbb{N}$ and every function $f : \mathbb{T} \to \mathbb{R}$, the following identity holds for all $t \in \mathbb{T}$:

$$
D\big(t \mapsto f(\nu(t))\big)(t) \;=\; D\big(s \mapsto \nu(s)\big)(t)\cdot (Df)\big(\nu(t)\big).
$$

Here $s \mapsto \nu(s)$ is viewed as a real-valued function on $\mathbb{T}$ via the inclusion $\mathbb{T} \subseteq \mathbb{R}$.

In the notation of the source, this is $f^{\nu\Delta} = \nu^{\Delta} \cdot f^{\Delta\nu}$, where the superscript $\nu\Delta$ denotes the composition $(f\circ\nu)^\Delta$, and the cited reference is [8, Lemma 3.2].

## Remarks on the formalization

- The Lean definition of `deltaDeriv` is the explicit difference quotient, which the docstring says is valid on an isolated time scale. The statement does not assume that $\mathbb{T}$ is an isolated time scale, nor that $\sigma$ is a forward jump operator. Those properties are not hypotheses of the theorem as written.
- Because of the convention $x/0 = 0$, the quotient is $0$ whenever $\sigma(t) = t$. The identity is claimed under this convention.
- The Lean statement is a universally quantified equality of functions $\mathbb{T} \to \mathbb{R}$, which is equivalent to the pointwise identity above for all $t \in \mathbb{T}$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A is posed on a time scale, where ν^Δ and f^{Δν} carry the time-scale structure (σ as forward jump, isolated points, and so on). Statement B assumes none of this: T is an arbitrary subset of ℝ and σ is an arbitrary map. The identity itself still holds in B's generality. Writing a = ν(t) and b = ν(σ(t)) = σ(ν(t)), both sides reduce to (f(b) − f(a))/(σ(t) − t). The degenerate cases (σ(t) = t, or a = b) are handled by Lean's x/0 = 0 convention. So B is a true generalization, but its hypotheses differ from A's, so the two are not equivalent as stated.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Unknown identifier `Function.iterate`; failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Real.instDivInvMonoid', which is 'noncomputable'; Application type mismatch: The argument | 2 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace IteratedShift

def iteratedShift {T : Type*} (σ : T → T) (ω : ℕ) : T → T :=
  Function.iterate σ ω

def delta {T : Set ℝ} (σ : T → T) (f : T → ℝ) : T → ℝ :=
  fun t => (f (σ t) - f t) / ((σ t : ℝ) - (t : ℝ))

theorem iteratedShift_delta_rule {T : Set ℝ} (σ : T → T) (ω : ℕ) (f : T → ℝ) :
    delta σ (fun t => f (iteratedShift σ ω t)) =
      fun t => delta σ (fun s => (iteratedShift σ ω s : ℝ)) t *
        delta σ f (iteratedShift σ ω t) := by
  sorry

end IteratedShift
```

Compiler feedback sent back to the model:

```
error at line 4, col 2:
Unknown identifier `Function.iterate`

error at line 6, col 4:
failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Real.instDivInvMonoid', which is 'noncomputable'

error at line 11, col 48:
Application type mismatch: The argument
  σ
has type
  ↑T → ↑T
but is expected to have type
  ℝ → ℝ
in the application
  iteratedShift σ
```

- loogle `TimeScale` → (no hits) · error: unknown identifier 'TimeScale'

- leansearch `time scale delta derivative hilger derivative` → `Differential.logDeriv`, `HasFDerivAt`, `fwdDiff_aux.fwdDiffₗ`, `HasStrictDerivAt`, `deriv.star`, `deriv`, `HasDerivAt`, `Differential.deriv`

</details>

<details>
<summary>attempt 2</summary>

```lean
noncomputable section

namespace IteratedShift

/-- The iterated shift `σ^ω`, i.e. `σ` composed with itself `ω` times. -/
def iteratedShift {α : Type*} (σ : α → α) (ω : ℕ) : α → α :=
  Nat.iterate σ ω

/-- The delta (Hilger) derivative, written explicitly as a difference quotient,
which is valid on an isolated time scale. -/
def deltaDeriv {T : Set ℝ} (σ : T → T) (f : T → ℝ) : T → ℝ :=
  fun t => (f (σ t) - f t) / ((σ t : ℝ) - (t : ℝ))

/-- Lemma (See [8, Lemma 3.2]): for `f : 𝕋 → ℝ`, we have
`f^{νΔ} = ν^Δ · f^{Δν}`, where `ν = σ^ω` is the iterated shift. -/
theorem iteratedShift_delta_rule {T : Set ℝ} (σ : T → T) (ω : ℕ) (f : T → ℝ) :
    deltaDeriv σ (fun t => f (iteratedShift σ ω t)) =
      fun t => deltaDeriv σ (fun s => ((iteratedShift σ ω s : T) : ℝ)) t *
        deltaDeriv σ f (iteratedShift σ ω t) := by
  sorry

end IteratedShift
```

Compiler feedback sent back to the model:

```
warning at line 16, col 8:
declaration uses `sorry`
```

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Chain rule for an iterated shift `ν = σ^ω`: if `f` is delta differentiable
at `ν(t)` with derivative `L`, then `f^ν = f ∘ ν` is delta differentiable at
`t` with derivative `ν^Δ(t) · L`, where `ν^Δ(t) = μ(ν(t)) / μ(t)`. -/
theorem iteratedShiftComp_delta_derivative_chain_rule
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: extra hypothesis

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $\mathbb{T}$ be a time scale, with underlying set $T.\mathrm{carrier}$, and let $\omega \in \mathbb{N}$. Write $\nu = \sigma^{\omega}$ for the $\omega$-fold iterated forward jump operator on $\mathbb{T}$, so $\nu(t) = \sigma^{\omega}(t)$. Let $\mu$ denote the graininess function of $\mathbb{T}$. Let $f : \mathbb{T} \to \mathbb{R}$, let $t \in \mathbb{T}$ with $t \in \kappa(\mathbb{T})$, and let $L \in \mathbb{R}$.

Assume that $f$ is delta differentiable at the point $\nu(t)$ with delta derivative $L$.

Then the composition $f^{\nu} := f \circ \nu$ is delta differentiable at $t$, with delta derivative
$$
\nu^{\Delta}(t)\, L \;=\; \frac{\mu(\nu(t))}{\mu(t)}\, L .
$$

**Notes on the translation.**

- The symbols $\kappa(\mathbb{T})$, `iteratedShift`, `iteratedShiftComp`, and `IsDeltaDifferentiableAt` are not defined in the snippet. I have read them from their names and the docstring. Here $\kappa(\mathbb{T})$ is taken to be the usual $\kappa$-set of $\mathbb{T}$, `iteratedShiftComp T ω f` is $f \circ \sigma^{\omega}$, and `IsDeltaDifferentiableAt` is the usual Δ-differentiability at a point.
- The factor $\mu(\nu(t))/\mu(t)$ is only meaningful when $\mu(t) \neq 0$. In Lean, division by zero yields $0$, so the formal statement is not literally the same as the informal quotient when $\mu(t) = 0$. The hypothesis $t \in \kappa(\mathbb{T})$ is what the formal statement uses to handle this case, and I have not added or removed any hypotheses.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "extra hypothesis"}
```

Statement A is an identity for $f^{\nu\Delta} = \nu^{\Delta} f^{\Delta\nu}$ with no side conditions. Statement B is a pointwise chain-rule version that adds the hypothesis $t \in \kappa(\mathbb{T})$, and it also assumes differentiability of $f$ at $\nu(t)$. Its conclusion is the same chain rule, but the extra hypothesis $t \in \kappa(\mathbb{T})$ is not in A. The Lean-specific division-by-zero issue is a secondary concern that does not change the verdict.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 1 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Chain rule for an iterated shift `ν = σ^ω`: if `f` is delta differentiable
at `ν(t)` with derivative `L`, then `f^ν = f ∘ ν` is delta differentiable at
`t` with derivative `ν^Δ(t) · L`, where `ν^Δ(t) = μ(ν(t)) / μ(t)`. -/
theorem iteratedShiftComp_delta_derivative_chain_rule
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1411, col 8:
declaration uses `sorry`

warning at line -1326, col 8:
declaration uses `sorry`

warning at line -1303, col 8:
declaration uses `sorry`

warning at line -1280, col 8:
declaration uses `sorry`

warning at line -1151, col 8:
declaration uses `sorry`

warning at line -1112, col 8:
declaration uses `sorry`

warning at line -1096, col 8:
declaration uses `sorry`

warning at line -1068, col 8:
declaration uses `sorry`

warning at line -1019, col 8:
declaration uses `sorry`

warning at line -1009, col 8:
declaration uses `sorry`

warning at line -995, col 8:
declaration uses `sorry`

warning at line -981, col 8:
declaration uses `sorry`

warning at line -923, col 8:
declaration uses `sorry`

warning at line -810, col 8:
declaration uses `sorry`

warning at line -793, col 8:
declaration uses `sorry`

warning at line -773, col 8:
declaration uses `sorry`

warning at line -746, col 8:
declaration uses `sorry`

warning at line -723, col 8:
declaration uses `sorry`

warning at line -643, col 8:
declaration uses `sorry`

warning at line -623, col 8:
declaration uses `sorry`

warning at line -579, col 8:
declaration uses `sorry`

warning at line -527, col 8:
declaration uses `sorry`

warning at line -509, col 8:
declaration uses `sorry`

warning at line -465, col 8:
declaration uses `sorry`

warning at line -440, col 8:
declaration uses `sorry`

warning at line -382, col 8:
declaration uses `sorry`

warning at line -370, col 8:
declaration uses `sorry`

warning at line -230, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -216, col 8:
declaration uses `sorry`

warning at line -166, col 8:
declaration uses `sorry`

warning at line -124, col 8:
declaration uses `sorry`

warning at line -74, col 8:
declaration uses `sorry`

warning at line -9, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`

warning at line -294, col 8:
declaration uses `sorry`
```

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **Semantic-Type** |
| outcome as logged | Partial Structural | semantic_type |
| status / stop reason | success / success | partial / budget |
| attempts | skeleton 2, goals 2 (1 solved) | 8 |
| cost | $0.18507 | $0.36538 |

### Whole-proof run

```lean
namespace TimeScale

theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  sorry

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Tactic `rewrite` failed: Did not find an occurrence of the pattern | 0 |
| 2 | ✘ | ✘ | ✘ | Invalid field `is_isolated`: The environment does not contain `TimeScale.is_isolated`, so it is not possible to project the field `is_isolated` from an expression; Tactic `rcases` failed: `x✝ : ?m.33` is not an inductive datatype | 3 |
| 3 | ✘ | ✘ | ✘ | Invalid field `isolated`: The environment does not contain `TimeScale.isolated`, so it is not possible to project the field `isolated` from an expression; Tactic `rcases` failed: `x✝ : ?m.33` is not an inductive datatype | 4 |
| 4 | ✘ | ✘ | ✘ | Invalid field `mu_pos`: The environment does not contain `TimeScale.mu_pos`, so it is not possible to project the field `mu_pos` from an expression ×2; Invalid field `isIsolated`: The environment does not contain `TimeScale.isIsolated`, so it is not possible to project the field `isIsolated` from an expression; Tactic `rcases` failed: `x✝ : ?m.74` is not an inductive datatype | 0 |
| 5 | ✘ | ✘ | ✘ | Invalid field `sigma_gt`: The environment does not contain `TimeScale.sigma_gt`, so it is not possible to project the field `sigma_gt` from an expression ×2; Invalid field `isolated`: The environment does not contain `TimeScale.isolated`, so it is not possible to project the field `isolated` from an expression; Tactic `rcases` failed: `x✝ : ?m.86` is not an inductive datatype | 0 |
| 6 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |
| 7 | ✔ | ✔ | ✘ | — | 1 |
| 8 | ✘ | ✘ | ✘ | Tactic `rewrite` failed: Did not find an occurrence of the pattern | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  unfold IsDeltaDifferentiableAt at hf ⊢
  simp only [iteratedShiftComp_apply]
  rw [← congrFun (sigma_comp_iteratedShift T ω) t]
  rw [hf]
  have hmu_t : T.mu t ≠ 0 := ne_of_gt (T.mu_pos t)
  have hmu_ν : T.mu (iteratedShift T ω t) ≠ 0 := ne_of_gt (T.mu_pos _)
  field_simp [hmu_t, hmu_ν]
  ring

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 11, col 6:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  (T.iteratedShift ω ∘ T.sigma) t
in the target expression
  t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑t| < δ →
                |f (T.iteratedShift ω (T.sigma t)) - f (T.iteratedShift ω s) -
                      T.mu (T.iteratedShift ω t) / T.mu t * L * (↑(T.sigma t) - ↑s)| ≤
                  ε * |↑(T.sigma t) - ↑s|

T : TimeScale
ω : ℕ
f : ↑T.carrier → ℝ
t : ↑T.carrier
ht : t ∈ T.kappa
L : ℝ
hf :
  T.iteratedShift ω t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑(T.iteratedShift ω t)| < δ →
                |f (T.sigma (T.iteratedShift ω t)) - f s - L * (↑(T.sigma (T.iteratedShift ω t)) - ↑s)| ≤
                  ε * |↑(T.sigma (T.iteratedShift ω t)) - ↑s|
⊢ t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑t| < δ →
                |f (T.iteratedShift ω (T.sigma t)) - f (T.iteratedShift ω s) -
                      T.mu (T.iteratedShift ω t) / T.mu t * L * (↑(T.sigma t) - ↑s)| ≤
                  ε * |↑(T.sigma t) - ↑s|
```

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace TimeScale

theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  unfold IsDeltaDifferentiableAt at hf ⊢
  obtain ⟨hνt_kappa, hf_eps⟩ := hf
  constructor
  · exact ht
  · intro ε hε
    obtain ⟨δ_iso, hδ_iso_pos, hδ_iso⟩ := T.is_isolated t
    let a : ℝ := (T.sigma t : ℝ) - (t : ℝ)
    let b : ℝ := (T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)
    have ha : a = T.mu t := rfl
    have hb : b = T.mu (iteratedShift T ω t) := rfl
    have ha_pos : 0 < a := by rw [ha]; exact T.mu_pos t
    have hb_pos : 0 < b := by rw [hb]; exact T.mu_pos _
    let η : ℝ := ε * a / b
    have hη_pos : 0 < η := by
      dsimp [η]
      positivity
    obtain ⟨δ_f, hδ_f_pos, hf_bound⟩ := hf_eps η hη_pos
    refine ⟨δ_iso, hδ_iso_pos, ?_⟩
    intro s hs
    have hst : s = t := hδ_iso s hs
    subst hst
    simp only [iteratedShiftComp_apply]
    have hclose : |(iteratedShift T ω t : ℝ) - (iteratedShift T ω t : ℝ)| < δ_f := by
      simpa using hδ_f_pos
    have hbnd := hf_bound (iteratedShift T ω t) hclose
    have hbnd' : |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) - L * b| ≤ ε * |a| := by
      have hbnd'' : |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) - L * b| ≤ η * |b| := by
        simpa [b] using hbnd
      have hηb : η * |b| = ε * |a| := by
        dsimp [η]
        rw [abs_of_pos hb_pos, abs_of_pos ha_pos]
        field_simp [ne_of_gt hb_pos]
        ring
      calc
        |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) - L * b| ≤ η * |b| := hbnd''
        _ = ε * |a| := hηb
    have hsigma : iteratedShift T ω (T.sigma t) = T.sigma (iteratedShift T ω t) := by
      exact (congrFun (sigma_comp_iteratedShift T ω) t).symm
    rw [hsigma]
    rw [← ha, ← hb]
    change |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) -
        (b / a) * L * a| ≤ ε * |a|
    have hsimp : (b / a) * L * a = L * b := by
      field_simp [ne_of_gt ha_pos]
      ring
    rw [hsimp]
    exact hbnd'

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 14, col 44:
Invalid field `is_isolated`: The environment does not contain `TimeScale.is_isolated`, so it is not possible to project the field `is_isolated` from an expression
  T
of type `TimeScale`

error at line 14, col 11:
Tactic `rcases` failed: `x✝ : ?m.33` is not an inductive datatype
```

- loogle `TimeScale.mu_def` → (no hits) · error: unknown identifier 'TimeScale.mu_def'

- loogle `TimeScale.isolated` → (no hits) · error: unknown identifier 'TimeScale.isolated'

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

</details>

<details>
<summary>attempt 3</summary>

```lean
namespace TimeScale

theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  unfold IsDeltaDifferentiableAt at hf ⊢
  obtain ⟨hνt_kappa, hf_eps⟩ := hf
  constructor
  · exact ht
  · intro ε hε
    obtain ⟨δ_iso, hδ_iso_pos, hδ_iso⟩ := T.isolated t
    let a : ℝ := (T.sigma t : ℝ) - (t : ℝ)
    let b : ℝ := (T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)
    have ha : a = T.mu t := rfl
    have hb : b = T.mu (iteratedShift T ω t) := rfl
    have ha_pos : 0 < a := by rw [ha]; exact T.mu_pos t
    have hb_pos : 0 < b := by rw [hb]; exact T.mu_pos _
    let η : ℝ := ε * a / b
    have hη_pos : 0 < η := by
      dsimp [η]
      positivity
    obtain ⟨δ_f, hδ_f_pos, hf_bound⟩ := hf_eps η hη_pos
    refine ⟨δ_iso, hδ_iso_pos, ?_⟩
    intro s hs
    have hst : s = t := hδ_iso s hs
    subst hst
    simp only [iteratedShiftComp_apply]
    have hclose : |(iteratedShift T ω t : ℝ) - (iteratedShift T ω t : ℝ)| < δ_f := by
      simpa using hδ_f_pos
    have hbnd := hf_bound (iteratedShift T ω t) hclose
    have hbnd' : |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) - L * b| ≤ ε * |a| := by
      have hbnd'' : |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) - L * b| ≤ η * |b| := by
        simpa [b] using hbnd
      have hηb : η * |b| = ε * |a| := by
        dsimp [η]
        rw [abs_of_pos hb_pos, abs_of_pos ha_pos]
        field_simp [ne_of_gt hb_pos]
        ring
      calc
        |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) - L * b| ≤ η * |b| := hbnd''
        _ = ε * |a| := hηb
    have hsigma : iteratedShift T ω (T.sigma t) = T.sigma (iteratedShift T ω t) := by
      exact (congrFun (sigma_comp_iteratedShift T ω) t).symm
    rw [hsigma]
    rw [← ha, ← hb]
    change |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) -
        (b / a) * L * a| ≤ ε * |a|
    have hsimp : (b / a) * L * a = L * b := by
      field_simp [ne_of_gt ha_pos]
      ring
    rw [hsimp]
    exact hbnd'

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 14, col 44:
Invalid field `isolated`: The environment does not contain `TimeScale.isolated`, so it is not possible to project the field `isolated` from an expression
  T
of type `TimeScale`

error at line 14, col 11:
Tactic `rcases` failed: `x✝ : ?m.33` is not an inductive datatype
```

- loogle `TimeScale` → (no hits) · error: unknown identifier 'TimeScale'

- leansearch `IsDeltaDifferentiableAt time scale` → `DifferentiableAt`, `DifferentiableWithinAt`, `MDifferentiableAt`, `DifferentiableOn`, `Differentiable`, `DifferentiableWithinAt.differentiableAt`, `DifferentiableOn.of_dslope`, `ContDiffAt.differentiableAt_one`

- leansearch `time scale delta derivative isolated` → `differentiableOn_dslope_of_notMem`, `hasDerivWithinAt_diff_singleton`, `derivWithin`, `derivWithin_zero_of_not_accPt`, `dslope_same`, `DifferentiableAt.derivWithin`, `deriv`, `derivWithin_of_mem_nhds`

- leansearch `TimeScale sigma mu carrier` → `MeasureTheory.charFun_map_mul`, `MeasureTheory.IsStoppingTime.sigmaFinite_stopping_time_of_le`, `isMIntegralCurveOn_comp_add`, `IsMIntegralCurveOn.comp_add`, `MeasureTheory.Measure.sigmaFiniteSet`, `MeasureTheory.charFun_map_smul`, `MeasureTheory.IsStoppingTime.sigmaFinite_stopping_time`, `Born.carrier`

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace TimeScale

theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  unfold IsDeltaDifferentiableAt at hf ⊢
  obtain ⟨hνκ, hf_eps⟩ := hf
  refine ⟨ht, ?_⟩
  intro ε hε
  have hmu_t : T.mu t = (T.sigma t : ℝ) - (t : ℝ) := rfl
  have hmu_νt : T.mu (iteratedShift T ω t) =
      (T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ) := rfl
  have ha_pos : 0 < (T.sigma t : ℝ) - (t : ℝ) := by
    rw [← hmu_t]; exact T.mu_pos t
  have hb_pos : 0 < (T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ) := by
    rw [← hmu_νt]; exact T.mu_pos (iteratedShift T ω t)
  obtain ⟨δ_iso, hδ_iso_pos, hδ_iso⟩ := T.isIsolated t
  set η : ℝ := ε * ((T.sigma t : ℝ) - (t : ℝ)) /
    ((T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)) with hη
  have hη_pos : 0 < η := by
    rw [hη]
    exact div_pos (mul_pos hε ha_pos) hb_pos
  obtain ⟨δ_f, hδ_f_pos, hf_bound⟩ := hf_eps η hη_pos
  refine ⟨δ_iso, hδ_iso_pos, ?_⟩
  intro s hs
  have hst : s = t := hδ_iso s hs
  subst hst
  have hσ : iteratedShift T ω (T.sigma t) = T.sigma (iteratedShift T ω t) :=
    (congrFun (sigma_comp_iteratedShift T ω) t).symm
  have hcl : |((iteratedShift T ω t : ℝ) - (iteratedShift T ω t : ℝ))| < δ_f := by
    rw [sub_self, abs_zero]; exact hδ_f_pos
  have hbnd := hf_bound (iteratedShift T ω t) hcl
  have hane : (T.sigma t : ℝ) - (t : ℝ) ≠ 0 := ne_of_gt ha_pos
  have hbne :
      (T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ) ≠ 0 :=
    ne_of_gt hb_pos
  have hcoef :
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) * ((T.sigma t : ℝ) - (t : ℝ)) =
        L * ((T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)) := by
    rw [hmu_t, hmu_νt]
    field_simp
    ring
  have hηb :
      η * |(T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)| =
        ε * |(T.sigma t : ℝ) - (t : ℝ)| := by
    rw [hη, abs_of_pos hb_pos, abs_of_pos ha_pos]
    field_simp
    ring
  simp only [iteratedShiftComp_apply, hσ]
  rw [hcoef]
  calc
    |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) -
        L * ((T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ))|
        ≤ η * |(T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)| := hbnd
    _ = ε * |(T.sigma t : ℝ) - (t : ℝ)| := hηb

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 17, col 26:
Invalid field `mu_pos`: The environment does not contain `TimeScale.mu_pos`, so it is not possible to project the field `mu_pos` from an expression
  T
of type `TimeScale`

error at line 19, col 27:
Invalid field `mu_pos`: The environment does not contain `TimeScale.mu_pos`, so it is not possible to project the field `mu_pos` from an expression
  T
of type `TimeScale`

error at line 20, col 42:
Invalid field `isIsolated`: The environment does not contain `TimeScale.isIsolated`, so it is not possible to project the field `isIsolated` from an expression
  T
of type `TimeScale`

error at line 20, col 9:
Tactic `rcases` failed: `x✝ : ?m.74` is not an inductive datatype
```

</details>

<details>
<summary>attempt 5</summary>

```lean
namespace TimeScale

theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  unfold IsDeltaDifferentiableAt at hf ⊢
  obtain ⟨hνκ, hf_eps⟩ := hf
  refine ⟨ht, ?_⟩
  intro ε hε
  have hmu_t : T.mu t = (T.sigma t : ℝ) - (t : ℝ) := rfl
  have hmu_νt : T.mu (iteratedShift T ω t) =
      (T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ) := rfl
  have ha_pos : 0 < (T.sigma t : ℝ) - (t : ℝ) := sub_pos.mpr (T.sigma_gt t)
  have hb_pos : 0 < (T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ) :=
    sub_pos.mpr (T.sigma_gt (iteratedShift T ω t))
  obtain ⟨δ_iso, hδ_iso_pos, hδ_iso⟩ := T.isolated t
  set η : ℝ := ε * ((T.sigma t : ℝ) - (t : ℝ)) /
    ((T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)) with hη
  have hη_pos : 0 < η := by
    rw [hη]
    exact div_pos (mul_pos hε ha_pos) hb_pos
  obtain ⟨δ_f, hδ_f_pos, hf_bound⟩ := hf_eps η hη_pos
  refine ⟨δ_iso, hδ_iso_pos, ?_⟩
  intro s hs
  have hst : s = t := hδ_iso s hs
  subst hst
  have hσ : iteratedShift T ω (T.sigma t) = T.sigma (iteratedShift T ω t) :=
    (congrFun (sigma_comp_iteratedShift T ω) t).symm
  have hcl : |((iteratedShift T ω t : ℝ) - (iteratedShift T ω t : ℝ))| < δ_f := by
    rw [sub_self, abs_zero]; exact hδ_f_pos
  have hbnd := hf_bound (iteratedShift T ω t) hcl
  have hane : (T.sigma t : ℝ) - (t : ℝ) ≠ 0 := ne_of_gt ha_pos
  have hbne :
      (T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ) ≠ 0 :=
    ne_of_gt hb_pos
  have hcoef :
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) * ((T.sigma t : ℝ) - (t : ℝ)) =
        L * ((T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)) := by
    rw [hmu_t, hmu_νt]
    field_simp
    ring
  have hηb :
      η * |(T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)| =
        ε * |(T.sigma t : ℝ) - (t : ℝ)| := by
    rw [hη, abs_of_pos hb_pos, abs_of_pos ha_pos]
    field_simp
    ring
  simp only [iteratedShiftComp_apply, hσ]
  rw [hcoef]
  calc
    |f (T.sigma (iteratedShift T ω t)) - f (iteratedShift T ω t) -
        L * ((T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ))|
        ≤ η * |(T.sigma (iteratedShift T ω t) : ℝ) - (iteratedShift T ω t : ℝ)| := hbnd
    _ = ε * |(T.sigma t : ℝ) - (t : ℝ)| := hηb

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 16, col 64:
Invalid field `sigma_gt`: The environment does not contain `TimeScale.sigma_gt`, so it is not possible to project the field `sigma_gt` from an expression
  T
of type `TimeScale`

error at line 18, col 19:
Invalid field `sigma_gt`: The environment does not contain `TimeScale.sigma_gt`, so it is not possible to project the field `sigma_gt` from an expression
  T
of type `TimeScale`

error at line 19, col 42:
Invalid field `isolated`: The environment does not contain `TimeScale.isolated`, so it is not possible to project the field `isolated` from an expression
  T
of type `TimeScale`

error at line 19, col 9:
Tactic `rcases` failed: `x✝ : ?m.86` is not an inductive datatype
```

</details>

<details>
<summary>attempt 6</summary>

```lean
(empty)
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L)
```

</details>

<details>
<summary>attempt 7</summary>

```lean
namespace TimeScale

theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

- loogle `IsDeltaDifferentiableAt` → (no hits) · error: unknown identifier 'IsDeltaDifferentiableAt'

</details>

<details>
<summary>attempt 8</summary>

```lean
namespace TimeScale

theorem iteratedShift_comp_deltaDerivative
    (T : TimeScale) (ω : ℕ) (f : T.carrier → ℝ)
    (t : T.carrier) (ht : t ∈ kappa T) (L : ℝ)
    (hf : IsDeltaDifferentiableAt T f (iteratedShift T ω t) L) :
    IsDeltaDifferentiableAt T (iteratedShiftComp T ω f) t
      ((T.mu (iteratedShift T ω t) / T.mu t) * L) := by
  have hσ : iteratedShift T ω (T.sigma t) = T.sigma (iteratedShift T ω t) := by
    have h := congrFun (sigma_comp_iteratedShift T ω) t
    simpa [Function.comp_apply] using h.symm
  unfold IsDeltaDifferentiableAt at hf ⊢
  simp only [iteratedShiftComp]
  rw [hσ, hf]
  field_simp
  ring

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 14, col 6:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  T.iteratedShift ω (T.sigma t)
in the target expression
  t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑t| < δ →
                |(f ∘ T.iteratedShift ω) (T.sigma t) - (f ∘ T.iteratedShift ω) s -
                      T.mu (T.iteratedShift ω t) / T.mu t * L * (↑(T.sigma t) - ↑s)| ≤
                  ε * |↑(T.sigma t) - ↑s|

T : TimeScale
ω : ℕ
f : ↑T.carrier → ℝ
t : ↑T.carrier
ht : t ∈ T.kappa
L : ℝ
hf :
  T.iteratedShift ω t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑(T.iteratedShift ω t)| < δ →
                |f (T.sigma (T.iteratedShift ω t)) - f s - L * (↑(T.sigma (T.iteratedShift ω t)) - ↑s)| ≤
                  ε * |↑(T.sigma (T.iteratedShift ω t)) - ↑s|
hσ : T.iteratedShift ω (T.sigma t) = T.sigma (T.iteratedShift ω t)
⊢ t ∈ T.kappa ∧
    ∀ (ε : ℝ),
      0 < ε →
        ∃ δ,
          0 < δ ∧
            ∀ (s : ↑T.carrier),
              |↑s - ↑t| < δ →
                |(f ∘ T.iteratedShift ω) (T.sigma t) - (f ∘ T.iteratedShift ω) s -
                      T.mu (T.iteratedShift ω t) / T.mu t * L * (↑(T.sigma t) - ↑s)| ≤
                  ε * |↑(T.sigma t) - ↑s|
```

</details>
