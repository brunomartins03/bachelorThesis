# unb-BrunoZabanSilva_def_1_1_5

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | definition |
| dependency depth | 2 |
| PDF page / label / title | 21 / 1.1.5 / — |
| section | 1.1 Trees and their automorphisms |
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
| Mathlib gap | buildable |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Given $\alpha=\left(\alpha_{1}, \alpha_{2}, \ldots, \alpha_{m}\right) \sigma(\alpha) \in \mathcal{A}_{m}$, the set of states of $\alpha$ is defined recursively by

$$
Q(\alpha)=\{\alpha\} \cup Q\left(\alpha_{1}\right) \cup \ldots \cup Q\left(\alpha_{m}\right) .
$$
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$m$ denotes a positive integer.
For $\alpha\in\mathcal{A}_m$, write $\alpha=(\alpha_1,\ldots,\alpha_m)\sigma(\alpha)$ with $\alpha_i\in\mathcal{A}_m$ and $\sigma(\alpha)$ the induced permutation on the first level.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md), [unb-BrunoZabanSilva_def_1_1_1](unb-BrunoZabanSilva_def_1_1_1.md) |
| statement or proof depends on | [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md), [unb-BrunoZabanSilva_def_1_1_1](unb-BrunoZabanSilva_def_1_1_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**buildable**: The recursive set of states is a simple finite-union recursion over a tuple/tree, definable using existing Finset/List recursion, but no exact Mathlib declaration exists.

LeanSearch top hits: `Lean.Export.State`, `Mathlib.Tactic.AtomM.State`, `Turing.TM2.stmts₁`, `Mathlib.Notation3.MatchState`, `εNFA.εClosure`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01644 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- `γ` is a direct component (section) of the automorphism `β`.

Concretely, for some first-level vertex `y`, the automorphism `β` sends the subtree
rooted at `y` to the subtree rooted at `z`, and `γ` is the induced automorphism
after deleting the first letter.  Thus this is the formal version of the decomposition
`β = (β₁, …, βₘ) σ(β)`. -/
def IsComponent {m : ℕ+} (β γ : Automorphism m) : Prop :=
  ∃ y z : Fin m.val, ∀ u : Vertex m, β (y :: u) = z :: γ u

/-- The recursive closure defining the states of an automorphism.

This is the least set containing `α` and closed under passing to direct components,
i.e. the formal counterpart of
`Q(α) = {α} ∪ Q(α₁) ∪ ⋯ ∪ Q(αₘ)`. -/
inductive InStates {m : ℕ+} (α : Automorphism m) : Automorphism m → Prop
  | base : InStates α α
  | child {β γ : Automorphism m} (hβ : InStates α β) (hγ : IsComponent β γ) :
      InStates α γ

/-- The set of states `Q(α)` of an automorphism `α`. -/
def states {m : ℕ+} (α : Automorphism m) : Set (Automorphism m) :=
  {β | InStates α β}

@[simp] theorem mem_states_self {m : ℕ+} (α : Automorphism m) : α ∈ states α :=
  InStates.base

theorem mem_states_child {m : ℕ+} {α β γ : Automorphism m}
    (hβ : β ∈ states α) (hγ : IsComponent β γ) : γ ∈ states α :=
  InStates.child hβ hγ

/-- Pointwise form of the recursive equation for the set of states. -/
theorem mem_states_iff {m : ℕ+} {α γ : Automorphism m} :
    γ ∈ states α ↔
      γ = α ∨ ∃ β : Automorphism m, β ∈ states α ∧ IsComponent β γ := by
  constructor
  · intro h
    cases h with
    | base => exact Or.inl rfl
    | child hβ hγ => exact Or.inr ⟨_, hβ, hγ⟩
  · rintro (rfl | ⟨β, hβ, hγ⟩)
    · exact InStates.base
    · exact InStates.child hβ hγ

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Setting

Let $m \ge 1$ be a positive integer, and let $X = \{0, 1, \dots, m-1\}$ be the alphabet. A vertex $u \in \mathrm{Vertex}\ m$ is a finite word over $X$, and for $y \in X$ the expression $y{::}u$ denotes the word obtained by prepending the letter $y$ to $u$. An automorphism $\beta \in \mathrm{Automorphism}\ m$ is an automorphism of the one-rooted $m$-regular tree, acting on vertices. Write $\beta(u)$ for the image of $u$ under $\beta$.

## Definitions

**`IsComponent β γ`.** For automorphisms $\beta, \gamma$ of the tree, $\mathrm{IsComponent}(\beta,\gamma)$ holds if and only if there exist letters $y, z \in X$ such that
$$\forall u \in \mathrm{Vertex}\ m,\qquad \beta(yu) = z\,\gamma(u).$$

**`InStates α β`.** For a fixed automorphism $\alpha$, `InStates α` is the inductive predicate on automorphisms generated by two rules:

- **(base)** $\mathrm{InStates}(\alpha, \alpha)$.
- **(child)** If $\mathrm{InStates}(\alpha, \beta)$ and $\mathrm{IsComponent}(\beta, \gamma)$, then $\mathrm{InStates}(\alpha, \gamma)$.

So $\mathrm{InStates}(\alpha,\cdot)$ is the least predicate containing $\alpha$ and closed under passing to components.

**`states α`.** For an automorphism $\alpha$,
$$Q(\alpha) := \mathrm{states}\ \alpha = \{\beta \in \mathrm{Automorphism}\ m \mid \mathrm{InStates}(\alpha, \beta)\}.$$
This is the set of states of $\alpha$, i.e. the smallest set containing $\alpha$ and closed under taking components.

## Theorems

**`mem_states_self`.** For every $\alpha \in \mathrm{Automorphism}\ m$,
$$\alpha \in Q(\alpha).$$

**`mem_states_child`.** For all $\alpha, \beta, \gamma \in \mathrm{Automorphism}\ m$, if $\beta \in Q(\alpha)$ and $\mathrm{IsComponent}(\beta, \gamma)$, then $\gamma \in Q(\alpha)$.

**`mem_states_iff`** (pointwise form of the recursive equation). For all $\alpha, \gamma \in \mathrm{Automorphism}\ m$,
$$\gamma \in Q(\alpha) \iff \Big(\gamma = \alpha \;\lor\; \exists \beta \in \mathrm{Automorphism}\ m,\ \big(\beta \in Q(\alpha) \land \mathrm{IsComponent}(\beta,\gamma)\big)\Big).$$

In the notation of the docstring, this is $Q(\alpha) = \{\alpha\} \cup \bigcup_{\beta \in Q(\alpha)} \{\text{components of } \beta\}$, where the components of $\beta$ are the $\gamma$ with $\mathrm{IsComponent}(\beta,\gamma)$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements define the set of states of α as the closure of {α} under taking sections. In B, the components of β are the γ with β(yu) = z·γ(u) for some letters y, z. Since z is forced to be the first letter of β(y), each y gives exactly one component, namely the section β|_y, which is the same as the sections α_i in A. The recursive union in A and the least-closed-set definition with the pointwise `mem_states_iff` in B describe the same set.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- `γ` is a direct component (section) of the automorphism `β`.

Concretely, for some first-level vertex `y`, the automorphism `β` sends the subtree
rooted at `y` to the subtree rooted at `z`, and `γ` is the induced automorphism
after deleting the first letter.  Thus this is the formal version of the decomposition
`β = (β₁, …, βₘ) σ(β)`. -/
def IsComponent {m : ℕ+} (β γ : Automorphism m) : Prop :=
  ∃ y z : Fin m.val, ∀ u : Vertex m, β (y :: u) = z :: γ u

/-- The recursive closure defining the states of an automorphism.

This is the least set containing `α` and closed under passing to direct components,
i.e. the formal counterpart of
`Q(α) = {α} ∪ Q(α₁) ∪ ⋯ ∪ Q(αₘ)`. -/
inductive InStates {m : ℕ+} (α : Automorphism m) : Automorphism m → Prop
  | base : InStates α α
  | child {β γ : Automorphism m} (hβ : InStates α β) (hγ : IsComponent β γ) :
      InStates α γ

/-- The set of states `Q(α)` of an automorphism `α`. -/
def states {m : ℕ+} (α : Automorphism m) : Set (Automorphism m) :=
  {β | InStates α β}

@[simp] theorem mem_states_self {m : ℕ+} (α : Automorphism m) : α ∈ states α :=
  InStates.base

theorem mem_states_child {m : ℕ+} {α β γ : Automorphism m}
    (hβ : β ∈ states α) (hγ : IsComponent β γ) : γ ∈ states α :=
  InStates.child hβ hγ

/-- Pointwise form of the recursive equation for the set of states. -/
theorem mem_states_iff {m : ℕ+} {α γ : Automorphism m} :
    γ ∈ states α ↔
      γ = α ∨ ∃ β : Automorphism m, β ∈ states α ∧ IsComponent β γ := by
  constructor
  · intro h
    cases h with
    | base => exact Or.inl rfl
    | child hβ hγ => exact Or.inr ⟨_, hβ, hγ⟩
  · rintro (rfl | ⟨β, hβ, hγ⟩)
    · exact InStates.base
    · exact InStates.child hβ hγ

end OneRootedMRegularTree
```

- loogle `RelIso` → `RelIso`, `RelIso.refl`, `RelIso.instInhabited`, `RelIso.Simps.apply`, `RelIso.Simps.symm_apply`, `RelIso.instEquivLike`, `RelIso.instFunLike`, `RelIso.toEquiv`

- loogle `Digraph` → `Digraph`, `Digraph.completeDigraph`, `Digraph.emptyDigraph`, `Digraph.completeAtomicBooleanAlgebra`, `Digraph.distribLattice`, `Digraph.infSet`, `Digraph.instCompl`, `Digraph.instInhabited`

- leansearch `relation isomorphism map_rel_iff apply symm trans` → `RelIso.map_rel_iff`, `RelIso.map_rel_iff'`, `RelIso`, `RelIso.instRelHomClass`, `RelIso.Simps.apply`, `RelHom.noConfusion`, `RelIso.casesOn`, `RelIso.apply_eq_iff_eq_symm_apply` (dropped 1)

- loogle `List.dropLast` → `List.dropLast`, `List.dropLast_nil`, `List.dropLast_singleton`, `List.length_dropLast_cons`, `List.dropLast_cons_cons`, `List.dropLast_cons₂`, `List.tail_reverse`, `List.dropLast_cons_self_replicate`

- loogle `List.getLast` → `List.getLast`, `List.getLast_mem`, `List.getLast?_eq_getLast`, `List.getLast?_eq_some_getLast`, `List.getLast_mem_getLast?`, `List.getLast_replicate`, `List.getLast_singleton`, `List.getLast_eq_head_reverse`

- loogle `List.exists_append_of_ne_nil` → (no hits) · error: unknown identifier 'List.exists_append_of_ne_nil'

- loogle `List.append_eq_singleton` → (no hits) · error: unknown identifier 'List.append_eq_singleton'

- loogle `List.dropLast_append_getLast` → `List.dropLast_append_getLast`

</details>
