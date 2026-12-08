# unb-BrunoZabanSilva_thm_1_4_4

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | theorem |
| dependency depth | 0 |
| PDF page / label / title | 34 / 1.4.4 / Specker, [Rob12], 4.4.6 |
| section | 1.4 Some results on Abelian and Profinite groups |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (wrong object) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | — |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
If $G$ is a cartesian sum of infinite cyclic groups, every countable subgroup of $G$ is free abelian.
```

## Informal proof

None in the document.

## Notation (from Stage A)

None.

## Dependencies

| | entities |
|---|---|
| statement depends on | — |
| statement or proof depends on | — |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has basic free abelian groups and subgroup freeness for free groups, but it does not contain the Baer–Specker/cartesian product theorem that every countable subgroup of a product of infinite cyclic groups is free abelian.

LeanSearch top hits: `FreeAddGroup`, `instCountableFreeAbelianGroup`, `subgroupIsFreeOfIsFree`, `FreeAbelianGroup`, `AddSubgroup.isAddCyclic`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01336 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

universe u

/-- Specker's theorem ([Rob12], 4.4.6): if `G` is a cartesian sum of infinite cyclic
groups, then every countable subgroup of `G` is free abelian. -/
theorem Specker_countable_subgroup_is_free_abelian
    (G : Type u) [AddCommGroup G]
    (hG : ∃ I : Type u, Nonempty (G ≃+ (I → ℤ)))
    (H : AddSubgroup G) (hH : Countable (↥H)) :
    Module.Free ℤ (↥H) := by
  sorry

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $G$ be an abelian group (a $\mathbb{Z}$-module, with addition written $+$), where $G$ is a type in universe $u$. Suppose there exists a set $I$ in universe $u$ such that $G$ is isomorphic as an additive group to the product $\prod_{i \in I} \mathbb{Z}$, that is, to the group of all functions $I \to \mathbb{Z}$ under pointwise addition. Let $H \le G$ be an additive subgroup of $G$, and suppose $H$ is countable (finite or countably infinite). Then $H$ is a free $\mathbb{Z}$-module, i.e. $H$ is a free abelian group.

**Remarks on the translation.**
- The hypothesis `hG` is an existential statement: $\exists\, I$ with $G \cong_{\mathrm{add}} (I \to \mathbb{Z})$. The map $I \to \mathbb{Z}$ is the full Cartesian product $\prod_{i\in I}\mathbb{Z}$, not the direct sum $\bigoplus_{i\in I}\mathbb{Z}$. The docstring calls this a "cartesian sum," but the formal hypothesis is the product.
- `Countable` in Lean/Mathlib includes finite sets, so "countable" here means at most countably infinite.
- `Module.Free ℤ H` means that $H$ has a basis as a $\mathbb{Z}$-module, which is equivalent to $H$ being free abelian.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

Statement A concerns a direct sum $\bigoplus_{I}\mathbb{Z}$, while Statement B's hypothesis uses the full product $\prod_{i\in I}\mathbb{Z}$. These are different groups whenever $I$ is infinite. The conclusion (countable subgroups are free) is the same in both, but the object it is applied to has changed, so the two statements are not equivalent.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 6 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

universe u

/-- Specker's theorem ([Rob12], 4.4.6): if `G` is a cartesian sum of infinite cyclic
groups, then every countable subgroup of `G` is free abelian. -/
theorem Specker_countable_subgroup_is_free_abelian
    (G : Type u) [AddCommGroup G]
    (hG : ∃ I : Type u, Nonempty (G ≃+ (I → ℤ)))
    (H : AddSubgroup G) (hH : Countable (↥H)) :
    Module.Free ℤ (↥H) := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -529, col 8:
declaration uses `sorry`

warning at line -486, col 8:
declaration uses `sorry`

warning at line -429, col 8:
declaration uses `sorry`

warning at line -402, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -379, col 8:
declaration uses `sorry`

warning at line -333, col 8:
declaration uses `sorry`

warning at line -169, col 8:
declaration uses `sorry`

warning at line -120, col 8:
declaration uses `sorry`

warning at line -93, col 8:
declaration uses `sorry`

warning at line -31, col 8:
declaration uses `sorry`

warning at line -12, col 8:
declaration uses `sorry`

warning at line 7, col 8:
declaration uses `sorry`
```

- loogle `Module.Free ℤ (AddSubgroup _)` → (no hits)

- loogle `Specker` → (no hits) · error: unknown identifier 'Specker'

- leansearch `every countable subgroup of a cartesian product of copies of integers is free abelian` → `FreeAddGroup`, `AddSubgroup.pi`, `FreeAbelianGroup`, `instCountableFreeAbelianGroup`, `FreeAbelianGroup.instFreeInt`, `instCountable_of_discrete_submodule`, `instCountableFreeAddGroup`, `Cardinal.mk_freeAbelianGroup`

- loogle `Module.Free ℤ _` → `Module.Finite.addMonoidHom`, `Module.Free.addMonoidHom`, `instModuleFree_of_discrete_submodule`, `ZLattice.module_free`, `Submodule.finiteQuotientOfFreeOfRankEq`, `Submodule.finiteQuotient_iff`, `Submodule.natAbs_det_basis_change`, `Submodule.natAbs_det_equiv` (dropped 2)

- loogle `Countable _ -> Module.Free ℤ _` → (no hits)

- leansearch `subgroup of direct product of integers is free abelian` → `FreeAddGroup`, `FreeAbelianGroup`, `Int.subgroup_index_ne_zero_iff`, `AddSubgroup.pi`, `FreeAddGroup.closure_range_of`, `FreeAbelianGroup.instFreeInt`, `subgroupIsFreeOfIsFree`, `AddSubgroup.fg_iff_exists_fin_addMonoidHom`

</details>
