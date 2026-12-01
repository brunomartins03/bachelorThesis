# unb-AryelKathleenDeAraujoSilva_def_2_5_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 0 |
| PDF page / label / title | 69 / 2.5.1 / See [1, Definition 3] |
| section | 2.5 Remarks on other concepts of periodicity for general time scales |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✔ |
| Haiku back-translation (issue) | ✔ (other) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✔** / ✔ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | — |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
Let $\mathbb{T}^{*}$ be a nonempty subset of the time scale $\mathbb{T}$ including a fixed number $t_{0} \in \mathbb{T}^{*}$ such that there exist operators $\delta_{ \pm}:\left[t_{0}, \infty\right)_{\mathbb{T}} \times \mathbb{T}^{*} \rightarrow \mathbb{T}^{*}$ satisfying the following properties:

P1) The functions $\delta_{ \pm}$are strictly increasing with respect to their second arguments, i.e., if

$$
\left(T_{0}, t\right),\left(T_{0}, u\right) \in D_{ \pm}:=\left\{(s, t) \in\left[t_{0}, \infty\right)_{\mathbb{T}} \times \mathbb{T}^{*}: \delta_{ \pm}(s, t) \in \mathbb{T}^{*}\right\},
$$

then

$$
T_{0} \leq t<u
$$

implies

$$
\delta_{ \pm}\left(T_{0}, t\right)<\delta_{ \pm}\left(T_{0}, u\right) .
$$

P2) If $\left(T_{1}, u\right),\left(T_{2}, u\right) \in D_{-}$with $T_{1}<T_{2}$, then

$$
\delta_{-}\left(T_{1}, u\right)>\delta_{-}\left(T_{2}, u\right)
$$

and if $\left(T_{1}, u\right),\left(T_{2}, u\right) \in D_{+}$with $T_{1}<T_{2}$, then

$$
\delta_{+}\left(T_{1}, u\right)<\delta_{+}\left(T_{2}, u\right) .
$$

P3) If $t \in\left[t_{0}, \infty\right)_{\mathbb{T}}$, then $\left(t, t_{0}\right) \in D_{+}$and $\delta_{+}\left(t, t_{0}\right)=t$. Moreover, if $t \in \mathbb{T}^{*}$, then $\left(t_{0}, t\right) \in D_{+}$and $\delta_{+}\left(t_{0}, t\right)=t$ holds.

P4) If $(s, t) \in D_{ \pm}$then $\left(s, \delta_{ \pm}(s, t)\right)=t$, respectively.
P5) If $(s, t) \in D_{ \pm}$and $\left(u, \delta_{ \pm}(s, t)\right) \in D_{ \pm}$, then $\left(s, \delta_{ \pm}(u, t)\right) \in D_{ \pm}$and $\delta_{ \pm}\left(u, \delta_{ \pm}(s, t)\right)=$ $\delta_{ \pm}\left(s, \delta_{ \pm}(u, t)\right)$ respectively.

Then the operators $\delta_{-}$and $\delta_{+}$associated with $t_{0} \in \mathbb{T}^{*}$ (called the initial point) are said to be backward and forward shift operators on the set $\mathbb{T}^{*}$, respectively. The variable $s \in$ $\left[t_{0}, \infty\right)_{\mathbb{T}}$ in $\delta_{ \pm}(s, t)$ is called the shift size. The values $\delta_{+}(s, t)$ and $\delta-(s, t)$ in $\mathbb{T}^{*}$ indicate $s$
units translation of the term $t \in \mathbb{T}^{*}$ to the right and left, respectively. The sets $D_{ \pm}$are the domains of the shift operators respectively.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | — |
| statement or proof depends on | — |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not appear to contain time-scale theory or these backward/forward shift operators, and formalizing them would require developing the surrounding time-scale framework.

LeanSearch top hits: `fwdDiff_aux.fwdDiffₗ`, `fwdDiff_aux.shiftₗ`, `IsForwardInvariant`, `isMIntegralCurveOn_comp_sub`, `IsMIntegralCurveAt.comp_add`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.02634 |

### Final Lean code

```lean
namespace TimeScale

/-- The domain `D_+` of a forward shift operator:
`D_+ = {(s,t) ∈ [t₀,∞)_T × T* : δ_+(s,t) ∈ T*}`. -/
def shiftDomainPlus (T : TimeScale) [LinearOrder T.carrier]
    (S : Set T.carrier) (t0 : T.carrier)
    (δ : T.carrier → T.carrier → T.carrier) : Set (T.carrier × T.carrier) :=
  {p | t0 ≤ p.1 ∧ p.2 ∈ S ∧ δ p.1 p.2 ∈ S}

/-- The domain `D_-` of a backward shift operator:
`D_- = {(s,t) ∈ [t₀,∞)_T × T* : δ_-(s,t) ∈ T*}`. -/
def shiftDomainMinus (T : TimeScale) [LinearOrder T.carrier]
    (S : Set T.carrier) (t0 : T.carrier)
    (δ : T.carrier → T.carrier → T.carrier) : Set (T.carrier × T.carrier) :=
  {p | t0 ≤ p.1 ∧ p.2 ∈ S ∧ δ p.1 p.2 ∈ S}

/-- Backward and forward shift operators on a subset `T*` of a time scale `T`,
with initial point `t₀ ∈ T*`, as in [1, Definition 3].  The operators are
represented as total functions on `T.carrier`; the domains `D_±` encode the
partiality and the requirement that the result lies in `T*`. -/
structure BackwardForwardShiftOperators (T : TimeScale) [LinearOrder T.carrier] where
  /-- The subset `T*` of the time scale on which the shift operators are defined. -/
  baseSet : Set T.carrier
  /-- The set `T*` is nonempty. -/
  nonempty_baseSet : baseSet.Nonempty
  /-- The initial point `t₀`. -/
  initialPoint : T.carrier
  /-- The initial point belongs to `T*`. -/
  initialPoint_mem : initialPoint ∈ baseSet
  /-- The forward shift operator `δ_+`. -/
  deltaPlus : T.carrier → T.carrier → T.carrier
  /-- The backward shift operator `δ_-`. -/
  deltaMinus : T.carrier → T.carrier → T.carrier
  /-- P1 for `δ_+`: strict monotonicity in the second argument. -/
  strictMono_second_plus :
    ∀ (s t u : T.carrier),
      (s, t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      (s, u) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      s ≤ t → t < u → deltaPlus s t < deltaPlus s u
  /-- P1 for `δ_-`: strict monotonicity in the second argument. -/
  strictMono_second_minus :
    ∀ (s t u : T.carrier),
      (s, t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      (s, u) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      s ≤ t → t < u → deltaMinus s t < deltaMinus s u
  /-- P2 for `δ_+`: strict monotonicity in the shift size. -/
  monotone_shift_plus :
    ∀ (s₁ s₂ u : T.carrier),
      (s₁, u) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      (s₂, u) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      s₁ < s₂ → deltaPlus s₁ u < deltaPlus s₂ u
  /-- P2 for `δ_-`: strict antitonicity in the shift size. -/
  antitone_shift_minus :
    ∀ (s₁ s₂ u : T.carrier),
      (s₁, u) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      (s₂, u) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      s₁ < s₂ → deltaMinus s₂ u < deltaMinus s₁ u
  /-- P3, first part: for `t ∈ [t₀,∞)_T`, `(t,t₀) ∈ D_+` and
  `δ_+(t,t₀) = t`. -/
  plus_initial_right :
    ∀ t : T.carrier,
      initialPoint ≤ t →
        (t, initialPoint) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus ∧
          deltaPlus t initialPoint = t
  /-- P3, second part: for `t ∈ T*`, `(t₀,t) ∈ D_+` and `δ_+(t₀,t) = t`. -/
  plus_initial_left :
    ∀ t : T.carrier,
      t ∈ baseSet →
        (initialPoint, t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus ∧
          deltaPlus initialPoint t = t
  /-- P4 for `δ_+`: applying `δ_-` after `δ_+` recovers the original point. -/
  minus_after_plus :
    ∀ s t : T.carrier,
      (s, t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
        deltaMinus s (deltaPlus s t) = t
  /-- P4 for `δ_-`: applying `δ_+` after `δ_-` recovers the original point. -/
  plus_after_minus :
    ∀ s t : T.carrier,
      (s, t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
        deltaPlus s (deltaMinus s t) = t
  /-- P5 for `δ_+`: the required composition identity and domain closure. -/
  associativity_plus :
    ∀ s t u : T.carrier,
      (s, t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      (u, deltaPlus s t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
        (s, deltaPlus u t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus ∧
          deltaPlus u (deltaPlus s t) = deltaPlus s (deltaPlus u t)
  /-- P5 for `δ_-`: the required composition identity and domain closure. -/
  associativity_minus :
    ∀ s t u : T.carrier,
      (s, t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      (u, deltaMinus s t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
        (s, deltaMinus u t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus ∧
          deltaMinus u (deltaMinus s t) = deltaMinus s (deltaMinus u t)

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✔** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: other

Lean back-translated to English by Haiku:

```markdown
## Translation

Let $\mathbb{T}$ be a time scale, viewed as a linearly ordered set with order $\le$ and strict order $<$. Fix the following data:

- a nonempty subset $\mathbb{T}^* \subseteq \mathbb{T}$;
- a point $t_0 \in \mathbb{T}^*$;
- two functions $\delta_+, \delta_- : \mathbb{T} \times \mathbb{T} \to \mathbb{T}$, which are total as functions but are meaningful only on the domains below.

**Domains.** Define

$$D_+ = \{(s,t) \in \mathbb{T}\times\mathbb{T} : t_0 \le s,\ t \in \mathbb{T}^*,\ \delta_+(s,t) \in \mathbb{T}^*\},$$

$$D_- = \{(s,t) \in \mathbb{T}\times\mathbb{T} : t_0 \le s,\ t \in \mathbb{T}^*,\ \delta_-(s,t) \in \mathbb{T}^*\}.$$

The two sets are given by the same formula, differing only in which operator ($\delta_+$ or $\delta_-$) appears in the last condition.

**Properties.** The structure asserts the following, where every quantified variable ranges over $\mathbb{T}$:

- **(P1$_+$)** If $(s,t) \in D_+$, $(s,u) \in D_+$, $s \le t$, and $t < u$, then $\delta_+(s,t) < \delta_+(s,u)$.
- **(P1$_-$)** If $(s,t) \in D_-$, $(s,u) \in D_-$, $s \le t$, and $t < u$, then $\delta_-(s,t) < \delta_-(s,u)$.
- **(P2$_+$)** If $(s_1,u) \in D_+$, $(s_2,u) \in D_+$, and $s_1 < s_2$, then $\delta_+(s_1,u) < \delta_+(s_2,u)$.
- **(P2$_-$)** If $(s_1,u) \in D_-$, $(s_2,u) \in D_-$, and $s_1 < s_2$, then $\delta_-(s_2,u) < \delta_-(s_1,u)$.
- **(P3, first part)** For every $t$ with $t_0 \le t$: $(t,t_0) \in D_+$ and $\delta_+(t,t_0) = t$.
- **(P3, second part)** For every $t \in \mathbb{T}^*$: $(t_0,t) \in D_+$ and $\delta_+(t_0,t) = t$.
- **(P4$_+$)** If $(s,t) \in D_+$, then $\delta_-(s,\delta_+(s,t)) = t$.
- **(P4$_-$)** If $(s,t) \in D_-$, then $\delta_+(s,\delta_-(s,t)) = t$.
- **(P5$_+$)** If $(s,t) \in D_+$ and $(u,\delta_+(s,t)) \in D_+$, then $(s,\delta_+(u,t)) \in D_+$ and
 $$\delta_+(u,\delta_+(s,t)) = \delta_+(s,\delta_+(u,t)).$$
- **(P5$_-$)** If $(s,t) \in D_-$ and $(u,\delta_-(s,t)) \in D_-$, then $(s,\delta_-(u,t)) \in D_-$ and
 $$\delta_-(u,\delta_-(s,t)) = \delta_-(s,\delta_-(u,t)).$$

**Structure.** The object described is a tuple consisting of the data $(\mathbb{T}^*, t_0, \delta_+, \delta_-)$ together with the hypotheses:

1. $\mathbb{T}^*$ is nonempty;
2. $t_0 \in \mathbb{T}^*$;
3. the properties (P1$_\pm$), (P2$_\pm$), (P3), (P4$_\pm$), and (P5$_\pm$) above.

This is the setting of backward and forward shift operators on $\mathbb{T}^*$ with initial point $t_0$, as in [1, Definition 3].

## Remarks on the Lean encoding

- Because the operators are total functions, identities such as $\delta_-(s,\delta_+(s,t)) = t$ are asserted only under the domain hypotheses. Outside those domains the values of $\delta_\pm$ are unconstrained.
- The Lean definitions `shiftDomainPlus` and `shiftDomainMinus` have identical bodies. Their difference comes entirely from the argument passed as `δ`.
```

Haiku's comparison with the informal statement:

```markdown
{"equivalent": true, "issue": "other"}

The two statements match on every component I checked: the domains $D_\pm$, the strict monotonicity in the shift size (P1, P2), the initial-point conditions (P3), the inverse relations (P4), and the composition rule (P5). The one spot needing interpretation is A's P4, which is garbled as written ("$(s,\delta_\pm(s,t))=t$"). I read it as the intended inverse relation $\delta_-(s,\delta_+(s,t))=t$ and $\delta_+(s,\delta_-(s,t))=t$, which is what B encodes. Under that reading the statements are equivalent, so the "issue" field is a placeholder.
```

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 4 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- The domain `D_+` of a forward shift operator:
`D_+ = {(s,t) ∈ [t₀,∞)_T × T* : δ_+(s,t) ∈ T*}`. -/
def shiftDomainPlus (T : TimeScale) [LinearOrder T.carrier]
    (S : Set T.carrier) (t0 : T.carrier)
    (δ : T.carrier → T.carrier → T.carrier) : Set (T.carrier × T.carrier) :=
  {p | t0 ≤ p.1 ∧ p.2 ∈ S ∧ δ p.1 p.2 ∈ S}

/-- The domain `D_-` of a backward shift operator:
`D_- = {(s,t) ∈ [t₀,∞)_T × T* : δ_-(s,t) ∈ T*}`. -/
def shiftDomainMinus (T : TimeScale) [LinearOrder T.carrier]
    (S : Set T.carrier) (t0 : T.carrier)
    (δ : T.carrier → T.carrier → T.carrier) : Set (T.carrier × T.carrier) :=
  {p | t0 ≤ p.1 ∧ p.2 ∈ S ∧ δ p.1 p.2 ∈ S}

/-- Backward and forward shift operators on a subset `T*` of a time scale `T`,
with initial point `t₀ ∈ T*`, as in [1, Definition 3].  The operators are
represented as total functions on `T.carrier`; the domains `D_±` encode the
partiality and the requirement that the result lies in `T*`. -/
structure BackwardForwardShiftOperators (T : TimeScale) [LinearOrder T.carrier] where
  /-- The subset `T*` of the time scale on which the shift operators are defined. -/
  baseSet : Set T.carrier
  /-- The set `T*` is nonempty. -/
  nonempty_baseSet : baseSet.Nonempty
  /-- The initial point `t₀`. -/
  initialPoint : T.carrier
  /-- The initial point belongs to `T*`. -/
  initialPoint_mem : initialPoint ∈ baseSet
  /-- The forward shift operator `δ_+`. -/
  deltaPlus : T.carrier → T.carrier → T.carrier
  /-- The backward shift operator `δ_-`. -/
  deltaMinus : T.carrier → T.carrier → T.carrier
  /-- P1 for `δ_+`: strict monotonicity in the second argument. -/
  strictMono_second_plus :
    ∀ (s t u : T.carrier),
      (s, t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      (s, u) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      s ≤ t → t < u → deltaPlus s t < deltaPlus s u
  /-- P1 for `δ_-`: strict monotonicity in the second argument. -/
  strictMono_second_minus :
    ∀ (s t u : T.carrier),
      (s, t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      (s, u) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      s ≤ t → t < u → deltaMinus s t < deltaMinus s u
  /-- P2 for `δ_+`: strict monotonicity in the shift size. -/
  monotone_shift_plus :
    ∀ (s₁ s₂ u : T.carrier),
      (s₁, u) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      (s₂, u) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      s₁ < s₂ → deltaPlus s₁ u < deltaPlus s₂ u
  /-- P2 for `δ_-`: strict antitonicity in the shift size. -/
  antitone_shift_minus :
    ∀ (s₁ s₂ u : T.carrier),
      (s₁, u) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      (s₂, u) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      s₁ < s₂ → deltaMinus s₂ u < deltaMinus s₁ u
  /-- P3, first part: for `t ∈ [t₀,∞)_T`, `(t,t₀) ∈ D_+` and
  `δ_+(t,t₀) = t`. -/
  plus_initial_right :
    ∀ t : T.carrier,
      initialPoint ≤ t →
        (t, initialPoint) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus ∧
          deltaPlus t initialPoint = t
  /-- P3, second part: for `t ∈ T*`, `(t₀,t) ∈ D_+` and `δ_+(t₀,t) = t`. -/
  plus_initial_left :
    ∀ t : T.carrier,
      t ∈ baseSet →
        (initialPoint, t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus ∧
          deltaPlus initialPoint t = t
  /-- P4 for `δ_+`: applying `δ_-` after `δ_+` recovers the original point. -/
  minus_after_plus :
    ∀ s t : T.carrier,
      (s, t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
        deltaMinus s (deltaPlus s t) = t
  /-- P4 for `δ_-`: applying `δ_+` after `δ_-` recovers the original point. -/
  plus_after_minus :
    ∀ s t : T.carrier,
      (s, t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
        deltaPlus s (deltaMinus s t) = t
  /-- P5 for `δ_+`: the required composition identity and domain closure. -/
  associativity_plus :
    ∀ s t u : T.carrier,
      (s, t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
      (u, deltaPlus s t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus →
        (s, deltaPlus u t) ∈ shiftDomainPlus T baseSet initialPoint deltaPlus ∧
          deltaPlus u (deltaPlus s t) = deltaPlus s (deltaPlus u t)
  /-- P5 for `δ_-`: the required composition identity and domain closure. -/
  associativity_minus :
    ∀ s t u : T.carrier,
      (s, t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
      (u, deltaMinus s t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus →
        (s, deltaMinus u t) ∈ shiftDomainMinus T baseSet initialPoint deltaMinus ∧
          deltaMinus u (deltaMinus s t) = deltaMinus s (deltaMinus u t)

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -1747, col 8:
declaration uses `sorry`

warning at line -1662, col 8:
declaration uses `sorry`

warning at line -1639, col 8:
declaration uses `sorry`

warning at line -1616, col 8:
declaration uses `sorry`

warning at line -1487, col 8:
declaration uses `sorry`

warning at line -1448, col 8:
declaration uses `sorry`

warning at line -1432, col 8:
declaration uses `sorry`

warning at line -1404, col 8:
declaration uses `sorry`

warning at line -1355, col 8:
declaration uses `sorry`

warning at line -1345, col 8:
declaration uses `sorry`

warning at line -1331, col 8:
declaration uses `sorry`

warning at line -1317, col 8:
declaration uses `sorry`

warning at line -1259, col 8:
declaration uses `sorry`

warning at line -1146, col 8:
declaration uses `sorry`

warning at line -1129, col 8:
declaration uses `sorry`

warning at line -1109, col 8:
declaration uses `sorry`

warning at line -1082, col 8:
declaration uses `sorry`

warning at line -1059, col 8:
declaration uses `sorry`

warning at line -979, col 8:
declaration uses `sorry`

warning at line -959, col 8:
declaration uses `sorry`

warning at line -915, col 8:
declaration uses `sorry`

warning at line -863, col 8:
declaration uses `sorry`

warning at line -845, col 8:
declaration uses `sorry`

warning at line -801, col 8:
declaration uses `sorry`

warning at line -776, col 8:
declaration uses `sorry`

warning at line -718, col 8:
declaration uses `sorry`

warning at line -706, col 8:
declaration uses `sorry`

warning at line -630, col 8:
declaration uses `sorry`

warning at line -566, col 36:
Variable name `hA` is not explicitly referenced.

The binding can be removed (if unused) or named `_` (if used implicitly).

Note: This linter can be disabled with `set_option linter.unusedVariables false`

warning at line -552, col 8:
declaration uses `sorry`

warning at line -502, col 8:
declaration uses `sorry`

warning at line -460, col 8:
declaration uses `sorry`

warning at line -410, col 8:
declaration uses `sorry`

warning at line -345, col 8:
declaration uses `sorry`

warning at line -329, col 8:
declaration uses `sorry`

warning at line -313, col 8:
declaration uses `sorry`

warning at line -289, col 8:
declaration uses `sorry`

warning at line -269, col 8:
declaration uses `sorry`

warning at line -246, col 8:
declaration uses `sorry`

warning at line -209, col 8:
declaration uses `sorry`

warning at line -197, col 8:
declaration uses `sorry`

warning at line -180, col 8:
declaration uses `sorry`

warning at line -163, col 8:
declaration uses `sorry`

warning at line -144, col 8:
declaration uses `sorry`

warning at line -130, col 8:
declaration uses `sorry`

warning at line -110, col 8:
declaration uses `sorry`

warning at line -93, col 8:
declaration uses `sorry`

warning at line -71, col 8:
declaration uses `sorry`

warning at line -43, col 8:
declaration uses `sorry`

warning at line -19, col 8:
declaration uses `sorry`
```

- loogle `TimeScale` → (no hits) · error: unknown identifier 'TimeScale'

- leansearch `time scale structure Lean TimeScale carrier sigma mu kappa` → `IsMIntegralCurveOn.comp_add`, `isMIntegralCurveOn_comp_sub`, `IsMIntegralCurveAt.comp_add`, `isMIntegralCurveOn_comp_add`, `MeasureTheory.charFun_map_mul`, `IsUnifLocDoublingMeasure.scalingScaleOf_pos`, `IsIntegralCurveOn.comp_add`, `isIntegralCurveOn_comp_sub`

- loogle `kappa` → (no hits) · error: unknown identifier 'kappa'

- loogle `"TimeScale"` → (no hits)

</details>
