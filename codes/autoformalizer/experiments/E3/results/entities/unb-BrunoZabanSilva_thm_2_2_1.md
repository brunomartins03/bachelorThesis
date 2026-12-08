# unb-BrunoZabanSilva_thm_2_2_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra; source: mathpix) |
| type | theorem |
| dependency depth | 0 |
| PDF page / label / title | 39 / 2.2.1 / [Spe50] |
| section | 2.2 Concrete transitive self-similar representation of the infinite countable free abelian group |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✔ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✔** / ✔ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✔ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | — |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Every homomorphism $h: \mathbb{Z}^{\omega} \rightarrow \mathbb{Z}$ factors as $h^{\prime} \circ T_{k}$, for some finite $k$ and some $h^{\prime}: \mathbb{Z}^{k} \rightarrow \mathbb{Z}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
For a group $G$ and a cardinal $\mu$, $G^{\mu}$ denotes the direct product of $\mu$ copies of $G$, and $G^{(\mu)}$ denotes the direct sum.
The truncation homomorphism is $T_k:\mathbb{Z}^{\omega}\to\mathbb{Z}^{k}$, $(x_n)_{n\in\mathbb{N}}\mapsto (x_n)_{0\le n<k}$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | — |
| statement or proof depends on | — |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: The Specker/Baer–Specker theorem that every homomorphism from ℤ^ω to ℤ factors through a finite projection is a nontrivial result not present in Mathlib, and the listed closest declarations are only generic finiteness/free-module facts.

LeanSearch top hits: `Module.Finite.addMonoidHom`, `AddSubgroup.fg_iff_exists_fin_addMonoidHom`, `IsZGroup.of_surjective`, `ZMod.lift_comp_castAddHom`, `Module.Free.addMonoidHom`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00491 |

### Final Lean code

```lean
namespace OneRootedMRegularTree

/-- The truncation homomorphism `T_k : ℤ^ω → ℤ^k`,
`(x_n)_{n ∈ ℕ} ↦ (x_n)_{0 ≤ n < k}`. -/
def truncationHom (k : ℕ) : (ℕ → ℤ) →+ (Fin k → ℤ) where
  toFun x i := x i
  map_zero' := by
    ext i
    rfl
  map_add' := by
    intro x y
    ext i
    rfl

/-- Specker's theorem ([Spe50]): every homomorphism `h : ℤ^ω → ℤ` factors through
a finite truncation `T_k`, i.e. there exist `k : ℕ` and
`h' : ℤ^k → ℤ` such that `h = h' ∘ T_k`. -/
theorem specker_hom_factors_through_truncation (h : (ℕ → ℤ) →+ ℤ) :
    ∃ (k : ℕ) (h' : (Fin k → ℤ) →+ ℤ),
      h = h'.comp (truncationHom k) := by
  sorry

end OneRootedMRegularTree
```

### Judges

- CriticLean 32B: **✔** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
**Translation:**

Let $\mathbb{Z}^{\omega}$ denote the group of all sequences $x = (x_n)_{n \in \mathbb{N}}$ of integers, under coordinatewise addition. For each $k \in \mathbb{N}$, the truncation map $T_k : \mathbb{Z}^{\omega} \to \mathbb{Z}^k$ is given by
$$T_k(x) = (x_0, x_1, \ldots, x_{k-1}),$$
and it is an additive group homomorphism.

**Theorem (Specker).** Let $h : \mathbb{Z}^{\omega} \to \mathbb{Z}$ be a group homomorphism. Then there exist $k \in \mathbb{N}$ and a group homomorphism $h' : \mathbb{Z}^k \to \mathbb{Z}$ such that $h = h' \circ T_k$, that is, $h(x) = h'(x_0, \ldots, x_{k-1})$ for every $x \in \mathbb{Z}^{\omega}$.

**Notes on the formalization:**
- "Homomorphism" means additive group homomorphism (equivalently, $\mathbb{Z}$-linear map), as indicated by the `→+` type.
- The hypotheses are exactly: $h$ is an additive homomorphism from $\mathbb{Z}^{\omega}$ to $\mathbb{Z}$. No further assumptions are made.
- The existential allows $k = 0$, in which case $\mathbb{Z}^0$ is the trivial group and $h'$ must be zero.
- The `truncationHom` definition matches the above: `toFun x i := x i` sends a sequence to its first $k$ entries, indexed by `Fin k`, and the proofs of `map_zero'` and `map_add'` just check that this is coordinatewise, so it is a homomorphism.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Both statements say the same thing: every additive homomorphism $\mathbb{Z}^{\omega} \to \mathbb{Z}$ factors through a truncation $T_k$ for some finite $k$, via some homomorphism $h': \mathbb{Z}^k \to \mathbb{Z}$. Statement B only makes explicit what "homomorphism" means and spells out the truncation map, and the $k = 0$ case is covered by both.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✔ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace OneRootedMRegularTree

/-- The truncation homomorphism `T_k : ℤ^ω → ℤ^k`,
`(x_n)_{n ∈ ℕ} ↦ (x_n)_{0 ≤ n < k}`. -/
def truncationHom (k : ℕ) : (ℕ → ℤ) →+ (Fin k → ℤ) where
  toFun x i := x i
  map_zero' := by
    ext i
    rfl
  map_add' := by
    intro x y
    ext i
    rfl

/-- Specker's theorem ([Spe50]): every homomorphism `h : ℤ^ω → ℤ` factors through
a finite truncation `T_k`, i.e. there exist `k : ℕ` and
`h' : ℤ^k → ℤ` such that `h = h' ∘ T_k`. -/
theorem specker_hom_factors_through_truncation (h : (ℕ → ℤ) →+ ℤ) :
    ∃ (k : ℕ) (h' : (Fin k → ℤ) →+ ℤ),
      h = h'.comp (truncationHom k) := by
  sorry

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
warning at line -578, col 8:
declaration uses `sorry`

warning at line -535, col 8:
declaration uses `sorry`

warning at line -478, col 8:
declaration uses `sorry`

warning at line -451, col 7:
Variable name `y` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -428, col 8:
declaration uses `sorry`

warning at line -382, col 8:
declaration uses `sorry`

warning at line -218, col 8:
declaration uses `sorry`

warning at line -169, col 8:
declaration uses `sorry`

warning at line -142, col 8:
declaration uses `sorry`

warning at line -80, col 8:
declaration uses `sorry`

warning at line -61, col 8:
declaration uses `sorry`

warning at line -41, col 8:
declaration uses `sorry`

warning at line -26, col 8:
declaration uses `sorry`

warning at line -10, col 8:
declaration uses `sorry`

warning at line 18, col 8:
declaration uses `sorry`
```

</details>
