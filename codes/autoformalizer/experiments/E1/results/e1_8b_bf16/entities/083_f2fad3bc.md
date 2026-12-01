# 083 · 9.4.1.4 Proposition · theorem

[← index](../README.md)

| field | value |
|---|---|
| uuid | `f2fad3bc-c846-4f34-ac78-ba7d2e502731` |
| MathAtlas source file | `Berkeley Lectures on Lie Groups and Quantum Groups - Borcherds` |
| type | theorem |
| dependency depth (stratum) | 0 (0) |
| MA-Hard | no |
| CriticLean judge | 8b_bf16 |

## MathAtlas text

```latex
_The map \(r:\mathcal{S}(\mathfrak{g}^{*})^{G}\to\mathcal{S}(\mathfrak{h}^{*})^{W}\) is an isomorphism._
```

## Dependencies (`entity_links`)

None.

## Verdicts

| run | status | compiles | at attempt 1 | CriticLean | Haiku | Haiku issue | **Correct** | turns | trivial tactic |
|---|---|---|---|---|---|---|---|---|---|
| [deepseek/S1](#deepseek-s1) | success | ✔ | ✘ | ✔ | ✘ | missing hypothesis | **✘** | 2 |  |
| [deepseek/S2a](#deepseek-s2a) | success | ✔ | ✔ | ✘ | ✘ | missing hypothesis | **✘** | 1 |  |
| [deepseek/S2b](#deepseek-s2b) | success | ✔ | ✔ | ✘ | ✘ | missing hypothesis | **✘** | 1 |  |
| [deepseek/S3b](#deepseek-s3b) | success | ✔ | ✔ | ? | ✘ | missing hypothesis | **✘** | 1 |  |
| [goedel/S1](#goedel-s1) | failed | ✘ | ✘ | · | · |  | **✘** | 6 |  |
| [goedel/S2a](#goedel-s2a) | failed | ✘ | ✘ | · | · |  | **✘** | 5 |  |
| [goedel/S3a](#goedel-s3a) | failed | ✘ | ✘ | · | · |  | **✘** | 2 |  |

Lean outputs side by side (final `code` of each run):

<details>
<summary>deepseek/S1 · ✔ ✔ ✘</summary>

```lean
def invariantsSubalgebra (k A G : Type*) [CommSemiring k] [Semiring A] [Algebra k A]
    [Group G] [MulSemiringAction G A] [SMulCommClass G k A] : Subalgebra k A where
  carrier := {a | ∀ g : G, g • a = a}
  zero_mem' := by sorry
  add_mem' := by sorry
  one_mem' := by sorry
  mul_mem' := by sorry
  algebraMap_mem' := by sorry

theorem chevalleyRestriction_isomorphism
    (k : Type*) [Field k]
    (𝔤 𝔥 : Type*) [LieRing 𝔤] [Module k 𝔤] [LieAlgebra k 𝔤]
      [LieRing 𝔥] [Module k 𝔥] [LieAlgebra k 𝔥]
    (G W : Type*) [Group G] [Group W]
    [MulSemiringAction G (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [MulSemiringAction W (SymmetricAlgebra k (Module.Dual k 𝔥))]
    [SMulCommClass G k (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [SMulCommClass W k (SymmetricAlgebra k (Module.Dual k 𝔥))]
    (r : (invariantsSubalgebra k (SymmetricAlgebra k (Module.Dual k 𝔤)) G) →ₐ[k]
         (invariantsSubalgebra k (SymmetricAlgebra k (Module.Dual k 𝔥)) W)) :
    Function.Bijective r := by
  sorry
```

</details>

<details>
<summary>deepseek/S2a · ✔ ✘ ✘</summary>

```lean
-- `SgInv` represents `S(𝔤*)^G` and `ShInv` represents `S(𝔥*)^W`.
theorem chevalleyRestriction_isIsomorphism
    {k : Type*} [CommRing k]
    {SgInv ShInv : Type*} [CommRing SgInv] [CommRing ShInv]
    [Algebra k SgInv] [Algebra k ShInv]
    (r : SgInv →ₐ[k] ShInv) :
    Function.Bijective r := by
  sorry
```

</details>

<details>
<summary>deepseek/S2b · ✔ ✘ ✘</summary>

```lean
theorem chevalleyRestriction_isIsomorphism
    {k : Type*} [Field k]
    {𝔤 𝔥 : Type*} [AddCommGroup 𝔤] [Module k 𝔤]
    [AddCommGroup 𝔥] [Module k 𝔥]
    {G W : Type*} [Group G] [Group W]
    [MulSemiringAction G (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [MulSemiringAction W (SymmetricAlgebra k (Module.Dual k 𝔥))]
    [SMulCommClass G k (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [SMulCommClass W k (SymmetricAlgebra k (Module.Dual k 𝔥))]
    (r : ↥(FixedPoints.subalgebra k (SymmetricAlgebra k (Module.Dual k 𝔤)) G) →ₐ[k]
         ↥(FixedPoints.subalgebra k (SymmetricAlgebra k (Module.Dual k 𝔥)) W)) :
    Function.Bijective r := by
  sorry
```

</details>

<details>
<summary>deepseek/S3b · ✔ ? ✘</summary>

```lean
theorem chevalleyRestriction_isomorphism
    (k : Type*) [Field k]
    (n m : ℕ)
    (G W : Type*) [Group G] [Group W]
    [MulSemiringAction G (MvPolynomial (Fin n) k)]
    [MulSemiringAction W (MvPolynomial (Fin m) k)]
    (r : MvPolynomial (Fin n) k →ₐ[k] MvPolynomial (Fin m) k)
    (hr : ∀ x, (∀ g : G, g • x = x) → ∀ w : W, w • r x = r x) :
    Function.Bijective
      (fun x : {x : MvPolynomial (Fin n) k // ∀ g : G, g • x = x} =>
        (⟨r x.1, hr x.1 x.2⟩ : {y : MvPolynomial (Fin m) k // ∀ w : W, w • y = y})) := by
  sorry
```

</details>

<details>
<summary>goedel/S1 · ✘ · ·</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc (G : Type*) [Group G] (g : Type*) [AddCommGroup g] [Module ℝ g] 
  [FiniteDimensional ℝ g] (h : Type*) [AddCommGroup h] [Module ℝ h] [FiniteDimensional ℝ h]
  (W : Type*) [Group W] 
  (hW : W ≃* (G ⧸ Subgroup.normalClosure (Set.range (fun x : G => x * x)))) 
  (h_sub : h →ₗ[ℝ] g) (h_inj : Function.Injective h) :
  let g_star := g →ₗ[ℝ] ℝ
  let h_star := h →ₗ[ℝ] ℝ
  let S_g := {f : g_star → ℝ | ∀ g : G, ∀ x : g_star, f (g • x) = f x}
  let S_h := {f : h_star → ℝ | ∀ w : W, ∀ x : h_star, f (w • x) = f x}
  ∃ (r : S_g ≃ S_h), True := by sorry
```

</details>

<details>
<summary>goedel/S2a · ✘ · ·</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k G H : Type*} [CommRing k] [Group G] [Group H] 
  (ρ : G →* H) (A : Type*) [AddCommGroup A] [Module k A] [Module G A] [Module H A] 
  [Module.End k A] :
  Nonempty (Module.Isomorphism k 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk ρ A))) 
      (Submodule.span k (Set.range (Module.End.mk ρ A)))) 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H A) A))) 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H A) A))))) := by sorry
```

</details>

<details>
<summary>goedel/S3a · ✘ · ·</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k : Type*} [Field k] {G W : Type*} [Group G] [Group W] 
  {g h : Type*} [AddCommGroup g] [Module k g] [AddCommGroup h] [Module k h]
  [DerivRing k g] [DerivRing k h]
  (ρ : G →* h) (A : g →ₗ[k] g) (B : h →ₗ[k] h) :
  -- The map r: S(g*)^G → S(h*)^W is an isomorphism
  sorry := by sorry
```

</details>

## deepseek S1

*compile-repair loop, N = 8*

| field | value |
|---|---|
| status / stop reason | success / success |
| verdict (compiles CriticLean Haiku) | ✔ ✔ ✘ |
| Correct | ✘ |
| turns | 2 |
| searches (dropped) | 0 (0) |
| tokens in / out | 854 / 12188 |
| LLM seconds | 54.3 |
| trivial tactic | — |
| vacuous tactic | — |

### Final Lean code

```lean
def invariantsSubalgebra (k A G : Type*) [CommSemiring k] [Semiring A] [Algebra k A]
    [Group G] [MulSemiringAction G A] [SMulCommClass G k A] : Subalgebra k A where
  carrier := {a | ∀ g : G, g • a = a}
  zero_mem' := by sorry
  add_mem' := by sorry
  one_mem' := by sorry
  mul_mem' := by sorry
  algebraMap_mem' := by sorry

theorem chevalleyRestriction_isomorphism
    (k : Type*) [Field k]
    (𝔤 𝔥 : Type*) [LieRing 𝔤] [Module k 𝔤] [LieAlgebra k 𝔤]
      [LieRing 𝔥] [Module k 𝔥] [LieAlgebra k 𝔥]
    (G W : Type*) [Group G] [Group W]
    [MulSemiringAction G (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [MulSemiringAction W (SymmetricAlgebra k (Module.Dual k 𝔥))]
    [SMulCommClass G k (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [SMulCommClass W k (SymmetricAlgebra k (Module.Dual k 𝔥))]
    (r : (invariantsSubalgebra k (SymmetricAlgebra k (Module.Dual k 𝔤)) G) →ₐ[k]
         (invariantsSubalgebra k (SymmetricAlgebra k (Module.Dual k 𝔥)) W)) :
    Function.Bijective r := by
  sorry
```

### CriticLean

Verdict: **✔ Correct** (the raw reasoning is not shown here; it is in `runs/critic_<judge>.jsonl`, field `critic_raw`)

### Haiku back-translation

Equivalent: **✘** · issue: missing hypothesis

Lean back-translated to English:

```markdown
## Translation

**Definition (`invariantsSubalgebra`).** Let $k$ be a commutative semiring, $A$ a semiring that is a $k$-algebra, and $G$ a group acting on $A$ by ring automorphisms (a `MulSemiringAction`) such that the action commutes with scalar multiplication by $k$ (`SMulCommClass G k A`). The **invariant subalgebra** $A^G$ is the set
$$A^G = \{\, a \in A \;:\; g \cdot a = a \text{ for all } g \in G \,\},$$
regarded as a $k$-subalgebra of $A$. (The four closure properties and the $k$-algebra-image property are the `sorry` obligations, so they are not part of the statement.)

**Theorem (`chevalleyRestriction_isomorphism`).** Let $k$ be a field, and let $\mathfrak g$ and $\mathfrak h$ be Lie algebras over $k$. Let $G$ and $W$ be groups, with:

- an action of $G$ on $S(\mathfrak g^*)$ by ring automorphisms, commuting with the scalar action of $k$;
- an action of $W$ on $S(\mathfrak h^*)$ by ring automorphisms, commuting with the scalar action of $k$.

Here $\mathfrak g^* = \operatorname{Hom}_k(\mathfrak g, k)$ is the dual space, and $S(\mathfrak g^*)$ is its symmetric algebra over $k$; similarly for $\mathfrak h^*$.

Let
$$r : S(\mathfrak g^*)^G \longrightarrow S(\mathfrak h^*)^W$$
be an arbitrary homomorphism of $k$-algebras. Then $r$ is bijective.

No finite-dimensionality, characteristic, semisimplicity, or compatibility hypothesis is imposed on $\mathfrak g$, $\mathfrak h$, $G$, $W$, or the actions, and $r$ is not assumed to be a restriction map.

## Remark on the formal statement

As written, the theorem quantifies over *all* $k$-algebra homomorphisms $r$, with no hypothesis relating $r$ to the actions. This is false in general. For example, take $k = \mathbb{Q}$, $\mathfrak g = \mathbb{Q}$ (one-dimensional abelian), $\mathfrak h = 0$, and $G = W = $ the trivial group. Then $S(\mathfrak g^*)^G = \mathbb{Q}[x]$ and $S(\mathfrak h^*)^W = \mathbb{Q}$. The evaluation map $x \mapsto 0$ is a $\mathbb{Q}$-algebra homomorphism that is surjective but not injective.

The intended result is presumably the Chevalley restriction theorem, in which $r$ is the restriction map induced by an inclusion $\mathfrak h \subseteq \mathfrak g$ (or an isomorphism of Cartan subalgebras) and the hypotheses include conditions such as characteristic zero, reductivity, and the appropriate Weyl group actions. Those hypotheses are absent here, so the formal statement is stronger than the theorem it appears to model.
```

Comparison with the MathAtlas text:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A asserts that the specific restriction map $r$ is an isomorphism, under the standard Chevalley hypotheses (for example, characteristic zero and reductivity). Statement B quantifies over all $k$-algebra homomorphisms $r$ and omits those hypotheses. The remark in B gives a counterexample: the evaluation map $\mathbb{Q}[x]\to\mathbb{Q}$ is a $\mathbb{Q}$-algebra homomorphism that is not injective. So B is a strictly stronger and false statement, not a restatement of A.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✔ | ✘ | failed to synthesize instance of type class | 0 |
| 2 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
def invariantsSubalgebra (k A G : Type*) [CommSemiring k] [Semiring A] [Algebra k A]
    [Group G] [MulSemiringAction G A] [SMulCommClass G k A] : Subalgebra k A where
  carrier := {a | ∀ g : G, g • a = a}
  zero_mem' := by sorry
  add_mem' := by sorry
  one_mem' := by sorry
  mul_mem' := by sorry
  algebraMap_mem' := by sorry

theorem chevalleyRestriction_isomorphism
    (k : Type*) [Field k]
    (𝔤 𝔥 : Type*) [AddCommGroup 𝔤] [Module k 𝔤] [LieAlgebra k 𝔤]
      [AddCommGroup 𝔥] [Module k 𝔥] [LieAlgebra k 𝔥]
    (G W : Type*) [Group G] [Group W]
    [MulSemiringAction G (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [MulSemiringAction W (SymmetricAlgebra k (Module.Dual k 𝔥))]
    [SMulCommClass G k (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [SMulCommClass W k (SymmetricAlgebra k (Module.Dual k 𝔥))]
    (r : (invariantsSubalgebra k (SymmetricAlgebra k (Module.Dual k 𝔤)) G) →ₐ[k]
         (invariantsSubalgebra k (SymmetricAlgebra k (Module.Dual k 𝔥)) W)) :
    Function.Bijective r := by
  sorry
```

Compiler feedback sent back to the model:

```
error at line 12, col 53:
failed to synthesize instance of type class
  LieRing 𝔤

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

</details>

<details>
<summary>attempt 2</summary>

```lean
def invariantsSubalgebra (k A G : Type*) [CommSemiring k] [Semiring A] [Algebra k A]
    [Group G] [MulSemiringAction G A] [SMulCommClass G k A] : Subalgebra k A where
  carrier := {a | ∀ g : G, g • a = a}
  zero_mem' := by sorry
  add_mem' := by sorry
  one_mem' := by sorry
  mul_mem' := by sorry
  algebraMap_mem' := by sorry

theorem chevalleyRestriction_isomorphism
    (k : Type*) [Field k]
    (𝔤 𝔥 : Type*) [LieRing 𝔤] [Module k 𝔤] [LieAlgebra k 𝔤]
      [LieRing 𝔥] [Module k 𝔥] [LieAlgebra k 𝔥]
    (G W : Type*) [Group G] [Group W]
    [MulSemiringAction G (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [MulSemiringAction W (SymmetricAlgebra k (Module.Dual k 𝔥))]
    [SMulCommClass G k (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [SMulCommClass W k (SymmetricAlgebra k (Module.Dual k 𝔥))]
    (r : (invariantsSubalgebra k (SymmetricAlgebra k (Module.Dual k 𝔤)) G) →ₐ[k]
         (invariantsSubalgebra k (SymmetricAlgebra k (Module.Dual k 𝔥)) W)) :
    Function.Bijective r := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 1, col 4:
declaration uses `sorry`

warning at line 10, col 8:
declaration uses `sorry`

warning at line 10, col 8:
Overlapping instance parameters in `chevalleyRestriction_isomorphism`:

⚠️ `[Module k 𝔤]` and `[LieAlgebra k 𝔤]` can be used to infer conflicting versions of `[SMul k 𝔤]`.
💡️ Of these, `[Module k 𝔤]` may be removed.
⚠️ `[Module k 𝔥]` and `[LieAlgebra k 𝔥]` can be used to infer conflicting versions of `[SMul k 𝔥]`.
💡️ Of these, `[Module k 𝔥]` may be removed.

When a data-carrying type class has multiple potential instances coming from different instance parameters, then these potential instances are incompatible. This is an example of an "instance diamond", which leads to unexpected unification failures.

Delete or combine some of your instance parameters to avoid this.

Note: This linter can be disabled with `set_option linter.overlappingInstances false`
```

</details>

## deepseek S2a

*S1 + LeanSearch top-8 premises in the prompt*

| field | value |
|---|---|
| status / stop reason | success / success |
| verdict (compiles CriticLean Haiku) | ✔ ✘ ✘ |
| Correct | ✘ |
| turns | 1 |
| searches (dropped) | 0 (0) |
| tokens in / out | 1749 / 3057 |
| LLM seconds | 17.5 |
| trivial tactic | — |
| vacuous tactic | — |

### Final Lean code

```lean
-- `SgInv` represents `S(𝔤*)^G` and `ShInv` represents `S(𝔥*)^W`.
theorem chevalleyRestriction_isIsomorphism
    {k : Type*} [CommRing k]
    {SgInv ShInv : Type*} [CommRing SgInv] [CommRing ShInv]
    [Algebra k SgInv] [Algebra k ShInv]
    (r : SgInv →ₐ[k] ShInv) :
    Function.Bijective r := by
  sorry
```

### CriticLean

Verdict: **✘ Incorrect** (the raw reasoning is not shown here; it is in `runs/critic_<judge>.jsonl`, field `critic_raw`)

### Haiku back-translation

Equivalent: **✘** · issue: missing hypothesis

Lean back-translated to English:

```markdown
**Translation:**

Let $k$ be a commutative ring. Let $A$ and $B$ be commutative $k$-algebras. Let $r\colon A \to B$ be a homomorphism of $k$-algebras. Then $r$ is bijective, i.e., it is both injective and surjective.

The comment indicates the intended instance: $A$ plays the role of $S(\mathfrak g^*)^G$ and $B$ the role of $S(\mathfrak h^*)^W$, with $r$ the Chevalley restriction map. The theorem as stated, however, quantifies over all commutative $k$-algebras and all $k$-algebra maps, with no hypotheses on $k$, $\mathfrak g$, $G$, or $W$.

**Caveat:** In this generality the statement is false. Take $k$ any nonzero commutative ring, $A = k$, and $B = 0$ (the zero ring, which is a $k$-algebra). The unique $k$-algebra map $r\colon k \to 0$ sends $1$ and $0$ to the same element, so it is not injective. The Chevalley restriction theorem requires additional hypotheses (for example, $G$ connected reductive, $k$ algebraically closed of characteristic zero, and $\mathfrak g$ and $\mathfrak h$ the appropriate Lie algebra and Cartan subalgebra). Since you asked not to add or remove hypotheses, I have translated the statement exactly as written, but it cannot be proved in this form.
```

Comparison with the MathAtlas text:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A is the Chevalley restriction theorem for specific objects: the invariant rings $\mathcal{S}(\mathfrak{g}^*)^G$ and $\mathcal{S}(\mathfrak{h}^*)^W$ with the restriction map $r$. It holds under the standard setting (for example, $G$ connected reductive over an algebraically closed field of characteristic zero). Statement B drops all of that setting and asserts that every $k$-algebra homomorphism between arbitrary commutative $k$-algebras is bijective. That is false, as the counterexample $k \to 0$ shows. The main discrepancy is the missing hypotheses, though B's generalization to arbitrary algebras also means it is not about the intended objects.
````

<details>
<summary>passive LeanSearch premises (8)</summary>

- `Rep.coinvariantsTensorIndIso_hom`
- `Rep.coinvariantsTensorIndIso`
- `Rep.indResHomEquiv`
- `Rep.resCoindHomEquiv`
- `Rep.coinvariantsTensorIndNatIso`
- `Subrepresentation.subrepresentationSubmoduleOrderIso`
- `FDRep.dualTensorIsoLinHom`
- `Representation.mapSubmodule`

</details>

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
-- `SgInv` represents `S(𝔤*)^G` and `ShInv` represents `S(𝔥*)^W`.
theorem chevalleyRestriction_isIsomorphism
    {k : Type*} [CommRing k]
    {SgInv ShInv : Type*} [CommRing SgInv] [CommRing ShInv]
    [Algebra k SgInv] [Algebra k ShInv]
    (r : SgInv →ₐ[k] ShInv) :
    Function.Bijective r := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 2, col 8:
declaration uses `sorry`
```

</details>

## deepseek S2b

*S1 + agentic loogle / leansearch tools (8 searches)*

| field | value |
|---|---|
| status / stop reason | success / success |
| verdict (compiles CriticLean Haiku) | ✔ ✘ ✘ |
| Correct | ✘ |
| turns | 1 |
| searches (dropped) | 5 (3) |
| tokens in / out | 17513 / 3388 |
| LLM seconds | 30.7 |
| trivial tactic | — |
| vacuous tactic | — |

### Final Lean code

```lean
theorem chevalleyRestriction_isIsomorphism
    {k : Type*} [Field k]
    {𝔤 𝔥 : Type*} [AddCommGroup 𝔤] [Module k 𝔤]
    [AddCommGroup 𝔥] [Module k 𝔥]
    {G W : Type*} [Group G] [Group W]
    [MulSemiringAction G (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [MulSemiringAction W (SymmetricAlgebra k (Module.Dual k 𝔥))]
    [SMulCommClass G k (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [SMulCommClass W k (SymmetricAlgebra k (Module.Dual k 𝔥))]
    (r : ↥(FixedPoints.subalgebra k (SymmetricAlgebra k (Module.Dual k 𝔤)) G) →ₐ[k]
         ↥(FixedPoints.subalgebra k (SymmetricAlgebra k (Module.Dual k 𝔥)) W)) :
    Function.Bijective r := by
  sorry
```

### CriticLean

Verdict: **✘ Incorrect** (the raw reasoning is not shown here; it is in `runs/critic_<judge>.jsonl`, field `critic_raw`)

### Haiku back-translation

Equivalent: **✘** · issue: missing hypothesis

Lean back-translated to English:

```markdown
## Mathematical reading

**Setting.** Let $k$ be a field, and let $\mathfrak g$ and $\mathfrak h$ be $k$-vector spaces. Write $S(\mathfrak g^*)$ and $S(\mathfrak h^*)$ for the symmetric algebras of their dual spaces, which are commutative $k$-algebras.

**Actions.** Let $G$ and $W$ be groups with actions on $S(\mathfrak g^*)$ and $S(\mathfrak h^*)$ by ring automorphisms (`MulSemiringAction`). The `SMulCommClass` hypotheses say these actions commute with multiplication by scalars in $k$, so each group element acts as a $k$-algebra automorphism.

**Invariant subalgebras.** Let
$$A = S(\mathfrak g^*)^G = \{f \in S(\mathfrak g^*) : g\cdot f = f \text{ for all } g \in G\},$$
$$B = S(\mathfrak h^*)^W = \{f \in S(\mathfrak h^*) : w\cdot f = f \text{ for all } w \in W\}.$$
These are $k$-subalgebras (`FixedPoints.subalgebra`).

**Conclusion.** Let $r : A \to B$ be any $k$-algebra homomorphism. Then $r$ is bijective, i.e. it is both injective and surjective.

**In one sentence:** For a field $k$, $k$-vector spaces $\mathfrak g, \mathfrak h$, and groups $G, W$ acting $k$-linearly by ring automorphisms on $S(\mathfrak g^*)$ and $S(\mathfrak h^*)$, every $k$-algebra homomorphism $S(\mathfrak g^*)^G \to S(\mathfrak h^*)^W$ is bijective.

## A caveat on the statement

The name "chevalleyRestriction" suggests that $r$ should be a restriction map, but the declaration includes no hypothesis linking $r$ to the actions, to $\mathfrak h \subseteq \mathfrak g$, or to any restriction. As written, $r$ is an arbitrary $k$-algebra homomorphism, and the claim is false. For example, take $G = W = \{1\}$, $\mathfrak g = k^2$, and $\mathfrak h = k$. Then $A = k[x,y]$ and $B = k[t]$, and the homomorphism $x \mapsto t$, $y \mapsto 0$ is surjective but not injective, since $y \mapsto 0$ makes $y$ a nonzero element of the kernel.

So the theorem cannot be proved without extra hypotheses (such as $r$ being the restriction map, or a suitable condition relating $\mathfrak g$, $\mathfrak h$, $G$ and $W$). I have translated the statement exactly as written, without adding or removing hypotheses.
```

Comparison with the MathAtlas text:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A asserts that a specific map, the Chevalley restriction map $r$, is an isomorphism. Statement B quantifies over all $k$-algebra homomorphisms $S(\mathfrak g^*)^G \to S(\mathfrak h^*)^W$ and has no hypothesis tying $r$ to restriction. The caveat's counterexample shows B is false, so the two statements differ in their hypotheses and their conclusions.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 5 |

<details>
<summary>attempt 1</summary>

```lean
theorem chevalleyRestriction_isIsomorphism
    {k : Type*} [Field k]
    {𝔤 𝔥 : Type*} [AddCommGroup 𝔤] [Module k 𝔤]
    [AddCommGroup 𝔥] [Module k 𝔥]
    {G W : Type*} [Group G] [Group W]
    [MulSemiringAction G (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [MulSemiringAction W (SymmetricAlgebra k (Module.Dual k 𝔥))]
    [SMulCommClass G k (SymmetricAlgebra k (Module.Dual k 𝔤))]
    [SMulCommClass W k (SymmetricAlgebra k (Module.Dual k 𝔥))]
    (r : ↥(FixedPoints.subalgebra k (SymmetricAlgebra k (Module.Dual k 𝔤)) G) →ₐ[k]
         ↥(FixedPoints.subalgebra k (SymmetricAlgebra k (Module.Dual k 𝔥)) W)) :
    Function.Bijective r := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 1, col 8:
declaration uses `sorry`
```

- leansearch `subalgebra of invariants under group action fixed points` → `FixedPoints.subalgebra`, `instIsInvariantSubtypeMemSubalgebraSubalgebraSubgroupQuotient`, `Algebra.isInvariant_iff`, `Representation.invariants`, `FixedPoints.instIsInvariantSubfieldSubfield`, `Representation.invariants_eq_inter`, `Rep.toInvariants`, `FixedPoints.subgroup`

- loogle `MulAction.fixedPoints` → `MulAction.fixedPoints`, `MulAction.fixed_eq_iInter_fixedBy`, `MulAction.mem_fixedPoints`, `MulAction.mem_fixedPoints'`, `ConjAct.fixedPoints_eq_center`, `instMulActionElemFixedPointsSubtypeMemSubgroupOfNormal`, `smul_mem_fixedPoints_of_normal`, `coe_smul_fixedPoints_of_normal`

- loogle `AlgEquiv.ofBijective` → `AlgEquiv.toAlgHom_ofBijective`, `AlgEquiv.ofBijective`, `AlgEquiv.coe_ofBijective`, `AlgEquiv.ofBijective_apply`, `AlgEquiv.ofBijective_apply_symm_apply`, `AlgEquiv.ofBijective_symm_apply_apply`, `AlgEquiv.toLinearMap_ofBijective`, `Algebra.IsAlgebraic.algEquivEquivAlgHom_symm_apply` (dropped 1)

- loogle `FixedPoints.subalgebra` → `FixedPoints.subalgebra`, `instSMulCommClassSubtypeMemSubalgebraSubalgebra`, `instMulSemiringActionQuotientSubgroupSubtypeMemSubalgebraSubalgebra`, `instIsInvariantSubtypeMemSubalgebraSubalgebraSubgroupQuotient`, `instSMulCommClassQuotientSubgroupSubtypeMemSubalgebraSubalgebra`, `IsGaloisGroup.instSubtypeMemSubgroupSubalgebraSubalgebra`, `Ideal.Quotient.stabilizerHomSurjectiveAuxFunctor_aux` (dropped 2)

- loogle `SymmetricAlgebra` → `SymmetricAlgebra`, `SymmetricAlgebra.instCommSemiring`, `SymmetricAlgebra.instNontrivial`, `SymmetricAlgebra.instCommRing`, `SymmetricAlgebra.isSymmetricAlgebra_ι`, `SymmetricAlgebra.algebraMapInv`, `SymmetricAlgebra.lift`, `SymmetricAlgebra.algHom`

</details>

## deepseek S3b

*S2b + dependency bundle*

| field | value |
|---|---|
| status / stop reason | success / success |
| verdict (compiles CriticLean Haiku) | ✔ ? ✘ |
| Correct | ✘ |
| turns | 1 |
| searches (dropped) | 8 (19) |
| tokens in / out | 32059 / 11480 |
| LLM seconds | 70.4 |
| trivial tactic | — |
| vacuous tactic | — |

### Final Lean code

```lean
theorem chevalleyRestriction_isomorphism
    (k : Type*) [Field k]
    (n m : ℕ)
    (G W : Type*) [Group G] [Group W]
    [MulSemiringAction G (MvPolynomial (Fin n) k)]
    [MulSemiringAction W (MvPolynomial (Fin m) k)]
    (r : MvPolynomial (Fin n) k →ₐ[k] MvPolynomial (Fin m) k)
    (hr : ∀ x, (∀ g : G, g • x = x) → ∀ w : W, w • r x = r x) :
    Function.Bijective
      (fun x : {x : MvPolynomial (Fin n) k // ∀ g : G, g • x = x} =>
        (⟨r x.1, hr x.1 x.2⟩ : {y : MvPolynomial (Fin m) k // ∀ w : W, w • y = y})) := by
  sorry
```

### CriticLean

Verdict: **? (could not be parsed)** (the raw reasoning is not shown here; it is in `runs/critic_<judge>.jsonl`, field `critic_raw`)

### Haiku back-translation

Equivalent: **✘** · issue: missing hypothesis

Lean back-translated to English:

```markdown
## Mathematical statement

Let $k$ be a field, and let $n, m \in \mathbb{N}$. Let $A = k[x_1,\dots,x_n]$ and $B = k[y_1,\dots,y_m]$ be the polynomial rings over $k$ in $n$ and $m$ variables, respectively. Let $G$ and $W$ be groups, where:

- $G$ acts on $A$ by a multiplicative semiring action (each $g \in G$ acts as a ring endomorphism of $A$, compatibly with the group structure). Write $g \cdot a$ for this action.
- $W$ acts on $B$ by a multiplicative semiring action, written $w \cdot b$.

Let $r : A \to B$ be a $k$-algebra homomorphism satisfying the hypothesis

$$\forall x \in A,\quad \bigl(\forall g \in G,\ g \cdot x = x\bigr) \implies \bigl(\forall w \in W,\ w \cdot r(x) = r(x)\bigr).$$

In other words, $r$ maps the $G$-invariant subring $A^G = \{x \in A : g \cdot x = x \text{ for all } g \in G\}$ into the $W$-invariant subring $B^W = \{y \in B : w \cdot y = y \text{ for all } w \in W\}$.

**Conclusion:** The restriction of $r$,

$$r|_{A^G} : A^G \longrightarrow B^W, \qquad x \mapsto r(x),$$

is a bijection.

## Remarks on the translation

- The map in the Lean statement is exactly $r|_{A^G}$, with its codomain given as the subtype $B^W$. The hypothesis `hr` is what guarantees that $r(x)$ lies in $B^W$ for $x \in A^G$, so the map is well defined.
- No assumption is made that $G$ or $W$ act faithfully, that the actions are $k$-linear, or that $r$ is surjective. The only hypotheses are the ones listed above.
```

Comparison with the MathAtlas text:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement B is false as stated, so it cannot be equivalent to Statement A. Take $G$ and $W$ trivial, $n=m=1$, and $r(x)=x^2$. Then $A^G=A$ and $B^W=B$, the hypothesis holds, but $r$ is not surjective, so $r|_{A^G}$ is not a bijection.

Statement A is a specific isomorphism (the Harish-Chandra restriction map for a Weyl group acting on $\mathfrak{h}^*$, with $\mathfrak{g}^*$ and $\mathfrak{h}^*$ coming from a Lie algebra setup). That setting supplies hypotheses that B omits, such as $r$ being the specific restriction map and $W$ being the appropriate reflection group. The missing-hypothesis label is the closest fit, though the mismatch is partly that B's conclusion is a general claim that fails.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
theorem chevalleyRestriction_isomorphism
    (k : Type*) [Field k]
    (n m : ℕ)
    (G W : Type*) [Group G] [Group W]
    [MulSemiringAction G (MvPolynomial (Fin n) k)]
    [MulSemiringAction W (MvPolynomial (Fin m) k)]
    (r : MvPolynomial (Fin n) k →ₐ[k] MvPolynomial (Fin m) k)
    (hr : ∀ x, (∀ g : G, g • x = x) → ∀ w : W, w • r x = r x) :
    Function.Bijective
      (fun x : {x : MvPolynomial (Fin n) k // ∀ g : G, g • x = x} =>
        (⟨r x.1, hr x.1 x.2⟩ : {y : MvPolynomial (Fin m) k // ∀ w : W, w • y = y})) := by
  sorry
```

Compiler feedback sent back to the model:

```
warning at line 1, col 8:
declaration uses `sorry`
```

- loogle `"Chevalley"` → `ChevalleyThm.MvPolynomialC.degBound`, `ChevalleyThm.MvPolynomialC.numBound`, `ChevalleyThm.degBound`, `ChevalleyThm.numBound`, `ChevalleyThm.MvPolynomialC.numBound_zero`, `ChevalleyThm.MvPolynomialC.degBound_pos`, `ChevalleyThm.MvPolynomialC.degBound_zero`, `ChevalleyThm.MvPolynomialC.degBound_le_degBound` (dropped 1)

- leansearch `Chevalley restriction theorem invariant ring polynomial` → `ChevalleyThm.chevalley_polynomialC`, `ChevalleyThm.chevalley_mvPolynomialC`, `chevalley_mvPolynomial_mvPolynomial`, `Polynomial.restriction_zero`, `Polynomial.map_restriction`, `Polynomial.support_restriction`, `Algebra.IsInvariant.charpoly_mem_lifts`, `Polynomial.restriction_one`

- loogle `"RootSystem"` → `RootPairing.IsRootSystem`, `RootPairing.instIsRootSystemFlip`, `RootPairing.IsRootSystem.span_coroot_eq_top`, `RootPairing.IsRootSystem.span_root_eq_top`, `RootPairing.IsRootSystem.mk`, `RootPairing.instIsRootSystemMap`, `RootPairing.instIsBalancedOfIsRootSystem`, `RootPairing.instIsRootSystemSubtypeMemSubmoduleSpanRangeCoeEmbeddingRootCorootRestrictScalars'`

- loogle `"Weyl"` → `RootPairing.weylGroup`, `RootPairing.reflection_mem_weylGroup`, `RootPairing.weylGroup.ofIdx`, `RootPairing.weylGroup_toSubmonoid`, `RootPairing.range_weylGroupToPerm`, `RootPairing.weylGroupRootRep`, `RootPairing.weylGroupToPerm`, `RootPairing.weylGroupCorootRep` (dropped 1)

- loogle `"invariants"` → `Lean.Parser.Tactic.invariantsKW`, `Lean.Meta.Grind.Solvers.checkInvariants`, `Lean.Meta.Grind.checkInvariants`, `Lean.Meta.Grind.Goal.checkInvariants` (dropped 12)

- loogle `Algebra.IsInvariant` → `Algebra.IsInvariant`, `Algebra.IsInvariant.isInvariant`, `Algebra.IsInvariant.mk`, `Algebra.isInvariant_iff`, `Algebra.IsInvariant.isIntegral`, `Algebra.IsInvariant.charpoly_mem_lifts`, `Algebra.IsInvariant.orbit_eq_primesOver`, `Algebra.IsInvariant.exists_smul_of_under_eq` (dropped 5)

- loogle `FixedPoints` → (no hits) · error: unknown identifier 'FixedPoints'

- loogle `fixedSubalgebra` → (no hits) · error: unknown identifier 'fixedSubalgebra'

</details>

## goedel S1

*compile-repair loop, N = 8*

| field | value |
|---|---|
| status / stop reason | failed / repetition |
| verdict (compiles CriticLean Haiku) | ✘ · · |
| Correct | ✘ |
| turns | 6 |
| searches (dropped) | 0 (0) |
| tokens in / out | 3396 / 5680 |
| LLM seconds | 334.8 |

### Final Lean code

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc (G : Type*) [Group G] (g : Type*) [AddCommGroup g] [Module ℝ g] 
  [FiniteDimensional ℝ g] (h : Type*) [AddCommGroup h] [Module ℝ h] [FiniteDimensional ℝ h]
  (W : Type*) [Group W] 
  (hW : W ≃* (G ⧸ Subgroup.normalClosure (Set.range (fun x : G => x * x)))) 
  (h_sub : h →ₗ[ℝ] g) (h_inj : Function.Injective h) :
  let g_star := g →ₗ[ℝ] ℝ
  let h_star := h →ₗ[ℝ] ℝ
  let S_g := {f : g_star → ℝ | ∀ g : G, ∀ x : g_star, f (g • x) = f x}
  let S_h := {f : h_star → ℝ | ∀ w : W, ∀ x : h_star, f (w • x) = f x}
  ∃ (r : S_g ≃ S_h), True := by sorry
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Unknown constant `ContinuousLinearMap.DualSpace` ×2; failed to synthesize instance of type class ×2; Function expected at; Application type mismatch: The argument | 0 |
| 2 | ✘ | ✘ | ✘ | Unknown constant `ContinuousLinearMap.DualSpace` ×2; failed to synthesize instance of type class ×3; Application type mismatch: The argument | 0 |
| 3 | ✘ | ✘ | ✘ | Unknown constant `ContinuousLinearMap.DualSpace` ×2; failed to synthesize instance of type class ×3; Application type mismatch: The argument | 0 |
| 4 | ✘ | ✘ | ✘ | Unknown constant `ContinuousLinearMap.DualSpace` ×2; failed to synthesize instance of type class ×2; Application type mismatch: The argument | 0 |
| 5 | ✘ | ✘ | ✘ | failed to synthesize instance of type class ×2; Application type mismatch: The argument | 0 |
| 6 | ✘ | ✘ | ✘ | failed to synthesize instance of type class ×2; Application type mismatch: The argument | 0 |

<details>
<summary>attempt 1</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc (G : Type*) [Group G] (g : Type*) [AddCommGroup g] [Module ℝ g] 
  [FiniteDimensional ℝ g] (h : Type*) [AddCommGroup h] [Module ℝ h] [FiniteDimensional ℝ h]
  (W : Type*) [Group W] (hW : W ≃* (G ⧸ Subgroup.normalClosure (Set.range (fun x : G => x * x)))) 
  (h_sub : h →ₗ[ℝ] g) (h_inj : Function.Injective h) :
  let g_star := ContinuousLinearMap.DualSpace ℝ g
  let h_star := ContinuousLinearMap.DualSpace ℝ h
  let S_g := {f : g_star → ℝ | ∀ g : G, ∀ x : g_star, f (g • x) = f x}
  let S_h := {f : h_star → ℝ | ∀ w : W, ∀ x : h_star, f (w • x) = f x}
  ∃ (r : S_g ≃ S_h), IsGroupHom r := by sorry
```

Compiler feedback sent back to the model:

```
error at line 9, col 16:
Unknown constant `ContinuousLinearMap.DualSpace`

error at line 10, col 16:
Unknown constant `ContinuousLinearMap.DualSpace`

error at line 11, col 57:
failed to synthesize instance of type class
  HSMul G g_star ?m.51

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 12, col 57:
failed to synthesize instance of type class
  HSMul W h_star ?m.58

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 13, col 21:
Function expected at
  IsGroupHom
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  r

Hint: The identifier `IsGroupHom` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 8, col 50:
Application type mismatch: The argument
  h
has type
  Type u_3
but is expected to have type
  ?m.33 → ?m.34
in the application
  Function.Injective h
```

</details>

<details>
<summary>attempt 2</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc (G : Type*) [Group G] (g : Type*) [AddCommGroup g] [Module ℝ g] 
  [FiniteDimensional ℝ g] (h : Type*) [AddCommGroup h] [Module ℝ h] [FiniteDimensional ℝ h]
  (W : Type*) [Group W] (hW : W ≃* (G ⧸ Subgroup.normalClosure (Set.range (fun x : G => x * x)))) 
  (h_sub : h →ₗ[ℝ] g) (h_inj : Function.Injective h) :
  let g_star := ContinuousLinearMap.DualSpace ℝ g
  let h_star := ContinuousLinearMap.DualSpace ℝ h
  let S_g := {f : g_star → ℝ | ∀ g : G, ∀ x : g_star, f (g • x) = f x}
  let S_h := {f : h_star → ℝ | ∀ w : W, ∀ x : h_star, f (w • x) = f x}
  ∃ (r : S_g ≃ S_h), ∃ (hr : S_g →* S_h), r = hr := by sorry
```

Compiler feedback sent back to the model:

```
error at line 9, col 16:
Unknown constant `ContinuousLinearMap.DualSpace`

error at line 10, col 16:
Unknown constant `ContinuousLinearMap.DualSpace`

error at line 11, col 57:
failed to synthesize instance of type class
  HSMul G g_star ?m.50

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 12, col 57:
failed to synthesize instance of type class
  HSMul W h_star ?m.57

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 13, col 29:
failed to synthesize instance of type class
  MulOne ↑S_g

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 8, col 50:
Application type mismatch: The argument
  h
has type
  Type u_3
but is expected to have type
  ?m.32 → ?m.33
in the application
  Function.Injective h
```

</details>

<details>
<summary>attempt 3</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc (G : Type*) [Group G] (g : Type*) [AddCommGroup g] [Module ℝ g] 
  [FiniteDimensional ℝ g] (h : Type*) [AddCommGroup h] [Module ℝ h] [FiniteDimensional ℝ h]
  (W : Type*) [Group W] 
  (hW : W ≃* (G ⧸ Subgroup.normalClosure (Set.range (fun x : G => x * x)))) 
  (h_sub : h →ₗ[ℝ] g) (h_inj : Function.Injective h) :
  let g_star := ContinuousLinearMap.DualSpace ℝ g
  let h_star := ContinuousLinearMap.DualSpace ℝ h
  let S_g := {f : g_star → ℝ | ∀ g : G, ∀ x : g_star, f (g • x) = f x}
  let S_h := {f : h_star → ℝ | ∀ w : W, ∀ x : h_star, f (w • x) = f x}
  ∃ (r : S_g ≃ S_h), ∃ (hr : S_g →* S_h), r = hr := by sorry
```

Compiler feedback sent back to the model:

```
error at line 10, col 16:
Unknown constant `ContinuousLinearMap.DualSpace`

error at line 11, col 16:
Unknown constant `ContinuousLinearMap.DualSpace`

error at line 12, col 57:
failed to synthesize instance of type class
  HSMul G g_star ?m.50

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 13, col 57:
failed to synthesize instance of type class
  HSMul W h_star ?m.57

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 14, col 29:
failed to synthesize instance of type class
  MulOne ↑S_g

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 9, col 50:
Application type mismatch: The argument
  h
has type
  Type u_3
but is expected to have type
  ?m.32 → ?m.33
in the application
  Function.Injective h
```

</details>

<details>
<summary>attempt 4</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc (G : Type*) [Group G] (g : Type*) [AddCommGroup g] [Module ℝ g] 
  [FiniteDimensional ℝ g] (h : Type*) [AddCommGroup h] [Module ℝ h] [FiniteDimensional ℝ h]
  (W : Type*) [Group W] 
  (hW : W ≃* (G ⧸ Subgroup.normalClosure (Set.range (fun x : G => x * x)))) 
  (h_sub : h →ₗ[ℝ] g) (h_inj : Function.Injective h) :
  let g_star := ContinuousLinearMap.DualSpace ℝ g
  let h_star := ContinuousLinearMap.DualSpace ℝ h
  let S_g := {f : g_star → ℝ | ∀ g : G, ∀ x : g_star, f (g • x) = f x}
  let S_h := {f : h_star → ℝ | ∀ w : W, ∀ x : h_star, f (w • x) = f x}
  ∃ (r : S_g ≃ S_h), True := by sorry
```

Compiler feedback sent back to the model:

```
error at line 10, col 16:
Unknown constant `ContinuousLinearMap.DualSpace`

error at line 11, col 16:
Unknown constant `ContinuousLinearMap.DualSpace`

error at line 12, col 57:
failed to synthesize instance of type class
  HSMul G g_star ?m.50

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 13, col 57:
failed to synthesize instance of type class
  HSMul W h_star ?m.57

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 9, col 50:
Application type mismatch: The argument
  h
has type
  Type u_3
but is expected to have type
  ?m.32 → ?m.33
in the application
  Function.Injective h
```

</details>

<details>
<summary>attempt 5</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc (G : Type*) [Group G] (g : Type*) [AddCommGroup g] [Module ℝ g] 
  [FiniteDimensional ℝ g] (h : Type*) [AddCommGroup h] [Module ℝ h] [FiniteDimensional ℝ h]
  (W : Type*) [Group W] 
  (hW : W ≃* (G ⧸ Subgroup.normalClosure (Set.range (fun x : G => x * x)))) 
  (h_sub : h →ₗ[ℝ] g) (h_inj : Function.Injective h) :
  let g_star := g →ₗ[ℝ] ℝ
  let h_star := h →ₗ[ℝ] ℝ
  let S_g := {f : g_star → ℝ | ∀ g : G, ∀ x : g_star, f (g • x) = f x}
  let S_h := {f : h_star → ℝ | ∀ w : W, ∀ x : h_star, f (w • x) = f x}
  ∃ (r : S_g ≃ S_h), True := by sorry
```

Compiler feedback sent back to the model:

```
error at line 12, col 57:
failed to synthesize instance of type class
  HSMul G g_star ?m.60

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 13, col 57:
failed to synthesize instance of type class
  HSMul W h_star ?m.67

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 9, col 50:
Application type mismatch: The argument
  h
has type
  Type u_3
but is expected to have type
  ?m.32 → ?m.33
in the application
  Function.Injective h
```

</details>

<details>
<summary>attempt 6</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc (G : Type*) [Group G] (g : Type*) [AddCommGroup g] [Module ℝ g] 
  [FiniteDimensional ℝ g] (h : Type*) [AddCommGroup h] [Module ℝ h] [FiniteDimensional ℝ h]
  (W : Type*) [Group W] 
  (hW : W ≃* (G ⧸ Subgroup.normalClosure (Set.range (fun x : G => x * x)))) 
  (h_sub : h →ₗ[ℝ] g) (h_inj : Function.Injective h) :
  let g_star := g →ₗ[ℝ] ℝ
  let h_star := h →ₗ[ℝ] ℝ
  let S_g := {f : g_star → ℝ | ∀ g : G, ∀ x : g_star, f (g • x) = f x}
  let S_h := {f : h_star → ℝ | ∀ w : W, ∀ x : h_star, f (w • x) = f x}
  ∃ (r : S_g ≃ S_h), True := by sorry
```

Compiler feedback sent back to the model:

```
error at line 12, col 57:
failed to synthesize instance of type class
  HSMul G g_star ?m.60

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 13, col 57:
failed to synthesize instance of type class
  HSMul W h_star ?m.67

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 9, col 50:
Application type mismatch: The argument
  h
has type
  Type u_3
but is expected to have type
  ?m.32 → ?m.33
in the application
  Function.Injective h
```

</details>

## goedel S2a

*S1 + LeanSearch top-8 premises in the prompt*

| field | value |
|---|---|
| status / stop reason | failed / repetition |
| verdict (compiles CriticLean Haiku) | ✘ · · |
| Correct | ✘ |
| turns | 5 |
| searches (dropped) | 0 (0) |
| tokens in / out | 9605 / 4310 |
| LLM seconds | 289.9 |

### Final Lean code

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k G H : Type*} [CommRing k] [Group G] [Group H] 
  (ρ : G →* H) (A : Type*) [AddCommGroup A] [Module k A] [Module G A] [Module H A] 
  [Module.End k A] :
  Nonempty (Module.Isomorphism k 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk ρ A))) 
      (Submodule.span k (Set.range (Module.End.mk ρ A)))) 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H A) A))) 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H A) A))))) := by sorry
```

<details>
<summary>passive LeanSearch premises (8)</summary>

- `Rep.coinvariantsTensorIndIso_hom`
- `Rep.coinvariantsTensorIndIso`
- `Rep.indResHomEquiv`
- `Rep.resCoindHomEquiv`
- `Rep.coinvariantsTensorIndNatIso`
- `Subrepresentation.subrepresentationSubmoduleOrderIso`
- `FDRep.dualTensorIsoLinHom`
- `Representation.mapSubmodule`

</details>

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | failed to synthesize instance of type class | 0 |
| 2 | ✘ | ✘ | ✘ | unexpected token ':='; expected ')', ',' or ':' | 0 |
| 3 | ✘ | ✘ | ✘ | failed to synthesize instance of type class | 0 |
| 4 | ✘ | ✘ | ✘ | failed to synthesize instance of type class | 0 |
| 5 | ✘ | ✘ | ✘ | failed to synthesize instance of type class | 0 |

<details>
<summary>attempt 1</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k G H : Type*} [CommRing k] [Group G] [Group H] 
  (ρ : G →* H) (A : Type*) [AddCommGroup A] [Module k A] [Module G A] [Module H A] 
  (hA : IsModuleHom ρ A) :
  Nonempty (Module.Isomorphism k 
    (Module.End k A ⨯ (Submodule.span k (Set.range (fun g : G => hA g))) ⊥) 
    (Module.End k A ⨯ (Submodule.span k (Set.range (fun h : H => hA h))) ⊥)) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 6, col 58:
failed to synthesize instance of type class
  Semiring G

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

</details>

<details>
<summary>attempt 2</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k G H : Type*} [CommRing k] [Group G] [Group H] 
  (ρ : G →* H) (V : Type*) [AddCommGroup V] [Module k V] [Module G V] [Module H V] 
  [Module.End k V] :
  Nonempty (Module.Isomorphism k 
    (TensorProduct k 
      (Module.End k V) 
      (Submodule.span k (Set.range (Module.End.mk ρ V)))) 
    (TensorProduct k 
      (Module.End k V) 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H V) V)))) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 14, col 82:
unexpected token ':='; expected ')', ',' or ':'
```

</details>

<details>
<summary>attempt 3</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k G H : Type*} [CommRing k] [Group G] [Group H] 
  (ρ : G →* H) (V : Type*) [AddCommGroup V] [Module k V] [Module G V] [Module H V] 
  [Module.End k V] :
  Nonempty (Module.Isomorphism k 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk ρ V))) 
      (Submodule.span k (Set.range (Module.End.mk ρ V)))) 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H V) V))) 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H V) V))))) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 6, col 58:
failed to synthesize instance of type class
  Semiring G

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

</details>

<details>
<summary>attempt 4</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k G H : Type*} [CommRing k] [Group G] [Group H] 
  (ρ : G →* H) (A : Type*) [AddCommGroup A] [Module k A] [Module G A] [Module H A] 
  [Module.End k A] :
  Nonempty (Module.Isomorphism k 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk ρ A))) 
      (Submodule.span k (Set.range (Module.End.mk ρ A)))) 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H A) A))) 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H A) A))))) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 6, col 58:
failed to synthesize instance of type class
  Semiring G

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

</details>

<details>
<summary>attempt 5</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k G H : Type*} [CommRing k] [Group G] [Group H] 
  (ρ : G →* H) (A : Type*) [AddCommGroup A] [Module k A] [Module G A] [Module H A] 
  [Module.End k A] :
  Nonempty (Module.Isomorphism k 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk ρ A))) 
      (Submodule.span k (Set.range (Module.End.mk ρ A)))) 
    (TensorProduct k 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H A) A))) 
      (Submodule.span k (Set.range (Module.End.mk (ρ.comp Module.End.mk H A) A))))) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 6, col 58:
failed to synthesize instance of type class
  Semiring G

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

</details>

## goedel S3a

*S2a + dependency bundle*

| field | value |
|---|---|
| status / stop reason | failed / repetition |
| verdict (compiles CriticLean Haiku) | ✘ · · |
| Correct | ✘ |
| turns | 2 |
| searches (dropped) | 0 (0) |
| tokens in / out | 3658 / 1587 |
| LLM seconds | 92.4 |

### Final Lean code

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k : Type*} [Field k] {G W : Type*} [Group G] [Group W] 
  {g h : Type*} [AddCommGroup g] [Module k g] [AddCommGroup h] [Module k h]
  [DerivRing k g] [DerivRing k h]
  (ρ : G →* h) (A : g →ₗ[k] g) (B : h →ₗ[k] h) :
  -- The map r: S(g*)^G → S(h*)^W is an isomorphism
  sorry := by sorry
```

<details>
<summary>passive LeanSearch premises (8)</summary>

- `Rep.coinvariantsTensorIndIso_hom`
- `Rep.coinvariantsTensorIndIso`
- `Rep.indResHomEquiv`
- `Rep.resCoindHomEquiv`
- `Rep.coinvariantsTensorIndNatIso`
- `Subrepresentation.subrepresentationSubmoduleOrderIso`
- `FDRep.dualTensorIsoLinHom`
- `Representation.mapSubmodule`

</details>

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 2 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |

<details>
<summary>attempt 1</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k : Type*} [Field k] {G W : Type*} [Group G] [Group W] 
  {g h : Type*} [AddCommGroup g] [Module k g] [AddCommGroup h] [Module k h]
  [DerivRing k g] [DerivRing k h]
  (ρ : G →* h) (A : g →ₗ[k] g) (B : h →ₗ[k] h) :
  -- The map r: S(g*)^G → S(h*)^W is an isomorphism
  sorry := by sorry
```

Compiler feedback sent back to the model:

```
error at line 7, col 3:
invalid binder annotation, type is not a class instance
  ?m.6

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 2</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_f2fad3bc {k : Type*} [Field k] {G W : Type*} [Group G] [Group W] 
  {g h : Type*} [AddCommGroup g] [Module k g] [AddCommGroup h] [Module k h]
  [DerivRing k g] [DerivRing k h]
  (ρ : G →* h) (A : g →ₗ[k] g) (B : h →ₗ[k] h) :
  -- The map r: S(g*)^G → S(h*)^W is an isomorphism
  sorry := by sorry
```

Compiler feedback sent back to the model:

```
error at line 7, col 3:
invalid binder annotation, type is not a class instance
  ?m.6

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>
