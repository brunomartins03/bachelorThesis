# unb-BrunoZabanSilva_thm_E

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | theorem |
| dependency depth | 6 |
| PDF page / label / title | 50 / E / — |
| section | 3.2 The non-transitivity of the Baer-Specker Group |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (extra hypothesis) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.3333333333333333 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.5555555555555556 |

## Informal statement

```latex
The Baer-Specker group $\mathbb{Z}^{\omega}$ does not afford a transitive self-similar representation in $\mathcal{A}_{m}$, for any positive integer $m$.
```

## Informal proof

```latex
Let $A=\mathbb{Z}^{\omega}$. As shown in Theorem B, $A$ is self-similar. Suppose by absurd that\\
$A$ is also transitive. Consider that $A^{*}$ is torsion-free; for if not, then by Proposition 3.2.2 we can take a group $B=B^{*}$ containing $A$ and apply the arguments to follow.

As $A^{*}$ is torsion-free, then by Theorem 1.2.8 $A^{*}$ can be seen as a finitely generated $\mathbb{Z}_{m}$-module and as a pro- $m$ group. Then, by Theorem 1.4.2, we can consider

$$
A \leq A^{*} \simeq \bigoplus_{p \mid m}\left(\bigoplus_{s(p)} \mathbb{Z}_{p}\right),
$$

for and $s(p) \leq d$ and, as we have a finite direct sum, $s(p)=0$ for infinitely many primes. But, by Theorem D, an embedding of $A=\mathbb{Z}^{\omega}$ in such a sum can not occur. Thus, we reach a contradiction, and therefore, the Baer-Specker group does not have a transitive self-similar representation.
```

## Notation (from Stage A)

```latex
$\mathbb{Z}^{\omega}$ denotes the Baer-Specker group, the cartesian product of countably many copies of $\mathbb{Z}$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md), [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md), [unb-BrunoZabanSilva_def_1_3_1](unb-BrunoZabanSilva_def_1_3_1.md) |
| statement or proof depends on | [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md), [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md), [unb-BrunoZabanSilva_def_1_3_1](unb-BrunoZabanSilva_def_1_3_1.md), [unb-BrunoZabanSilva_thm_B](unb-BrunoZabanSilva_thm_B.md), [unb-BrunoZabanSilva_prop_3_2_2](unb-BrunoZabanSilva_prop_3_2_2.md), [unb-BrunoZabanSilva_thm_1_2_8](unb-BrunoZabanSilva_thm_1_2_8.md), [unb-BrunoZabanSilva_thm_1_4_2](unb-BrunoZabanSilva_thm_1_4_2.md), [unb-BrunoZabanSilva_thm_D](unb-BrunoZabanSilva_thm_D.md), [unb-BrunoZabanSilva_def_1_2_4](unb-BrunoZabanSilva_def_1_2_4.md) |
| explicit references in the text | [unb-BrunoZabanSilva_thm_B](unb-BrunoZabanSilva_thm_B.md), [unb-BrunoZabanSilva_prop_3_2_2](unb-BrunoZabanSilva_prop_3_2_2.md), [unb-BrunoZabanSilva_thm_1_2_8](unb-BrunoZabanSilva_thm_1_2_8.md), [unb-BrunoZabanSilva_thm_1_4_2](unb-BrunoZabanSilva_thm_1_4_2.md), [unb-BrunoZabanSilva_thm_D](unb-BrunoZabanSilva_thm_D.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has related multiply-pretransitive action lemmas but lacks the Baer-Specker group, the class A_m, and the notion of transitive self-similar representation needed to state this theorem.

LeanSearch top hits: `AddAction.isMultiplyPretransitive_of_le`, `AddAction.isMultiplyPretransitive_of_le'`, `SubAddAction.ofFixingAddSubgroup.isMultiplyPretransitive'`, `AddAction.IsPreprimitive`, `SubAddAction.ofFixingAddSubgroup.isMultiplyPretransitive`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00424 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- The Baer–Specker group `ℤ^ω` does not afford a transitive self-similar
representation of degree `m`, for any positive integer `m`. -/
theorem baerSpecker_not_transitive_selfSimilar_representation
    (m : ℕ+) :
    ¬ ∃ φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ)),
      IsFaithfulRepresentation φ ∧
      IsTransitiveRepresentation φ ∧
      IsStateClosedRepresentation φ := by
  sorry

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: extra hypothesis

Lean back-translated to English by Haiku:

```markdown
**Theorem.** Let $m$ be a positive integer. Then there is no representation $\varphi$ of degree $m$ of the Baer–Specker group $\mathbb{Z}^{\omega} = \prod_{n\in\mathbb{N}}\mathbb{Z}$ such that $\varphi$ is faithful, $\varphi$ is transitive, and $\varphi$ is state-closed.

In symbols: for every $m \in \mathbb{N}_{>0}$,
$$\neg\,\exists\,\varphi \in \mathrm{Rep}_m\big(\mathbb{Z}^{\omega}\big)\;\big(\varphi \text{ faithful} \;\wedge\; \varphi \text{ transitive} \;\wedge\; \varphi \text{ state-closed}\big).$$

**Notes on the translation:**
- The group is `Multiplicative (ℕ → ℤ)`, which is the group of all sequences $(a_n)_{n\in\mathbb{N}}$ of integers under componentwise addition, written multiplicatively. This is $\mathbb{Z}^{\omega}$.
- `RepresentationOfDegree m G` is taken to be a representation of $G$ of degree $m$, i.e. a homomorphism from $G$ into the automorphism group of the one-rooted $m$-regular tree (the self-similar setting). The Lean file does not define this, so this reading is an assumption based on the namespace and the terminology.
- `IsFaithfulRepresentation`, `IsTransitiveRepresentation`, and `IsStateClosedRepresentation` are taken to mean, respectively, that the homomorphism is injective, that the image acts transitively on each level of the tree, and that the image is closed under taking states (sections). Their exact definitions are not shown, so these readings are assumptions.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "extra hypothesis"}
```

Statement B adds a faithfulness hypothesis that Statement A does not state explicitly. Whether the two are equivalent depends on whether "self-similar representation" in A already implies injectivity. The notes say the Lean definitions are assumptions, so I can't confirm this from the text alone.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- The Baer–Specker group `ℤ^ω` does not afford a transitive self-similar
representation of degree `m`, for any positive integer `m`. -/
theorem baerSpecker_not_transitive_selfSimilar_representation
    (m : ℕ+) :
    ¬ ∃ φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ)),
      IsFaithfulRepresentation φ ∧
      IsTransitiveRepresentation φ ∧
      IsStateClosedRepresentation φ := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -804, col 8:
declaration uses `sorry`

warning at line -761, col 8:
declaration uses `sorry`

warning at line -704, col 8:
declaration uses `sorry`

warning at line -677, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -654, col 8:
declaration uses `sorry`

warning at line -608, col 8:
declaration uses `sorry`

warning at line -444, col 8:
declaration uses `sorry`

warning at line -395, col 8:
declaration uses `sorry`

warning at line -368, col 8:
declaration uses `sorry`

warning at line -306, col 8:
declaration uses `sorry`

warning at line -287, col 8:
declaration uses `sorry`

warning at line -267, col 8:
declaration uses `sorry`

warning at line -252, col 8:
declaration uses `sorry`

warning at line -236, col 8:
declaration uses `sorry`

warning at line -207, col 8:
declaration uses `sorry`

warning at line -193, col 8:
declaration uses `sorry`

warning at line -152, col 8:
declaration uses `sorry`

warning at line -118, col 8:
declaration uses `sorry`

warning at line -94, col 8:
declaration uses `sorry`

warning at line -61, col 8:
declaration uses `sorry`

warning at line -44, col 8:
declaration uses `sorry`

warning at line -32, col 8:
declaration uses `sorry`

warning at line -17, col 8:
declaration uses `sorry`

warning at line 5, col 8:
declaration uses `sorry`
```

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Partial Structural** |
| outcome, with the finish pass | **Partial Structural** |
| outcome as logged by the run (before reassembly) | Partial Structural |
| goals extracted / solved | 4 / 3 |
| goals not extracted | 0 |
| goals skipped (budget) | 5 |
| cost (skeleton + goals) | $0.20976 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.02166 |

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation
    (m : ℕ+) :
    ¬ ∃ φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ)),
      IsFaithfulRepresentation φ ∧
      IsTransitiveRepresentation φ ∧
      IsStateClosedRepresentation φ := by
  rintro ⟨φ, hφ_faith, hφ_trans, hφ_sc⟩
  let A : Subgroup (Automorphism m) := representationImage φ
  have hA_ab : IsAbelianSubgroup A := by
    sorry
  have hA_trans : IsTransitive m A := by
    sorry
  have hA_sc : IsStateClosed m A := by
    sorry
  obtain ⟨Astar, hAstar_eq, hAstar_fp, hAstar_tf_imp⟩ :=
    BS10_theorem1_diagonalTopologicalClosure m A hA_ab hA_trans hA_sc
  have hAstar_tf : IsTorsionFreeGroup Astar := by
    sorry
  have hAstar_fg : IsFinitelyGeneratedModuleOverZMod m Astar := by
    sorry
  have hAstar_proM : IsProMGroup m Astar := by
    sorry
  have hA_le_Astar : A ≤ Astar := by
    sorry
  have hAstar_embeds_finite_padic :
      ∃ (n : ℕ) (p : Fin n → ℕ) (hp : ∀ i, Fact (Nat.Prime (p i))),
        ∃ g : Astar →* Multiplicative (∀ i : Fin n, @PadicInt (p i) (hp i)),
          Function.Injective g := by
    sorry
  have hA_embeds_finite_padic :
      ∃ (n : ℕ) (p : Fin n → ℕ) (hp : ∀ i, Fact (Nat.Prime (p i))),
        ∃ f : (ℕ → ℤ) →+ (∀ i : Fin n, @PadicInt (p i) (hp i)),
          Function.Injective f := by
    sorry
  obtain ⟨n, p, hp, f, hf⟩ := hA_embeds_finite_padic
  exact (baerSpecker_not_embeds_finite_product_padicInt n p hp) ⟨f, hf⟩
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | unexpected token 'namespace'; expected 'lemma' | 0 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

theorem baerSpecker_not_transitive_selfSimilar_representation
    (m : ℕ+) :
    ¬ ∃ φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ)),
      IsFaithfulRepresentation φ ∧
      IsTransitiveRepresentation φ ∧
      IsStateClosedRepresentation φ := by
  rintro ⟨φ, hφ_faith, hφ_trans, hφ_sc⟩
  let A : Subgroup (Automorphism m) := representationImage φ
  have hA_ab : IsAbelianSubgroup A := by sorry
  have hA_trans : IsTransitive m A := by sorry
  have hA_sc : IsStateClosed m A := by sorry
  obtain ⟨Astar, hAstar_eq, hAstar_fp, hAstar_tf_imp⟩ :=
    BS10_theorem1_diagonalTopologicalClosure m A hA_ab hA_trans hA_sc
  have hAstar_tf : IsTorsionFreeGroup Astar := by sorry
  have hAstar_fg : IsFinitelyGeneratedModuleOverZMod m Astar := by sorry
  have hAstar_proM : IsProMGroup m Astar := by sorry
  have hA_le_Astar : A ≤ Astar := by sorry
  have hAstar_embeds_finite_padic :
      ∃ (n : ℕ) (p : Fin n → ℕ) (hp : ∀ i, Fact (Nat.Prime (p i))),
        ∃ g : Astar →* Multiplicative (∀ i : Fin n, @PadicInt (p i) (hp i)),
          Function.Injective g := by sorry
  have hA_embeds_finite_padic :
      ∃ (n : ℕ) (p : Fin n → ℕ) (hp : ∀ i, Fact (Nat.Prime (p i))),
        ∃ f : (ℕ → ℤ) →+ (∀ i : Fin n, @PadicInt (p i) (hp i)),
          Function.Injective f := by sorry
  obtain ⟨n, p, hp, f, hf⟩ := hA_embeds_finite_padic
  exact (baerSpecker_not_embeds_finite_product_padicInt n p hp) ⟨f, hf⟩

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
error at line -1, col 62:
unexpected token 'namespace'; expected 'lemma'
```

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation
    (m : ℕ+) :
    ¬ ∃ φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ)),
      IsFaithfulRepresentation φ ∧
      IsTransitiveRepresentation φ ∧
      IsStateClosedRepresentation φ := by
  rintro ⟨φ, hφ_faith, hφ_trans, hφ_sc⟩
  let A : Subgroup (Automorphism m) := representationImage φ
  have hA_ab : IsAbelianSubgroup A := by
    sorry
  have hA_trans : IsTransitive m A := by
    sorry
  have hA_sc : IsStateClosed m A := by
    sorry
  obtain ⟨Astar, hAstar_eq, hAstar_fp, hAstar_tf_imp⟩ :=
    BS10_theorem1_diagonalTopologicalClosure m A hA_ab hA_trans hA_sc
  have hAstar_tf : IsTorsionFreeGroup Astar := by
    sorry
  have hAstar_fg : IsFinitelyGeneratedModuleOverZMod m Astar := by
    sorry
  have hAstar_proM : IsProMGroup m Astar := by
    sorry
  have hA_le_Astar : A ≤ Astar := by
    sorry
  have hAstar_embeds_finite_padic :
      ∃ (n : ℕ) (p : Fin n → ℕ) (hp : ∀ i, Fact (Nat.Prime (p i))),
        ∃ g : Astar →* Multiplicative (∀ i : Fin n, @PadicInt (p i) (hp i)),
          Function.Injective g := by
    sorry
  have hA_embeds_finite_padic :
      ∃ (n : ℕ) (p : Fin n → ℕ) (hp : ∀ i, Fact (Nat.Prime (p i))),
        ∃ f : (ℕ → ℤ) →+ (∀ i : Fin n, @PadicInt (p i) (hp i)),
          Function.Injective f := by
    sorry
  obtain ⟨n, p, hp, f, hf⟩ := hA_embeds_finite_padic
  exact (baerSpecker_not_embeds_finite_product_padicInt n p hp) ⟨f, hf⟩
```

Compiler feedback sent back to the model:

```
warning at line -809, col 8:
declaration uses `sorry`

warning at line -766, col 8:
declaration uses `sorry`

warning at line -709, col 8:
declaration uses `sorry`

warning at line -682, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -659, col 8:
declaration uses `sorry`

warning at line -613, col 8:
declaration uses `sorry`

warning at line -449, col 8:
declaration uses `sorry`

warning at line -400, col 8:
declaration uses `sorry`

warning at line -373, col 8:
declaration uses `sorry`

warning at line -311, col 8:
declaration uses `sorry`

warning at line -292, col 8:
declaration uses `sorry`

warning at line -272, col 8:
declaration uses `sorry`

warning at line -257, col 8:
declaration uses `sorry`

warning at line -241, col 8:
declaration uses `sorry`

warning at line -212, col 8:
declaration uses `sorry`

warning at line -198, col 8:
declaration uses `sorry`

warning at line -157, col 8:
declaration uses `sorry`

warning at line -123, col 8:
declaration uses `sorry`

warning at line -99, col 8:
declaration uses `sorry`

warning at line -66, col 8:
declaration uses `sorry`

warning at line -49, col 8:
declaration uses `sorry`

warning at line -37, col 8:
declaration uses `sorry`

warning at line -22, col 8:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · success

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_1 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.05753 |

<details>
<summary>final code</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_1 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A := by
  dsimp only
  unfold IsAbelianSubgroup
  first
  | (intro x hx y hy
     change x ∈ φ.range at hx
     change y ∈ φ.range at hy
     rw [MonoidHom.mem_range] at hx hy
     obtain ⟨a, rfl⟩ := hx
     obtain ⟨b, rfl⟩ := hy
     rw [← map_mul, ← map_mul, mul_comm a b])
  | (intro x y
     apply Subtype.ext
     change (x : Automorphism m) * (y : Automorphism m) =
       (y : Automorphism m) * (x : Automorphism m)
     have hx : (x : Automorphism m) ∈ φ.range := x.2
     have hy : (y : Automorphism m) ∈ φ.range := y.2
     rw [MonoidHom.mem_range] at hx hy
     obtain ⟨a, ha⟩ := hx
     obtain ⟨b, hb⟩ := hy
     rw [← ha, ← hb]
     rw [← map_mul, ← map_mul, mul_comm a b])
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | unexpected token 'namespace'; expected 'lemma' | 4 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

theorem baerSpecker_not_transitive_selfSimilar_representation_goal_1 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A := by
  dsimp only
  unfold IsAbelianSubgroup
  first
  | (intro x hx y hy
     change x ∈ φ.range at hx
     change y ∈ φ.range at hy
     obtain ⟨a, rfl⟩ := hx
     obtain ⟨b, rfl⟩ := hy
     change φ a * φ b = φ b * φ a
     rw [← map_mul, ← map_mul, mul_comm])
  | (intro x y
     have hx : (x : Automorphism m) ∈ φ.range := x.2
     have hy : (y : Automorphism m) ∈ φ.range := y.2
     obtain ⟨a, ha⟩ := hx
     obtain ⟨b, hb⟩ := hy
     first
     | (apply Subtype.ext
        change (x : Automorphism m) * (y : Automorphism m) =
          (y : Automorphism m) * (x : Automorphism m)
        rw [← ha, ← hb]
        change φ a * φ b = φ b * φ a
        rw [← map_mul, ← map_mul, mul_comm])
     | (change (x : Automorphism m) * (y : Automorphism m) =
          (y : Automorphism m) * (x : Automorphism m)
        rw [← ha, ← hb]
        change φ a * φ b = φ b * φ a
        rw [← map_mul, ← map_mul, mul_comm]))

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
error at line -1, col 62:
unexpected token 'namespace'; expected 'lemma'
```

- loogle `IsAbelianSubgroup` → (no hits) · error: unknown identifier 'IsAbelianSubgroup'

- leansearch `subgroup of commutative group is commutative` → `Subgroup.commGroup_isMulCommutative`, `Subgroup.toCommGroup`, `SubgroupClass.toCommGroup`, `Subgroup.mul_comm_of_mem_isMulCommutative`, `AddSubgroup.toAddCommGroup`, `AddSubgroup.addSubgroupOf_isAddCommutative`, `AddSubgroup.addCommGroup_isAddCommutative`, `AddSubgroupClass.toAddCommGroup` (dropped 1)

- leansearch `range of monoid hom from commutative group is commutative` → `MonoidHom.instCommGroup`, `Subgroup.map_isMulCommutative`, `MonoidHom.range`, `MonoidHom.mrange`, `MonoidWithZeroHom.instCommMonoidWithZeroSubtypeMemSubmonoidMrange`, `MonoidWithZeroHom.instCommGroupWithZeroSubtypeMemSubmonoidMrange`, `MonoidHom.instCommMonoid`, `MonoidHom.commGroupOfSurjective` (dropped 2)

- loogle `MonoidHom.mem_range` → `MonoidHom.mem_range`

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_1 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A := by
  dsimp only
  unfold IsAbelianSubgroup
  first
  | (intro x hx y hy
     change x ∈ φ.range at hx
     change y ∈ φ.range at hy
     rw [MonoidHom.mem_range] at hx hy
     obtain ⟨a, rfl⟩ := hx
     obtain ⟨b, rfl⟩ := hy
     rw [← map_mul, ← map_mul, mul_comm a b])
  | (intro x y
     apply Subtype.ext
     change (x : Automorphism m) * (y : Automorphism m) =
       (y : Automorphism m) * (x : Automorphism m)
     have hx : (x : Automorphism m) ∈ φ.range := x.2
     have hy : (y : Automorphism m) ∈ φ.range := y.2
     rw [MonoidHom.mem_range] at hx hy
     obtain ⟨a, ha⟩ := hx
     obtain ⟨b, hb⟩ := hy
     rw [← ha, ← hb]
     rw [← map_mul, ← map_mul, mul_comm a b])
```

Compiler feedback sent back to the model:

```
warning at line -809, col 8:
declaration uses `sorry`

warning at line -766, col 8:
declaration uses `sorry`

warning at line -709, col 8:
declaration uses `sorry`

warning at line -682, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -659, col 8:
declaration uses `sorry`

warning at line -613, col 8:
declaration uses `sorry`

warning at line -449, col 8:
declaration uses `sorry`

warning at line -400, col 8:
declaration uses `sorry`

warning at line -373, col 8:
declaration uses `sorry`

warning at line -311, col 8:
declaration uses `sorry`

warning at line -292, col 8:
declaration uses `sorry`

warning at line -272, col 8:
declaration uses `sorry`

warning at line -257, col 8:
declaration uses `sorry`

warning at line -241, col 8:
declaration uses `sorry`

warning at line -212, col 8:
declaration uses `sorry`

warning at line -198, col 8:
declaration uses `sorry`

warning at line -157, col 8:
declaration uses `sorry`

warning at line -123, col 8:
declaration uses `sorry`

warning at line -99, col 8:
declaration uses `sorry`

warning at line -66, col 8:
declaration uses `sorry`

warning at line -49, col 8:
declaration uses `sorry`

warning at line -37, col 8:
declaration uses `sorry`

warning at line -22, col 8:
declaration uses `sorry`

warning at line 2, col 59:
Variable name `hφ_faith` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 3, col 3:
Variable name `hφ_trans` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 3, col 45:
Variable name `hφ_sc` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 10, col 5:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 11, col 5:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 12, col 5:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 13, col 5:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 14, col 5:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 15, col 5:
this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`

warning at line 10, col 5:
'change x ∈ φ.range at hx' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 11, col 5:
'change y ∈ φ.range at hy' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 12, col 5:
'rw [MonoidHom.mem_range] at hx hy' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 13, col 5:
'obtain ⟨a, rfl⟩ := hx' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 14, col 5:
'obtain ⟨b, rfl⟩ := hy' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`

warning at line 15, col 5:
'rw [← map_mul, ← map_mul, mul_comm a b]' tactic does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
```

</details>

#### Goal 2 · success

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_2 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A → IsTransitive m A := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00590 |

<details>
<summary>final code</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_2 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A → IsTransitive m A := by
  dsimp only
  intro _
  exact hφ_trans
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_2 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A → IsTransitive m A := by
  dsimp only
  intro _
  exact hφ_trans
```

Compiler feedback sent back to the model:

```
warning at line -809, col 8:
declaration uses `sorry`

warning at line -766, col 8:
declaration uses `sorry`

warning at line -709, col 8:
declaration uses `sorry`

warning at line -682, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -659, col 8:
declaration uses `sorry`

warning at line -613, col 8:
declaration uses `sorry`

warning at line -449, col 8:
declaration uses `sorry`

warning at line -400, col 8:
declaration uses `sorry`

warning at line -373, col 8:
declaration uses `sorry`

warning at line -311, col 8:
declaration uses `sorry`

warning at line -292, col 8:
declaration uses `sorry`

warning at line -272, col 8:
declaration uses `sorry`

warning at line -257, col 8:
declaration uses `sorry`

warning at line -241, col 8:
declaration uses `sorry`

warning at line -212, col 8:
declaration uses `sorry`

warning at line -198, col 8:
declaration uses `sorry`

warning at line -157, col 8:
declaration uses `sorry`

warning at line -123, col 8:
declaration uses `sorry`

warning at line -99, col 8:
declaration uses `sorry`

warning at line -66, col 8:
declaration uses `sorry`

warning at line -49, col 8:
declaration uses `sorry`

warning at line -37, col 8:
declaration uses `sorry`

warning at line -22, col 8:
declaration uses `sorry`

warning at line 2, col 59:
Variable name `hφ_faith` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 3, col 45:
Variable name `hφ_sc` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`
```

</details>

#### Goal 3 · success

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_3 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A → IsTransitive m A → IsStateClosed m A := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.01783 |

<details>
<summary>final code</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_3 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A → IsTransitive m A → IsStateClosed m A := by
  show IsAbelianSubgroup (representationImage φ) →
    IsTransitive m (representationImage φ) →
    IsStateClosed m (representationImage φ)
  intro _ _
  exact hφ_sc
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Type mismatch: After simplification, term | 0 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_3 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A → IsTransitive m A → IsStateClosed m A := by
  intro _ _
  simpa [IsStateClosedRepresentation] using hφ_sc
```

Compiler feedback sent back to the model:

```
error at line 7, col 2:
Type mismatch: After simplification, term
  hφ_sc
 has type
  IsStateClosed m (representationImage φ)
but is expected to have type
  IsTransitive m A✝ → IsStateClosed m A✝
```

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_3 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A → IsTransitive m A → IsStateClosed m A := by
  show IsAbelianSubgroup (representationImage φ) →
    IsTransitive m (representationImage φ) →
    IsStateClosed m (representationImage φ)
  intro _ _
  exact hφ_sc
```

Compiler feedback sent back to the model:

```
warning at line -809, col 8:
declaration uses `sorry`

warning at line -766, col 8:
declaration uses `sorry`

warning at line -709, col 8:
declaration uses `sorry`

warning at line -682, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -659, col 8:
declaration uses `sorry`

warning at line -613, col 8:
declaration uses `sorry`

warning at line -449, col 8:
declaration uses `sorry`

warning at line -400, col 8:
declaration uses `sorry`

warning at line -373, col 8:
declaration uses `sorry`

warning at line -311, col 8:
declaration uses `sorry`

warning at line -292, col 8:
declaration uses `sorry`

warning at line -272, col 8:
declaration uses `sorry`

warning at line -257, col 8:
declaration uses `sorry`

warning at line -241, col 8:
declaration uses `sorry`

warning at line -212, col 8:
declaration uses `sorry`

warning at line -198, col 8:
declaration uses `sorry`

warning at line -157, col 8:
declaration uses `sorry`

warning at line -123, col 8:
declaration uses `sorry`

warning at line -99, col 8:
declaration uses `sorry`

warning at line -66, col 8:
declaration uses `sorry`

warning at line -49, col 8:
declaration uses `sorry`

warning at line -37, col 8:
declaration uses `sorry`

warning at line -22, col 8:
declaration uses `sorry`

warning at line 2, col 59:
Variable name `hφ_faith` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 3, col 3:
Variable name `hφ_trans` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`
```

</details>

#### Goal 4 · failed

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_4 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A →
    IsTransitive m A →
      IsStateClosed m A →
        ∀ (Astar : Subgroup (Automorphism m)),
          ↑Astar = diagonalTopologicalClosure m A →
            IsIsomorphicToFinitelyPresentedPowerSeriesModule ↥Astar →
              (IsTorsionFreeGroup ↥Astar → IsFinitelyGeneratedModuleOverZMod m ↥Astar ∧ IsProMGroup m ↥Astar) →
                IsTorsionFreeGroup ↥Astar := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / repetition |
| attempts | 2 |
| cost | $0.10684 |

<details>
<summary>final code</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_4 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A →
    IsTransitive m A →
      IsStateClosed m A →
        ∀ (Astar : Subgroup (Automorphism m)),
          ↑Astar = diagonalTopologicalClosure m A →
            IsIsomorphicToFinitelyPresentedPowerSeriesModule ↥Astar →
              (IsTorsionFreeGroup ↥Astar → IsFinitelyGeneratedModuleOverZMod m ↥Astar ∧ IsProMGroup m ↥Astar) →
                IsTorsionFreeGroup ↥Astar := by
  intro hA_ab hA_trans hA_sc Astar hAstar hIso hCond
  exfalso
  exact baerSpecker_not_transitive_selfSimilar_representation m φ hφ_faith hφ_trans hφ_sc
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Unknown identifier `baerSpecker_not_transitive_selfSimilar_representation` | 0 |
| 2 | ✘ | ✘ | ✘ | Unknown identifier `baerSpecker_not_transitive_selfSimilar_representation` | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_4 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A →
    IsTransitive m A →
      IsStateClosed m A →
        ∀ (Astar : Subgroup (Automorphism m)),
          ↑Astar = diagonalTopologicalClosure m A →
            IsIsomorphicToFinitelyPresentedPowerSeriesModule ↥Astar →
              (IsTorsionFreeGroup ↥Astar → IsFinitelyGeneratedModuleOverZMod m ↥Astar ∧ IsProMGroup m ↥Astar) →
                IsTorsionFreeGroup ↥Astar := by
  intro hA_ab hA_trans hA_sc Astar hAstar hIso hCond
  exfalso
  exact baerSpecker_not_transitive_selfSimilar_representation m φ hφ_faith hφ_trans hφ_sc
```

Compiler feedback sent back to the model:

```
error at line 15, col 8:
Unknown identifier `baerSpecker_not_transitive_selfSimilar_representation`
```

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem baerSpecker_not_transitive_selfSimilar_representation_goal_4 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A →
    IsTransitive m A →
      IsStateClosed m A →
        ∀ (Astar : Subgroup (Automorphism m)),
          ↑Astar = diagonalTopologicalClosure m A →
            IsIsomorphicToFinitelyPresentedPowerSeriesModule ↥Astar →
              (IsTorsionFreeGroup ↥Astar → IsFinitelyGeneratedModuleOverZMod m ↥Astar ∧ IsProMGroup m ↥Astar) →
                IsTorsionFreeGroup ↥Astar := by
  intro hA_ab hA_trans hA_sc Astar hAstar hIso hCond
  exfalso
  exact baerSpecker_not_transitive_selfSimilar_representation m φ hφ_faith hφ_trans hφ_sc
```

Compiler feedback sent back to the model:

```
error at line 15, col 8:
Unknown identifier `baerSpecker_not_transitive_selfSimilar_representation`
```

</details>

### Assembled proof, main run

From `runs/proofs_assembled_main.jsonl` (reassembled from the logged goals; this is what the main-run outcome is based on).

| field | value |
|---|---|
| compiles | ✔ |
| uses sorry | ✔ |
| timed out | ✘ |
| axioms | propext, sorryAx, Classical.choice, Quot.sound |
| errors (distinct) | — |

<details>
<summary>assembled Lean file</summary>

```lean
namespace Goal_1

theorem baerSpecker_not_transitive_selfSimilar_representation_goal_1 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A := by
  dsimp only
  unfold IsAbelianSubgroup
  first
  | (intro x hx y hy
     change x ∈ φ.range at hx
     change y ∈ φ.range at hy
     rw [MonoidHom.mem_range] at hx hy
     obtain ⟨a, rfl⟩ := hx
     obtain ⟨b, rfl⟩ := hy
     rw [← map_mul, ← map_mul, mul_comm a b])
  | (intro x y
     apply Subtype.ext
     change (x : Automorphism m) * (y : Automorphism m) =
       (y : Automorphism m) * (x : Automorphism m)
     have hx : (x : Automorphism m) ∈ φ.range := x.2
     have hy : (y : Automorphism m) ∈ φ.range := y.2
     rw [MonoidHom.mem_range] at hx hy
     obtain ⟨a, ha⟩ := hx
     obtain ⟨b, hb⟩ := hy
     rw [← ha, ← hb]
     rw [← map_mul, ← map_mul, mul_comm a b])

end Goal_1

namespace Goal_2

theorem baerSpecker_not_transitive_selfSimilar_representation_goal_2 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A → IsTransitive m A := by
  dsimp only
  intro _
  exact hφ_trans

end Goal_2

namespace Goal_3

theorem baerSpecker_not_transitive_selfSimilar_representation_goal_3 (m : ℕ+)
  (φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ))) (hφ_faith : IsFaithfulRepresentation φ)
  (hφ_trans : IsTransitiveRepresentation φ) (hφ_sc : IsStateClosedRepresentation φ) :
  let A := representationImage φ;
  IsAbelianSubgroup A → IsTransitive m A → IsStateClosed m A := by
  show IsAbelianSubgroup (representationImage φ) →
    IsTransitive m (representationImage φ) →
    IsStateClosed m (representationImage φ)
  intro _ _
  exact hφ_sc

end Goal_3

theorem baerSpecker_not_transitive_selfSimilar_representation
    (m : ℕ+) :
    ¬ ∃ φ : RepresentationOfDegree m (Multiplicative (ℕ → ℤ)),
      IsFaithfulRepresentation φ ∧
      IsTransitiveRepresentation φ ∧
      IsStateClosedRepresentation φ := by
  rintro ⟨φ, hφ_faith, hφ_trans, hφ_sc⟩
  let A : Subgroup (Automorphism m) := representationImage φ
  have hA_ab : IsAbelianSubgroup A := by
    (first | (apply Goal_1.baerSpecker_not_transitive_selfSimilar_representation_goal_1 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_1.baerSpecker_not_transitive_selfSimilar_representation_goal_1])
  have hA_trans : IsTransitive m A := by
    (first | (apply Goal_2.baerSpecker_not_transitive_selfSimilar_representation_goal_2 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_2.baerSpecker_not_transitive_selfSimilar_representation_goal_2])
  have hA_sc : IsStateClosed m A := by
    (first | (apply Goal_3.baerSpecker_not_transitive_selfSimilar_representation_goal_3 <;> (first | assumption | rfl | (intros; assumption) | simp_all)) | solve_by_elim [Goal_3.baerSpecker_not_transitive_selfSimilar_representation_goal_3])
  obtain ⟨Astar, hAstar_eq, hAstar_fp, hAstar_tf_imp⟩ :=
    BS10_theorem1_diagonalTopologicalClosure m A hA_ab hA_trans hA_sc
  have hAstar_tf : IsTorsionFreeGroup Astar := by
    sorry
  have hAstar_fg : IsFinitelyGeneratedModuleOverZMod m Astar := by
    sorry
  have hAstar_proM : IsProMGroup m Astar := by
    sorry
  have hA_le_Astar : A ≤ Astar := by
    sorry
  have hAstar_embeds_finite_padic :
      ∃ (n : ℕ) (p : Fin n → ℕ) (hp : ∀ i, Fact (Nat.Prime (p i))),
        ∃ g : Astar →* Multiplicative (∀ i : Fin n, @PadicInt (p i) (hp i)),
          Function.Injective g := by
    sorry
  have hA_embeds_finite_padic :
      ∃ (n : ℕ) (p : Fin n → ℕ) (hp : ∀ i, Fact (Nat.Prime (p i))),
        ∃ f : (ℕ → ℤ) →+ (∀ i : Fin n, @PadicInt (p i) (hp i)),
          Function.Injective f := by
    sorry
  obtain ⟨n, p, hp, f, hf⟩ := hA_embeds_finite_padic
  exact (baerSpecker_not_embeds_finite_product_padicInt n p hp) ⟨f, hf⟩

#print axioms baerSpecker_not_transitive_selfSimilar_representation
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
