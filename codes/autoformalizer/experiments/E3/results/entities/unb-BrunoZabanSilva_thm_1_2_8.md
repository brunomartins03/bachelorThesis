# unb-BrunoZabanSilva_thm_1_2_8

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | theorem |
| dependency depth | 3 |
| PDF page / label / title | 26 / 1.2.8 / [BS10], Theorem 1 |
| section | The Diagonal-Topological closure |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✘) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (wrong object) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $A$ be an abelian transitive self-similar group of degree $m$. Then

\begin{itemize}
  \item[i)] the group $A^{*}$ is isomorphic to a finitely presented $\mathbb{Z}[[x]]$-module;
  \item[ii)] if $A^{*}$ is torsion-free then it is a finitely generated $\mathbb{Z}_{m}$-module that is also a pro-m group.
\end{itemize}
```

## Informal proof

None in the document.

## Notation (from Stage A)

None.

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md), [unb-BrunoZabanSilva_def_1_2_4](unb-BrunoZabanSilva_def_1_2_4.md) |
| statement or proof depends on | [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md), [unb-BrunoZabanSilva_def_1_2_4](unb-BrunoZabanSilva_def_1_2_4.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib lacks the theory of self-similar groups, their abelian transitive structure, and the associated module/pro-m group results, so the theorem is not formalizable from the cited generic module declarations alone.

LeanSearch top hits: `Module.Presentation.finitePresentation`, `AddMonoid.FG.to_moduleFinite_int`, `Module.Presentation.finite`, `Module.Finite.trans`, `Module.Finite.iff_addGroup_fg`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.03146 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

universe u

/-- A group is isomorphic to the additive group of a finitely presented
`ℤ[[x]]`-module. -/
def IsIsomorphicToFinitelyPresentedPowerSeriesModule
    (G : Type*) [Group G] : Prop :=
  ∃ (M : Type) (inst : AddCommGroup M),
    letI := inst
    ∃ (instM : Module (PowerSeries ℤ) M),
      letI := instM
      Module.FinitePresentation (PowerSeries ℤ) M ∧
        Nonempty (G ≃* Multiplicative M)

/-- A group is isomorphic to the additive group of a finitely generated
module over `ZMod m`. -/
def IsFinitelyGeneratedModuleOverZMod
    (m : ℕ+) (G : Type*) [Group G] : Prop :=
  ∃ (M : Type) (inst : AddCommGroup M),
    letI := inst
    ∃ (instM : Module (ZMod m.val) M),
      letI := instM
      Module.Finite (ZMod m.val) M ∧
        Nonempty (G ≃* Multiplicative M)

/-- A group is torsion-free. -/
def IsTorsionFreeGroup (G : Type*) [Group G] : Prop :=
  ∀ g : G, g ≠ 1 → ∀ n : ℕ, n ≠ 0 → g ^ n ≠ 1

/-- A group is pro-`m`: it is isomorphic to a profinite group all of whose finite
quotients have order a power of `m`. -/
def IsProMGroup (m : ℕ+) (G : Type u) [Group G] : Prop :=
  ∃ P : ProfiniteGrp.{u}, Nonempty (G ≃* ↥P) ∧
    ∀ N : Subgroup (↥P), N.Normal →
      ∃ k : ℕ, Nat.card (↥P ⧸ N) = m.val ^ k

/-- [BS10], Theorem 1, for the diagonal-topological closure: if `A` is an abelian
transitive state-closed (self-similar) subgroup of `𝒜_m`, then its
diagonal-topological closure `A*` is isomorphic to a finitely presented
`ℤ[[x]]`-module; and if `A*` is torsion-free, then it is a finitely generated
`ℤ_m`-module and a pro-`m` group. -/
theorem BS10_theorem1_diagonalTopologicalClosure
    (m : ℕ+) (A : Subgroup (Automorphism m))
    (hA_ab : IsAbelianSubgroup A)
    (hA_trans : IsTransitive m A)
    (hA_sc : IsStateClosed m A) :
    ∃ Astar : Subgroup (Automorphism m),
      (Astar : Set (Automorphism m)) = diagonalTopologicalClosure m A ∧
      IsIsomorphicToFinitelyPresentedPowerSeriesModule Astar ∧
      (IsTorsionFreeGroup Astar →
        IsFinitelyGeneratedModuleOverZMod m Astar ∧ IsProMGroup m Astar) := by
  sorry

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: wrong object

Lean back-translated to English by Haiku:

```markdown
## Mathematical reading

**Setting.** Fix a positive integer $m$ (as a `ℕ+`). Let $\mathcal{A}_m$ denote `Automorphism m`, the automorphism group of the one-rooted $m$-regular tree. Let $A \le \mathcal{A}_m$ be a subgroup. The predicates `IsAbelianSubgroup`, `IsTransitive m`, `IsStateClosed m`, and `diagonalTopologicalClosure m` are not defined in this snippet, so I treat them as given.

**Hypotheses on $A$:**
1. $A$ is abelian.
2. $A$ is transitive (`IsTransitive m A`).
3. $A$ is state-closed (`IsStateClosed m A`, i.e. self-similar).

**Conclusion.** There exists a subgroup $A^* \le \mathcal{A}_m$ such that:

1. **Equality of underlying sets:** $A^*$ equals the diagonal-topological closure of $A$ in $\mathcal{A}_m$.
2. **Power-series module structure:** $A^*$ is isomorphic to the additive group of a finitely presented $\mathbb{Z}[[x]]$-module. That is, there exist an abelian group $M$, a $\mathbb{Z}[[x]]$-module structure on $M$ with $M$ finitely presented over $\mathbb{Z}[[x]]$, and a group isomorphism $A^* \cong (M,+)$ (written as $\mathrm{Multiplicative}\,M$).
3. **Conditional conclusion:** If $A^*$ is torsion-free, meaning every $g \ne 1$ in $A^*$ satisfies $g^n \ne 1$ for all $n \ge 1$, then both of the following hold:
   - (a) $A^*$ is isomorphic to the additive group of a finitely generated $\mathbb{Z}/m\mathbb{Z}$-module $M$.
   - (b) $A^*$ is pro-$m$: there is a profinite group $P$ with $A^* \cong P$ as abstract groups, such that for every normal subgroup $N \le P$, the quotient $P/N$ has cardinality $m^k$ for some $k \in \mathbb{N}$.

In symbols, with $\mathrm{Mult}$ denoting `Multiplicative`:

$$
\begin{aligned}
&\text{Given } A \le \mathcal{A}_m \text{ abelian, transitive, state-closed,}\\
&\exists A^* \le \mathcal{A}_m:\quad A^* = \overline{A}^{\,\mathrm{diag}}\ \wedge\ \exists\,M\ \text{f.p. } \mathbb{Z}[[x]]\text{-module}, A^*\cong \mathrm{Mult}(M)\ \wedge\\
&\qquad \big(A^*\text{ torsion-free} \Rightarrow \big(A^*\cong\mathrm{Mult}(N) \text{ for a f.g. } \mathbb{Z}/m\text{-module } N\ \wedge\ A^*\text{ is pro-}m\big)\big).
\end{aligned}
$$

## Remarks on the formalization

- **Pro-$m$ definition.** `IsProMGroup` requires `Nat.card (P ⧸ N) = m^k` for *every* normal subgroup $N$ of $P$, not only open ones. In Lean, `Nat.card` of an infinite type is $0$, and $0 \ne m^k$ since $m \ge 1$. Taking $N = \{1\}$ therefore forces $P$ to be finite. So as written, `IsProMGroup` holds only for finite $P$, which does not match the intended notion of a pro-$m$ group. The informal docstring says "all of whose finite quotients have order a power of $m$," which would restrict the condition to open normal subgroups. The stated theorem may be false or vacuous in its torsion-free branch because of this.
- **Torsion-free definition.** `IsTorsionFreeGroup` is the standard notion: no nontrivial element has finite order.
- **Docstring vs. statement.** The docstring for the theorem says "$\mathbb{Z}_m$-module," but the Lean code uses `ZMod m`, i.e. $\mathbb{Z}/m\mathbb{Z}$. The formal statement is what I translated.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "wrong object"}
```

The most salient mismatch is in the torsion-free branch. Statement A says "finitely generated $\mathbb{Z}_m$-module", which in context most likely means the $m$-adic integers (the pro-$m$ conclusion points that way). Statement B uses `ZMod m`, i.e. $\mathbb{Z}/m\mathbb{Z}$, which is a different object. The formalized pro-$m$ condition is also not the intended notion, since requiring `Nat.card (P ⧸ N) = m^k` for every normal subgroup $N$ forces $P$ to be finite. That makes the conclusion different from the original as well, so the two statements are not equivalent.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | Failed to infer universe levels in type of binder `N`; Failed to infer universe levels in type of binder `P` | 8 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- A group is isomorphic to the additive group of a finitely presented
`ℤ[[x]]`-module. -/
def IsIsomorphicToFinitelyPresentedPowerSeriesModule
    (G : Type*) [Group G] : Prop :=
  ∃ (M : Type) (inst : AddCommGroup M),
    letI := inst
    ∃ (instM : Module (PowerSeries ℤ) M),
      letI := instM
      Module.FinitePresentation (PowerSeries ℤ) M ∧
        Nonempty (G ≃* Multiplicative M)

/-- A group is isomorphic to the additive group of a finitely generated
module over `ZMod m`. -/
def IsFinitelyGeneratedModuleOverZMod
    (m : ℕ+) (G : Type*) [Group G] : Prop :=
  ∃ (M : Type) (inst : AddCommGroup M),
    letI := inst
    ∃ (instM : Module (ZMod m.val) M),
      letI := instM
      Module.Finite (ZMod m.val) M ∧
        Nonempty (G ≃* Multiplicative M)

/-- A group is torsion-free. -/
def IsTorsionFreeGroup (G : Type*) [Group G] : Prop :=
  ∀ g : G, g ≠ 1 → ∀ n : ℕ, n ≠ 0 → g ^ n ≠ 1

/-- A group is pro-`m`: it is isomorphic to a profinite group all of whose finite
quotients have order a power of `m`. -/
def IsProMGroup (m : ℕ+) (G : Type*) [Group G] : Prop :=
  ∃ P : ProfiniteGrp, Nonempty (G ≃* ↥P) ∧
    ∀ N : Subgroup (↥P), N.Normal →
      ∃ k : ℕ, Nat.card (↥P ⧸ N) = m.val ^ k

/-- [BS10], Theorem 1, for the diagonal-topological closure: if `A` is an abelian
transitive state-closed (self-similar) subgroup of `𝒜_m`, then its
diagonal-topological closure `A*` is isomorphic to a finitely presented
`ℤ[[x]]`-module; and if `A*` is torsion-free, then it is a finitely generated
`ℤ_m`-module and a pro-`m` group. -/
theorem BS10_theorem1_diagonalTopologicalClosure
    (m : ℕ+) (A : Subgroup (Automorphism m))
    (hA_ab : IsAbelianSubgroup A)
    (hA_trans : IsTransitive m A)
    (hA_sc : IsStateClosed m A) :
    ∃ Astar : Subgroup (Automorphism m),
      (Astar : Set (Automorphism m)) = diagonalTopologicalClosure m A ∧
      IsIsomorphicToFinitelyPresentedPowerSeriesModule Astar ∧
      (IsTorsionFreeGroup Astar →
        IsFinitelyGeneratedModuleOverZMod m Astar ∧ IsProMGroup m Astar) := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
error at line 33, col 6:
Failed to infer universe levels in type of binder `N`
  Subgroup.{?u.25} (TopCat.carrier.{?u.25} (CompHausLike.toTop.{?u.25} (ProfiniteGrp.toProfinite.{?u.25} P)))

error at line 32, col 4:
Failed to infer universe levels in type of binder `P`
  ProfiniteGrp.{?u.25}
```

- loogle `PowerSeries` → `PowerSeries`, `PowerSeries.X`, `PowerSeries.mk`, `Polynomial.toPowerSeries`, `PowerSeries.instSubsingleton`, `Polynomial.coeToPowerSeries`, `PowerSeries.subsingleton_iff`, `Polynomial.coe_injective`

- loogle `Module.FinitePresentation` → `Module.FinitePresentation`, `instFinitePresentation`, `instFiniteOfFinitePresentation`, `Module.FinitePresentation.of_subsingleton`, `instFinitePresentationForall`, `Module.finitePresentation_of_finite`, `Module.finitePresentation_iff_finite`, `Module.finitePresentation_of_projective`

- loogle `ProfiniteGrp` → `ProfiniteGrp`, `instCategoryProfiniteGrp`, `ProfiniteGrp.ofFiniteGrp`, `ProfiniteGrp.toProfinite`, `instCoeSortProfiniteGrpType`, `ProfiniteGrp.Hom`, `ProfiniteGrp.pi`, `ProfiniteGrp.limit` (dropped 1)

- loogle `IsTorsionFree` → (no hits) · error: unknown identifier 'IsTorsionFree'

- loogle `pro-p` → (no hits) · error: Unknown identifier `pro`

- loogle `IsProP` → (no hits) · error: unknown identifier 'IsProP'

- loogle `ProfiniteGrp.*p*` → (no hits) · error: <input>:1:16: unexpected end of input

- loogle `TorsionFree` → (no hits) · error: unknown identifier 'TorsionFree'

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace OneRootedMRegularTree

universe u

/-- A group is isomorphic to the additive group of a finitely presented
`ℤ[[x]]`-module. -/
def IsIsomorphicToFinitelyPresentedPowerSeriesModule
    (G : Type*) [Group G] : Prop :=
  ∃ (M : Type) (inst : AddCommGroup M),
    letI := inst
    ∃ (instM : Module (PowerSeries ℤ) M),
      letI := instM
      Module.FinitePresentation (PowerSeries ℤ) M ∧
        Nonempty (G ≃* Multiplicative M)

/-- A group is isomorphic to the additive group of a finitely generated
module over `ZMod m`. -/
def IsFinitelyGeneratedModuleOverZMod
    (m : ℕ+) (G : Type*) [Group G] : Prop :=
  ∃ (M : Type) (inst : AddCommGroup M),
    letI := inst
    ∃ (instM : Module (ZMod m.val) M),
      letI := instM
      Module.Finite (ZMod m.val) M ∧
        Nonempty (G ≃* Multiplicative M)

/-- A group is torsion-free. -/
def IsTorsionFreeGroup (G : Type*) [Group G] : Prop :=
  ∀ g : G, g ≠ 1 → ∀ n : ℕ, n ≠ 0 → g ^ n ≠ 1

/-- A group is pro-`m`: it is isomorphic to a profinite group all of whose finite
quotients have order a power of `m`. -/
def IsProMGroup (m : ℕ+) (G : Type u) [Group G] : Prop :=
  ∃ P : ProfiniteGrp.{u}, Nonempty (G ≃* ↥P) ∧
    ∀ N : Subgroup (↥P), N.Normal →
      ∃ k : ℕ, Nat.card (↥P ⧸ N) = m.val ^ k

/-- [BS10], Theorem 1, for the diagonal-topological closure: if `A` is an abelian
transitive state-closed (self-similar) subgroup of `𝒜_m`, then its
diagonal-topological closure `A*` is isomorphic to a finitely presented
`ℤ[[x]]`-module; and if `A*` is torsion-free, then it is a finitely generated
`ℤ_m`-module and a pro-`m` group. -/
theorem BS10_theorem1_diagonalTopologicalClosure
    (m : ℕ+) (A : Subgroup (Automorphism m))
    (hA_ab : IsAbelianSubgroup A)
    (hA_trans : IsTransitive m A)
    (hA_sc : IsStateClosed m A) :
    ∃ Astar : Subgroup (Automorphism m),
      (Astar : Set (Automorphism m)) = diagonalTopologicalClosure m A ∧
      IsIsomorphicToFinitelyPresentedPowerSeriesModule Astar ∧
      (IsTorsionFreeGroup Astar →
        IsFinitelyGeneratedModuleOverZMod m Astar ∧ IsProMGroup m Astar) := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -56, col 8:
declaration uses `sorry`

warning at line -13, col 8:
declaration uses `sorry`

warning at line 43, col 8:
declaration uses `sorry`
```

</details>
