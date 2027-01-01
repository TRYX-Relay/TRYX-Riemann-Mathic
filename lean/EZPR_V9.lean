import Std

/- EZPR, V9 companion. No numerical enclosure or zeta axiom.
   A flag includes its base once for each power dividing the index.
   The ten equations are the exact product test at indices 2 through 11. -/
namespace EZPR.V9

def factor (on : Bool) (n : Nat) : Nat := if on then n else 1

theorem exact_generator_test (a b c d e f g h i j : Bool) :
    (factor a 2 = 2 ∧ factor b 3 = 3 ∧
     factor a 2 ^ 2 * factor c 4 = 4 ∧ factor d 5 = 5 ∧
     factor a 2 * factor b 3 * factor e 6 = 6 ∧ factor f 7 = 7 ∧
     factor a 2 ^ 3 * factor c 4 * factor g 8 = 8 ∧
     factor b 3 ^ 2 * factor h 9 = 9 ∧
     factor a 2 * factor d 5 * factor i 10 = 10 ∧ factor j 11 = 11) ↔
    (a = true ∧ b = true ∧ c = false ∧ d = true ∧ e = false ∧
     f = true ∧ g = false ∧ h = false ∧ i = false ∧ j = true) := by
  constructor
  · rintro ⟨ha,hb,hc,hd,he,hf,hg,hh,hi,hj⟩
    cases a <;> first | contradiction | skip
    cases b <;> first | contradiction | skip
    cases c <;> first | contradiction | skip
    cases d <;> first | contradiction | skip
    cases e <;> first | contradiction | skip
    cases f <;> first | contradiction | skip
    cases g <;> first | contradiction | skip
    cases h <;> first | contradiction | skip
    cases i <;> first | contradiction | skip
    cases j <;> first | contradiction | decide
  · rintro ⟨rfl,rfl,rfl,rfl,rfl,rfl,rfl,rfl,rfl,rfl⟩
    decide

-- Two distinct readings cannot have the same signal under strict separation.
theorem match_of_separation {A B : Type} (signal : A → B)
    (separates : ∀ x y, x ≠ y → signal x ≠ signal y)
    (x y : A) (same : signal x = signal y) : x = y := by
  exact Classical.byContradiction (fun h => separates x y h same)

-- Exact integer-grid version. Span and readings are in the same units.
theorem center (x span : Int) (same : x = span - x) : 2*x = span := by
  omega

-- Distances scaled by a common integer grid. The metric inequality
-- and strict lower bound must be supplied by the caller.
theorem nearest (gap correct rival : Int) (tri : gap ≤ correct + rival)
    (margin : 2 * correct < gap) : correct < rival := by
  omega

-- The two signed signal enclosures at the ends of a comparison.
theorem stable (x span u v err : Int)
    (h₁ : span ≤ 2*x → 2*(2*x-span) ≤ 5*(u-v)) (h₂ : 2*x ≤ span → 2*(span-2*x) ≤ 5*(v-u))
    (hu : -err ≤ u ∧ u ≤ err) (hv : -err ≤ v ∧ v ≤ err) :
    -5*err ≤ 2*x-span ∧ 2*x-span ≤ 5*err := by
  omega

#print axioms exact_generator_test
#print axioms match_of_separation
#print axioms center
#print axioms nearest
#print axioms stable
end EZPR.V9
