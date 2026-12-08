# unb-AryelKathleenDeAraujoSilva_def_2_5_4

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 3 |
| PDF page / label / title | 71 / 2.5.4 / See [1, Definition 6] |
| section | 2.5 Remarks on other concepts of periodicity for general time scales |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✘ (extra hypothesis) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 0.75 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $\mathbb{T}$ be a time scale that is periodic in shifts $\delta_{ \pm}$with period $P$. We say that a real valued function $f$ defined on $\mathbb{T}^{*}$ is $\Delta$-periodic in shifts $\delta_{ \pm}$if there exists a $T \in[P, \infty)_{\mathbb{T}^{*}}$ such that

$$
(T, t) \in D_{ \pm} \text {for all } t \in \mathbb{T}^{*},
$$

the shifts $\delta_{ \pm}^{T}$ are $\Delta$-differentiable with rd-continuous derivatives and

$$
f\left(\delta_{ \pm}^{T}(t)\right) \delta_{ \pm}^{\Delta T}(t)=f(t)
$$

for all $t \in \mathbb{T}^{*}$, where

$$
\delta_{ \pm}^{T}(t):=\delta_{ \pm}(T, t) .
$$

The smallest number $T \in[P, \infty)_{\mathbb{T}^{*}}$ such that the definition holds is called the period of $f$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
A time scale, denoted by $\mathbb{T}$, is a closed and nonempty subset of the real numbers.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_2_5_1](unb-AryelKathleenDeAraujoSilva_def_2_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_5_3](unb-AryelKathleenDeAraujoSilva_def_2_5_3.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_2_5_1](unb-AryelKathleenDeAraujoSilva_def_2_5_1.md), [unb-AryelKathleenDeAraujoSilva_def_2_5_3](unb-AryelKathleenDeAraujoSilva_def_2_5_3.md), [unb-AryelKathleenDeAraujoSilva_def_1_2_1](unb-AryelKathleenDeAraujoSilva_def_1_2_1.md), [unb-AryelKathleenDeAraujoSilva_def_1_3_2](unb-AryelKathleenDeAraujoSilva_def_1_3_2.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has general periodic functions but no theory of time scales, shift operators δ±, or Δ-periodicity in shifts, so this specialized definition is not currently formalized or directly buildable from existing Mathlib.

LeanSearch top hits: `Function.Periodic`, `Function.Periodic.sub_zsmul_eq`, `Function.Periodic.funext`, `Function.Periodic.sub_eq`, `Function.Antiperiodic.sub_const`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.01230 |

### Final Lean code

```lean
namespace TimeScale

/-- The forward shift by a fixed amount `a`, i.e. the function `t ↦ δ₊(a, t)`. -/
def shiftPlusAt (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (a : T.carrier) :
    T.carrier → T.carrier :=
  fun t => B.deltaPlus a t

/-- The backward shift by a fixed amount `a`, i.e. the function `t ↦ δ₋(a, t)`. -/
def shiftMinusAt (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (a : T.carrier) :
    T.carrier → T.carrier :=
  fun t => B.deltaMinus a t

/-- A function has a Δ-derivative on a set `S`, and its total Δ-derivative is
rd-continuous. -/
def HasRdContinuousDeltaDerivativeOn (T : TimeScale) (S : Set T.carrier)
    (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier,
      t ∈ S → IsDeltaDifferentiableAt T f t (deltaDerivativeTotal T f t)) ∧
    IsRdContinuous T (deltaDerivativeTotal T f)

/-- `f` is Δ-periodic in shifts `δ±` with a specified admissible shift size
`a ∈ [P,∞)_{T*}`.  This is the existential body of Definition [1, Definition 6]:
both shifted functions `t ↦ δ₊(a,t)` and `t ↦ δ₋(a,t)` are Δ-differentiable
with rd-continuous derivatives, and satisfy
`f(δ±(a,t)) · δ±^{Δ}(a,t) = f(t)` on `T*`. -/
def IsDeltaPeriodicInShiftsWithShift (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (P : ℝ) (f : T.carrier → ℝ)
    (a : T.carrier) : Prop :=
  a ∈ B.baseSet ∧
    P ≤ (a : ℝ) ∧
    (∀ t : T.carrier, t ∈ B.baseSet →
      (a, t) ∈ shiftDomainPlus T B.baseSet B.initialPoint B.deltaPlus ∧
        (a, t) ∈ shiftDomainMinus T B.baseSet B.initialPoint B.deltaMinus) ∧
    HasRdContinuousDeltaDerivativeOn T B.baseSet
      (fun t => (shiftPlusAt T B a t : ℝ)) ∧
    HasRdContinuousDeltaDerivativeOn T B.baseSet
      (fun t => (shiftMinusAt T B a t : ℝ)) ∧
    (∀ t : T.carrier, t ∈ B.baseSet →
      f (shiftPlusAt T B a t) *
          deltaDerivativeTotal T (fun u => (shiftPlusAt T B a u : ℝ)) t = f t) ∧
    (∀ t : T.carrier, t ∈ B.baseSet →
      f (shiftMinusAt T B a t) *
          deltaDerivativeTotal T (fun u => (shiftMinusAt T B a u : ℝ)) t = f t)

/-- A real-valued function `f` on `T*` is Δ-periodic in shifts `δ±` with
period `P` if there exists an admissible shift size `a ∈ [P,∞)_{T*}` satisfying
the periodicity identities for both shifts. -/
def IsDeltaPeriodicInShifts (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (P : ℝ) (f : T.carrier → ℝ) : Prop :=
  ∃ a : T.carrier, IsDeltaPeriodicInShiftsWithShift T B P f a

/-- The period of a function that is Δ-periodic in shifts is the smallest
admissible shift size satisfying the defining conditions. -/
def IsDeltaPeriodInShifts (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (P : ℝ) (f : T.carrier → ℝ)
    (a : T.carrier) : Prop :=
  IsLeast {b : T.carrier | IsDeltaPeriodicInShiftsWithShift T B P f b} a

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: extra hypothesis

Lean back-translated to English by Haiku:

```markdown
## Setting and notation

Let $\mathbb{T}$ be a time scale, regarded as a linearly ordered carrier set (the Lean `T.carrier`), with the order $\le$ from `LinearOrder`. Let $B$ be a pair of backward/forward shift operators $\delta_+,\delta_-:\mathbb{T}\times\mathbb{T}\to\mathbb{T}$, together with:

- a base set $\mathbb{T}^*\subseteq\mathbb{T}$ (`B.baseSet`), and
- an initial point (`B.initialPoint`).

The domains `shiftDomainPlus` and `shiftDomainMinus` are the sets of pairs $(a,t)$ on which $\delta_+$ and $\delta_-$ are defined in the sense fixed by the initial point. For $f:\mathbb{T}\to\mathbb{R}$ and $t\in\mathbb{T}$, $f^{\Delta}(t)$ denotes the total Δ-derivative (`deltaDerivativeTotal`). A real number $P$ is given, and $f:\mathbb{T}\to\mathbb{R}$ is the function under study.

## Auxiliary definitions

**Fixed-$a$ shifts.** For $a\in\mathbb{T}$:
- `shiftPlusAt T B a` is the map $t\mapsto\delta_+(a,t)$.
- `shiftMinusAt T B a` is the map $t\mapsto\delta_-(a,t)$.

**Rd-continuous Δ-derivative on $S$.** For $S\subseteq\mathbb{T}$ and $f:\mathbb{T}\to\mathbb{R}$, `HasRdContinuousDeltaDerivativeOn T S f` holds iff:
1. for every $t\in S$, $f$ is Δ-differentiable at $t$ (`IsDeltaDifferentiableAt`), with derivative $f^{\Delta}(t)$; and
2. the function $t\mapsto f^{\Delta}(t)$ is rd-continuous on $\mathbb{T}$ (condition 2 refers to the whole of $\mathbb{T}$, not only to $S$).

## Main predicates

**`IsDeltaPeriodicInShiftsWithShift T B P f a`** holds iff all of the following hold:

1. $a\in\mathbb{T}^*$.
2. $P\le a$ (here $a$ is viewed as a real number via the coercion $\mathbb{T}\to\mathbb{R}$).
3. For every $t\in\mathbb{T}^*$, the pairs $(a,t)$ lie in both shift domains: $(a,t)\in\operatorname{dom}\delta_+$ and $(a,t)\in\operatorname{dom}\delta_-$.
4. The map $t\mapsto\delta_+(a,t)$ has an rd-continuous Δ-derivative on $\mathbb{T}^*$ (in the sense above).
5. The map $t\mapsto\delta_-(a,t)$ has an rd-continuous Δ-derivative on $\mathbb{T}^*$.
6. For every $t\in\mathbb{T}^*$,
$$f\big(\delta_+(a,t)\big)\cdot\frac{\Delta}{\Delta t}\,\delta_+(a,t)=f(t).$$
7. For every $t\in\mathbb{T}^*$,
$$f\big(\delta_-(a,t)\big)\cdot\frac{\Delta}{\Delta t}\,\delta_-(a,t)=f(t).$$

**`IsDeltaPeriodicInShifts T B P f`** holds iff there exists $a\in\mathbb{T}$ such that `IsDeltaPeriodicInShiftsWithShift T B P f a` holds. In other words, $f$ is Δ-periodic in shifts $\delta_\pm$ with period $P$ if there is an admissible shift size $a\in[P,\infty)_{\mathbb{T}^*}$ satisfying conditions 1–7.

**`IsDeltaPeriodInShifts T B P f a`** holds iff $a$ is the least element, with respect to the linear order $\le$ on $\mathbb{T}$, of the set
$$\{\,b\in\mathbb{T} \mid \text{`IsDeltaPeriodicInShiftsWithShift T B P f b`}\,\}.$$
Explicitly, this means:
- $a$ satisfies `IsDeltaPeriodicInShiftsWithShift T B P f a`, and
- for every $b\in\mathbb{T}$ satisfying `IsDeltaPeriodicInShiftsWithShift T B P f b`, we have $a\le b$.

---

**Summary.** `IsDeltaPeriodInShifts T B P f a` says that $a$ is an admissible shift size with $a\ge P$ on $\mathbb{T}^*$ for which both shifted maps $\delta_\pm(a,\cdot)$ are Δ-differentiable with rd-continuous derivatives and satisfy the identities $f(\delta_\pm(a,t))\,\delta_\pm^{\Delta}(a,t)=f(t)$ on $\mathbb{T}^*$. Moreover, $a$ is the smallest such shift size.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "extra hypothesis"}
```

The two statements differ mainly in the rd-continuity requirement. Statement B's `HasRdContinuousDeltaDerivativeOn` requires the Δ-derivative to be rd-continuous on all of $\mathbb{T}$, not just on $\mathbb{T}^*$, which is a stronger hypothesis than Statement A's. Statement B's "least element" formulation also presupposes that a minimum exists, whereas Statement A's "smallest $T$" does not state this, though this is a lesser concern.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- The forward shift by a fixed amount `a`, i.e. the function `t ↦ δ₊(a, t)`. -/
def shiftPlusAt (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (a : T.carrier) :
    T.carrier → T.carrier :=
  fun t => B.deltaPlus a t

/-- The backward shift by a fixed amount `a`, i.e. the function `t ↦ δ₋(a, t)`. -/
def shiftMinusAt (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (a : T.carrier) :
    T.carrier → T.carrier :=
  fun t => B.deltaMinus a t

/-- A function has a Δ-derivative on a set `S`, and its total Δ-derivative is
rd-continuous. -/
def HasRdContinuousDeltaDerivativeOn (T : TimeScale) (S : Set T.carrier)
    (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier,
      t ∈ S → IsDeltaDifferentiableAt T f t (deltaDerivativeTotal T f t)) ∧
    IsRdContinuous T (deltaDerivativeTotal T f)

/-- `f` is Δ-periodic in shifts `δ±` with a specified admissible shift size
`a ∈ [P,∞)_{T*}`.  This is the existential body of Definition [1, Definition 6]:
both shifted functions `t ↦ δ₊(a,t)` and `t ↦ δ₋(a,t)` are Δ-differentiable
with rd-continuous derivatives, and satisfy
`f(δ±(a,t)) · δ±^{Δ}(a,t) = f(t)` on `T*`. -/
def IsDeltaPeriodicInShiftsWithShift (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (P : ℝ) (f : T.carrier → ℝ)
    (a : T.carrier) : Prop :=
  a ∈ B.baseSet ∧
    P ≤ (a : ℝ) ∧
    (∀ t : T.carrier, t ∈ B.baseSet →
      (a, t) ∈ shiftDomainPlus T B.baseSet B.initialPoint B.deltaPlus ∧
        (a, t) ∈ shiftDomainMinus T B.baseSet B.initialPoint B.deltaMinus) ∧
    HasRdContinuousDeltaDerivativeOn T B.baseSet
      (fun t => (shiftPlusAt T B a t : ℝ)) ∧
    HasRdContinuousDeltaDerivativeOn T B.baseSet
      (fun t => (shiftMinusAt T B a t : ℝ)) ∧
    (∀ t : T.carrier, t ∈ B.baseSet →
      f (shiftPlusAt T B a t) *
          deltaDerivativeTotal T (fun u => (shiftPlusAt T B a u : ℝ)) t = f t) ∧
    (∀ t : T.carrier, t ∈ B.baseSet →
      f (shiftMinusAt T B a t) *
          deltaDerivativeTotal T (fun u => (shiftMinusAt T B a u : ℝ)) t = f t)

/-- A real-valued function `f` on `T*` is Δ-periodic in shifts `δ±` with
period `P` if there exists an admissible shift size `a ∈ [P,∞)_{T*}` satisfying
the periodicity identities for both shifts. -/
def IsDeltaPeriodicInShifts (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (P : ℝ) (f : T.carrier → ℝ) : Prop :=
  ∃ a : T.carrier, IsDeltaPeriodicInShiftsWithShift T B P f a

/-- The period of a function that is Δ-periodic in shifts is the smallest
admissible shift size satisfying the defining conditions. -/
def IsDeltaPeriodInShifts (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (P : ℝ) (f : T.carrier → ℝ)
    (a : T.carrier) : Prop :=
  IsLeast {b : T.carrier | IsDeltaPeriodicInShiftsWithShift T B P f b} a

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1924, col 8:
declaration uses `sorry`

warning at line -1839, col 8:
declaration uses `sorry`

warning at line -1816, col 8:
declaration uses `sorry`

warning at line -1793, col 8:
declaration uses `sorry`

warning at line -1664, col 8:
declaration uses `sorry`

warning at line -1625, col 8:
declaration uses `sorry`

warning at line -1609, col 8:
declaration uses `sorry`

warning at line -1581, col 8:
declaration uses `sorry`

warning at line -1532, col 8:
declaration uses `sorry`

warning at line -1522, col 8:
declaration uses `sorry`

warning at line -1508, col 8:
declaration uses `sorry`

warning at line -1494, col 8:
declaration uses `sorry`

warning at line -1436, col 8:
declaration uses `sorry`

warning at line -1323, col 8:
declaration uses `sorry`

warning at line -1306, col 8:
declaration uses `sorry`

warning at line -1286, col 8:
declaration uses `sorry`

warning at line -1259, col 8:
declaration uses `sorry`

warning at line -1236, col 8:
declaration uses `sorry`

warning at line -1156, col 8:
declaration uses `sorry`

warning at line -1136, col 8:
declaration uses `sorry`

warning at line -1092, col 8:
declaration uses `sorry`

warning at line -1040, col 8:
declaration uses `sorry`

warning at line -1022, col 8:
declaration uses `sorry`

warning at line -978, col 8:
declaration uses `sorry`

warning at line -953, col 8:
declaration uses `sorry`

warning at line -895, col 8:
declaration uses `sorry`

warning at line -883, col 8:
declaration uses `sorry`

warning at line -807, col 8:
declaration uses `sorry`

warning at line -743, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -729, col 8:
declaration uses `sorry`

warning at line -679, col 8:
declaration uses `sorry`

warning at line -637, col 8:
declaration uses `sorry`

warning at line -587, col 8:
declaration uses `sorry`

warning at line -522, col 8:
declaration uses `sorry`

warning at line -506, col 8:
declaration uses `sorry`

warning at line -490, col 8:
declaration uses `sorry`

warning at line -466, col 8:
declaration uses `sorry`

warning at line -446, col 8:
declaration uses `sorry`

warning at line -423, col 8:
declaration uses `sorry`

warning at line -386, col 8:
declaration uses `sorry`

warning at line -374, col 8:
declaration uses `sorry`

warning at line -357, col 8:
declaration uses `sorry`

warning at line -340, col 8:
declaration uses `sorry`

warning at line -321, col 8:
declaration uses `sorry`

warning at line -307, col 8:
declaration uses `sorry`

warning at line -287, col 8:
declaration uses `sorry`

warning at line -270, col 8:
declaration uses `sorry`

warning at line -248, col 8:
declaration uses `sorry`

warning at line -220, col 8:
declaration uses `sorry`

warning at line -196, col 8:
declaration uses `sorry`

warning at line -75, col 8:
declaration uses `sorry`
```

</details>
