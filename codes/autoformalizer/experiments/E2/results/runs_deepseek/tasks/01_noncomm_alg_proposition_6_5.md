# 01 · noncomm_alg_proposition_6_5

[← index](../README.md)

## Task (AutoformBench)

`Submission.lean`:

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/

import ChallengeDeps
import Submission.Helpers

open Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5

universe u v

namespace Submission

theorem proposition_6_5 (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] :
    Nonempty (ProjectiveSurjection R M) := by
  sorry

end Submission
```

`ChallengeDeps.lean`:

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/

import Mathlib




















universe u v

namespace Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5











structure ProjectiveSurjection
    (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] where
  P : Type (max u v)
  [P_addCommGroup : AddCommGroup P]
  [P_module : Module R P]
  [P_projective : Module.Projective R P]
  quotientMap : P →ₗ[R] M
  quotientMap_surjective : Function.Surjective quotientMap

attribute [instance] ProjectiveSurjection.P_addCommGroup
attribute [instance] ProjectiveSurjection.P_module
attribute [instance] ProjectiveSurjection.P_projective



end Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5
```

## Comparison with the leaderboard

Leaderboard = AutoformBench's published DeepSeek V4.1 Flash run (`leaderboard_data/deepseek-v4.1-flash.csv`). It is not directly comparable: it used its own agent scaffold, tools, token budget and stopping policy, and source excerpts that our run did not see (not redistributed with the benchmark); its turns are agent turns, ours are compile-repair attempts; its cost prices cached input reads at the cached rate, ours prices all input as uncached (an upper bound).

| | ours | leaderboard |
|---|---|---|
| result | ✔ accepted | ✔ passed |
| stop / end reason | success | success |
| cost | $0.0106 | $0.0291 |
| attempts (ours) / turns (leaderboard) | 1 | 15 |
| input tokens | 21683 | 444741 (400960 cached reads, 43264 cache writes) |
| output tokens | 3382 | 11333 |
| context compactions | — | 0 |
| added code (lines) | — | 19 |

## Run (DeepSeek V4.1 Flash, E1 S2b loop at `lean_proof` level)

| field | value |
|---|---|
| grader verdict | **✔ accepted** |
| grader reason | ACCEPTED — proof passed Comparator and independent-kernel replay |
| status / stop reason | success / success |
| attempts | 1 |
| searches (dropped) | 8 (2) |
| tokens in / out | 21683 / 3382 |
| cost (token-priced, upper bound) | $0.0106 |
| LLM seconds | 46.9 |

### Final Lean file

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


open Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5

universe u v

namespace Submission

theorem proposition_6_5 (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] :
    Nonempty (ProjectiveSurjection R M) := by
  refine ⟨{
    P := M →₀ R
    P_projective := Module.Projective.of_basis Finsupp.basisSingleOne
    quotientMap := Finsupp.linearCombination R id
    quotientMap_surjective := Finsupp.linearCombination_id_surjective R M
  }⟩

end Submission
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 8 |

<details>
<summary>attempt 1</summary>

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


open Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5

universe u v

namespace Submission

theorem proposition_6_5 (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] :
    Nonempty (ProjectiveSurjection R M) := by
  refine ⟨{
    P := M →₀ R
    P_projective := Module.Projective.of_basis Finsupp.basisSingleOne
    quotientMap := Finsupp.linearCombination R id
    quotientMap_surjective := Finsupp.linearCombination_id_surjective R M
  }⟩

end Submission
```

- loogle `Module.Projective` → `Module.Projective`, `Module.Projective.of_free`, `Module.Projective.of_basis`, `Module.instProjectiveULift`, `Module.Projective.of_ulift`, `Module.instProjectiveShrink`, `Module.Projective.of_shrink`, `Module.Projective.directSum` (dropped 2)

- loogle `Module.Free, Module.Projective` → `Module.Projective.of_free`, `Module.Projective.iff_split`, `Module.Projective.iff_split'`

- leansearch `free module is projective` → `ModuleCat.instProjectiveObjFree`, `Module.Projective.of_free`, `ModuleCat.projective_of_free`, `Module.Projective`, `Rep.free_projective`, `Module.Projective.iff_split'`, `IsProjective.iff_projective`, `Module.Projective.of_basis`

- loogle `Finsupp.total` → (no hits) · error: unknown identifier 'Finsupp.total'

- loogle `Finsupp.total_surjective` → (no hits) · error: unknown identifier 'Finsupp.total_surjective'

- loogle `Module.Free (M →₀ R)` → (no hits) · error: Unknown identifier `M`

- leansearch `finsupp total linear map linear combination` → `LinearMap.map_finsupp_linearCombination`, `Finsupp.apply_linearCombination_id`, `Ideal.finsuppTotal_apply`, `Finsupp.lmapDomain_linearCombination`, `Ideal.finsuppTotal`, `Finsupp.linearCombination_eq_fintype_linearCombination`, `Finsupp.lcoeFun`, `Finsupp.linearCombination_linear_comp`

- leansearch `finsupp total is surjective if generating set` → `Finsupp.linearCombination_id_surjective`, `Finsupp.linearCombination_surjective`, `Finsupp.apply_surjective`, `Finsupp.mapDomain_surjective`, `Finsupp.mapRange_surjective`, `Finsupp.linearCombinationOn_range`, `span_range_eq_top_iff_surjective_finsuppLinearCombination`, `Finsupp.linearCombination_range`

</details>

## Discarded run: bug_autoimplicit (not counted)

Kept in `runs/bug_autoimplicit_runs_deepseek.jsonl`. Cause: the fast check did not set `autoImplicit = false` (the benchmark lakefile does), so it was too lenient on a missing `universe u v`. The task was rerun after both fixes; the run above is the counted one.

| field | value |
|---|---|
| grader verdict | **✘ rejected** |
| grader reason | REJECTED — submission failed to build or type-check |
| status / stop reason | success / success |
| attempts | 2 |
| searches (dropped) | 8 (1) |
| tokens in / out | 26852 / 7655 |
| cost (token-priced, upper bound) | $0.0000 |
| LLM seconds | 76.4 |

### Final Lean file

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


open Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5

namespace Submission

theorem proposition_6_5 (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] :
    Nonempty (ProjectiveSurjection R M) := by
  classical
  let P := M →₀ R
  let e : P →ₗ[R] M := Finsupp.linearCombination R id
  have he : Function.Surjective e := Finsupp.linearCombination_id_surjective R M
  exact ⟨{
    P := P
    P_addCommGroup := inferInstance
    P_module := inferInstance
    P_projective := Module.Projective.of_free
    quotientMap := e
    quotientMap_surjective := he
  }⟩

end Submission
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | a universe level named `u` has already been declared | 8 |
| 2 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


open Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5

universe u v

namespace Submission

theorem proposition_6_5 (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] :
    Nonempty (ProjectiveSurjection R M) := by
  classical
  let P := M →₀ R
  let e : P →ₗ[R] M := Finsupp.linearCombination R id
  have he : Function.Surjective e := Finsupp.linearCombination_id_surjective R M
  exact ⟨{
    P := P
    P_addCommGroup := inferInstance
    P_module := inferInstance
    P_projective := Module.Projective.of_free
    quotientMap := e
    quotientMap_surjective := he
  }⟩

end Submission
```

Compiler feedback sent back to the model:

```
error at line 11, col 9:
a universe level named `u` has already been declared
```

- loogle `Module.Projective R (α →₀ R)` → (no hits) · error: Unknown identifier `R`

- loogle `Finsupp.total` → (no hits) · error: unknown identifier 'Finsupp.total'

- loogle `Module.Projective.of_free` → `Module.Projective.of_free`, `Subspace.dualAnnihilator_dualAnnihilator_eq`, `LinearMap.trace_eq_contract'` (dropped 1)

- loogle `"Finsupp.total"` → (no hits)

- loogle `Finsupp, Module.Free` → `Module.Free.finsupp`, `Module.basisUnique_repr_eq_zero_iff`, `rank_finsupp'`, `rank_finsupp`, `Module.finrank_finsupp`, `MvPolynomial.instFree`, `Representation.free_asModule_free`, `LinearMap.minpoly_coeff_zero_of_injective`

- leansearch `free module on a type is projective` → `ModuleCat.instProjectiveObjFree`, `Module.Projective.of_free`, `ModuleCat.projective_of_free`, `Rep.free_projective`, `Module.Projective.iff_split'`, `Module.Projective.of_lifting_property''`, `Module.Projective.of_lifting_property`, `IsProjective.iff_projective`

- loogle `Finsupp.linearCombination` → `Finsupp.linearCombination`, `Finsupp.range_linearCombination`, `Finsupp.linearCombination_range`, `Finsupp.span_image_eq_map_linearCombination`, `Finsupp.linearCombination_id_surjective`, `Finsupp.span_eq_range_linearCombination`, `Finsupp.linearCombination_surjective`, `span_range_eq_top_iff_surjective_finsuppLinearCombination`

- loogle `(α →₀ R) →ₗ[R] M` → (no hits) · error: Unknown identifier `R`

</details>

<details>
<summary>attempt 2</summary>

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


open Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5

namespace Submission

theorem proposition_6_5 (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] :
    Nonempty (ProjectiveSurjection R M) := by
  classical
  let P := M →₀ R
  let e : P →ₗ[R] M := Finsupp.linearCombination R id
  have he : Function.Surjective e := Finsupp.linearCombination_id_surjective R M
  exact ⟨{
    P := P
    P_addCommGroup := inferInstance
    P_module := inferInstance
    P_projective := Module.Projective.of_free
    quotientMap := e
    quotientMap_surjective := he
  }⟩

end Submission
```

</details>

## Discarded run: bug_universe (not counted)

Kept in `runs/bug_universe_runs_deepseek.jsonl`. Cause: ChallengeDeps' `universe` lines leaked into the attempt, so the fast check was too lenient on a missing `universe u v`. The task was rerun after both fixes; the run above is the counted one.

| field | value |
|---|---|
| grader verdict | **✘ rejected** |
| grader reason | REJECTED — submission failed to build or type-check |
| status / stop reason | success / success |
| attempts | 2 |
| searches (dropped) | 8 (4) |
| tokens in / out | 24796 / 5145 |
| cost (token-priced, upper bound) | $0.0136 |
| LLM seconds | 49.8 |

### Final Lean file

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


open Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5

namespace Submission

theorem proposition_6_5 (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] :
    Nonempty (ProjectiveSurjection R M) := by
  classical
  let f : (M →₀ R) →ₗ[R] M := Finsupp.linearCombination R id
  have hf : Function.Surjective f :=
    Finsupp.linearCombination_id_surjective R M
  letI : Module.Free R (M →₀ R) := Module.Free.finsupp R R M
  letI : Module.Projective R (M →₀ R) := Module.Projective.of_free
  exact ⟨{
    P := M →₀ R
    quotientMap := f
    quotientMap_surjective := hf
  }⟩

end Submission
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | a universe level named `u` has already been declared | 6 |
| 2 | ✔ | ✘ | ✘ | — | 2 |

<details>
<summary>attempt 1</summary>

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


open Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5

universe u v

namespace Submission

theorem proposition_6_5 (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] :
    Nonempty (ProjectiveSurjection R M) := by
  classical
  let f : (M →₀ R) →ₗ[R] M := Finsupp.linearCombination R id
  have hf : Function.Surjective f :=
    Finsupp.linearCombination_id_surjective R M
  letI : Module.Free R (M →₀ R) := Module.Free.finsupp R R M
  letI : Module.Projective R (M →₀ R) := Module.Projective.of_free
  exact ⟨{
    P := M →₀ R
    quotientMap := f
    quotientMap_surjective := hf
  }⟩

end Submission
```

Compiler feedback sent back to the model:

```
error at line 11, col 9:
a universe level named `u` has already been declared
```

- leansearch `Finsupp total sum linear map surjective free module projective` → `Finsupp.linearCombination_id_surjective`, `Finsupp.linearCombination_surjective`, `ModuleCat.instProjectiveObjFree`, `LinearMap.splittingOfFinsuppSurjective`, `Function.Surjective.surjective_linearMapComp_left`, `LinearMap.range_eq_top`, `Finsupp.mapDomain_surjective`, `Module.Projective.of_free`

- loogle `Module.Projective R (M →₀ R)` → (no hits) · error: Unknown identifier `R`

- loogle `Finsupp.total` → (no hits) · error: unknown identifier 'Finsupp.total'

- loogle `Module.Free R (_ →₀ R)` → (no hits) · error: Unknown identifier `R`

- loogle `Finsupp.linearCombination_id_surjective` → `Finsupp.linearCombination_id_surjective`

- leansearch `Finsupp module free over coefficient ring instance` → `Module.Free.finsupp`, `Finsupp.module`, `Finsupp.pointwiseModule`, `LinearMap.CompatibleSMul.finsupp_cod`, `LinearMap.CompatibleSMul.finsupp_dom`, `Finsupp.moduleIsTorsionFree`, `Rep.free`, `ModuleCat.free` (dropped 1)

</details>

<details>
<summary>attempt 2</summary>

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


open Autoform_Noncommutative_Algebra_noncomm_alg_proposition_6_5

namespace Submission

theorem proposition_6_5 (R : Type u) [Ring R]
    (M : Type v) [AddCommGroup M] [Module R M] :
    Nonempty (ProjectiveSurjection R M) := by
  classical
  let f : (M →₀ R) →ₗ[R] M := Finsupp.linearCombination R id
  have hf : Function.Surjective f :=
    Finsupp.linearCombination_id_surjective R M
  letI : Module.Free R (M →₀ R) := Module.Free.finsupp R R M
  letI : Module.Projective R (M →₀ R) := Module.Projective.of_free
  exact ⟨{
    P := M →₀ R
    quotientMap := f
    quotientMap_surjective := hf
  }⟩

end Submission
```

- leansearch `the ring as a module over itself is free Module.Free R R` → `Module.Free.self`, `Module.Free.mk`, `Module.Free`, `Module.Free.of_basis`, `Module.free_def`, `Module.free_iff_set`, `Module.Free.of_subsingleton`, `Module.Free.linearMap`

- leansearch `Finsupp over a ring is an additive commutative group instance` → `MonoidAlgebra.addCommGroup`, `Finsupp.instAddGroup`, `Finsupp.instAddCommGroup`, `Finsupp.instAdd`, `Finsupp.instAddCommMonoid`, `Finsupp.instIsCancelAdd`, `instFiniteCarrier`, `Ring.toAddCommGroup` (dropped 3)

</details>
