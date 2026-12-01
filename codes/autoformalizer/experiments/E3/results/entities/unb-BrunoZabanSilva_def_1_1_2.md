# unb-BrunoZabanSilva_def_1_1_2

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | definition |
| dependency depth | 1 |
| PDF page / label / title | 18 / 1.1.2 / — |
| section | 1.1 Trees and their automorphisms |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✘ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | buildable |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
An automorphism of the tree $\mathcal{T}_{m}$ is a graph bijection that preserves vertex incidence. The set of all such automorphisms is a group with respect to function composition, and will be denoted by $\mathcal{A}_{m}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$m$ is a positive integer.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-BrunoZabanSilva_def_1_1_1](unb-BrunoZabanSilva_def_1_1_1.md) |
| statement or proof depends on | [unb-BrunoZabanSilva_def_1_1_1](unb-BrunoZabanSilva_def_1_1_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**buildable**: The automorphism group of a graph/tree can be built using Mathlib's relation isomorphism group (e.g., RelIso.instGroup or SimpleGraph isomorphism/automorphism machinery), though the specific notation A_m for T_m is not pre-existing.

LeanSearch top hits: `RelIso.instGroup`, `CategoryTheory.Aut.inhabited`, `CategoryTheory.Aut`, `CategoryTheory.Aut.instGroup`, `MulAut.instInhabited`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00756 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- An automorphism of the one-rooted `m`-regular tree: a bijection of the vertex set
which preserves the directed edge relation. -/
abbrev Automorphism (m : ℕ+) : Type :=
  (graph m).Adj ≃r (graph m).Adj

/-- The automorphism group of the one-rooted `m`-regular tree, denoted `𝒜_m` in the source.
Its group structure is the usual one on relation isomorphisms. -/
abbrev AutomorphismGroup (m : ℕ+) : Type :=
  Automorphism m

/-- An automorphism preserves directed adjacency in both directions. -/
theorem automorphism_adj_iff (m : ℕ+) (f : Automorphism m) (u v : Vertex m) :
    (graph m).Adj (f u) (f v) ↔ (graph m).Adj u v :=
  f.map_rel_iff

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
**Translation**

Let $m$ be a positive integer, and let $T_m$ denote the one-rooted $m$-regular tree, viewed as a directed graph with vertex set $V_m$ and directed edge relation $E_m \subseteq V_m \times V_m$. Write $E_m(u,v)$ for "there is a directed edge from $u$ to $v$."

**Definitions.**

- **Automorphism.** An automorphism of $T_m$ is a bijection $f : V_m \to V_m$ such that for all $u, v \in V_m$,
$$E_m(u,v) \iff E_m(f(u), f(v)).$$
In Lean, this is the type `(graph m).Adj ≃r (graph m).Adj`, i.e. a relation isomorphism of $(V_m, E_m)$ with itself. Note that the condition is a biconditional, so $f$ preserves and reflects edges.

- **Automorphism group.** $\mathcal{A}_m$ is the set of all automorphisms of $T_m$, equipped with the usual group structure of relation isomorphisms: the operation is composition, the identity is the identity map, and the inverse of $f$ is its inverse bijection. (The Lean `AutomorphismGroup m` is an abbreviation for the same type `Automorphism m`.)

**Theorem (`automorphism_adj_iff`).** Let $m$ be a positive integer, let $f \in \mathcal{A}_m$ be an automorphism of $T_m$, and let $u, v \in V_m$. Then
$$E_m(f(u), f(v)) \iff E_m(u, v).$$

The proof in Lean is just the defining property of a relation isomorphism (`f.map_rel_iff`), so the statement restates the definition of automorphism for an arbitrary element $f$ and pair of vertices $u, v$. No hypotheses beyond $m : \mathbb{N}^+$, $f$, $u$, and $v$ are assumed.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

Statement A asserts that the set of automorphisms forms a group under composition. Statement B does not assert this. Its theorem is only the edge-preservation-and-reflection biconditional, which is the definition of an automorphism, and it says nothing about closure, identity, or inverses. The two statements have different conclusions, so the issue is not a missing or extra hypothesis, nor a merely weaker version of the same claim.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- An automorphism of the one-rooted `m`-regular tree: a bijection of the vertex set
which preserves the directed edge relation. -/
abbrev Automorphism (m : ℕ+) : Type :=
  (graph m).Adj ≃r (graph m).Adj

/-- The automorphism group of the one-rooted `m`-regular tree, denoted `𝒜_m` in the source.
Its group structure is the usual one on relation isomorphisms. -/
abbrev AutomorphismGroup (m : ℕ+) : Type :=
  Automorphism m

/-- An automorphism preserves directed adjacency in both directions. -/
theorem automorphism_adj_iff (m : ℕ+) (f : Automorphism m) (u v : Vertex m) :
    (graph m).Adj (f u) (f v) ↔ (graph m).Adj u v :=
  f.map_rel_iff

end OneRootedMRegularTree
```

- loogle `Digraph` → `Digraph`, `Digraph.completeDigraph`, `Digraph.emptyDigraph`, `Digraph.completeAtomicBooleanAlgebra`, `Digraph.distribLattice`, `Digraph.infSet`, `Digraph.instCompl`, `Digraph.instInhabited`

- loogle `Digraph.Iso` → (no hits) · error: unknown identifier 'Digraph.Iso'

- leansearch `automorphism of a directed graph preserving adjacency` → `SimpleGraph.Iso.map_adj_iff`, `SimpleGraph.Iso.apply_mem_neighborSet_iff`, `SimpleGraph.Iso`, `SimpleGraph.Hom.map_adj`, `Digraph.Adj`, `SimpleGraph.Hom`, `SimpleGraph.Iso.comap`, `SimpleGraph.Iso.mapNeighborSet`

- loogle `RelIso` → `RelIso`, `RelIso.refl`, `RelIso.instInhabited`, `RelIso.Simps.apply`, `RelIso.Simps.symm_apply`, `RelIso.instEquivLike`, `RelIso.instFunLike`, `RelIso.toEquiv`

- loogle `Relation.Iso` → (no hits) · error: unknown identifier 'Relation.Iso'

- loogle `Digraph.instGroup` → (no hits) · error: unknown identifier 'Digraph.instGroup'

- leansearch `directed graph isomorphism relation preserving bijection` → `SimpleGraph.Iso`, `SimpleGraph.Iso.map`, `SimpleGraph.Iso.comap`, `RelIso.bijective`, `SimpleGraph.Iso.comap_apply`, `SimpleGraph.Iso.mapNeighborSet`, `SimpleGraph.Iso.toCopy`, `RelIso`

- loogle `RelIso.instGroup` → `RelIso.instGroup`, `RelIso.one_def`, `RelIso.apply_inv_self`, `RelIso.inv_apply_self`, `RelIso.coe_one`, `RelIso.one_apply`, `RelIso.mul_def`, `RelIso.mul_apply` (dropped 2)

</details>
