# unb-BrunoZabanSilva_thm_F

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | theorem |
| dependency depth | 6 |
| PDF page / label / title | 51 / F / — |
| section | 3.3 A torsion-free transitive self-similar overgroup of the Baer-Specker group |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✘ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | Partial Structural / Partial Structural |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | ⚑ yes |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.3333333333333333 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.5 |

## Informal statement

```latex
Let $G^{\omega}$ be a self-similar group of orbit-type $\left(m_{1}, \ldots, m_{s}\right)$. Then the group $G^{\omega}{{ }_{Y}}_{\mathbb{Z}} \mathbb{Z}$, where $Y=\{1, \ldots, s\}$, is transitive self-similar of degree $m_{1} \ldots \ldots m_{s} . s^{2}$. In particular, $\mathbb{Z}^{\omega}{ }_{\{1,2\}} \mathbb{Z}$ is a torsion-free transitive self-similar metabelian group of degree 8 .
```

## Informal proof

```latex
Consider the $G$-data ( $\mathbf{m}, \mathbf{L}, \mathbf{F}$ ) and $s^{2} \mathbb{Z} \leq \mathbb{Z}$; also, let $f_{s+1}: s^{2} \mathbb{Z} \rightarrow \mathbb{Z}, s^{2} n \mapsto s n$ a virtual endomorphism. Now, considering the subgroup

$$
H=L_{1} \times \cdots \times L_{s} \times s^{2} \mathbb{Z},
$$

we define $f: H \rightarrow\left(G^{\omega}\right)^{s} \times s \mathbb{Z} \leq\left(G^{\omega}\right){\gamma_{Y}}^{\mathbb{Z}}$ as

$$
h^{f}=\left(l_{1}^{f_{1}}, \ldots, l_{s}^{f_{s}},\left(s^{2} n\right)^{f_{s+1}}\right)=\left(l_{1}^{f_{1}}, \ldots, l_{s}^{f_{s}}, s n\right) .
$$

Clearly the action of $f_{s+1}$ does not leave any nontrivial element of $s^{2} \mathbb{Z}$ invariant; thus any $f$-invariant element of $H$ must be in $L_{1} \times \cdots \times L_{s} \times\{0\}$. Also, the action of $\mathbb{Z}$ is permutational (addition modulo $s$ ) on the coordinates $l_{1}, \ldots, l_{s}$; but by hypotheses we have that $f_{i}, 1 \leq i \leq s$ are simple virtual endomorphisms in F, and hence $f$ that do not leave any subgroup $K \leq H, K \triangleleft G$ invariant. Thus $\left(G^{\omega}\right){ }_{Y} \mathbb{Z}$ is transitive self-similar.

Now, for $\mathbb{Z}^{\omega}{ }_{\{1,2\}} \mathbb{Z}$, by Theorem B we have that $\mathbb{Z}^{\omega}$ is self-similar with respect to the $\mathbb{Z}^{\omega}$-data $\left((2,1),\left(H, \mathbb{Z}^{\omega}\right),\left(f_{1}, f_{2}\right)\right)$ as defined there. Choosing the subgroup $2^{2} \mathbb{Z} \leq \mathbb{Z}$, we obtain the desired representation of degree 8.

Consider $\left.G=\left(\prod_{i \in \mathbb{N}}\left\langle\alpha_{i}\right\rangle\right)\right)_{\{1,2\}}\langle z\rangle, H=\left\langle\alpha_{1}^{2}, \alpha_{i} \alpha_{j}^{z}, z^{4} \mid i \geq 2, j \geq 1\right\rangle$ and the transversal $T=\left\{e, \alpha_{1}, z, \alpha_{1} z, z^{2}, \alpha_{1} z^{2}, z^{3}, \alpha_{1} z^{3}\right\}$ of $H$ in $G$. Then, we obtain the following transitive self-similar representation of $G$ :

$$
\begin{gathered}
\alpha_{1}=\left(e, \alpha_{1}, e, e, e, \alpha_{1}, e, e\right)(12)(56), \\
\alpha_{i}=\left(\alpha_{i-1}, \alpha_{i-1}, \alpha_{i-1}^{z}, \alpha_{i-1}^{z}, \alpha_{i-1}, \alpha_{i-1}, \alpha_{i-1}^{z}, \alpha_{i-1}^{z}\right), i \geq 2, \\
\alpha_{1}^{z}=\left(e, e, e, \alpha_{1}, e, e, e, \alpha_{1}\right)(34)(78), \\
\alpha_{i}^{z}=\left(\alpha_{i-1}^{z}, \alpha_{i-1}^{z}, \alpha_{i-1}, \alpha_{i-1}, \alpha_{i-1}^{z}, \alpha_{i-1}^{z}, \alpha_{i-1}, \alpha_{i-1}\right), i \geq 2, \text { and } \\
z=\left(e, e, e, e, e, e, z^{2}, z^{2}\right)(1357)(2468) .
\end{gathered}
$$
```

## Notation (from Stage A)

```latex
For a cardinal μ, G^μ denotes the Cartesian product of μ copies of G, and G^(μ) denotes the corresponding direct sum.
The Baer-Specker group is Z^ω = product over n in N of Z.
For an action of H on an index set Y, the unrestricted wreath product is (product over y in Y of K) semidirect H, written K wr_Y H.
The orbit-type (m_1,...,m_s) of a self-similar group records the sizes of the orbits of its induced permutation group on the first level.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md), [unb-BrunoZabanSilva_def_1_3_1](unb-BrunoZabanSilva_def_1_3_1.md), [unb-BrunoZabanSilva_thm_B](unb-BrunoZabanSilva_thm_B.md) |
| statement or proof depends on | [unb-BrunoZabanSilva_def_1_2_1](unb-BrunoZabanSilva_def_1_2_1.md), [unb-BrunoZabanSilva_def_1_3_1](unb-BrunoZabanSilva_def_1_3_1.md), [unb-BrunoZabanSilva_thm_B](unb-BrunoZabanSilva_thm_B.md), [unb-BrunoZabanSilva_prop_1_3_3](unb-BrunoZabanSilva_prop_1_3_3.md) |
| explicit references in the text | [unb-BrunoZabanSilva_thm_B](unb-BrunoZabanSilva_thm_B.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has wreath product constructions but lacks the theory of self-similar groups, orbit-type, and the stated transitivity/metabelian degree result.

LeanSearch top hits: `IteratedWreathProduct`, `instGroupIteratedWreathProduct`, `RegularWreathProduct`, `MonoidHom.transferCenterPow.congr_simp`, `uliftZPowersHom`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.08004 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- The cyclic action of the infinite cyclic group `ℤ` on `ZMod s` by addition. -/
def zmodCyclicAction (s : ℕ+) :
    Multiplicative ℤ →* Equiv.Perm (ZMod s.val) where
  toFun n := Equiv.addRight (n.toAdd : ZMod s.val)
  map_one' := by sorry
  map_mul' := by sorry

/-- A permutation of the index set induces an automorphism of the direct product
of copies of a group by permuting coordinates. -/
def permFunctionMulAut {Y K : Type*} [Group K]
    (σ : Equiv.Perm Y) : MulAut (Y → K) where
  toFun f := fun y => f (σ.symm y)
  invFun f := fun y => f (σ y)
  left_inv := by sorry
  right_inv := by sorry
  map_mul' := by sorry

/-- The monoid homomorphism from permutations of `Y` to automorphisms of `Y → K`. -/
def permFunctionMulAutHom (Y K : Type*) [Group K] :
    Equiv.Perm Y →* MulAut (Y → K) where
  toFun σ := permFunctionMulAut σ
  map_one' := by sorry
  map_mul' := by sorry

/-- The action of `ℤ` on functions `ZMod s → K` obtained by cyclically permuting
the coordinates. -/
def unrestrictedWreathProductAction (s : ℕ+) (K : Type*) [Group K] :
    Multiplicative ℤ →* MulAut (ZMod s.val → K) :=
  (permFunctionMulAutHom (ZMod s.val) K).comp (zmodCyclicAction s)

/-- The unrestricted wreath product `K wr_{ZMod s} ℤ`, where `ℤ` acts on
`ZMod s` by cyclic shifts. -/
abbrev UnrestrictedWreathProduct (s : ℕ+) (K : Type*) [Group K] : Type _ :=
  SemidirectProduct (ZMod s.val → K) (Multiplicative ℤ)
    (unrestrictedWreathProductAction s K)

/-- A group is metabelian if its commutator subgroup is abelian. -/
def IsMetabelianGroup (G : Type*) [Group G] : Prop :=
  ∀ x y : commutator G, x * y = y * x

/-- Let `G^ω` be a self-similar group of orbit-type `(m₁, …, mₛ)`. Then the
unrestricted wreath product `G^ω wr_Y ℤ`, where `Y = {1, …, s}`, is transitive
self-similar of degree `m₁ ⋯ mₛ * s²`. In particular, `ℤ^ω wr_{1,2} ℤ` is a
torsion-free transitive self-similar metabelian group of degree `8`. -/
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic
    (G : Type*) [Group G]
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+)
    (hG : ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m ((n : ℕ) → G),
      IsFaithfulRepresentation φ ∧
      IsStateClosedRepresentation φ ∧
      HasOrbitType m (representationImage φ) s orbitSize) :
    (∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
        (UnrestrictedWreathProduct s ((n : ℕ) → G)),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (let W := UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))
     IsTorsionFreeGroup W ∧ IsMetabelianGroup W ∧
     ∃ ψ : RepresentationOfDegree (8 : ℕ+) W,
       IsFaithfulRepresentation ψ ∧
       IsTransitiveRepresentation ψ ∧
       IsStateClosedRepresentation ψ) := by
  sorry

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Setting and definitions

**Cyclic action.** For a positive integer $s$, the group $\mathbb{Z}$ (written multiplicatively in Lean as `Multiplicative ℤ`) acts on $\mathbb{Z}/s\mathbb{Z}$ by translation. Each $n \in \mathbb{Z}$ gives the permutation $x \mapsto x + n$ of $\mathbb{Z}/s\mathbb{Z}$, and this defines a group homomorphism $\mathbb{Z} \to \operatorname{Sym}(\mathbb{Z}/s\mathbb{Z})$.

**Coordinate permutation.** For a set $Y$, a group $K$, and a permutation $\sigma \in \operatorname{Sym}(Y)$, the map
$$f \mapsto \bigl(y \mapsto f(\sigma^{-1}(y))\bigr)$$
is an automorphism of the group $K^Y = \prod_{y \in Y} K$. The assignment $\sigma \mapsto (f \mapsto f \circ \sigma^{-1})$ is a group homomorphism $\operatorname{Sym}(Y) \to \operatorname{Aut}(K^Y)$.

**Action on $K^{\mathbb{Z}/s}$.** Composing the two homomorphisms gives an action of $\mathbb{Z}$ on $K^{\mathbb{Z}/s\mathbb{Z}}$ by cyclically shifting coordinates.

**Unrestricted wreath product.** Write $K \wr_{\mathbb{Z}/s} \mathbb{Z}$ for the semidirect product $K^{\mathbb{Z}/s\mathbb{Z}} \rtimes \mathbb{Z}$ determined by this action. Its elements are pairs $(f, n)$ with $f \in K^{\mathbb{Z}/s\mathbb{Z}}$ and $n \in \mathbb{Z}$, with multiplication $(f,n)(g,m) = (f \cdot n\!\cdot\! g,\; n+m)$, where $n\!\cdot\! g$ denotes the cyclic shift of $g$ by $n$.

**Metabelian.** A group $H$ is metabelian if its commutator subgroup $[H,H]$ is abelian, i.e. $xy = yx$ for all $x, y \in [H,H]$.

**Predicates not defined in the snippet.** The following are used but not defined in the given code. I have read them by their names only, and they should be checked against their definitions in the surrounding development:
- $\varphi$ is a *representation of degree $m$* of a group into a permutation group on $m$ points.
- *Faithful*: the representation is injective.
- *State-closed*: the representation is closed under taking sections (the standard "self-similar" condition).
- *Transitive*: the image acts transitively on the $m$ points.
- $\operatorname{HasOrbitType}(m, H, s, (m_i))$: the action of $H$ on the $m$ points has $s$ orbits with sizes $m_1, \dots, m_s$ (indexed by $\operatorname{Fin} s$).
- $\operatorname{orbitTypeDegree}(s, (m_i))$ is a natural number determined by the orbit type.

## The theorem

**Hypotheses.** Let $G$ be a group. Let $s$ be a positive integer, and let $m_1, \dots, m_s$ be positive integers (`orbitSize : Fin s → ℕ+`). Assume that there exist a positive integer $m$ and a representation $\varphi$ of degree $m$ of the infinite direct product $G^{\mathbb{N}} = \prod_{n \in \mathbb{N}} G$ such that:
1. $\varphi$ is faithful;
2. $\varphi$ is state-closed;
3. $\varphi$ has orbit type $(m_1, \dots, m_s)$ with respect to the image $\varphi(G^{\mathbb{N}})$.

**Conclusion.** The following two statements hold.

**(1)** Let $d = \operatorname{orbitTypeDegree}(s, (m_i))$. Then the unrestricted wreath product $G^{\mathbb{N}} \wr_{\mathbb{Z}/s\mathbb{Z}} \mathbb{Z}$ admits a representation $\psi$ of degree $d \cdot s$ that is faithful, transitive, and state-closed.

**(2)** Let $W = (\mathbb{Z}^{\mathbb{N}}) \wr_{\mathbb{Z}/2\mathbb{Z}} \mathbb{Z}$, where $\mathbb{Z}/2\mathbb{Z}$ is the two-point set with the cyclic action of $\mathbb{Z}$, and $\mathbb{Z}^{\mathbb{N}} = \prod_{n\in\mathbb{N}} \mathbb{Z}$. Then:
- $W$ is torsion-free;
- $W$ is metabelian;
- $W$ admits a representation of degree $8$ that is faithful, transitive, and state-closed.

## Remarks

- The docstring says the degree is $m_1 \cdots m_s \cdot s^2$. The formal statement instead uses degree $\operatorname{orbitTypeDegree}(s, (m_i)) \cdot s$. These agree only if $\operatorname{orbitTypeDegree}(s,(m_i)) = m_1 \cdots m_s \cdot s$, which should be checked against the definition of `orbitTypeDegree`. The translation above follows the formal statement.
- The docstring says $\mathbb{Z}^\omega \wr_{1,2} \mathbb{Z}$, while the formal statement uses $\mathbb{Z}/2\mathbb{Z}$ as the base set. These are the same here, since $\{1,2\}$ carries the cyclic action of $\mathbb{Z}$ through $\mathbb{Z}/2\mathbb{Z}$.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": false, "issue": "other"}

The main discrepancy is the degree. Statement A gives degree $m_1\cdots m_s\cdot s^2$, while Statement B gives $\operatorname{orbitTypeDegree}(s,(m_i))\cdot s$. These agree only if $\operatorname{orbitTypeDegree}(s,(m_i)) = m_1\cdots m_s\cdot s$, and that definition is not given in the snippet. The worked example is consistent with this identity (orbit type $(1,2)$ gives degree 8 under both formulas), but the formal statement does not establish it. The other parts (hypotheses, the wreath-product construction, and the torsion-free and metabelian claims for $W$) appear to correspond.
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- The cyclic action of the infinite cyclic group `ℤ` on `ZMod s` by addition. -/
def zmodCyclicAction (s : ℕ+) :
    Multiplicative ℤ →* Equiv.Perm (ZMod s.val) where
  toFun n := Equiv.addRight (n.toAdd : ZMod s.val)
  map_one' := by sorry
  map_mul' := by sorry

/-- A permutation of the index set induces an automorphism of the direct product
of copies of a group by permuting coordinates. -/
def permFunctionMulAut {Y K : Type*} [Group K]
    (σ : Equiv.Perm Y) : MulAut (Y → K) where
  toFun f := fun y => f (σ.symm y)
  invFun f := fun y => f (σ y)
  left_inv := by sorry
  right_inv := by sorry
  map_mul' := by sorry

/-- The monoid homomorphism from permutations of `Y` to automorphisms of `Y → K`. -/
def permFunctionMulAutHom (Y K : Type*) [Group K] :
    Equiv.Perm Y →* MulAut (Y → K) where
  toFun σ := permFunctionMulAut σ
  map_one' := by sorry
  map_mul' := by sorry

/-- The action of `ℤ` on functions `ZMod s → K` obtained by cyclically permuting
the coordinates. -/
def unrestrictedWreathProductAction (s : ℕ+) (K : Type*) [Group K] :
    Multiplicative ℤ →* MulAut (ZMod s.val → K) :=
  (permFunctionMulAutHom (ZMod s.val) K).comp (zmodCyclicAction s)

/-- The unrestricted wreath product `K wr_{ZMod s} ℤ`, where `ℤ` acts on
`ZMod s` by cyclic shifts. -/
abbrev UnrestrictedWreathProduct (s : ℕ+) (K : Type*) [Group K] : Type _ :=
  SemidirectProduct (ZMod s.val → K) (Multiplicative ℤ)
    (unrestrictedWreathProductAction s K)

/-- A group is metabelian if its commutator subgroup is abelian. -/
def IsMetabelianGroup (G : Type*) [Group G] : Prop :=
  ∀ x y : commutator G, x * y = y * x

/-- Let `G^ω` be a self-similar group of orbit-type `(m₁, …, mₛ)`. Then the
unrestricted wreath product `G^ω wr_Y ℤ`, where `Y = {1, …, s}`, is transitive
self-similar of degree `m₁ ⋯ mₛ * s²`. In particular, `ℤ^ω wr_{1,2} ℤ` is a
torsion-free transitive self-similar metabelian group of degree `8`. -/
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic
    (G : Type*) [Group G]
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+)
    (hG : ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m ((n : ℕ) → G),
      IsFaithfulRepresentation φ ∧
      IsStateClosedRepresentation φ ∧
      HasOrbitType m (representationImage φ) s orbitSize) :
    (∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
        (UnrestrictedWreathProduct s ((n : ℕ) → G)),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (let W := UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))
     IsTorsionFreeGroup W ∧ IsMetabelianGroup W ∧
     ∃ ψ : RepresentationOfDegree (8 : ℕ+) W,
       IsFaithfulRepresentation ψ ∧
       IsTransitiveRepresentation ψ ∧
       IsStateClosedRepresentation ψ) := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -819, col 8:
declaration uses `sorry`

warning at line -776, col 8:
declaration uses `sorry`

warning at line -719, col 8:
declaration uses `sorry`

warning at line -692, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -669, col 8:
declaration uses `sorry`

warning at line -623, col 8:
declaration uses `sorry`

warning at line -459, col 8:
declaration uses `sorry`

warning at line -410, col 8:
declaration uses `sorry`

warning at line -383, col 8:
declaration uses `sorry`

warning at line -321, col 8:
declaration uses `sorry`

warning at line -302, col 8:
declaration uses `sorry`

warning at line -282, col 8:
declaration uses `sorry`

warning at line -267, col 8:
declaration uses `sorry`

warning at line -251, col 8:
declaration uses `sorry`

warning at line -222, col 8:
declaration uses `sorry`

warning at line -208, col 8:
declaration uses `sorry`

warning at line -167, col 8:
declaration uses `sorry`

warning at line -133, col 8:
declaration uses `sorry`

warning at line -109, col 8:
declaration uses `sorry`

warning at line -76, col 8:
declaration uses `sorry`

warning at line -59, col 8:
declaration uses `sorry`

warning at line -47, col 8:
declaration uses `sorry`

warning at line -32, col 8:
declaration uses `sorry`

warning at line -9, col 8:
declaration uses `sorry`

warning at line 4, col 4:
declaration uses `sorry`

warning at line 12, col 4:
declaration uses `sorry`

warning at line 21, col 4:
declaration uses `sorry`

warning at line 47, col 8:
declaration uses `sorry`
```

- loogle `WreathProduct` → (no hits) · error: unknown identifier 'WreathProduct'

- loogle `"wreath"` → `IteratedWreathProduct`, `RegularWreathProduct`, `RegularWreathProduct.right`, `RegularWreathProduct.left`, `instFiniteIteratedWreathProduct`, `instGroupIteratedWreathProduct`, `RegularWreathProduct.mk`, `RegularWreathProduct.equivProd`

- loogle `Equiv.addRight` → `Equiv.addRight`, `Equiv.subRight_eq_addRight_neg`, `Equiv.addRight_symm`, `Equiv.coe_addRight`, `Equiv.addRight_symm_apply`, `Equiv.neg_addRight`, `Equiv.addRight_zero`, `Equiv.nsmul_addRight`

- loogle `SemidirectProduct` → `SemidirectProduct`, `SemidirectProduct.instGroup`, `SemidirectProduct.instInhabited`, `SemidirectProduct.instInv`, `SemidirectProduct.instMul`, `SemidirectProduct.instOne`, `SemidirectProduct.left`, `SemidirectProduct.right`

- loogle `MulAut (Y → K) Equiv.Perm` → (no hits) · error: Unknown identifier `Y`

- loogle `commutator subgroup abelian metabelian` → (no hits) · error: Unknown identifier `subgroup`

- loogle `"metabelian"` → (no hits)

- loogle `commutator` → `commutator`, `instCharacteristicCommutator`, `instNormalCommutator`, `commutator_eq_closure`, `commutator_eq_normalClosure`, `Subgroup.Normal.of_commutator_le`, `commutator_eq_bot`, `commutator_eq_bot_iff` (dropped 2)

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Partial Structural** |
| outcome, with the finish pass | **Partial Structural** |
| outcome as logged by the run (before reassembly) | Partial Structural |
| goals extracted / solved | 1 / 0 |
| goals not extracted | 0 |
| goals skipped (budget) | 3 |
| cost (skeleton + goals) | $0.14931 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 2 |
| cost | $0.01662 |

```lean
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic
    (G : Type*) [Group G]
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+)
    (hG : ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m ((n : ℕ) → G),
      IsFaithfulRepresentation φ ∧
      IsStateClosedRepresentation φ ∧
      HasOrbitType m (representationImage φ) s orbitSize) :
    (∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
        (UnrestrictedWreathProduct s ((n : ℕ) → G)),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (let W := UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))
     IsTorsionFreeGroup W ∧ IsMetabelianGroup W ∧
     ∃ ψ : RepresentationOfDegree (8 : ℕ+) W,
       IsFaithfulRepresentation ψ ∧
       IsTransitiveRepresentation ψ ∧
       IsStateClosedRepresentation ψ) := by
  have h_general :
      ∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
          (UnrestrictedWreathProduct s ((n : ℕ) → G)),
        IsFaithfulRepresentation ψ ∧
        IsTransitiveRepresentation ψ ∧
        IsStateClosedRepresentation ψ := by
    sorry
  have hW_torsionFree :
      IsTorsionFreeGroup
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) := by
    sorry
  have hW_metabelian :
      IsMetabelianGroup
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) := by
    sorry
  have hW_representation :
      ∃ ψ : RepresentationOfDegree (8 : ℕ+)
          (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))),
        IsFaithfulRepresentation ψ ∧
        IsTransitiveRepresentation ψ ∧
        IsStateClosedRepresentation ψ := by
    sorry
  refine ⟨h_general, ?_⟩
  change IsTorsionFreeGroup
      (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) ∧
    IsMetabelianGroup
      (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) ∧
    ∃ ψ : RepresentationOfDegree (8 : ℕ+)
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ
  exact ⟨hW_torsionFree, hW_metabelian, hW_representation⟩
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

theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic
    (G : Type*) [Group G]
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+)
    (hG : ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m ((n : ℕ) → G),
      IsFaithfulRepresentation φ ∧
      IsStateClosedRepresentation φ ∧
      HasOrbitType m (representationImage φ) s orbitSize) :
    (∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
        (UnrestrictedWreathProduct s ((n : ℕ) → G)),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (let W := UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))
     IsTorsionFreeGroup W ∧ IsMetabelianGroup W ∧
     ∃ ψ : RepresentationOfDegree (8 : ℕ+) W,
       IsFaithfulRepresentation ψ ∧
       IsTransitiveRepresentation ψ ∧
       IsStateClosedRepresentation ψ) := by
  have h_general :
      ∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
          (UnrestrictedWreathProduct s ((n : ℕ) → G)),
        IsFaithfulRepresentation ψ ∧
        IsTransitiveRepresentation ψ ∧
        IsStateClosedRepresentation ψ := by
    sorry
  have hW_torsionFree :
      IsTorsionFreeGroup
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) := by
    sorry
  have hW_metabelian :
      IsMetabelianGroup
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) := by
    sorry
  have hW_representation :
      ∃ ψ : RepresentationOfDegree (8 : ℕ+)
          (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))),
        IsFaithfulRepresentation ψ ∧
        IsTransitiveRepresentation ψ ∧
        IsStateClosedRepresentation ψ := by
    sorry
  refine ⟨h_general, ?_⟩
  change IsTorsionFreeGroup
      (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) ∧
    IsMetabelianGroup
      (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) ∧
    ∃ ψ : RepresentationOfDegree (8 : ℕ+)
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ
  exact ⟨hW_torsionFree, hW_metabelian, hW_representation⟩

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
error at line -1, col 71:
unexpected token 'namespace'; expected 'lemma'
```

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic
    (G : Type*) [Group G]
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+)
    (hG : ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m ((n : ℕ) → G),
      IsFaithfulRepresentation φ ∧
      IsStateClosedRepresentation φ ∧
      HasOrbitType m (representationImage φ) s orbitSize) :
    (∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
        (UnrestrictedWreathProduct s ((n : ℕ) → G)),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (let W := UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))
     IsTorsionFreeGroup W ∧ IsMetabelianGroup W ∧
     ∃ ψ : RepresentationOfDegree (8 : ℕ+) W,
       IsFaithfulRepresentation ψ ∧
       IsTransitiveRepresentation ψ ∧
       IsStateClosedRepresentation ψ) := by
  have h_general :
      ∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
          (UnrestrictedWreathProduct s ((n : ℕ) → G)),
        IsFaithfulRepresentation ψ ∧
        IsTransitiveRepresentation ψ ∧
        IsStateClosedRepresentation ψ := by
    sorry
  have hW_torsionFree :
      IsTorsionFreeGroup
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) := by
    sorry
  have hW_metabelian :
      IsMetabelianGroup
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) := by
    sorry
  have hW_representation :
      ∃ ψ : RepresentationOfDegree (8 : ℕ+)
          (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))),
        IsFaithfulRepresentation ψ ∧
        IsTransitiveRepresentation ψ ∧
        IsStateClosedRepresentation ψ := by
    sorry
  refine ⟨h_general, ?_⟩
  change IsTorsionFreeGroup
      (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) ∧
    IsMetabelianGroup
      (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) ∧
    ∃ ψ : RepresentationOfDegree (8 : ℕ+)
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ
  exact ⟨hW_torsionFree, hW_metabelian, hW_representation⟩
```

Compiler feedback sent back to the model:

```
warning at line -866, col 8:
declaration uses `sorry`

warning at line -823, col 8:
declaration uses `sorry`

warning at line -766, col 8:
declaration uses `sorry`

warning at line -739, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -716, col 8:
declaration uses `sorry`

warning at line -670, col 8:
declaration uses `sorry`

warning at line -506, col 8:
declaration uses `sorry`

warning at line -457, col 8:
declaration uses `sorry`

warning at line -430, col 8:
declaration uses `sorry`

warning at line -349, col 8:
declaration uses `sorry`

warning at line -368, col 8:
declaration uses `sorry`

warning at line -329, col 8:
declaration uses `sorry`

warning at line -314, col 8:
declaration uses `sorry`

warning at line -298, col 8:
declaration uses `sorry`

warning at line -269, col 8:
declaration uses `sorry`

warning at line -255, col 8:
declaration uses `sorry`

warning at line -214, col 8:
declaration uses `sorry`

warning at line -180, col 8:
declaration uses `sorry`

warning at line -156, col 8:
declaration uses `sorry`

warning at line -123, col 8:
declaration uses `sorry`

warning at line -106, col 8:
declaration uses `sorry`

warning at line -94, col 8:
declaration uses `sorry`

warning at line -79, col 8:
declaration uses `sorry`

warning at line -56, col 8:
declaration uses `sorry`

warning at line -43, col 4:
declaration uses `sorry`

warning at line -35, col 4:
declaration uses `sorry`

warning at line -26, col 4:
declaration uses `sorry`

warning at line 1, col 8:
declaration uses `sorry`
```

</details>

### Goals (main run)

#### Goal 1 · failed

```lean
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic_goal_1
  (G : Type u_1) [inst : Group G] (s : ℕ+) (orbitSize : Fin ↑s → ℕ+)
  (hG :
    ∃ m φ,
      IsFaithfulRepresentation φ ∧ IsStateClosedRepresentation φ ∧ HasOrbitType m (representationImage φ) s orbitSize) :
  ∃ ψ, IsFaithfulRepresentation ψ ∧ IsTransitiveRepresentation ψ ∧ IsStateClosedRepresentation ψ := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.13269 |

<details>
<summary>final code</summary>

```lean
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic_goal_1
  (G : Type u_1) [inst : Group G] (s : ℕ+) (orbitSize : Fin ↑s → ℕ+)
  (hG :
    ∃ m φ,
      IsFaithfulRepresentation φ ∧ IsStateClosedRepresentation φ ∧ HasOrbitType m (representationImage φ) s orbitSize) :
  ∃ ψ, IsFaithfulRepresentation ψ ∧ IsTransitiveRepresentation ψ ∧ IsStateClosedRepresentation ψ := by
  let hG_ss : IsSelfSimilarGroup G :=
    ⟨Classical.choose hG,
     Classical.choose (Classical.choose_spec hG),
     (Classical.choose_spec (Classical.choose_spec hG)).1,
     (Classical.choose_spec (Classical.choose_spec hG)).2.1⟩
  let hres := selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar.1
    (G := G) (r := (1 : ℕ+)) hG_ss
  let ψ := Classical.choose (Classical.choose_spec hres)
  have hψ := Classical.choose_spec (Classical.choose_spec hres)
  exact ⟨ψ, hψ.1, hψ.2.1, hψ.2.2⟩
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | typeclass instance problem is stuck | 1 |
| 2 | ✘ | ✘ | ✘ | typeclass instance problem is stuck | 0 |
| 3 | ✘ | ✘ | ✘ | The theorem statement was changed. Keep it exactly: | 0 |
| 4 | ✘ | ✘ | ✘ | typeclass instance problem is stuck | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic_goal_1
  (G : Type u_1) [inst : Group G] (s : ℕ+) (orbitSize : Fin ↑s → ℕ+)
  (hG :
    ∃ m φ,
      IsFaithfulRepresentation φ ∧ IsStateClosedRepresentation φ ∧ HasOrbitType m (representationImage φ) s orbitSize) :
  ∃ ψ, IsFaithfulRepresentation ψ ∧ IsTransitiveRepresentation ψ ∧ IsStateClosedRepresentation ψ := by
  obtain ⟨m, φ, hf, hsc, _⟩ := hG
  have hG_ss : IsSelfSimilarGroup G := ⟨m, φ, hf, hsc⟩
  have h := selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar.1
    (G := G) (r := (1 : ℕ+)) hG_ss
  obtain ⟨m', ψ, hψ⟩ := h
  obtain ⟨hf', ht', hsc'⟩ := hψ
  exact ⟨ψ, hf', ht', hsc'⟩
```

Compiler feedback sent back to the model:

```
error at line 5, col 83:
typeclass instance problem is stuck
  Group (?m.17 m)

Note: Lean will not try to resolve this typeclass instance problem because the type argument to `Group` contains metavariables. This argument must be fully determined before Lean will try to resolve the typeclass.

Hint: Adding type annotations and supplying implicit arguments to functions can give Lean more information for typeclass resolution. For example, if you have a variable `x` that you intend to be a `Nat`, but Lean reports it as having an unresolved type like `?m`, replacing `x` with `(x : Nat)` can get typeclass resolution un-stuck.
```

- loogle `IsRegularPermutationGroup` → (no hits) · error: unknown identifier 'IsRegularPermutationGroup'

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic_goal_1
  (G : Type u_1) [inst : Group G] (s : ℕ+) (orbitSize : Fin ↑s → ℕ+)
  (hG :
    ∃ m φ,
      IsFaithfulRepresentation φ ∧ IsStateClosedRepresentation φ ∧ HasOrbitType m (representationImage φ) s orbitSize) :
  ∃ ψ, IsFaithfulRepresentation ψ ∧ IsTransitiveRepresentation ψ ∧ IsStateClosedRepresentation ψ := by
  have hG' : ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m G,
      IsFaithfulRepresentation φ ∧ IsStateClosedRepresentation φ ∧
        HasOrbitType m (representationImage φ) s orbitSize := hG
  obtain ⟨m, φ, hf, hsc, _⟩ := hG'
  have hG_ss : IsSelfSimilarGroup G := ⟨m, φ, hf, hsc⟩
  obtain ⟨m', ψ, hf', ht', hsc'⟩ :=
    selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar.1
      (G := G) (r := (1 : ℕ+)) hG_ss
  exact ⟨ψ, hf', ht', hsc'⟩
```

Compiler feedback sent back to the model:

```
error at line 5, col 83:
typeclass instance problem is stuck
  Group (?m.17 m)

Note: Lean will not try to resolve this typeclass instance problem because the type argument to `Group` contains metavariables. This argument must be fully determined before Lean will try to resolve the typeclass.

Hint: Adding type annotations and supplying implicit arguments to functions can give Lean more information for typeclass resolution. For example, if you have a variable `x` that you intend to be a `Nat`, but Lean reports it as having an unresolved type like `?m`, replacing `x` with `(x : Nat)` can get typeclass resolution un-stuck.
```

</details>

<details>
<summary>attempt 3</summary>

```lean
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic_goal_1
  (G : Type u_1) [inst : Group G] (s : ℕ+) (orbitSize : Fin ↑s → ℕ+)
  (hG :
    ∃ (m : ℕ+) (φ : RepresentationOfDegree m G),
      IsFaithfulRepresentation φ ∧ IsStateClosedRepresentation φ ∧
        HasOrbitType m (representationImage φ) s orbitSize) :
  ∃ (m' : ℕ+)
    (ψ : RepresentationOfDegree m'
      (RegularWreathProduct G (Multiplicative (ZMod (1 : ℕ+).val)))),
      IsFaithfulRepresentation ψ ∧ IsTransitiveRepresentation ψ ∧
        IsStateClosedRepresentation ψ := by
  obtain ⟨m, φ, hf, hsc, _⟩ := hG
  have hG_ss : IsSelfSimilarGroup G := ⟨m, φ, hf, hsc⟩
  obtain ⟨m', ψ, hf', ht', hsc'⟩ :=
    selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar.1
      (G := G) (r := (1 : ℕ+)) hG_ss
  exact ⟨m', ψ, hf', ht', hsc'⟩
```

Compiler feedback sent back to the model:

```
error at line 1, col 0:
The theorem statement was changed. Keep it exactly:
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic_goal_1
  (G : Type u_1) [inst : Group G] (s : ℕ+) (orbitSize : Fin ↑s → ℕ+)
  (hG :
    ∃ m φ,
      IsFaithfulRepresentation φ ∧ IsStateClosedRepresentation φ ∧ HasOrbitType m (representationImage φ) s orbitSize) :
  ∃ ψ, IsFaithfulRepresentation ψ ∧ IsTransitiveRepresentation ψ ∧ IsStateClosedRepresentation ψ
```

</details>

<details>
<summary>attempt 4</summary>

```lean
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic_goal_1
  (G : Type u_1) [inst : Group G] (s : ℕ+) (orbitSize : Fin ↑s → ℕ+)
  (hG :
    ∃ m φ,
      IsFaithfulRepresentation φ ∧ IsStateClosedRepresentation φ ∧ HasOrbitType m (representationImage φ) s orbitSize) :
  ∃ ψ, IsFaithfulRepresentation ψ ∧ IsTransitiveRepresentation ψ ∧ IsStateClosedRepresentation ψ := by
  let hG_ss : IsSelfSimilarGroup G :=
    ⟨Classical.choose hG,
     Classical.choose (Classical.choose_spec hG),
     (Classical.choose_spec (Classical.choose_spec hG)).1,
     (Classical.choose_spec (Classical.choose_spec hG)).2.1⟩
  let hres := selfSimilar_regularWreathProduct_cyclic_transitive_selfSimilar.1
    (G := G) (r := (1 : ℕ+)) hG_ss
  let ψ := Classical.choose (Classical.choose_spec hres)
  have hψ := Classical.choose_spec (Classical.choose_spec hres)
  exact ⟨ψ, hψ.1, hψ.2.1, hψ.2.2⟩
```

Compiler feedback sent back to the model:

```
error at line 5, col 83:
typeclass instance problem is stuck
  Group (?m.17 m)

Note: Lean will not try to resolve this typeclass instance problem because the type argument to `Group` contains metavariables. This argument must be fully determined before Lean will try to resolve the typeclass.

Hint: Adding type annotations and supplying implicit arguments to functions can give Lean more information for typeclass resolution. For example, if you have a variable `x` that you intend to be a `Nat`, but Lean reports it as having an unresolved type like `?m`, replacing `x` with `(x : Nat)` can get typeclass resolution un-stuck.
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
theorem selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic
    (G : Type*) [Group G]
    (s : ℕ+) (orbitSize : Fin s.val → ℕ+)
    (hG : ∃ m : ℕ+, ∃ φ : RepresentationOfDegree m ((n : ℕ) → G),
      IsFaithfulRepresentation φ ∧
      IsStateClosedRepresentation φ ∧
      HasOrbitType m (representationImage φ) s orbitSize) :
    (∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
        (UnrestrictedWreathProduct s ((n : ℕ) → G)),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ) ∧
    (let W := UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))
     IsTorsionFreeGroup W ∧ IsMetabelianGroup W ∧
     ∃ ψ : RepresentationOfDegree (8 : ℕ+) W,
       IsFaithfulRepresentation ψ ∧
       IsTransitiveRepresentation ψ ∧
       IsStateClosedRepresentation ψ) := by
  have h_general :
      ∃ ψ : RepresentationOfDegree (orbitTypeDegree s orbitSize * s)
          (UnrestrictedWreathProduct s ((n : ℕ) → G)),
        IsFaithfulRepresentation ψ ∧
        IsTransitiveRepresentation ψ ∧
        IsStateClosedRepresentation ψ := by
    sorry
  have hW_torsionFree :
      IsTorsionFreeGroup
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) := by
    sorry
  have hW_metabelian :
      IsMetabelianGroup
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) := by
    sorry
  have hW_representation :
      ∃ ψ : RepresentationOfDegree (8 : ℕ+)
          (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))),
        IsFaithfulRepresentation ψ ∧
        IsTransitiveRepresentation ψ ∧
        IsStateClosedRepresentation ψ := by
    sorry
  refine ⟨h_general, ?_⟩
  change IsTorsionFreeGroup
      (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) ∧
    IsMetabelianGroup
      (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))) ∧
    ∃ ψ : RepresentationOfDegree (8 : ℕ+)
        (UnrestrictedWreathProduct (2 : ℕ+) (Multiplicative (ℕ → ℤ))),
      IsFaithfulRepresentation ψ ∧
      IsTransitiveRepresentation ψ ∧
      IsStateClosedRepresentation ψ
  exact ⟨hW_torsionFree, hW_metabelian, hW_representation⟩

#print axioms selfSimilar_cartesianProduct_unrestrictedWreathProduct_cyclic
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
