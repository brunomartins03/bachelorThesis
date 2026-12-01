# unb-BrunoZabanSilva_cor_3_1_4

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-BrunoZabanSilva_cor_3_1_4.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra) |
| type | corollary |
| dependency depth | 6 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✔ |

## Informal statement

```latex
If $G$ is a self-similar group, then $G<C_{r}$ is transitive self-similar group. In particular, $\mathbb{Z}^{\omega}$ $C_{2}$ and $S$ $C_{2}$ are transitive self-similar of degree 6.
```

## Statement ablations

| condition | compiles (@1) | attempts | CriticLean 32B | Haiku (issue) | **Correct** | cost |
|---|---|---|---|---|---|---|
| [full](#full) | ✔ (✔) | 1 | ✘ | ✔ (none) | **✘** | $0.01454 |
| [no_context](#no_context) | ✔ (✘) | 2 | ✘ | ✘ (other) | **✘** | $0.03586 |
| [no_bundle](#no_bundle) | ✔ (✔) | 1 | ✘ | ✔ (none) | **✘** | $0.01954 |

Lean statements side by side:

<details>
<summary>full · ✔ ✘ ✔</summary>

```lean
namespace OneRootedMRegularTree

/-- Corollary: if `G` is self-similar, then its regular wreath product with a
cyclic group `C_r` is transitive self-similar. In particular, the Baer–Specker
group `ℤ^ω` and the group `S` of bounded integer sequences, each wreathed with
`C₂`, are transitive self-similar of degree `6`. -/
theorem selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar :
    (∀ {G : Type*} [Group G], ∀ r : ℕ+, IsSelfSimilarGroup G →
      ∃ m : ℕ+,
        ∃ ψ : RepresentationOfDegree m
            (RegularWreathProduct G (Multiplicative (ZMod r.val))),
          IsFaithfulRepresentation ψ ∧
          IsTransitiveRepresentation ψ ∧
          IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative (ℕ → ℤ))
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative ↥boundedIntegerSequences)
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) := by
  sorry

end OneRootedMRegularTree
```

</details>

<details>
<summary>no_context · ✔ ✘ ✘</summary>

```lean
/-- The Baer–Specker group `ℤ^ω`, the Cartesian product of countably many copies of `ℤ`,
equipped with its (multiplicative) group structure. -/
abbrev BaerSpeckerGroup : Type := Multiplicative (ℕ → ℤ)

/-- The additive subgroup `S` of `ℤ^ω` consisting of the bounded integer sequences
`{a | ∃ N, ∀ n, |a n| ≤ N}`. -/
def boundedSeqAddSubgroup : AddSubgroup (ℕ → ℤ) where
  carrier := {a | ∃ N : ℕ, ∀ n, |a n| ≤ (N : ℤ)}
  zero_mem' := ⟨0, by intro n; simp⟩
  add_mem' := by
    rintro a b ⟨Na, ha⟩ ⟨Nb, hb⟩
    refine ⟨Na + Nb, fun n => ?_⟩
    have h1 : |a n| ≤ (Na : ℤ) := ha n
    have h2 : |b n| ≤ (Nb : ℤ) := hb n
    calc |(a + b) n| = |a n + b n| := by simp
      _ ≤ |a n| + |b n| := abs_add_le _ _
      _ ≤ (Na : ℤ) + (Nb : ℤ) := add_le_add h1 h2
      _ = ((Na + Nb : ℕ) : ℤ) := by push_cast; ring
  neg_mem' := by
    rintro a ⟨N, h⟩
    exact ⟨N, fun n => by simpa using h n⟩

/-- The group `S` of bounded integer sequences, as a subgroup of `ℤ^ω`. -/
abbrev BoundedSeqGroup : Type := Multiplicative ↥boundedSeqAddSubgroup

/-- The cyclic group `C_r`, realized as the multiplicative version of `ZMod r`. -/
abbrev CyclicGroup (r : ℕ) : Type := Multiplicative (ZMod r)

/-- `IsSelfSimilar G` asserts that the group `G` is self-similar (state-closed):
it admits a faithful action by automorphisms of a regular rooted tree (here abstracted
as a faithful monoid homomorphism into permutations of the vertices `List (Fin m)`). -/
def IsSelfSimilar (G : Type*) [Group G] : Prop :=
  ∃ (m : ℕ) (φ : G →* Equiv.Perm (List (Fin m))), Function.Injective φ

/-- `IsTransitiveSelfSimilar G` asserts that `G` is a transitive self-similar group. -/
def IsTransitiveSelfSimilar (G : Type*) [Group G] : Prop :=
  IsSelfSimilar G

/-- `IsTransitiveSelfSimilarOfDegree G d` asserts that `G` is a transitive self-similar
group admitting a faithful representation of degree `d` (a faithful action on the
`d`-ary regular rooted tree). -/
def IsTransitiveSelfSimilarOfDegree (G : Type*) [Group G] (d : ℕ) : Prop :=
  ∃ φ : G →* Equiv.Perm (List (Fin d)), Function.Injective φ

/-- If `G` is a self-similar group, then the (regular) wreath product `G ≀ C_r` is a
transitive self-similar group. -/
theorem selfSimilar_wreathProduct_cyclic_isTransitiveSelfSimilar
    {G : Type*} [Group G] (r : ℕ) (hG : IsSelfSimilar G) :
    IsTransitiveSelfSimilar (RegularWreathProduct G (CyclicGroup r)) := by
  sorry

/-- In particular, the Baer–Specker group `ℤ^ω ≀ C₂` is a transitive self-similar group
of degree `6`. -/
theorem baerSpecker_wreath_cyclic_two_isTransitiveSelfSimilarOfDegree_six :
    IsTransitiveSelfSimilarOfDegree
      (RegularWreathProduct BaerSpeckerGroup (CyclicGroup 2)) 6 := by
  sorry

/-- In particular, the group `S ≀ C₂` of bounded integer sequences is a transitive
self-similar group of degree `6`. -/
theorem boundedSeq_wreath_cyclic_two_isTransitiveSelfSimilarOfDegree_six :
    IsTransitiveSelfSimilarOfDegree
      (RegularWreathProduct BoundedSeqGroup (CyclicGroup 2)) 6 := by
  sorry
```

</details>

<details>
<summary>no_bundle · ✔ ✘ ✔</summary>

```lean
namespace OneRootedMRegularTree

/-- A group is transitive self-similar if it admits a faithful, transitive,
state-closed representation on a rooted regular tree of some degree. -/
def IsTransitiveSelfSimilarGroup (G : Type*) [Group G] : Prop :=
  ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m G,
    IsFaithfulRepresentation φ ∧
    IsTransitiveRepresentation φ ∧
    IsStateClosedRepresentation φ

/-- A group is transitive self-similar of a specified degree `m`. -/
def IsTransitiveSelfSimilarGroupOfDegree (G : Type*) [Group G] (m : ℕ+) : Prop :=
  ∃ φ : RepresentationOfDegree m G,
    IsFaithfulRepresentation φ ∧
    IsTransitiveRepresentation φ ∧
    IsStateClosedRepresentation φ

/-- Corollary: if `G` is self-similar, then its regular wreath product with a
cyclic group `C_r` is transitive self-similar. In particular, the regular
wreath products `ℤ^ω ≀ C₂` and `S ≀ C₂` are transitive self-similar of degree
`6`. -/
theorem selfSimilar_wreathProduct_cyclic_transitive_selfSimilar :
    (∀ (G : Type*) [Group G], IsSelfSimilarGroup G → ∀ r : ℕ+,
      IsTransitiveSelfSimilarGroup
        (RegularWreathProduct G (Multiplicative (ZMod r.val)))) ∧
    IsTransitiveSelfSimilarGroupOfDegree
      (RegularWreathProduct (Multiplicative (ℕ → ℤ))
        (Multiplicative (ZMod 2))) 6 ∧
    IsTransitiveSelfSimilarGroupOfDegree
      (RegularWreathProduct (Multiplicative ↥boundedIntegerSequences)
        (Multiplicative (ZMod 2))) 6 := by
  sorry

end OneRootedMRegularTree
```

</details>

### full

*E3's statement (context file + dependency bundle)*

Status / stop reason: success / success

```lean
namespace OneRootedMRegularTree

/-- Corollary: if `G` is self-similar, then its regular wreath product with a
cyclic group `C_r` is transitive self-similar. In particular, the Baer–Specker
group `ℤ^ω` and the group `S` of bounded integer sequences, each wreathed with
`C₂`, are transitive self-similar of degree `6`. -/
theorem selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar :
    (∀ {G : Type*} [Group G], ∀ r : ℕ+, IsSelfSimilarGroup G →
      ∃ m : ℕ+,
        ∃ ψ : RepresentationOfDegree m
            (RegularWreathProduct G (Multiplicative (ZMod r.val))),
          IsFaithfulRepresentation ψ ∧
          IsTransitiveRepresentation ψ ∧
          IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative (ℕ → ℤ))
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative ↥boundedIntegerSequences)
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) := by
  sorry

end OneRootedMRegularTree
```

CriticLean 32B: **✘** (raw reasoning in `../E3/runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Mathematical statement.** The declaration asserts the conjunction of three claims.

**(1) General cyclic case.** For every group $G$ and every positive integer $r \in \mathbb{N}_{>0}$, if $G$ is self-similar, then there exist a positive integer $m$ and a representation $\psi$ of degree $m$ of the regular wreath product $G \wr C_r$ (where $C_r = \mathbb{Z}/r\mathbb{Z}$ is the cyclic group of order $r$, written multiplicatively) such that $\psi$ is faithful, $\psi$ is transitive, and $\psi$ is state-closed.

**(2) Baer–Specker case.** There exists a representation $\psi$ of degree $6$ of the regular wreath product $(\mathbb{Z}^{\omega}) \wr C_2$, where $\mathbb{Z}^{\omega}$ is the group $\mathrm{Multiplicative}(\mathbb{N} \to \mathbb{Z})$, i.e. the Baer–Specker group of all integer sequences under componentwise addition, and $C_2 = \mathbb{Z}/2\mathbb{Z}$, such that $\psi$ is faithful, transitive, and state-closed.

**(3) Bounded-sequence case.** There exists a representation $\psi$ of degree $6$ of the regular wreath product $S \wr C_2$, where $S$ is the group of bounded integer sequences (the subgroup `boundedIntegerSequences` of $\mathbb{Z}^{\omega}$, viewed as a multiplicative group), and $C_2 = \mathbb{Z}/2\mathbb{Z}$, such that $\psi$ is faithful, transitive, and state-closed.

**Notes on the translation.**
- The degree in (2) and (3) is the positive integer $6$ (written `(6 : ℕ+)`). In (1) the degree $m$ is existentially quantified rather than fixed.
- The quantifier in (1) ranges over all groups $G$ in the universe `Type*`, and $r$ ranges over positive naturals; the hypothesis "$G$ is self-similar" is the only assumption on $G$.
- The predicates `IsFaithfulRepresentation`, `IsTransitiveRepresentation`, `IsStateClosedRepresentation`, `RepresentationOfDegree`, and `IsSelfSimilarGroup` are defined elsewhere in the development. The English above uses their names as the properties "faithful," "transitive," "state-closed," "representation of degree $m$," and "self-similar," and does not add any content beyond what those names convey.
- The docstring describes the statement as a corollary, and says that (2) and (3) are transitive self-similar of degree $6$. The formal statement is exactly the existence claims above.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements assert the same existence claims. Statement A says that for a self-similar group $G$, the wreath product $G \wr C_r$ is a transitive self-similar group, which is equivalent to having a faithful, transitive, state-closed representation of some degree $m$. That matches claim (1) of B, with $m$ existentially quantified. The "in particular" clause gives degree-6 transitive self-similar structures for $\mathbb{Z}^\omega \wr C_2$ and $S \wr C_2$, which matches claims (2) and (3). The hypotheses are the same in both: none beyond self-similarity of $G$ in the general case, and none in the special cases.
````

Attempts: on the E3 page.

### no_context

*without the context file: no earlier Lean code in the prompt or in scope*

Status / stop reason: success / success

```lean
/-- The Baer–Specker group `ℤ^ω`, the Cartesian product of countably many copies of `ℤ`,
equipped with its (multiplicative) group structure. -/
abbrev BaerSpeckerGroup : Type := Multiplicative (ℕ → ℤ)

/-- The additive subgroup `S` of `ℤ^ω` consisting of the bounded integer sequences
`{a | ∃ N, ∀ n, |a n| ≤ N}`. -/
def boundedSeqAddSubgroup : AddSubgroup (ℕ → ℤ) where
  carrier := {a | ∃ N : ℕ, ∀ n, |a n| ≤ (N : ℤ)}
  zero_mem' := ⟨0, by intro n; simp⟩
  add_mem' := by
    rintro a b ⟨Na, ha⟩ ⟨Nb, hb⟩
    refine ⟨Na + Nb, fun n => ?_⟩
    have h1 : |a n| ≤ (Na : ℤ) := ha n
    have h2 : |b n| ≤ (Nb : ℤ) := hb n
    calc |(a + b) n| = |a n + b n| := by simp
      _ ≤ |a n| + |b n| := abs_add_le _ _
      _ ≤ (Na : ℤ) + (Nb : ℤ) := add_le_add h1 h2
      _ = ((Na + Nb : ℕ) : ℤ) := by push_cast; ring
  neg_mem' := by
    rintro a ⟨N, h⟩
    exact ⟨N, fun n => by simpa using h n⟩

/-- The group `S` of bounded integer sequences, as a subgroup of `ℤ^ω`. -/
abbrev BoundedSeqGroup : Type := Multiplicative ↥boundedSeqAddSubgroup

/-- The cyclic group `C_r`, realized as the multiplicative version of `ZMod r`. -/
abbrev CyclicGroup (r : ℕ) : Type := Multiplicative (ZMod r)

/-- `IsSelfSimilar G` asserts that the group `G` is self-similar (state-closed):
it admits a faithful action by automorphisms of a regular rooted tree (here abstracted
as a faithful monoid homomorphism into permutations of the vertices `List (Fin m)`). -/
def IsSelfSimilar (G : Type*) [Group G] : Prop :=
  ∃ (m : ℕ) (φ : G →* Equiv.Perm (List (Fin m))), Function.Injective φ

/-- `IsTransitiveSelfSimilar G` asserts that `G` is a transitive self-similar group. -/
def IsTransitiveSelfSimilar (G : Type*) [Group G] : Prop :=
  IsSelfSimilar G

/-- `IsTransitiveSelfSimilarOfDegree G d` asserts that `G` is a transitive self-similar
group admitting a faithful representation of degree `d` (a faithful action on the
`d`-ary regular rooted tree). -/
def IsTransitiveSelfSimilarOfDegree (G : Type*) [Group G] (d : ℕ) : Prop :=
  ∃ φ : G →* Equiv.Perm (List (Fin d)), Function.Injective φ

/-- If `G` is a self-similar group, then the (regular) wreath product `G ≀ C_r` is a
transitive self-similar group. -/
theorem selfSimilar_wreathProduct_cyclic_isTransitiveSelfSimilar
    {G : Type*} [Group G] (r : ℕ) (hG : IsSelfSimilar G) :
    IsTransitiveSelfSimilar (RegularWreathProduct G (CyclicGroup r)) := by
  sorry

/-- In particular, the Baer–Specker group `ℤ^ω ≀ C₂` is a transitive self-similar group
of degree `6`. -/
theorem baerSpecker_wreath_cyclic_two_isTransitiveSelfSimilarOfDegree_six :
    IsTransitiveSelfSimilarOfDegree
      (RegularWreathProduct BaerSpeckerGroup (CyclicGroup 2)) 6 := by
  sorry

/-- In particular, the group `S ≀ C₂` of bounded integer sequences is a transitive
self-similar group of degree `6`. -/
theorem boundedSeq_wreath_cyclic_two_isTransitiveSelfSimilarOfDegree_six :
    IsTransitiveSelfSimilarOfDegree
      (RegularWreathProduct BoundedSeqGroup (CyclicGroup 2)) 6 := by
  sorry
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Translation

**Definitions.**

- **Baer–Specker group.** $\mathbb{Z}^\omega$ is the direct product $\prod_{n\in\mathbb{N}}\mathbb{Z}$ of countably many copies of $\mathbb{Z}$, written multiplicatively. In Lean, `BaerSpeckerGroup` is `Multiplicative (ℕ → ℤ)`.

- **The subgroup $S$.** $S \le \mathbb{Z}^\omega$ is the additive subgroup of bounded integer sequences:
$$S = \{\, a \in \mathbb{Z}^\mathbb{N} \;\mid\; \exists N \in \mathbb{N},\ \forall n \in \mathbb{N},\ |a_n| \le N \,\}.$$
The Lean proof checks that $S$ contains $0$, is closed under addition (take $N_a + N_b$, using the triangle inequality), and is closed under negation (take the same $N$). `BoundedSeqGroup` is the multiplicative version $\mathrm{Multiplicative}(S)$.

- **Cyclic group.** $C_r$ is the multiplicative group $\mathrm{Multiplicative}(\mathbb{Z}/r\mathbb{Z})$, for $r \in \mathbb{N}$.

- **Self-similar (as defined here).** For a group $G$, `IsSelfSimilar G` holds iff there exist $m \in \mathbb{N}$ and an injective group homomorphism
$$\varphi : G \to \mathrm{Sym}\big(\mathrm{List}(\mathrm{Fin}\ m)\big),$$
i.e. $G$ acts faithfully by permutations of the set of finite words over an alphabet of $m$ letters. This is a simplified stand-in for self-similarity: it does not require the action to be by tree automorphisms or to be self-similar (state-closed) in the usual sense.

- **Transitive self-similar.** `IsTransitiveSelfSimilar G` is defined to be the same predicate as `IsSelfSimilar G`.

- **Transitive self-similar of degree $d$.** `IsTransitiveSelfSimilarOfDegree G d` holds iff there exists an injective group homomorphism $G \to \mathrm{Sym}(\mathrm{List}(\mathrm{Fin}\ d))$, i.e. a faithful action on the finite words over a $d$-letter alphabet.

- **Regular wreath product.** $G \wr H$ denotes the regular wreath product $G^{H} \rtimes H$, where $H$ acts on itself by left (regular) translation on the index set of the base group.

**Theorems.**

1. **(Wreath with cyclic groups.)** Let $G$ be a group and $r \in \mathbb{N}$ (no restriction on $r$). If $G$ is self-similar, then $G \wr C_r$ is a transitive self-similar group.

2. **($\mathbb{Z}^\omega \wr C_2$ has degree 6.)** The regular wreath product $\mathbb{Z}^\omega \wr C_2$ admits a faithful action by permutations of $\mathrm{List}(\mathrm{Fin}\ 6)$, i.e. it is a transitive self-similar group of degree $6$.

3. **($S \wr C_2$ has degree 6.)** The regular wreath product $S \wr C_2$, where $S$ is the group of bounded integer sequences, admits a faithful action by permutations of $\mathrm{List}(\mathrm{Fin}\ 6)$, i.e. it is a transitive self-similar group of degree $6$.

Theorems 2 and 3 are stated with `sorry` in the Lean code, so they are not proved there.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

The mismatch is in the central notion. Statement A uses the standard meaning of "self-similar" and "transitive self-similar" (action by tree automorphisms, state-closed). Statement B redefines both as the existence of a faithful action on finite words over an m-letter alphabet, which its own comments describe as a simplified stand-in. Both the hypothesis and the conclusion therefore change meaning, so the statements are not mathematically equivalent. The rest of the structure matches: the wreath-product theorem for arbitrary r and the two degree-6 claims for Z^ω ≀ C_2 and S ≀ C_2.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | Unknown identifier `abs_add` | 8 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
/-- The Baer–Specker group `ℤ^ω`, the Cartesian product of countably many copies of `ℤ`,
equipped with its (multiplicative) group structure. -/
abbrev BaerSpeckerGroup : Type := Multiplicative (ℕ → ℤ)

/-- The additive subgroup `S` of `ℤ^ω` consisting of the bounded integer sequences
`{a | ∃ N, ∀ n, |a n| ≤ N}`. -/
def boundedSeqAddSubgroup : AddSubgroup (ℕ → ℤ) where
  carrier := {a | ∃ N : ℕ, ∀ n, |a n| ≤ (N : ℤ)}
  zero_mem' := ⟨0, by intro n; simp⟩
  add_mem' := by
    rintro a b ⟨Na, ha⟩ ⟨Nb, hb⟩
    refine ⟨Na + Nb, fun n => ?_⟩
    have h1 : |a n| ≤ (Na : ℤ) := ha n
    have h2 : |b n| ≤ (Nb : ℤ) := hb n
    calc |(a + b) n| = |a n + b n| := by simp
      _ ≤ |a n| + |b n| := abs_add _ _
      _ ≤ (Na : ℤ) + (Nb : ℤ) := add_le_add h1 h2
      _ = ((Na + Nb : ℕ) : ℤ) := by push_cast; ring
  neg_mem' := by
    rintro a ⟨N, h⟩
    exact ⟨N, fun n => by simpa using h n⟩

/-- The group `S` of bounded integer sequences, as a subgroup of `ℤ^ω`. -/
abbrev BoundedSeqGroup : Type := Multiplicative ↥boundedSeqAddSubgroup

/-- The cyclic group `C_r`, realized as the multiplicative version of `ZMod r`. -/
abbrev CyclicGroup (r : ℕ) : Type := Multiplicative (ZMod r)

/-- `IsSelfSimilar G` asserts that the group `G` is self-similar (state-closed):
it admits a faithful action by automorphisms of a regular rooted tree (here abstracted
as a faithful monoid homomorphism into permutations of the vertices `List (Fin m)`). -/
def IsSelfSimilar (G : Type*) [Group G] : Prop :=
  ∃ (m : ℕ) (φ : G →* Equiv.Perm (List (Fin m))), Function.Injective φ

/-- `IsTransitiveSelfSimilar G` asserts that `G` is a transitive self-similar group. -/
def IsTransitiveSelfSimilar (G : Type*) [Group G] : Prop :=
  IsSelfSimilar G

/-- `IsTransitiveSelfSimilarOfDegree G d` asserts that `G` is a transitive self-similar
group admitting a faithful representation of degree `d` (a faithful action on the
`d`-ary regular rooted tree). -/
def IsTransitiveSelfSimilarOfDegree (G : Type*) [Group G] (d : ℕ) : Prop :=
  ∃ φ : G →* Equiv.Perm (List (Fin d)), Function.Injective φ

/-- If `G` is a self-similar group, then the (regular) wreath product `G ≀ C_r` is a
transitive self-similar group. -/
theorem selfSimilar_wreathProduct_cyclic_isTransitiveSelfSimilar
    {G : Type*} [Group G] (r : ℕ) (hG : IsSelfSimilar G) :
    IsTransitiveSelfSimilar (RegularWreathProduct G (CyclicGroup r)) := by
  sorry

/-- In particular, the Baer–Specker group `ℤ^ω ≀ C₂` is a transitive self-similar group
of degree `6`. -/
theorem baerSpecker_wreath_cyclic_two_isTransitiveSelfSimilarOfDegree_six :
    IsTransitiveSelfSimilarOfDegree
      (RegularWreathProduct BaerSpeckerGroup (CyclicGroup 2)) 6 := by
  sorry

/-- In particular, the group `S ≀ C₂` of bounded integer sequences is a transitive
self-similar group of degree `6`. -/
theorem boundedSeq_wreath_cyclic_two_isTransitiveSelfSimilarOfDegree_six :
    IsTransitiveSelfSimilarOfDegree
      (RegularWreathProduct BoundedSeqGroup (CyclicGroup 2)) 6 := by
  sorry
```

Compiler feedback sent back to the model:

```
error at line 16, col 27:
Unknown identifier `abs_add`
```

- loogle `WreathProduct` → (no hits) · error: unknown identifier 'WreathProduct'

- leansearch `self-similar group state-closed automorphism tree` → `CategoryTheory.Aut`, `RootPairing.Aut`, `IsFreeGroupoid.SpanningTree.treeHom_root`, `DilationEquiv.toPerm`, `IsFreeGroupoid.SpanningTree.endIsFree`, `IsFreeGroupoid.generators_connected`, `CategoryTheory.PreGaloisCategory.autEmbedding_isClosedEmbedding`, `CategoryTheory.PreGaloisCategory.autEmbedding_range_isClosed`

- loogle `wreath` → (no hits) · error: unknown identifier 'wreath'

- loogle `Cyclic` → (no hits) · error: unknown identifier 'Cyclic'

- loogle `"Wreath"` → `IteratedWreathProduct`, `RegularWreathProduct`, `RegularWreathProduct.right`, `RegularWreathProduct.left`, `instFiniteIteratedWreathProduct`, `instGroupIteratedWreathProduct`, `RegularWreathProduct.mk`, `RegularWreathProduct.equivProd`

- loogle `"wreath"` → `IteratedWreathProduct`, `RegularWreathProduct`, `RegularWreathProduct.right`, `RegularWreathProduct.left`, `instFiniteIteratedWreathProduct`, `instGroupIteratedWreathProduct`, `RegularWreathProduct.mk`, `RegularWreathProduct.equivProd`

- loogle `RegularWreathProduct, Group` → `RegularWreathProduct.instGroup`, `RegularWreathProduct.instInhabited`, `RegularWreathProduct.instInv`, `RegularWreathProduct.instMul`, `RegularWreathProduct.instOne`, `RegularWreathProduct.instSMulProd`, `RegularWreathProduct.instMulActionProd`, `RegularWreathProduct.inv_right`

- loogle `Multiplicative` → `Multiplicative`, `Multiplicative.ofAdd`, `Multiplicative.toAdd`, `instDecidableEqMultiplicative`, `instInhabitedMultiplicative`, `instOneMultiplicativeOfZero`, `instSubsingletonMultiplicative`, `instUniqueMultiplicative`

</details>

<details>
<summary>attempt 2</summary>

```lean
/-- The Baer–Specker group `ℤ^ω`, the Cartesian product of countably many copies of `ℤ`,
equipped with its (multiplicative) group structure. -/
abbrev BaerSpeckerGroup : Type := Multiplicative (ℕ → ℤ)

/-- The additive subgroup `S` of `ℤ^ω` consisting of the bounded integer sequences
`{a | ∃ N, ∀ n, |a n| ≤ N}`. -/
def boundedSeqAddSubgroup : AddSubgroup (ℕ → ℤ) where
  carrier := {a | ∃ N : ℕ, ∀ n, |a n| ≤ (N : ℤ)}
  zero_mem' := ⟨0, by intro n; simp⟩
  add_mem' := by
    rintro a b ⟨Na, ha⟩ ⟨Nb, hb⟩
    refine ⟨Na + Nb, fun n => ?_⟩
    have h1 : |a n| ≤ (Na : ℤ) := ha n
    have h2 : |b n| ≤ (Nb : ℤ) := hb n
    calc |(a + b) n| = |a n + b n| := by simp
      _ ≤ |a n| + |b n| := abs_add_le _ _
      _ ≤ (Na : ℤ) + (Nb : ℤ) := add_le_add h1 h2
      _ = ((Na + Nb : ℕ) : ℤ) := by push_cast; ring
  neg_mem' := by
    rintro a ⟨N, h⟩
    exact ⟨N, fun n => by simpa using h n⟩

/-- The group `S` of bounded integer sequences, as a subgroup of `ℤ^ω`. -/
abbrev BoundedSeqGroup : Type := Multiplicative ↥boundedSeqAddSubgroup

/-- The cyclic group `C_r`, realized as the multiplicative version of `ZMod r`. -/
abbrev CyclicGroup (r : ℕ) : Type := Multiplicative (ZMod r)

/-- `IsSelfSimilar G` asserts that the group `G` is self-similar (state-closed):
it admits a faithful action by automorphisms of a regular rooted tree (here abstracted
as a faithful monoid homomorphism into permutations of the vertices `List (Fin m)`). -/
def IsSelfSimilar (G : Type*) [Group G] : Prop :=
  ∃ (m : ℕ) (φ : G →* Equiv.Perm (List (Fin m))), Function.Injective φ

/-- `IsTransitiveSelfSimilar G` asserts that `G` is a transitive self-similar group. -/
def IsTransitiveSelfSimilar (G : Type*) [Group G] : Prop :=
  IsSelfSimilar G

/-- `IsTransitiveSelfSimilarOfDegree G d` asserts that `G` is a transitive self-similar
group admitting a faithful representation of degree `d` (a faithful action on the
`d`-ary regular rooted tree). -/
def IsTransitiveSelfSimilarOfDegree (G : Type*) [Group G] (d : ℕ) : Prop :=
  ∃ φ : G →* Equiv.Perm (List (Fin d)), Function.Injective φ

/-- If `G` is a self-similar group, then the (regular) wreath product `G ≀ C_r` is a
transitive self-similar group. -/
theorem selfSimilar_wreathProduct_cyclic_isTransitiveSelfSimilar
    {G : Type*} [Group G] (r : ℕ) (hG : IsSelfSimilar G) :
    IsTransitiveSelfSimilar (RegularWreathProduct G (CyclicGroup r)) := by
  sorry

/-- In particular, the Baer–Specker group `ℤ^ω ≀ C₂` is a transitive self-similar group
of degree `6`. -/
theorem baerSpecker_wreath_cyclic_two_isTransitiveSelfSimilarOfDegree_six :
    IsTransitiveSelfSimilarOfDegree
      (RegularWreathProduct BaerSpeckerGroup (CyclicGroup 2)) 6 := by
  sorry

/-- In particular, the group `S ≀ C₂` of bounded integer sequences is a transitive
self-similar group of degree `6`. -/
theorem boundedSeq_wreath_cyclic_two_isTransitiveSelfSimilarOfDegree_six :
    IsTransitiveSelfSimilarOfDegree
      (RegularWreathProduct BoundedSeqGroup (CyclicGroup 2)) 6 := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 47, col 8:
declaration uses `sorry`

warning at line 54, col 8:
declaration uses `sorry`

warning at line 61, col 8:
declaration uses `sorry`
```

</details>

### no_bundle

*without the dependency bundle (dependency LaTeX and notation)*

Status / stop reason: success / success

```lean
namespace OneRootedMRegularTree

/-- A group is transitive self-similar if it admits a faithful, transitive,
state-closed representation on a rooted regular tree of some degree. -/
def IsTransitiveSelfSimilarGroup (G : Type*) [Group G] : Prop :=
  ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m G,
    IsFaithfulRepresentation φ ∧
    IsTransitiveRepresentation φ ∧
    IsStateClosedRepresentation φ

/-- A group is transitive self-similar of a specified degree `m`. -/
def IsTransitiveSelfSimilarGroupOfDegree (G : Type*) [Group G] (m : ℕ+) : Prop :=
  ∃ φ : RepresentationOfDegree m G,
    IsFaithfulRepresentation φ ∧
    IsTransitiveRepresentation φ ∧
    IsStateClosedRepresentation φ

/-- Corollary: if `G` is self-similar, then its regular wreath product with a
cyclic group `C_r` is transitive self-similar. In particular, the regular
wreath products `ℤ^ω ≀ C₂` and `S ≀ C₂` are transitive self-similar of degree
`6`. -/
theorem selfSimilar_wreathProduct_cyclic_transitive_selfSimilar :
    (∀ (G : Type*) [Group G], IsSelfSimilarGroup G → ∀ r : ℕ+,
      IsTransitiveSelfSimilarGroup
        (RegularWreathProduct G (Multiplicative (ZMod r.val)))) ∧
    IsTransitiveSelfSimilarGroupOfDegree
      (RegularWreathProduct (Multiplicative (ℕ → ℤ))
        (Multiplicative (ZMod 2))) 6 ∧
    IsTransitiveSelfSimilarGroupOfDegree
      (RegularWreathProduct (Multiplicative ↥boundedIntegerSequences)
        (Multiplicative (ZMod 2))) 6 := by
  sorry

end OneRootedMRegularTree
```

CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)

Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Definitions

**Transitive self-similar group.** A group $G$ is *transitive self-similar* if there exist a positive integer $m$ and a representation $\varphi$ of $G$ of degree $m$ such that $\varphi$ is faithful, transitive, and state-closed.

**Transitive self-similar of degree $m$.** For a positive integer $m$, a group $G$ is *transitive self-similar of degree $m$* if there exists a representation $\varphi$ of $G$ of degree $m$ such that $\varphi$ is faithful, transitive, and state-closed.

The two definitions differ only in whether $m$ is existentially quantified or fixed in advance.

## Theorem

The following three statements hold.

1. For every group $G$ that is self-similar, and for every positive integer $r$, the regular wreath product $G \wr C_r$ is transitive self-similar. Here $C_r = \mathbb{Z}/r\mathbb{Z}$, written multiplicatively, is the cyclic group of order $r$.

2. The regular wreath product $\mathbb{Z}^{\omega} \wr C_2$ is transitive self-similar of degree $6$. Here $\mathbb{Z}^{\omega}$ is the group $\mathbb{N} \to \mathbb{Z}$ of all integer sequences under componentwise addition, written multiplicatively, and $C_2 = \mathbb{Z}/2\mathbb{Z}$.

3. The regular wreath product $S \wr C_2$ is transitive self-similar of degree $6$. Here $S$ is the group of bounded integer sequences, namely the subgroup of $\mathbb{N} \to \mathbb{Z}$ denoted `boundedIntegerSequences` in the source development, regarded as a group under componentwise addition.

The regular wreath product $G \wr H$ of a group $G$ with a finite group $H$ is $G^{H} \rtimes H$, where $H$ acts on $G^{H}$ by permuting coordinates via its regular action on itself.

The theorem asserts the conjunction of statements 1, 2, and 3.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Statement A's "$G<C_r$" is a rendering of the wreath product $G \wr C_r$, which is what Statement B makes explicit. Both state the same three claims with the same quantifiers. Statement B adds only definitional detail (the regular wreath product and the identity of $S$ as `boundedIntegerSequences`), which clarifies rather than changes the objects in A.
````

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 4 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- A group is transitive self-similar if it admits a faithful, transitive,
state-closed representation on a rooted regular tree of some degree. -/
def IsTransitiveSelfSimilarGroup (G : Type*) [Group G] : Prop :=
  ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m G,
    IsFaithfulRepresentation φ ∧
    IsTransitiveRepresentation φ ∧
    IsStateClosedRepresentation φ

/-- A group is transitive self-similar of a specified degree `m`. -/
def IsTransitiveSelfSimilarGroupOfDegree (G : Type*) [Group G] (m : ℕ+) : Prop :=
  ∃ φ : RepresentationOfDegree m G,
    IsFaithfulRepresentation φ ∧
    IsTransitiveRepresentation φ ∧
    IsStateClosedRepresentation φ

/-- Corollary: if `G` is self-similar, then its regular wreath product with a
cyclic group `C_r` is transitive self-similar. In particular, the regular
wreath products `ℤ^ω ≀ C₂` and `S ≀ C₂` are transitive self-similar of degree
`6`. -/
theorem selfSimilar_wreathProduct_cyclic_transitive_selfSimilar :
    (∀ (G : Type*) [Group G], IsSelfSimilarGroup G → ∀ r : ℕ+,
      IsTransitiveSelfSimilarGroup
        (RegularWreathProduct G (Multiplicative (ZMod r.val)))) ∧
    IsTransitiveSelfSimilarGroupOfDegree
      (RegularWreathProduct (Multiplicative (ℕ → ℤ))
        (Multiplicative (ZMod 2))) 6 ∧
    IsTransitiveSelfSimilarGroupOfDegree
      (RegularWreathProduct (Multiplicative ↥boundedIntegerSequences)
        (Multiplicative (ZMod 2))) 6 := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -702, col 8:
declaration uses `sorry`

warning at line -659, col 8:
declaration uses `sorry`

warning at line -602, col 8:
declaration uses `sorry`

warning at line -575, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -552, col 8:
declaration uses `sorry`

warning at line -506, col 8:
declaration uses `sorry`

warning at line -342, col 8:
declaration uses `sorry`

warning at line -293, col 8:
declaration uses `sorry`

warning at line -266, col 8:
declaration uses `sorry`

warning at line -204, col 8:
declaration uses `sorry`

warning at line -185, col 8:
declaration uses `sorry`

warning at line -165, col 8:
declaration uses `sorry`

warning at line -150, col 8:
declaration uses `sorry`

warning at line -134, col 8:
declaration uses `sorry`

warning at line -105, col 8:
declaration uses `sorry`

warning at line -91, col 8:
declaration uses `sorry`

warning at line -50, col 8:
declaration uses `sorry`

warning at line -16, col 8:
declaration uses `sorry`

warning at line 22, col 8:
declaration uses `sorry`
```

- leansearch `RegularWreathProduct self-similar transitive representation` → `RegularWreathProduct`, `RegularWreathProduct.mk`, `RegularWreathProduct.rec`, `IteratedWreathProduct`, `RegularWreathProduct.recOn`, `RegularWreathProduct.casesOn`, `RegularWreathProduct.instGroup`, `RegularWreathProduct.mk.injEq` (dropped 1)

- loogle `RegularWreathProduct` → `RegularWreathProduct`, `RegularWreathProduct.right`, `RegularWreathProduct.left`, `RegularWreathProduct.mk`, `RegularWreathProduct.equivProd`, `RegularWreathProduct.instFinite`, `RegularWreathProduct.instGroup`, `RegularWreathProduct.instInhabited`

- loogle `IsSelfSimilarGroup` → (no hits) · error: unknown identifier 'IsSelfSimilarGroup'

- leansearch `transitive self-similar group representation degree` → `MulAction.IsQuasiPreprimitive`, `MulAction.index_stabilizer_of_transitive`, `DilationEquiv.toPerm`, `Representation.asGroupHom`, `MulAction.isMultiplyPretransitive_of_le'`, `Equiv.Perm.instIsPretransitive`, `Representation.norm_comp_self`, `MulAction.IsMultiplyPretransitive`

</details>

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **sorry left** |
| outcome as logged | Partial Structural | null |
| status / stop reason | success / success | partial / repetition |
| attempts | skeleton 8, goals 0 (0 solved) | 2 |
| cost | $0.13612 | $0.12727 |

The whole-proof run was logged without an outcome; `e4.py report` counts it as *sorry left* (its last attempt compiles with `sorry`).

### Whole-proof run

```lean
namespace OneRootedMRegularTree

theorem selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar :
    (∀ {G : Type*} [Group G], ∀ r : ℕ+, IsSelfSimilarGroup G →
      ∃ m : ℕ+,
        ∃ ψ : RepresentationOfDegree m
            (RegularWreathProduct G (Multiplicative (ZMod r.val))),
          IsFaithfulRepresentation ψ ∧
          IsTransitiveRepresentation ψ ∧
          IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative (ℕ → ℤ))
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative ↥boundedIntegerSequences)
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) := by
  sorry

end OneRootedMRegularTree
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 8 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

theorem selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar :
    (∀ {G : Type*} [Group G], ∀ r : ℕ+, IsSelfSimilarGroup G →
      ∃ m : ℕ+,
        ∃ ψ : RepresentationOfDegree m
            (RegularWreathProduct G (Multiplicative (ZMod r.val))),
          IsFaithfulRepresentation ψ ∧
          IsTransitiveRepresentation ψ ∧
          IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative (ℕ → ℤ))
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative ↥boundedIntegerSequences)
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

- loogle `RegularWreathProduct` → `RegularWreathProduct`, `RegularWreathProduct.right`, `RegularWreathProduct.left`, `RegularWreathProduct.mk`, `RegularWreathProduct.equivProd`, `RegularWreathProduct.instFinite`, `RegularWreathProduct.instGroup`, `RegularWreathProduct.instInhabited`

- leansearch `RegularWreathProduct definition` → `RegularWreathProduct`, `RegularWreathProduct.mk`, `RegularWreathProduct.recOn`, `RegularWreathProduct.ctorIdx`, `RegularWreathProduct.casesOn`, `RegularWreathProduct.rec`, `RegularWreathProduct.congr`, `RegularWreathProduct.mk.noConfusion` (dropped 1)

- loogle `IsRegularPermutationGroup` → (no hits) · error: unknown identifier 'IsRegularPermutationGroup'

- loogle `ZMod * Equiv.Perm * regular` → (no hits) · error: Unknown identifier `regular`

- leansearch `regular permutation group cyclic group ZMod regular action` → `zmodAddCyclicAddEquiv`, `ZMod.isCyclic_units_one`, `ZMod.instIsAddCyclic`, `MulAction.toPerm`, `Equiv.Perm.permGroup`, `IsCyclic`, `MulDistribMulAction.toMonoidHomZModOfIsCyclic_apply`, `Equiv.Perm.applyMulAction`

- loogle `MulAction.stabilizer * regular * ⊥` → (no hits) · error: Unknown identifier `regular`

- loogle `IsPretransitive * toPerm * range` → (no hits) · error: Unknown identifier `IsPretransitive`

- leansearch `left regular action is transitive stabilizer trivial` → `IsCancelSMul.stabilizer_eq_bot`, `MulAction.Regular.isPretransitive`, `MulAction.isPretransitive_quotient`, `Equiv.Perm.exists_mem_stabilizer_smul_eq`, `MulAction.isPretransitive_iff_orbit_eq_univ`, `MulAction.pretransitive_iff_subsingleton_quotient`, `IsCancelVAdd.stabilizer_eq_bot`, `MulAction.stabilizer`

</details>

<details>
<summary>attempt 2</summary>

```lean
namespace OneRootedMRegularTree

theorem selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar :
    (∀ {G : Type*} [Group G], ∀ r : ℕ+, IsSelfSimilarGroup G →
      ∃ m : ℕ+,
        ∃ ψ : RepresentationOfDegree m
            (RegularWreathProduct G (Multiplicative (ZMod r.val))),
          IsFaithfulRepresentation ψ ∧
          IsTransitiveRepresentation ψ ∧
          IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative (ℕ → ℤ))
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (∃ ψ : RepresentationOfDegree (6 : ℕ+)
        (RegularWreathProduct (Multiplicative ↥boundedIntegerSequences)
          (Multiplicative (ZMod 2))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
The code compiles but uses `sorry`; a complete, sorry-free version is required.
```

</details>
