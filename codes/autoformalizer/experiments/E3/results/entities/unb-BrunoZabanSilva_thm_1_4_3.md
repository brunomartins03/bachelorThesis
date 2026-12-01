# unb-BrunoZabanSilva_thm_1_4_3

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | theorem |
| dependency depth | 0 |
| PDF page / label / title | 33 / 1.4.3 / Specker, [Rob12], 4.4.5 |
| section | 1.4 Some results on Abelian and Profinite groups |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (—) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✔** / ✔ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✔ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | — |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $G$ be a cartesian sum of infinite cyclic groups. Then every finite subset of $G$ is contained in a finitely generated summand of $G$ whose direct complement is also a cartesian sum of infinite cyclic groups.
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

**missing**: Mathlib has basic finitely generated subgroup and direct summand/complement APIs, but no theorem that finite subsets of a Cartesian product of infinite cyclic groups lie in a finitely generated summand with a Cartesian-product complement.

LeanSearch top hits: `Module.Finite.instDirectSum`, `AddGroup.closure_finset_fg`, `AddSubgroup.IsComplement'`, `AddSubgroup.FG`, `AddSubgroup.FG.biSup`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01558 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

universe u

/-- Specker's theorem ([Rob12], 4.4.5): if `G` is a cartesian sum of infinite cyclic
groups, then every finite subset of `G` is contained in a finitely generated direct
summand of `G` whose direct complement is again a cartesian sum of infinite cyclic
groups. -/
theorem Specker_cartesianSum_finite_subset_in_fg_summand
    (G : Type u) [AddCommGroup G]
    (hG : ∃ I : Type u, Nonempty (G ≃+ (I → ℤ)))
    (S : Finset G) :
    ∃ (H K : AddSubgroup G) (J : Type u),
      (∀ x ∈ S, x ∈ H) ∧
      H.FG ∧
      H.IsComplement' K ∧
      Nonempty (K ≃+ (J → ℤ)) := by
  sorry

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: —

Lean back-translated to English by Haiku:

```markdown
**Statement.** Let $G$ be an abelian group (written additively) in a universe $u$. Suppose there exists a set $I$ (in the same universe) such that $G$ is isomorphic as an additive group to the product $\prod_{i\in I}\mathbb{Z}$, i.e. $\mathbb{Z}^I$ with the full product (Cartesian product) structure. Let $S\subseteq G$ be a finite subset.

Then there exist additive subgroups $H, K \le G$ and a set $J$ (in the same universe) such that:

1. every element of $S$ lies in $H$;
2. $H$ is finitely generated;
3. $H$ and $K$ are complementary, i.e. $G = H \oplus K$ as an internal direct sum: $H + K = G$ and $H \cap K = \{0\}$ (in the Lean formulation, every $x\in G$ is uniquely expressible as $h+k$ with $h\in H$, $k\in K$);
4. $K$ is isomorphic as an additive group to $\prod_{j\in J}\mathbb{Z}$.

In words: Specker's theorem says that any finite subset of a Cartesian sum of infinite cyclic groups lies in a finitely generated direct summand $H$ of $G$, whose complementary summand $K$ is again a Cartesian sum of copies of $\mathbb{Z}$.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": ""}
```

I read "cartesian sum" in Statement A as the direct product, so that $G \cong \prod_{i\in I}\mathbb{Z}$, which matches Statement B. This is the setting where Specker's theorem is non-trivial. If "cartesian sum" instead meant the direct sum $\bigoplus \mathbb{Z}$, the two statements would differ, since the complement $K$ of a finitely generated summand in a free group is again a direct sum, not a product. The "wrong object" issue would then apply, so the verdict depends on that reading.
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

/-- Specker's theorem ([Rob12], 4.4.5): if `G` is a cartesian sum of infinite cyclic
groups, then every finite subset of `G` is contained in a finitely generated direct
summand of `G` whose direct complement is again a cartesian sum of infinite cyclic
groups. -/
theorem Specker_cartesianSum_finite_subset_in_fg_summand
    (G : Type u) [AddCommGroup G]
    (hG : ∃ I : Type u, Nonempty (G ≃+ (I → ℤ)))
    (S : Finset G) :
    ∃ (H K : AddSubgroup G) (J : Type u),
      (∀ x ∈ S, x ∈ H) ∧
      H.FG ∧
      H.IsComplement' K ∧
      Nonempty (K ≃+ (J → ℤ)) := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -507, col 8:
declaration uses `sorry`

warning at line -464, col 8:
declaration uses `sorry`

warning at line -407, col 8:
declaration uses `sorry`

warning at line -380, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -357, col 8:
declaration uses `sorry`

warning at line -311, col 8:
declaration uses `sorry`

warning at line -147, col 8:
declaration uses `sorry`

warning at line -98, col 8:
declaration uses `sorry`

warning at line -71, col 8:
declaration uses `sorry`

warning at line -9, col 8:
declaration uses `sorry`

warning at line 9, col 8:
declaration uses `sorry`
```

- leansearch `Specker cartesian sum infinite cyclic groups finite subset contained finitely generated direct summand complement` → `Module.Finite.instDirectSum`, `AddSubgroup.IsComplement`, `AddSubgroup.FG`, `AddGroup.FG`, `AddSubgroup.IsComplement'`, `instInhabitedDirectSum`, `FreeAbelianGroup.instFG`, `DirectSum.mk`

- loogle `DirectSum, Pi, AddEquiv, IsCompl` → (no hits) · error: unknown identifier 'Pi'

- leansearch `direct summand direct complement cartesian product of integers finitely generated` → `DirectSum.isInternal_submodule_iff_isCompl`, `Module.Finite.instDirectSum`, `AddGroup.instFGInt`, `Prod.instAddGroupFG`, `DirectSum.addEquivProd`, `instInhabitedDirectSum`, `AddSubgroup.IsComplement'`, `DirectSum.IsInternal.isCompl` (dropped 1)

- loogle `AddSubgroup.IsComplement'` → `AddSubgroup.IsComplement'`, `AddSubgroup.IsComplement'.symm`, `AddSubgroup.isComplement'_bot_top`, `AddSubgroup.isComplement'_comm`, `AddSubgroup.isComplement'_top_bot`, `AddSubgroup.isComplement'_bot_left`, `AddSubgroup.isComplement'_bot_right`, `AddSubgroup.isComplement'_top_left`

- loogle `AddSubgroup.FG` → `AddSubgroup.FG`, `AddSubgroup.FG.bot`, `AddGroup.fg_def`, `AddSubgroup.fg_iff_addSubmonoid_fg`, `AddSubgroup.fg_iff`, `AddGroup.fg_iff_addSubgroup_fg`, `AddSubgroup.FG.prod`, `AddSubgroup.FG.pi`

- leansearch `AddEquiv between subgroup and function type integers` → `zmultiplesAddHom`, `uliftZMultiplesHom`, `zmultiplesHom`, `AddSubgroup.toIntSubmodule`, `FreeAbelianGroup.liftAddEquiv`, `AddEquiv.toIntLinearEquiv`, `AddEquiv.mapAddSubgroup`, `ZMod.lift`

</details>
