# unb-BrunoZabanSilva_lem_1_4_1

[← index](README.md) · [E3 page](../../../E3/results/entities/unb-BrunoZabanSilva_lem_1_4_1.md) (notation, informal proof, statement attempts, have-skeleton goals)

| field | value |
|---|---|
| document | unb-BrunoZabanSilva (algebra) |
| type | lemma |
| dependency depth | 0 |
| in the E4 statement subset (depth ≥ 1, informal proof) | ✘ |

## Informal statement

```latex
Suppose that a torsion-free abelian group $A$ embeds in $T \oplus B$, where $T$ is torsion and $B$ is torsion-free abelian groups. Then $A$ embeds in $B$.
```

## Proof ablation: have-skeleton (E3 main run) vs whole-proof

| | have-skeleton (E3) | whole-proof |
|---|---|---|
| **outcome** | **Partial Structural** | **Semantic-Type** |
| outcome as logged | Partial Structural | semantic_type |
| status / stop reason | success / success | failed / budget |
| attempts | skeleton 1, goals 2 (0 solved) | 8 |
| cost | $0.20190 | $0.31886 |

### Whole-proof run

```lean
theorem torsionFree_abelian_embeds_in_torsionFree_factor
    (A : Type*) (T B : Type u) [AddCommGroup A] [AddCommGroup T] [AddCommGroup B]
    [IsAddTorsionFree A] [IsAddTorsionFree B]
    (hT : AddMonoid.IsTorsion T)
    (h : ∃ f : A →+ DirectSum Bool (twoFamily T B), Function.Injective f) :
    ∃ g : A →+ B, Function.Injective g := by
  classical
  rcases h with ⟨f, hf⟩
  let p : DirectSum Bool (twoFamily T B) →+ B :=
    DirectSum.toAddMonoid (fun i =>
      match i with
      | false => 0
      | true => AddMonoidHom.id B)
  have hp_apply : ∀ y : DirectSum Bool (twoFamily T B), p y = y true := by
    intro y
    conv_lhs => rw [← DirectSum.sum_univ_of y]
    rw [map_sum, Fintype.sum_bool]
    rw [DirectSum.toAddMonoid_of, DirectSum.toAddMonoid_of]
    simp
  let g : A →+ B := p.comp f
  refine ⟨g, ?_⟩
  intro a b hab
  set x : A := a - b with hx
  have hgx : g x = 0 := by
    rw [hx, map_sub, hab, sub_self]
  have hfx_true : (f x) true = 0 := by
    have h1 : p (f x) = 0 := by
      simpa only [g, AddMonoidHom.comp_apply] using hgx
    rw [← hp_apply (f x)]
    exact h1
  have hy_eq : f x = DirectSum.of (twoFamily T B) false ((f x) false) := by
    conv_lhs => rw [← DirectSum.sum_univ_of (f x)]
    rw [Fintype.sum_bool, hfx_true]
    simp
  obtain ⟨n, hn, hnt⟩ := hT ((f x) false)
  have hn0 : n ≠ 0 := by omega
  have hiter : ∀ k : ℕ, (fun z : T => ((f x) false) + z)^[k] 0 = k • ((f x) false) := by
    intro k
    induction k with
    | zero => simp
    | succ m ih =>
      rw [Function.iterate_succ_apply, ih, add_nsmul, one_nsmul]
      abel
  have hn_c : n • ((f x) false) = 0 := by
    first
    | exact hnt
    | simpa only [Function.IsPeriodicPt, hiter n] using hnt
  have hnsmul_fx : n • f x = 0 := by
    rw [hy_eq, ← map_nsmul (DirectSum.of (twoFamily T B) false) n ((f x) false), hn_c]
    simp
  have hn_x : n • x = 0 := by
    apply hf
    simp [map_nsmul, hnsmul_fx]
  have hx0 : x = 0 := by
    have htfree := (isAddTorsionFree_iff A).mp (inferInstance : IsAddTorsionFree A)
    exact htfree hn0 (by simp [AddCommute]) (by simpa using hn_x)
  have hab0 : a - b = 0 := by rw [← hx]; exact hx0
  exact sub_eq_zero.mp hab0
```

#### Attempts

| # | compiles | uses sorry | timed out | errors (first line; full text below) | searches |
|---|---|---|---|---|---|
| 1 | ✘ | ✘ | ✘ | unsolved goals; Tactic `rewrite` failed: Did not find an occurrence of the pattern; Application type mismatch: The argument | 8 |
| 2 | ✘ | ✘ | ✘ | unsolved goals ×2; failed to synthesize instance of type class; Application type mismatch: The argument | 0 |
| 3 | ✘ | ✘ | ✘ | Tactic `rfl` failed: The left-hand side; Tactic `rewrite` failed: Did not find an occurrence of the pattern; Type mismatch: After simplification, term; Application type mismatch: The argument | 0 |
| 4 | ✘ | ✘ | ✘ | a universe level named `u` has already been declared; Application type mismatch: The argument; failed to synthesize instance of type class | 0 |
| 5 | ✘ | ✘ | ✘ | unsolved goals; Tactic `rewrite` failed: Did not find an occurrence of the pattern; Function expected at; Application type mismatch: The argument | 0 |
| 6 | ✘ | ✘ | ✘ | a universe level named `u` has already been declared; failed to synthesize instance of type class; Tactic `rewrite` failed: Did not find an occurrence of the pattern; Type mismatch | 0 |
| 7 | ✘ | ✘ | ✘ | Type mismatch: After simplification, term; Tactic `rewrite` failed: Did not find an occurrence of the pattern ×2; Unknown constant `IsAddTorsionFree.eq_of_nsmul_eq_nsmul_of_addCommute` | 0 |
| 8 | ✘ | ✘ | ✘ | unsolved goals ×3; failed to synthesize instance of type class; Type mismatch: After simplification, term; Function expected at | 0 |

<details>
<summary>attempt 1</summary>

```lean
theorem torsionFree_abelian_embeds_in_torsionFree_factor
    (A : Type*) (T B : Type u) [AddCommGroup A] [AddCommGroup T] [AddCommGroup B]
    [IsAddTorsionFree A] [IsAddTorsionFree B]
    (hT : AddMonoid.IsTorsion T)
    (h : ∃ f : A →+ DirectSum Bool (twoFamily T B), Function.Injective f) :
    ∃ g : A →+ B, Function.Injective g := by
  classical
  rcases h with ⟨f, hf⟩
  let p : DirectSum Bool (twoFamily T B) →+ B :=
    DirectSum.toAddMonoid (fun i =>
      match i with
      | false => 0
      | true => AddMonoidHom.id B)
  let g : A →+ B := p.comp f
  refine ⟨g, ?_⟩
  intro a b hab
  let x : A := a - b
  have hg : g x = 0 := by
    dsimp [x]
    rw [map_sub, hab, sub_self]
  have hp_apply (y : DirectSum Bool (twoFamily T B)) : p y = y true := by
    calc
      p y = p (∑ i, DirectSum.of (twoFamily T B) i (y i)) := by
        rw [DirectSum.sum_univ_of]
      _ = ∑ i, p (DirectSum.of (twoFamily T B) i (y i)) := by
        rw [map_sum]
      _ = y true := by
        simp [p, DirectSum.toAddMonoid_of]
  have hytrue : (f x) true = 0 := by
    have h' : p (f x) = 0 := by simpa [g] using hg
    rw [hp_apply (f x)] at h'
    exact h'
  have hy_eq : f x = DirectSum.of (twoFamily T B) false ((f x) false) := by
    ext i
    cases i
    · simp
    · simp [hytrue, DirectSum.of_apply]
  rcases hT ((f x) false) with ⟨n, hn, hnt⟩
  have hnsmul : n • f x = 0 := by
    rw [hy_eq]
    rw [← map_nsmul]
    rw [hnt, map_zero]
  have hfx0 : f (n • x) = 0 := by
    rw [map_nsmul, hnsmul]
  have hn_x : n • x = 0 := by
    apply hf
    rw [hfx0, map_zero]
  have htf := (isAddTorsionFree_iff A).mp (inferInstance : IsAddTorsionFree A)
  have hx0 : x = 0 := htf hn (AddCommute.refl x) (by simpa using hn_x)
  have : a - b = 0 := by simpa [x] using hx0
  exact sub_eq_zero.mp this
```

Compiler feedback sent back to the model:

```
error at line 27, col 20:
unsolved goals
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
y : DirectSum Bool (twoFamily T B)
⊢ (AddMonoidHom.id B) (y true) = y true

error at line 42, col 8:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  (fun x_1 => (f x) false + x_1)^[n] 0
in the target expression
  (DirectSum.of (twoFamily T B) false) (n • (f x) false) = 0

A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
hytrue : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x_1 => (f x) false + x_1) n 0
⊢ (DirectSum.of (twoFamily T B) false) (n • (f x) false) = 0

Note: The target expression is not type-correct under the `instances` transparency level, which may have triggered the failure. This is usually caused by unfolding of semireducible definitions in prior tactic steps. Use `set_option linter.tacticCheckInstances true` to investigate the source of the issue.
Full error:
  Application type mismatch: The argument
    f x
  has type
    DirectSum Bool (twoFamily T B)
  but is expected to have type
    Π₀ (i : Bool), twoFamily T B i
  in the application
    ⇑(f x)

error at line 49, col 26:
Application type mismatch: The argument
  hn
has type
  n > 0
but is expected to have type
  ?m.337 ≠ 0
in the application
  htf hn
```

- loogle `DirectSum.toAddMonoid` → `DirectSum.toAddMonoid`, `DirectSum.toAddMonoid_injective`, `DirectSum.toAddMonoid_inj`, `DirectSum.toAddMonoid_of`, `DirectSum.toAddMonoid.unique`, `DirectSum.coe_toModule_eq_coe_toAddMonoid`, `DirectSum.toSemiring_apply`, `DirectSum.toSemiring_coe_addMonoidHom` (dropped 1)

- loogle `DirectSum.component` → `DirectSum.component`, `DirectSum.component_comp_lof_same`, `DirectSum.apply_eq_component`, `DirectSum.component.lof_self`, `DirectSum.ext_component`, `DirectSum.ext_component_iff`, `DirectSum.component.of`, `DirectSum.component_comp_lof`

- loogle `DirectSum.lof` → `DirectSum.lof`, `DirectSum.component_comp_lof_same`, `DirectSum.single_eq_lof`, `DirectSum.lof_apply`, `DirectSum.component.lof_self`, `DirectSum.lof_eq_of`, `DirectSum.component.of`, `DirectSum.component_comp_lof`

- loogle `DirectSum.of` → `DirectSum.of`, `DirectSum.of_injective`, `DirectSum.of_eq_same`, `DirectSum.support_of_subset`, `DirectSum.of_eq_of_ne`, `DirectSum.support_of`, `DirectSum.sum_univ_of`, `DirectSum.of_apply`

- loogle `AddMonoid.IsTorsion` → `AddMonoid.IsTorsion`

- loogle `IsAddTorsionFree` → `IsAddTorsionFree`, `IsAddTorsionFree.mk`, `isAddTorsionFree_iff`, `Function.Injective.isAddTorsionFree`, `neg_eq_self`, `neg_ne_self`, `self_eq_neg`, `self_ne_neg` (dropped 8)

- loogle `IsTorsion.iff` → (no hits) · error: unknown identifier 'IsTorsion.iff'

- loogle `IsAddTorsionFree nsmul_eq_zero` → (no hits) · error: Unknown identifier `nsmul_eq_zero`

</details>

<details>
<summary>attempt 2</summary>

```lean
theorem torsionFree_abelian_embeds_in_torsionFree_factor
    (A : Type*) (T B : Type u) [AddCommGroup A] [AddCommGroup T] [AddCommGroup B]
    [IsAddTorsionFree A] [IsAddTorsionFree B]
    (hT : AddMonoid.IsTorsion T)
    (h : ∃ f : A →+ DirectSum Bool (twoFamily T B), Function.Injective f) :
    ∃ g : A →+ B, Function.Injective g := by
  classical
  rcases h with ⟨f, hf⟩
  let p : DirectSum Bool (twoFamily T B) →+ B :=
    DirectSum.toAddMonoid (fun i =>
      match i with
      | false => 0
      | true => AddMonoidHom.id B)
  let g : A →+ B := p.comp f
  refine ⟨g, ?_⟩
  intro a b hab
  let x : A := a - b
  have hg : g x = 0 := by
    dsimp [x]
    rw [map_sub, hab, sub_self]
  have hp_apply (y : DirectSum Bool (twoFamily T B)) : p y = y true := by
    calc
      p y = p (∑ i, DirectSum.of (twoFamily T B) i (y i)) := by
        rw [DirectSum.sum_univ_of]
      _ = ∑ i, p (DirectSum.of (twoFamily T B) i (y i)) := by
        rw [map_sum]
      _ = y true := by
        simp [p, DirectSum.toAddMonoid_of, AddMonoidHom.id_apply]
  have hytrue : (f x) true = 0 := by
    have h' : p (f x) = 0 := by simpa [g] using hg
    rw [hp_apply (f x)] at h'
    exact h'
  have hy_eq : f x = DirectSum.of (twoFamily T B) false ((f x) false) := by
    ext i
    cases i
    · simp
    · simp [hytrue, DirectSum.of_apply]
  rcases hT ((f x) false) with ⟨n, hn, hnt⟩
  have key : ∀ k : ℕ,
      (fun y : T => (f x) false + y)^[k] 0 = k • (f x) false := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Function.iterate_succ_apply, ih, succ_nsmul]
      ac_rfl
  have hnsmul_c : n • (f x) false = 0 := by
    rw [← key n]
    exact hnt
  have hnsmul_fx : n • f x = 0 := by
    rw [hy_eq, ← map_nsmul, hnsmul_c, map_zero]
  have hn_x : n • x = 0 := by
    apply hf
    rw [map_nsmul, hnsmul_fx, map_zero]
  have hn0 : n ≠ 0 := ne_of_gt hn
  have htf := (isAddTorsionFree_iff A).mp (inferInstance : IsAddTorsionFree A)
  have hx0 : x = 0 := htf hn0 (AddCommute.refl x) (by rw [hn_x, nsmul_zero])
  have : a - b = 0 := by simpa [x] using hx0
  exact sub_eq_zero.mp this
```

Compiler feedback sent back to the model:

```
error at line 27, col 20:
unsolved goals
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
y : DirectSum Bool (twoFamily T B)
⊢ (AddMonoidHom.id B) (y true) = y true

error at line 40, col 20:
failed to synthesize instance of type class
  HAdd (twoFamily T B false) T ?m.261

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 43, col 11:
unsolved goals
case zero
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
hytrue : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x_1 => (f x) false + x_1) n 0
⊢ 0 = 0

error at line 57, col 30:
Application type mismatch: The argument
  AddCommute.refl x
has type
  AddCommute x x
but is expected to have type
  (fun a => n • a) ?m.395 = (fun a => n • a) ?m.396
in the application
  htf hn0 (AddCommute.refl x)
```

</details>

<details>
<summary>attempt 3</summary>

```lean
theorem torsionFree_abelian_embeds_in_torsionFree_factor
    (A : Type*) (T B : Type u) [AddCommGroup A] [AddCommGroup T] [AddCommGroup B]
    [IsAddTorsionFree A] [IsAddTorsionFree B]
    (hT : AddMonoid.IsTorsion T)
    (h : ∃ f : A →+ DirectSum Bool (twoFamily T B), Function.Injective f) :
    ∃ g : A →+ B, Function.Injective g := by
  classical
  rcases h with ⟨f, hf⟩
  let p : DirectSum Bool (twoFamily T B) →+ B :=
    DirectSum.toAddMonoid (fun i =>
      match i with
      | false => 0
      | true => AddMonoidHom.id B)
  let g : A →+ B := p.comp f
  refine ⟨g, ?_⟩
  intro a b hab
  let x : A := a - b
  have hg : g x = 0 := by
    dsimp [x]
    rw [map_sub, hab, sub_self]
  have hp_apply (y : DirectSum Bool (twoFamily T B)) : p y = y true := by
    calc
      p y = p (∑ i, DirectSum.of (twoFamily T B) i (y i)) := by
        rw [DirectSum.sum_univ_of]
      _ = ∑ i, p (DirectSum.of (twoFamily T B) i (y i)) := by
        rw [map_sum]
      _ = y true := by
        simp [p, DirectSum.toAddMonoid_of, AddMonoidHom.id_apply] <;> rfl
  have hytrue : (f x) true = 0 := by
    have h' : p (f x) = 0 := by simpa [g] using hg
    rw [hp_apply (f x)] at h'
    exact h'
  have hy_eq : f x = DirectSum.of (twoFamily T B) false ((f x) false) := by
    ext i
    cases i
    · simp
    · simp [hytrue, DirectSum.of_apply]
  let c : T := (f x) false
  rcases hT c with ⟨n, hn, hnt⟩
  have key : ∀ k : ℕ,
      (fun y : T => c + y)^[k] 0 = k • c := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih =>
      rw [Function.iterate_succ_apply, ih, succ_nsmul]
      ac_rfl
  have hnsmul_c : n • c = 0 := by
    rw [← key n]
    exact hnt
  have hnsmul_fx : n • f x = 0 := by
    rw [hy_eq, ← map_nsmul]
    have hc' : n • (f x) false = 0 := by simpa [c] using hnsmul_c
    rw [hc', map_zero]
  have hn_x : n • x = 0 := by
    apply hf
    rw [map_nsmul, hnsmul_fx, map_zero]
  have hn0 : n ≠ 0 := ne_of_gt hn
  have hx0 : x = 0 := by
    have hcomm : AddCommute x 0 := by simp [AddCommute]
    exact (isAddTorsionFree_iff A).mp (inferInstance : IsAddTorsionFree A)
      hn0 hcomm (by simpa using hn_x)
  have : a - b = 0 := by simpa [x] using hx0
  exact sub_eq_zero.mp this
```

Compiler feedback sent back to the model:

```
error at line 44, col 14:
Tactic `rfl` failed: The left-hand side
  (fun y => c + y)^[0] 0
is not definitionally equal to the right-hand side
  0 • c

case zero
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
hytrue : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
c : T := (f x) false
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x => c + x) n 0
⊢ (fun y => c + y)^[0] 0 = 0 • c

error at line 46, col 39:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  (fun y => c + y)^[k] 0
in the target expression
  (fun y => c + y)^[k] (c + 0) = (k + 1) • c

case succ
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
hytrue : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
c : T := (f x) false
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x => c + x) n 0
k : ℕ
ih : (fun y => c + y)^[k] 0 = k • c
⊢ (fun y => c + y)^[k] (c + 0) = (k + 1) • c

error at line 53, col 41:
Type mismatch: After simplification, term
  hnsmul_c
 has type
  @Eq T (n • (f x) false) 0
but is expected to have type
  @Eq (twoFamily T B false) (n • (f x) false) 0

error at line 62, col 10:
Application type mismatch: The argument
  hcomm
has type
  AddCommute x 0
but is expected to have type
  (fun a => n • a) ?m.415 = (fun a => n • a) ?m.416
in the application
  (isAddTorsionFree_iff A).mp inferInstance hn0 hcomm
```

</details>

<details>
<summary>attempt 4</summary>

```lean
namespace OneRootedMRegularTree

universe u

theorem torsionFree_abelian_embeds_in_torsionFree_factor
    (A : Type*) (T B : Type u) [AddCommGroup A] [AddCommGroup T] [AddCommGroup B]
    [IsAddTorsionFree A] [IsAddTorsionFree B]
    (hT : AddMonoid.IsTorsion T)
    (h : ∃ f : A →+ DirectSum Bool (twoFamily T B), Function.Injective f) :
    ∃ g : A →+ B, Function.Injective g := by
  classical
  rcases h with ⟨f, hf⟩
  let p : DirectSum Bool (twoFamily T B) →+ B :=
    DirectSum.toAddMonoid (fun i =>
      match i with
      | false => 0
      | true => AddMonoidHom.id B)
  let g : A →+ B := p.comp f
  refine ⟨g, ?_⟩
  intro a b hab
  let x : A := a - b
  have hg : g x = 0 := by
    dsimp [x]
    rw [map_sub, hab, sub_self]
  have hp_apply (y : DirectSum Bool (twoFamily T B)) : p y = y true := by
    calc
      p y = p (∑ i, DirectSum.of (twoFamily T B) i (y i)) := by
        rw [DirectSum.sum_univ_of]
      _ = ∑ i, p (DirectSum.of (twoFamily T B) i (y i)) := by
        rw [map_sum]
      _ = y true := by
        simp [p, DirectSum.toAddMonoid_of, AddMonoidHom.id_apply] <;> rfl
  have hytrue : (f x) true = 0 := by
    have h' : p (f x) = 0 := by simpa [g] using hg
    rw [hp_apply (f x)] at h'
    exact h'
  have hy_eq : f x = DirectSum.of (twoFamily T B) false ((f x) false) := by
    ext i
    cases i
    · simp
    · simp [hytrue, DirectSum.of_apply]
  let c : T := (f x) false
  have key : ∀ k : ℕ, (fun y : T => c + y)^[k] 0 = k • c := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Function.iterate_succ_apply', ih, succ_nsmul]
      exact add_comm c (k • c)
  rcases hT c with ⟨n, hn, hnt⟩
  have hnsmul_c : n • c = 0 := by
    rw [← key n]
    exact hnt
  have hnsmul_fx : n • f x = 0 := by
    rw [hy_eq, ← map_nsmul]
    have hc' : n • (f x) false = 0 := hnsmul_c
    rw [hc', map_zero]
  have hn_x : n • x = 0 := by
    apply hf
    rw [map_nsmul, hnsmul_fx, map_zero]
  have hn0 : n ≠ 0 := ne_of_gt hn
  have hx0 : x = 0 := by
    have heq : n • x = n • (0 : A) := by rw [nsmul_zero]; exact hn_x
    exact (isAddTorsionFree_iff A).mp (inferInstance : IsAddTorsionFree A) hn0
      (a := x) (b := 0) (by simp [AddCommute]) heq
  have : a - b = 0 := by simpa [x] using hx0
  exact sub_eq_zero.mp this

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
error at line 3, col 9:
a universe level named `u` has already been declared

error at line 65, col 12:
Application type mismatch: The argument
  x
has type
  A
of sort `Type u_1` but is expected to have type
  Prop
of sort `Type` in the application
  @Iff.mp x

error at line 65, col 21:
failed to synthesize instance of type class
  OfNat Prop 0
numerals are polymorphic in Lean, but the numeral `0` cannot be used in a context where the expected type is
  Prop
due to the absence of the instance above

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

</details>

<details>
<summary>attempt 5</summary>

```lean
namespace OneRootedMRegularTree

theorem torsionFree_abelian_embeds_in_torsionFree_factor
    (A : Type*) (T B : Type u) [AddCommGroup A] [AddCommGroup T] [AddCommGroup B]
    [IsAddTorsionFree A] [IsAddTorsionFree B]
    (hT : AddMonoid.IsTorsion T)
    (h : ∃ f : A →+ DirectSum Bool (twoFamily T B), Function.Injective f) :
    ∃ g : A →+ B, Function.Injective g := by
  classical
  rcases h with ⟨f, hf⟩
  let p : DirectSum Bool (twoFamily T B) →+ B :=
    DirectSum.toAddMonoid (fun i =>
      match i with
      | false => 0
      | true => AddMonoidHom.id B)
  let g : A →+ B := p.comp f
  refine ⟨g, ?_⟩
  intro a b hab
  let x : A := a - b
  have hg : g x = 0 := by
    dsimp [x]
    rw [map_sub, hab, sub_self]
  have hp_apply (y : DirectSum Bool (twoFamily T B)) : p y = y true := by
    calc
      p y = p (∑ i, DirectSum.of (twoFamily T B) i (y i)) := by
        rw [DirectSum.sum_univ_of]
      _ = ∑ i, p (DirectSum.of (twoFamily T B) i (y i)) := by
        rw [map_sum]
      _ = y true := by
        simp [p, DirectSum.toAddMonoid_of, AddMonoidHom.id_apply]
  have hytrue : (f x) true = 0 := by
    have h' : p (f x) = 0 := by simpa [g] using hg
    rw [hp_apply (f x)] at h'
    exact h'
  have hy_eq : f x = DirectSum.of (twoFamily T B) false ((f x) false) := by
    ext i
    cases i
    · simp
    · simp [hytrue, DirectSum.of_apply]
  let c : T := (f x) false
  rcases hT c with ⟨n, hn, hnt⟩
  have hn0 : n ≠ 0 := ne_of_gt hn
  have hnsmul_fx : n • f x = 0 := by
    rw [hy_eq]
    rw [← map_nsmul]
    rw [hnt, map_zero]
  have hn_x : n • x = 0 := by
    apply hf
    rw [map_nsmul, hnsmul_fx, map_zero]
  have hx0 : x = 0 := by
    have hiff := (isAddTorsionFree_iff A).mp (inferInstance : IsAddTorsionFree A)
    exact hiff hn0 (add_comm x 0) (by simpa using hn_x)
  have : a - b = 0 := by simpa [x] using hx0
  exact sub_eq_zero.mp this

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
error at line 29, col 20:
unsolved goals
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
y : DirectSum Bool (twoFamily T B)
⊢ (AddMonoidHom.id B) (y true) = y true

error at line 46, col 8:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  (fun x => c + x)^[n] 0
in the target expression
  (DirectSum.of (twoFamily T B) false) (n • (f x) false) = 0

A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
hytrue : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
c : T := (f x) false
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x => c + x) n 0
hn0 : n ≠ 0
⊢ (DirectSum.of (twoFamily T B) false) (n • (f x) false) = 0

Note: The target expression is not type-correct under the `instances` transparency level, which may have triggered the failure. This is usually caused by unfolding of semireducible definitions in prior tactic steps. Use `set_option linter.tacticCheckInstances true` to investigate the source of the issue.
Full error:
  Application type mismatch: The argument
    f x
  has type
    DirectSum Bool (twoFamily T B)
  but is expected to have type
    Π₀ (i : Bool), twoFamily T B i
  in the application
    ⇑(f x)

error at line 52, col 10:
Function expected at
  hiff hn0 ?m.346
but this term has type
  ?m.340 = ?m.341

Note: Expected a function because this term is being applied to the argument
  (by simpa using hn_x)

error at line 52, col 19:
Application type mismatch: The argument
  add_comm x 0
has type
  x + 0 = 0 + x
but is expected to have type
  (fun a => n • a) ?m.340 = (fun a => n • a) ?m.341
in the application
  hiff hn0 (add_comm x 0)
```

</details>

<details>
<summary>attempt 6</summary>

```lean
namespace OneRootedMRegularTree

universe u

theorem torsionFree_abelian_embeds_in_torsionFree_factor
    (A : Type*) (T B : Type u) [AddCommGroup A] [AddCommGroup T] [AddCommGroup B]
    [IsAddTorsionFree A] [IsAddTorsionFree B]
    (hT : AddMonoid.IsTorsion T)
    (h : ∃ f : A →+ DirectSum Bool (twoFamily T B), Function.Injective f) :
    ∃ g : A →+ B, Function.Injective g := by
  classical
  rcases h with ⟨f, hf⟩
  let p : DirectSum Bool (twoFamily T B) →+ B :=
    DirectSum.toAddMonoid (fun i =>
      match i with
      | false => 0
      | true => AddMonoidHom.id B)
  let g : A →+ B := p.comp f
  refine ⟨g, ?_⟩
  intro a b hab
  let x : A := a - b
  have hg : g x = 0 := by
    simp only [x, map_sub, hab, sub_self]
  have hp_apply : ∀ y : DirectSum Bool (twoFamily T B), p y = y true := by
    intro y
    simp only [p]
    conv_lhs => rw [← DirectSum.sum_univ_of y]
    rw [map_sum, Fintype.sum_bool]
    rw [DirectSum.toAddMonoid_of, DirectSum.toAddMonoid_of]
    change (0 : B) + y true = y true
    exact zero_add _
  have hytrue : (f x) true = 0 := by
    have h' : p (f x) = 0 := by
      simpa only [g, AddMonoidHom.comp_apply] using hg
    rwa [hp_apply (f x)] at h'
  have hy_eq : f x = DirectSum.of (twoFamily T B) false ((f x) false) := by
    ext i
    cases i
    · simp
    · simp [hytrue, DirectSum.of_apply]
  let c : T := (f x) false
  rcases hT c with ⟨n, hn, hnt⟩
  have hn0 : n ≠ 0 := by omega
  have hiter : ∀ k : ℕ, (fun y : T => c + y)^[k] 0 = k • c := by
    intro k
    induction k with
    | zero => simp
    | succ m ih =>
      rw [Function.iterate_succ_apply, ih, add_nsmul, one_nsmul]
      exact (add_comm (m • c) c).symm
  have hnsmul : n • c = 0 := by
    rw [← hiter n]
    exact hnt
  have hnsmul_fx : n • f x = 0 := by
    rw [hy_eq, ← map_nsmul, show n • ((f x) false) = 0 from hnsmul]
    simp
  have hn_x : n • x = 0 := by
    apply hf
    simp [map_nsmul, hnsmul_fx]
  have hx0 : x = 0 := by
    have hfree : ∀ ⦃n : ℕ⦄, n ≠ 0 → ∀ ⦃a b : A⦄, AddCommute a b → n • a = n • b → a = b :=
      (isAddTorsionFree_iff A).mp (inferInstance : IsAddTorsionFree A)
    exact hfree hn0 (add_comm x 0) (by simpa using hn_x)
  have hab0 : a - b = 0 := by simpa only [x] using hx0
  exact sub_eq_zero.mp hab0

end OneRootedMRegularTree
```

Compiler feedback sent back to the model:

```
error at line 3, col 9:
a universe level named `u` has already been declared

error at line 30, col 11:
failed to synthesize instance of type class
  HAdd B (twoFamily T B true) ?m.146

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 49, col 39:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  (fun y => c + y)^[m] 0
in the target expression
  (fun y => c + y)^[m] (c + 0) = (m + 1) • c

case succ
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
hytrue : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
c : T := (f x) false
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x => c + x) n 0
hn0 : n ≠ 0
m : ℕ
ih : (fun y => c + y)^[m] 0 = m • c
⊢ (fun y => c + y)^[m] (c + 0) = (m + 1) • c

error at line 62, col 6:
Type mismatch
  (isAddTorsionFree_iff A).mp inferInstance
has type
  ∀ ⦃n : ℕ⦄, n ≠ 0 → Function.Injective fun a => n • a
but is expected to have type
  ∀ ⦃n : ℕ⦄, n ≠ 0 → ∀ ⦃a b : A⦄, AddCommute a b → n • a = n • b → a = b
```

</details>

<details>
<summary>attempt 7</summary>

```lean
theorem torsionFree_abelian_embeds_in_torsionFree_factor
    (A : Type*) (T B : Type u) [AddCommGroup A] [AddCommGroup T] [AddCommGroup B]
    [IsAddTorsionFree A] [IsAddTorsionFree B]
    (hT : AddMonoid.IsTorsion T)
    (h : ∃ f : A →+ DirectSum Bool (twoFamily T B), Function.Injective f) :
    ∃ g : A →+ B, Function.Injective g := by
  classical
  rcases h with ⟨f, hf⟩
  let p : DirectSum Bool (twoFamily T B) →+ B :=
    DirectSum.toAddMonoid (fun i =>
      match i with
      | false => 0
      | true => AddMonoidHom.id B)
  let g : A →+ B := p.comp f
  refine ⟨g, ?_⟩
  intro a b hab
  let x : A := a - b
  have hg : g x = 0 := by
    simp only [x, map_sub, hab, sub_self]
  have hp_apply : ∀ y : DirectSum Bool (twoFamily T B), p y = y true := by
    intro y
    rw [← DirectSum.sum_univ_of y]
    rw [map_sum, Fintype.sum_bool]
    rw [DirectSum.toAddMonoid_of, DirectSum.toAddMonoid_of]
    simpa [twoFamily] using zero_add (y true)
  have hytrue : (f x) true = 0 := by
    have h' : p (f x) = 0 := by
      simpa only [g, AddMonoidHom.comp_apply] using hg
    rwa [hp_apply (f x)] at h'
  have hy_eq : f x = DirectSum.of (twoFamily T B) false ((f x) false) := by
    rw [← DirectSum.sum_univ_of (f x)]
    rw [Fintype.sum_bool]
    simp [hytrue]
  let c : T := (f x) false
  rcases hT c with ⟨n, hn, hnt⟩
  have hn0 : n ≠ 0 := by omega
  have hiter : ∀ k : ℕ, ∀ y : T, (fun z : T => c + z)^[k] y = k • c + y := by
    intro k
    induction k with
    | zero =>
      intro y
      simp
    | succ m ih =>
      intro y
      rw [Function.iterate_succ_apply, ih, add_nsmul, one_nsmul]
      abel
  have hnsmul : n • c = 0 := by
    rw [← hiter n 0]
    exact hnt
  have hnsmul_fx : n • f x = 0 := by
    rw [hy_eq, ← map_nsmul, hnsmul]
    simp
  have hn_x : n • x = 0 := by
    apply hf
    simpa [map_nsmul] using hnsmul_fx
  have hx0 : x = 0 :=
    IsAddTorsionFree.eq_of_nsmul_eq_nsmul_of_addCommute hn0 (add_comm x 0) (by simpa using hn_x)
  have hab0 : a - b = 0 := by simpa only [x] using hx0
  exact sub_eq_zero.mp hab0
```

Compiler feedback sent back to the model:

```
error at line 25, col 4:
Type mismatch: After simplification, term
  zero_add (y true)
 has type
  0 + y true = y true
but is expected to have type
  (AddMonoidHom.id B) (y true) + 0 (y false) =
    ((DirectSum.of (twoFamily T B) true) (y true) + (DirectSum.of (twoFamily T B) false) (y false)) true

error at line 48, col 8:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  n • c + 0
in the target expression
  n • c = 0

A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
hytrue : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
c : T := (f x) false
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x => c + x) n 0
hn0 : n ≠ 0
hiter : ∀ (k : ℕ) (y : T), (fun z => c + z)^[k] y = k • c + y
⊢ n • c = 0

error at line 51, col 28:
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  n • c
in the target expression
  (DirectSum.of (twoFamily T B) false) (n • (f x) false) = 0

A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hg : g x = 0
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
hytrue : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
c : T := (f x) false
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x => c + x) n 0
hn0 : n ≠ 0
hiter : ∀ (k : ℕ) (y : T), (fun z => c + z)^[k] y = k • c + y
hnsmul : n • c = 0
⊢ (DirectSum.of (twoFamily T B) false) (n • (f x) false) = 0

Note: The target expression is not type-correct under the `instances` transparency level, which may have triggered the failure. This is usually caused by unfolding of semireducible definitions in prior tactic steps. Use `set_option linter.tacticCheckInstances true` to investigate the source of the issue.
Full error:
  Application type mismatch: The argument
    f x
  has type
    DirectSum Bool (twoFamily T B)
  but is expected to have type
    Π₀ (i : Bool), twoFamily T B i
  in the application
    ⇑(f x)

error at line 57, col 4:
Unknown constant `IsAddTorsionFree.eq_of_nsmul_eq_nsmul_of_addCommute`
```

</details>

<details>
<summary>attempt 8</summary>

```lean
theorem torsionFree_abelian_embeds_in_torsionFree_factor
    (A : Type*) (T B : Type u) [AddCommGroup A] [AddCommGroup T] [AddCommGroup B]
    [IsAddTorsionFree A] [IsAddTorsionFree B]
    (hT : AddMonoid.IsTorsion T)
    (h : ∃ f : A →+ DirectSum Bool (twoFamily T B), Function.Injective f) :
    ∃ g : A →+ B, Function.Injective g := by
  classical
  rcases h with ⟨f, hf⟩
  let p : DirectSum Bool (twoFamily T B) →+ B :=
    DirectSum.toAddMonoid (fun i =>
      match i with
      | false => 0
      | true => AddMonoidHom.id B)
  have hp_apply : ∀ y : DirectSum Bool (twoFamily T B), p y = y true := by
    intro y
    conv_lhs => rw [← DirectSum.sum_univ_of y]
    rw [map_sum, Fintype.sum_bool]
    rw [DirectSum.toAddMonoid_of, DirectSum.toAddMonoid_of]
    simp
  let g : A →+ B := p.comp f
  refine ⟨g, ?_⟩
  intro a b hab
  set x : A := a - b with hx
  have hgx : g x = 0 := by
    rw [hx, map_sub, hab, sub_self]
  have hfx_true : (f x) true = 0 := by
    have h1 : p (f x) = 0 := by
      simpa only [g, AddMonoidHom.comp_apply] using hgx
    rw [← hp_apply (f x)]
    exact h1
  have hy_eq : f x = DirectSum.of (twoFamily T B) false ((f x) false) := by
    conv_lhs => rw [← DirectSum.sum_univ_of (f x)]
    rw [Fintype.sum_bool, hfx_true]
    simp
  obtain ⟨n, hn, hnt⟩ := hT ((f x) false)
  have hn0 : n ≠ 0 := by omega
  have hiter : ∀ k : ℕ, (fun z : T => ((f x) false) + z)^[k] 0 = k • ((f x) false) := by
    intro k
    induction k with
    | zero => simp
    | succ m ih =>
      rw [Function.iterate_succ_apply, ih, add_nsmul, one_nsmul]
      abel
  have hn_c : n • ((f x) false) = 0 := by
    first
    | exact hnt
    | simpa only [Function.IsPeriodicPt, hiter n] using hnt
  have hnsmul_fx : n • f x = 0 := by
    rw [hy_eq, ← map_nsmul (DirectSum.of (twoFamily T B) false) n ((f x) false), hn_c]
    simp
  have hn_x : n • x = 0 := by
    apply hf
    simp [map_nsmul, hnsmul_fx]
  have hx0 : x = 0 := by
    have htfree := (isAddTorsionFree_iff A).mp (inferInstance : IsAddTorsionFree A)
    exact htfree hn0 (by simp [AddCommute]) (by simpa using hn_x)
  have hab0 : a - b = 0 := by rw [← hx]; exact hx0
  exact sub_eq_zero.mp hab0
```

Compiler feedback sent back to the model:

```
error at line 14, col 72:
unsolved goals
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
y : DirectSum Bool (twoFamily T B)
⊢ (AddMonoidHom.id B) (y true) = y true

error at line 37, col 38:
failed to synthesize instance of type class
  HAdd (twoFamily T B false) T ?m.251

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.

error at line 40, col 11:
unsolved goals
case zero
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hx : x = a - b
hgx : g x = 0
hfx_true : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x_1 => (f x) false + x_1) n 0
hn0 : n ≠ 0
⊢ 0 = 0

error at line 47, col 6:
Type mismatch: After simplification, term
  hnt
 has type
  Function.IsFixedPt (fun x_1 => (f x) false + x_1)^[n] 0
but is expected to have type
  n • (f x) false = 0

error at line 56, col 10:
Function expected at
  htfree hn0 ?m.358
but this term has type
  ?m.356 = ?m.357

Note: Expected a function because this term is being applied to the argument
  (by simpa using hn_x)

error at line 56, col 22:
unsolved goals
A : Type u_1
T B : Type u
inst✝⁴ : AddCommGroup A
inst✝³ : AddCommGroup T
inst✝² : AddCommGroup B
inst✝¹ : IsAddTorsionFree A
inst✝ : IsAddTorsionFree B
hT : AddMonoid.IsTorsion T
f : A →+ DirectSum Bool (twoFamily T B)
hf : Function.Injective ⇑f
p : DirectSum Bool (twoFamily T B) →+ B :=
  DirectSum.toAddMonoid fun i =>
    match i with
    | false => 0
    | true => AddMonoidHom.id B
hp_apply : ∀ (y : DirectSum Bool (twoFamily T B)), p y = y true
g : A →+ B := p.comp f
a b : A
hab : g a = g b
x : A := a - b
hx : x = a - b
hgx : g x = 0
hfx_true : (f x) true = 0
hy_eq : f x = (DirectSum.of (twoFamily T B) false) ((f x) false)
n : ℕ
hn : n > 0
hnt : Function.IsPeriodicPt (fun x_1 => (f x) false + x_1) n 0
hn0 : n ≠ 0
hiter : ∀ (k : ℕ), (fun z => sorry)^[k] 0 = k • (f x) false
hn_c : n • (f x) false = 0
hnsmul_fx : n • f x = 0
hn_x : n • x = 0
htfree : ∀ ⦃n : ℕ⦄, n ≠ 0 → Function.Injective fun a => n • a
⊢ n • ?m.356 = n • ?m.357
```

</details>
