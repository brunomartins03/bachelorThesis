# unb-AryelKathleenDeAraujoSilva_def_2_5_3

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 1 |
| PDF page / label / title | 70 / 2.5.3 / See [1, Definition 4] |
| section | 2.5 Remarks on other concepts of periodicity for general time scales |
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
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | 1.0 |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $\mathbb{T}$ be a time scale with the shift operators $\delta_{ \pm}$ associated with the initial point $t_{0} \in \mathbb{T}^{*}$. The time scale $\mathbb{T}$ is said to be periodic in shifts $\delta_{ \pm}$if there exists a $p \in\left(t_{0}, \infty\right)_{\mathbb{T}^{*}}$ such that $(p, t) \in D_{ \pm}$for all $t \in \mathbb{T}^{*}$. Futhermore, if

$$
P:=\inf \left\{p \in\left(t_{0}, \infty\right)_{\mathbb{T}^{*}}:(p, t) \in D_{ \pm} \text {for all } t \in \mathbb{T}^{*}\right\} \neq t_{0},
$$

then $P$ is called the period of the time scale $\mathbb{T}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, a closed and nonempty subset of the real numbers.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | [unb-AryelKathleenDeAraujoSilva_def_2_5_1](unb-AryelKathleenDeAraujoSilva_def_2_5_1.md) |
| statement or proof depends on | [unb-AryelKathleenDeAraujoSilva_def_2_5_1](unb-AryelKathleenDeAraujoSilva_def_2_5_1.md) |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib has generic periodicity notions but no theory of time scales, shift operators, or domains D± needed to formalize periodic time scales.

LeanSearch top hits: `Function.Periodic`, `Function.Periodic.sub_const`, `List.HasPeriod`, `Function.IsPeriodicPt`, `Function.Periodic.const_add`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00863 |

### Final Lean code

```lean
namespace TimeScale

/-- The set of admissible periods for a time scale with shift operators `δ_±`:
the numbers `p ∈ (t₀,∞)_{T*}` such that `(p,t) ∈ D_+` and `(p,t) ∈ D_-`
for every `t ∈ T*`. -/
def shiftPeriodSet (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) : Set T.carrier :=
  {p | p ∈ B.baseSet ∧ B.initialPoint < p ∧
    ∀ t : T.carrier, t ∈ B.baseSet →
      (p, t) ∈ shiftDomainPlus T B.baseSet B.initialPoint B.deltaPlus ∧
      (p, t) ∈ shiftDomainMinus T B.baseSet B.initialPoint B.deltaMinus}

/-- A time scale is periodic in shifts `δ_±` if there exists an admissible
period `p ∈ (t₀,∞)_{T*}`. -/
def PeriodicInShifts (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) : Prop :=
  (shiftPeriodSet T B).Nonempty

/-- The period `P` of a time scale periodic in shifts is the infimum of the
set of admissible periods. -/
noncomputable def shiftPeriod (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) : ℝ :=
  sInf ((fun p : T.carrier => (p : ℝ)) '' shiftPeriodSet T B)

/-- `P` is called the period of a time scale periodic in shifts if it is the
infimum of the admissible periods and is not equal to the initial point `t₀`. -/
def IsShiftPeriod (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (P : ℝ) : Prop :=
  P = shiftPeriod T B ∧ P ≠ (B.initialPoint : ℝ)

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✘**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Translation

Let $T$ be a time scale whose carrier $T^\*$ carries a linear order. Let $B$ be a pair of backward and forward shift operators on $T$, with base set $B_{\text{base}} \subseteq T^\*$, initial point $t_0 := B.\text{initialPoint} \in T^\*$, shift operators $\delta_+ := B.\text{deltaPlus}$ and $\delta_- := B.\text{deltaMinus}$, and shift domains $D_+ := \text{shiftDomainPlus}$ and $D_- := \text{shiftDomainMinus}$.

**Admissible periods.** The set of admissible periods is

$$
\mathcal{P}(T,B) := \Big\{\, p \in T^\* \;\Big|\; p \in B_{\text{base}},\ t_0 < p,\ \text{and}\ \forall t \in B_{\text{base}}:\ (p,t) \in D_+ \ \text{and}\ (p,t) \in D_- \,\Big\}.
$$

**Periodicity in shifts.** $T$ is periodic in the shifts $\delta_\pm$ (with respect to $B$) if

$$
\mathcal{P}(T,B) \neq \varnothing,
$$

that is, there exists $p \in (t_0,\infty)_{T^\*}$ with $p \in B_{\text{base}}$ and $(p,t) \in D_+ \cap D_-$ for every $t \in B_{\text{base}}$.

**Shift period.** The real number $P_B := \text{shiftPeriod}(T,B)$ is

$$
P_B := \inf\{\, (p : \mathbb{R}) \;:\; p \in \mathcal{P}(T,B) \,\} = \inf\, \iota(\mathcal{P}(T,B)) \subseteq \mathbb{R},
$$

where $\iota : T^\* \to \mathbb{R}$ is the coercion $p \mapsto (p:\mathbb{R})$, and $\inf$ is the infimum in $\mathbb{R}$ (Lean's `sInf`).

**Shift period predicate.** For $P \in \mathbb{R}$, $\text{IsShiftPeriod}(T,B,P)$ holds if and only if

$$
P = P_B \quad\text{and}\quad P \neq (t_0 : \mathbb{R}).
$$

## Remarks on the translation

- The names `B.baseSet`, `B.initialPoint`, `B.deltaPlus`, `B.deltaMinus`, `shiftDomainPlus`, and `shiftDomainMinus` are defined elsewhere, so I have kept them as opaque symbols. I have not assumed any properties of them.
- The coercion $(p:\mathbb{R})$ is applied only in the definitions of `shiftPeriod` and `IsShiftPeriod`. The comparison $t_0 < p$ and the membership conditions take place in $T^\*$, using its linear order.
- Since `sInf` is the real infimum, its value depends on Lean's conventions. If $\mathcal{P}(T,B)$ is empty, or is not bounded below in $\mathbb{R}$, the value is $0$ by convention. So `shiftPeriod` is only meaningful as "the infimum" when $\mathcal{P}(T,B)$ is nonempty and bounded below, which `PeriodicInShifts` gives for nonemptiness but not for boundedness.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": false, "issue": "other"}
```

The main mismatch is the quantifier domain and the base-set condition. Statement A requires $(p,t)\in D_\pm$ for all $t\in\mathbb{T}^*$, while Statement B requires it only for $t\in B_{\text{base}}$. Statement B also adds the condition $p\in B_{\text{base}}$, which A does not have. Statement B's `sInf` convention (value $0$ when the set is empty or unbounded below) is a further gap that A does not address.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 0 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- The set of admissible periods for a time scale with shift operators `δ_±`:
the numbers `p ∈ (t₀,∞)_{T*}` such that `(p,t) ∈ D_+` and `(p,t) ∈ D_-`
for every `t ∈ T*`. -/
def shiftPeriodSet (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) : Set T.carrier :=
  {p | p ∈ B.baseSet ∧ B.initialPoint < p ∧
    ∀ t : T.carrier, t ∈ B.baseSet →
      (p, t) ∈ shiftDomainPlus T B.baseSet B.initialPoint B.deltaPlus ∧
      (p, t) ∈ shiftDomainMinus T B.baseSet B.initialPoint B.deltaMinus}

/-- A time scale is periodic in shifts `δ_±` if there exists an admissible
period `p ∈ (t₀,∞)_{T*}`. -/
def PeriodicInShifts (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) : Prop :=
  (shiftPeriodSet T B).Nonempty

/-- The period `P` of a time scale periodic in shifts is the infimum of the
set of admissible periods. -/
noncomputable def shiftPeriod (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) : ℝ :=
  sInf ((fun p : T.carrier => (p : ℝ)) '' shiftPeriodSet T B)

/-- `P` is called the period of a time scale periodic in shifts if it is the
infimum of the admissible periods and is not equal to the initial point `t₀`. -/
def IsShiftPeriod (T : TimeScale) [LinearOrder T.carrier]
    (B : BackwardForwardShiftOperators T) (P : ℝ) : Prop :=
  P = shiftPeriod T B ∧ P ≠ (B.initialPoint : ℝ)

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1891, col 8:
declaration uses `sorry`

warning at line -1806, col 8:
declaration uses `sorry`

warning at line -1783, col 8:
declaration uses `sorry`

warning at line -1760, col 8:
declaration uses `sorry`

warning at line -1631, col 8:
declaration uses `sorry`

warning at line -1592, col 8:
declaration uses `sorry`

warning at line -1576, col 8:
declaration uses `sorry`

warning at line -1548, col 8:
declaration uses `sorry`

warning at line -1499, col 8:
declaration uses `sorry`

warning at line -1489, col 8:
declaration uses `sorry`

warning at line -1475, col 8:
declaration uses `sorry`

warning at line -1461, col 8:
declaration uses `sorry`

warning at line -1403, col 8:
declaration uses `sorry`

warning at line -1290, col 8:
declaration uses `sorry`

warning at line -1273, col 8:
declaration uses `sorry`

warning at line -1253, col 8:
declaration uses `sorry`

warning at line -1226, col 8:
declaration uses `sorry`

warning at line -1203, col 8:
declaration uses `sorry`

warning at line -1123, col 8:
declaration uses `sorry`

warning at line -1103, col 8:
declaration uses `sorry`

warning at line -1059, col 8:
declaration uses `sorry`

warning at line -1007, col 8:
declaration uses `sorry`

warning at line -989, col 8:
declaration uses `sorry`

warning at line -945, col 8:
declaration uses `sorry`

warning at line -920, col 8:
declaration uses `sorry`

warning at line -862, col 8:
declaration uses `sorry`

warning at line -850, col 8:
declaration uses `sorry`

warning at line -774, col 8:
declaration uses `sorry`

warning at line -710, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -696, col 8:
declaration uses `sorry`

warning at line -646, col 8:
declaration uses `sorry`

warning at line -604, col 8:
declaration uses `sorry`

warning at line -554, col 8:
declaration uses `sorry`

warning at line -489, col 8:
declaration uses `sorry`

warning at line -473, col 8:
declaration uses `sorry`

warning at line -457, col 8:
declaration uses `sorry`

warning at line -433, col 8:
declaration uses `sorry`

warning at line -413, col 8:
declaration uses `sorry`

warning at line -390, col 8:
declaration uses `sorry`

warning at line -353, col 8:
declaration uses `sorry`

warning at line -341, col 8:
declaration uses `sorry`

warning at line -324, col 8:
declaration uses `sorry`

warning at line -307, col 8:
declaration uses `sorry`

warning at line -288, col 8:
declaration uses `sorry`

warning at line -274, col 8:
declaration uses `sorry`

warning at line -254, col 8:
declaration uses `sorry`

warning at line -237, col 8:
declaration uses `sorry`

warning at line -215, col 8:
declaration uses `sorry`

warning at line -187, col 8:
declaration uses `sorry`

warning at line -163, col 8:
declaration uses `sorry`

warning at line -42, col 8:
declaration uses `sorry`
```

</details>
