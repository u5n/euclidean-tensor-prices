module

public import Init

/-!
Finite cut inequalities, two-hub estimates and Boolean changes of basis.
All carrier types are arbitrary. Boolean-valued cuts represent their two sides.
-/

namespace PriceBarrier

variable {A B C V : Type}

/-- A split crosses a set if some two members lie on different sides. -/
public def crosses (s : V → Bool) (X : V → Prop) : Prop :=
  ∃ x y, X x ∧ X y ∧ s x ≠ s y

/-- Sum of the natural weights of the splits crossing the given set. -/
public noncomputable def diversity (cuts : List ((V → Bool) × Nat)) (X : V → Prop) : Nat := by
  classical
  exact (cuts.map (fun e => if crosses e.1 X then e.2 else 0)).sum

/-- Two predicates omitting the first and second inputs suffice precisely for
relations whose fibers over the shared view are rectangles. -/
public theorem twoViewCriterion (R : A → B → C → Prop) :
    (∃ (U : B → C → Prop) (V' : A → C → Prop),
      ∀ a b c, R a b c ↔ U b c ∧ V' a c) ↔
    (∀ a a' b b' c, R a b' c → R a' b c → R a b c) := by
  constructor
  · rintro ⟨U, V', eqn⟩ a a' b b' c h₁ h₂
    apply (eqn a b c).mpr
    constructor
    · exact ((eqn a' b c).mp h₂).left
    · exact ((eqn a b' c).mp h₁).right
  · intro close
    let left (b : B) (c : C) := ∃ a, R a b c
    let right (a : A) (c : C) := ∃ b, R a b c
    refine ⟨left, right, ?_⟩
    intro a b c
    constructor
    · intro h
      exact ⟨⟨a, h⟩, ⟨b, h⟩⟩
    · rintro ⟨⟨a', ha⟩, ⟨b', hb⟩⟩
      exact close a a' b b' c hb ha

/-- A unique completion of the common coordinates makes the two view tests exact. -/
public theorem overlap (R : A → B → C → Prop)
    (unique : ∀ a a' b b' c, R a b c → R a' b' c → a = a' ∧ b = b') (a : A) (b : B) (c : C) :
    R a b c ↔ (∃ a', R a' b c) ∧ (∃ b', R a b' c) := by
  constructor
  · intro h
    exact ⟨⟨a,h⟩, ⟨b,h⟩⟩
  · rintro ⟨⟨x,hx⟩, ⟨y,hy⟩⟩
    have hb := (unique a x y b c hy hx).2
    rw [hb] at hy
    exact hy

/-- In the enlarged third leg the two-cylinder lift has exactly the input
as its tag at an accepted point, and no tag at a rejected point. -/
public theorem taggedLift (R : A → B → C → Prop) :
    ∃ (U : B → A × C → Prop) (V' : A → A × C → Prop),
    ∀ a b c t, U b (t,c) ∧ V' a (t,c) ↔ t = a ∧ R a b c := by
  let U (b : B) (z : A × C) := R z.1 b z.2
  let W (a : A) (z : A × C) := z.1 = a
  refine ⟨U, W, ?_⟩
  intro a b c t
  change R t b c ∧ t = a ↔ t = a ∧ R a b c
  constructor
  · rintro ⟨h, rfl⟩
    exact ⟨rfl,h⟩
  · rintro ⟨rfl,h⟩
    exact ⟨h,rfl⟩

/-- No sound hardness test can both persist under tagged extensions and
exclude every two-cylinder intersection of the enlarged format. -/
public theorem liftObstruction
    (P : (A → B → C → Prop) → Prop) (Q : (A → B → A × C → Prop) → Prop)
    (stable : ∀ R G, (∀ a b c t, G a b (t,c) ↔ t = a ∧ R a b c) → P R → Q G)
    (easy : ∀ (U : B → A × C → Prop) (W : A → A × C → Prop),
      ¬Q (fun a b z => U b z ∧ W a z)) :
    ∀ R, ¬ P R := by
  intro R hp
  let G (a : A) (b : B) (z : A × C) := R z.1 b z.2 ∧ z.1 = a
  have erases : ∀ a b c t, G a b (t,c) ↔ t = a ∧ R a b c := by
    intro a b c t
    change R t b c ∧ t = a ↔ t = a ∧ R a b c
    by_cases h : t = a
    · subst t
      simp
    · simp [h]
  have hq := stable R G erases hp
  exact easy (fun b z => R z.1 b z.2) (fun a z => z.1 = a) hq

/-- Connectivity here means that every edge-invariant Boolean function is
constant. A boundary then determines its cut up to complementation. -/
public theorem boundaryRigidity (edge : V → V → Prop) (root : V)
    (connected : ∀ f : V → Bool, (∀ i j, edge i j → f i = f j) → ∀ i, f i = f root)
    (x y : V → Bool)
    (same : ∀ i j, edge i j → (x i = x j ↔ y i = y j)) :
    x = y ∨ x = fun i => !(y i) := by
  let f (i : V) := x i == y i
  have fixed : ∀ i j, edge i j → f i = f j := by
    intro i j e
    have a := same i j e
    unfold f
    revert a
    cases x i <;> cases x j <;> cases y i <;> cases y j <;> decide
  have uniform := connected f fixed
  cases h : f root
  · right
    funext i
    have hi : (x i == y i) = false := (uniform i).trans h
    revert hi
    cases x i <;> cases y i <;> decide
  · left
    funext i
    exact eq_of_beq ((uniform i).trans h)

/-- Nonnegative integral split diversities are submodular on intersecting pairs. -/
public theorem splitSubmodular (cuts : List ((V → Bool) × Nat)) (X Y : V → Prop)
    (meet : ∃ z, X z ∧ Y z) :
    diversity cuts (fun i => X i ∨ Y i) + diversity cuts (fun i => X i ∧ Y i)
      ≤ diversity cuts X + diversity cuts Y := by
  classical
  obtain ⟨z,hx,hy⟩ := meet
  induction cuts with
  | nil => simp [diversity]
  | cons a rest ih =>
    obtain ⟨s,w⟩ := a
    have hu : crosses s (fun i => X i ∨ Y i) → crosses s X ∨ crosses s Y := by
      rintro ⟨i,j,hi,hj,ne⟩
      have atZ : ∀ v, X v ∨ Y v → s v ≠ s z → crosses s X ∨ crosses s Y := by
        intro v hv hne
        cases hv with
        | inl h => exact .inl ⟨v,z,h,hx,hne⟩
        | inr h => exact .inr ⟨v,z,h,hy,hne⟩
      by_cases h : s i = s z
      · exact atZ j hj (fun hjz => ne (h.trans hjz.symm))
      · exact atZ i hi h
    have hi : crosses s (fun i => X i ∧ Y i) → crosses s X ∧ crosses s Y := by
      rintro ⟨i,j,h,g,ne⟩
      exact ⟨⟨i,j,h.1,g.1,ne⟩,⟨i,j,h.2,g.2,ne⟩⟩
    simp only [diversity, List.map_cons, List.sum_cons] at ih ⊢
    by_cases x : crosses s X
    · by_cases y : crosses s Y
      · simp only [ite_eq_left x,ite_eq_left y]
        split <;> split <;> omega
      · have n : ¬crosses s (fun i => X i ∧ Y i) := fun h => y (hi h).2
        simp only [ite_eq_left x,ite_eq_right y,ite_eq_right n]
        split <;> omega
    · have n : ¬crosses s (fun i => X i ∧ Y i) := fun h => x (hi h).1
      by_cases y : crosses s Y
      · simp only [ite_eq_right x,ite_eq_left y,ite_eq_right n]
        split <;> omega
      · have u : ¬crosses s (fun i => X i ∨ Y i) := fun h => (hu h).elim x y
        simp only [ite_eq_right x,ite_eq_right y,ite_eq_right n,ite_eq_right u]
        omega

/-- The number of entries of a list lying across a split from a proposed center.
Repetition of a site records its multiplicity. -/
public def oppositeCount (xs : List V) (z : V) (s : V → Bool) : Nat :=
  (xs.filter (fun v => s v != s z)).length

/-- Total number of sites on the side containing the proposed center. -/
public def sameCount (xs : List V) (z : V) (s : V → Bool) : Nat :=
  (xs.filter (fun v => s v == s z)).length

/-- Additive cost of sending to all sites from one common center. -/
public def star (xs : List V) (z : V) (cuts : List ((V → Bool) × Nat)) : Nat :=
  (cuts.map (fun e => e.2 * oppositeCount xs z e.1)).sum

/-- Sum of the independent minority costs. The center names the two sides. -/
public def minority (xs : List V) (z : V) (cuts : List ((V → Bool) × Nat)) : Nat :=
  (cuts.map (fun e => e.2 * min (oppositeCount xs z e.1) (sameCount xs z e.1))).sum

/-- The finite cut form of the median bound. -/
public theorem minority_le_star (xs : List V) (z : V) (cuts : List ((V → Bool) × Nat)) :
    minority xs z cuts ≤ star xs z cuts := by
  induction cuts with
  | nil => exact Nat.le_refl 0
  | cons e es ih =>
    simp only [minority, star, List.map_cons, List.sum_cons] at ih ⊢
    exact Nat.add_le_add (Nat.mul_le_mul_left _ (Nat.min_le_left _ _)) ih

/-- A common center attains the sum of independent optima exactly when
each positively weighted split has at most half the entries opposite it. -/
public theorem star_tight_iff (xs : List V) (z : V) (cuts : List ((V → Bool) × Nat)) :
    star xs z cuts = minority xs z cuts ↔
    ∀ e ∈ cuts, 0 < e.2 → oppositeCount xs z e.1 ≤ sameCount xs z e.1 := by
  induction cuts with
  | nil => simp [star, minority]
  | cons e rest ih =>
    rw [List.forall_mem_cons, ← ih]
    change e.2 * oppositeCount xs z e.1 + star xs z rest =
        e.2 * min (oppositeCount xs z e.1) (sameCount xs z e.1) + minority xs z rest ↔ _
    have lower := minority_le_star xs z rest
    constructor
    · intro total
      have bound := Nat.mul_le_mul_left e.2
        (Nat.min_le_left (oppositeCount xs z e.1) (sameCount xs z e.1))
      refine ⟨?_, by omega⟩
      intro pos
      apply Nat.le_of_not_gt
      intro lt
      have strict := Nat.mul_lt_mul_of_pos_left lt pos
      rw [Nat.min_eq_right (Nat.le_of_lt lt)] at total
      omega
    · rintro ⟨first, tail⟩
      rw [tail]
      by_cases pos : 0 < e.2
      · rw [Nat.min_eq_left (first pos)]
      · have w : e.2 = 0 := by omega
        simp [w]


/-- Total integral charge, keeping vertex identities even when values coincide. -/
public def charge (w : V → Int) (xs : List V) : Int := (xs.map w).sum

private theorem charge_perm (w : V → Int) {l t : List V} (p : l.Perm t) :
    charge w l = charge w t := by
  induction p with
  | nil => rfl
  | cons _ _ h => simp only [charge, List.map_cons, List.sum_cons] at *; omega
  | swap => simp only [charge, List.map_cons, List.sum_cons]; omega
  | trans _ _ h g => exact h.trans g

private theorem charge_append (w : V → Int) (l t : List V) :
    charge w (l ++ t) = charge w l + charge w t := by
  simp [charge, List.sum_append]

private def states (w : V → Int) : Int → List V → List Int
  | _, [] => []
  | z, x :: xs => z :: states w (z + w x) xs

private theorem state_count (w : V → Int) (z : Int) (xs : List V) :
    (states w z xs).length = xs.length := by
  induction xs generalizing z with
  | nil => rfl
  | cons _ _ ih => simp [states, ih]

private theorem next_entry (w : V → Int) (xs : List V) (ne : xs ≠ [])
    (z : Int) (t : z + charge w xs = 0) :
    ∃ x ∈ xs, (0 < z → w x < 0) ∧ (z < 0 → 0 < w x) := by
  by_cases h : 0 < z
  · by_cases g : ∃ x ∈ xs, w x < 0
    · obtain ⟨x,hx,hv⟩ := g
      exact ⟨x,hx,by omega,by omega⟩
    have aux : ∀ ys : List V, (¬ ∃ x ∈ ys, w x < 0) → 0 ≤ charge w ys := by
      intro ys
      induction ys with
      | nil => intro; exact Int.le_refl 0
      | cons x ys ih =>
        intro hn
        have ha : ¬ w x < 0 := fun hw => hn ⟨x,by simp,hw⟩
        have hb := ih (by rintro ⟨u,hu,hw⟩; exact hn ⟨u,by simp [hu],hw⟩)
        change 0 ≤ w x + charge w ys
        omega
    have := aux xs g
    omega
  by_cases h' : z < 0
  · by_cases g : ∃ x ∈ xs, 0 < w x
    · obtain ⟨x,hx,hv⟩ := g
      exact ⟨x,hx,by omega,by omega⟩
    have aux : ∀ ys : List V, (¬ ∃ x ∈ ys, 0 < w x) → charge w ys ≤ 0 := by
      intro ys
      induction ys with
      | nil => intro; exact Int.le_refl 0
      | cons x ys ih =>
        intro hn
        have ha : ¬ 0 < w x := fun hw => hn ⟨x,by simp,hw⟩
        have hb := ih (by rintro ⟨u,hu,hw⟩; exact hn ⟨u,by simp [hu],hw⟩)
        change w x + charge w ys ≤ 0
        omega
    have := aux xs g
    omega
  obtain ⟨x,hx⟩ := List.exists_mem_of_ne_nil xs ne
  exact ⟨x,hx,by omega,by omega⟩

private theorem bounded_walk (w : V → Int) (b : Nat) (n : Nat)
    (xs : List V) (len : xs.length ≤ n)
    (small : ∀ i ∈ xs, -(b : Int) ≤ w i ∧ w i ≤ (b : Int))
    (z : Int) (hz : -(b : Int) ≤ z ∧ z ≤ (b : Int)) (t : z + charge w xs = 0) :
    ∃ ys, xs.Perm ys ∧ ∀ s ∈ states w z ys, -(b : Int) ≤ s ∧ s ≤ (b : Int) := by
  induction n generalizing xs z with
  | zero =>
    have h : xs = [] := List.length_eq_zero_iff.mp (by omega)
    exact ⟨xs,.refl _,by simp [h,states]⟩
  | succ n ih =>
    by_cases empty : xs = []
    · exact ⟨xs,.refl _,by simp [empty,states]⟩
    obtain ⟨x,hx,neg,pos⟩ := next_entry w xs empty z t
    have wx := small x hx
    obtain ⟨l,r,he⟩ := List.append_of_mem hx
    have perm : xs.Perm (x :: (l ++ r)) := he ▸ List.perm_middle
    have length := perm.length_eq
    rw [List.length_cons] at length
    rw [charge_perm w perm] at t
    change z + (w x + charge w (l ++ r)) = 0 at t
    obtain ⟨ys,p,hs⟩ := ih (l ++ r) (by omega)
      (fun i hi => small i (perm.mem_iff.mpr (List.mem_cons_of_mem _ hi)))
      (z + w x) (by omega) (by omega)
    refine ⟨x :: ys,perm.trans (.cons x p),?_⟩
    intro s h
    rcases List.mem_cons.mp h with h | h
    · exact h.symm ▸ hz
    · exact hs s h

private theorem prior_state (w : V → Int) (xs : List V) (s z : Int)
    (h : s ∈ states w z xs) :
    ∃ l r, xs = l ++ r ∧ r ≠ [] ∧ s = z + charge w l := by
  induction xs generalizing z with
  | nil => simp [states] at h
  | cons x xs ih =>
    rcases List.mem_cons.mp h with h | h
    · exact ⟨[],x :: xs,rfl,by simp,by simpa [charge] using h⟩
    obtain ⟨l,r,eq,ne,hs⟩ := ih _ h
    refine ⟨x :: l,r,by rw [eq,List.cons_append],ne,?_⟩
    change s = z + (w x + charge w l)
    omega

private theorem repeated_state (w : V → Int) (xs : List V) (z : Int)
    (h : ¬ (states w z xs).Nodup) :
    ∃ l block r, xs = l ++ block ++ r ∧ block ≠ [] ∧ r ≠ [] ∧ charge w block = 0 := by
  induction xs generalizing z with
  | nil => simp [states] at h
  | cons x xs ih =>
    rw [states,List.nodup_cons] at h
    by_cases dup : z ∈ states w (z + w x) xs
    · obtain ⟨l,r,eq,ne,hs⟩ := prior_state w xs _ _ dup
      refine ⟨[],x :: l,r,by rw [eq]; rfl,by simp,ne,?_⟩
      change w x + charge w l = 0
      omega
    obtain ⟨l,g,r,eq,ng,nr,hg⟩ := ih _ (fun nd => h ⟨dup,nd⟩)
    exact ⟨x :: l,g,r,by rw [eq]; rfl,ng,nr,hg⟩

/-- Any bounded zero-sum list can be reordered and partitioned into short
nonempty zero-sum blocks. The bound depends only on the largest charge. -/
public theorem boundedZeroPartition (w : V → Int) (b : Nat) (xs : List V)
    (small : ∀ i ∈ xs, -(b : Int) ≤ w i ∧ w i ≤ (b : Int))
    (zero : charge w xs = 0) :
    ∃ groups : List (List V), xs.Perm groups.flatten ∧
      ∀ g ∈ groups, 0 < g.length ∧ g.length ≤ 2*b+1 ∧ charge w g = 0 := by
  suffices aux : ∀ n : Nat, ∀ ys : List V, ys.length ≤ n →
      (∀ i ∈ ys, -(b : Int) ≤ w i ∧ w i ≤ (b : Int)) → charge w ys = 0 →
      ∃ groups : List (List V), ys.Perm groups.flatten ∧
        ∀ g ∈ groups, 0 < g.length ∧ g.length ≤ 2*b+1 ∧ charge w g = 0 from
    aux _ xs (Nat.le_refl _) small zero
  intro n
  induction n with
  | zero =>
    intro ys len _ _
    have eq : ys = [] := List.length_eq_zero_iff.mp (by omega)
    exact ⟨[],by simp [eq]⟩
  | succ n ih =>
    intro ys len sm zs
    by_cases h : ys = []
    · exact ⟨[],by simp [h]⟩
    by_cases short : ys.length ≤ 2*b+1
    · exact ⟨[ys], by simp [short,zs,List.length_pos_iff.mpr h]⟩
    obtain ⟨path,perm,ok⟩ := bounded_walk w b ys.length ys (Nat.le_refl _) sm 0
      (by omega) (by omega)
    have cnt := perm.length_eq
    have dup : ¬(states w 0 path).Nodup := by
      intro nd
      let range := (List.range (2*b+1)).map (fun i : Nat => (i : Int) - (b : Int))
      have sub : states w 0 path ⊆ range := by
        intro s hs
        have bounds := ok s hs
        exact List.mem_map.mpr ⟨(s+b).toNat,List.mem_range.mpr (by omega),by omega⟩
      have hle := nd.length_le_of_subset sub
      simp only [state_count,range,List.length_map,List.length_range] at hle
      omega
    obtain ⟨l,g,r,eq,ng,nr,hg⟩ := repeated_state w path 0 dup
    have rearrange : ys.Perm (g ++ (l ++ r)) := by
      rw [eq] at perm
      rw [←List.append_assoc]
      exact perm.trans (List.perm_append_comm.append_right r)
    have bound := rearrange.length_eq
    simp only [List.length_append] at bound
    have rg := List.length_pos_iff.mpr ng
    have rr := List.length_pos_iff.mpr nr
    rw [charge_perm w rearrange,charge_append,hg] at zs
    obtain ⟨p,hp,ap⟩ := ih g (by omega)
      (fun i hi => sm i (rearrange.mem_iff.mpr (List.mem_append_left _ hi))) hg
    obtain ⟨q,hq,aq⟩ := ih (l ++ r) (by rw [List.length_append]; omega)
      (fun i hi => sm i (rearrange.mem_iff.mpr (List.mem_append_right _ hi))) (by omega)
    refine ⟨p ++ q,?_,?_⟩
    · rw [List.flatten_append]
      exact rearrange.trans (hp.append hq)
    · intro u hu
      exact (List.mem_append.mp hu).elim (ap u) (aq u)


section Savings
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R]
    [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

/-- A freezing step for any concave quadratic on a two-sided interval. -/
public theorem roundingEndpoint (a b slope curvature : R)
    (left : 0 < a) (right : 0 < b) (concave : curvature ≤ 0) :
    curvature * a^2 - slope*a ≤ 0 ∨ curvature * b^2 + slope*b ≤ 0 := by
  by_cases ha : curvature * a^2 - slope*a ≤ 0
  · exact .inl ha
  right
  have h1 := OrderedRing.mul_le_mul_of_nonneg_left concave
    (OrderedRing.sq_nonneg (a := a))
  have h2 := OrderedRing.mul_le_mul_of_nonneg_left concave
    (OrderedRing.sq_nonneg (a := b))
  have hn : slope < 0 := by
    by_cases e : 0 ≤ slope
    · have := OrderedRing.mul_nonneg e (show 0 ≤ a by grind)
      grind
    grind
  have := OrderedRing.mul_lt_mul_of_pos_left hn right
  grind

private theorem twice_mixed (a b x : R) (pa : 0 ≤ a) (pb : 0 ≤ b)
    (cross : x^2 ≤ a*b) : 2*x ≤ a+b := by
  have sq := OrderedRing.sq_nonneg (a := a-b)
  by_cases h : 2*x ≤ a+b
  · exact h
  have := OrderedRing.mul_pos (show 0 < 2*x-(a+b) by grind)
    (show 0 < 2*x+(a+b) by grind)
  grind

/-- Cross-term absorption for the two-hub residual energy.
Here y2 is the squared displacement in the normal form, f the fit error. -/
public theorem hubCoercivity (f y2 mixed width slack : R)
    (pf : 0 ≤ f) (py : 0 ≤ y2)
    (small : 4*mixed^2 ≤ f*y2)
    (expansion : 4*f + y2 - 4*mixed ≤ 8*width*slack) :
    f+y2 ≤ 16*width*slack := by
  have h := twice_mixed (4*f) y2 (4*mixed) (by grind) py (by grind)
  grind

/-- The linear endgame of (11), with q absorbing the squared constant.
The factor two clears the denominator from the arithmetic-geometric mean. -/
public theorem paidBridge (s low h q rho cross slack : R)
    (ps : 0 ≤ s) (pz : 0 ≤ slack) (pg : 0 ≤ q*(rho+s))
    (high : cross^2 ≤ slack*(q*(rho+s))) (paid : 2*low+q ≤ 2*h) :
    2*(low*s + cross - h*s - slack) ≤ q*rho := by
  have := twice_mixed _ _ _ pz pg high
  have := OrderedRing.mul_le_mul_of_nonneg_right paid ps
  grind

/-- The quadratic endgame of G+, valid at h = 0 as well. -/
public theorem quadraticBridge (s low h q rho cross slack a : R)
    (pa : 0 < a) (pz : 0 ≤ slack) (pg : 0 ≤ q*(rho+s))
    (high : cross^2 ≤ slack*(q*(rho+s))) (control : a*s^2 ≤ slack) :
    4*a*(2*(low*s + cross - h*s - slack) - q*rho) ≤ (2*low+q-2*h)^2 := by
  have h1 := twice_mixed _ _ _ pz pg high
  have h2 : 2*(low*s + cross - h*s - slack) - q*rho ≤
      (2*low+q-2*h)*s - a*s^2 := by grind
  have h3 := OrderedRing.mul_le_mul_of_nonneg_left h2 (show 0 ≤ 4*a by grind)
  have h4 := OrderedRing.sq_nonneg (a := (2*low+q-2*h)-2*a*s)
  grind

end Savings


/-- A spare tag is none. The distinguished legal tag is some none. -/
public def tagAction (labels : List A) (v : Option (Option A) → Int)
    (t : Option (Option A)) : Int :=
  Option.elim t (v (some none) + (labels.map (fun x => v (some (some x)) - v none)).sum)
    (fun y => Option.elim y (v none) (fun x => v (some (some x))))

public def tagUndo (labels : List A) (v : Option (Option A) → Int)
    (t : Option (Option A)) : Int :=
  Option.elim t (v (some none))
    (fun y => Option.elim y (v none - (labels.map (fun x => v (some (some x)) - v (some none))).sum)
      (fun x => v (some (some x))))

/-- Integral left and right inverses in the tag construction. -/
public theorem tagRoundTrip (labels : List A) (v : Option (Option A) → Int) :
    tagUndo labels (tagAction labels v) = v ∧ tagAction labels (tagUndo labels v) = v := by
  constructor <;> funext t <;> rcases t with _ | (_ | t) <;> simp [Option.elim,tagAction, tagUndo]

private theorem map_linear (xs : List A) (f g : A → Int) (a : Int) :
    (xs.map (fun i => a*f i + g i)).sum = a*(xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons _ _ ih =>
    simp only [List.map_cons,List.sum_cons,ih,Int.mul_add]
    omega

/-- A linear change of basis over the integers. -/
public theorem tagLinear (labels : List A) (u v : Option (Option A) → Int) (a : Int) :
    tagAction labels (fun i => a*u i + v i) =
      fun i => a*tagAction labels u i + tagAction labels v i := by
  funext t
  rcases t with _ | (_ | t)
  · have h (x : A) : a*u (some (some x)) + v (some (some x)) - (a*u none + v none)
        = a*(u (some (some x))-u none)+(v (some (some x))-v none) := by
      rw [Int.mul_sub]
      omega
    simp only [tagAction,Option.elim,h,map_linear,Int.mul_add]
    omega
  · rfl
  · rfl

private theorem tag_delta [DecidableEq A] (labels : List A) (nd : labels.Nodup)
    (x : A) (a : Int) :
    (labels.map (fun t => if t = x then a else 0)).sum = if x ∈ labels then a else 0 := by
  induction labels with
  | nil => simp
  | cons y ys ih =>
    obtain ⟨ny,rest⟩ := List.nodup_cons.mp nd
    simp only [List.map_cons,List.sum_cons,ih rest,List.mem_cons]
    by_cases h : y = x
    · subst y
      simp [ny]
    · simp [h,Ne.symm h]

/-- For arbitrary base and increment this gives the simultaneous action on
indicator, complement and sign columns. Zero increment gives fixed constants. -/
public theorem tagAffineImage [DecidableEq A] (labels : List A) (nd : labels.Nodup)
    (full : ∀ x, x ∈ labels) (symbol : Option A) (base inc : Int) :
    tagAction labels (fun t => if t = some symbol then base+inc else base) =
      fun t => if t = none ∨ (t = some symbol ∧ symbol ≠ none) then base+inc else base := by
  funext t
  rcases t with _ | (_ | t)
  · cases symbol with
    | none =>
      have z : (labels.map (fun _ => (0 : Int))).sum = 0 := by
        clear full nd
        induction labels <;> simp_all
      simp [Option.elim,tagAction,z]
    | some x =>
      have d := tag_delta labels nd x inc
      simp only [ite_eq_left (full x)] at d
      have r (i : A) : (if i = x then base+inc else base)-base = if i = x then inc else 0 := by
        split <;> omega
      simp [Option.elim,tagAction,r,d]
  · cases symbol <;> simp [Option.elim,tagAction]
  · cases symbol <;> simp [Option.elim,tagAction]

/-- The binary all-ones stabilizer has only the two permutation matrices.
Each row is represented by a pair, with addition in the field of two elements. -/
public theorem binaryJointBoundary (a b c d : Bool)
    (r : (a ^^ b) = true) (s : (c ^^ d) = true) (indep : (a,b) ≠ (c,d)) :
    (a,b,c,d) = (true,false,false,true) ∨ (a,b,c,d) = (false,true,true,false) := by
  revert r s indep
  cases a <;> cases b <;> cases c <;> cases d <;> decide


/-- A Boolean word, with the first coordinate exposed for induction. -/
public abbrev Word : Nat → Type := Nat.rec Unit (fun _ t => Bool × t)

/-- Integral indicator of disjoint support. -/
public noncomputable def disjoint : (n : Nat) → Word n → Word n → Int :=
  Nat.rec (motive := fun n => Word n → Word n → Int) (fun _ _ => 1)
    (fun n prev (p q : Bool × Word n) => if p.1 && q.1 then 0 else prev p.2 q.2)

/-- Evaluate the linear functional representing f in the disjointness basis,
at an arbitrary column of source-row values. -/
public noncomputable def rowEval : (n : Nat) → (Word n → Int) → (Word n → Int) → Int :=
  Nat.rec (motive := fun n => (Word n → Int) → (Word n → Int) → Int)
    (fun f v => f () * v ())
    (fun _ prev f v =>
      prev (fun y => f (true,y)) (fun p => v (false,p)) +
      prev (fun y => f (false,y) - f (true,y)) (fun p => v (true,p)))

private theorem row_base (f v : Word 0 → Int) : rowEval 0 f v = f () * v () := rfl

private theorem dj_base (p q : Word 0) : disjoint 0 p q = 1 := rfl

private theorem row_step (n : Nat) (f v : Word (n+1) → Int) :
    rowEval (n+1) f v =
      rowEval n (fun y => f (true,y)) (fun p => v (false,p)) +
      rowEval n (fun y => f (false,y)-f (true,y)) (fun p => v (true,p)) := rfl

private theorem dj_step (n : Nat) (p q : Bool × Word n) :
    disjoint (n+1) p q = if p.1 && q.1 then 0 else disjoint n p.2 q.2 := rfl

private theorem eval_zero (n : Nat) (f : Word n → Int) :
    rowEval n f (fun _ => 0) = 0 := by
  induction n with
  | zero => simp [row_base]
  | succ n ih => simp only [row_step,ih,Int.add_zero]

/-- The integral disjointness transform spans all row functions. -/
public theorem disjointExpansion (n : Nat) (f : Word n → Int) (y : Word n) :
    rowEval n f (fun p => disjoint n p y) = f y := by
  induction n with
  | zero =>
    change Unit at y
    cases y
    simp [row_base,dj_base]
  | succ n ih =>
    change Bool × Word n at y
    obtain ⟨b,y⟩ := y
    cases b <;> simp [row_step,dj_step,ih,eval_zero] <;> omega

/-- This inverse transform uses only integral linear combinations of rows. -/
public theorem evalLinear (n : Nat) (f u v : Word n → Int) (a : Int) :
    rowEval n f (fun p => a*u p + v p) = a*rowEval n f u + rowEval n f v := by
  induction n with
  | zero => simp only [row_base]; grind
  | succ n ih =>
    simp only [row_step,ih,Int.mul_add]
    omega

/-- The first leg has two control bits followed by a data word. -/
public abbrev InputRow (n : Nat) := Bool × Bool × Word n

/-- Add a linear combination of the 11-minus-10 rows to the 01 rows. -/
public noncomputable def shear (n : Nat) (f : Word n → Word n → Int) (a : Int)
    (v : InputRow n → Int) (i : InputRow n) : Int :=
  if !i.1 && i.2.1 then
    v i + a*rowEval n (f i.2.2) (fun p => v (true,true,p) - v (true,false,p))
  else v i

public theorem shearLinear (n : Nat) (f : Word n → Word n → Int)
    (u v : InputRow n → Int) (a b : Int) :
    shear n f a (fun i => b*u i+v i) =
      fun i => b*shear n f a u i + shear n f a v i := by
  have aux (p : Word n) :
      b*u (true,true,p)+v (true,true,p)-(b*u (true,false,p)+v (true,false,p)) =
      b*(u (true,true,p)-u (true,false,p))+(v (true,true,p)-v (true,false,p)) := by
    rw [Int.mul_sub]
    omega
  funext i
  simp only [shear,aux,evalLinear]
  split <;> grind

/-- Taking the negative parameter gives the inverse, in either order. -/
public theorem shearInverse (n : Nat) (f : Word n → Word n → Int)
    (a : Int) (v : InputRow n → Int) :
    shear n f (-a) (shear n f a v) = v := by
  funext i
  simp [shear,Int.neg_mul]
  split <;> omega

public noncomputable def easyColumn (n : Nat) (y : Word n) (i : InputRow n) : Int :=
  if i.1 then (if i.2.1 then 1 else 1-disjoint n i.2.2 y) else 0

public noncomputable def insertedColumn (n : Nat) (f : Word n → Word n → Int)
    (y : Word n) (i : InputRow n) : Int :=
  if !i.1 && i.2.1 then f i.2.2 y else easyColumn n y i

/-- One and the same integral change sends every affine encoding of the
easy column to that encoding of the extension, including constant columns. -/
public theorem shearAffineImage (n : Nat) (f : Word n → Word n → Int)
    (base inc : Int) (y : Word n) :
    shear n f 1 (fun i => inc*easyColumn n y i + base) =
      fun i => inc*insertedColumn n f y i + base := by
  rw [shearLinear n f (easyColumn n y) (fun _ => base) 1 inc]
  funext i
  obtain ⟨b,c,x⟩ := i
  have aux (s : Int) : 1-(1-s)=s := by omega
  cases b <;> cases c <;>
    simp [shear,easyColumn,insertedColumn,eval_zero,aux,disjointExpansion]


/-- Signed quadratic sum given by a list of Gram entries (i,j,coefficient).
Entries from disjoint boxes can be concatenated. -/
public def energy (entries : List (V × V × Int)) (mask : V → Bool) : Int :=
  (entries.map (fun e => if mask e.1 = mask e.2.1 then e.2.2 else -e.2.2)).sum

private theorem sum_pair (xs : List A) (f g : A → Int) :
    (xs.map (fun x => f x + g x)).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => rfl
  | cons _ _ h =>
    simp only [List.map_cons,List.sum_cons,h]
    omega

private theorem flip_total (samples : List A) (s : A → V → Bool) (i j : V) (c : Int) :
    (samples.map (fun x => if s x i = s x j then c else -c)).sum =
    ((samples.length : Int) - 2*(samples.countP (fun x => s x i != s x j) : Int))*c := by
  induction samples with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons,List.sum_cons,List.length_cons,List.countP_cons,ih]
    by_cases h : s x i = s x j
    · simp [h]; grind
    · have n : (s x i != s x j) = true := by simp [h]
      simp [h,n]; grind

/-- Exact fixed-shell second moment in finite form. The sampling hypothesis
only specifies the common count of disagreements for each distinct pair. -/
public theorem shellMoment [DecidableEq V] (samples : List A) (s : A → V → Bool)
    (k : Nat) (regular : ∀ i j, i ≠ j → samples.countP (fun x => s x i != s x j) = k)
    (entries : List (V × V × Int)) :
    (samples.map (fun x => energy entries (s x))).sum =
      ((samples.length : Int) - 2*(k : Int)) * (entries.map (fun e => e.2.2)).sum +
      2*(k : Int)*(entries.map (fun e => if e.1 = e.2.1 then e.2.2 else 0)).sum := by
  induction entries with
  | nil =>
    have h (l : List A) : (l.map (fun _ => (0 : Int))).sum = 0 := by
      induction l <;> simp_all
    simp [energy,h]
  | cons e es ih =>
    obtain ⟨i,j,c⟩ := e
    simp only [energy,List.map_cons,List.sum_cons] at ih ⊢
    rw [sum_pair,flip_total,ih]
    by_cases eq : i = j
    · subst j
      have zero : samples.countP (fun x => s x i != s x i) = 0 :=
        List.countP_eq_zero.mpr (by simp)
      rw [zero]
      simp only [ite_true,Int.ofNat_zero]
      grind
    · rw [regular i j eq,ite_eq_right eq]
      grind


private def isum (l : List A) (f : A → Int) : Int := (l.map f).sum

private theorem isum_eq (l : List A) {f g : A → Int} (h : ∀ x ∈ l, f x = g x) :
    isum l f = isum l g := by
  unfold isum
  rw [List.map_inj_left.mpr h]

private theorem isum_const (l : List A) (c : Int) : isum l (fun _ => c) = l.length*c := by
  induction l with
  | nil => simp [isum]
  | cons x l ih =>
    change c + isum l _ = _
    rw [ih,List.length_cons,Int.natCast_add,Int.natCast_one,Int.add_mul,Int.one_mul,Int.add_comm]

private theorem isum_minus (l : List A) (f g : A → Int) :
    isum l (fun a => f a - g a) = isum l f - isum l g := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    simp only [isum,List.map_cons,List.sum_cons] at ih ⊢
    omega

private theorem isum_swap (l : List A) (r : List B) (f : A → B → Int) :
    isum l (fun a => isum r (f a)) = isum r (fun b => isum l (fun a => f a b)) := by
  induction l with
  | nil =>
    change 0 = isum r (fun _ => 0)
    rw [isum_const,Int.mul_zero]
  | cons x xs ih =>
    change isum r (f x) + isum xs _ = isum r (fun b => f x b + isum xs (fun a => f a b))
    rw [ih]
    exact (sum_pair r (f x) (fun b => isum xs (fun a => f a b))).symm

private theorem count_as_sum (l : List A) (p : A → Bool) :
    isum l (fun i => if p i then 1 else 0) = l.countP p := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    simp only [isum,List.map_cons,List.sum_cons,List.countP_cons] at ih ⊢
    split <;> omega

private theorem count_diff (l : List V) (m : V → Bool) (j : Nat) (card : l.countP m = j) :
    isum l (fun i => isum l (fun t => if m i != m t then 1 else 0)) =
      2*(j : Int)*(l.length - (j : Int)) := by
  have ct := count_as_sum l m
  rw [card] at ct
  have row (i : V) : isum l (fun t => if m i != m t then 1 else 0) =
      ((l.length : Int)-2*j)*(if m i then 1 else 0) + j := by
    cases h : m i
    · have e : isum l (fun t => if m i != m t then 1 else 0) =
          isum l (fun t => if m t then 1 else 0) := by
        apply isum_eq
        intro t _
        cases m t <;> simp [h]
      rw [←h,e,ct]
      simp [h]
    · have e : isum l (fun t => if m i != m t then 1 else 0) =
          isum l (fun t => 1 - (if m t then 1 else 0)) := by
        apply isum_eq
        intro t _
        cases m t <;> simp [h]
      rw [h] at e
      rw [e,isum_minus,isum_const,ct]
      simp only [ite_true,Int.mul_one]
      omega
  simp only [row]
  have lp := map_linear l (fun i => if m i then 1 else 0) (fun _ => (j : Int))
    ((l.length : Int)-2*j)
  change isum l _ = _ at lp
  rw [lp]
  change ((l.length : Int)-2*j)*isum l (fun i => if m i then 1 else 0) + isum l _ = _
  rw [ct,isum_const]
  grind

/-- Double counting identifies the common number of differing signs in a
regular fixed-cardinality sample. Both sides are unnormalized. -/
public theorem shellPairMass [DecidableEq V] (points : List V) (distinct : points.Nodup)
    (samples : List A) (s : A → V → Bool) (j k : Nat)
    (weight : ∀ a ∈ samples, points.countP (s a) = j)
    (regular : ∀ i t, i ≠ t → samples.countP (fun x => s x i != s x t) = k) :
    (points.length : Int)*(points.length-1 : Int)*k =
      (samples.length : Int)*(2*(j : Int)*(points.length - (j : Int))) := by
  let f := fun (a : A) (i t : V) => if s a i != s a t then (1 : Int) else 0
  have row (i : V) (hi : i ∈ points) :
      isum points (fun t => isum samples (fun a => f a i t)) =
      ((points.length : Int)-1)*k := by
    have e (t : V) : isum samples (fun a => f a i t) = (k : Int) - (if t=i then k else 0 : Int) := by
      by_cases eq : t=i
      · subst t
        have z : isum samples (fun a => f a i i) = isum samples (fun _ => 0) := by
          apply isum_eq
          intro a _
          simp [f]
        simp [z,isum_const]
      · exact (count_as_sum samples (fun a => s a i != s a t)).trans
          (by rw [regular i t (Ne.symm eq),ite_eq_right eq,Int.sub_zero])
    simp only [e]
    rw [isum_minus,isum_const]
    have delta := tag_delta points distinct i (k : Int)
    rw [ite_eq_left hi] at delta
    unfold isum
    rw [delta,Int.sub_mul,Int.one_mul]
  have total : isum samples (fun a => isum points (fun i => isum points (f a i))) =
      isum points (fun i => isum points (fun t => isum samples (fun a => f a i t))) := by
    rw [isum_swap samples points (fun a i => isum points (f a i))]
    apply isum_eq
    intro i _
    exact isum_swap samples points (fun a t => f a i t)
  rw [isum_eq _ (fun a ha => count_diff points (s a) j (weight a ha)),isum_const,
      isum_eq _ row,isum_const] at total
  rw [Int.mul_assoc]
  exact total.symm


/-- Interchange two coordinates of a sign mask. -/
public def exchange [DecidableEq V] (u v i : V) : V :=
  if i = u then v else if i = v then u else i

/-- The fixed-shell identity with all denominators cleared. A finite sample
of masks has constant weight and is invariant as a multiset under coordinate
exchanges. The Gram matrix can include multiple boxes and signed entries. -/
public theorem fixedShell [DecidableEq V] (points : List V) (distinct : points.Nodup)
    (masks : List (V → Bool)) (a b : V) (ab : a ≠ b)
    (j : Nat) (weight : ∀ x ∈ masks, points.countP x = j)
    (symmetric : ∀ u v, (masks.map (fun x i => x (exchange u v i))).Perm masks)
    (entries : List (V × V × Int)) :
    let d := (points.length : Int)
    let m := (masks.length : Int)
    let z := 4*m*j*(d-j)
    d*(d-1)*(masks.map (fun x => energy entries x)).sum =
      (d*(d-1)*m-z)*(entries.map (fun e => e.2.2)).sum +
      z*(entries.map (fun e => if e.1 = e.2.1 then e.2.2 else 0)).sum := by
  let cnt := fun i t => masks.countP (fun x => x i != x t)
  have trans (u v i t : V) : cnt (exchange u v i) (exchange u v t) = cnt i t := by
    have h := (symmetric u v).countP_eq (fun x => x i != x t)
    rw [List.countP_map] at h
    exact h
  have reg (i t : V) (ne : i ≠ t) : cnt i t = cnt a b := by
    let c := exchange i a t
    have ca : c ≠ a := by
      unfold c exchange
      split
      · grind
      · split <;> grind
    have first : cnt a c = cnt i t := by
      simpa only [show exchange i a i = a from by simp [exchange]] using trans i a i t
    rw [←first,←trans c b a c]
    simp [exchange,Ne.symm ca,ab]
  have moment := shellMoment masks (fun x => x) (cnt a b) reg entries
  have pairs := shellPairMass points distinct masks (fun x => x) j (cnt a b) weight reg
  dsimp only
  rw [moment]
  have twice : (points.length : Int)*(points.length-1 : Int)*(2*(cnt a b : Int)) =
      4*(masks.length : Int)*j*((points.length : Int)-j) := by grind
  rw [Int.mul_add,←Int.mul_assoc,Int.mul_sub,twice,←Int.mul_assoc,twice]


private theorem retain_half (xs : List A) (cost : A → Nat) (t : Nat)
    (budget : (xs.map cost).sum ≤ t*xs.length) :
    xs.length ≤ 2*(xs.filter (fun i => decide (cost i ≤ 2*t))).length := by
  let ok := fun i => decide (cost i ≤ 2*t)
  have mark (ys : List A) :
      (2*t+1)*ys.length ≤ (ys.map cost).sum + (2*t+1)*(ys.filter ok).length := by
    induction ys with
    | nil => simp
    | cons i ys ih =>
      simp only [List.length_cons,List.map_cons,List.sum_cons,List.filter_cons,Nat.mul_succ]
      split
      · rw [List.length_cons,Nat.mul_succ]
        omega
      · rename_i h
        simp [ok] at h
        omega
  have h := mark xs
  apply Nat.le_of_mul_le_mul_left (c := 2*t+1) _ (by omega)
  rw [Nat.mul_left_comm (2*t+1) 2]
  have a : (2*t+1)*xs.length = 2*(t*xs.length)+xs.length := by
    rw [Nat.add_mul,Nat.one_mul,Nat.mul_assoc]
  change (2*t+1)*xs.length ≤ 2*((2*t+1)*(xs.filter ok).length)
  omega

/-- The entropy loss after a Markov bound and deterministic rounding.
A good input is recovered from the chosen output and a short side record. -/
public theorem roundingCount (samples : List A) (outputs : List B) (codes : List C)
    (cost : A → Nat) (t : Nat) (out : A → B) (code : A → C) (decode : B → C → A)
    (distinct : samples.Nodup) (budget : (samples.map cost).sum ≤ t*samples.length)
    (valid : ∀ x ∈ samples, cost x ≤ 2*t →
      out x ∈ outputs ∧ code x ∈ codes ∧ decode (out x) (code x) = x) :
    samples.length ≤ 2*(outputs.length * codes.length) := by
  let good := samples.filter (fun x => decide (cost x ≤ 2*t))
  let pairs := outputs.flatMap (fun b => codes.map (fun c => (b,c)))
  have size (ys : List B) : (ys.flatMap (fun b => codes.map (fun c => (b,c)))).length =
      ys.length * codes.length := by
    induction ys with
    | nil => simp
    | cons _ _ ih =>
      simp only [List.flatMap_cons,List.length_append,List.length_map,ih,List.length_cons,
        Nat.succ_mul]
      omega
  have cert (x : A) (hx : x ∈ good) :
      out x ∈ outputs ∧ code x ∈ codes ∧ decode (out x) (code x) = x := by
    obtain ⟨mem,low⟩ := List.mem_filter.mp hx
    exact valid x mem (of_decide_eq_true low)
  let record := fun x => (out x,code x)
  have nd : (good.map record).Nodup := by
    have distinctGood : good.Nodup := distinct.sublist List.filter_sublist
    rw [List.nodup_iff_pairwise_ne,List.pairwise_map]
    apply (List.nodup_iff_pairwise_ne.mp distinctGood).imp_of_mem
    intro x y hx hy ne eq
    apply ne
    calc
      x = decode (out x) (code x) := (cert x hx).2.2.symm
      _ = decode (out y) (code y) := congrArg (fun z : B × C => decode z.1 z.2) eq
      _ = y := (cert y hy).2.2
  have sub : good.map record ⊆ pairs := by
    intro e he
    obtain ⟨x,mem,rfl⟩ := List.mem_map.mp he
    obtain ⟨h₁,h₂,_⟩ := cert x mem
    exact List.mem_flatMap.mpr ⟨out x,h₁,List.mem_map.mpr ⟨code x,h₂,rfl⟩⟩
  have h := nd.length_le_of_subset sub
  simp only [List.length_map,pairs,size] at h
  exact Nat.le_trans (retain_half samples cost t budget) (Nat.mul_le_mul_left 2 h)


/-- An integral row combination with one additional constant row. -/
public def augmented (labels : List A) (table : A → B → Bool)
    (a : Int) (f : A → Int) (j : B) : Int :=
  a + (labels.map (fun i => if table i j then f i else 0)).sum

/-- An empty column and a private column per row give a fixed integral
decoder for every combination of the augmented rows. -/
public theorem privateColumns [DecidableEq A] (labels : List A) (nd : labels.Nodup)
    (full : ∀ i, i ∈ labels) (table : A → B → Bool) (empty : B) (col : A → B)
    (clear : ∀ i, table i empty = false)
    (unique : ∀ i t, table i (col t) = true ↔ i = t)
    (a : Int) (f : A → Int) :
    augmented labels table a f empty = a ∧
    ∀ t, augmented labels table a f (col t) - augmented labels table a f empty = f t := by
  have ez : augmented labels table a f empty = a := by
    have h (l : List A) : (l.map (fun _ => (0 : Int))).sum = 0 := by
      induction l with
      | nil => rfl
      | cons i l ih => simp [ih]
    simp [augmented,clear,h]
  refine ⟨ez,?_⟩
  intro t
  rw [ez]
  have h (i : A) : (if table i (col t) then f i else 0) =
      if i = t then f t else 0 := by
    by_cases hi : i = t
    · subst i
      simp [unique]
    simp [unique,hi]
  simp only [augmented,h,tag_delta labels nd t (f t),ite_eq_left (full t)]
  omega

end PriceBarrier
