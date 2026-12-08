# unb-BrunoZabanSilva_lem_1_4_5

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | lemma |
| dependency depth | 0 |
| PDF page / label / title | 34 / 1.4.5 / [EM02], Ch. IX, Lemma 2.1 |
| section | 1.4 Some results on Abelian and Profinite groups |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✔ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✔** / ✔ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | — |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
For any subgroup $A$ of $P=\mathbb{Z}^{\omega}$ of infinite rank, $\bar{A}$ is isomorphic to $P$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$P=\mathbb{Z}^{\omega}$ is the Baer-Specker group equipped with the product topology, where $\mathbb{Z}$ has the discrete topology.
$\bar{A}$ denotes the closure of $A$ in $P$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | — |
| statement or proof depends on | — |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has results on finite-index subgroups of finite products of ℤ and free groups, but no theorem characterizing infinite-rank subgroups of ℤ^ω (or their closure) as isomorphic to ℤ^ω.

LeanSearch top hits: `Int.subgroup_index_ne_zero_iff`, `subgroupIsFreeOfIsFree`, `Int.addSubgroup_index_ne_zero_iff`, `IsZGroup.instSubtypeMemSubgroup`, `IsPGroup.isCyclic_of_isZGroup`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.02107 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- [EM02], Ch. IX, Lemma 2.1: if `A` is a subgroup of the Baer–Specker group
`P = ℤ^ω` of infinite rank, then its closure in the product topology is
isomorphic to `P`. -/
theorem baerSpecker_closure_infiniteRank_iso
    (A : AddSubgroup (ℕ → ℤ))
    (hA_rank : Cardinal.aleph0 ≤ Module.rank ℤ (↥A)) :
    Nonempty (↥A.topologicalClosure ≃+ (ℕ → ℤ)) := by
  sorry

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $P = \mathbb{Z}^{\omega}$ be the Baer–Specker group, i.e., the set of all sequences $\mathbb{N} \to \mathbb{Z}$ under componentwise addition, with the product topology (where $\mathbb{Z}$ carries its discrete topology). Let $A \le P$ be an additive subgroup such that

$$\aleph_0 \le \operatorname{rank}_{\mathbb{Z}}(A),$$

where $\operatorname{rank}_{\mathbb{Z}}(A) = \dim_{\mathbb{Z}} A$ is the cardinal rank of $A$ as a $\mathbb{Z}$-module (the supremum of cardinalities of $\mathbb{Z}$-linearly independent subsets of $A$, equivalently the $\mathbb{Q}$-dimension of $\mathbb{Q}\otimes_{\mathbb{Z}} A$). Then the topological closure $\overline{A}$ of $A$ in $P$ is isomorphic to $P$ as an abelian group: there exists a group isomorphism

$$\overline{A} \;\cong\; \mathbb{Z}^{\omega}.$$

In Lean terms, the conclusion `Nonempty (↥A.topologicalClosure ≃+ (ℕ → ℤ))` says exactly that there is an additive group isomorphism (`≃+`) between the closure of $A$, regarded as an additive subgroup of $\mathbb{N}\to\mathbb{Z}$, and $\mathbb{N}\to\mathbb{Z}$ itself.

**Source.** This is Lemma 2.1 in Chapter IX of Eklof–Mekler (*Almost Free Modules*, [EM02]), as cited in the docstring.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

Both statements concern an arbitrary subgroup $A$ of $P=\mathbb{Z}^\omega$ with the product topology and claim that its closure is isomorphic to $P$ as an abelian group. "Infinite rank" for a subgroup of $\mathbb{Z}^\omega$ means its $\mathbb{Z}$-rank is at least $\aleph_0$, which is exactly the Lean hypothesis $\aleph_0 \le \operatorname{rank}_{\mathbb{Z}}(A)$. The conclusions also match. The "issue" field is set to "other" only because the schema requires a value, and no genuine discrepancy exists.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- [EM02], Ch. IX, Lemma 2.1: if `A` is a subgroup of the Baer–Specker group
`P = ℤ^ω` of infinite rank, then its closure in the product topology is
isomorphic to `P`. -/
theorem baerSpecker_closure_infiniteRank_iso
    (A : AddSubgroup (ℕ → ℤ))
    (hA_rank : Cardinal.aleph0 ≤ Module.rank ℤ (↥A)) :
    Nonempty (↥A.topologicalClosure ≃+ (ℕ → ℤ)) := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -545, col 8:
declaration uses `sorry`

warning at line -502, col 8:
declaration uses `sorry`

warning at line -445, col 8:
declaration uses `sorry`

warning at line -418, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -395, col 8:
declaration uses `sorry`

warning at line -349, col 8:
declaration uses `sorry`

warning at line -185, col 8:
declaration uses `sorry`

warning at line -136, col 8:
declaration uses `sorry`

warning at line -109, col 8:
declaration uses `sorry`

warning at line -47, col 8:
declaration uses `sorry`

warning at line -28, col 8:
declaration uses `sorry`

warning at line -8, col 8:
declaration uses `sorry`

warning at line 6, col 8:
declaration uses `sorry`
```

- leansearch `Baer Specker group product of integers subgroup infinite rank closure isomorphic to product` → `Int.subgroup_index_ne_zero_iff`, `AddSubgroup.pi`, `Subgroup.pi`, `AddSubgroup.prod`, `AddSubgroup.closure_prod`, `tprod_int_eq_zero_mul_tprod_pnat`, `AddSubgroup.pi_le_iff`, `IsZGroup.instSubtypeMemSubgroup`

- loogle `Module.rank ℤ (_ → ℤ) = _` → (no hits)

- leansearch `infinite rank submodule over integers not finitely generated` → `Submodule.FG`, `Submodule.spanFinrank`, `instModuleFinite_of_discrete_submodule`, `Module.not_finite_of_infinite_basis`, `Module.rank_lt_aleph0_iff`, `Submodule.spanFinrank_of_not_fg`, `Module.finrank_of_not_finite`, `Submodule.spanRank_finite_iff_fg` (dropped 1)

- leansearch `topological closure of additive subgroup topological group` → `AddSubgroup.topologicalClosure`, `AddSubgroup.le_topologicalClosure`, `AddSubgroup.isClosed_topologicalClosure`, `Subgroup.isClosed_topologicalClosure`, `AddSubgroup.topologicalClosure_coe`, `Subgroup.topologicalClosure`, `Subgroup.topologicalClosure_coe`, `AddSubgroup.topologicalClosure_minimal`

- loogle `AddSubgroup.topologicalClosure` → `AddSubgroup.topologicalClosure`, `AddSubgroup.is_normal_topologicalClosure`, `AddSubgroup.isClosed_topologicalClosure`, `AddSubgroup.le_topologicalClosure`, `AddSubgroup.topologicalClosure_coe`, `AddSubgroup.coe_topologicalClosure_bot`, `AddSubgroup.topologicalClosure_mono`, `AddSubgroup.topologicalClosure_minimal` (dropped 1)

- leansearch `closure of subgroup in product topology is subgroup` → `Subgroup.topologicalClosure`, `AddSubgroup.topologicalClosure`, `ClosedSubgroup`, `ClosedSubgroup.ctorIdx`, `Subgroup.isClosed_topologicalClosure`, `AddSubgroup.le_topologicalClosure`, `Subgroup.topologicalClosure_coe`, `Subgroup.closure_pi`

- loogle `InfiniteRank` → (no hits) · error: unknown identifier 'InfiniteRank'

- loogle `Module.rank _ _ = Cardinal.aleph0` → (no hits)

</details>
