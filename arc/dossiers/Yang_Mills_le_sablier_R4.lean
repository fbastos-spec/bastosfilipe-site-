import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-!
# Yang-Mills : le sablier, troisième couche (la matrice, les cubes, l'instanton, le flux)
Corpus ARC, Filipe Bastos, 1er décembre 2026. Scribe : Claude, sous la contradiction de l'auteur.
Lean 4.21.0, Mathlib v4.21.0. Corpus ARC, CC BY 4.0.
-/

open Real

/-! ## 1. La matrice : la table de multiplication en adresses -/

def adr (n : ℕ) : ℕ := if n % 9 = 0 then 9 else n % 9

/-- La ligne 5 est la ligne 4 lue à l'envers : un seul flux, 4-5 puis 5-4. -/
theorem ligne5_envers :
    (List.range 8).map (fun b => adr (5 * (b + 1)))
      = ((List.range 8).map (fun b => adr (4 * (b + 1)))).reverse := by decide

/-- Case par case, les lignes 4 et 5 font 9 : le 4,5 est entre elles, jamais une case. -/
theorem lignes_font_9 : ∀ b : Fin 8, adr (4 * (b.val + 1)) + adr (5 * (b.val + 1)) = 9 := by decide

/-- La ligne 4 passe par les huit positions, sans en sauter une. -/
theorem ligne4_tout : ∀ p : Fin 8, (p.val + 1) ∈ (List.range 8).map (fun b => adr (4 * (b + 1))) := by
  decide

/-- La colonne 9 reste 9 dans chaque ligne : l'axe. -/
theorem colonne_9 : ∀ a : Fin 9, adr ((a.val + 1) * 9) = 9 := by decide

/-! ## 2. Le sablier des cubes -/

theorem cubes_paire (a : ℤ) : a ^ 3 + (9 - a) ^ 3 = 27 * (a ^ 2 - 9 * a + 27) := by ring

theorem sablier_cubes :
    (List.range 8).map (fun a => ((a + 1) ^ 3 + (8 - a) ^ 3) / 27) = [19, 13, 9, 7, 7, 9, 13, 19]
    ∧ (List.range 8).all (fun a => ((a + 1) ^ 3 + (8 - a) ^ 3) % 27 == 0) := by decide

theorem goulot_cubes : 4 ^ 3 + 5 ^ 3 = 189 ∧ 189 = 27 * 7 := by norm_num

/-! ## 3. Le cube 8 × 8 × 8 : son centre (4,5 ; 4,5 ; 4,5) n'est pas une case -/

theorem centre_cube : ∀ n : ℕ, 2 * n ≠ 9 := by omega
theorem axe_cube : ∀ i : Fin 8, (i.val + 1) + (8 - i.val) = 9 := by decide

/-! ## 4. L'instanton : le retournement des rayons -/

/-- a(ρ²/r) = 9 − a(r), avec a(r) = 9 r²/(r² + ρ²). -/
theorem inversion (r ρ : ℝ) (hr : 0 < r) (hρ : 0 < ρ) :
    9 * ((ρ ^ 2 / r) ^ 2 / ((ρ ^ 2 / r) ^ 2 + ρ ^ 2)) = 9 - 9 * (r ^ 2 / (r ^ 2 + ρ ^ 2)) := by
  have h1 : r ^ 2 + ρ ^ 2 ≠ 0 := by positivity
  have h2 : (ρ ^ 2 / r) ^ 2 + ρ ^ 2 ≠ 0 := by positivity
  field_simp; ring

/-- La table : l'adresse n tombe au rayon carré n ρ²/(9 − n), et chaque paire n, 9 − n a le produit ρ⁴. -/
theorem table_rayons (n ρ : ℝ) (h0 : 0 < n) (h9 : n < 9) (hρ : 0 < ρ) :
    9 * (n * ρ ^ 2 / (9 - n)) / (n * ρ ^ 2 / (9 - n) + ρ ^ 2) = n
    ∧ (n * ρ ^ 2 / (9 - n)) * ((9 - n) * ρ ^ 2 / n) = ρ ^ 4 := by
  have a : (9 - n) ≠ 0 := by linarith
  have b : n ≠ 0 := by linarith
  have d : ρ ≠ 0 := ne_of_gt hρ
  have c : n * ρ ^ 2 / (9 - n) + ρ ^ 2 ≠ 0 := by
    have : 0 < 9 - n := by linarith
    positivity
  constructor
  · field_simp; ring_nf; field_simp
  · field_simp; ring

/-- La paire 1-8 : √8 = 2√2, la hauteur du pli. La paire 3-6 : √2. -/
theorem paire_1_8 : Real.sqrt 8 = 2 * Real.sqrt 2 := by
  rw [show (8:ℝ) = 2 ^ 2 * 2 by norm_num, Real.sqrt_mul (by norm_num), Real.sqrt_sq (by norm_num)]

/-- La charge Q = 3f² − 2f³ : Q(f) + Q(1 − f) = 1, et Q(½) = ½. -/
theorem charge_paire (f : ℝ) : (3 * f ^ 2 - 2 * f ^ 3) + (3 * (1 - f) ^ 2 - 2 * (1 - f) ^ 3) = 1 := by ring
theorem charge_demi : 3 * (1/2 : ℝ) ^ 2 - 2 * (1/2) ^ 3 = 1 / 2 := by norm_num

/-! ## 5. Le flux : l'exemple exact de Navier-Stokes (identités, avec w' = 2 k w) -/

theorem flux_incompressible (k : ℝ) : -k + -k + 2 * k = 0 := by ring

theorem flux_x (k w w' X Y : ℝ) (hw : w' = 2 * k * w) :
    -w' * Y + (-k * X - w * Y) * (-k) + (w * X - k * Y) * (-w) + (w ^ 2 - k ^ 2) * X = 0 := by
  subst hw; ring
theorem flux_y (k w w' X Y : ℝ) (hw : w' = 2 * k * w) :
    w' * X + (-k * X - w * Y) * w + (w * X - k * Y) * (-k) + (w ^ 2 - k ^ 2) * Y = 0 := by
  subst hw; ring
theorem flux_z (k v Z : ℝ) : (2 * k * Z - v) * (2 * k) + (-4 * k ^ 2 * Z + 2 * k * v) = 0 := by ring

/-- Au temps t* = log(1 + 2πk/ω₀)/(2k), l'angle vaut π : les particules 4 et 5 ont changé de côté. -/
theorem demi_tour (k ω0 : ℝ) (hk : 0 < k) (hω : 0 < ω0) :
    ω0 / (2 * k) * (Real.exp (2 * k * (Real.log (1 + 2 * π * k / ω0) / (2 * k))) - 1) = π := by
  have hpi := Real.pi_pos
  have hp : 0 < 1 + 2 * π * k / ω0 := by positivity
  rw [show 2 * k * (Real.log (1 + 2 * π * k / ω0) / (2 * k)) = Real.log (1 + 2 * π * k / ω0) by
    field_simp, Real.exp_log hp]
  field_simp; ring

#print axioms ligne5_envers
#print axioms lignes_font_9
#print axioms ligne4_tout
#print axioms colonne_9
#print axioms cubes_paire
#print axioms sablier_cubes
#print axioms goulot_cubes
#print axioms centre_cube
#print axioms axe_cube
#print axioms inversion
#print axioms table_rayons
#print axioms paire_1_8
#print axioms charge_paire
#print axioms charge_demi
#print axioms flux_incompressible
#print axioms flux_x
#print axioms flux_y
#print axioms flux_z
#print axioms demi_tour
