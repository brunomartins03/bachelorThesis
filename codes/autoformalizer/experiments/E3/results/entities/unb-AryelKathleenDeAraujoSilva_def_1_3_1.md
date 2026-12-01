# unb-AryelKathleenDeAraujoSilva_def_1_3_1

[← index](README.md)

| field | value |
|---|---|
| document | unb-AryelKathleenDeAraujoSilva (real_analysis; source: mathpix) |
| type | definition |
| dependency depth | 0 |
| PDF page / label / title | 30 / 1.3.1 / See [2, Definition 1.57] |
| section | 1.3 Integration |
| statement cut by Stage A (Mathpix only) / Stage A answer ok | ✔ / ✔ |

## Verdicts

| | |
|---|---|
| statement compiles (at attempt 1) | ✔ (✔) |
| CriticLean 32B | ✘ |
| CriticLean 8B bf16 | ✘ |
| Haiku back-translation (issue) | ✔ (none) |
| **Correct** / chain-correct (CriticLean 32B ∧ Haiku) | **✘** / ✘ |
| **Correct** / chain-correct (CriticLean 8B bf16 ∧ Haiku) | **✘** / ✘ |
| proof outcome: main run / with finish pass | — / — |
| Mathlib gap | missing |
| flags: trivial / vacuous tactic | — / — |
| flags: main-run proof uses non-standard axioms (e.g. `sorryAx`) | — (no main-run proof) |
| flags: statement deps referenced in the statement code (`stmt_dep_ref_rate`) | — |
| flags: all deps referenced in statement + proof code (`dep_ref_rate`) | — |

## Informal statement

```latex
A function $f: \mathbb{T} \rightarrow \mathbb{R}$ is called regulated provided its right-sided limits exist (finite) at all right-dense points in $\mathbb{T}$ and its left-sided limits exist (finite) at all left-dense points in $\mathbb{T}$.
```

## Informal proof

None in the document.

## Notation (from Stage A)

```latex
$\mathbb{T}$ denotes a time scale, a closed and nonempty subset of the real numbers.
A point $t\in\mathbb{T}$ is right-dense if $t<\sup\mathbb{T}$ and $t=\sigma(t)$.
A point $t\in\mathbb{T}$ is left-dense if $t>\inf\mathbb{T}$ and $\rho(t)=t$.
```

## Dependencies

| | entities |
|---|---|
| statement depends on | — |
| statement or proof depends on | — |
| explicit references in the text | — |

## Mathlib gap (DeepSeek + LeanSearch)

**missing**: Mathlib does not contain time-scale calculus notions such as right-dense and left-dense points, so this regulated-function definition on a time scale is not available or directly buildable.

LeanSearch top hits: `Function.rightLim`, `Function.leftLim`, `Monotone.rightLim`, `StieltjesFunction.rightLim_eq`, `rightLim_eq_of_tendsto`

## Statement formalization (DeepSeek, E1 S3b setup)

| field | value |
|---|---|
| status / stop reason | success / success |
| attempts | 1 |
| cost | $0.00662 |

### Final Lean code

```lean
namespace TimeScale

/-- A point `t` of a time scale is left-dense if it is greater than the infimum
of the time scale and its backward jump equals `t`. -/
def LeftDense (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) > sInf T.carrier ∧ T.rho t = t

/-- The right-sided limit of `f` at `t` exists and is finite. -/
def HasRightLimitAt (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ L : ℝ,
    Filter.Tendsto f (nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)}) (nhds L)

/-- The left-sided limit of `f` at `t` exists and is finite. -/
def HasLeftLimitAt (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ L : ℝ,
    Filter.Tendsto f (nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)}) (nhds L)

/-- A function `f : T → ℝ` is regulated if its right-sided limits exist and are
finite at every right-dense point of `T`, and its left-sided limits exist and are
finite at every left-dense point of `T`. -/
def IsRegulated (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, RightDense T t → HasRightLimitAt T f t) ∧
    ∀ t : T.carrier, LeftDense T t → HasLeftLimitAt T f t

end TimeScale
```

### Judges

- CriticLean 32B: **✘** (raw reasoning in `runs/critic_32b_statements.jsonl`)
- CriticLean 8B bf16: **✘** (raw reasoning in `runs/critic_8b_bf16_statements.jsonl`)
- Haiku: **✔**, issue: none

Lean back-translated to English by Haiku:

```markdown
## Mathematical translation

Let $\mathbb{T}$ be a time scale, that is, a nonempty closed subset of $\mathbb{R}$, with backward jump operator $\rho$ (as in the structure `T.rho`). For $t \in \mathbb{T}$, write $\rho(t)$ for $T.\mathrm{rho}(t)$.

**Definitions**

1. **Left-dense.** A point $t \in \mathbb{T}$ is *left-dense* if
$$t > \inf \mathbb{T} \quad\text{and}\quad \rho(t) = t.$$

2. **Right limit exists and is finite.** For $f : \mathbb{T} \to \mathbb{R}$ and $t \in \mathbb{T}$, $f$ *has a finite right-sided limit at $t$*, written $\mathrm{HasRightLimitAt}(f,t)$, if there exists $L \in \mathbb{R}$ such that
$$\lim_{\substack{s \to t \\ s \in \mathbb{T},\ s > t}} f(s) = L.$$
Equivalently, $f$ restricted to $\{s \in \mathbb{T} : s > t\}$ tends to $L$ as $s \to t$, in the subspace topology on $\mathbb{T}$. This is the filter $\mathcal{N}_{\mathbb{T}}(t) \cap \{s : s > t\}$, the neighbourhood filter of $t$ in $\mathbb{T}$ restricted to the points strictly to the right of $t$.

3. **Left limit exists and is finite.** For $f : \mathbb{T} \to \mathbb{R}$ and $t \in \mathbb{T}$, $f$ *has a finite left-sided limit at $t$*, written $\mathrm{HasLeftLimitAt}(f,t)$, if there exists $L \in \mathbb{R}$ such that
$$\lim_{\substack{s \to t \\ s \in \mathbb{T},\ s < t}} f(s) = L.$$

4. **Regulated.** A function $f : \mathbb{T} \to \mathbb{R}$ is *regulated*, written $\mathrm{IsRegulated}(\mathbb{T}, f)$, if both of the following hold:
   - (a) for every right-dense $t \in \mathbb{T}$, $f$ has a finite right-sided limit at $t$;
   - (b) for every left-dense $t \in \mathbb{T}$, $f$ has a finite left-sided limit at $t$.

**Full statement**

$$\mathrm{IsRegulated}(\mathbb{T}, f) \iff \Big(\forall t \in \mathbb{T},\ \mathrm{RightDense}(t) \Rightarrow \exists L \in \mathbb{R},\ \lim_{\substack{s\to t\\ s\in\mathbb{T},\ s>t}} f(s) = L\Big) \ \wedge\ \Big(\forall t \in \mathbb{T},\ \mathrm{LeftDense}(t) \Rightarrow \exists L \in \mathbb{R},\ \lim_{\substack{s\to t\\ s\in\mathbb{T},\ s<t}} f(s) = L\Big).$$

**Notes**

- The Lean code uses `RightDense`, which is not defined in the snippet. I have treated it as the standard notion: $t$ is right-dense if $t < \sup \mathbb{T}$ and $\sigma(t) = t$, where $\sigma$ is the forward jump operator. If the Lean file defines it differently, that definition should be substituted.
- The limits are taken in the subspace topology of $\mathbb{T}$ inherited from $\mathbb{R}$.
- No hypotheses have been added or removed.
```

Haiku's comparison with the informal statement:

````markdown
```json
{"equivalent": true, "issue": "none"}
```

Statement B reproduces Statement A's definition of regulated: right-sided finite limits at right-dense points and left-sided finite limits at left-dense points. The definitions of left-dense (t > inf T and ρ(t) = t) and right-dense (t < sup T and σ(t) = t) are the standard ones, and the limits are taken within T in the subspace topology. The only caveat is that B's right-dense definition is assumed rather than read from the Lean source, so it is not verified against the actual code.
````

### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✔ | ✘ | ✘ | — | 4 |

<details>
<summary>attempt 1</summary>

```lean
namespace TimeScale

/-- A point `t` of a time scale is left-dense if it is greater than the infimum
of the time scale and its backward jump equals `t`. -/
def LeftDense (T : TimeScale) (t : T.carrier) : Prop :=
  (t : ℝ) > sInf T.carrier ∧ T.rho t = t

/-- The right-sided limit of `f` at `t` exists and is finite. -/
def HasRightLimitAt (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ L : ℝ,
    Filter.Tendsto f (nhdsWithin t {s : T.carrier | (t : ℝ) < (s : ℝ)}) (nhds L)

/-- The left-sided limit of `f` at `t` exists and is finite. -/
def HasLeftLimitAt (T : TimeScale) (f : T.carrier → ℝ) (t : T.carrier) : Prop :=
  ∃ L : ℝ,
    Filter.Tendsto f (nhdsWithin t {s : T.carrier | (s : ℝ) < (t : ℝ)}) (nhds L)

/-- A function `f : T → ℝ` is regulated if its right-sided limits exist and are
finite at every right-dense point of `T`, and its left-sided limits exist and are
finite at every left-dense point of `T`. -/
def IsRegulated (T : TimeScale) (f : T.carrier → ℝ) : Prop :=
  (∀ t : T.carrier, RightDense T t → HasRightLimitAt T f t) ∧
    ∀ t : T.carrier, LeftDense T t → HasLeftLimitAt T f t

end TimeScale
```

Compiler feedback sent back to the model:

```
warning at line -205, col 8:
declaration uses `sorry`

warning at line -97, col 8:
declaration uses `sorry`

warning at line -74, col 8:
declaration uses `sorry`

warning at line -120, col 8:
declaration uses `sorry`
```

- loogle `"regulated"` → (no hits)

- loogle `nhdsWithin, Tendsto, Set.Ioi` → (no hits) · error: unknown identifier 'Tendsto'

- loogle `LeftDense` → (no hits) · error: unknown identifier 'LeftDense'

- loogle `RightDense` → (no hits) · error: unknown identifier 'RightDense'

</details>
