# unb-BrunoZabanSilva_def_1_1_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | definition |
| dependency depth | 0 |
| PDF page / label / title | 17 / 1.1.1 / — |
| section | 1.1 Trees and their automorphisms |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (weaker conclusion) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | buildable |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | — |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
The one-rooted m-regular tree is the graph $\mathcal{T}_{m}=\left(V\left(\mathcal{T}_{m}\right), E\left(\mathcal{T}_{m}\right)\right)$, where $V\left(\mathcal{T}_{m}\right)=\mathcal{M}$ and for an ordered pair $(u, v)$, we have that $(u, v) \in E\left(\mathcal{T}_{m}\right)$ if and only if $v=u y$, for some $y \in Y, u, v \in \mathcal{M}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$m$ is a positive integer.
$Y$ is the set $\{0, \ldots, m-1\}$.
$\mathcal{M}$ is the semigroup of all finite words on the alphabet $Y$, with concatenation as operation and the empty word as identity.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | — |
| statement or proof depends on | — |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**buildable**: Mathlib has SimpleGraph, IsTree, IsRegularOfDegree, RootedTree, and free-monoid/list infrastructure, so this specific graph can be defined and its tree/regularity properties proved even though no exact named declaration exists.

LeanSearch top hits: `SimpleGraph.IsRegularOfDegree`, `RootedTree`, `SimpleGraph.IsTree.isBipartite`, `SimpleGraph.IsSRGWith.regular`, `SimpleGraph.IsTree.card_edgeFinset`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01171 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- The vertex set of the one-rooted `m`-regular tree: finite words on `Fin m`. -/
abbrev Vertex (m : ℕ+) : Type := List (Fin (m.val))

/-- The directed edge relation: `(u, v)` is an edge iff `v = u ++ [y]` for some `y : Fin m`. -/
def edge (m : ℕ+) (u v : Vertex m) : Prop :=
  ∃ y : Fin (m.val), v = u ++ [y]

/-- The one-rooted `m`-regular tree, as a directed graph. -/
def graph (m : ℕ+) : Digraph (Vertex m) :=
  Digraph.mk (edge m)

@[simp] theorem graph_adj (m : ℕ+) (u v : Vertex m) :
    (graph m).Adj u v ↔ edge m u v :=
  Iff.rfl

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: weaker conclusion

Lean back-translated to English by Haiku:

```markdown
**Translation**

Let $m$ be a positive integer ($m \in \mathbb{N}_{+}$). Write $[m] = \{0, 1, \dots, m-1\}$ for the set with $m$ elements (`Fin m.val`).

- **Vertices.** The vertex set $V_m$ is the set of all finite lists (finite words, including the empty list) whose letters lie in $[m]$.

- **Edges.** For vertices $u, v \in V_m$, the relation $\mathrm{edge}_m(u, v)$ holds iff there exists a letter $y \in [m]$ such that $v = u \cdot y$, where $u \cdot y$ denotes $u$ with the single letter $y$ appended at the end.

- **Graph.** $\mathrm{graph}_m$ is the directed graph (digraph) with vertex set $V_m$ whose adjacency relation is $\mathrm{edge}_m$. That is, $u \to v$ is an arc iff $\mathrm{edge}_m(u, v)$.

- **Theorem `graph_adj`.** For every positive integer $m$ and all vertices $u, v \in V_m$, we have
$$\mathrm{Adj}_{\mathrm{graph}_m}(u, v) \iff \mathrm{edge}_m(u, v).$$
This is true by definition (the adjacency relation of $\mathrm{graph}_m$ is $\mathrm{edge}_m$ by construction), so the proof is the identity equivalence. The statement is tagged as a simplification lemma.

**Remarks on the content**

- The arcs are directed: each arc goes from a word $u$ to a word $u \cdot y$ obtained by appending one letter. So each vertex has exactly $m$ out-neighbours $u \cdot 0, \dots, u \cdot (m-1)$, and the empty word is a root from which every vertex is reached by a unique directed path. The name "one-rooted $m$-regular tree" refers to this structure, with the out-degree $m$ described in the directed sense.
- No hypotheses beyond $m \geq 1$ (encoded by the type `ℕ+`) are imposed.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "weaker conclusion"}
```

Statement A defines the one-rooted m-regular tree, a graph on words over an m-letter alphabet with arcs u → uy. Statement B has the same vertices and arcs, but its formal content is only the tautology that adjacency equals edge_m by construction. It does not carry the tree-structure content that A is describing, so its conclusion is weaker than A's.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 7 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- The vertex set of the one-rooted `m`-regular tree: finite words on `Fin m`. -/
abbrev Vertex (m : ℕ+) : Type := List (Fin (m.val))

/-- The directed edge relation: `(u, v)` is an edge iff `v = u ++ [y]` for some `y : Fin m`. -/
def edge (m : ℕ+) (u v : Vertex m) : Prop :=
  ∃ y : Fin (m.val), v = u ++ [y]

/-- The one-rooted `m`-regular tree, as a directed graph. -/
def graph (m : ℕ+) : Digraph (Vertex m) :=
  Digraph.mk (edge m)

@[simp] theorem graph_adj (m : ℕ+) (u v : Vertex m) :
    (graph m).Adj u v ↔ edge m u v :=
  Iff.rfl

end OneRootedMRegularTree
```

- loogle `Fin PNat` → (no hits) · error: Application type mismatch: The argument
  ℕ+
has type
  Type
of sort `Type 1` but is expected to have type
  ℕ
of sort `Type` in the application
  Fin ℕ+

- loogle `Quiver` → `Quiver`, `Quiver.IsThin`, `Quiver.emptyQuiver`, `Quiver.Hom`, `Quiver.mk`, `Quiver.opposite`, `Quiver.Hom.op`, `Quiver.Hom.opEquiv` (dropped 2)

- loogle `Digraph` → `Digraph`, `Digraph.completeDigraph`, `Digraph.emptyDigraph`, `Digraph.completeAtomicBooleanAlgebra`, `Digraph.distribLattice`, `Digraph.infSet`, `Digraph.instCompl`, `Digraph.instInhabited`

- loogle `PLift` → `PLift`, `PLift.down`, `PLift.up`, `PLift.up_down`, `Lean.Data.AC.Context.comm`, `Lean.Data.AC.Context.idem`, `Lean.Data.AC.Variable.mk`, `Lean.Data.AC.Variable.neutral` (dropped 2)

- loogle `Digraph.Adj` → `Digraph.Adj`, `Digraph.adj_injective`, `Digraph.ext`, `Digraph.Bot.adjDecidable`, `Digraph.Compl.adjDecidable`, `Digraph.Top.adjDecidable`, `Digraph.adj_inj`, `Digraph.ext_iff`

- loogle `Digraph.mk` → `Digraph.mk`

- loogle `Digraph.edgeSet` → (no hits) · error: unknown identifier 'Digraph.edgeSet'

</details>
