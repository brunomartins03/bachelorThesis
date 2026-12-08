# unb-BrunoZabanSilva_def_1_3_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | definition |
| dependency depth | 3 |
| PDF page / label / title | 27 / 1.3.1 / — |
| section | 1.3 Representations of groups as automorphism groups of the tree |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ? |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (other) |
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
We say that a group $G$ has a representation of degree $m$ if exists an homomorphism $\varphi: G \rightarrow \mathcal{A}_{m}$. If $\varphi$ is a monomorphism, then the representation is called faithful.

We will call both $\varphi$ and $G^{\varphi}$ a representation of degree $m$ of $G$. So, if $G^{\varphi}$ is state-closed,
finite-state or transitive, we say the same about the representation.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
A group $G \leq \mathcal{A}_{m}$ is state-closed (or self-similar) if it contains all states of all its elements.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md), [unb-BrunoZabanSilva_def_1_1_5](unb-BrunoZabanSilva_def_1_1_5.md), [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md), [unb-BrunoZabanSilva_def_1_1_5](unb-BrunoZabanSilva_def_1_1_5.md), [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib contains linear group representations and injectivity lemmas, but not the automorphism group of the rooted m-ary tree nor the state-closed/finite-state/transitive notions for its subgroups.

LeanSearch top hits: `Rep.mono_iff_injective`, `Representation.apply_bijective`, `Representation.asGroupHom_apply`, `Rep.indFunctor_obj`, `Representation.asGroupHom`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01448 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- A representation of degree `m` of a group `G` is a homomorphism `G →* 𝒜_m`. -/
abbrev RepresentationOfDegree (m : ℕ+) (G : Type*) [Group G] :=
  G →* Automorphism m

/-- A representation is faithful when the corresponding homomorphism is injective. -/
def IsFaithfulRepresentation {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Prop :=
  Function.Injective φ

/-- The image subgroup `G^φ` of a representation `φ`. -/
def representationImage {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Subgroup (Automorphism m) :=
  φ.range

/-- A representation is state-closed when its image subgroup is state-closed. -/
def IsStateClosedRepresentation {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Prop :=
  IsStateClosed m (representationImage φ)

/-- An automorphism is finite-state when it has only finitely many states. -/
def IsFiniteStateAutomorphism {m : ℕ+} (α : Automorphism m) : Prop :=
  Set.Finite (states α)

/-- A subgroup is finite-state when every one of its elements is finite-state. -/
def IsFiniteStateSubgroup (m : ℕ+) (G : Subgroup (Automorphism m)) : Prop :=
  ∀ α ∈ G, IsFiniteStateAutomorphism α

/-- A representation is finite-state when its image subgroup is finite-state. -/
def IsFiniteStateRepresentation {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Prop :=
  IsFiniteStateSubgroup m (representationImage φ)

/-- A representation is transitive when its image subgroup is transitive. -/
def IsTransitiveRepresentation {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Prop :=
  IsTransitive m (representationImage φ)

/-- A group has a representation of degree `m` if there exists a homomorphism
`G →* 𝒜_m`. -/
def HasRepresentationOfDegree (m : ℕ+) (G : Type*) [Group G] : Prop :=
  Nonempty (RepresentationOfDegree m G)

/-- A group has a faithful representation of degree `m` if there exists an injective
homomorphism `G →* 𝒜_m`. -/
def HasFaithfulRepresentationOfDegree (m : ℕ+) (G : Type*) [Group G] : Prop :=
  ∃ φ : RepresentationOfDegree m G, IsFaithfulRepresentation φ

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
# Mathematical Translation

Throughout, $m$ is a positive integer, $\mathcal{A}_m$ denotes the automorphism group of the one-rooted $m$-regular tree (the Lean type `Automorphism m`), and $G$ is a group. The notions *states*, *state-closed*, and *transitive* for subgroups of $\mathcal{A}_m$ come from earlier parts of the development and are not restated here.

**Definitions**

1. **Representation of degree $m$** (`RepresentationOfDegree m G`): A representation of degree $m$ of $G$ is a group homomorphism $\varphi : G \to \mathcal{A}_m$.

2. **Faithful representation** (`IsFaithfulRepresentation φ`): A representation $\varphi : G \to \mathcal{A}_m$ is faithful if $\varphi$ is injective.

3. **Image subgroup** (`representationImage φ`): For a representation $\varphi : G \to \mathcal{A}_m$, the image subgroup $G^{\varphi} = \varphi(G) = \{\varphi(g) : g \in G\}$, a subgroup of $\mathcal{A}_m$.

4. **State-closed representation** (`IsStateClosedRepresentation φ`): A representation $\varphi$ is state-closed if its image subgroup $G^{\varphi}$ is state-closed in $\mathcal{A}_m$.

5. **Finite-state automorphism** (`IsFiniteStateAutomorphism α`): For $\alpha \in \mathcal{A}_m$, $\alpha$ is finite-state if its set of states $\operatorname{states}(\alpha)$ is finite.

6. **Finite-state subgroup** (`IsFiniteStateSubgroup m H`): For a subgroup $H \le \mathcal{A}_m$, $H$ is finite-state if every $\alpha \in H$ is finite-state.

7. **Finite-state representation** (`IsFiniteStateRepresentation φ`): A representation $\varphi$ is finite-state if its image subgroup $G^{\varphi}$ is a finite-state subgroup of $\mathcal{A}_m$.

8. **Transitive representation** (`IsTransitiveRepresentation φ`): A representation $\varphi$ is transitive if its image subgroup $G^{\varphi}$ is transitive in the sense of `IsTransitive m`.

9. **Existence of a representation of degree $m$** (`HasRepresentationOfDegree m G`): There exists a group homomorphism $G \to \mathcal{A}_m$.

10. **Existence of a faithful representation of degree $m$** (`HasFaithfulRepresentationOfDegree m G`): There exists an injective group homomorphism $\varphi : G \to \mathcal{A}_m$.

**Summary:** For a group $G$ and a positive integer $m$, the declarations define a degree-$m$ representation as a homomorphism $G \to \mathcal{A}_m$, with its image $G^{\varphi}$ used to define the properties of being faithful (injectivity of $\varphi$), state-closed, finite-state, and transitive. They also define the existence of such representations, with or without faithfulness.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

The core definitions agree: a representation is a homomorphism $G \to \mathcal{A}_m$, faithfulness is injectivity, and state-closed, finite-state and transitive are defined through the image $G^{\varphi}$. Statement B, however, adds content that Statement A does not contain: the existence notions `HasRepresentationOfDegree` and `HasFaithfulRepresentationOfDegree`, and the standing assumption that $m$ is a positive integer. Since the question asks for the same objects, the mismatch is in the set of declared objects rather than in any hypothesis or conclusion of a shared statement, so I classify it as "other."
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- A representation of degree `m` of a group `G` is a homomorphism `G →* 𝒜_m`. -/
abbrev RepresentationOfDegree (m : ℕ+) (G : Type*) [Group G] :=
  G →* Automorphism m

/-- A representation is faithful when the corresponding homomorphism is injective. -/
def IsFaithfulRepresentation {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Prop :=
  Function.Injective φ

/-- The image subgroup `G^φ` of a representation `φ`. -/
def representationImage {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Subgroup (Automorphism m) :=
  φ.range

/-- A representation is state-closed when its image subgroup is state-closed. -/
def IsStateClosedRepresentation {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Prop :=
  IsStateClosed m (representationImage φ)

/-- An automorphism is finite-state when it has only finitely many states. -/
def IsFiniteStateAutomorphism {m : ℕ+} (α : Automorphism m) : Prop :=
  Set.Finite (states α)

/-- A subgroup is finite-state when every one of its elements is finite-state. -/
def IsFiniteStateSubgroup (m : ℕ+) (G : Subgroup (Automorphism m)) : Prop :=
  ∀ α ∈ G, IsFiniteStateAutomorphism α

/-- A representation is finite-state when its image subgroup is finite-state. -/
def IsFiniteStateRepresentation {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Prop :=
  IsFiniteStateSubgroup m (representationImage φ)

/-- A representation is transitive when its image subgroup is transitive. -/
def IsTransitiveRepresentation {m : ℕ+} {G : Type*} [Group G]
    (φ : RepresentationOfDegree m G) : Prop :=
  IsTransitive m (representationImage φ)

/-- A group has a representation of degree `m` if there exists a homomorphism
`G →* 𝒜_m`. -/
def HasRepresentationOfDegree (m : ℕ+) (G : Type*) [Group G] : Prop :=
  Nonempty (RepresentationOfDegree m G)

/-- A group has a faithful representation of degree `m` if there exists an injective
homomorphism `G →* 𝒜_m`. -/
def HasFaithfulRepresentationOfDegree (m : ℕ+) (G : Type*) [Group G] : Prop :=
  ∃ φ : RepresentationOfDegree m G, IsFaithfulRepresentation φ

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -224, col 8:
declaration uses `sorry`

warning at line -181, col 8:
declaration uses `sorry`

warning at line -124, col 8:
declaration uses `sorry`

warning at line -97, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -74, col 8:
declaration uses `sorry`

warning at line -28, col 8:
declaration uses `sorry`
```

- loogle `MonoidHom.range` → `MonoidHom.range`, `Subgroup.range_subtype`, `Subgroup.subtype_range`, `MonoidHom.subsingleton_coe_range`, `MonoidHom.comap_range_self`, `MonoidHom.range_eq_map`, `Subgroup.map_le_range`, `Subgroup.map_comap_eq` (dropped 1)

- loogle `Set.Finite` → `Set.Finite`, `Set.finite_or_infinite`, `Set.infinite_or_finite`, `Set.toFinite`, `Set.Finite.not_infinite`, `Set.Finite.to_subtype`, `Set.Infinite.not_finite`, `Set.finite_coe_iff`

</details>
