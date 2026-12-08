# 04 · arith_geom_quadraticForm_equivalent_diagonal

[← index](../README.md)

## Task (AutoformBench)

`Submission.lean`:

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/

import Mathlib
import Submission.Helpers

namespace Submission

theorem quadraticForm_equivalent_diagonal {K V : Type*} [Field K] [Invertible (2 : K)]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (Q : QuadraticForm K V) :
    ∃ w : Fin (Module.finrank K V) → K,
      QuadraticMap.Equivalent Q (QuadraticMap.weightedSumSquares K w) := by
  sorry

end Submission
```

`ChallengeDeps.lean`: not in the workspace.

## Comparison with the leaderboard

Leaderboard = AutoformBench's published DeepSeek V4.1 Flash run (`leaderboard_data/deepseek-v4.1-flash.csv`). It is not directly comparable: it used its own agent scaffold, tools, token budget and stopping policy, and source excerpts that our run did not see (not redistributed with the benchmark); its turns are agent turns, ours are compile-repair attempts; its cost prices cached input reads at the cached rate, ours prices all input as uncached (an upper bound).

| | ours | leaderboard |
|---|---|---|
| result | ✔ accepted | ✔ passed |
| stop / end reason | success | success |
| cost | $0.0033 | $0.092 |
| attempts (ours) / turns (leaderboard) | 1 | 35 |
| input tokens | 8726 | 2700989 (2578432 cached reads, 121472 cache writes) |
| output tokens | 599 | 33098 |
| context compactions | — | 0 |
| added code (lines) | — | 71 |

## Run (DeepSeek V4.1 Flash, E1 S2b loop at `lean_proof` level)

| field | value |
|---|---|
| grader verdict | **✔ accepted** |
| grader reason | ACCEPTED — proof passed Comparator and independent-kernel replay |
| status / stop reason | success / success |
| attempts | 1 |
| searches (dropped) | 3 (0) |
| tokens in / out | 8726 / 599 |
| cost (token-priced, upper bound) | $0.0033 |
| LLM seconds | 12.7 |

### Final Lean file

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


namespace Submission

theorem quadraticForm_equivalent_diagonal {K V : Type*} [Field K] [Invertible (2 : K)]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (Q : QuadraticForm K V) :
    ∃ w : Fin (Module.finrank K V) → K,
      QuadraticMap.Equivalent Q (QuadraticMap.weightedSumSquares K w) := by
  exact QuadraticForm.equivalent_weightedSumSquares Q

end Submission
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 3 |

<details>
<summary>attempt 1</summary>

```lean
/-
Copyright (c) Meta Platforms, Inc. and affiliates.

This source code is licensed under the CC BY-NC 4.0 license found in the
LICENSE file in the root directory of this source tree.
-/


namespace Submission

theorem quadraticForm_equivalent_diagonal {K V : Type*} [Field K] [Invertible (2 : K)]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (Q : QuadraticForm K V) :
    ∃ w : Fin (Module.finrank K V) → K,
      QuadraticMap.Equivalent Q (QuadraticMap.weightedSumSquares K w) := by
  exact QuadraticForm.equivalent_weightedSumSquares Q

end Submission
```

- leansearch `quadratic form over finite dimensional vector space equivalent to weighted sum of squares diagonalization` → `QuadraticMap.weightedSumSquares`, `QuadraticForm`, `QuadraticForm.isometryEquivSignWeightedSumSquares`, `QuadraticMap.basisRepr_eq_of_iIsOrtho`, `QuadraticForm.complex_equivalent`, `QuadraticForm.isometryEquivWeightedSumSquares`, `QuadraticMap.weightedSumSquares_apply`, `LinearMap.IsSymmetric.diagonalization`

- loogle `QuadraticMap.Equivalent _ (QuadraticMap.weightedSumSquares _ _)` → `QuadraticForm.equivalent_weightedSumSquares`, `QuadraticForm.equivalent_weightedSumSquares_units_of_nondegenerate'`, `QuadraticForm.equivalent_weightedSumSquares_of_isAlgClosed`, `QuadraticForm.finrank_radical_of_equiv_weightedSumSquares`, `QuadraticForm.equivalent_signType_weighted_sum_squared`, `QuadraticForm.equivalent_one_zero_neg_one_weighted_sum_squared`, `QuadraticForm.equivalent_one_neg_one_weighted_sum_squared`, `QuadraticForm.equivalent_sign_ne_zero_weighted_sum_squared`

- loogle `QuadraticForm.equivalent_weightedSumSquares` → `QuadraticForm.equivalent_weightedSumSquares`

</details>
