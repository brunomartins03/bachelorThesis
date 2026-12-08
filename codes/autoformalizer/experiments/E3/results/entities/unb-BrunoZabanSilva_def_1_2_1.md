# unb-BrunoZabanSilva_def_1_2_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | definition |
| dependency depth | 2 |
| PDF page / label / title | 21 / 1.2.1 / — |
| section | 1.2 Some Important Subgroups |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✔** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | buildable |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $G$ be a subgroup of $\mathcal{A}_{m}$. Then we define

$$
\begin{gathered}
\operatorname{Stab}_{G}(n)=\left\{\alpha \in G\left|u^{\alpha}=u, \forall u \in \mathcal{M},|u|=n\right\} ;\right. 
\operatorname{Fix}_{G}(u)=\left\{\alpha \in G \mid u^{\alpha}=u, \text { for a fixed } u \in \mathcal{M}\right\} ; 
P(G)=\left\{\sigma(\alpha) \in S_{m} \mid \alpha \in G\right\} .
\end{gathered}
$$

They are respectively the stabilizer of the level $n$, the fixator of the word $u$ and the subgroup of the permutations induced by the elements of $G$. We say that $G$ is transitive if $P(G)$ is a transitive subgroup of $S_{m}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathcal{M}=\mathcal{M}(Y)$ is the semigroup of all finite words on the alphabet $Y=\{0,\ldots,m-1\}$, with concatenation and the empty word as identity.
The $n$-th level of $\mathcal{T}_m$ is the set of all words in $\mathcal{M}$ of length $n$.
For $\alpha\in\mathcal{A}_m$, $\sigma(\alpha)$ is the permutation of $Y$ induced by restriction of $\alpha$ to the first level.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md) |
| statement or proof depends on | [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**buildable**: The stabilizer, fixing subgroup, and induced permutation range are all available through Mathlib's MulAction API, so these definitions can be assembled without missing core theory.

LeanSearch top hits: `MulAction.stabilizer`, `MulAction.fixingSubgroup_le_stabilizer`, `MulAction.stabilizer_subgroup`, `AddAction.fixingAddSubgroup_le_stabilizer`, `Equiv.Perm.subgroupOfMulAction`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01362 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- The `n`-th level of the rooted tree: words of length `n`. -/
def level (m : ℕ+) (n : ℕ) : Set (Vertex m) :=
  {u | u.length = n}

/-- The stabilizer of the `n`-th level in a subgroup `G` of the automorphism group. -/
def levelStabilizer (m : ℕ+) (G : Subgroup (Automorphism m)) (n : ℕ) :
    Set (Automorphism m) :=
  {α | α ∈ G ∧ ∀ u : Vertex m, u.length = n → α u = u}

/-- The fixator of a word `u` in a subgroup `G` of the automorphism group. -/
def wordFixator (m : ℕ+) (G : Subgroup (Automorphism m)) (u : Vertex m) :
    Set (Automorphism m) :=
  {α | α ∈ G ∧ α u = u}

/-- A permutation `p` of the first level is the permutation induced by the automorphism `α`
if `α` sends the first-level word `[y]` to `[p y]` for every `y`. -/
def IsInducedPermutation {m : ℕ+} (α : Automorphism m)
    (p : Equiv.Perm (Fin m.val)) : Prop :=
  ∀ y : Fin m.val, α [y] = [p y]

/-- The set `P(G)` of permutations of the first level induced by elements of `G`. -/
def inducedPermutationSet (m : ℕ+) (G : Subgroup (Automorphism m)) :
    Set (Equiv.Perm (Fin m.val)) :=
  {p | ∃ α : Automorphism m, α ∈ G ∧ IsInducedPermutation α p}

/-- A subgroup `G` is transitive when the induced permutation set `P(G)` acts transitively
on the first level. -/
def IsTransitive (m : ℕ+) (G : Subgroup (Automorphism m)) : Prop :=
  ∀ y z : Fin m.val, ∃ p : Equiv.Perm (Fin m.val),
    p ∈ inducedPermutationSet m G ∧ p y = z

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
# Translation

**Setting.** Fix a positive integer $m \ge 1$ (the Lean hypothesis `m : ℕ+`). Write $X = \{0, 1, \dots, m-1\}$ for `Fin m.val`. The declarations use two types that are not defined in the snippet, so I take them as given:

- $\mathrm{Vertex}\,m$ is the vertex set of the rooted $m$-regular tree, identified with finite words over $X$. For a vertex $u$, $\ell(u) = $ `u.length` is its length (its level).
- $\mathrm{Automorphism}\,m$ is the group of automorphisms of this rooted tree. Its elements are maps $\alpha$ on $\mathrm{Vertex}\,m$, and $\alpha(u)$ is written `α u`.

I assume these are the intended meanings; the translation depends on them.

---

**1. Level.** For $n \in \mathbb{N}$, the $n$-th level is
$$\mathrm{level}(m,n) = \{\, u \in \mathrm{Vertex}\,m : \ell(u) = n \,\}.$$
That is, the set of words of length $n$.

**2. Level stabilizer.** For a subgroup $G \le \mathrm{Automorphism}\,m$ and $n \in \mathbb{N}$,
$$\mathrm{levelStabilizer}(m,G,n) = \{\, \alpha \in \mathrm{Automorphism}\,m : \alpha \in G \text{ and } \alpha(u) = u \text{ for every } u \in \mathrm{Vertex}\,m \text{ with } \ell(u) = n \,\}.$$
That is, the elements of $G$ that fix every vertex on level $n$ pointwise. Note that this is a set, not a bundled subgroup.

**3. Word fixator.** For a subgroup $G$ and a vertex $u$,
$$\mathrm{wordFixator}(m,G,u) = \{\, \alpha \in \mathrm{Automorphism}\,m : \alpha \in G \text{ and } \alpha(u) = u \,\}.$$
That is, the elements of $G$ fixing the vertex $u$.

**4. Induced permutation (predicate).** For $\alpha \in \mathrm{Automorphism}\,m$ and $p \in \mathrm{Sym}(X)$, the statement $\mathrm{IsInducedPermutation}(\alpha, p)$ holds iff
$$\forall y \in X:\quad \alpha([y]) = [p(y)],$$
where $[y]$ denotes the one-letter word $y$ on the first level. So $\alpha$ permutes the first level and acts on it by $p$.

**5. Induced permutation set.** For a subgroup $G$,
$$P(G) = \mathrm{inducedPermutationSet}(m,G) = \{\, p \in \mathrm{Sym}(X) : \exists\, \alpha \in G \text{ with } \mathrm{IsInducedPermutation}(\alpha, p) \,\}.$$
That is, the permutations of the first level realized by elements of $G$.

**6. Transitivity.** A subgroup $G$ is transitive, $\mathrm{IsTransitive}(m,G)$, iff
$$\forall y, z \in X,\ \exists\, p \in P(G) \text{ such that } p(y) = z.$$
Equivalently, $P(G)$ acts transitively on the first level $X$.

---

**Remarks.**
- Because $m : \mathbb{N}^+$, we have $m \ge 1$, so $X$ is nonempty.
- In `IsInducedPermutation`, the condition $\alpha([y]) = [p(y)]$ for all $y$ determines $p$ uniquely from $\alpha$, since it says $p$ is the restriction of $\alpha$ to the first level.
- `IsTransitive` only requires $P(G)$ to be transitive on $X$. It does not require $G$ itself to act transitively on the whole tree.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

The two statements define the same objects under the stated interpretation. The level stabilizer, word fixator, and induced permutation set $P(G)$ match. Transitivity matches too: a subgroup $P(G)$ of $S_m$ is transitive exactly when every $y, z \in X$ are related by some $p \in P(G)$. Two differences are only presentational: B's `levelStabilizer` is a set rather than a bundled subgroup, and B reads $A_m$ as the tree automorphism group. Neither changes the mathematical content, so I judge them equivalent.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- The `n`-th level of the rooted tree: words of length `n`. -/
def level (m : ℕ+) (n : ℕ) : Set (Vertex m) :=
  {u | u.length = n}

/-- The stabilizer of the `n`-th level in a subgroup `G` of the automorphism group. -/
def levelStabilizer (m : ℕ+) (G : Subgroup (Automorphism m)) (n : ℕ) :
    Set (Automorphism m) :=
  {α | α ∈ G ∧ ∀ u : Vertex m, u.length = n → α u = u}

/-- The fixator of a word `u` in a subgroup `G` of the automorphism group. -/
def wordFixator (m : ℕ+) (G : Subgroup (Automorphism m)) (u : Vertex m) :
    Set (Automorphism m) :=
  {α | α ∈ G ∧ α u = u}

/-- A permutation `p` of the first level is the permutation induced by the automorphism `α`
if `α` sends the first-level word `[y]` to `[p y]` for every `y`. -/
def IsInducedPermutation {m : ℕ+} (α : Automorphism m)
    (p : Equiv.Perm (Fin m.val)) : Prop :=
  ∀ y : Fin m.val, α [y] = [p y]

/-- The set `P(G)` of permutations of the first level induced by elements of `G`. -/
def inducedPermutationSet (m : ℕ+) (G : Subgroup (Automorphism m)) :
    Set (Equiv.Perm (Fin m.val)) :=
  {p | ∃ α : Automorphism m, α ∈ G ∧ IsInducedPermutation α p}

/-- A subgroup `G` is transitive when the induced permutation set `P(G)` acts transitively
on the first level. -/
def IsTransitive (m : ℕ+) (G : Subgroup (Automorphism m)) : Prop :=
  ∀ y z : Fin m.val, ∃ p : Equiv.Perm (Fin m.val),
    p ∈ inducedPermutationSet m G ∧ p y = z

end OneRootedMRegularTree
```

- loogle `RelIso group` → (no hits) · error: Unknown identifier `group`

- loogle `Subgroup (r ≃r r)` → (no hits) · error: Unknown identifier `r`

- leansearch `relation isomorphism group instance composition inverse` → `RelIso.instGroup`, `GrpCat.hom_inv_apply`, `RelIso.symm_comp_self`, `RelIso.self_trans_symm`, `RelIso.self_comp_symm`, `RelIso.symm_trans_self`, `RelIso`, `RelIso.relHomCongr_apply`

- loogle `List.dropLast_append_getLast` → `List.dropLast_append_getLast`

- loogle `List.getLast_append` → `List.getLast_append`

- leansearch `list nonempty equals dropLast append last element` → `List.dropLast_append_getLast`, `List.dropLast_append_getLast?`, `List.getLast?_append_of_ne_nil`, `List.IsRotated.cons_getLast_dropLast`, `List.idxOf_getLast`, `List.drop_length_sub_one`, `List.rdrop_concat_succ`, `List.getLast_append_of_right_ne_nil`

- loogle `RelIso.symm_apply_apply` → `RelIso.symm_apply_apply`

- loogle `RelIso.apply_symm_apply` → `RelIso.apply_symm_apply`

</details>
