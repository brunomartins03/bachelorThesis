# unb-BrunoZabanSilva_thm_3_1_3

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | theorem |
| dependency depth | 4 |
| PDF page / label / title | 45 / 3.1.3 / [DSS21] |
| section | 3.1 Representation of Cartesian Products |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ? |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.6666666666666666 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $G$ be a self-similar group of degree $m$ and orbit-type $\left(m_{1}, \ldots, m_{s}\right)$, also let $K$ be a regular subgroup of $\operatorname{Sym}(\{1, \ldots, s\})$. Then $\left.G\right\} K$ admits a faithful transitive self-similar representation of degree $m_{1} . m_{2} \ldots \ldots m_{s} . s$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
The orbit-type of a self-similar group is the tuple $(m_1,\ldots,m_s)$ of the sizes of the orbits of its induced permutation group.
The notation $G\}K$ denotes the wreath product of $G$ by $K$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-BrunoZabanSilva_def_1_1_1](unb-BrunoZabanSilva_def_1_1_1.md), [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md), [unb-BrunoZabanSilva_def_1_1_5](unb-BrunoZabanSilva_def_1_1_5.md), [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md), [unb-BrunoZabanSilva_def_1_2_6](unb-BrunoZabanSilva_def_1_2_6.md), [unb-BrunoZabanSilva_def_1_3_1](unb-BrunoZabanSilva_def_1_3_1.md) |
| statement or proof depends on | [unb-BrunoZabanSilva_def_1_1_1](unb-BrunoZabanSilva_def_1_1_1.md), [unb-BrunoZabanSilva_def_1_1_2](unb-BrunoZabanSilva_def_1_1_2.md), [unb-BrunoZabanSilva_def_1_1_5](unb-BrunoZabanSilva_def_1_1_5.md), [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md), [unb-BrunoZabanSilva_def_1_2_6](unb-BrunoZabanSilva_def_1_2_6.md), [unb-BrunoZabanSilva_def_1_3_1](unb-BrunoZabanSilva_def_1_3_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not appear to have a theory of self-similar groups, orbit-types, or faithful transitive self-similar representations, so this theorem cannot be built from existing declarations alone.

LeanSearch top hits: `RegularWreathProduct.instFaithfulSMulProdOfNonempty`, `RegularWreathProduct`, `RegularWreathProduct.instInhabited`, `TannakaDuality.FiniteGroup.leftRegular`, `MulAction.Regular.isPretransitive`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.02745 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- The orbit-type of the first-level action of a subgroup of `𝒜_m`: the first level
is partitioned into `s` nonempty blocks, each block is invariant and transitive under
the induced permutation group, and the `i`-th block has cardinality `orbitSize i`. -/
def HasOrbitType (m : ℕ+) (G : Subgroup (Automorphism m))
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+) : Prop :=
  ∃ orbit : Fin m.val → Fin s.val,
    (∀ i : Fin s.val, ∃ x : Fin m.val, orbit x = i) ∧
    (∀ (i : Fin s.val) (x y : Fin m.val),
      orbit x = i → orbit y = i →
      ∃ p : Equiv.Perm (Fin m.val),
        p ∈ inducedPermutationSet m G ∧ p x = y) ∧
    (∀ p : Equiv.Perm (Fin m.val), p ∈ inducedPermutationSet m G →
      ∀ x : Fin m.val, orbit (p x) = orbit x) ∧
    (∀ i : Fin s.val,
      Nat.card {x : Fin m.val // orbit x = i} = (orbitSize i).val)

/-- The degree `m₁ * m₂ * ⋯ * m_s * s` attached to an orbit-type
`(m₁, …, m_s)` with `s` orbits. -/
noncomputable def orbitTypeDegree (s : ℕ+) (orbitSize : Fin s.val → ℕ+) : ℕ+ :=
  (∏ i : Fin s.val, orbitSize i) * s

/-- [DSS21]: let `G` be a self-similar group of degree `m` and orbit-type
`(m₁, …, m_s)`, and let `K` be a regular subgroup of `Sym({1, …, s})`.
Then the wreath product `G ≀ K` admits a faithful transitive self-similar
representation of degree `m₁ * ⋯ * m_s * s`. -/
theorem DSS21_wreathProduct_regular_selfSimilar_representation
    {G : Type*} [Group G] (m : ℕ+) (φ : RepresentationOfDegree m G)
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+)
    (hφ_faith : IsFaithfulRepresentation φ)
    (hφ_sc : IsStateClosedRepresentation φ)
    (h_orbit : HasOrbitType m (representationImage φ) s orbitSize)
    (K : Subgroup (Equiv.Perm (Fin s.val)))
    (hK_regular : IsRegularPermutationGroup K) :
    ∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize)
        (RegularWreathProduct G K),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ := by
  sorry

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

**Setting and notation.** Let $\mathcal{A}_m$ denote the group `Automorphism m` for a positive integer $m$. Its elements act on the first level of the tree, which has $m$ vertices identified with $\{1,\dots,m\}$. For a subgroup $G \le \mathcal{A}_m$, let $\operatorname{Ind}_m(G) \subseteq \operatorname{Sym}(\{1,\dots,m\})$ denote `inducedPermutationSet m G`, the set of first-level permutations induced by elements of $G$.

**Definition (`HasOrbitType`).** For a positive integer $m$, a subgroup $G \le \mathcal{A}_m$, a positive integer $s$, and positive integers $(m_1,\dots,m_s)$ = `orbitSize`, we say $G$ has orbit type $(m_1,\dots,m_s)$ if there exists a function $\mathrm{orb} : \{1,\dots,m\} \to \{1,\dots,s\}$ such that:

1. **Nonempty blocks:** for every $i \in \{1,\dots,s\}$ there is some $x \in \{1,\dots,m\}$ with $\mathrm{orb}(x) = i$.
2. **Transitivity on blocks:** for every $i$ and all $x, y$ with $\mathrm{orb}(x) = \mathrm{orb}(y) = i$, there exists $p \in \operatorname{Ind}_m(G)$ with $p(x) = y$.
3. **Invariance of blocks:** for every $p \in \operatorname{Ind}_m(G)$ and every $x$, $\mathrm{orb}(p(x)) = \mathrm{orb}(x)$.
4. **Block sizes:** for every $i$, $\#\{x : \mathrm{orb}(x) = i\} = m_i$.

**Definition (`orbitTypeDegree`).** For $(m_1,\dots,m_s)$ as above, the degree is
$$
\deg(m_1,\dots,m_s) \;=\; \Big(\prod_{i=1}^{s} m_i\Big)\cdot s,
$$
which is a positive integer.

**Theorem (DSS21).** Let $G$ be a group, $m$ a positive integer, and $\varphi$ a representation of $G$ of degree $m$. Let $s$ be a positive integer and $(m_1,\dots,m_s)$ positive integers. Assume:

- $\varphi$ is faithful (`IsFaithfulRepresentation φ`);
- $\varphi$ is state-closed (`IsStateClosedRepresentation φ`);
- the image $\varphi(G) \le \mathcal{A}_m$ (`representationImage φ`) has orbit type $(m_1,\dots,m_s)$ with $s$ orbits (`HasOrbitType m (representationImage φ) s orbitSize`);
- $K$ is a regular subgroup of $\operatorname{Sym}(\{1,\dots,s\})$ (`IsRegularPermutationGroup K`).

Then there exists a representation $\psi$ of the regular wreath product $G \wr K$ (`RegularWreathProduct G K`) of degree $m_1 m_2 \cdots m_s \cdot s$ such that $\psi$ is faithful, transitive, and state-closed.

In symbols:
$$
\exists\,\psi:\ G\wr K \to \operatorname{Sym}\big(\deg(m_1,\dots,m_s)\big)\ \text{such that } \psi \text{ is faithful, transitive, and state-closed.}
$$

**Remarks on the translation.**
- The Lean names `RepresentationOfDegree`, `IsFaithfulRepresentation`, `IsStateClosedRepresentation`, `IsTransitiveRepresentation`, `IsRegularPermutationGroup`, and `RegularWreathProduct` are defined outside the given snippet. I have rendered them by their standard meanings: a representation of degree $n$ is a homomorphism into the automorphism group of the $n$-level rooted tree, and $G \wr K$ is the regular wreath product $G^s \rtimes K$. The precise meanings depend on those external definitions.
- The description of `inducedPermutationSet` as the first-level permutations induced by $G$ is my reading of its name and use.
- The proof is omitted (`sorry`), so the statement is given without proof.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

The Lean statement is a formalization of Statement A. A self-similar group is by definition a state-closed group of tree automorphisms, and as a subgroup of $\mathcal{A}_m$ it acts faithfully. So B's hypotheses (faithful, state-closed) only spell out what A already assumes. The orbit-type hypothesis matches A's, and K regular in $\operatorname{Sym}(\{1,\dots,s\})$ with degree $m_1\cdots m_s\cdot s$ matches as well. B's conclusion (faithful, transitive, state-closed representation of $G\wr K$) corresponds to A's "faithful transitive self-similar representation". The remaining differences are in presentation (a representation $\varphi$ versus the group $G$ itself, and the explicit existential over $\psi$), not in content. The "issue" field is set to "other" only because the answer format requires a value; no substantive mismatch was found.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 5 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- The orbit-type of the first-level action of a subgroup of `𝒜_m`: the first level
is partitioned into `s` nonempty blocks, each block is invariant and transitive under
the induced permutation group, and the `i`-th block has cardinality `orbitSize i`. -/
def HasOrbitType (m : ℕ+) (G : Subgroup (Automorphism m))
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+) : Prop :=
  ∃ orbit : Fin m.val → Fin s.val,
    (∀ i : Fin s.val, ∃ x : Fin m.val, orbit x = i) ∧
    (∀ (i : Fin s.val) (x y : Fin m.val),
      orbit x = i → orbit y = i →
      ∃ p : Equiv.Perm (Fin m.val),
        p ∈ inducedPermutationSet m G ∧ p x = y) ∧
    (∀ p : Equiv.Perm (Fin m.val), p ∈ inducedPermutationSet m G →
      ∀ x : Fin m.val, orbit (p x) = orbit x) ∧
    (∀ i : Fin s.val,
      Nat.card {x : Fin m.val // orbit x = i} = (orbitSize i).val)

/-- The degree `m₁ * m₂ * ⋯ * m_s * s` attached to an orbit-type
`(m₁, …, m_s)` with `s` orbits. -/
noncomputable def orbitTypeDegree (s : ℕ+) (orbitSize : Fin s.val → ℕ+) : ℕ+ :=
  (∏ i : Fin s.val, orbitSize i) * s

/-- [DSS21]: let `G` be a self-similar group of degree `m` and orbit-type
`(m₁, …, m_s)`, and let `K` be a regular subgroup of `Sym({1, …, s})`.
Then the wreath product `G ≀ K` admits a faithful transitive self-similar
representation of degree `m₁ * ⋯ * m_s * s`. -/
theorem DSS21_wreathProduct_regular_selfSimilar_representation
    {G : Type*} [Group G] (m : ℕ+) (φ : RepresentationOfDegree m G)
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+)
    (hφ_faith : IsFaithfulRepresentation φ)
    (hφ_sc : IsStateClosedRepresentation φ)
    (h_orbit : HasOrbitType m (representationImage φ) s orbitSize)
    (K : Subgroup (Equiv.Perm (Fin s.val)))
    (hK_regular : IsRegularPermutationGroup K) :
    ∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize)
        (RegularWreathProduct G K),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -657, col 8:
declaration uses `sorry`

warning at line -614, col 8:
declaration uses `sorry`

warning at line -557, col 8:
declaration uses `sorry`

warning at line -530, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -507, col 8:
declaration uses `sorry`

warning at line -461, col 8:
declaration uses `sorry`

warning at line -297, col 8:
declaration uses `sorry`

warning at line -248, col 8:
declaration uses `sorry`

warning at line -221, col 8:
declaration uses `sorry`

warning at line -159, col 8:
declaration uses `sorry`

warning at line -140, col 8:
declaration uses `sorry`

warning at line -120, col 8:
declaration uses `sorry`

warning at line -105, col 8:
declaration uses `sorry`

warning at line -89, col 8:
declaration uses `sorry`

warning at line -60, col 8:
declaration uses `sorry`

warning at line -46, col 8:
declaration uses `sorry`

warning at line -5, col 8:
declaration uses `sorry`

warning at line 28, col 8:
declaration uses `sorry`
```

- loogle `WreathProduct` → (no hits) · error: unknown identifier 'WreathProduct'

- leansearch `wreath product group Lean Mathlib` → `RegularWreathProduct`, `RegularWreathProduct.instGroup`, `RegularWreathProduct.mk`, `RegularWreathProduct.instInhabited`, `RegularWreathProduct.casesOn`, `RegularWreathProduct.mk.injEq`, `RegularWreathProduct.rec`, `RegularWreathProduct.congr` (dropped 1)

- loogle `RegularWreathProduct.instGroup, ≀ᵣ` → (no hits) · error: <input>:1:32: expected term

- loogle `RegularWreathProduct.mk` → `RegularWreathProduct.mk`, `RegularWreathProduct.mul_def`

- leansearch `notation regular wreath product D ≀ᵣ Q` → `RegularWreathProduct.mk`, `RegularWreathProduct`, `RegularWreathProduct.instFaithfulSMulProdOfNonempty`, `RegularWreathProduct.instGroup`, `RegularWreathProduct.mul_def`, `RegularWreathProduct.rec`, `RegularWreathProduct.ext_iff`, `RegularWreathProduct.instInhabited` (dropped 1)

</details>
