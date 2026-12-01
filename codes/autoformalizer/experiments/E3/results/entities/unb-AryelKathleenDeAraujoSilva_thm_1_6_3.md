# unb-AryelKathleenDeAraujoSilva_thm_1_6_3

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 4 |
| PDF page / label / title | 52 / 1.6.3 / See [2, Theorem 5.3] |
| section | 1.6 Regressive Matrices |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ? |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Suppose $A$ and $B$ are $\Delta$-differentiable $n \times n$-matrixvalued functions. Then

\begin{itemize}
  \item[(i)] $(A+B)^{\Delta}=A^{\Delta}+B^{\Delta}$;
  \item[(ii)] $(\alpha A)^{\Delta}=\alpha A^{\Delta}$ if $\alpha$ is constant;
  \item[(iii)] $(A B)^{\Delta}=A^{\Delta} B^{\sigma}+A B^{\Delta}=A^{\sigma} B^{\Delta}+A^{\Delta} B$
  \item[(iv)] $\left(A^{-1}\right)^{\Delta}=-\left(A^{\sigma}\right)^{-1} A^{\Delta} A^{-1}=-A^{-1} A^{\Delta}\left(A^{\sigma}\right)^{-1}$ if $A A^{\sigma}$ is invertible;
  \item[(v)] $\left(A B^{-1}\right)^{\Delta}=\left(A^{\Delta}-A B^{-1} B^{\Delta}\right)\left(B^{\sigma}\right)^{-1}=\left(A^{\Delta}-\left(A B^{-1}\right)^{\sigma} B^{\Delta}\right) B^{-1}$ if $B B^{\sigma}$ is invertible.
\end{itemize}
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\sigma$ denotes the forward jump operator.
For a function $f$, $f^{\sigma}=f\circ\sigma$.
For a matrix-valued function $A$, $A^{\sigma}$ means the matrix obtained by applying $\sigma$ entrywise.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_6_1](unb-AryelKathleenDeAraujoSilva_def_1_6_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib lacks the theory of time scales and Δ-differentiable matrix-valued functions needed to state and prove these product and inverse Δ-derivative rules.

LeanSearch top hits: `Derivation.leibniz_invOf`, `Matrix.dualNumberEquiv`, `DifferentiableAt.fun_mul`, `Derivation.leibniz_inv`, `Derivation.leibniz`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01269 |

### Final Lean code

```lean
namespace TimeScale

theorem matrix_delta_derivative_operations
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A B : T.carrier → Matrix n n ℝ)
    (hA : IsMatrixDeltaDifferentiableOnKappa T A)
    (hB : IsMatrixDeltaDifferentiableOnKappa T B) :
    (∀ (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s + B s) i j) t
        (deltaDerivative T (fun s : T.carrier => A s i j) t (hA i j t ht) +
          deltaDerivative T (fun s : T.carrier => B s i j) t (hB i j t ht))) ∧
    (∀ (α : ℝ) (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (α • A s) i j) t
        (α * deltaDerivative T (fun s : T.carrier => A s i j) t (hA i j t ht))) ∧
    (∀ (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s * B s) i j) t
        ((∑ k : n,
            deltaDerivative T (fun s : T.carrier => A s i k) t (hA i k t ht) *
              B (T.sigma t) k j) +
          ∑ k : n,
            A t i k *
              deltaDerivative T (fun s : T.carrier => B s k j) t (hB k j t ht)) ∧
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s * B s) i j) t
        ((∑ k : n,
            A (T.sigma t) i k *
              deltaDerivative T (fun s : T.carrier => B s k j) t (hB k j t ht)) +
          ∑ k : n,
            deltaDerivative T (fun s : T.carrier => A s i k) t (hA i k t ht) *
              B t k j)) ∧
    (∀ (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsUnit (A t * A (T.sigma t)) →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s)⁻¹ i j) t
        (- ((A (T.sigma t))⁻¹ * matrixDeltaDerivative T A hA t ht * (A t)⁻¹) i j) ∧
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s)⁻¹ i j) t
        (- ((A t)⁻¹ * matrixDeltaDerivative T A hA t ht * (A (T.sigma t))⁻¹) i j)) ∧
    (∀ (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsUnit (B t * B (T.sigma t)) →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s * (B s)⁻¹) i j) t
        (((matrixDeltaDerivative T A hA t ht -
            A t * (B t)⁻¹ * matrixDeltaDerivative T B hB t ht) *
          (B (T.sigma t))⁻¹) i j) ∧
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s * (B s)⁻¹) i j) t
        (((matrixDeltaDerivative T A hA t ht -
            (A (T.sigma t) * (B (T.sigma t))⁻¹) *
              matrixDeltaDerivative T B hB t ht) *
          (B t)⁻¹) i j)) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **?** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

**Setting.** Let $\mathbb{T}$ be a time scale with carrier set $T$ (the Lean `T.carrier`), forward jump operator $\sigma$ (`T.sigma`), and $\mathbb{T}^\kappa = $ `kappa T`. Let $n$ be a finite type with decidable equality, and let $\mathrm{M}_n(\mathbb{R})$ denote the $n \times n$ real matrices.

Let $A, B : T \to \mathrm{M}_n(\mathbb{R})$ be matrix-valued functions on $T$.

**Hypotheses.**
- $(\mathrm{H}_A)$ $A$ is matrix delta differentiable on $\mathbb{T}^\kappa$: for all $i, j \in n$ and all $t \in \mathbb{T}^\kappa$, the entry $s \mapsto A(s)_{ij}$ is delta differentiable at $t$. The proof term `hA i j t ht` witnesses this.
- $(\mathrm{H}_B)$ The same holds for $B$.

For $t \in \mathbb{T}^\kappa$, write $A^\Delta(t)$ for `matrixDeltaDerivative T A hA t ht`, the matrix whose $(i,j)$ entry is the delta derivative of $s \mapsto A(s)_{ij}$ at $t$. Similarly for $B^\Delta(t)$. Write $D(f)(t)$ for `deltaDerivative T f t _`, the delta derivative of a scalar function $f$ at $t$.

**Conclusion.** The following five statements hold.

**(1) Sum rule.** For all $i, j \in n$ and all $t \in \mathbb{T}^\kappa$, the function $s \mapsto (A(s)+B(s))_{ij}$ is delta differentiable at $t$, with
$$
\text{derivative} = D(A_{ij})(t) + D(B_{ij})(t).
$$

**(2) Scalar multiple rule.** For all $\alpha \in \mathbb{R}$, $i, j \in n$, and $t \in \mathbb{T}^\kappa$, the function $s \mapsto (\alpha A(s))_{ij}$ is delta differentiable at $t$, with
$$
\text{derivative} = \alpha\, D(A_{ij})(t).
$$

**(3) Product rule (two forms).** For all $i, j \in n$ and $t \in \mathbb{T}^\kappa$, the function $s \mapsto (A(s)B(s))_{ij}$ is delta differentiable at $t$ with each of the following derivatives:

- (3a) $\displaystyle \sum_{k} D(A_{ik})(t)\, B(\sigma(t))_{kj} \;+\; \sum_{k} A(t)_{ik}\, D(B_{kj})(t)$,
- (3b) $\displaystyle \sum_{k} A(\sigma(t))_{ik}\, D(B_{kj})(t) \;+\; \sum_{k} D(A_{ik})(t)\, B(t)_{kj}$.

Both are asserted, so the product is delta differentiable with derivative (3a) and also with derivative (3b). Since a derivative at a point is unique, this forces (3a) = (3b) whenever the hypotheses hold.

**(4) Inverse rule (two forms).** For all $i, j \in n$ and $t \in \mathbb{T}^\kappa$, assume that $A(t)A(\sigma(t))$ is a unit in the matrix ring $\mathrm{M}_n(\mathbb{R})$. Then the function $s \mapsto (A(s)^{-1})_{ij}$ is delta differentiable at $t$ with each of the following derivatives:

- (4a) $\displaystyle -\big( A(\sigma(t))^{-1}\, A^\Delta(t)\, A(t)^{-1} \big)_{ij}$,
- (4b) $\displaystyle -\big( A(t)^{-1}\, A^\Delta(t)\, A(\sigma(t))^{-1} \big)_{ij}$.

**(5) Quotient rule (two forms).** For all $i, j \in n$ and $t \in \mathbb{T}^\kappa$, assume that $B(t)B(\sigma(t))$ is a unit in $\mathrm{M}_n(\mathbb{R})$. Then the function $s \mapsto (A(s)B(s)^{-1})_{ij}$ is delta differentiable at $t$ with each of the following derivatives:

- (5a) $\displaystyle \big( (A^\Delta(t) - A(t)B(t)^{-1}B^\Delta(t))\, B(\sigma(t))^{-1} \big)_{ij}$,
- (5b) $\displaystyle \big( (A^\Delta(t) - A(\sigma(t))B(\sigma(t))^{-1}B^\Delta(t))\, B(t)^{-1} \big)_{ij}$.

---

**Remarks on the formalization.**
- The point $t$ is required to lie in $\mathbb{T}^\kappa$ throughout (`ht : t ∈ kappa T`). This is needed so that the delta derivatives exist and the hypotheses apply.
- The unit conditions in (4) and (5) are stated as `IsUnit` in the matrix ring, which is the appropriate notion of invertibility for matrices here.
- The statement is a single conjunction of five clauses, and clauses (3) and (5) each contain two conjuncts.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

I checked each clause against Statement A. The sum and scalar rules match. The product rule forms (3a) and (3b) match (iii), with $B^\sigma(t)$ and $A^\sigma(t)$ written entrywise. The inverse forms (4a) and (4b) match (iv), with the same unit hypothesis. For the quotient, (5a) matches the first form of (v) directly. For (5b), $(AB^{-1})^\sigma = A^\sigma (B^\sigma)^{-1}$, so the second form of (v) matches. The hypotheses (differentiability on $\mathbb{T}^\kappa$, and the unit conditions on $BB^\sigma$ and $AA^\sigma$) also correspond.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem matrix_delta_derivative_operations
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A B : T.carrier → Matrix n n ℝ)
    (hA : IsMatrixDeltaDifferentiableOnKappa T A)
    (hB : IsMatrixDeltaDifferentiableOnKappa T B) :
    (∀ (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s + B s) i j) t
        (deltaDerivative T (fun s : T.carrier => A s i j) t (hA i j t ht) +
          deltaDerivative T (fun s : T.carrier => B s i j) t (hB i j t ht))) ∧
    (∀ (α : ℝ) (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (α • A s) i j) t
        (α * deltaDerivative T (fun s : T.carrier => A s i j) t (hA i j t ht))) ∧
    (∀ (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s * B s) i j) t
        ((∑ k : n,
            deltaDerivative T (fun s : T.carrier => A s i k) t (hA i k t ht) *
              B (T.sigma t) k j) +
          ∑ k : n,
            A t i k *
              deltaDerivative T (fun s : T.carrier => B s k j) t (hB k j t ht)) ∧
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s * B s) i j) t
        ((∑ k : n,
            A (T.sigma t) i k *
              deltaDerivative T (fun s : T.carrier => B s k j) t (hB k j t ht)) +
          ∑ k : n,
            deltaDerivative T (fun s : T.carrier => A s i k) t (hA i k t ht) *
              B t k j)) ∧
    (∀ (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsUnit (A t * A (T.sigma t)) →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s)⁻¹ i j) t
        (- ((A (T.sigma t))⁻¹ * matrixDeltaDerivative T A hA t ht * (A t)⁻¹) i j) ∧
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s)⁻¹ i j) t
        (- ((A t)⁻¹ * matrixDeltaDerivative T A hA t ht * (A (T.sigma t))⁻¹) i j)) ∧
    (∀ (i j : n) (t : T.carrier) (ht : t ∈ kappa T),
      IsUnit (B t * B (T.sigma t)) →
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s * (B s)⁻¹) i j) t
        (((matrixDeltaDerivative T A hA t ht -
            A t * (B t)⁻¹ * matrixDeltaDerivative T B hB t ht) *
          (B (T.sigma t))⁻¹) i j) ∧
      IsDeltaDifferentiableAt T
        (fun s : T.carrier => (A s * (B s)⁻¹) i j) t
        (((matrixDeltaDerivative T A hA t ht -
            (A (T.sigma t) * (B (T.sigma t))⁻¹) *
              matrixDeltaDerivative T B hB t ht) *
          (B t)⁻¹) i j)) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1037, col 8:
declaration uses `sorry`

warning at line -952, col 8:
declaration uses `sorry`

warning at line -929, col 8:
declaration uses `sorry`

warning at line -906, col 8:
declaration uses `sorry`

warning at line -777, col 8:
declaration uses `sorry`

warning at line -738, col 8:
declaration uses `sorry`

warning at line -722, col 8:
declaration uses `sorry`

warning at line -694, col 8:
declaration uses `sorry`

warning at line -645, col 8:
declaration uses `sorry`

warning at line -635, col 8:
declaration uses `sorry`

warning at line -621, col 8:
declaration uses `sorry`

warning at line -607, col 8:
declaration uses `sorry`

warning at line -549, col 8:
declaration uses `sorry`

warning at line -436, col 8:
declaration uses `sorry`

warning at line -419, col 8:
declaration uses `sorry`

warning at line -399, col 8:
declaration uses `sorry`

warning at line -372, col 8:
declaration uses `sorry`

warning at line -349, col 8:
declaration uses `sorry`

warning at line -269, col 8:
declaration uses `sorry`

warning at line -249, col 8:
declaration uses `sorry`

warning at line -205, col 8:
declaration uses `sorry`

warning at line -153, col 8:
declaration uses `sorry`

warning at line -135, col 8:
declaration uses `sorry`

warning at line -91, col 8:
declaration uses `sorry`

warning at line -66, col 8:
declaration uses `sorry`

warning at line -8, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`
```

</details>
