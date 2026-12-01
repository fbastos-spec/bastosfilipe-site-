import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

/-!
# Yang-Mills : le sablier, deuxième couche (réels, complexes, matrices), Lean 4 + Mathlib
Corpus ARC, Filipe Bastos, 1er décembre 2026. Scribe : Claude, sous la contradiction de l'auteur.
Compilé le 1er décembre 2026 : Lean 4.21.0, Mathlib v4.21.0 construite depuis les sources.
Dix théorèmes, aucun sorry, axiomes standard seuls (propext, Classical.choice, Quot.sound).
Première couche (entiers, sans Mathlib) : Yang_Mills_le_sablier.lean, 25 théorèmes.

Ce que ce fichier ne contient pas, déclaré :
* l'existence de la théorie quantique et le gap lui-même ;
* le maillon de la pièce (section 7) : que le passage d'échelle de SU(3) suive le sablier,
  aucune valeur du couplage ne s'asseyant au goulot ;
* les comptes de singulets de la théorie des représentations (refaits par script, pas en Lean).
Corpus ARC, CC BY 4.0.
-/

open Real Matrix

/-! ## 1. Les demis de la figure -/

/-- Le triangle 3-6-9 : le cercle inscrit a la moitié du rayon, r/R = cos(π/3) = 1/2. -/
theorem triangle_demi : Real.cos (π / 3) = 1 / 2 := Real.cos_pi_div_three

/-- Le carré : (r/R)² = cos²(π/4) = 1/2, le disque inscrit vaut la moitié du disque circonscrit. -/
theorem carre_demi : Real.cos (π / 4) ^ 2 = 1 / 2 := by
  rw [Real.cos_pi_div_four, div_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]; norm_num

/-- Le bord du vide octogonal : (√2 · √5 / 10)² = (1/√10)² = 1/10. -/
theorem bord_du_vide : (Real.sqrt 2 * Real.sqrt 5 / 10) ^ 2 = (1 / Real.sqrt 10) ^ 2 := by
  rw [div_pow, mul_pow, Real.sq_sqrt (by norm_num), Real.sq_sqrt (by norm_num), div_pow,
    Real.sq_sqrt (by norm_num)]; norm_num

/-- La coupe du pli : côtés 3, 3, base 2 ; la hauteur 2√2 vérifie 1 + (2√2)² = 3². -/
theorem pli_189 : 1 + (2 * Real.sqrt 2) ^ 2 = 3 ^ 2 := by
  rw [mul_pow, Real.sq_sqrt (by norm_num)]; norm_num

/-! ## 2. Le centre de SU(3) : le 3-6-9 -/

/-- ω = −1/2 + i√3/2, la rotation d'un tiers de tour. -/
noncomputable def ω : ℂ := ⟨-1/2, Real.sqrt 3 / 2⟩

theorem omega_cube : ω ^ 3 = 1 := by
  have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  apply Complex.ext <;> simp [ω, pow_succ, Complex.mul_re, Complex.mul_im]
  · linear_combination (3 / 8 : ℝ) * h3
  · linear_combination (-(Real.sqrt 3) / 8) * h3

/-- Les trois éléments du centre, ω, ω², ω³ = 1, ont un déterminant 1 sur ℂ³ : ils sont dans SU(3). -/
theorem centre_det (k : ℕ) : (ω ^ k) ^ 3 = 1 := by
  rw [← pow_mul, mul_comm, pow_mul, omega_cube, one_pow]

/-! ## 3. Le moteur : le Casimir de SU(2), ½ × (n² − 1)/n = 3/4 -/

def σ1 : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
def σ2 : Matrix (Fin 2) (Fin 2) ℂ := !![0, -Complex.I; Complex.I, 0]
def σ3 : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]

theorem casimir_su2 :
    ((1/2 : ℂ) • σ1) * ((1/2 : ℂ) • σ1) + ((1/2 : ℂ) • σ2) * ((1/2 : ℂ) • σ2)
      + ((1/2 : ℂ) • σ3) * ((1/2 : ℂ) • σ3) = (3 / 4 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [σ1, σ2, σ3, Matrix.mul_apply, Fin.sum_univ_two, Matrix.one_apply, Complex.ext_iff] <;> norm_num

/-! ## 4. Le tour d'échelle : Λ gardé exactement au premier ordre -/

/-- À chaque tour, le pas est divisé par 2 et 1/g² avance de 2 b₀ log 2 : Λ ne bouge pas, pour tout k. -/
theorem lambda_garde (a0 b0 c : ℝ) (ha : 0 < a0) (hb : 0 < b0) (k : ℕ) :
    (2 : ℝ) ^ k / a0 * Real.exp (-(c + k * (2 * b0 * Real.log 2)) / (2 * b0))
      = 1 / a0 * Real.exp (-c / (2 * b0)) := by
  have hb2 : (2 * b0) ≠ 0 := by positivity
  have e : -(c + k * (2 * b0 * Real.log 2)) / (2 * b0) = -c / (2 * b0) + (-(k * Real.log 2)) := by
    field_simp; ring
  rw [e, Real.exp_add, Real.exp_neg, ← Real.log_pow, Real.exp_log (by positivity)]
  have h2 : (2:ℝ) ^ k ≠ 0 := by positivity
  field_simp; ring

/-! ## 5. Le contre-exemple Z₂ : le goulot occupé -/

/-- Le point auto-dual de Z₂ : β = ½ log(1 + √2) vérifie sinh(2β) = 1. -/
theorem z2_auto_dual : Real.sinh (2 * ((1 / 2) * Real.log (1 + Real.sqrt 2))) = 1 := by
  have hs : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hp : 0 < 1 + Real.sqrt 2 := by positivity
  rw [show 2 * ((1 / 2) * Real.log (1 + Real.sqrt 2)) = Real.log (1 + Real.sqrt 2) by ring,
    Real.sinh_eq, Real.exp_neg, Real.exp_log hp]
  field_simp
  nlinarith [hs]

/-! ## 6. Le Casimir de SU(3) : ½ × (3² − 1)/3 = 4/3, par les huit matrices de Gell-Mann -/

noncomputable def s3 : ℂ := (Real.sqrt 3 : ℂ)
def l1 : Matrix (Fin 3) (Fin 3) ℂ := !![0,1,0; 1,0,0; 0,0,0]
def l2 : Matrix (Fin 3) (Fin 3) ℂ := !![0,-Complex.I,0; Complex.I,0,0; 0,0,0]
def l3 : Matrix (Fin 3) (Fin 3) ℂ := !![1,0,0; 0,-1,0; 0,0,0]
def l4 : Matrix (Fin 3) (Fin 3) ℂ := !![0,0,1; 0,0,0; 1,0,0]
def l5 : Matrix (Fin 3) (Fin 3) ℂ := !![0,0,-Complex.I; 0,0,0; Complex.I,0,0]
def l6 : Matrix (Fin 3) (Fin 3) ℂ := !![0,0,0; 0,0,1; 0,1,0]
def l7 : Matrix (Fin 3) (Fin 3) ℂ := !![0,0,0; 0,0,-Complex.I; 0,Complex.I,0]
/-- λ8 = diag(1, 1, −2)/√3 ; son carré est diag(1, 1, 4)/3. -/
noncomputable def l8 : Matrix (Fin 3) (Fin 3) ℂ := (1 / s3) • !![1,0,0; 0,1,0; 0,0,-2]

theorem s3_sq : s3 * s3 = 3 := by
  unfold s3; rw [← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num)]; norm_num

/-- La somme des huit carrés vaut 16/3 · 1 ; avec les générateurs λ/2, le Casimir est 4/3. -/
theorem casimir_su3 :
    l1*l1 + l2*l2 + l3*l3 + l4*l4 + l5*l5 + l6*l6 + l7*l7 + l8*l8
      = (16 / 3 : ℂ) • (1 : Matrix (Fin 3) (Fin 3) ℂ) := by
  have h : s3⁻¹ * s3⁻¹ = 1 / 3 := by rw [← mul_inv, s3_sq]; norm_num
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [l1, l2, l3, l4, l5, l6, l7, l8, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.one_apply, Matrix.smul_apply] <;>
    first | (linear_combination h) | (linear_combination (4 : ℂ) * h)

#print axioms triangle_demi
#print axioms carre_demi
#print axioms bord_du_vide
#print axioms pli_189
#print axioms omega_cube
#print axioms centre_det
#print axioms casimir_su2
#print axioms lambda_garde
#print axioms z2_auto_dual
#print axioms casimir_su3
