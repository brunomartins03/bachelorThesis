# unb-BrunoZabanSilva_def_1_2_6

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | definition |
| dependency depth | 3 |
| PDF page / label / title | 25 / 1.2.6 / — |
| section | The Diagonal-Topological closure |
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
| Mathlib gap | in Mathlib |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $G$ be a permutation group on an alphabet $X$. $G$ is said to be regular if it is transitive and $\operatorname{Stab}_{G}(x)$ is trivial, for all $x \in X$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

None.

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**in Mathlib**: Mathlib has the class MulAction.IsRegular, defined as a transitive and free group action, which is exactly this notion for a permutation group acting on X.

LeanSearch top hits: `MulAction.Regular.isPretransitive`, `Equiv.Perm.instIsPretransitive`, `Equiv.Perm.permGroup`, `IsCancelSMul.stabilizer_eq_bot`, `Equiv.Perm.moves_in`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01613 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- The stabilizer of a point `x` under a permutation group `G ≤ Equiv.Perm X`. -/
def pointStabilizer {X : Type*} (G : Subgroup (Equiv.Perm X)) (x : X) : Subgroup G :=
  MulAction.stabilizer G x

/-- A permutation group `G` on an alphabet `X` is transitive if any two letters of `X`
are related by an element of `G`. -/
def IsTransitivePermutationGroup {X : Type*} (G : Subgroup (Equiv.Perm X)) : Prop :=
  MulAction.IsPretransitive G X

/-- A permutation group `G` on an alphabet `X` is regular if it is transitive and the
stabilizer of every point `x : X` is trivial. -/
def IsRegularPermutationGroup {X : Type*} (G : Subgroup (Equiv.Perm X)) : Prop :=
  IsTransitivePermutationGroup G ∧ ∀ x : X, pointStabilizer G x = ⊥

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
The declarations are in the namespace `OneRootedMRegularTree`, and they define three notions for a permutation group acting on a set. Throughout, $X$ is a type (a set), $\operatorname{Sym}(X)$ is the group of all bijections $X \to X$, and $G$ is a subgroup of $\operatorname{Sym}(X)$.

**1. Point stabilizer.** For a subgroup $G \le \operatorname{Sym}(X)$ and a point $x \in X$, the point stabilizer $G_x$ is the set of elements of $G$ that fix $x$:
$$G_x = \{\, g \in G : g(x) = x \,\}.$$
It is a subgroup of $G$ itself, not merely of $\operatorname{Sym}(X)$.

**2. Transitive permutation group.** $G$ is *transitive* on $X$ if for all $x, y \in X$ there exists $g \in G$ with $g(x) = y$. Equivalently, $G$ acts transitively on $X$ in the sense that any two points are related by an element of $G$. No nonemptiness assumption on $X$ is imposed, so if $X = \varnothing$ the condition holds vacuously.

**3. Regular permutation group.** $G$ is *regular* on $X$ if it satisfies both of the following:
- $G$ is transitive on $X$, as defined in (2); and
- for every $x \in X$, the point stabilizer $G_x$ is the trivial subgroup $\{1\}$ of $G$. Equivalently, if $g \in G$ and $g(x) = x$ for some $x \in X$, then $g = 1$.

Since the stabilizer condition is required for every $x \in X$, regularity is a conjunction of transitivity and freeness of the action, with no further hypotheses. If $X = \varnothing$, the stabilizer condition is vacuous and $G$ is regular exactly when the transitivity condition holds, which is also vacuous.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements define a regular permutation group as one that is transitive on $X$ and has trivial point stabilizers for every $x \in X$. Statement B only spells out details that Statement A leaves implicit, such as the stabilizer being a subgroup of $G$ and the vacuous case $X = \varnothing$. The quantifiers and conclusion match.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- The stabilizer of a point `x` under a permutation group `G ≤ Equiv.Perm X`. -/
def pointStabilizer {X : Type*} (G : Subgroup (Equiv.Perm X)) (x : X) : Subgroup G :=
  MulAction.stabilizer G x

/-- A permutation group `G` on an alphabet `X` is transitive if any two letters of `X`
are related by an element of `G`. -/
def IsTransitivePermutationGroup {X : Type*} (G : Subgroup (Equiv.Perm X)) : Prop :=
  MulAction.IsPretransitive G X

/-- A permutation group `G` on an alphabet `X` is regular if it is transitive and the
stabilizer of every point `x : X` is trivial. -/
def IsRegularPermutationGroup {X : Type*} (G : Subgroup (Equiv.Perm X)) : Prop :=
  IsTransitivePermutationGroup G ∧ ∀ x : X, pointStabilizer G x = ⊥

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -17, col 8:
declaration uses `sorry`
```

- leansearch `regular permutation group transitive stabilizer trivial` → `IsCancelSMul.stabilizer_eq_bot`, `MulAction.Regular.isPretransitive`, `Equiv.Perm.exists_mem_stabilizer_smul_eq`, `Equiv.Perm.instIsPretransitive`, `MulAction.stabilizer`, `Equiv.Perm.moves_in`, `MulAction.index_stabilizer_of_transitive`, `IsCancelVAdd.stabilizer_eq_bot`

- loogle `MulAction.stabilizer` → `MulAction.stabilizer`, `MulAction.instDecidablePredMemSubgroupStabilizerOfDecidableEq`, `MulAction.mem_stabilizer_iff`, `MulAction.le_stabilizer_smul_right`, `MulAction.stabilizer_mul_eq_right`, `MulAction.le_stabilizer_smul_left`, `MulAction.stabilizer_mul_eq_left`, `MulAction.stabilizer_smul_eq_left`

- loogle `"IsPretransitive"` → `AddAction.IsPretransitive`, `MulAction.IsPretransitive`, `AddAction.Regular.isPretransitive`, `MulAction.Regular.isPretransitive`, `AddAction.Regular.isPretransitive_addOpposite`, `MulAction.Regular.isPretransitive_mulOpposite`, `AddAction.instIsPretransitiveOfSubsingleton`, `MulAction.instIsPretransitiveOfSubsingleton`

- loogle `"IsRegular" MulAction` → (no hits) · error: Function expected at
  "IsRegular"
but this term has type
  String

Note: Expected a function because this term is being applied to the argument
  MulAction

- leansearch `regular group action stabilizer trivial and pretransitive` → `IsCancelSMul.stabilizer_eq_bot`, `Subgroup.isPretransitive_of_stabilizer_lt`, `SubMulAction.ofStabilizer.isPretransitive_iff`, `MulAction.stabilizer`, `MulAction.IsPretransitive.of_partition`, `AddAction.isPretransitive_iff_base`, `AddAction.Regular.isPretransitive`, `MulAction.IsPreprimitive.mk`

- loogle `Subgroup.instMulAction` → (no hits) · error: unknown identifier 'Subgroup.instMulAction'

- loogle `_ → MulAction ?G ?α, Subgroup ?M` → `Subgroup.pointwiseMulAction`, `instMulActionElemFixedPointsSubtypeMemSubgroupOfNormal`, `MulAction.quotient`, `Subgroup.instMulActionLeftTransversal`, `instMulActionSubtypeMemSubgroupStabilizerSetElem`, `MulAction.instQuotientSubgroupElemFixedPointsSubtypeMem`, `HNNExtension.NormalWord.instMulAction`, `HNNExtension.NormalWord.instMulAction_1` (dropped 1)

- leansearch `subgroup of a group acting on a type has a natural action instance MulAction` → `MulAction.instMulAction`, `Subgroup.instMulAction`, `Subgroup.instMulDistribMulActionSubtypeMem`, `MulAction.subgroup_smul_def`, `Subgroup.pointwiseMulAction`, `AddAction.instAddAction`, `AddSubgroup.instAddAction`, `Subgroup.mk_smul` (dropped 1)

</details>
