# 026 · (no identifier) · definition

[← index](../README.md)

| field | value |
|---|---|
| uuid | `ccbcb07c-3ff5-44b0-bd7f-2c2f1680b23f` |
| MathAtlas source file | `The Rising Sea - Foundations of Algebraic Geometry - Vakil` |
| type | definition |
| dependency depth (stratum) | 1 (1-2) |
| MA-Hard | yes |
| CriticLean judge | 8b_bf16 |

## MathAtlas text

```latex
In order to pose Exercise 22.4.J, we introduce a useful concept. If \(f\) is a function on a locally Noetherian scheme \(X\), its **multiplicity at a regular point**\(p\) is the largest \(m\) such that \(f\) lies in the \(m\)th power of the maximal ideal in the local ring \(\mathcal{O}_{X,p}\). For example, if \(f\neq 0\), \(V(f)\) is singular at \(p\) if and only if \(m>1\). (Do you see why?)
```

## Dependencies (`entity_links`)

S3a/S3b put these texts in the prompt, each cut to 1500 characters; they are shown here in full.

<details>
<summary>Example 7.4.1. (example) · <code>33bed828-e170-4ebf-be82-aee40ec67663</code></summary>

```latex
Let's see Exercise 7.4.A in action. We will scheme-theoretically interpret the map of complex projective manifolds \(\mathbb{CP}^{1}\) to \(\mathbb{CP}^{2}\) given by

Notice first that this is well-defined: \([\lambda s,\lambda t]\) is sent to the same point of \(\mathbb{CP}^{2}\) as \([s,t]\). The reason for it to be well-defined is that the three polynomials \(s^{20}\), \(s^{9}t^{11}\), and \(t^{20}\) are all homogeneous of degree \(20\).

Algebraically, this corresponds to a map of graded rings in the opposite direction

\[\mathbb{C}[x,y,z]\curvearrowright\mathbb{C}[s,t]\]

given by \(x\mapsto s^{20}\), \(y\mapsto s^{7}t^{11}\), \(z\mapsto t^{20}\). You should interpret this in light of your solution to Exercise 7.4.A, and compare this to the affine example of SS3.2.11.
```

</details>

## Verdicts

| run | status | compiles | at attempt 1 | CriticLean | Haiku | Haiku issue | **Correct** | turns | trivial tactic |
|---|---|---|---|---|---|---|---|---|---|
| [deepseek/S1](#deepseek-s1) | success | ✔ | ✘ | ✘ | ✘ | missing hypothesis | **✘** | 3 |  |
| [deepseek/S2a](#deepseek-s2a) | success | ✔ | ✔ | ✘ | ✘ | missing hypothesis | **✘** | 1 |  |
| [deepseek/S2b](#deepseek-s2b) | success | ✔ | ✔ | ✘ | ✘ | missing hypothesis | **✘** | 1 |  |
| [deepseek/S3b](#deepseek-s3b) | success | ✔ | ✔ | ✔ | ✘ | weaker conclusion | **✘** | 1 |  |
| [goedel/S1](#goedel-s1) | failed | ✘ | ✘ | · | · |  | **✘** | 5 |  |
| [goedel/S2a](#goedel-s2a) | failed | ✘ | ✘ | · | · |  | **✘** | 2 |  |
| [goedel/S3a](#goedel-s3a) | failed | ✘ | ✘ | · | · |  | **✘** | 8 |  |

Lean outputs side by side (final `code` of each run):

<details>
<summary>deepseek/S1 · ✔ ✘ ✘</summary>

```lean
noncomputable section

open AlgebraicGeometry
open Opposite

namespace AlgebraicGeometry

/-- `IsMultiplicityAt I f m` means that `m` is the largest natural number
such that `f` lies in the `m`-th power of the ideal `I`. -/
def IsMultiplicityAt {R : Type*} [CommRing R] (I : Ideal R) (f : R) (m : ℕ) : Prop :=
  IsGreatest {n : ℕ | f ∈ I ^ n} m

/-- The multiplicity of a global section `f` of a scheme `X` at a point `p`:
the largest `m` such that the germ of `f` at `p` lies in the `m`-th power of
the maximal ideal of the local ring `𝒪_{X,p}`.  If no largest such `m` exists
(for example, for the zero germ), this definition returns `0`. -/
noncomputable def multiplicityAt (X : Scheme) (p : X)
    (f : X.presheaf.obj (Opposite.op (⊤ : TopologicalSpace.Opens X))) : ℕ := by
  classical
  exact
    if h : ∃ m : ℕ, IsGreatest {n : ℕ |
        ((X.presheaf.germ (⊤ : TopologicalSpace.Opens X) p trivial) f :
          X.presheaf.stalk p) ∈
          (IsLocalRing.maximalIdeal (X.presheaf.stalk p)) ^ n} m
    then Classical.choose h
    else 0

/-- The predicate saying that `m` is the multiplicity of a global section `f`
at a point `p` of a scheme `X`. -/
def IsMultiplicityAtPoint (X : Scheme) (p : X)
    (f : X.presheaf.obj (Opposite.op (⊤ : TopologicalSpace.Opens X))) (m : ℕ) : Prop :=
  IsMultiplicityAt (IsLocalRing.maximalIdeal (X.presheaf.stalk p))
    (((X.presheaf.germ (⊤ : TopologicalSpace.Opens X) p trivial) f :
      X.presheaf.stalk p)) m

end AlgebraicGeometry
```

</details>

<details>
<summary>deepseek/S2a · ✔ ✘ ✘</summary>

```lean
open AlgebraicGeometry

/-- The multiplicity of a germ `f` at a point `p` of a scheme `X` is the largest natural number `m`
such that `f` lies in the `m`-th power of the maximal ideal of the local ring `O_{X,p}`.
If no such largest `m` exists (e.g., if `f = 0`), the multiplicity is `∞`. -/
noncomputable def multiplicityAt (X : Scheme) (p : X) (f : (X.presheaf.stalk p : Type*)) : ℕ∞ :=
  ⨆ (n : ℕ) (_ : f ∈ (IsLocalRing.maximalIdeal (X.presheaf.stalk p))^n), (n : ℕ∞)
```

</details>

<details>
<summary>deepseek/S2b · ✔ ✘ ✘</summary>

```lean
namespace AlgebraicGeometry

open Opposite

/-- The multiplicity of an element of a local ring: the supremum of all `n` such that
the element lies in the `n`-th power of the maximal ideal.  The value is `⊤` when the
element lies in every power (e.g. for `0`). -/
noncomputable def localRingMultiplicity {R : Type*} [CommRing R] [IsLocalRing R]
    (f : R) : ℕ∞ :=
  sSup ((fun n : ℕ => (n : ℕ∞)) ''
    {n : ℕ | f ∈ (IsLocalRing.maximalIdeal R) ^ n})

/-- The multiplicity of a section `f` on an open `U` at a point `p ∈ U`, computed in
the local ring `𝒪_{X,p}`. -/
noncomputable def schemeMultiplicityAt
    {X : Scheme} [IsLocallyNoetherian X]
    {U : X.Opens} (f : X.presheaf.obj (op U)) (p : X) (hp : p ∈ U) : ℕ∞ :=
  localRingMultiplicity (X.presheaf.germ U p hp f)

/-- The multiplicity at a point of a global function on a locally Noetherian scheme. -/
noncomputable def schemeMultiplicity
    {X : Scheme} [IsLocallyNoetherian X]
    (f : X.presheaf.obj (op (⊤ : X.Opens))) (p : X) : ℕ∞ :=
  schemeMultiplicityAt f p (by simp)

end AlgebraicGeometry
```

</details>

<details>
<summary>deepseek/S3b · ✔ ✔ ✘</summary>

```lean
namespace AlgebraicGeometry

/-- The multiplicity of an element of a local ring with respect to its maximal ideal,
as an extended natural number.  If the element lies in every power of the maximal ideal,
the value is `⊤`. -/
noncomputable def localRingElementMultiplicity
    (R : Type*) [CommRing R] [IsLocalRing R] (f : R) : ℕ∞ := by
  classical
  exact if h : ∃ m : ℕ, f ∉ (IsLocalRing.maximalIdeal R) ^ (m + 1) then
    (Nat.find h : ℕ∞)
  else
    ⊤

/-- The assertion that `m` is the multiplicity of `f` in a local ring, i.e. that
`f` lies in the `m`-th power of the maximal ideal but not in the `(m+1)`-st power. -/
def IsLocalRingElementMultiplicity
    (R : Type*) [CommRing R] [IsLocalRing R] (f : R) (m : ℕ) : Prop :=
  f ∈ (IsLocalRing.maximalIdeal R) ^ m ∧
    f ∉ (IsLocalRing.maximalIdeal R) ^ (m + 1)

/-- The multiplicity of a germ of a function at a point of a scheme. -/
noncomputable def schemeGermMultiplicityAt
    (X : Scheme) (p : X) (f : ↑(X.presheaf.stalk p)) : ℕ∞ :=
  localRingElementMultiplicity ↑(X.presheaf.stalk p) f

/-- The assertion that `m` is the multiplicity of a germ of a function at a point
of a scheme. -/
def IsSchemeGermMultiplicityAt
    (X : Scheme) (p : X) (f : ↑(X.presheaf.stalk p)) (m : ℕ) : Prop :=
  IsLocalRingElementMultiplicity ↑(X.presheaf.stalk p) f m

/-- The multiplicity at a point of a section of the structure sheaf on an open
neighbourhood of that point. -/
noncomputable def schemeSectionMultiplicityAt
    (X : Scheme) {U : X.Opens} (p : X) (hp : p ∈ U)
    (f : ↑(X.presheaf.obj (Opposite.op U))) : ℕ∞ :=
  schemeGermMultiplicityAt X p ((X.presheaf.germ U p hp) f)

/-- The multiplicity at a point of a global function on a scheme. -/
noncomputable def schemeFunctionMultiplicityAt
    (X : Scheme) (p : X)
    (f : ↑(X.presheaf.obj (Opposite.op (⊤ : X.Opens)))) : ℕ∞ :=
  schemeSectionMultiplicityAt X (U := (⊤ : X.Opens)) p (by simp) f

/-- A scheme is locally Noetherian when all its local rings are Noetherian. -/
def SchemeLocallyNoetherianAtStalks (X : Scheme) : Prop :=
  ∀ p : X, IsNoetherianRing ↑(X.presheaf.stalk p)

/-- A point of a scheme is regular when its local ring is a regular local ring. -/
def SchemeIsRegularPoint (X : Scheme) (p : X) : Prop :=
  IsRegularLocalRing ↑(X.presheaf.stalk p)

/-- The multiplicity of a global function at a regular point of a locally
Noetherian scheme. -/
noncomputable def schemeFunctionMultiplicityAtRegularPoint
    (X : Scheme) (_hX : SchemeLocallyNoetherianAtStalks X)
    (p : X) (_hp : SchemeIsRegularPoint X p)
    (f : ↑(X.presheaf.obj (Opposite.op (⊤ : X.Opens)))) : ℕ∞ :=
  schemeFunctionMultiplicityAt X p f

end AlgebraicGeometry
```

</details>

<details>
<summary>goedel/S1 · ✘ · ·</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_ccbcb07c (X : Type*) [LocalNoetherianRing X] (f : X → X) (p : X) 
  (hp : IsRegular p) : 
  ∃ m : ℕ, m > 0 ∧ 
  (f p : (LocalRing.X p) → (LocalRing.X p)) ∈ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ m ∧
  (∀ n : ℕ, n > m → (f p : (LocalRing.X p) → (LocalRing.X p)) ∉ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ n) := by sorry
```

</details>

<details>
<summary>goedel/S2a · ✘ · ·</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [LocalNoetherian X] (f : X →+* (localRing X)) (p : X) 
  (hp : IsRegular p) :
  ∃ m : ℕ, m = sSup {k : ℕ | f p ∈ (maximalIdeal (localRing X)) ^ k} := by sorry
```

</details>

<details>
<summary>goedel/S3a · ✘ · ·</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

-- Define multiplicity at a regular point
def multiplicityAtRegularPoint {X : Type*} [CommRing X] [IsNoetherianRing X] 
  (f : X → X) (p : X) : ℕ := sorry

-- Define the specific example map from ℂP¹ to ℂP²
def projectiveMap : ℂ × ℂ → ℂ × ℂ × ℂ := sorry

theorem e1_ccbcb07c :
  -- General definition of multiplicity at regular point
  (∀ (X : Type*) [CommRing X] [IsNoetherianRing X] (f : X → X) (p : X),
    IsLocalRing (X) p →
    ∃ m : ℕ, f p ∈ (maximalIdealAt p) ^ m ∧ 
             ∀ k > m, f p ∉ (maximalIdealAt p) ^ k) ∧
  -- Specific example: multiplicity of the image of the projective map
  (∃ m : ℕ, (projectiveMap (1, 0)) ∈ (maximalIdealAt (1, 0) (ℂ × ℂ × ℂ)) ^ m ∧ 
            ∀ k > m, (projectiveMap (1, 0)) ∉ (maximalIdealAt (1, 0) (ℂ × ℂ × ℂ)) ^ k) := by sorry
```

</details>

## deepseek S1

*compile-repair loop, N = 8*

| field | value |
|---|---|
| status / stop reason | success / success |
| verdict (compiles CriticLean Haiku) | ✔ ✘ ✘ |
| Correct | ✘ |
| turns | 3 |
| searches (dropped) | 0 (0) |
| tokens in / out | 2378 / 18122 |
| LLM seconds | 88.4 |

### Final Lean code

```lean
noncomputable section

open AlgebraicGeometry
open Opposite

namespace AlgebraicGeometry

/-- `IsMultiplicityAt I f m` means that `m` is the largest natural number
such that `f` lies in the `m`-th power of the ideal `I`. -/
def IsMultiplicityAt {R : Type*} [CommRing R] (I : Ideal R) (f : R) (m : ℕ) : Prop :=
  IsGreatest {n : ℕ | f ∈ I ^ n} m

/-- The multiplicity of a global section `f` of a scheme `X` at a point `p`:
the largest `m` such that the germ of `f` at `p` lies in the `m`-th power of
the maximal ideal of the local ring `𝒪_{X,p}`.  If no largest such `m` exists
(for example, for the zero germ), this definition returns `0`. -/
noncomputable def multiplicityAt (X : Scheme) (p : X)
    (f : X.presheaf.obj (Opposite.op (⊤ : TopologicalSpace.Opens X))) : ℕ := by
  classical
  exact
    if h : ∃ m : ℕ, IsGreatest {n : ℕ |
        ((X.presheaf.germ (⊤ : TopologicalSpace.Opens X) p trivial) f :
          X.presheaf.stalk p) ∈
          (IsLocalRing.maximalIdeal (X.presheaf.stalk p)) ^ n} m
    then Classical.choose h
    else 0

/-- The predicate saying that `m` is the multiplicity of a global section `f`
at a point `p` of a scheme `X`. -/
def IsMultiplicityAtPoint (X : Scheme) (p : X)
    (f : X.presheaf.obj (Opposite.op (⊤ : TopologicalSpace.Opens X))) (m : ℕ) : Prop :=
  IsMultiplicityAt (IsLocalRing.maximalIdeal (X.presheaf.stalk p))
    (((X.presheaf.germ (⊤ : TopologicalSpace.Opens X) p trivial) f :
      X.presheaf.stalk p)) m

end AlgebraicGeometry
```

### CriticLean

Verdict: **✘ Incorrect** (the raw reasoning is not shown here; it is in `runs/critic_<judge>.jsonl`, field `critic_raw`)

### Haiku back-translation

Equivalent: **✘** · issue: missing hypothesis

Lean back-translated to English:

```markdown
**Setting.** Throughout, $R$ is a commutative ring, $I \subseteq R$ an ideal, and $f \in R$. For a scheme $X$, $\mathcal{O}_X(X)$ is the ring of global sections, and for a point $p \in X$ the stalk $\mathcal{O}_{X,p}$ is a local ring with maximal ideal $\mathfrak{m}_p$. The germ map is $\mathcal{O}_X(X) \to \mathcal{O}_{X,p}$, $f \mapsto f_p$.

**1. `IsMultiplicityAt I f m`.** For a commutative ring $R$, an ideal $I \subseteq R$, an element $f \in R$, and $m \in \mathbb{N}$, this says that $m$ is the greatest element of the set
$$S = \{\, n \in \mathbb{N} : f \in I^n \,\}.$$
Equivalently, $f \in I^m$, and for every $n \in \mathbb{N}$ with $f \in I^n$ we have $n \le m$.

**2. `multiplicityAt X p f`.** For a scheme $X$, a point $p \in X$, and a global section $f \in \mathcal{O}_X(X)$, define $f_p \in \mathcal{O}_{X,p}$ to be the germ of $f$ at $p$. The function returns a natural number as follows:

- If there exists $m \in \mathbb{N}$ such that $m$ is the greatest element of $\{\, n \in \mathbb{N} : f_p \in \mathfrak{m}_p^{\,n} \,\}$, return such an $m$ (it is unique when it exists, since a greatest element is unique).
- Otherwise, return $0$.

So this is the multiplicity of $f$ at $p$ when that multiplicity is finite. The default value $0$ is used when no greatest such $n$ exists. This happens, for example, when $f_p = 0$, since then $f_p$ lies in every power of $\mathfrak{m}_p$. It also happens when $f_p \in \bigcap_n \mathfrak{m}_p^{\,n}$. Note that the set in question always contains $0$, since $\mathfrak{m}_p^0 = \mathcal{O}_{X,p}$, and it is downward closed, since $\mathfrak{m}_p^{n+1} \subseteq \mathfrak{m}_p^{n}$.

**3. `IsMultiplicityAtPoint X p f m`.** For a scheme $X$, a point $p \in X$, a global section $f \in \mathcal{O}_X(X)$, and $m \in \mathbb{N}$, this is the proposition
$$\texttt{IsMultiplicityAt}\ \mathfrak{m}_p\ (f_p)\ m,$$
that is, $m$ is the greatest natural number with $f_p \in \mathfrak{m}_p^{\,m}$. In other words, $f_p \in \mathfrak{m}_p^{\,m}$, and $f_p \notin \mathfrak{m}_p^{\,n}$ for all $n > m$. Unlike `multiplicityAt`, this predicate is false whenever no greatest such $m$ exists, so it does not rely on the default value $0$.
```

Comparison with the MathAtlas text:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A is restricted to a locally Noetherian scheme and a regular point p. Statement B has no such hypotheses; `multiplicityAt` and `IsMultiplicityAtPoint` are defined for every scheme and every point. B also adds a default value of 0 when no greatest n exists, where A leaves the multiplicity undefined. That default is a second, smaller mismatch in how the object is defined.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | Function expected at ×2; Unknown identifier `Opens` ×2 | 0 |
| 2 | ✘ | ✘ | ✘ | failed to synthesize instance of type class | 0 |
| 3 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
noncomputable section

open AlgebraicGeometry
open Classical

namespace AlgebraicGeometry

/-- `IsMultiplicityAt I f m` means that `m` is the largest natural number
such that `f` lies in the `m`-th power of the ideal `I`. -/
def IsMultiplicityAt {R : Type*} [CommRing R] (I : Ideal R) (f : R) (m : ℕ) : Prop :=
  IsGreatest {n : ℕ | f ∈ I ^ n} m

/-- The multiplicity of a global section `f` of a scheme `X` at a point `p`:
the largest `m` such that the germ of `f` at `p` lies in the `m`-th power of
the maximal ideal of the local ring `𝒪_{X,p}`.  If no largest such `m` exists
(for example, for the zero germ), this definition returns `0`. -/
noncomputable def multiplicityAt (X : Scheme) (p : X)
    (f : X.presheaf.obj (op (⊤ : Opens X))) : ℕ :=
  if h : ∃ m : ℕ, IsGreatest {n : ℕ |
      ((X.presheaf.germ (⊤ : Opens X) p trivial) f : X.presheaf.stalk p) ∈
        (IsLocalRing.maximalIdeal (X.presheaf.stalk p)) ^ n} m
  then Classical.choose h
  else 0

/-- The predicate saying that `m` is the multiplicity of a global section `f`
at a point `p` of a scheme `X`. -/
def IsMultiplicityAtPoint (X : Scheme) (p : X)
    (f : X.presheaf.obj (op (⊤ : Opens X))) (m : ℕ) : Prop :=
  IsMultiplicityAt (IsLocalRing.maximalIdeal (X.presheaf.stalk p))
    (((X.presheaf.germ (⊤ : Opens X) p trivial) f : X.presheaf.stalk p)) m

end AlgebraicGeometry
```

Compiler feedback sent back to the model:

```
error at line 18, col 25:
Function expected at
  op
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (⊤ : Opens X)

Hint: The identifier `op` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 20, col 29:
Unknown identifier `Opens`

error at line 28, col 25:
Function expected at
  op
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (⊤ : Opens X)

Hint: The identifier `op` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 30, col 28:
Unknown identifier `Opens`
```

</details>

<details>
<summary>attempt 2</summary>

```lean
noncomputable section

open AlgebraicGeometry
open Opposite

namespace AlgebraicGeometry

/-- `IsMultiplicityAt I f m` means that `m` is the largest natural number
such that `f` lies in the `m`-th power of the ideal `I`. -/
def IsMultiplicityAt {R : Type*} [CommRing R] (I : Ideal R) (f : R) (m : ℕ) : Prop :=
  IsGreatest {n : ℕ | f ∈ I ^ n} m

/-- The multiplicity of a global section `f` of a scheme `X` at a point `p`:
the largest `m` such that the germ of `f` at `p` lies in the `m`-th power of
the maximal ideal of the local ring `𝒪_{X,p}`.  If no largest such `m` exists
(for example, for the zero germ), this definition returns `0`. -/
noncomputable def multiplicityAt (X : Scheme) (p : X)
    (f : X.presheaf.obj (Opposite.op (⊤ : TopologicalSpace.Opens X))) : ℕ :=
  if h : ∃ m : ℕ, IsGreatest {n : ℕ |
      ((X.presheaf.germ (⊤ : TopologicalSpace.Opens X) p trivial) f :
        X.presheaf.stalk p) ∈
        (IsLocalRing.maximalIdeal (X.presheaf.stalk p)) ^ n} m
  then Classical.choose h
  else 0

/-- The predicate saying that `m` is the multiplicity of a global section `f`
at a point `p` of a scheme `X`. -/
def IsMultiplicityAtPoint (X : Scheme) (p : X)
    (f : X.presheaf.obj (Opposite.op (⊤ : TopologicalSpace.Opens X))) (m : ℕ) : Prop :=
  IsMultiplicityAt (IsLocalRing.maximalIdeal (X.presheaf.stalk p))
    (((X.presheaf.germ (⊤ : TopologicalSpace.Opens X) p trivial) f :
      X.presheaf.stalk p)) m

end AlgebraicGeometry
```

Compiler feedback sent back to the model:

```
error at line 19, col 2:
failed to synthesize instance of type class
  Decidable
    (∃ m,
      IsGreatest
        {n |
          (CategoryTheory.ConcreteCategory.hom (X.presheaf.germ ⊤ p trivial)) f ∈
            IsLocalRing.maximalIdeal ↑(X.presheaf.stalk p) ^ n}
        m)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

</details>

<details>
<summary>attempt 3</summary>

```lean
noncomputable section

open AlgebraicGeometry
open Opposite

namespace AlgebraicGeometry

/-- `IsMultiplicityAt I f m` means that `m` is the largest natural number
such that `f` lies in the `m`-th power of the ideal `I`. -/
def IsMultiplicityAt {R : Type*} [CommRing R] (I : Ideal R) (f : R) (m : ℕ) : Prop :=
  IsGreatest {n : ℕ | f ∈ I ^ n} m

/-- The multiplicity of a global section `f` of a scheme `X` at a point `p`:
the largest `m` such that the germ of `f` at `p` lies in the `m`-th power of
the maximal ideal of the local ring `𝒪_{X,p}`.  If no largest such `m` exists
(for example, for the zero germ), this definition returns `0`. -/
noncomputable def multiplicityAt (X : Scheme) (p : X)
    (f : X.presheaf.obj (Opposite.op (⊤ : TopologicalSpace.Opens X))) : ℕ := by
  classical
  exact
    if h : ∃ m : ℕ, IsGreatest {n : ℕ |
        ((X.presheaf.germ (⊤ : TopologicalSpace.Opens X) p trivial) f :
          X.presheaf.stalk p) ∈
          (IsLocalRing.maximalIdeal (X.presheaf.stalk p)) ^ n} m
    then Classical.choose h
    else 0

/-- The predicate saying that `m` is the multiplicity of a global section `f`
at a point `p` of a scheme `X`. -/
def IsMultiplicityAtPoint (X : Scheme) (p : X)
    (f : X.presheaf.obj (Opposite.op (⊤ : TopologicalSpace.Opens X))) (m : ℕ) : Prop :=
  IsMultiplicityAt (IsLocalRing.maximalIdeal (X.presheaf.stalk p))
    (((X.presheaf.germ (⊤ : TopologicalSpace.Opens X) p trivial) f :
      X.presheaf.stalk p)) m

end AlgebraicGeometry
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
| tokens in / out | 1663 / 10163 |
| LLM seconds | 41.6 |

### Final Lean code

```lean
open AlgebraicGeometry

/-- The multiplicity of a germ `f` at a point `p` of a scheme `X` is the largest natural number `m`
such that `f` lies in the `m`-th power of the maximal ideal of the local ring `O_{X,p}`.
If no such largest `m` exists (e.g., if `f = 0`), the multiplicity is `∞`. -/
noncomputable def multiplicityAt (X : Scheme) (p : X) (f : (X.presheaf.stalk p : Type*)) : ℕ∞ :=
  ⨆ (n : ℕ) (_ : f ∈ (IsLocalRing.maximalIdeal (X.presheaf.stalk p))^n), (n : ℕ∞)
```

### CriticLean

Verdict: **✘ Incorrect** (the raw reasoning is not shown here; it is in `runs/critic_<judge>.jsonl`, field `critic_raw`)

### Haiku back-translation

Equivalent: **✘** · issue: missing hypothesis

Lean back-translated to English:

```markdown
**Translation:**

Let $X$ be a scheme, $p \in X$ a point, and $\mathcal{O}_{X,p}$ the stalk of the structure sheaf at $p$. This stalk is a local ring; let $\mathfrak{m}$ denote its maximal ideal. For an element $f \in \mathcal{O}_{X,p}$, the multiplicity of $f$ at $p$ is

$$
\operatorname{multiplicityAt}(X, p, f) \;=\; \sup\{\, n \in \mathbb{N} \;:\; f \in \mathfrak{m}^n \,\} \;\in\; \mathbb{N}\cup\{\infty\},
$$

where $\mathfrak{m}^0 = \mathcal{O}_{X,p}$ by convention.

Equivalently, the value is $\infty$ if $f \in \mathfrak{m}^n$ for every $n$, and otherwise it is the largest $n$ with $f \in \mathfrak{m}^n$.

**Remarks on the formal statement:**

- The Lean expression `⨆ (n : ℕ) (_ : f ∈ …^n), (n : ℕ∞)` is the supremum in $\mathbb{N}\cup\{\infty\}$ of the values $n$ over all $n$ satisfying $f \in \mathfrak{m}^n$. This is the supremum described above.
- The set $\{n : f \in \mathfrak{m}^n\}$ always contains $0$, since $\mathfrak{m}^0 = \mathcal{O}_{X,p}$, so the supremum is never taken over an empty set.
- Since $\mathfrak{m}^{n+1} \subseteq \mathfrak{m}^n$, the set $\{n : f \in \mathfrak{m}^n\}$ is downward closed. Its supremum is therefore the largest such $n$ when that set is finite, and $\infty$ otherwise.
- For $f = 0$, $f$ lies in every power of $\mathfrak{m}$, so the multiplicity is $\infty$.
```

Comparison with the MathAtlas text:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A is restricted to locally Noetherian schemes and regular points p, and it implicitly assumes the multiplicity is finite when f ≠ 0. Statement B drops the locally Noetherian and regularity hypotheses, and it allows the value ∞ (including for f = 0). Its definition is therefore a more general object than the one in A, not the same one under the same hypotheses.
````

<details>
<summary>passive LeanSearch premises (8)</summary>

- `multiplicity`
- `smoothSheafCommRing.instLocalRing_stalk`
- `AlgebraicGeometry.instIsFractionRingCarrierStalkCommRingCatPresheafFunctionField`
- `Polynomial.rootMultiplicity_eq_nat_find_of_nonzero`
- `Ideal.IsDedekindDomain.ramificationIdx_eq_multiplicity`
- `Polynomial.lt_rootMultiplicity_of_isRoot_iterate_derivative`
- `IsLocalRing.closedPoint`
- `Polynomial.lt_rootMultiplicity_of_isRoot_iterate_derivative_of_mem_nonZeroDivisors`

</details>

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
open AlgebraicGeometry

/-- The multiplicity of a germ `f` at a point `p` of a scheme `X` is the largest natural number `m`
such that `f` lies in the `m`-th power of the maximal ideal of the local ring `O_{X,p}`.
If no such largest `m` exists (e.g., if `f = 0`), the multiplicity is `∞`. -/
noncomputable def multiplicityAt (X : Scheme) (p : X) (f : (X.presheaf.stalk p : Type*)) : ℕ∞ :=
  ⨆ (n : ℕ) (_ : f ∈ (IsLocalRing.maximalIdeal (X.presheaf.stalk p))^n), (n : ℕ∞)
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
| searches (dropped) | 8 (4) |
| tokens in / out | 17358 / 6529 |
| LLM seconds | 52.7 |

### Final Lean code

```lean
namespace AlgebraicGeometry

open Opposite

/-- The multiplicity of an element of a local ring: the supremum of all `n` such that
the element lies in the `n`-th power of the maximal ideal.  The value is `⊤` when the
element lies in every power (e.g. for `0`). -/
noncomputable def localRingMultiplicity {R : Type*} [CommRing R] [IsLocalRing R]
    (f : R) : ℕ∞ :=
  sSup ((fun n : ℕ => (n : ℕ∞)) ''
    {n : ℕ | f ∈ (IsLocalRing.maximalIdeal R) ^ n})

/-- The multiplicity of a section `f` on an open `U` at a point `p ∈ U`, computed in
the local ring `𝒪_{X,p}`. -/
noncomputable def schemeMultiplicityAt
    {X : Scheme} [IsLocallyNoetherian X]
    {U : X.Opens} (f : X.presheaf.obj (op U)) (p : X) (hp : p ∈ U) : ℕ∞ :=
  localRingMultiplicity (X.presheaf.germ U p hp f)

/-- The multiplicity at a point of a global function on a locally Noetherian scheme. -/
noncomputable def schemeMultiplicity
    {X : Scheme} [IsLocallyNoetherian X]
    (f : X.presheaf.obj (op (⊤ : X.Opens))) (p : X) : ℕ∞ :=
  schemeMultiplicityAt f p (by simp)

end AlgebraicGeometry
```

### CriticLean

Verdict: **✘ Incorrect** (the raw reasoning is not shown here; it is in `runs/critic_<judge>.jsonl`, field `critic_raw`)

### Haiku back-translation

Equivalent: **✘** · issue: missing hypothesis

Lean back-translated to English:

```markdown
**Setting.** The declarations are in the namespace `AlgebraicGeometry`. They use $\mathbb{N}\cup\{\infty\} = \mathbb{N}^\infty$ (written `ℕ∞`), ordered in the usual way with $n < \infty$ for every $n$.

**1. Local ring multiplicity.** Let $R$ be a commutative local ring with maximal ideal $\mathfrak{m}$, and let $f \in R$. Define

$$\operatorname{mult}_R(f) \;=\; \sup\{\, n \in \mathbb{N} \;:\; f \in \mathfrak{m}^n \,\} \;\in\; \mathbb{N}^\infty,$$

where the supremum is taken in $\mathbb{N}^\infty$ (the set is mapped into $\mathbb{N}^\infty$ via the natural inclusion $n \mapsto n$). Since $\mathfrak{m}^0 = R$, the set always contains $0$, so it is nonempty. Since $\mathfrak{m}^{n+1} \subseteq \mathfrak{m}^n$, the set is downward closed. Hence $\operatorname{mult}_R(f)$ is the largest $n$ with $f \in \mathfrak{m}^n$, or $\infty$ if $f \in \mathfrak{m}^n$ for every $n$. In particular, $\operatorname{mult}_R(0) = \infty$.

**2. Multiplicity of a section at a point.** Let $X$ be a scheme that is locally Noetherian (`IsLocallyNoetherian X`). Let $U \subseteq X$ be an open subset, $f \in \mathcal{O}_X(U)$, and $p \in U$. Let $f_p \in \mathcal{O}_{X,p}$ be the germ of $f$ at $p$. Then

$$\operatorname{mult}_{X,p}(f) \;:=\; \operatorname{mult}_{\mathcal{O}_{X,p}}(f_p),$$

that is, the multiplicity of $f_p$ in the local ring $\mathcal{O}_{X,p}$ as defined in (1). The stalk $\mathcal{O}_{X,p}$ is a local ring because $X$ is a scheme.

**3. Multiplicity of a global section at a point.** Let $X$ be a locally Noetherian scheme, let $f \in \mathcal{O}_X(X)$ be a global section, and let $p \in X$. Since $p$ lies in the whole space $X$ (the top open set $\top$), the multiplicity is

$$\operatorname{mult}_{X,p}(f) \;:=\; \operatorname{mult}_{X,p}(f) \text{ computed with } U = X,$$

that is, the value in $\mathbb{N}^\infty$ given by the multiplicity of the germ of $f$ at $p$ in $\mathcal{O}_{X,p}$. The proof that $p \in \top$ is trivial (`by simp`).

**Remark.** The hypothesis that $X$ is locally Noetherian is a standing assumption in the declarations. The definitions themselves do not use it.
```

Comparison with the MathAtlas text:

````markdown
```json
{"equivalent": false, "issue": "missing hypothesis"}
```

Statement A defines the multiplicity only at a regular point p, but Statement B defines it at any point p of a locally Noetherian scheme. B therefore omits the regularity hypothesis. The formula is the same in both, so B is a broader definition rather than a contradictory one. The statements still differ in their hypotheses, so they are not equivalent as stated.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace AlgebraicGeometry

open Opposite

/-- The multiplicity of an element of a local ring: the supremum of all `n` such that
the element lies in the `n`-th power of the maximal ideal.  The value is `⊤` when the
element lies in every power (e.g. for `0`). -/
noncomputable def localRingMultiplicity {R : Type*} [CommRing R] [IsLocalRing R]
    (f : R) : ℕ∞ :=
  sSup ((fun n : ℕ => (n : ℕ∞)) ''
    {n : ℕ | f ∈ (IsLocalRing.maximalIdeal R) ^ n})

/-- The multiplicity of a section `f` on an open `U` at a point `p ∈ U`, computed in
the local ring `𝒪_{X,p}`. -/
noncomputable def schemeMultiplicityAt
    {X : Scheme} [IsLocallyNoetherian X]
    {U : X.Opens} (f : X.presheaf.obj (op U)) (p : X) (hp : p ∈ U) : ℕ∞ :=
  localRingMultiplicity (X.presheaf.germ U p hp f)

/-- The multiplicity at a point of a global function on a locally Noetherian scheme. -/
noncomputable def schemeMultiplicity
    {X : Scheme} [IsLocallyNoetherian X]
    (f : X.presheaf.obj (op (⊤ : X.Opens))) (p : X) : ℕ∞ :=
  schemeMultiplicityAt f p (by simp)

end AlgebraicGeometry
```

- loogle `AlgebraicGeometry.Scheme stalk maximalIdeal` → (no hits) · error: Function expected at
  AlgebraicGeometry.Scheme
but this term has type
  Type (?u.1 + 1)

Note: Expected a function because this term is being applied to the argument
  stalk

- leansearch `scheme local ring at a point maximal ideal` → `IsLocalRing.mem_maximalIdeal`, `IsLocalRing.maximalIdeal`, `IsLocalRing.isOpen_maximalIdeal`, `IsLocalRing.isMaximal_iff`, `IsLocalRing.maximalIdeal.isMaximal`, `IsLocalRing.maximalIdeal.congr_simp`, `IsLocalRing.le_maximalIdeal_of_isPrime`, `IsLocalRing.PrimeSpectrum.asIdeal_top` (dropped 1)

- loogle `AlgebraicGeometry.Scheme.presheaf.stalk` → (no hits) · error: unknown identifier 'AlgebraicGeometry.Scheme.presheaf.stalk'

- loogle `"IsLocallyNoetherian"` → `AlgebraicGeometry.IsLocallyNoetherian`, `AlgebraicGeometry.IsNoetherian.toIsLocallyNoetherian`, `AlgebraicGeometry.instIsLocallyNoetherianToScheme`, `AlgebraicGeometry.instIsLocallyNoetherianSpecOfIsNoetherianRingCarrier`, `AlgebraicGeometry.isLocallyNoetherian_Spec`, `AlgebraicGeometry.isLocallyNoetherian_of_isOpenImmersion`, `AlgebraicGeometry.LocallyOfFiniteType.isLocallyNoetherian`, `AlgebraicGeometry.IsLocallyNoetherian.quasiSeparatedSpace`

- leansearch `locally noetherian scheme` → `AlgebraicGeometry.IsLocallyNoetherian`, `AlgebraicGeometry.IsLocallyNoetherian.mk`, `AlgebraicGeometry.isLocallyNoetherian_of_affine_cover`, `AlgebraicGeometry.IsNoetherian.toIsLocallyNoetherian`, `AlgebraicGeometry.isLocallyNoetherian_iff_of_affine_openCover`, `AlgebraicGeometry.isLocallyNoetherian_iff_of_iSup_eq_top`, `AlgebraicGeometry.instIsLocallyNoetherianSpecOfIsNoetherianRingCarrier`, `AlgebraicGeometry.isLocallyNoetherian_Spec`

- loogle `AlgebraicGeometry.Scheme.stalk` → (no hits) · error: unknown identifier 'AlgebraicGeometry.Scheme.stalk'

- loogle `_ ⟶ _ -> Algebraically _` → (no hits) · error: Unknown identifier `Algebraically`

- leansearch `stalk of structure sheaf of scheme at a point is local ring` → `AlgebraicGeometry.Scheme.instFieldCarrierResidueField`, `AlgebraicGeometry.LocallyRingedSpace.instIsLocalRingCarrierStalkCommRingCatPresheaf`, `AlgebraicGeometry.LocallyRingedSpace.isLocalRing`, `AlgebraicGeometry.LocallyRingedSpace.𝒪`, `AlgebraicGeometry.Spec.locallyRingedSpaceObj`, `AlgebraicGeometry.IsAffineOpen.isLocalization_stalk`, `AlgebraicGeometry.StructureSheaf.stalkIso`, `AlgebraicGeometry.StructureSheaf.IsLocalization.to_stalk` (dropped 3)

</details>

## deepseek S3b

*S2b + dependency bundle*

| field | value |
|---|---|
| status / stop reason | success / success |
| verdict (compiles CriticLean Haiku) | ✔ ✔ ✘ |
| Correct | ✘ |
| turns | 1 |
| searches (dropped) | 8 (4) |
| tokens in / out | 19481 / 14691 |
| LLM seconds | 81.5 |

### Final Lean code

```lean
namespace AlgebraicGeometry

/-- The multiplicity of an element of a local ring with respect to its maximal ideal,
as an extended natural number.  If the element lies in every power of the maximal ideal,
the value is `⊤`. -/
noncomputable def localRingElementMultiplicity
    (R : Type*) [CommRing R] [IsLocalRing R] (f : R) : ℕ∞ := by
  classical
  exact if h : ∃ m : ℕ, f ∉ (IsLocalRing.maximalIdeal R) ^ (m + 1) then
    (Nat.find h : ℕ∞)
  else
    ⊤

/-- The assertion that `m` is the multiplicity of `f` in a local ring, i.e. that
`f` lies in the `m`-th power of the maximal ideal but not in the `(m+1)`-st power. -/
def IsLocalRingElementMultiplicity
    (R : Type*) [CommRing R] [IsLocalRing R] (f : R) (m : ℕ) : Prop :=
  f ∈ (IsLocalRing.maximalIdeal R) ^ m ∧
    f ∉ (IsLocalRing.maximalIdeal R) ^ (m + 1)

/-- The multiplicity of a germ of a function at a point of a scheme. -/
noncomputable def schemeGermMultiplicityAt
    (X : Scheme) (p : X) (f : ↑(X.presheaf.stalk p)) : ℕ∞ :=
  localRingElementMultiplicity ↑(X.presheaf.stalk p) f

/-- The assertion that `m` is the multiplicity of a germ of a function at a point
of a scheme. -/
def IsSchemeGermMultiplicityAt
    (X : Scheme) (p : X) (f : ↑(X.presheaf.stalk p)) (m : ℕ) : Prop :=
  IsLocalRingElementMultiplicity ↑(X.presheaf.stalk p) f m

/-- The multiplicity at a point of a section of the structure sheaf on an open
neighbourhood of that point. -/
noncomputable def schemeSectionMultiplicityAt
    (X : Scheme) {U : X.Opens} (p : X) (hp : p ∈ U)
    (f : ↑(X.presheaf.obj (Opposite.op U))) : ℕ∞ :=
  schemeGermMultiplicityAt X p ((X.presheaf.germ U p hp) f)

/-- The multiplicity at a point of a global function on a scheme. -/
noncomputable def schemeFunctionMultiplicityAt
    (X : Scheme) (p : X)
    (f : ↑(X.presheaf.obj (Opposite.op (⊤ : X.Opens)))) : ℕ∞ :=
  schemeSectionMultiplicityAt X (U := (⊤ : X.Opens)) p (by simp) f

/-- A scheme is locally Noetherian when all its local rings are Noetherian. -/
def SchemeLocallyNoetherianAtStalks (X : Scheme) : Prop :=
  ∀ p : X, IsNoetherianRing ↑(X.presheaf.stalk p)

/-- A point of a scheme is regular when its local ring is a regular local ring. -/
def SchemeIsRegularPoint (X : Scheme) (p : X) : Prop :=
  IsRegularLocalRing ↑(X.presheaf.stalk p)

/-- The multiplicity of a global function at a regular point of a locally
Noetherian scheme. -/
noncomputable def schemeFunctionMultiplicityAtRegularPoint
    (X : Scheme) (_hX : SchemeLocallyNoetherianAtStalks X)
    (p : X) (_hp : SchemeIsRegularPoint X p)
    (f : ↑(X.presheaf.obj (Opposite.op (⊤ : X.Opens)))) : ℕ∞ :=
  schemeFunctionMultiplicityAt X p f

end AlgebraicGeometry
```

### CriticLean

Verdict: **✔ Correct** (the raw reasoning is not shown here; it is in `runs/critic_<judge>.jsonl`, field `critic_raw`)

### Haiku back-translation

Equivalent: **✘** · issue: weaker conclusion

Lean back-translated to English:

```markdown
# Mathematical Translation

Throughout, for a commutative local ring $(R, \mathfrak m)$ and $k \ge 0$, the power $\mathfrak m^k$ is the ideal generated by products of $k$ elements of $\mathfrak m$, with $\mathfrak m^0 = R$. The powers form a decreasing chain $R = \mathfrak m^0 \supseteq \mathfrak m^1 \supseteq \mathfrak m^2 \supseteq \cdots$.

**1. Multiplicity in a local ring.** Let $R$ be a commutative local ring with maximal ideal $\mathfrak m$, and let $f \in R$. Define $\operatorname{mult}_R(f) \in \mathbb N \cup \{\infty\}$ as follows:
- If there exists $m \in \mathbb N$ with $f \notin \mathfrak m^{m+1}$, then $\operatorname{mult}_R(f)$ is the least such $m$, viewed in $\mathbb N \cup \{\infty\}$.
- Otherwise, $\operatorname{mult}_R(f) = \infty$ (that is, $f \in \bigcap_k \mathfrak m^k$).

Since the chain of powers is decreasing, the least such $m$ satisfies $f \in \mathfrak m^{m}$ and $f \notin \mathfrak m^{m+1}$. So $\operatorname{mult}_R(f) = m$ exactly when $f \in \mathfrak m^m \setminus \mathfrak m^{m+1}$.

**2. The assertion $\operatorname{mult}_R(f) = m$.** For $m \in \mathbb N$, the proposition "$m$ is the multiplicity of $f$" holds if and only if
$$f \in \mathfrak m^m \quad\text{and}\quad f \notin \mathfrak m^{m+1}.$$

**3. Multiplicity of a germ at a point.** Let $X$ be a scheme, $p \in X$, and $f \in \mathcal O_{X,p}$ a germ in the stalk at $p$. Its multiplicity is the multiplicity of $f$ in the local ring $\mathcal O_{X,p}$ with respect to its maximal ideal, as in (1). The assertion that $m$ is this multiplicity is the condition in (2) applied to $R = \mathcal O_{X,p}$.

**4. Multiplicity of a section at a point.** Let $X$ be a scheme, $U \subseteq X$ an open set, $p \in U$, and $f \in \mathcal O_X(U)$. The multiplicity of $f$ at $p$ is the multiplicity of the germ $f_p \in \mathcal O_{X,p}$, i.e. the image of $f$ under the restriction map $\mathcal O_X(U) \to \mathcal O_{X,p}$.

**5. Multiplicity of a global function at a point.** Let $X$ be a scheme, $p \in X$, and $f \in \mathcal O_X(X)$ a global section. Its multiplicity at $p$ is the multiplicity from (4) with $U = X$ (the proof $p \in \top$ is trivial).

**6. Locally Noetherian (stalk version).** A scheme $X$ is *locally Noetherian at stalks* if for every $p \in X$, the local ring $\mathcal O_{X,p}$ is a Noetherian ring.

**7. Regular point.** A point $p$ of a scheme $X$ is *regular* if $\mathcal O_{X,p}$ is a regular local ring. (This is Mathlib's `IsRegularLocalRing`, a Noetherian local ring whose maximal ideal is generated by $\dim \mathcal O_{X,p}$ elements, so that embedding dimension equals Krull dimension.)

**8. Multiplicity of a global function at a regular point.** Let $X$ be a scheme, with hypotheses:
- $hX$: $X$ is locally Noetherian at stalks (as in (6));
- $hp$: $p \in X$ is a regular point (as in (7));

and let $f \in \mathcal O_X(X)$. The multiplicity of $f$ at $p$ is defined to be the multiplicity from (5). The hypotheses $hX$ and $hp$ are part of the statement but are not used in the definition's value; the definition is literally $\operatorname{mult}_p(f)$ as in (5).

---

**Summary of values:** For each definition the codomain is $\mathbb N \cup \{\infty\}$ (multiplicities), or a Prop (the "assertion" definitions), where $\infty$ means $f$ lies in every power $\mathfrak m^k$.
```

Comparison with the MathAtlas text:

````markdown
```json
{"equivalent": false, "issue": "weaker conclusion"}
```

Statement A defines multiplicity and also asserts that, for a nonzero f, V(f) is singular at p if and only if the multiplicity is greater than 1. Statement B formalizes only the definition. Its "multiplicity" is the same notion, since "least m with f ∉ m^{m+1}" equals "largest m with f ∈ m^m". B has no counterpart to the singularity claim, so it states less than A does.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
namespace AlgebraicGeometry

/-- The multiplicity of an element of a local ring with respect to its maximal ideal,
as an extended natural number.  If the element lies in every power of the maximal ideal,
the value is `⊤`. -/
noncomputable def localRingElementMultiplicity
    (R : Type*) [CommRing R] [IsLocalRing R] (f : R) : ℕ∞ := by
  classical
  exact if h : ∃ m : ℕ, f ∉ (IsLocalRing.maximalIdeal R) ^ (m + 1) then
    (Nat.find h : ℕ∞)
  else
    ⊤

/-- The assertion that `m` is the multiplicity of `f` in a local ring, i.e. that
`f` lies in the `m`-th power of the maximal ideal but not in the `(m+1)`-st power. -/
def IsLocalRingElementMultiplicity
    (R : Type*) [CommRing R] [IsLocalRing R] (f : R) (m : ℕ) : Prop :=
  f ∈ (IsLocalRing.maximalIdeal R) ^ m ∧
    f ∉ (IsLocalRing.maximalIdeal R) ^ (m + 1)

/-- The multiplicity of a germ of a function at a point of a scheme. -/
noncomputable def schemeGermMultiplicityAt
    (X : Scheme) (p : X) (f : ↑(X.presheaf.stalk p)) : ℕ∞ :=
  localRingElementMultiplicity ↑(X.presheaf.stalk p) f

/-- The assertion that `m` is the multiplicity of a germ of a function at a point
of a scheme. -/
def IsSchemeGermMultiplicityAt
    (X : Scheme) (p : X) (f : ↑(X.presheaf.stalk p)) (m : ℕ) : Prop :=
  IsLocalRingElementMultiplicity ↑(X.presheaf.stalk p) f m

/-- The multiplicity at a point of a section of the structure sheaf on an open
neighbourhood of that point. -/
noncomputable def schemeSectionMultiplicityAt
    (X : Scheme) {U : X.Opens} (p : X) (hp : p ∈ U)
    (f : ↑(X.presheaf.obj (Opposite.op U))) : ℕ∞ :=
  schemeGermMultiplicityAt X p ((X.presheaf.germ U p hp) f)

/-- The multiplicity at a point of a global function on a scheme. -/
noncomputable def schemeFunctionMultiplicityAt
    (X : Scheme) (p : X)
    (f : ↑(X.presheaf.obj (Opposite.op (⊤ : X.Opens)))) : ℕ∞ :=
  schemeSectionMultiplicityAt X (U := (⊤ : X.Opens)) p (by simp) f

/-- A scheme is locally Noetherian when all its local rings are Noetherian. -/
def SchemeLocallyNoetherianAtStalks (X : Scheme) : Prop :=
  ∀ p : X, IsNoetherianRing ↑(X.presheaf.stalk p)

/-- A point of a scheme is regular when its local ring is a regular local ring. -/
def SchemeIsRegularPoint (X : Scheme) (p : X) : Prop :=
  IsRegularLocalRing ↑(X.presheaf.stalk p)

/-- The multiplicity of a global function at a regular point of a locally
Noetherian scheme. -/
noncomputable def schemeFunctionMultiplicityAtRegularPoint
    (X : Scheme) (_hX : SchemeLocallyNoetherianAtStalks X)
    (p : X) (_hp : SchemeIsRegularPoint X p)
    (f : ↑(X.presheaf.obj (Opposite.op (⊤ : X.Opens)))) : ℕ∞ :=
  schemeFunctionMultiplicityAt X p f

end AlgebraicGeometry
```

- leansearch `scheme local ring maximal ideal power multiplicity at a point` → `IsLocalRing.isOpen_maximalIdeal_pow`, `IsLocalRing.exists_maximalIdeal_pow_le_of_isArtinianRing_quotient`, `PowerSeries.maximalIdeal_eq_span_X`, `Valuation.pow_Uniformizer_is_pow_generator`, `IsLocalRing.maximalIdeal`, `AlgebraicGeometry.Scheme.instFieldCarrierResidueField`, `PowerSeries.ker_coeff_eq_max_ideal`, `Ring.KrullDimLE.isNilpotent_iff_mem_maximalIdeal` (dropped 2)

- loogle `Scheme.localRing` → (no hits) · error: unknown identifier 'Scheme.localRing'

- loogle `AlgebraicGeometry.Scheme.stalk` → (no hits) · error: unknown identifier 'AlgebraicGeometry.Scheme.stalk'

- loogle `AlgebraicGeometry.Scheme.presheaf.stalk` → (no hits) · error: unknown identifier 'AlgebraicGeometry.Scheme.presheaf.stalk'

- leansearch `scheme stalk at point local ring structure sheaf` → `AlgebraicGeometry.Scheme.instFieldCarrierResidueField`, `AlgebraicGeometry.LocallyRingedSpace.instIsLocalRingCarrierStalkCommRingCatPresheaf`, `AlgebraicGeometry.LocallyRingedSpace.isLocalRing`, `AlgebraicGeometry.LocallyRingedSpace.𝒪`, `AlgebraicGeometry.Spec.locallyRingedSpaceObj`, `smoothSheafCommRing.instLocalRing_stalk`, `AlgebraicGeometry.StructureSheaf.stalkIso`, `AlgebraicGeometry.Scheme.germ_stalkClosedPointTo_Spec_fromSpecStalk` (dropped 1)

- leansearch `multiplicity of a function at a point local ring maximal ideal power` → `multiplicity`, `analyticOrderAt_pow`, `multiplicity_pow_self`, `multiplicity_eq_of_dvd_of_not_dvd`, `padicValNat.maxPowDiv_eq_multiplicity`, `Polynomial.rootMultiplicity_eq_nat_find_of_nonzero`, `Polynomial.rootMultiplicity_X_sub_C_pow`, `meromorphicOrderAt_zpow`

- loogle `"multiplicity"` → `FiniteMultiplicity`, `emultiplicity`, `multiplicity`, `Int.decidableMultiplicityFinite`, `Nat.decidableFiniteMultiplicity`, `FiniteMultiplicity.not_of_isUnit_left`, `FiniteMultiplicity.not_unit`, `Int.finiteMultiplicity_iff_finiteMultiplicity_natAbs` (dropped 1)

- loogle `IsLocalRing.maximalIdeal _ ^ _ ≤ _` → `IsLocalRing.exists_maximalIdeal_pow_le_of_isArtinianRing_quotient`, `IsLocalRing.finite_quotient_iff`

</details>

## goedel S1

*compile-repair loop, N = 8*

| field | value |
|---|---|
| status / stop reason | failed / repetition |
| verdict (compiles CriticLean Haiku) | ✘ · · |
| Correct | ✘ |
| turns | 5 |
| searches (dropped) | 0 (0) |
| tokens in / out | 1783 / 4177 |
| LLM seconds | 206.7 |

### Final Lean code

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_ccbcb07c (X : Type*) [LocalNoetherianRing X] (f : X → X) (p : X) 
  (hp : IsRegular p) : 
  ∃ m : ℕ, m > 0 ∧ 
  (f p : (LocalRing.X p) → (LocalRing.X p)) ∈ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ m ∧
  (∀ n : ℕ, n > m → (f p : (LocalRing.X p) → (LocalRing.X p)) ∉ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ n) := by sorry
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 2 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 3 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 4 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 5 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |

<details>
<summary>attempt 1</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [LocalNoetherianRing X] (f : X → X) (p : X) 
  (hp : IsRegular p) : 
  ∃ m : ℕ, m > 0 ∧ 
  (∀ n : ℕ, n > 0 → f p ∈ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ n → n ≤ m) ∧
  f p ∈ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ m := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 2</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [LocalNoetherianRing X] (f : X → X) (p : X) 
  (hp : IsRegular p) (hf : f p ≠ 0) : 
  ∃ m : ℕ, m > 0 ∧ 
  f p ∈ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ m ∧
  (∀ n : ℕ, n > m → f p ∉ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ n) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 3</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [LocalNoetherianRing X] (f : X → X) (p : X) 
  (hp : IsRegular p) (hf : f p ≠ 0) : 
  ∃ m : ℕ, m > 0 ∧ 
  (f p : (LocalRing.X p) → (LocalRing.X p)) ∈ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ m ∧
  (∀ n : ℕ, n > m → (f p : (LocalRing.X p) → (LocalRing.X p)) ∉ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ n) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 4</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_ccbcb07c (X : Type*) [LocalNoetherianRing X] (f : X → X) (p : X) 
  (hp : IsRegular p) : 
  ∃ m : ℕ, m > 0 ∧ 
  (f p : (LocalRing.X p) → (LocalRing.X p)) ∈ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ m ∧
  (∀ n : ℕ, n > m → (f p : (LocalRing.X p) → (LocalRing.X p)) ∉ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ n) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 5</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_ccbcb07c (X : Type*) [LocalNoetherianRing X] (f : X → X) (p : X) 
  (hp : IsRegular p) : 
  ∃ m : ℕ, m > 0 ∧ 
  (f p : (LocalRing.X p) → (LocalRing.X p)) ∈ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ m ∧
  (∀ n : ℕ, n > m → (f p : (LocalRing.X p) → (LocalRing.X p)) ∉ (Ideal.maximalRingIdeal (LocalRing.X p)) ^ n) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

## goedel S2a

*S1 + LeanSearch top-8 premises in the prompt*

| field | value |
|---|---|
| status / stop reason | failed / repetition |
| verdict (compiles CriticLean Haiku) | ✘ · · |
| Correct | ✘ |
| turns | 2 |
| searches (dropped) | 0 (0) |
| tokens in / out | 3210 / 1225 |
| LLM seconds | 60.6 |

### Final Lean code

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [LocalNoetherian X] (f : X →+* (localRing X)) (p : X) 
  (hp : IsRegular p) :
  ∃ m : ℕ, m = sSup {k : ℕ | f p ∈ (maximalIdeal (localRing X)) ^ k} := by sorry
```

<details>
<summary>passive LeanSearch premises (8)</summary>

- `multiplicity`
- `smoothSheafCommRing.instLocalRing_stalk`
- `AlgebraicGeometry.instIsFractionRingCarrierStalkCommRingCatPresheafFunctionField`
- `Polynomial.rootMultiplicity_eq_nat_find_of_nonzero`
- `Ideal.IsDedekindDomain.ramificationIdx_eq_multiplicity`
- `Polynomial.lt_rootMultiplicity_of_isRoot_iterate_derivative`
- `IsLocalRing.closedPoint`
- `Polynomial.lt_rootMultiplicity_of_isRoot_iterate_derivative_of_mem_nonZeroDivisors`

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

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [LocalNoetherian X] (f : X →+* (localRing X)) (p : X) 
  (hp : IsRegular p) :
  ∃ m : ℕ, m = sSup {k : ℕ | f p ∈ (maximalIdeal (localRing X)) ^ k} := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 2</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [LocalNoetherian X] (f : X →+* (localRing X)) (p : X) 
  (hp : IsRegular p) :
  ∃ m : ℕ, m = sSup {k : ℕ | f p ∈ (maximalIdeal (localRing X)) ^ k} := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

## goedel S3a

*S2a + dependency bundle*

| field | value |
|---|---|
| status / stop reason | failed / budget |
| verdict (compiles CriticLean Haiku) | ✘ · · |
| Correct | ✘ |
| turns | 8 |
| searches (dropped) | 0 (0) |
| tokens in / out | 15918 / 7492 |
| LLM seconds | 414.0 |

### Final Lean code

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

-- Define multiplicity at a regular point
def multiplicityAtRegularPoint {X : Type*} [CommRing X] [IsNoetherianRing X] 
  (f : X → X) (p : X) : ℕ := sorry

-- Define the specific example map from ℂP¹ to ℂP²
def projectiveMap : ℂ × ℂ → ℂ × ℂ × ℂ := sorry

theorem e1_ccbcb07c :
  -- General definition of multiplicity at regular point
  (∀ (X : Type*) [CommRing X] [IsNoetherianRing X] (f : X → X) (p : X),
    IsLocalRing (X) p →
    ∃ m : ℕ, f p ∈ (maximalIdealAt p) ^ m ∧ 
             ∀ k > m, f p ∉ (maximalIdealAt p) ^ k) ∧
  -- Specific example: multiplicity of the image of the projective map
  (∃ m : ℕ, (projectiveMap (1, 0)) ∈ (maximalIdealAt (1, 0) (ℂ × ℂ × ℂ)) ^ m ∧ 
            ∀ k > m, (projectiveMap (1, 0)) ∉ (maximalIdealAt (1, 0) (ℂ × ℂ × ℂ)) ^ k) := by sorry
```

<details>
<summary>passive LeanSearch premises (8)</summary>

- `multiplicity`
- `smoothSheafCommRing.instLocalRing_stalk`
- `AlgebraicGeometry.instIsFractionRingCarrierStalkCommRingCatPresheafFunctionField`
- `Polynomial.rootMultiplicity_eq_nat_find_of_nonzero`
- `Ideal.IsDedekindDomain.ramificationIdx_eq_multiplicity`
- `Polynomial.lt_rootMultiplicity_of_isRoot_iterate_derivative`
- `IsLocalRing.closedPoint`
- `Polynomial.lt_rootMultiplicity_of_isRoot_iterate_derivative_of_mem_nonZeroDivisors`

</details>

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 2 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 3 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 4 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 5 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 6 | ✘ | ✘ | ✘ | invalid binder annotation, type is not a class instance | 0 |
| 7 | ✘ | ✘ | ✘ | Function expected at ×2 | 0 |
| 8 | ✘ | ✔ | ✘ | Function expected at ×5 | 0 |

<details>
<summary>attempt 1</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [NoetherianRing X] (f : X → X) (p : X) (hp : IsRegularPoint p) :
  ∃ m : ℕ, (∀ k > m, f p ∉ (maximalIdeal X p) ^ k) ∧ 
           f p ∈ (maximalIdeal X p) ^ m := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 2</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [NoetherianRing X] (f : X → X) (p : X) (hp : IsRegularPoint p) :
  ∃ m : ℕ, f p ∈ (maximalIdeal X p) ^ m ∧ 
           ∀ k > m, f p ∉ (maximalIdeal X p) ^ k := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 3</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [NoetherianRing X] (f : X → X) (p : X) (hp : IsRegularPoint p) :
  ∃ m : ℕ, (∃ (I : Ideal (X →+* X)) (hI : I = Ideal.maximalIdealAt p), 
            f p ∈ I ^ m ∧ 
            ∀ k > m, f p ∉ I ^ k) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 4</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [NoetherianRing X] (f : X → X) (p : X) (hp : IsRegularPoint p) :
  ∃ m : ℕ, f p ∈ (maximalIdealAt p) ^ m ∧ 
           ∀ k > m, f p ∉ (maximalIdealAt p) ^ k := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 5</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat

theorem e1_ccbcb07c (X : Type*) [NoetherianRing X] (f : X → X) (p : X) 
  (hp : IsLocalRing (X)) (hf : f p ≠ 0) :
  ∃ m : ℕ, (f p) ∈ (maximalIdealAt p) ^ m ∧ 
           ∀ k > m, (f p) ∉ (maximalIdealAt p) ^ k := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 6</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_ccbcb07c (X : Type*) [NoetherianRing X] (f : X → X) (p : X) 
  (hp : IsLocalRing (X)) (hf : f p ≠ 0) :
  ∃ m : ℕ, (f p) ∈ (maximalIdealAt p) ^ m ∧ 
           ∀ k > m, (f p) ∉ (maximalIdealAt p) ^ k := by sorry
```

Compiler feedback sent back to the model:

```
error at line 5, col 33:
invalid binder annotation, type is not a class instance
  ?m.2

Note: Use the command `set_option checkBinderAnnotations false` to disable the check
```

</details>

<details>
<summary>attempt 7</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

theorem e1_ccbcb07c (X : Type*) [CommRing X] [IsNoetherianRing X] (f : X → X) (p : X) 
  (hp : IsLocalRing (X)) (hf : f p ≠ 0) :
  ∃ m : ℕ, (f p) ∈ (maximalIdealAt p) ^ m ∧ 
           ∀ k > m, (f p) ∉ (maximalIdealAt p) ^ k := by sorry
```

Compiler feedback sent back to the model:

```
error at line 7, col 20:
Function expected at
  maximalIdealAt
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  p

Hint: The identifier `maximalIdealAt` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 8, col 29:
Function expected at
  maximalIdealAt
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  p

Hint: The identifier `maximalIdealAt` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.
```

</details>

<details>
<summary>attempt 8</summary>

```lean
set_option maxHeartbeats 0

open BigOperators Real Nat Topology Rat Classical Polynomial

-- Define multiplicity at a regular point
def multiplicityAtRegularPoint {X : Type*} [CommRing X] [IsNoetherianRing X] 
  (f : X → X) (p : X) : ℕ := sorry

-- Define the specific example map from ℂP¹ to ℂP²
def projectiveMap : ℂ × ℂ → ℂ × ℂ × ℂ := sorry

theorem e1_ccbcb07c :
  -- General definition of multiplicity at regular point
  (∀ (X : Type*) [CommRing X] [IsNoetherianRing X] (f : X → X) (p : X),
    IsLocalRing (X) p →
    ∃ m : ℕ, f p ∈ (maximalIdealAt p) ^ m ∧ 
             ∀ k > m, f p ∉ (maximalIdealAt p) ^ k) ∧
  -- Specific example: multiplicity of the image of the projective map
  (∃ m : ℕ, (projectiveMap (1, 0)) ∈ (maximalIdealAt (1, 0) (ℂ × ℂ × ℂ)) ^ m ∧ 
            ∀ k > m, (projectiveMap (1, 0)) ∉ (maximalIdealAt (1, 0) (ℂ × ℂ × ℂ)) ^ k) := by sorry
```

Compiler feedback sent back to the model:

```
error at line 15, col 4:
Function expected at
  IsLocalRing X
but this term has type
  Prop

Note: Expected a function because this term is being applied to the argument
  p

error at line 16, col 20:
Function expected at
  maximalIdealAt
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  p

Hint: The identifier `maximalIdealAt` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 17, col 29:
Function expected at
  maximalIdealAt
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  p

Hint: The identifier `maximalIdealAt` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 19, col 38:
Function expected at
  maximalIdealAt
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (1, 0)

Hint: The identifier `maximalIdealAt` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.

error at line 20, col 47:
Function expected at
  maximalIdealAt
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  (1, 0)

Hint: The identifier `maximalIdealAt` is unknown, and Lean's `autoImplicit` option causes an unknown identifier to be treated as an implicitly bound variable with an unknown type. However, the unknown type cannot be a function, and a function is what Lean expects here. This is often the result of a typo or a missing `import` or `open` statement.
```

</details>
