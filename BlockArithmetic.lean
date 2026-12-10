import Lean

/- Natural-number block partition facts used in the analytic proof.
   This file uses only Lean's core distribution, not Mathlib. -/

theorem block_remainder (n q : Nat) (hq : 0 < q) :
    n % q < q ∧ n = q * (n / q) + n % q := by
  constructor
  · exact Nat.mod_lt n hq
  · have h := Nat.mod_add_div n q
    omega

theorem block_end_distance (q b k : Nat) (hb : 0 < b)
    (hlo : (b - 1) * q < k) (hhi : k ≤ b * q) :
    b * q - k < q := by
  have he : b = (b - 1) + 1 := by omega
  have h : b * q = (b - 1) * q + q := by
    calc
      b * q = ((b - 1) + 1) * q := congrArg (fun a => a * q) he
      _ = (b - 1) * q + q := by simp [Nat.add_mul]
  omega

#print axioms block_remainder
#print axioms block_end_distance
