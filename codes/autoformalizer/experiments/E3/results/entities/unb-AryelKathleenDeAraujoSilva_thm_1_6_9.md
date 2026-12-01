# unb-AryelKathleenDeAraujoSilva_thm_1_6_9

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 7 |
| PDF page / label / title | 54 / 1.6.9 / See [2, Theorem 5.21] |
| section | 1.6 Regressive Matrices |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✔ (other) |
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
If $A, B \in \mathcal{R}$ are matrix-valued functions on $\mathbb{T}$, then

\begin{itemize}
  \item[(i)] $e_{0}(t, s) \equiv I$ and $e_{A}(t, t) \equiv I$;
  \item[(ii)] $e_{A}(\sigma(t), s)=(I+\mu(t) A(t)) e_{A}(t, s)$;
  \item[(iii)] $e_{A}^{-1}(t, s)=e_{\ominus A^{*}}(t, s)$;
  \item[(iv)] $e_{A}(t, s)=e_{A}^{-1}(s, t)=e_{\ominus A^{*}}(s, t)$;
  \item[(v)] $e_{A}(t, s) e_{A}(s, r)=e_{A}(t, r)$;
  \item[(vi)] $e_{A}(t, s) e_{B}(t, s)=e_{A \oplus B}(t, s)$ if $e_{A}(t, s)$ and $B(t)$ commute.
\end{itemize}
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, i.e. a closed and nonempty subset of $\mathbb{R}$.
$\mu(t)=\sigma(t)-t$ is the graininess function.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_6](unb-AryelKathleenDeAraujoSilva_def_1_6_6.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_1_1](unb-AryelKathleenDeAraujoSilva_def_1_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_6](unb-AryelKathleenDeAraujoSilva_def_1_6_6.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has matrix exponential results but lacks the time-scale/dynamic-equations framework needed to define the delta exponential e_A and its properties.

LeanSearch top hits: `Matrix.exp_add_of_commute`, `Matrix.exp_sum_of_commute`, `Matrix.exp_conjTranspose`, `Matrix.IsHermitian.instContinuousFunctionalCalculus`, `Matrix.exp_units_conj`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.02652 |

### Final Lean code

```lean
namespace TimeScale

theorem matrix_exponential_properties
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A B : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n) (hB : B ∈ R_rd_matrix T n) :
    let h0 : (fun _ : T.carrier => (0 : Matrix n n ℝ)) ∈ R_rd_matrix T n := by
      sorry
    let hNegAstar :
        matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)) ∈
          R_rd_matrix T n := by
      sorry
    let hPlus : matrixCirclePlus T A B ∈ R_rd_matrix T n := by
      sorry
    (∀ t s : T.carrier,
      matrixExponential T (fun _ : T.carrier => (0 : Matrix n n ℝ)) h0 s t =
        (1 : Matrix n n ℝ)) ∧
    (∀ t : T.carrier,
      matrixExponential T A hA t t = (1 : Matrix n n ℝ)) ∧
    (∀ t s : T.carrier,
      matrixExponential T A hA s (T.sigma t) =
        ((1 : Matrix n n ℝ) + T.mu t • A t) * matrixExponential T A hA s t) ∧
    (∀ t s : T.carrier,
      (matrixExponential T A hA s t)⁻¹ =
        matrixExponential T
          (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
          hNegAstar s t) ∧
    (∀ t s : T.carrier,
      matrixExponential T A hA s t =
          (matrixExponential T A hA t s)⁻¹ ∧
        matrixExponential T A hA s t =
          matrixExponential T
            (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
            hNegAstar t s) ∧
    (∀ t s r : T.carrier,
      matrixExponential T A hA s t * matrixExponential T A hA r s =
        matrixExponential T A hA r t) ∧
    (∀ t s : T.carrier,
      matrixExponential T A hA s t * B t = B t * matrixExponential T A hA s t →
        matrixExponential T A hA s t * matrixExponential T B hB s t =
          matrixExponential T (matrixCirclePlus T A B) hPlus s t) := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Translation

**Setting and notation.** Let $\mathbb{T}$ be a time scale with carrier set $T.\mathrm{carrier}$, forward jump operator $\sigma = T.\mathrm{sigma}$, and graininess $\mu = T.\mathrm{mu}$, where $\mu(t) = \sigma(t) - t$. Let $n$ be a finite index type with decidable equality, and let $\mathbb{R}^{n\times n}$ denote real $n\times n$ matrices (`Matrix n n ℝ`).

Let $A, B : \mathbb{T} \to \mathbb{R}^{n\times n}$ be matrix-valued functions on $\mathbb{T}$ that belong to the class $\mathcal{R}^{\mathrm{rd}}_{n}(\mathbb{T})$ (`R_rd_matrix T n`), which is the class of regressive matrix-valued functions on $\mathbb{T}$ as defined in the surrounding development. The hypotheses are $hA : A \in \mathcal{R}^{\mathrm{rd}}_n(\mathbb{T})$ and $hB : B \in \mathcal{R}^{\mathrm{rd}}_n(\mathbb{T})$.

**Auxiliary objects.**
- $0$ denotes the constant zero function $t \mapsto 0_{n\times n}$ on $\mathbb{T}$.
- For $A$, write $A^{\mathsf T}$ for the function $u \mapsto (A(u))^{\mathsf T}$, the pointwise transpose.
- $\ominus^\ast$ denotes `matrixCircleNeg T`, the circle-minus negation operation on matrix-valued functions on $\mathbb{T}$. The function $\ominus^\ast A^{\mathsf T}$ is `matrixCircleNeg T (fun u => Matrix.transpose (A u))`.
- $A \oplus B$ denotes `matrixCirclePlus T A B`, the circle-plus sum of $A$ and $B$.
- $E_A(s,t)$ denotes `matrixExponential T A hA s t`, the matrix exponential of $A$ on $\mathbb{T}$, with the argument order exactly as in the Lean code. Similarly, $E_B(s,t)$ is `matrixExponential T B hB s t`, and $E_{\ominus^\ast A^{\mathsf T}}(s,t)$ is `matrixExponential T (matrixCircleNeg T ...) hNegAstar s t`.

**Membership witnesses.** The `let` bindings $h0$, $hNegAstar$, and $hPlus$ are proofs that, respectively, the zero function, $\ominus^\ast A^{\mathsf T}$, and $A \oplus B$ belong to $\mathcal{R}^{\mathrm{rd}}_n(\mathbb{T})$. They are needed so that the exponentials of these functions are well defined. The statement asserts these membership facts as part of its setup, and the claims below are made with respect to these proofs.

**Claim.** The following seven properties hold, with $t, s, r$ ranging over $T.\mathrm{carrier}$:

1. **Zero function:** $E_0(s,t) = I$ for all $s, t \in \mathbb{T}$.

2. **Diagonal:** $E_A(t,t) = I$ for all $t \in \mathbb{T}$.

3. **Jump rule:** $E_A(s,\sigma(t)) = \bigl(I + \mu(t)\,A(t)\bigr)\,E_A(s,t)$ for all $s, t \in \mathbb{T}$. Here $\mu(t)\,A(t)$ is scalar multiplication of the matrix $A(t)$ by the real number $\mu(t)$.

4. **Inverse via adjoint:** $\bigl(E_A(s,t)\bigr)^{-1} = E_{\ominus^\ast A^{\mathsf T}}(s,t)$ for all $s, t \in \mathbb{T}$.

5. **Reciprocity:** for all $s, t \in \mathbb{T}$,
$$E_A(s,t) = \bigl(E_A(t,s)\bigr)^{-1} \quad\text{and}\quad E_A(s,t) = E_{\ominus^\ast A^{\mathsf T}}(t,s).$$

6. **Chain rule (multiplicativity):** $E_A(s,t)\,E_A(r,s) = E_A(r,t)$ for all $s, t, r \in \mathbb{T}$.

7. **Product rule under commutation:** for all $s, t \in \mathbb{T}$, if
$$E_A(s,t)\,B(t) = B(t)\,E_A(s,t),$$
then
$$E_A(s,t)\,E_B(s,t) = E_{A\oplus B}(s,t).$$

The conjunction of these seven statements is the full conclusion. The proof obligations for the three `sorry` placeholders (the membership proofs) are not part of the claim, which is stated relative to them.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "other"}
```

The seven properties in Statement B match Statement A once the Lean argument order is read as $E_A(x,y) = e_A(y,x)$. Under that reading each item lines up: the jump rule, the inverse and reciprocity identities, the chain rule (where $E_A(s,t)E_A(r,s) = e_A(t,s)e_A(s,r) = e_A(t,r) = E_A(r,t)$), and the commutation-based product rule. The hypotheses and the conclusions are the same. The argument order is not stated explicitly in the Lean text, so this depends on that reading, and I have assumed it.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 5 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem matrix_exponential_properties
    (T : TimeScale) {n : Type*} [Fintype n] [DecidableEq n]
    (A B : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n) (hB : B ∈ R_rd_matrix T n) :
    let h0 : (fun _ : T.carrier => (0 : Matrix n n ℝ)) ∈ R_rd_matrix T n := by
      sorry
    let hNegAstar :
        matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)) ∈
          R_rd_matrix T n := by
      sorry
    let hPlus : matrixCirclePlus T A B ∈ R_rd_matrix T n := by
      sorry
    (∀ t s : T.carrier,
      matrixExponential T (fun _ : T.carrier => (0 : Matrix n n ℝ)) h0 s t =
        (1 : Matrix n n ℝ)) ∧
    (∀ t : T.carrier,
      matrixExponential T A hA t t = (1 : Matrix n n ℝ)) ∧
    (∀ t s : T.carrier,
      matrixExponential T A hA s (T.sigma t) =
        ((1 : Matrix n n ℝ) + T.mu t • A t) * matrixExponential T A hA s t) ∧
    (∀ t s : T.carrier,
      (matrixExponential T A hA s t)⁻¹ =
        matrixExponential T
          (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
          hNegAstar s t) ∧
    (∀ t s : T.carrier,
      matrixExponential T A hA s t =
          (matrixExponential T A hA t s)⁻¹ ∧
        matrixExponential T A hA s t =
          matrixExponential T
            (matrixCircleNeg T (fun u : T.carrier => Matrix.transpose (A u)))
            hNegAstar t s) ∧
    (∀ t s r : T.carrier,
      matrixExponential T A hA s t * matrixExponential T A hA r s =
        matrixExponential T A hA r t) ∧
    (∀ t s : T.carrier,
      matrixExponential T A hA s t * B t = B t * matrixExponential T A hA s t →
        matrixExponential T A hA s t * matrixExponential T B hB s t =
          matrixExponential T (matrixCirclePlus T A B) hPlus s t) := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1191, col 8:
declaration uses `sorry`

warning at line -1106, col 8:
declaration uses `sorry`

warning at line -1083, col 8:
declaration uses `sorry`

warning at line -1060, col 8:
declaration uses `sorry`

warning at line -931, col 8:
declaration uses `sorry`

warning at line -892, col 8:
declaration uses `sorry`

warning at line -876, col 8:
declaration uses `sorry`

warning at line -848, col 8:
declaration uses `sorry`

warning at line -799, col 8:
declaration uses `sorry`

warning at line -789, col 8:
declaration uses `sorry`

warning at line -775, col 8:
declaration uses `sorry`

warning at line -761, col 8:
declaration uses `sorry`

warning at line -703, col 8:
declaration uses `sorry`

warning at line -590, col 8:
declaration uses `sorry`

warning at line -573, col 8:
declaration uses `sorry`

warning at line -553, col 8:
declaration uses `sorry`

warning at line -526, col 8:
declaration uses `sorry`

warning at line -503, col 8:
declaration uses `sorry`

warning at line -423, col 8:
declaration uses `sorry`

warning at line -403, col 8:
declaration uses `sorry`

warning at line -359, col 8:
declaration uses `sorry`

warning at line -307, col 8:
declaration uses `sorry`

warning at line -289, col 8:
declaration uses `sorry`

warning at line -245, col 8:
declaration uses `sorry`

warning at line -220, col 8:
declaration uses `sorry`

warning at line -162, col 8:
declaration uses `sorry`

warning at line -150, col 8:
declaration uses `sorry`

warning at line -74, col 8:
declaration uses `sorry`

warning at line -10, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line 3, col 8:
declaration uses `sorry`
```

- loogle `IsRegressiveMatrix` → (no hits) · error: unknown identifier 'IsRegressiveMatrix'

- loogle `matrixCirclePlus` → (no hits) · error: unknown identifier 'matrixCirclePlus'

- loogle `matrixExponential` → (no hits) · error: unknown identifier 'matrixExponential'

- loogle `Matrix.transpose` → `Matrix.transpose`, `Matrix.transpose_involutive`, `Matrix.transpose_injective`, `Matrix.transpose_apply`, `Matrix.transpose_transpose`, `Matrix.col_def`, `Matrix.col_transpose`, `Matrix.row_transpose`

- leansearch `matrix transpose notation` → `Matrix.transpose`, `Matrix.vec`, `Matrix.col`, `DMatrix.transpose`, `Matrix.col_apply`, `Matrix.transpose_apply`, `CStarMatrix.transpose`, `CStarMatrix.transpose_apply` (dropped 4)

</details>
