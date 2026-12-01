# unb-AryelKathleenDeAraujoSilva_thm_1_3_3

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-AryelKathleenDeAraujoSilva_thm_1_3_3.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis) |
| type | theorem |
| dependency depth | 3 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
Assume $f: \mathbb{T} \rightarrow \mathbb{R}$, then the following statements hold.

\begin{itemize}
  \item[(i)] If $f$ is continuous, then $f$ is $r d$-continuous.
  \item[(ii)] If $f$ is rd-continuous, then $f$ is regulated.
  \item[(iii)] The jump operator $\sigma$ is rd-continuous.
  \item[(iv)] If $f$ is regulated or rd-continuous, then so is $f^{\sigma}$.
  \item[(v)] Assume $f$ is continuous. If $g: \mathbb{T} \rightarrow \mathbb{R}$ is regulated or rd-continuous, then $f \circ g$ has that property too.
\end{itemize}
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (other) | **✘** | $0.00567 |
| [no_context](#no_context) | ✔ (✘) | 3 | ✘ | ✔ (other) | **✘** | $0.02886 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ? | ✔ (none) | **✘** | $0.00444 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace TimeScale

theorem continuous_rd_continuous_properties
    (T : TimeScale) (f : T.carrier → ℝ) :
    (Continuous f → IsRdContinuous T f) ∧
    (IsRdContinuous T f → IsRegulated T f) ∧
    IsRdContinuous T (fun t : T.carrier => (T.sigma t : ℝ)) ∧
    (IsRegulated T f → IsRegulated T (fun t : T.carrier => f (T.sigma t))) ∧
    (IsRdContinuous T f → IsRdContinuous T (fun t : T.carrier => f (T.sigma t))) ∧
    (∀ F : ℝ → ℝ, Continuous F →
      ∀ g : T.carrier → ℝ,
        (IsRegulated T g → IsRegulated T (fun t : T.carrier => F (g t))) ∧
        (IsRdContinuous T g → IsRdContinuous T (fun t : T.carrier => F (g t)))) := by
  sorry

end TimeScale
```

</details>

<details>
<summary>no_context · ✔ ✘ ✔</summary>

```lean
structure TimeScale where
  carrier : Set ℝ
  isClosed : IsClosed carrier
  nonempty : carrier.Nonempty
  sigma : carrier → carrier
  rho : carrier → carrier
  sigma_spec : ∀ t : carrier,
    (sigma t : ℝ) = by
      classical
      exact if h : ∃ s : carrier, (t : ℝ) < (s : ℝ) then
        sInf {x : ℝ | x ∈ carrier ∧ (t : ℝ) < x}
      else (t : ℝ)
  rho_spec : ∀ t : carrier,
    (rho t : ℝ) = by
      classical
      exact if h : ∃ s : carrier, (s : ℝ) < (t : ℝ) then
        sSup {x : ℝ | x ∈ carrier ∧ x < (t : ℝ)}
      else (t : ℝ)

namespace TimeScale

def RightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

def LeftDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.rho t = t

def RightLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Filter.Tendsto f (nhdsWithin t (Set.Ioi t)) (nhds l)

def LeftLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Filter.Tendsto f (nhdsWithin t (Set.Iio t)) (nhds l)

def Regulated (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → RightLimitExists T f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def RDContinuous (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → ContinuousAt f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def fSigma (T : TimeScale) (f : T.carrier → ℝ) : T.carrier → ℝ :=
  fun t => f (T.sigma t)

end TimeScale

theorem theorem_1_60 (T : TimeScale) :
    (∀ f : T.carrier → ℝ, Continuous f → T.RDContinuous f) ∧
    (∀ f : T.carrier → ℝ, T.RDContinuous f → T.Regulated f) ∧
    T.RDContinuous (fun t => (T.sigma t : ℝ)) ∧
    (∀ f : T.carrier → ℝ,
      (T.Regulated f → T.Regulated (T.fSigma f)) ∧
      (T.RDContinuous f → T.RDContinuous (T.fSigma f))) ∧
    (∀ (f : ℝ → ℝ) (g : T.carrier → ℝ), Continuous f →
      (T.Regulated g → T.Regulated (f ∘ g)) ∧
      (T.RDContinuous g → T.RDContinuous (f ∘ g))) := by
  sorry
```

</details>

<details>
<summary>no_bundle · ✔ ? ✔</summary>

```lean
namespace TimeScale

/-- Theorem 1.60: continuity, rd-continuity, regulated functions, the jump
operator, and composition. -/
theorem continuous_rdContinuous_regulated_jump_and_composition (T : TimeScale) :
    (∀ f : T.carrier → ℝ, Continuous f → IsRdContinuous T f) ∧
    (∀ f : T.carrier → ℝ, IsRdContinuous T f → IsRegulated T f) ∧
    IsRdContinuous T (fun t : T.carrier => (T.sigma t : ℝ)) ∧
    (∀ f : T.carrier → ℝ,
      (IsRegulated T f →
        IsRegulated T (fun t : T.carrier => f (T.sigma t))) ∧
      (IsRdContinuous T f →
        IsRdContinuous T (fun t : T.carrier => f (T.sigma t)))) ∧
    (∀ (f : ℝ → ℝ) (g : T.carrier → ℝ), Continuous f →
      (IsRegulated T g →
        IsRegulated T (fun t : T.carrier => f (g t))) ∧
      (IsRdContinuous T g →
        IsRdContinuous T (fun t : T.carrier => f (g t)))) := by
  sorry

end TimeScale
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace TimeScale

theorem continuous_rd_continuous_properties
    (T : TimeScale) (f : T.carrier → ℝ) :
    (Continuous f → IsRdContinuous T f) ∧
    (IsRdContinuous T f → IsRegulated T f) ∧
    IsRdContinuous T (fun t : T.carrier => (T.sigma t : ℝ)) ∧
    (IsRegulated T f → IsRegulated T (fun t : T.carrier => f (T.sigma t))) ∧
    (IsRdContinuous T f → IsRdContinuous T (fun t : T.carrier => f (T.sigma t))) ∧
    (∀ F : ℝ → ℝ, Continuous F →
      ∀ g : T.carrier → ℝ,
        (IsRegulated T g → IsRegulated T (fun t : T.carrier => F (g t))) ∧
        (IsRdContinuous T g → IsRdContinuous T (fun t : T.carrier => F (g t)))) := by
  sorry

end TimeScale
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Translation

Let $\mathbb{T}$ be a time scale, that is, a nonempty closed subset of $\mathbb{R}$, with forward jump operator $\sigma:\mathbb{T}\to\mathbb{T}$. Let $f:\mathbb{T}\to\mathbb{R}$ be a function. Then the following hold:

1. If $f$ is continuous on $\mathbb{T}$, then $f$ is rd-continuous on $\mathbb{T}$.
2. If $f$ is rd-continuous on $\mathbb{T}$, then $f$ is regulated on $\mathbb{T}$.
3. The map $t \mapsto \sigma(t)$, viewed as a real-valued function $\mathbb{T}\to\mathbb{R}$, is rd-continuous on $\mathbb{T}$.
4. If $f$ is regulated on $\mathbb{T}$, then $t \mapsto f(\sigma(t))$ is regulated on $\mathbb{T}$.
5. If $f$ is rd-continuous on $\mathbb{T}$, then $t \mapsto f(\sigma(t))$ is rd-continuous on $\mathbb{T}$.
6. For every continuous function $F:\mathbb{R}\to\mathbb{R}$ and every function $g:\mathbb{T}\to\mathbb{R}$:
   - if $g$ is regulated on $\mathbb{T}$, then $F\circ g$ is regulated on $\mathbb{T}$, and
   - if $g$ is rd-continuous on $\mathbb{T}$, then $F\circ g$ is rd-continuous on $\mathbb{T}$.

The statement is the conjunction of all six items. No additional hypotheses are imposed beyond those listed.

## Standard definitions assumed

The Lean definitions were not included, so the translation assumes the standard ones:

- **Rd-continuous:** $f$ is continuous at every right-dense point of $\mathbb{T}$, and at every left-dense point $t$ the left-sided limit $\lim_{s\to t^-,\, s\in\mathbb{T}} f(s)$ exists and is finite.
- **Regulated:** at every point $t\in\mathbb{T}$, the one-sided limits $\lim_{s\to t^-,\,s\in\mathbb{T}} f(s)$ (where $t$ is left-dense) and $\lim_{s\to t^+,\,s\in\mathbb{T}} f(s)$ (where $t$ is right-dense) exist and are finite.
- **Forward jump:** $\sigma(t)=\inf\{s\in\mathbb{T} : s>t\}$, with $\sigma(t)=t$ if $t$ is the maximum of $\mathbb{T}$.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": true, "issue": "other"}

The two statements match item by item. A's (iv) is split into B's items 3–5, and A's (v) corresponds to B's item 6. Using a continuous $F:\mathbb{R}\to\mathbb{R}$ instead of a continuous $f:\mathbb{T}\to\mathbb{R}$ loses nothing, since by Tietze extension any continuous function on the closed set $\mathbb{T}$ extends to $\mathbb{R}$. The standard definitions of regulated and rd-continuous used in B agree with the usual ones. The "issue" field is set to "other" only because the answer must be true with a label; there is no real discrepancy.
```

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
structure TimeScale where
  carrier : Set ℝ
  isClosed : IsClosed carrier
  nonempty : carrier.Nonempty
  sigma : carrier → carrier
  rho : carrier → carrier
  sigma_spec : ∀ t : carrier,
    (sigma t : ℝ) = by
      classical
      exact if h : ∃ s : carrier, (t : ℝ) < (s : ℝ) then
        sInf {x : ℝ | x ∈ carrier ∧ (t : ℝ) < x}
      else (t : ℝ)
  rho_spec : ∀ t : carrier,
    (rho t : ℝ) = by
      classical
      exact if h : ∃ s : carrier, (s : ℝ) < (t : ℝ) then
        sSup {x : ℝ | x ∈ carrier ∧ x < (t : ℝ)}
      else (t : ℝ)

namespace TimeScale

def RightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

def LeftDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.rho t = t

def RightLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Filter.Tendsto f (nhdsWithin t (Set.Ioi t)) (nhds l)

def LeftLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Filter.Tendsto f (nhdsWithin t (Set.Iio t)) (nhds l)

def Regulated (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → RightLimitExists T f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def RDContinuous (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → ContinuousAt f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def fSigma (T : TimeScale) (f : T.carrier → ℝ) : T.carrier → ℝ :=
  fun t => f (T.sigma t)

end TimeScale

theorem theorem_1_60 (T : TimeScale) :
    (∀ f : T.carrier → ℝ, Continuous f → T.RDContinuous f) ∧
    (∀ f : T.carrier → ℝ, T.RDContinuous f → T.Regulated f) ∧
    T.RDContinuous (fun t => (T.sigma t : ℝ)) ∧
    (∀ f : T.carrier → ℝ,
      (T.Regulated f → T.Regulated (T.fSigma f)) ∧
      (T.RDContinuous f → T.RDContinuous (T.fSigma f))) ∧
    (∀ (f : ℝ → ℝ) (g : T.carrier → ℝ), Continuous f →
      (T.Regulated g → T.Regulated (f ∘ g)) ∧
      (T.RDContinuous g → T.RDContinuous (f ∘ g))) := by
  sorry
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Setting

A **time scale** $\mathbb{T}$ is a structure consisting of:

- a closed, nonempty set $\mathbb{T} \subseteq \mathbb{R}$ (the carrier, with the subspace topology from $\mathbb{R}$);
- a **forward jump operator** $\sigma : \mathbb{T} \to \mathbb{T}$, where for each $t \in \mathbb{T}$:
  $$\sigma(t) = \begin{cases} \inf\{x \in \mathbb{T} : x > t\} & \text{if there exists } s \in \mathbb{T} \text{ with } s > t,\\ t & \text{otherwise;}\end{cases}$$
- a **backward jump operator** $\rho : \mathbb{T} \to \mathbb{T}$, where for each $t \in \mathbb{T}$:
  $$\rho(t) = \begin{cases} \sup\{x \in \mathbb{T} : x < t\} & \text{if there exists } s \in \mathbb{T} \text{ with } s < t,\\ t & \text{otherwise.}\end{cases}$$

For $f : \mathbb{T} \to \mathbb{R}$ and $t \in \mathbb{T}$, define:

- $t$ is **right-dense** if $\sigma(t) = t$.
- $t$ is **left-dense** if $\rho(t) = t$.
- The **right limit exists at $t$** if there is $l \in \mathbb{R}$ with $f(s) \to l$ as $s \to t$ through $s \in \mathbb{T}$, $s > t$.
- The **left limit exists at $t$** if there is $l \in \mathbb{R}$ with $f(s) \to l$ as $s \to t$ through $s \in \mathbb{T}$, $s < t$.
- $f$ is **regulated** if: for every right-dense $t$, the right limit of $f$ at $t$ exists, and for every left-dense $t$, the left limit of $f$ at $t$ exists.
- $f$ is **rd-continuous** if: $f$ is continuous at every right-dense $t$ (in the subspace topology of $\mathbb{T}$), and for every left-dense $t$, the left limit of $f$ at $t$ exists.
- For $f : \mathbb{T} \to \mathbb{R}$, write $f^\sigma := f \circ \sigma$, i.e. $f^\sigma(t) = f(\sigma(t))$.

## Theorem (theorem_1_60)

Let $\mathbb{T}$ be a time scale. Then all of the following hold:

1. **(Continuous implies rd-continuous.)** For every $f : \mathbb{T} \to \mathbb{R}$, if $f$ is continuous on $\mathbb{T}$, then $f$ is rd-continuous.

2. **(rd-continuous implies regulated.)** For every $f : \mathbb{T} \to \mathbb{R}$, if $f$ is rd-continuous, then $f$ is regulated.

3. **(The forward jump operator is rd-continuous.)** The function $t \mapsto \sigma(t)$, viewed as a real-valued function on $\mathbb{T}$, is rd-continuous.

4. **(Composition with $\sigma$ preserves the classes.)** For every $f : \mathbb{T} \to \mathbb{R}$:
   - if $f$ is regulated, then $f^\sigma$ is regulated;
   - if $f$ is rd-continuous, then $f^\sigma$ is rd-continuous.

5. **(Composition with continuous outer functions preserves the classes.)** For every continuous $F : \mathbb{R} \to \mathbb{R}$ and every $g : \mathbb{T} \to \mathbb{R}$:
   - if $g$ is regulated, then $F \circ g$ is regulated;
   - if $g$ is rd-continuous, then $F \circ g$ is rd-continuous.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": true, "issue": "other"}

The two statements match on all five parts. The rd-continuity and regulated definitions agree with the standard ones, and Statement B's split of (iv) into regulated and rd-continuous cases is the same content. The only gap is in (v): Statement A's "Assume $f$ is continuous" is ambiguous about the domain, while Statement B makes the outer function $F:\mathbb{R}\to\mathbb{R}$ explicit. That is a clarification, not a mathematical difference, so I judge them equivalent.
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | failed to synthesize instance of type class ×2; unexpected token '>'; expected ':' or term; unexpected token '<'; expected ':' or term | 8 |
| 2 | ✘ | ✔ | ✘ | Unknown identifier `Tendsto` ×2 | 0 |
| 3 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
structure TimeScale where
  carrier : Set ℝ
  isClosed : IsClosed carrier
  nonempty : carrier.Nonempty
  sigma : carrier → carrier
  rho : carrier → carrier
  sigma_spec : ∀ t : carrier,
    (sigma t : ℝ) =
      if h : ∃ s : carrier, (t : ℝ) < (s : ℝ) then
        sInf {x : ℝ | x ∈ carrier ∧ (t : ℝ) < x}
      else (t : ℝ)
  rho_spec : ∀ t : carrier,
    (rho t : ℝ) =
      if h : ∃ s : carrier, (s : ℝ) < (t : ℝ) then
        sSup {x : ℝ | x ∈ carrier ∧ x < (t : ℝ)}
      else (t : ℝ)

namespace TimeScale

def RightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

def LeftDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.rho t = t

def RightLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Tendsto f (𝓝[>] t) (𝓝 l)

def LeftLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Tendsto f (𝓝[<] t) (𝓝 l)

def Regulated (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → RightLimitExists T f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def RDContinuous (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → ContinuousAt f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def fSigma (T : TimeScale) (f : T.carrier → ℝ) : T.carrier → ℝ :=
  fun t => f (T.sigma t)

end TimeScale

theorem theorem_1_60 (T : TimeScale) :
    (∀ f : T.carrier → ℝ, Continuous f → T.RDContinuous f) ∧
    (∀ f : T.carrier → ℝ, T.RDContinuous f → T.Regulated f) ∧
    T.RDContinuous (fun t => (T.sigma t : ℝ)) ∧
    (∀ f : T.carrier → ℝ,
      (T.Regulated f → T.Regulated (T.fSigma f)) ∧
      (T.RDContinuous f → T.RDContinuous (T.fSigma f))) ∧
    (∀ (f : ℝ → ℝ) (g : T.carrier → ℝ), Continuous f →
      (T.Regulated g → T.Regulated (f ∘ g)) ∧
      (T.RDContinuous g → T.RDContinuous (f ∘ g))) := by
  sorry
```

Compiler feedback sent back to the model:

```
error at line 9, col 6:
failed to synthesize instance of type class
  Decidable (∃ s, ↑t < ↑s)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 14, col 6:
failed to synthesize instance of type class
  Decidable (∃ s, ↑s < ↑t)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 27, col 25:
unexpected token '>'; expected ':' or term

error at line 30, col 25:
unexpected token '<'; expected ':' or term
```

- loogle `TimeScale` → (no hits) · error: unknown identifier 'TimeScale'

- leansearch `time scale forward jump operator sigma rd-continuous regulated` → `fwdDiff_aux.fwdDiffₗ`, `StieltjesFunction.id`, `StieltjesFunction.right_continuous'`, `ODE.FunSpace.continuous_compProj`, `IsForwardInvariant`, `MeasureTheory.Filtration.instIsRightContinuousRightCont`, `StieltjesFunction.toFun`, `StieltjesFunction` (dropped 2)

- loogle `IsClosed csInf_mem` → `IsClosed.isOpen_compl`, `IsClosed.mk`, `isClosed_univ`, `isClosed_const`, `isClosed_empty`, `IsClosed.isLocallyClosed`, `IsOpen.isClosed_compl`, `isClosed_compl_iff`

- loogle `sInf_mem closure` → (no hits) · error: Unknown identifier `sInf_mem`

- loogle `isClosed_iff_clusterPt` → `isClosed_iff_clusterPt`

- loogle `csInf_mem` → `csInf_mem`

- loogle `sInf ∈ closure` → (no hits)

- leansearch `infimum of nonempty subset of real numbers belongs to closure` → `sInf_mem_closure`, `csInf_mem_closure`, `IsGLB.mem_closure`, `sSup_mem_closure`, `IsClosed.sInf_mem`, `IsLUB.mem_closure`, `IsClosed.csInf_mem`, `subset_infClosure`

</details>

<details>
<summary>attempt 2</summary>

```lean
structure TimeScale where
  carrier : Set ℝ
  isClosed : IsClosed carrier
  nonempty : carrier.Nonempty
  sigma : carrier → carrier
  rho : carrier → carrier
  sigma_spec : ∀ t : carrier,
    (sigma t : ℝ) = by
      classical
      exact if h : ∃ s : carrier, (t : ℝ) < (s : ℝ) then
        sInf {x : ℝ | x ∈ carrier ∧ (t : ℝ) < x}
      else (t : ℝ)
  rho_spec : ∀ t : carrier,
    (rho t : ℝ) = by
      classical
      exact if h : ∃ s : carrier, (s : ℝ) < (t : ℝ) then
        sSup {x : ℝ | x ∈ carrier ∧ x < (t : ℝ)}
      else (t : ℝ)

namespace TimeScale

def RightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

def LeftDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.rho t = t

def RightLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Tendsto f (nhdsWithin t (Set.Ioi t)) (𝓝 l)

def LeftLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Tendsto f (nhdsWithin t (Set.Iio t)) (𝓝 l)

def Regulated (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → RightLimitExists T f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def RDContinuous (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → ContinuousAt f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def fSigma (T : TimeScale) (f : T.carrier → ℝ) : T.carrier → ℝ :=
  fun t => f (T.sigma t)

end TimeScale

theorem theorem_1_60 (T : TimeScale) :
    (∀ f : T.carrier → ℝ, Continuous f → T.RDContinuous f) ∧
    (∀ f : T.carrier → ℝ, T.RDContinuous f → T.Regulated f) ∧
    T.RDContinuous (fun t => (T.sigma t : ℝ)) ∧
    (∀ f : T.carrier → ℝ,
      (T.Regulated f → T.Regulated (T.fSigma f)) ∧
      (T.RDContinuous f → T.RDContinuous (T.fSigma f))) ∧
    (∀ (f : ℝ → ℝ) (g : T.carrier → ℝ), Continuous f →
      (T.Regulated g → T.Regulated (f ∘ g)) ∧
      (T.RDContinuous g → T.RDContinuous (f ∘ g))) := by
  sorry
```

Compiler feedback sent back to the model:

```
error at line 29, col 11:
Unknown identifier `Tendsto`

error at line 32, col 11:
Unknown identifier `Tendsto`
```

</details>

<details>
<summary>attempt 3</summary>

```lean
structure TimeScale where
  carrier : Set ℝ
  isClosed : IsClosed carrier
  nonempty : carrier.Nonempty
  sigma : carrier → carrier
  rho : carrier → carrier
  sigma_spec : ∀ t : carrier,
    (sigma t : ℝ) = by
      classical
      exact if h : ∃ s : carrier, (t : ℝ) < (s : ℝ) then
        sInf {x : ℝ | x ∈ carrier ∧ (t : ℝ) < x}
      else (t : ℝ)
  rho_spec : ∀ t : carrier,
    (rho t : ℝ) = by
      classical
      exact if h : ∃ s : carrier, (s : ℝ) < (t : ℝ) then
        sSup {x : ℝ | x ∈ carrier ∧ x < (t : ℝ)}
      else (t : ℝ)

namespace TimeScale

def RightDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.sigma t = t

def LeftDense (T : TimeScale) (t : T.carrier) : Prop :=
  T.rho t = t

def RightLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Filter.Tendsto f (nhdsWithin t (Set.Ioi t)) (nhds l)

def LeftLimitExists (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ l : ℝ, Filter.Tendsto f (nhdsWithin t (Set.Iio t)) (nhds l)

def Regulated (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → RightLimitExists T f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def RDContinuous (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, T.RightDense t → ContinuousAt f t) ∧
  (∀ t : T.carrier, T.LeftDense t → LeftLimitExists T f t)

def fSigma (T : TimeScale) (f : T.carrier → ℝ) : T.carrier → ℝ :=
  fun t => f (T.sigma t)

end TimeScale

theorem theorem_1_60 (T : TimeScale) :
    (∀ f : T.carrier → ℝ, Continuous f → T.RDContinuous f) ∧
    (∀ f : T.carrier → ℝ, T.RDContinuous f → T.Regulated f) ∧
    T.RDContinuous (fun t => (T.sigma t : ℝ)) ∧
    (∀ f : T.carrier → ℝ,
      (T.Regulated f → T.Regulated (T.fSigma f)) ∧
      (T.RDContinuous f → T.RDContinuous (T.fSigma f))) ∧
    (∀ (f : ℝ → ℝ) (g : T.carrier → ℝ), Continuous f →
      (T.Regulated g → T.Regulated (f ∘ g)) ∧
      (T.RDContinuous g → T.RDContinuous (f ∘ g))) := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 10, col 15:
Variable name `h` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 16, col 15:
Variable name `h` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 47, col 8:
declaration uses `sorry`
```

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace TimeScale

/-- Theorem 1.60: continuity, rd-continuity, regulated functions, the jump
operator, and composition. -/
theorem continuous_rdContinuous_regulated_jump_and_composition (T : TimeScale) :
    (∀ f : T.carrier → ℝ, Continuous f → IsRdContinuous T f) ∧
    (∀ f : T.carrier → ℝ, IsRdContinuous T f → IsRegulated T f) ∧
    IsRdContinuous T (fun t : T.carrier => (T.sigma t : ℝ)) ∧
    (∀ f : T.carrier → ℝ,
      (IsRegulated T f →
        IsRegulated T (fun t : T.carrier => f (T.sigma t))) ∧
      (IsRdContinuous T f →
        IsRdContinuous T (fun t : T.carrier => f (T.sigma t)))) ∧
    (∀ (f : ℝ → ℝ) (g : T.carrier → ℝ), Continuous f →
      (IsRegulated T g →
        IsRegulated T (fun t : T.carrier => f (g t))) ∧
      (IsRdContinuous T g →
        IsRdContinuous T (fun t : T.carrier => f (g t)))) := by
  sorry

end TimeScale
```

CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Translation

Let $\mathbb{T}$ be a time scale, with forward jump operator $\sigma:\mathbb{T}\to\mathbb{T}$. The following holds:

1. **Continuous implies rd-continuous.** For every function $f:\mathbb{T}\to\mathbb{R}$, if $f$ is continuous, then $f$ is rd-continuous on $\mathbb{T}$.

2. **Rd-continuous implies regulated.** For every function $f:\mathbb{T}\to\mathbb{R}$, if $f$ is rd-continuous on $\mathbb{T}$, then $f$ is regulated on $\mathbb{T}$.

3. **The jump operator is rd-continuous.** The map $t\mapsto\sigma(t)$, viewed as a real-valued function $\mathbb{T}\to\mathbb{R}$, is rd-continuous on $\mathbb{T}$.

4. **Composition with the jump operator.** For every $f:\mathbb{T}\to\mathbb{R}$:
   - (a) if $f$ is regulated on $\mathbb{T}$, then $f\circ\sigma$ is regulated on $\mathbb{T}$;
   - (b) if $f$ is rd-continuous on $\mathbb{T}$, then $f\circ\sigma$ is rd-continuous on $\mathbb{T}$.

5. **Composition with a continuous outer function.** For every continuous $f:\mathbb{R}\to\mathbb{R}$ and every $g:\mathbb{T}\to\mathbb{R}$:
   - (a) if $g$ is regulated on $\mathbb{T}$, then $f\circ g$ is regulated on $\mathbb{T}$;
   - (b) if $g$ is rd-continuous on $\mathbb{T}$, then $f\circ g$ is rd-continuous on $\mathbb{T}$.

The statement is the conjunction of items 1–5. It is labeled Theorem 1.60 and is proved in the source as a combined result on continuity, rd-continuity, regulated functions, the jump operator, and composition.

## Notes on the standard meanings

The Lean declaration does not define `IsRdContinuous`, `IsRegulated`, or `σ`, so the translation uses the standard definitions from time scale calculus:

- **Forward jump:** $\sigma(t)=\inf\{s\in\mathbb{T}: s>t\}$, with $\sigma(t)=t$ if $t$ is maximal in $\mathbb{T}$.
- **Rd-continuous:** $f$ is continuous at every right-dense point of $\mathbb{T}$, and the left-sided limit $\lim_{s\to t^-} f(s)$ exists and is finite at every left-dense point of $\mathbb{T}$.
- **Regulated:** $f$ has finite left-sided limits at every left-dense point and finite right-sided limits at every right-dense point of $\mathbb{T}$.

Under these definitions, item 4(a) is the statement that regulated functions are closed under precomposition with $\sigma$, and item 5 uses global continuity of $f$ on $\mathbb{R}$, since the Lean hypothesis is `Continuous f` with `f : ℝ → ℝ`.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

The two statements match item by item. Items 1–3 correspond directly to (i)–(iii). Item 4 splits (iv) into its regulated and rd-continuous cases, with $f^\sigma = f\circ\sigma$. Item 5 splits (v) into its two cases. The one point that could look like a mismatch is that item 5 takes $f:\mathbb{R}\to\mathbb{R}$, while Statement A writes $f$ as a function on $\mathbb{T}$. I read this as the intended setting: as I recall, Bohner–Peterson state the result with $f:\mathbb{R}\to\mathbb{R}$, and $f\circ g$ only makes sense for $g:\mathbb{T}\to\mathbb{R}$ if $f$ is defined on the range of $g$. I am relying on that recollection rather than checking the source.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Theorem 1.60: continuity, rd-continuity, regulated functions, the jump
operator, and composition. -/
theorem continuous_rdContinuous_regulated_jump_and_composition (T : TimeScale) :
    (∀ f : T.carrier → ℝ, Continuous f → IsRdContinuous T f) ∧
    (∀ f : T.carrier → ℝ, IsRdContinuous T f → IsRegulated T f) ∧
    IsRdContinuous T (fun t : T.carrier => (T.sigma t : ℝ)) ∧
    (∀ f : T.carrier → ℝ,
      (IsRegulated T f →
        IsRegulated T (fun t : T.carrier => f (T.sigma t))) ∧
      (IsRdContinuous T f →
        IsRdContinuous T (fun t : T.carrier => f (T.sigma t)))) ∧
    (∀ (f : ℝ → ℝ) (g : T.carrier → ℝ), Continuous f →
      (IsRegulated T g →
        IsRegulated T (fun t : T.carrier => f (g t))) ∧
      (IsRdContinuous T g →
        IsRdContinuous T (fun t : T.carrier => f (g t)))) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -256, col 8:
declaration uses `sorry`

warning at line -171, col 8:
declaration uses `sorry`

warning at line -148, col 8:
declaration uses `sorry`

warning at line -125, col 8:
declaration uses `sorry`

warning at line 5, col 8:
declaration uses `sorry`
```

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **Semantic-Type** |
| outcome as logged | Partial Structural | semantic_type |
| status / stop reason | success / success | success / success |
| attempts | skeleton 1, goals 4 (4 solved) | 2 |
| cost | $0.14956 | $0.07454 |

### Whole-proof run

Final check (the accepted file with `#print axioms`):

| field | value |
|---|---|
| compiles | ✘ |
| uses sorry | ✘ |
| axioms | — |
| errors (distinct) | Unknown constant `continuous_rd_continuous_properties` |

```lean
lemma le_sigma (T : TimeScale) (t : T.carrier) :
    (t : ℝ) ≤ (T.sigma t : ℝ) := by
  unfold sigma
  split_ifs with h
  · exact le_csInf h (by
      intro b hb
      exact le_of_lt hb.2)
  · exact le_rfl

lemma sigma_le_of_mem (T : TimeScale) (t : T.carrier) {u : ℝ}
    (hu : u ∈ T.carrier) (htu : (t : ℝ) < u) :
    (T.sigma t : ℝ) ≤ u := by
  unfold sigma
  split_ifs with h
  · apply csInf_le
    · exact ⟨(t : ℝ), by
        rintro x ⟨_, hx⟩
        exact le_of_lt hx⟩
    · exact ⟨hu, htu⟩
  · exact False.elim (h ⟨u, ⟨hu, htu⟩⟩)

lemma exists_gt_lt_of_rightDense (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) {ε : ℝ} (hε : 0 < ε) :
    ∃ u : T.carrier, (t : ℝ) < (u : ℝ) ∧ (u : ℝ) < (t : ℝ) + ε := by
  have hSne : (T.carrier ∩ Set.Ioi (t : ℝ)).Nonempty := by
    by_contra h
    have hle : ∀ u ∈ T.carrier, (u : ℝ) ≤ (t : ℝ) := by
      intro u hu
      by_contra hlt
      have htu : (t : ℝ) < (u : ℝ) := not_le.mp hlt
      exact h ⟨u, ⟨hu, htu⟩⟩
    have hsup : sSup T.carrier ≤ (t : ℝ) := csSup_le T.nonempty_carrier hle
    exact not_lt_of_ge hsup ht.1
  have hσ : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) = (t : ℝ) := by
    have hval : ((T.sigma t : T.carrier) : ℝ) = (t : ℝ) :=
      congrArg Subtype.val ht.2
    simpa [sigma, hSne] using hval
  have hbdd : BddBelow (T.carrier ∩ Set.Ioi (t : ℝ)) :=
    ⟨(t : ℝ), by
      rintro x ⟨_, hx⟩
      exact le_of_lt hx⟩
  have hlt : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) < (t : ℝ) + ε := by
    rw [hσ]
    linarith
  obtain ⟨u, hu, hult⟩ := (csInf_lt_iff hbdd hSne).mp hlt
  exact ⟨⟨u, hu.1⟩, hu.2, hult⟩

lemma exists_lt_gt_of_leftDense (T : TimeScale) {t : T.carrier}
    (ht : LeftDense T t) {s : ℝ} (hst : s < (t : ℝ)) :
    ∃ u : T.carrier, s < (u : ℝ) ∧ (u : ℝ) < (t : ℝ) := by
  have hSne : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra h
    have hle : ∀ u ∈ T.carrier, (t : ℝ) ≤ (u : ℝ) := by
      intro u hu
      by_contra hlt
      have hut : (u : ℝ) < (t : ℝ) := not_le.mp hlt
      exact h ⟨u, ⟨hu, hut⟩⟩
    have hinf : (t : ℝ) ≤ sInf T.carrier := le_csInf T.nonempty_carrier hle
    exact not_lt_of_ge hinf ht.1
  have hρ : sSup (T.carrier ∩ Set.Iio (t : ℝ)) = (t : ℝ) := by
    have hval : ((T.rho t : T.carrier) : ℝ) = (t : ℝ) :=
      congrArg Subtype.val ht.2
    simpa [rho, hSne] using hval
  have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
    ⟨(t : ℝ), by
      rintro x ⟨_, hx⟩
      exact le_of_lt hx⟩
  have hlt : s < sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    rw [hρ]
    exact hst
  have hex : ∃ u ∈ T.carrier ∩ Set.Iio (t : ℝ), s < u := by
    by_contra h
    have hle : ∀ u ∈ T.carrier ∩ Set.Iio (t : ℝ), u ≤ s := by
      intro u hu
      by_contra hle
      have hsu : s < u := not_le.mp hle
      exact h ⟨u, hu, hsu⟩
    have hsup : sSup (T.carrier ∩ Set.Iio (t : ℝ)) ≤ s := csSup_le hSne hle
    exact not_lt_of_ge hsup hlt
  obtain ⟨u, hu, hsu⟩ := hex
  exact ⟨⟨u, hu.1⟩, hsu, hu.2⟩

lemma sigma_lt_of_leftDense (T : TimeScale) {t s : T.carrier}
    (ht : LeftDense T t) (hst : (s : ℝ) < (t : ℝ)) :
    (T.sigma s : ℝ) < (t : ℝ) := by
  obtain ⟨u, hsu, hut⟩ := exists_lt_gt_of_leftDense T ht hst
  exact lt_of_le_of_lt (T.sigma_le_of_mem s u.2 hsu) hut

lemma tendsto_sigma_real_nhdsWithin_Iio (T : TimeScale) (t : T.carrier) :
    Filter.Tendsto (fun s : T.carrier => (T.sigma s : ℝ))
      (nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)})
      (nhds (t : ℝ)) := by
  refine tendsto_order.2 ⟨?_, ?_⟩
  · intro b hb
    have hmem : {s : T.carrier | b < (s : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Ioi.preimage continuous_subtype_val) hb
    have hmem' : {s : T.carrier | b < (s : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)} :=
      mem_nhdsWithin_of_mem_nhds hmem
    filter_upwards [hmem'] with s hs
    exact lt_of_lt_of_le hs (T.le_sigma s)
  · intro b hb
    have hmem : {s : T.carrier | (s : ℝ) < (t : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)} := self_mem_nhdsWithin
    filter_upwards [hmem] with s hs
    exact lt_of_le_of_lt (T.sigma_le_of_mem s t.2 hs) hb

lemma tendsto_sigma_real_nhdsWithin_Ioi (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    Filter.Tendsto (fun s : T.carrier => (T.sigma s : ℝ))
      (nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)})
      (nhds (t : ℝ)) := by
  refine tendsto_order.2 ⟨?_, ?_⟩
  · intro b hb
    have hmem : {s : T.carrier | (t : ℝ) < (s : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)} := self_mem_nhdsWithin
    filter_upwards [hmem] with s hs
    exact lt_of_lt_of_le (lt_trans hb hs) (T.le_sigma s)
  · intro b hb
    obtain ⟨u, htu, hub⟩ :=
      exists_gt_lt_of_rightDense T ht (by linarith : 0 < b - (t : ℝ))
    have hub' : (u : ℝ) < b := by linarith
    have hmem : {s : T.carrier | (s : ℝ) < (u : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Iio.preimage continuous_subtype_val) htu
    have hmem' : {s : T.carrier | (s : ℝ) < (u : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)} :=
      mem_nhdsWithin_of_mem_nhds hmem
    filter_upwards [hmem'] with s hs
    exact lt_of_le_of_lt (T.sigma_le_of_mem s u.2 hs) hub'

lemma tendsto_sigma_nhdsWithin_Ioi (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    Filter.Tendsto (fun s : T.carrier => T.sigma s)
      (nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)})
      (nhdsWithin t {u : T.carrier | (t : ℝ) < (u : ℝ)}) := by
  rw [tendsto_nhdsWithin_iff]
  constructor
  · exact (tendsto_subtype_rng).mpr (tendsto_sigma_real_nhdsWithin_Ioi T ht)
  · filter_upwards [self_mem_nhdsWithin] with s hs
    exact lt_of_lt_of_le hs (T.le_sigma s)

lemma tendsto_sigma_nhdsWithin_Iio (T : TimeScale) {t : T.carrier}
    (ht : LeftDense T t) :
    Filter.Tendsto (fun s : T.carrier => T.sigma s)
      (nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)})
      (nhdsWithin t {u : T.carrier | (u : ℝ) < (t : ℝ)}) := by
  rw [tendsto_nhdsWithin_iff]
  constructor
  · exact (tendsto_subtype_rng).mpr (tendsto_sigma_real_nhdsWithin_Iio T t)
  · filter_upwards [self_mem_nhdsWithin] with s hs
    exact T.sigma_lt_of_leftDense ht hs

lemma continuousAt_sigma_of_rightDense (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    ContinuousAt (fun s : T.carrier => T.sigma s) t := by
  change Filter.Tendsto (fun s : T.carrier => T.sigma s) (nhds t) (nhds (T.sigma t))
  rw [ht.2]
  apply (tendsto_subtype_rng).mpr
  refine tendsto_order.2 ⟨?_, ?_⟩
  · intro b hb
    have hmem : {s : T.carrier | b < (s : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Ioi.preimage continuous_subtype_val) hb
    filter_upwards [hmem] with s hs
    exact lt_of_lt_of_le hs (T.le_sigma s)
  · intro b hb
    obtain ⟨u, htu, hub⟩ :=
      exists_gt_lt_of_rightDense T ht (by linarith : 0 < b - (t : ℝ))
    have hub' : (u : ℝ) < b := by linarith
    have hmem : {s : T.carrier | (s : ℝ) < (u : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Iio.preimage continuous_subtype_val) htu
    filter_upwards [hmem] with s hs
    exact lt_of_le_of_lt (T.sigma_le_of_mem s u.2 hs) hub'

lemma continuousAt_sigma_real_of_rightDense (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    ContinuousAt (fun s : T.carrier => (T.sigma s : ℝ)) t := by
  simpa [Function.comp_def] using
    (continuous_subtype_val.continuousAt.comp (continuousAt_sigma_of_rightDense T ht))

theorem continuous_rd_continuous_properties
    (T : TimeScale) (f : T.carrier → ℝ) :
    (Continuous f → IsRdContinuous T f) ∧
    (IsRdContinuous T f → IsRegulated T f) ∧
    IsRdContinuous T (fun t : T.carrier => (T.sigma t : ℝ)) ∧
    (IsRegulated T f → IsRegulated T (fun t : T.carrier => f (T.sigma t))) ∧
    (IsRdContinuous T f → IsRdContinuous T (fun t : T.carrier => f (T.sigma t))) ∧
    (∀ F : ℝ → ℝ, Continuous F →
      ∀ g : T.carrier → ℝ,
        (IsRegulated T g → IsRegulated T (fun t : T.carrier => F (g t))) ∧
        (IsRdContinuous T g → IsRdContinuous T (fun t : T.carrier => F (g t)))) := by
  constructor
  · intro hf
    exact ⟨fun t _ => hf.continuousAt,
      fun t _ => ⟨f t, hf.continuousAt.mono_left nhdsWithin_le_nhds⟩⟩
  constructor
  · intro hf
    exact ⟨fun t ht => ⟨f t, (hf.1 t ht).mono_left nhdsWithin_le_nhds⟩,
      fun t ht => hf.2 t ht⟩
  constructor
  · exact ⟨fun t ht => continuousAt_sigma_real_of_rightDense T ht,
      fun t ht => ⟨(t : ℝ), tendsto_sigma_real_nhdsWithin_Iio T t⟩⟩
  constructor
  · intro hf
    constructor
    · intro t ht
      obtain ⟨L, hL⟩ := hf.1 t ht
      exact ⟨L, hL.comp (tendsto_sigma_nhdsWithin_Ioi T ht)⟩
    · intro t ht
      obtain ⟨L, hL⟩ := hf.2 t ht
      exact ⟨L, hL.comp (tendsto_sigma_nhdsWithin_Iio T ht)⟩
  constructor
  · intro hf
    constructor
    · intro t ht
      have hfcont : ContinuousAt f t := hf.1 t ht
      have hσcont : ContinuousAt (fun s : T.carrier => T.sigma s) t :=
        continuousAt_sigma_of_rightDense T ht
      have hfcont' : ContinuousAt f (T.sigma t) := by
        simpa [ht.2] using hfcont
      simpa [Function.comp_def] using hfcont'.comp hσcont
    · intro t ht
      obtain ⟨L, hL⟩ := hf.2 t ht
      exact ⟨L, hL.comp (tendsto_sigma_nhdsWithin_Iio T ht)⟩
  · intro F hF g
    constructor
    · intro hg
      constructor
      · intro t ht
        obtain ⟨L, hL⟩ := hg.1 t ht
        exact ⟨F L, by
          simpa [Function.comp_def] using hF.continuousAt.tendsto.comp hL⟩
      · intro t ht
        obtain ⟨L, hL⟩ := hg.2 t ht
        exact ⟨F L, by
          simpa [Function.comp_def] using hF.continuousAt.tendsto.comp hL⟩
    · intro hg
      constructor
      · intro t ht
        have hgcont : ContinuousAt g t := hg.1 t ht
        simpa [Function.comp_def] using hF.continuousAt.comp hgcont
      · intro t ht
        obtain ⟨L, hL⟩ := hg.2 t ht
        exact ⟨F L, by
          simpa [Function.comp_def] using hF.continuousAt.tendsto.comp hL⟩

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Function expected at ×4; Unknown identifier `Tendsto`; Application type mismatch: The argument ×3 | 8 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
lemma le_sigma (T : TimeScale) (t : T.carrier) :
    (t : ℝ) ≤ (T.sigma t : ℝ) := by
  unfold sigma
  split_ifs with h
  · exact le_csInf h (by
      intro b hb
      exact le_of_lt hb.2)
  · exact le_rfl

lemma sigma_le_of_mem (T : TimeScale) (t : T.carrier) {u : ℝ}
    (hu : u ∈ T.carrier) (htu : (t : ℝ) < u) :
    (T.sigma t : ℝ) ≤ u := by
  unfold sigma
  split_ifs with h
  · apply csInf_le
    · exact ⟨(t : ℝ), by
        rintro x ⟨_, hx⟩
        exact le_of_lt hx⟩
    · exact ⟨hu, htu⟩
  · exact False.elim (h ⟨u, ⟨hu, htu⟩⟩)

lemma exists_gt_lt_of_rightDense (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) {ε : ℝ} (hε : 0 < ε) :
    ∃ u : T.carrier, (t : ℝ) < (u : ℝ) ∧ (u : ℝ) < (t : ℝ) + ε := by
  have hSne : (T.carrier ∩ Set.Ioi (t : ℝ)).Nonempty := by
    by_contra h
    have hle : ∀ u ∈ T.carrier, (u : ℝ) ≤ (t : ℝ) := by
      intro u hu
      by_contra hlt
      have htu : (t : ℝ) < (u : ℝ) := not_le.mp hlt
      exact h ⟨u, ⟨hu, htu⟩⟩
    have hsup : sSup T.carrier ≤ (t : ℝ) := csSup_le T.nonempty_carrier hle
    exact not_lt_of_ge hsup ht.1
  have hσ : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) = (t : ℝ) := by
    have hval : ((T.sigma t : T.carrier) : ℝ) = (t : ℝ) :=
      congrArg Subtype.val ht.2
    simpa [sigma, hSne] using hval
  have hbdd : BddBelow (T.carrier ∩ Set.Ioi (t : ℝ)) :=
    ⟨(t : ℝ), by
      rintro x ⟨_, hx⟩
      exact le_of_lt hx⟩
  have hlt : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) < (t : ℝ) + ε := by
    rw [hσ]
    linarith
  obtain ⟨u, hu, hult⟩ := (csInf_lt_iff hbdd hSne).mp hlt
  exact ⟨⟨u, hu.1⟩, hu.2, hult⟩

lemma exists_lt_gt_of_leftDense (T : TimeScale) {t : T.carrier}
    (ht : LeftDense T t) {s : ℝ} (hst : s < (t : ℝ)) :
    ∃ u : T.carrier, s < (u : ℝ) ∧ (u : ℝ) < (t : ℝ) := by
  have hSne : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra h
    have hle : ∀ u ∈ T.carrier, (t : ℝ) ≤ (u : ℝ) := by
      intro u hu
      by_contra hlt
      have hut : (u : ℝ) < (t : ℝ) := not_le.mp hlt
      exact h ⟨u, ⟨hu, hut⟩⟩
    have hinf : (t : ℝ) ≤ sInf T.carrier := le_csInf T.nonempty_carrier hle
    exact not_lt_of_ge hinf ht.1
  have hρ : sSup (T.carrier ∩ Set.Iio (t : ℝ)) = (t : ℝ) := by
    have hval : ((T.rho t : T.carrier) : ℝ) = (t : ℝ) :=
      congrArg Subtype.val ht.2
    simpa [rho, hSne] using hval
  have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
    ⟨(t : ℝ), by
      rintro x ⟨_, hx⟩
      exact le_of_lt hx⟩
  have hlt : s < sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    rw [hρ]
    exact hst
  have hex : ∃ u ∈ T.carrier ∩ Set.Iio (t : ℝ), s < u := by
    by_contra h
    have hle : ∀ u ∈ T.carrier ∩ Set.Iio (t : ℝ), u ≤ s := by
      intro u hu
      by_contra hle
      have hsu : s < u := not_le.mp hle
      exact h ⟨u, hu, hsu⟩
    have hsup : sSup (T.carrier ∩ Set.Iio (t : ℝ)) ≤ s := csSup_le hSne hle
    exact not_lt_of_ge hsup hlt
  obtain ⟨u, hu, hsu⟩ := hex
  exact ⟨⟨u, hu.1⟩, hsu, hu.2⟩

lemma sigma_lt_of_leftDense (T : TimeScale) {t s : T.carrier}
    (ht : LeftDense T t) (hst : (s : ℝ) < (t : ℝ)) :
    (T.sigma s : ℝ) < (t : ℝ) := by
  obtain ⟨u, hsu, hut⟩ := exists_lt_gt_of_leftDense T ht hst
  exact lt_of_le_of_lt (T.sigma_le_of_mem s u.2 hsu) hut

lemma tendsto_sigma_real_nhdsWithin_Iio (T : TimeScale) (t : T.carrier) :
    Tendsto (fun s : T.carrier => (T.sigma s : ℝ))
      (nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)})
      (nhds (t : ℝ)) := by
  refine tendsto_order.2 ⟨?_, ?_⟩
  · intro b hb
    have hmem : {s : T.carrier | b < (s : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Ioi.preimage continuous_subtype_val) hb
    have hmem' : {s : T.carrier | b < (s : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)} :=
      mem_nhdsWithin_of_mem_nhds hmem
    filter_upwards [hmem'] with s hs
    exact lt_of_lt_of_le hs (T.le_sigma s)
  · intro b hb
    have hmem : {s : T.carrier | (s : ℝ) < (t : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)} := self_mem_nhdsWithin
    filter_upwards [hmem] with s hs
    exact lt_of_le_of_lt (T.sigma_le_of_mem s t.2 hs) hb

lemma tendsto_sigma_real_nhdsWithin_Ioi (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    Tendsto (fun s : T.carrier => (T.sigma s : ℝ))
      (nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)})
      (nhds (t : ℝ)) := by
  refine tendsto_order.2 ⟨?_, ?_⟩
  · intro b hb
    have hmem : {s : T.carrier | (t : ℝ) < (s : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)} := self_mem_nhdsWithin
    filter_upwards [hmem] with s hs
    exact lt_of_lt_of_le (lt_trans hb hs) (T.le_sigma s)
  · intro b hb
    obtain ⟨u, htu, hub⟩ :=
      exists_gt_lt_of_rightDense T ht (by linarith : 0 < b - (t : ℝ))
    have hub' : (u : ℝ) < b := by linarith
    have hmem : {s : T.carrier | (s : ℝ) < (u : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Iio.preimage continuous_subtype_val) htu
    have hmem' : {s : T.carrier | (s : ℝ) < (u : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)} :=
      mem_nhdsWithin_of_mem_nhds hmem
    filter_upwards [hmem'] with s hs
    exact lt_of_le_of_lt (T.sigma_le_of_mem s u.2 hs) hub'

lemma tendsto_sigma_nhdsWithin_Ioi (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    Tendsto (fun s : T.carrier => T.sigma s)
      (nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)})
      (nhdsWithin t {u : T.carrier | (t : ℝ) < (u : ℝ)}) := by
  rw [tendsto_nhdsWithin_iff]
  constructor
  · exact (tendsto_subtype_rng).mpr (tendsto_sigma_real_nhdsWithin_Ioi T ht)
  · filter_upwards [self_mem_nhdsWithin] with s hs
    exact lt_of_lt_of_le hs (T.le_sigma s)

lemma tendsto_sigma_nhdsWithin_Iio (T : TimeScale) {t : T.carrier}
    (ht : LeftDense T t) :
    Tendsto (fun s : T.carrier => T.sigma s)
      (nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)})
      (nhdsWithin t {u : T.carrier | (u : ℝ) < (t : ℝ)}) := by
  rw [tendsto_nhdsWithin_iff]
  constructor
  · exact (tendsto_subtype_rng).mpr (tendsto_sigma_real_nhdsWithin_Iio T t)
  · filter_upwards [self_mem_nhdsWithin] with s hs
    exact T.sigma_lt_of_leftDense ht hs

lemma continuousAt_sigma_of_rightDense (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    ContinuousAt (fun s : T.carrier => T.sigma s) t := by
  change Tendsto (fun s : T.carrier => T.sigma s) (nhds t) (nhds (T.sigma t))
  rw [ht.2]
  apply (tendsto_subtype_rng).mpr
  refine tendsto_order.2 ⟨?_, ?_⟩
  · intro b hb
    have hmem : {s : T.carrier | b < (s : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Ioi.preimage continuous_subtype_val) hb
    filter_upwards [hmem] with s hs
    exact lt_of_lt_of_le hs (T.le_sigma s)
  · intro b hb
    obtain ⟨u, htu, hub⟩ :=
      exists_gt_lt_of_rightDense T ht (by linarith : 0 < b - (t : ℝ))
    have hub' : (u : ℝ) < b := by linarith
    have hmem : {s : T.carrier | (s : ℝ) < (u : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Iio.preimage continuous_subtype_val) htu
    filter_upwards [hmem] with s hs
    exact lt_of_le_of_lt (T.sigma_le_of_mem s u.2 hs) hub'

lemma continuousAt_sigma_real_of_rightDense (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    ContinuousAt (fun s : T.carrier => (T.sigma s : ℝ)) t := by
  simpa [Function.comp_def] using
    (continuous_subtype_val.continuousAt.comp (continuousAt_sigma_of_rightDense T ht))

theorem continuous_rd_continuous_properties
    (T : TimeScale) (f : T.carrier → ℝ) :
    (Continuous f → IsRdContinuous T f) ∧
    (IsRdContinuous T f → IsRegulated T f) ∧
    IsRdContinuous T (fun t : T.carrier => (T.sigma t : ℝ)) ∧
    (IsRegulated T f → IsRegulated T (fun t : T.carrier => f (T.sigma t))) ∧
    (IsRdContinuous T f → IsRdContinuous T (fun t : T.carrier => f (T.sigma t))) ∧
    (∀ F : ℝ → ℝ, Continuous F →
      ∀ g : T.carrier → ℝ,
        (IsRegulated T g → IsRegulated T (fun t : T.carrier => F (g t))) ∧
        (IsRdContinuous T g → IsRdContinuous T (fun t : T.carrier => F (g t)))) := by
  constructor
  · intro hf
    exact ⟨fun t _ => hf.continuousAt,
      fun t _ => ⟨f t, hf.continuousAt.mono_left nhdsWithin_le_nhds⟩⟩
  constructor
  · intro hf
    exact ⟨fun t ht => ⟨f t, (hf.1 t ht).mono_left nhdsWithin_le_nhds⟩,
      fun t ht => hf.2 t ht⟩
  constructor
  · exact ⟨fun t ht => continuousAt_sigma_real_of_rightDense T ht,
      fun t ht => ⟨(t : ℝ), tendsto_sigma_real_nhdsWithin_Iio T t⟩⟩
  constructor
  · intro hf
    constructor
    · intro t ht
      obtain ⟨L, hL⟩ := hf.1 t ht
      exact ⟨L, hL.comp (tendsto_sigma_nhdsWithin_Ioi T ht)⟩
    · intro t ht
      obtain ⟨L, hL⟩ := hf.2 t ht
      exact ⟨L, hL.comp (tendsto_sigma_nhdsWithin_Iio T ht)⟩
  constructor
  · intro hf
    constructor
    · intro t ht
      have hfcont : ContinuousAt f t := hf.1 t ht
      have hσcont : ContinuousAt (fun s : T.carrier => T.sigma s) t :=
        continuousAt_sigma_of_rightDense T ht
      have hfcont' : ContinuousAt f (T.sigma t) := by
        simpa [ht.2] using hfcont
      simpa [Function.comp_def] using hfcont'.comp hσcont
    · intro t ht
      obtain ⟨L, hL⟩ := hf.2 t ht
      exact ⟨L, hL.comp (tendsto_sigma_nhdsWithin_Iio T ht)⟩
  · intro F hF g
    constructor
    · intro hg
      constructor
      · intro t ht
        obtain ⟨L, hL⟩ := hg.1 t ht
        exact ⟨F L, by
          simpa [Function.comp_def] using hF.continuousAt.comp hL⟩
      · intro t ht
        obtain ⟨L, hL⟩ := hg.2 t ht
        exact ⟨F L, by
          simpa [Function.comp_def] using hF.continuousAt.comp hL⟩
    · intro hg
      constructor
      · intro t ht
        have hgcont : ContinuousAt g t := hg.1 t ht
        simpa [Function.comp_def] using hF.continuousAt.comp hgcont
      · intro t ht
        obtain ⟨L, hL⟩ := hg.2 t ht
        exact ⟨F L, by
          simpa [Function.comp_def] using hF.continuousAt.comp hL⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
error at line 90, col 4:
Function expected at
  Tendsto
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (fun s : T.carrier => (T.sigma s : ℝ))

Hint: The identifier `Tendsto` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 110, col 4:
Function expected at
  Tendsto
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (fun s : T.carrier => (T.sigma s : ℝ))

Hint: The identifier `Tendsto` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 133, col 4:
Function expected at
  Tendsto
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (fun s : T.carrier => T.sigma s)

Hint: The identifier `Tendsto` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 144, col 4:
Function expected at
  Tendsto
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (fun s : T.carrier => T.sigma s)

Hint: The identifier `Tendsto` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 156, col 9:
Unknown identifier `Tendsto`

error at line 231, col 63:
Application type mismatch: The argument
  hL
has type
  Filter.Tendsto g (nhdsWithin t {s | ↑t < ↑s}) (nhds L)
but is expected to have type
  ContinuousAt ?m.299 ?m.300
in the application
  ContinuousAt.comp (Continuous.continuousAt hF) hL

error at line 235, col 63:
Application type mismatch: The argument
  hL
has type
  Filter.Tendsto g (nhdsWithin t {s | ↑s < ↑t}) (nhds L)
but is expected to have type
  ContinuousAt ?m.340 ?m.341
in the application
  ContinuousAt.comp (Continuous.continuousAt hF) hL

error at line 244, col 63:
Application type mismatch: The argument
  hL
has type
  Filter.Tendsto g (nhdsWithin t {s | ↑s < ↑t}) (nhds L)
but is expected to have type
  ContinuousAt ?m.420 ?m.421
in the application
  ContinuousAt.comp (Continuous.continuousAt hF) hL
```

- loogle `le_csInf` → `le_csInf`

- loogle `csInf_le` → `csInf_le`

- loogle `csInf_lt_iff` → `csInf_lt_iff`

- loogle `lt_csInf_iff` → (no hits) · error: unknown identifier 'lt_csInf_iff'

- loogle `csSup_lt_iff` → (no hits) · error: unknown identifier 'csSup_lt_iff'

- loogle `lt_csSup` → (no hits) · error: unknown identifier 'lt_csSup'

- loogle `csSup_le` → `csSup_le`

- loogle `le_csSup` → `le_csSup`

</details>

<details>
<summary>attempt 2</summary>

```lean
lemma le_sigma (T : TimeScale) (t : T.carrier) :
    (t : ℝ) ≤ (T.sigma t : ℝ) := by
  unfold sigma
  split_ifs with h
  · exact le_csInf h (by
      intro b hb
      exact le_of_lt hb.2)
  · exact le_rfl

lemma sigma_le_of_mem (T : TimeScale) (t : T.carrier) {u : ℝ}
    (hu : u ∈ T.carrier) (htu : (t : ℝ) < u) :
    (T.sigma t : ℝ) ≤ u := by
  unfold sigma
  split_ifs with h
  · apply csInf_le
    · exact ⟨(t : ℝ), by
        rintro x ⟨_, hx⟩
        exact le_of_lt hx⟩
    · exact ⟨hu, htu⟩
  · exact False.elim (h ⟨u, ⟨hu, htu⟩⟩)

lemma exists_gt_lt_of_rightDense (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) {ε : ℝ} (hε : 0 < ε) :
    ∃ u : T.carrier, (t : ℝ) < (u : ℝ) ∧ (u : ℝ) < (t : ℝ) + ε := by
  have hSne : (T.carrier ∩ Set.Ioi (t : ℝ)).Nonempty := by
    by_contra h
    have hle : ∀ u ∈ T.carrier, (u : ℝ) ≤ (t : ℝ) := by
      intro u hu
      by_contra hlt
      have htu : (t : ℝ) < (u : ℝ) := not_le.mp hlt
      exact h ⟨u, ⟨hu, htu⟩⟩
    have hsup : sSup T.carrier ≤ (t : ℝ) := csSup_le T.nonempty_carrier hle
    exact not_lt_of_ge hsup ht.1
  have hσ : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) = (t : ℝ) := by
    have hval : ((T.sigma t : T.carrier) : ℝ) = (t : ℝ) :=
      congrArg Subtype.val ht.2
    simpa [sigma, hSne] using hval
  have hbdd : BddBelow (T.carrier ∩ Set.Ioi (t : ℝ)) :=
    ⟨(t : ℝ), by
      rintro x ⟨_, hx⟩
      exact le_of_lt hx⟩
  have hlt : sInf (T.carrier ∩ Set.Ioi (t : ℝ)) < (t : ℝ) + ε := by
    rw [hσ]
    linarith
  obtain ⟨u, hu, hult⟩ := (csInf_lt_iff hbdd hSne).mp hlt
  exact ⟨⟨u, hu.1⟩, hu.2, hult⟩

lemma exists_lt_gt_of_leftDense (T : TimeScale) {t : T.carrier}
    (ht : LeftDense T t) {s : ℝ} (hst : s < (t : ℝ)) :
    ∃ u : T.carrier, s < (u : ℝ) ∧ (u : ℝ) < (t : ℝ) := by
  have hSne : (T.carrier ∩ Set.Iio (t : ℝ)).Nonempty := by
    by_contra h
    have hle : ∀ u ∈ T.carrier, (t : ℝ) ≤ (u : ℝ) := by
      intro u hu
      by_contra hlt
      have hut : (u : ℝ) < (t : ℝ) := not_le.mp hlt
      exact h ⟨u, ⟨hu, hut⟩⟩
    have hinf : (t : ℝ) ≤ sInf T.carrier := le_csInf T.nonempty_carrier hle
    exact not_lt_of_ge hinf ht.1
  have hρ : sSup (T.carrier ∩ Set.Iio (t : ℝ)) = (t : ℝ) := by
    have hval : ((T.rho t : T.carrier) : ℝ) = (t : ℝ) :=
      congrArg Subtype.val ht.2
    simpa [rho, hSne] using hval
  have hbdd : BddAbove (T.carrier ∩ Set.Iio (t : ℝ)) :=
    ⟨(t : ℝ), by
      rintro x ⟨_, hx⟩
      exact le_of_lt hx⟩
  have hlt : s < sSup (T.carrier ∩ Set.Iio (t : ℝ)) := by
    rw [hρ]
    exact hst
  have hex : ∃ u ∈ T.carrier ∩ Set.Iio (t : ℝ), s < u := by
    by_contra h
    have hle : ∀ u ∈ T.carrier ∩ Set.Iio (t : ℝ), u ≤ s := by
      intro u hu
      by_contra hle
      have hsu : s < u := not_le.mp hle
      exact h ⟨u, hu, hsu⟩
    have hsup : sSup (T.carrier ∩ Set.Iio (t : ℝ)) ≤ s := csSup_le hSne hle
    exact not_lt_of_ge hsup hlt
  obtain ⟨u, hu, hsu⟩ := hex
  exact ⟨⟨u, hu.1⟩, hsu, hu.2⟩

lemma sigma_lt_of_leftDense (T : TimeScale) {t s : T.carrier}
    (ht : LeftDense T t) (hst : (s : ℝ) < (t : ℝ)) :
    (T.sigma s : ℝ) < (t : ℝ) := by
  obtain ⟨u, hsu, hut⟩ := exists_lt_gt_of_leftDense T ht hst
  exact lt_of_le_of_lt (T.sigma_le_of_mem s u.2 hsu) hut

lemma tendsto_sigma_real_nhdsWithin_Iio (T : TimeScale) (t : T.carrier) :
    Filter.Tendsto (fun s : T.carrier => (T.sigma s : ℝ))
      (nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)})
      (nhds (t : ℝ)) := by
  refine tendsto_order.2 ⟨?_, ?_⟩
  · intro b hb
    have hmem : {s : T.carrier | b < (s : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Ioi.preimage continuous_subtype_val) hb
    have hmem' : {s : T.carrier | b < (s : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)} :=
      mem_nhdsWithin_of_mem_nhds hmem
    filter_upwards [hmem'] with s hs
    exact lt_of_lt_of_le hs (T.le_sigma s)
  · intro b hb
    have hmem : {s : T.carrier | (s : ℝ) < (t : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)} := self_mem_nhdsWithin
    filter_upwards [hmem] with s hs
    exact lt_of_le_of_lt (T.sigma_le_of_mem s t.2 hs) hb

lemma tendsto_sigma_real_nhdsWithin_Ioi (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    Filter.Tendsto (fun s : T.carrier => (T.sigma s : ℝ))
      (nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)})
      (nhds (t : ℝ)) := by
  refine tendsto_order.2 ⟨?_, ?_⟩
  · intro b hb
    have hmem : {s : T.carrier | (t : ℝ) < (s : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)} := self_mem_nhdsWithin
    filter_upwards [hmem] with s hs
    exact lt_of_lt_of_le (lt_trans hb hs) (T.le_sigma s)
  · intro b hb
    obtain ⟨u, htu, hub⟩ :=
      exists_gt_lt_of_rightDense T ht (by linarith : 0 < b - (t : ℝ))
    have hub' : (u : ℝ) < b := by linarith
    have hmem : {s : T.carrier | (s : ℝ) < (u : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Iio.preimage continuous_subtype_val) htu
    have hmem' : {s : T.carrier | (s : ℝ) < (u : ℝ)} ∈
        nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)} :=
      mem_nhdsWithin_of_mem_nhds hmem
    filter_upwards [hmem'] with s hs
    exact lt_of_le_of_lt (T.sigma_le_of_mem s u.2 hs) hub'

lemma tendsto_sigma_nhdsWithin_Ioi (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    Filter.Tendsto (fun s : T.carrier => T.sigma s)
      (nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)})
      (nhdsWithin t {u : T.carrier | (t : ℝ) < (u : ℝ)}) := by
  rw [tendsto_nhdsWithin_iff]
  constructor
  · exact (tendsto_subtype_rng).mpr (tendsto_sigma_real_nhdsWithin_Ioi T ht)
  · filter_upwards [self_mem_nhdsWithin] with s hs
    exact lt_of_lt_of_le hs (T.le_sigma s)

lemma tendsto_sigma_nhdsWithin_Iio (T : TimeScale) {t : T.carrier}
    (ht : LeftDense T t) :
    Filter.Tendsto (fun s : T.carrier => T.sigma s)
      (nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)})
      (nhdsWithin t {u : T.carrier | (u : ℝ) < (t : ℝ)}) := by
  rw [tendsto_nhdsWithin_iff]
  constructor
  · exact (tendsto_subtype_rng).mpr (tendsto_sigma_real_nhdsWithin_Iio T t)
  · filter_upwards [self_mem_nhdsWithin] with s hs
    exact T.sigma_lt_of_leftDense ht hs

lemma continuousAt_sigma_of_rightDense (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    ContinuousAt (fun s : T.carrier => T.sigma s) t := by
  change Filter.Tendsto (fun s : T.carrier => T.sigma s) (nhds t) (nhds (T.sigma t))
  rw [ht.2]
  apply (tendsto_subtype_rng).mpr
  refine tendsto_order.2 ⟨?_, ?_⟩
  · intro b hb
    have hmem : {s : T.carrier | b < (s : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Ioi.preimage continuous_subtype_val) hb
    filter_upwards [hmem] with s hs
    exact lt_of_lt_of_le hs (T.le_sigma s)
  · intro b hb
    obtain ⟨u, htu, hub⟩ :=
      exists_gt_lt_of_rightDense T ht (by linarith : 0 < b - (t : ℝ))
    have hub' : (u : ℝ) < b := by linarith
    have hmem : {s : T.carrier | (s : ℝ) < (u : ℝ)} ∈ nhds t := by
      exact IsOpen.mem_nhds (isOpen_Iio.preimage continuous_subtype_val) htu
    filter_upwards [hmem] with s hs
    exact lt_of_le_of_lt (T.sigma_le_of_mem s u.2 hs) hub'

lemma continuousAt_sigma_real_of_rightDense (T : TimeScale) {t : T.carrier}
    (ht : RightDense T t) :
    ContinuousAt (fun s : T.carrier => (T.sigma s : ℝ)) t := by
  simpa [Function.comp_def] using
    (continuous_subtype_val.continuousAt.comp (continuousAt_sigma_of_rightDense T ht))

theorem continuous_rd_continuous_properties
    (T : TimeScale) (f : T.carrier → ℝ) :
    (Continuous f → IsRdContinuous T f) ∧
    (IsRdContinuous T f → IsRegulated T f) ∧
    IsRdContinuous T (fun t : T.carrier => (T.sigma t : ℝ)) ∧
    (IsRegulated T f → IsRegulated T (fun t : T.carrier => f (T.sigma t))) ∧
    (IsRdContinuous T f → IsRdContinuous T (fun t : T.carrier => f (T.sigma t))) ∧
    (∀ F : ℝ → ℝ, Continuous F →
      ∀ g : T.carrier → ℝ,
        (IsRegulated T g → IsRegulated T (fun t : T.carrier => F (g t))) ∧
        (IsRdContinuous T g → IsRdContinuous T (fun t : T.carrier => F (g t)))) := by
  constructor
  · intro hf
    exact ⟨fun t _ => hf.continuousAt,
      fun t _ => ⟨f t, hf.continuousAt.mono_left nhdsWithin_le_nhds⟩⟩
  constructor
  · intro hf
    exact ⟨fun t ht => ⟨f t, (hf.1 t ht).mono_left nhdsWithin_le_nhds⟩,
      fun t ht => hf.2 t ht⟩
  constructor
  · exact ⟨fun t ht => continuousAt_sigma_real_of_rightDense T ht,
      fun t ht => ⟨(t : ℝ), tendsto_sigma_real_nhdsWithin_Iio T t⟩⟩
  constructor
  · intro hf
    constructor
    · intro t ht
      obtain ⟨L, hL⟩ := hf.1 t ht
      exact ⟨L, hL.comp (tendsto_sigma_nhdsWithin_Ioi T ht)⟩
    · intro t ht
      obtain ⟨L, hL⟩ := hf.2 t ht
      exact ⟨L, hL.comp (tendsto_sigma_nhdsWithin_Iio T ht)⟩
  constructor
  · intro hf
    constructor
    · intro t ht
      have hfcont : ContinuousAt f t := hf.1 t ht
      have hσcont : ContinuousAt (fun s : T.carrier => T.sigma s) t :=
        continuousAt_sigma_of_rightDense T ht
      have hfcont' : ContinuousAt f (T.sigma t) := by
        simpa [ht.2] using hfcont
      simpa [Function.comp_def] using hfcont'.comp hσcont
    · intro t ht
      obtain ⟨L, hL⟩ := hf.2 t ht
      exact ⟨L, hL.comp (tendsto_sigma_nhdsWithin_Iio T ht)⟩
  · intro F hF g
    constructor
    · intro hg
      constructor
      · intro t ht
        obtain ⟨L, hL⟩ := hg.1 t ht
        exact ⟨F L, by
          simpa [Function.comp_def] using hF.continuousAt.tendsto.comp hL⟩
      · intro t ht
        obtain ⟨L, hL⟩ := hg.2 t ht
        exact ⟨F L, by
          simpa [Function.comp_def] using hF.continuousAt.tendsto.comp hL⟩
    · intro hg
      constructor
      · intro t ht
        have hgcont : ContinuousAt g t := hg.1 t ht
        simpa [Function.comp_def] using hF.continuousAt.comp hgcont
      · intro t ht
        obtain ⟨L, hL⟩ := hg.2 t ht
        exact ⟨F L, by
          simpa [Function.comp_def] using hF.continuousAt.tendsto.comp hL⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -258, col 8:
declaration uses `sorry`

warning at line -173, col 8:
declaration uses `sorry`

warning at line -150, col 8:
declaration uses `sorry`

warning at line -127, col 8:
declaration uses `sorry`
```

</details>
