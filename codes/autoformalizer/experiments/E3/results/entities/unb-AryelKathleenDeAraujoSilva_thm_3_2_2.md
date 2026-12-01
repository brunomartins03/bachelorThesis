# unb-AryelKathleenDeAraujoSilva_thm_3_2_2

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | theorem |
| dependency depth | 10 |
| PDF page / label / title | 76 / 3.2.2 / — |
| section | 3.2 Floquet Theory |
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
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | 0.45454545454545453 |

## Informal statement

```latex
Suppose $\Phi: \mathbb{T} \rightarrow \mathbb{R}^{n \times n}$ is a fundamental matrix for equation (3.1). Define the matrix-valued function $\Psi: \mathbb{T} \rightarrow \mathbb{R}^{n \times n}$ by

\begin{equation*}
\Psi(t):=\nu^{\Delta}(t) \Phi(\nu(t)), \text { for all } t \in \mathbb{T} . \tag{3.6}
\end{equation*}

Then $\Psi$ is also a fundamental matrix of (3.1). Futhermore, there exist a regressive matrix-valued function $B$ and an $\omega$-periodic matrix-valued function $P: \mathbb{T} \rightarrow \mathbb{R}^{n \times n}$ such that

\begin{equation*}
\Phi(t)=P(t) e_{B}\left(t, t_{0}\right), \text { for all } t \in \mathbb{T} . \tag{3.7}
\end{equation*}
```

## Informal proof

```latex
We have

$$
\begin{aligned}
\Psi^{\Delta}(t) & =\nu^{\Delta \Delta}(t) \Phi(\nu(t))+\nu^{\Delta}(t) \Phi^{\Delta}(\nu(t)) \nu^{\Delta \sigma}(t) \\
& =\left[\nu^{\Delta \Delta}(t)+\nu^{\Delta}(t) \nu^{\Delta \sigma}(t) A(\nu(t))\right] \Phi(\nu(t)) \\
& \stackrel{(2.19)}{=}) \nu^{\Delta}(t) A(t) \Phi(\nu(t)) \\
& \stackrel{(3.4)}{=} A(t) \Psi(t)
\end{aligned}
$$

Then, $\Psi$ is a fundamental matrix of (2.19). Futhermore, define the nonsingular constant matrix $C$ by

$$
C:=\Phi^{-1}\left(t_{0}\right) \Psi\left(t_{0}\right) .
$$

Hence, the function $D: \mathbb{T} \rightarrow \mathbb{R}^{n \times n}$ defined by

$$
D(t)=\Psi(t)-\Phi(t) C, \text { for all } t \in \mathbb{T}
$$

satisfies $D\left(t_{0}\right)=0$ and

$$
\begin{aligned}
D^{\Delta}(t) & =\Psi^{\Delta}(t)-\Phi^{\Delta}(t) C \\
& =A(t) \Psi(t)-A(t) \Phi(t) C \\
& =A(t) D(t) .
\end{aligned}
$$

It implies that

$$
\Psi(t)=\Phi(t) C, \text { for all } t \in \mathbb{T} .
$$

Thus by Theorem 3.1.2, there exists an $\omega$-periodic and regressive matrix-valued function $B$ such that

$$
e_{B}\left(\nu\left(t_{0}\right), t_{0}\right)=C
$$

Defining the matrix-valued function $P: \mathbb{T} \rightarrow \mathbb{R}^{n \times n}$ by

$$
P(t):=\Phi(t) e_{B}^{-1}\left(t, t_{0}\right), t \in \mathbb{T} .
$$

we get that $P$ is a nonsingular matrix-valued function on $\mathbb{T}$. Using (3.1), (3.7) and (3.4), we obtain

$$
\begin{aligned}
\nu^{\Delta}(t) P(\nu(t)) & =\nu^{\Delta}(t)\left[\Phi(\nu(t)) e_{B}^{-1}\left(\nu(t), t_{0}\right)\right] \\
& =\Psi(t) e_{B}^{-1}\left(\nu(t), t_{0}\right) \\
& =\Phi(t) C e_{B}\left(t_{0}, \nu(t)\right) \\
& =\Phi(t) C e_{B}\left(t_{0}, \nu\left(t_{0}\right)\right) e_{B}\left(\nu\left(t_{0}\right), \nu(t)\right) \\
& =\Phi(t) e_{B}\left(\nu\left(t_{0}\right), t_{0}\right) e_{B}\left(t_{0}, \nu\left(t_{0}\right)\right) e_{B}\left(\nu\left(t_{0}\right), \nu(t)\right) \\
& =\Phi(t) e_{B}\left(\nu\left(t_{0}\right), \nu(t)\right) \\
& =\Phi(t) e_{B}\left(t_{0}, t\right) \\
& =P(t)
\end{aligned}
$$

for all $t \in \mathbb{T}$, i.e., $P$ is $\omega$-periodic, proving the desired result.
```

## Notation (from Stage A)

```latex
\(\mathbb{T}\) denotes an isolated time scale in Chapter 3.
Equation (3.1) is the Floquet isolated equation \(x^{\Delta}(t)=A(t)x(t)\), with \(A\) an \(\omega\)-periodic regressive matrix function.
A matrix-valued function \(\Phi\) is a fundamental matrix of (3.1) if it solves (3.1) and is nonsingular for all \(t\in\mathbb{T}\).
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_4](unb-AryelKathleenDeAraujoSilva_def_1_6_4.md), [unb-AryelKathleenDeAraujoSilva_def_1_6_7](unb-AryelKathleenDeAraujoSilva_def_1_6_7.md), [unb-AryelKathleenDeAraujoSilva_def_2_1_1](unb-AryelKathleenDeAraujoSilva_def_2_1_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_2_1](unb-AryelKathleenDeAraujoSilva_def_2_2_1.md), [unb-AryelKathleenDeAraujoSilva_thm_3_1_2](unb-AryelKathleenDeAraujoSilva_thm_3_1_2.md), [unb-AryelKathleenDeAraujoSilva_lem_2_1_4](unb-AryelKathleenDeAraujoSilva_lem_2_1_4.md), [unb-AryelKathleenDeAraujoSilva_lem_2_4_2](unb-AryelKathleenDeAraujoSilva_lem_2_4_2.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_3](unb-AryelKathleenDeAraujoSilva_thm_1_6_3.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_5](unb-AryelKathleenDeAraujoSilva_thm_1_6_5.md), [unb-AryelKathleenDeAraujoSilva_thm_1_6_9](unb-AryelKathleenDeAraujoSilva_thm_1_6_9.md) |
| explicit references in the text | [unb-AryelKathleenDeAraujoSilva_thm_3_1_2](unb-AryelKathleenDeAraujoSilva_thm_3_1_2.md) |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The statement depends on time-scale calculus notions such as delta derivatives, regressive matrices, and the time-scale exponential, which are not developed in Mathlib.

LeanSearch top hits: `Function.Periodic`, `Matrix.of`, `Matrix.ofLinearEquiv`, `Matrix.reindex`, `Matrix.ofAddEquiv`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00921 |

### Final Lean code

```lean
namespace TimeScale

/-- Floquet theory for isolated time scales: if `Φ` is a fundamental matrix for
`x^Δ(t) = A(t) x(t)`, where `A` is an `ω`-periodic regressive matrix function,
then `Ψ(t) = ν^Δ(t) Φ(ν(t))` is again a fundamental matrix, and `Φ` admits the
factorization `Φ(t) = P(t) e_B(t, t₀)` with `B` regressive and `P` `ω`-periodic. -/
theorem floquet_fundamental_matrix_iteratedShift_and_factorization
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) :
    let Ψ : T.carrier → Matrix n n ℝ :=
      fun t => (T.mu (iteratedShift T ω t) / T.mu t) • Φ (iteratedShift T ω t)
    (∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t))) ∧
    ∃ B : T.carrier → Matrix n n ℝ,
      ∃ hB : B ∈ R_rd_matrix T n,
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0 := by
  sorry

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Mathematical statement

Let $\mathbb{T}$ be a time scale, with graininess $\mu$ and $\mathbb{T}^\kappa$ denoting $\mathbb{T}$ with its maximal point removed if it has one. Let $\omega \in \mathbb{N}$, and let $n$ be a finite index type with decidable equality, so $\mathrm{Matrix}\ n\ n\ \mathbb{R}$ is the space of real $n \times n$ matrices. Write $\iota_\omega := \texttt{iteratedShift } \mathbb{T}\ \omega$ for the $\omega$-fold shift map on $\mathbb{T}$.

**Hypotheses.** Let $A, \Phi : \mathbb{T} \to \mathbb{R}^{n\times n}$ and $t_0 \in \mathbb{T}$ be such that:

1. $A \in \texttt{R\_rd\_matrix}\ \mathbb{T}\ n$, i.e. $A$ is a regressive, rd-continuous matrix function on $\mathbb{T}$.
2. Each entry $A_{ij}$ is $\omega$-periodic on $\mathbb{T}$ (in the sense of `IsOmegaPeriodic`), for all $i, j \in n$.
3. $\Phi$ is delta-differentiable on $\mathbb{T}^\kappa$ (`IsMatrixDeltaDifferentiableOnKappa`).
4. For every $t \in \mathbb{T}^\kappa$, $\Phi^\Delta(t) = A(t)\,\Phi(t)$.
5. For every $t \in \mathbb{T}$, $\Phi(t)$ is invertible (`IsUnit`).

**Conclusion.** Define
$$
\Psi(t) := \frac{\mu(\iota_\omega(t))}{\mu(t)}\, \Phi(\iota_\omega(t)), \qquad t \in \mathbb{T}.
$$
Then both of the following hold.

**(a)** $\Psi$ is a fundamental matrix for the same system:
- $\Psi$ is delta-differentiable on $\mathbb{T}^\kappa$;
- $\Psi^\Delta(t) = A(t)\,\Psi(t)$ for all $t \in \mathbb{T}^\kappa$;
- $\Psi(t)$ is invertible for all $t \in \mathbb{T}$.

**(b)** There exist a matrix function $B : \mathbb{T} \to \mathbb{R}^{n\times n}$ and a matrix function $P : \mathbb{T} \to \mathbb{R}^{n\times n}$ such that:
- $B$ is regressive and rd-continuous ($B \in \texttt{R\_rd\_matrix}\ \mathbb{T}\ n$);
- every entry $B_{ij}$ is $\omega$-periodic;
- every entry $P_{ij}$ is $\omega$-periodic;
- for all $t \in \mathbb{T}$,
$$
\Phi(t) = P(t)\, e_B(t, t_0),
$$
where $e_B(\cdot, t_0)$ is the matrix exponential of $B$ based at $t_0$ (`matrixExponential T B hB · t0`).

## Notes on the translation

- The Lean statement has the form $(\exists\, \hat\Psi, \ldots) \wedge (\exists\, B, \ldots)$, so (a) and (b) are independent conclusions, and the existential witness for differentiability of $\Psi$ is part of (a).
- The docstring describes $\Psi$ as $\nu^\Delta(t)\,\Phi(\nu(t))$, which matches the formula above with $\nu$ corresponding to the $\omega$-fold shift $\iota_\omega$. The exact form of $\mu$-ratio used is the one in the Lean `let` binding, which I have followed.
- I have not added or dropped any hypothesis. The notions "regressive", "rd-continuous", "$\omega$-periodic", and "matrix exponential" are the ones defined in the surrounding Lean library, and I have described them only at the level of their names, since their precise definitions are not shown here.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

Statement B is not equivalent to Statement A, and the mismatch is that B asserts more. Statement A says only that $B$ is regressive and $P$ is $\omega$-periodic. Statement B additionally requires $B$ to be rd-continuous with $\omega$-periodic entries. It also writes $\Psi$ with the $\mu$-ratio $\mu(\iota_\omega(t))/\mu(t)$ in place of $\nu^\Delta(t)$, which is only equivalent if that identity holds for the shift. The hypotheses are also spelled out explicitly in B, while A leaves them implicit in equation (3.1).
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- Floquet theory for isolated time scales: if `Φ` is a fundamental matrix for
`x^Δ(t) = A(t) x(t)`, where `A` is an `ω`-periodic regressive matrix function,
then `Ψ(t) = ν^Δ(t) Φ(ν(t))` is again a fundamental matrix, and `Φ` admits the
factorization `Φ(t) = P(t) e_B(t, t₀)` with `B` regressive and `P` `ω`-periodic. -/
theorem floquet_fundamental_matrix_iteratedShift_and_factorization
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) :
    let Ψ : T.carrier → Matrix n n ℝ :=
      fun t => (T.mu (iteratedShift T ω t) / T.mu t) • Φ (iteratedShift T ω t)
    (∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t))) ∧
    ∃ B : T.carrier → Matrix n n ℝ,
      ∃ hB : B ∈ R_rd_matrix T n,
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0 := by
  sorry

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -2048, col 8:
declaration uses `sorry`

warning at line -1963, col 8:
declaration uses `sorry`

warning at line -1940, col 8:
declaration uses `sorry`

warning at line -1917, col 8:
declaration uses `sorry`

warning at line -1788, col 8:
declaration uses `sorry`

warning at line -1749, col 8:
declaration uses `sorry`

warning at line -1733, col 8:
declaration uses `sorry`

warning at line -1705, col 8:
declaration uses `sorry`

warning at line -1656, col 8:
declaration uses `sorry`

warning at line -1646, col 8:
declaration uses `sorry`

warning at line -1632, col 8:
declaration uses `sorry`

warning at line -1618, col 8:
declaration uses `sorry`

warning at line -1560, col 8:
declaration uses `sorry`

warning at line -1447, col 8:
declaration uses `sorry`

warning at line -1430, col 8:
declaration uses `sorry`

warning at line -1410, col 8:
declaration uses `sorry`

warning at line -1383, col 8:
declaration uses `sorry`

warning at line -1360, col 8:
declaration uses `sorry`

warning at line -1280, col 8:
declaration uses `sorry`

warning at line -1260, col 8:
declaration uses `sorry`

warning at line -1216, col 8:
declaration uses `sorry`

warning at line -1164, col 8:
declaration uses `sorry`

warning at line -1146, col 8:
declaration uses `sorry`

warning at line -1102, col 8:
declaration uses `sorry`

warning at line -1077, col 8:
declaration uses `sorry`

warning at line -1019, col 8:
declaration uses `sorry`

warning at line -1007, col 8:
declaration uses `sorry`

warning at line -931, col 8:
declaration uses `sorry`

warning at line -867, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -853, col 8:
declaration uses `sorry`

warning at line -803, col 8:
declaration uses `sorry`

warning at line -761, col 8:
declaration uses `sorry`

warning at line -711, col 8:
declaration uses `sorry`

warning at line -646, col 8:
declaration uses `sorry`

warning at line -630, col 8:
declaration uses `sorry`

warning at line -614, col 8:
declaration uses `sorry`

warning at line -590, col 8:
declaration uses `sorry`

warning at line -570, col 8:
declaration uses `sorry`

warning at line -547, col 8:
declaration uses `sorry`

warning at line -510, col 8:
declaration uses `sorry`

warning at line -498, col 8:
declaration uses `sorry`

warning at line -481, col 8:
declaration uses `sorry`

warning at line -464, col 8:
declaration uses `sorry`

warning at line -445, col 8:
declaration uses `sorry`

warning at line -431, col 8:
declaration uses `sorry`

warning at line -411, col 8:
declaration uses `sorry`

warning at line -394, col 8:
declaration uses `sorry`

warning at line -372, col 8:
declaration uses `sorry`

warning at line -344, col 8:
declaration uses `sorry`

warning at line -320, col 8:
declaration uses `sorry`

warning at line -199, col 8:
declaration uses `sorry`

warning at line -54, col 8:
declaration uses `sorry`

warning at line -37, col 8:
declaration uses `sorry`

warning at line -18, col 8:
declaration uses `sorry`

warning at line 7, col 8:
declaration uses `sorry`
```

</details>

## Proof (have-skeleton + goals)

| field | value |
|---|---|
| outcome, main run | **Partial Structural** |
| outcome, with the finish pass | **Partial Structural** |
| outcome as logged by the run (before reassembly) | Partial Structural |
| goals extracted / solved | 1 / 0 |
| goals not extracted | 0 |
| goals skipped (budget) | 6 |
| cost (skeleton + goals) | $0.17366 |

### Skeleton

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01536 |

```lean
namespace TimeScale

theorem floquet_fundamental_matrix_iteratedShift_and_factorization
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) :
    let Ψ : T.carrier → Matrix n n ℝ :=
      fun t => (T.mu (iteratedShift T ω t) / T.mu t) • Φ (iteratedShift T ω t)
    (∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t))) ∧
    ∃ B : T.carrier → Matrix n n ℝ,
      ∃ hB : B ∈ R_rd_matrix T n,
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0 := by
  let Ψ : T.carrier → Matrix n n ℝ :=
    fun t => (T.mu (iteratedShift T ω t) / T.mu t) • Φ (iteratedShift T ω t)
  change (∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t))) ∧
    ∃ B : T.carrier → Matrix n n ℝ,
      ∃ hB : B ∈ R_rd_matrix T n,
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0

  have hΨdiff : IsMatrixDeltaDifferentiableOnKappa T Ψ := by
    sorry
  have hΨsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Ψ hΨdiff t ht = A t * Ψ t := by
    sorry
  have hΨinv : ∀ t : T.carrier, IsUnit (Ψ t) := by
    sorry
  have hΨfund : ∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t)) := by
    sorry

  have hPsi_eq_Phi_mul_C :
      ∃ C : Matrix n n ℝ, IsUnit C ∧
        ∀ t : T.carrier, Ψ t = Φ t * C := by
    sorry

  have hB_exists : ∀ C : Matrix n n ℝ, IsUnit C →
      ∃ B : T.carrier → Matrix n n ℝ,
        ∃ hB : B ∈ R_rd_matrix T n,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
          matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
    sorry

  have hP_exists :
      ∀ (C : Matrix n n ℝ) (B : T.carrier → Matrix n n ℝ)
        (hB : B ∈ R_rd_matrix T n),
        IsUnit C →
        (∀ t : T.carrier, Ψ t = Φ t * C) →
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) →
        matrixExponential T B hB (iteratedShift T ω t0) t0 = C →
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0 := by
    sorry

  rcases hPsi_eq_Phi_mul_C with ⟨C, hCunit, hPsiC⟩
  rcases hB_exists C hCunit with ⟨B, hB, hBper, hBexp⟩
  rcases hP_exists C B hB hCunit hPsiC hBper hBexp with ⟨P, hPper, hPfac⟩
  exact ⟨hΨfund, ⟨B, hB, hBper, P, hPper, hPfac⟩⟩

end TimeScale
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

theorem floquet_fundamental_matrix_iteratedShift_and_factorization
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) :
    let Ψ : T.carrier → Matrix n n ℝ :=
      fun t => (T.mu (iteratedShift T ω t) / T.mu t) • Φ (iteratedShift T ω t)
    (∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t))) ∧
    ∃ B : T.carrier → Matrix n n ℝ,
      ∃ hB : B ∈ R_rd_matrix T n,
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0 := by
  let Ψ : T.carrier → Matrix n n ℝ :=
    fun t => (T.mu (iteratedShift T ω t) / T.mu t) • Φ (iteratedShift T ω t)
  change (∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t))) ∧
    ∃ B : T.carrier → Matrix n n ℝ,
      ∃ hB : B ∈ R_rd_matrix T n,
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0

  have hΨdiff : IsMatrixDeltaDifferentiableOnKappa T Ψ := by
    sorry
  have hΨsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Ψ hΨdiff t ht = A t * Ψ t := by
    sorry
  have hΨinv : ∀ t : T.carrier, IsUnit (Ψ t) := by
    sorry
  have hΨfund : ∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t)) := by
    sorry

  have hPsi_eq_Phi_mul_C :
      ∃ C : Matrix n n ℝ, IsUnit C ∧
        ∀ t : T.carrier, Ψ t = Φ t * C := by
    sorry

  have hB_exists : ∀ C : Matrix n n ℝ, IsUnit C →
      ∃ B : T.carrier → Matrix n n ℝ,
        ∃ hB : B ∈ R_rd_matrix T n,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
          matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
    sorry

  have hP_exists :
      ∀ (C : Matrix n n ℝ) (B : T.carrier → Matrix n n ℝ)
        (hB : B ∈ R_rd_matrix T n),
        IsUnit C →
        (∀ t : T.carrier, Ψ t = Φ t * C) →
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) →
        matrixExponential T B hB (iteratedShift T ω t0) t0 = C →
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0 := by
    sorry

  rcases hPsi_eq_Phi_mul_C with ⟨C, hCunit, hPsiC⟩
  rcases hB_exists C hCunit with ⟨B, hB, hBper, hBexp⟩
  rcases hP_exists C B hB hCunit hPsiC hBper hBexp with ⟨P, hPper, hPfac⟩
  exact ⟨hΨfund, ⟨B, hB, hBper, P, hPper, hPfac⟩⟩

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -2050, col 8:
declaration uses `sorry`

warning at line -1965, col 8:
declaration uses `sorry`

warning at line -1942, col 8:
declaration uses `sorry`

warning at line -1919, col 8:
declaration uses `sorry`

warning at line -1790, col 8:
declaration uses `sorry`

warning at line -1751, col 8:
declaration uses `sorry`

warning at line -1735, col 8:
declaration uses `sorry`

warning at line -1707, col 8:
declaration uses `sorry`

warning at line -1658, col 8:
declaration uses `sorry`

warning at line -1648, col 8:
declaration uses `sorry`

warning at line -1634, col 8:
declaration uses `sorry`

warning at line -1620, col 8:
declaration uses `sorry`

warning at line -1562, col 8:
declaration uses `sorry`

warning at line -1449, col 8:
declaration uses `sorry`

warning at line -1432, col 8:
declaration uses `sorry`

warning at line -1412, col 8:
declaration uses `sorry`

warning at line -1385, col 8:
declaration uses `sorry`

warning at line -1362, col 8:
declaration uses `sorry`

warning at line -1282, col 8:
declaration uses `sorry`

warning at line -1262, col 8:
declaration uses `sorry`

warning at line -1218, col 8:
declaration uses `sorry`

warning at line -1166, col 8:
declaration uses `sorry`

warning at line -1148, col 8:
declaration uses `sorry`

warning at line -1104, col 8:
declaration uses `sorry`

warning at line -1079, col 8:
declaration uses `sorry`

warning at line -1021, col 8:
declaration uses `sorry`

warning at line -1009, col 8:
declaration uses `sorry`

warning at line -933, col 8:
declaration uses `sorry`

warning at line -869, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -855, col 8:
declaration uses `sorry`

warning at line -805, col 8:
declaration uses `sorry`

warning at line -763, col 8:
declaration uses `sorry`

warning at line -713, col 8:
declaration uses `sorry`

warning at line -648, col 8:
declaration uses `sorry`

warning at line -632, col 8:
declaration uses `sorry`

warning at line -616, col 8:
declaration uses `sorry`

warning at line -592, col 8:
declaration uses `sorry`

warning at line -572, col 8:
declaration uses `sorry`

warning at line -549, col 8:
declaration uses `sorry`

warning at line -512, col 8:
declaration uses `sorry`

warning at line -500, col 8:
declaration uses `sorry`

warning at line -483, col 8:
declaration uses `sorry`

warning at line -466, col 8:
declaration uses `sorry`

warning at line -447, col 8:
declaration uses `sorry`

warning at line -433, col 8:
declaration uses `sorry`

warning at line -413, col 8:
declaration uses `sorry`

warning at line -396, col 8:
declaration uses `sorry`

warning at line -374, col 8:
declaration uses `sorry`

warning at line -346, col 8:
declaration uses `sorry`

warning at line -322, col 8:
declaration uses `sorry`

warning at line -201, col 8:
declaration uses `sorry`

warning at line -56, col 8:
declaration uses `sorry`

warning at line -39, col 8:
declaration uses `sorry`

warning at line -20, col 8:
declaration uses `sorry`

warning at line 3, col 8:
declaration uses `sorry`

warning at line 3, col 8:
The namespace `TimeScale` is duplicated in the declaration `TimeScale.TimeScale.floquet_fundamental_matrix_iteratedShift_and_factorization`.

Note: This linter can be disabled with `set_option linter.dupNamespace false`
```

</details>

### Goals (main run)

#### Goal 1 · failed

```lean
theorem floquet_fundamental_matrix_iteratedShift_and_factorization_goal_1
  (T : TimeScale) (ω : ℕ) {n : Type u_1} [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ : ↑T.carrier → Matrix n n ℝ)
  (hA : A ∈ T.R_rd_matrix n) (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j)
  (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) :
  let Ψ := fun t => (T.mu (T.iteratedShift ω t) / T.mu t) • Φ (T.iteratedShift ω t);
  T.IsMatrixDeltaDifferentiableOnKappa Ψ := by
  sorry
```

| field | value |
|---|---|
| status / stop reason | failed / budget |
| attempts | 4 |
| cost | $0.15830 |

<details>
<summary>final code</summary>

```lean
theorem floquet_fundamental_matrix_iteratedShift_and_factorization_goal_1
  (T : TimeScale) (ω : ℕ) {n : Type u_1} [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ : ↑T.carrier → Matrix n n ℝ)
  (hA : A ∈ T.R_rd_matrix n) (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j)
  (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) :
  let Ψ := fun t => (T.mu (T.iteratedShift ω t) / T.mu t) • Φ (T.iteratedShift ω t);
  T.IsMatrixDeltaDifferentiableOnKappa Ψ := by
  dsimp only
  exact isMatrixDeltaDifferentiableOnKappa_smul_iteratedShift T ω Φ hΦ
```

</details>

##### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | unsolved goals | 4 |
| 2 | ✘ | ✘ | ✘ | `exact?` could not close the goal. Try `apply?` to see partial suggestions. | 0 |
| 3 | ✘ | ✘ | ✘ | Unknown constant `TimeScale.IsMatrixDeltaDifferentiableOnKappa.smul_iteratedShift` | 0 |
| 4 | ✘ | ✘ | ✘ | Unknown identifier `isMatrixDeltaDifferentiableOnKappa_smul_iteratedShift` | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem floquet_fundamental_matrix_iteratedShift_and_factorization_goal_1
  (T : TimeScale) (ω : ℕ) {n : Type u_1} [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ : ↑T.carrier → Matrix n n ℝ)
  (hA : A ∈ T.R_rd_matrix n) (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j)
  (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) :
  let Ψ := fun t => (T.mu (T.iteratedShift ω t) / T.mu t) • Φ (T.iteratedShift ω t);
  T.IsMatrixDeltaDifferentiableOnKappa Ψ := by
  dsimp only
  first
  | exact hΦ.smul_iteratedShift
  | exact IsMatrixDeltaDifferentiableOnKappa.smul_iteratedShift hΦ
  | exact matrixDeltaDifferentiableOnKappa_smul_iteratedShift hΦ
  | exact IsMatrixDeltaDifferentiableOnKappa.smul_comp_iteratedShift hΦ
  | exact matrixDeltaDifferentiableOnKappa_smul_comp_iteratedShift hΦ
  | exact IsMatrixDeltaDifferentiableOnKappa.comp_iteratedShift_smul hΦ
  | exact matrixDeltaDifferentiableOnKappa_comp_iteratedShift_smul hΦ
  | exact hΦ.smul_comp_iteratedShift
  | exact hΦ.comp_iteratedShift_smul
  | exact hΦ.iteratedShift_smul
  | exact IsMatrixDeltaDifferentiableOnKappa.smul_iteratedShift T ω hΦ
  | exact matrixDeltaDifferentiableOnKappa_smul_iteratedShift T ω hΦ
  | exact IsMatrixDeltaDifferentiableOnKappa.smul_iteratedShift T hΦ
  | exact matrixDeltaDifferentiableOnKappa_smul_iteratedShift T hΦ
  | exact IsMatrixDeltaDifferentiableOnKappa.smul_iteratedShift (T := T) (ω := ω) hΦ
  | exact matrixDeltaDifferentiableOnKappa_smul_iteratedShift (T := T) (ω := ω) hΦ
  | exact IsMatrixDeltaDifferentiableOnKappa.comp_iteratedShift hΦ
  | exact matrixDeltaDifferentiableOnKappa_comp_iteratedShift hΦ
  | exact hΦ.comp_iteratedShift
  | exact hΦ.iteratedShift
  | exact IsMatrixDeltaDifferentiableOnKappa.smul hΦ (by
      intro t ht
      exact iteratedShift_deltaDerivative T ω t ht)
  | trivial
  | simp [IsMatrixDeltaDifferentiableOnKappa]
  | aesop
  | exact?
```

Compiler feedback sent back to the model:

```
error at line 8, col 44:
unsolved goals
T : TimeScale
ω : ℕ
n : Type u_1
inst : Fintype n
inst_1 : DecidableEq n
A Φ : ↑T.carrier → Matrix n n ℝ
hA : A ∈ T.R_rd_matrix n
hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j
hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ
hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t
hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)
⊢ ∀ (i j : n), T.IsDeltaDifferentiableOnKappa fun t => T.mu (T.iteratedShift ω t) / T.mu t * Φ (T.iteratedShift ω t) i j
```

- loogle `IsMatrixDeltaDifferentiableOnKappa` → (no hits) · error: unknown identifier 'IsMatrixDeltaDifferentiableOnKappa'

- loogle `matrixDeltaDerivative` → (no hits) · error: unknown identifier 'matrixDeltaDerivative'

- leansearch `IsMatrixDeltaDifferentiableOnKappa` → `hasDerivAt_single`, `deriv_single`, `DifferentiableAt`, `Differentiable`, `ContinuousAffineMap.differentiable`, `AffineMap.differentiable`, `differentiable_id`, `AffineMap.differentiableOn`

- leansearch `Floquet fundamental matrix iterated shift factorization` → `iteratedDeriv_comp_sub_const`, `fwdDiff_aux.shiftₗ`, `fwdDiff_aux.shiftₗ_pow_apply`, `Real.iteratedDeriv_fourierIntegral`, `Real.iteratedFDeriv_fourier`, `Fourier.fourierIntegral_comp_add_right`, `VectorFourier.fourierIntegral_iteratedFDeriv`, `FormalMultilinearSeries.coeff_iterate_fslope`

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem floquet_fundamental_matrix_iteratedShift_and_factorization_goal_1
  (T : TimeScale) (ω : ℕ) {n : Type u_1} [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ : ↑T.carrier → Matrix n n ℝ)
  (hA : A ∈ T.R_rd_matrix n) (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j)
  (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) :
  let Ψ := fun t => (T.mu (T.iteratedShift ω t) / T.mu t) • Φ (T.iteratedShift ω t);
  T.IsMatrixDeltaDifferentiableOnKappa Ψ := by
  dsimp only
  exact?
```

Compiler feedback sent back to the model:

```
error at line 10, col 2:
`exact?` could not close the goal. Try `apply?` to see partial suggestions.
```

</details>

<details>
<summary>attempt 3</summary>

```lean
theorem floquet_fundamental_matrix_iteratedShift_and_factorization_goal_1
  (T : TimeScale) (ω : ℕ) {n : Type u_1} [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ : ↑T.carrier → Matrix n n ℝ)
  (hA : A ∈ T.R_rd_matrix n) (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j)
  (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) :
  let Ψ := fun t => (T.mu (T.iteratedShift ω t) / T.mu t) • Φ (T.iteratedShift ω t);
  T.IsMatrixDeltaDifferentiableOnKappa Ψ := by
  dsimp only
  exact IsMatrixDeltaDifferentiableOnKappa.smul_iteratedShift T ω A Φ hΦ hΦsol
```

Compiler feedback sent back to the model:

```
error at line 10, col 8:
Unknown constant `TimeScale.IsMatrixDeltaDifferentiableOnKappa.smul_iteratedShift`
```

</details>

<details>
<summary>attempt 4</summary>

```lean
theorem floquet_fundamental_matrix_iteratedShift_and_factorization_goal_1
  (T : TimeScale) (ω : ℕ) {n : Type u_1} [inst : Fintype n] [inst_1 : DecidableEq n] (A Φ : ↑T.carrier → Matrix n n ℝ)
  (hA : A ∈ T.R_rd_matrix n) (hAper : ∀ (i j : n), T.IsOmegaPeriodic ω fun t => A t i j)
  (hΦ : T.IsMatrixDeltaDifferentiableOnKappa Φ)
  (hΦsol : ∀ (t : ↑T.carrier) (ht : t ∈ T.kappa), T.matrixDeltaDerivative Φ hΦ t ht = A t * Φ t)
  (hΦinv : ∀ (t : ↑T.carrier), IsUnit (Φ t)) :
  let Ψ := fun t => (T.mu (T.iteratedShift ω t) / T.mu t) • Φ (T.iteratedShift ω t);
  T.IsMatrixDeltaDifferentiableOnKappa Ψ := by
  dsimp only
  exact isMatrixDeltaDifferentiableOnKappa_smul_iteratedShift T ω Φ hΦ
```

Compiler feedback sent back to the model:

```
error at line 10, col 8:
Unknown identifier `isMatrixDeltaDifferentiableOnKappa_smul_iteratedShift`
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
theorem floquet_fundamental_matrix_iteratedShift_and_factorization
    (T : TimeScale) (ω : ℕ) {n : Type*} [Fintype n] [DecidableEq n]
    (A Φ : T.carrier → Matrix n n ℝ)
    (hA : A ∈ R_rd_matrix T n)
    (hAper : ∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => A t i j))
    (hΦ : IsMatrixDeltaDifferentiableOnKappa T Φ)
    (hΦsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Φ hΦ t ht = A t * Φ t)
    (hΦinv : ∀ t : T.carrier, IsUnit (Φ t))
    (t0 : T.carrier) :
    let Ψ : T.carrier → Matrix n n ℝ :=
      fun t => (T.mu (iteratedShift T ω t) / T.mu t) • Φ (iteratedShift T ω t)
    (∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t))) ∧
    ∃ B : T.carrier → Matrix n n ℝ,
      ∃ hB : B ∈ R_rd_matrix T n,
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0 := by
  let Ψ : T.carrier → Matrix n n ℝ :=
    fun t => (T.mu (iteratedShift T ω t) / T.mu t) • Φ (iteratedShift T ω t)
  change (∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t))) ∧
    ∃ B : T.carrier → Matrix n n ℝ,
      ∃ hB : B ∈ R_rd_matrix T n,
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0

  have hΨdiff : IsMatrixDeltaDifferentiableOnKappa T Ψ := by
    sorry
  have hΨsol : ∀ (t : T.carrier) (ht : t ∈ kappa T),
      matrixDeltaDerivative T Ψ hΨdiff t ht = A t * Ψ t := by
    sorry
  have hΨinv : ∀ t : T.carrier, IsUnit (Ψ t) := by
    sorry
  have hΨfund : ∃ hΨ : IsMatrixDeltaDifferentiableOnKappa T Ψ,
      (∀ (t : T.carrier) (ht : t ∈ kappa T),
        matrixDeltaDerivative T Ψ hΨ t ht = A t * Ψ t) ∧
      (∀ t : T.carrier, IsUnit (Ψ t)) := by
    sorry

  have hPsi_eq_Phi_mul_C :
      ∃ C : Matrix n n ℝ, IsUnit C ∧
        ∀ t : T.carrier, Ψ t = Φ t * C := by
    sorry

  have hB_exists : ∀ C : Matrix n n ℝ, IsUnit C →
      ∃ B : T.carrier → Matrix n n ℝ,
        ∃ hB : B ∈ R_rd_matrix T n,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) ∧
          matrixExponential T B hB (iteratedShift T ω t0) t0 = C := by
    sorry

  have hP_exists :
      ∀ (C : Matrix n n ℝ) (B : T.carrier → Matrix n n ℝ)
        (hB : B ∈ R_rd_matrix T n),
        IsUnit C →
        (∀ t : T.carrier, Ψ t = Φ t * C) →
        (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => B t i j)) →
        matrixExponential T B hB (iteratedShift T ω t0) t0 = C →
        ∃ P : T.carrier → Matrix n n ℝ,
          (∀ i j : n, IsOmegaPeriodic T ω (fun t : T.carrier => P t i j)) ∧
          ∀ t : T.carrier,
            Φ t = P t * matrixExponential T B hB t t0 := by
    sorry

  rcases hPsi_eq_Phi_mul_C with ⟨C, hCunit, hPsiC⟩
  rcases hB_exists C hCunit with ⟨B, hB, hBper, hBexp⟩
  rcases hP_exists C B hB hCunit hPsiC hBper hBexp with ⟨P, hPper, hPfac⟩
  exact ⟨hΨfund, ⟨B, hB, hBper, P, hPper, hPfac⟩⟩

#print axioms floquet_fundamental_matrix_iteratedShift_and_factorization
```

</details>

The finish pass did not touch this entity; its reassembly in `runs/proofs_assembled.jsonl` equals the one above except for Lean timing.
