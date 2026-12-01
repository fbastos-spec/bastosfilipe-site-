/-!
# Yang-Mills : le sablier, v0.1 — la part comptée, en Lean 4 (cœur seul, sans Mathlib)
Corpus ARC, Filipe Bastos, 1er décembre 2026. Scribe : Claude.
Ce fichier vérifie les énoncés Th de la pièce qui s'écrivent en entiers.
Les énoncés qui demandent des réels, des matrices complexes ou la théorie des groupes
(Casimir, états sans couleur, Λ, β auto-dual, cos π/3) restent au script Python.
La Lecture (le passage d'échelle de SU(3) suit le sablier) n'est pas un énoncé Lean.
-/

set_option maxRecDepth 200000

/-- L’adresse : n = 9 × tours + adresse, adresse de 1 à 9. -/
def adr (n : Nat) : Nat := if n % 9 = 0 then 9 else n % 9

/-! ## 1. Le sablier -/

/-- Aucun entier n'est sur le centre 9/2 : 2a − 9 n'est jamais nul (pour tout entier). -/
theorem centre_vide (a : Int) : 2 * a - 9 ≠ 0 := by omega

/-- La distance au centre, doublée, vaut au moins 1 : la plus petite relation est ½ + ½. -/
theorem demi_oblige (a : Int) : 1 ≤ 2 * a - 9 ∨ 2 * a - 9 ≤ -1 := by omega

def sablier : List (Nat × Nat) := [(1,8),(2,7),(3,6),(4,5),(5,4),(6,3),(7,2),(8,1)]
def ecart (p : Nat × Nat) : Nat := if p.1 ≤ p.2 then p.2 - p.1 else p.1 - p.2

theorem ecarts : sablier.map ecart = [7,5,3,1,1,3,5,7] := by decide
theorem moitie_16 : ((sablier.take 4).map ecart).foldl (· + ·) 0 = 16 := by decide
theorem tout_32 : (sablier.map ecart).foldl (· + ·) 0 = 32 := by decide
theorem goulot_un : ecart (4,5) = 1 ∧ ecart (5,4) = 1 := by decide
theorem paires_ferment : sablier.all (fun p => p.1 + p.2 == 9) = true := by decide
theorem goulot_189 : 4^3 + 5^3 = 189 := by decide

/-! ## 2. La table de multiplication -/

/-- Gauche-droite : (9 − a)·b + a·b = 9·b, pour tous entiers. -/
theorem inversion_gd (a b : Int) : (9 - a) * b + a * b = 9 * b := by
  rw [Int.sub_mul]; omega

/-- Le goulot : (9 − a)(9 − b) − a·b = 9·(9 − a − b), pour tous entiers. -/
theorem goulot_table (a b : Int) : (9 - a) * (9 - b) - a * b = 9 * (9 - a - b) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub]; omega

theorem table_gd : ∀ a, a < 8 → ∀ b, b < 9 →
    adr ((a+1)*(b+1)) + adr ((8-a)*(b+1)) = 9 ∨ adr ((a+1)*(b+1)) + adr ((8-a)*(b+1)) = 18 := by decide
theorem table_goulot : ∀ a, a < 8 → ∀ b, b < 8 → adr ((8-a)*(8-b)) = adr ((a+1)*(b+1)) := by decide
theorem lignes_3_6 : ∀ b, b < 9 → (adr (3*(b+1)) % 3 = 0) ∧ (adr (6*(b+1)) % 3 = 0) := by decide

/-! ## 3. Le vortex : le 3-6-9, et lui seul -/

/-- Un groupe de positions est codé par un masque de 9 bits (bit k pour la position k+1). -/
def mem (m k : Nat) : Bool := (m >>> (k - 1)) % 2 == 1
def ferme (m : Nat) : Bool :=
  (List.range 9).all fun i => (List.range 9).all fun j =>
    (!(mem m (i+1) && mem m (j+1)) || mem m (adr (i+1+j+1))) &&
    (!(mem m (i+1)) || mem m (adr ((i+1)*(j+1))))
/-- Les masques fermés par la somme et absorbant tout produit : {9}, {3,6,9}, le tout. -/
theorem vortex_unique :
    (List.range 512).filter (fun m => m != 0 && ferme m) = [256, 292, 511] := by decide
-- 256 = {9}, 292 = {3,6,9} (4 + 32 + 256), 511 = {1,…,9}

/-- Le mouvement du cube autour de sa diagonale : (x,y,z) ↦ (−y,−z,−x). -/
def rot (v : Int × Int × Int) : Int × Int × Int := (-v.2.1, -v.2.2, -v.1)
def iter : Nat → (Int × Int × Int) → (Int × Int × Int)
  | 0, v => v
  | n+1, v => rot (iter n v)
theorem vortex_tiers : iter 2 (1,1,1) = (1,1,1) := by decide
theorem goulot_inverse : iter 3 (1,0,0) = (-1,0,0) ∧ iter 3 (0,1,0) = (0,-1,0) ∧ iter 3 (0,0,1) = (0,0,-1) := by decide
theorem tour_complet : iter 6 (1,0,0) = (1,0,0) ∧ iter 6 (0,1,0) = (0,1,0) ∧ iter 6 (0,0,1) = (0,0,1) := by decide
theorem axe_au_centre : (3 + 6 : Nat) = 2 * 9 / 2 := by decide

/-! ## 4. Le vide borné -/

/-- (R√5/10)² = r²/10 avec R² = 2 r² : 2·5·10 = 100. -/
theorem bord_du_vide : 2 * 5 * 10 = 100 * 1 := by decide

/-! ## 5. La relation, le moteur -/

/-- Les cubes ne se posent que sur 1, 8, 9 : pour tout n. -/
theorem cubes_189 (n : Nat) : adr (n^3) = 1 ∨ adr (n^3) = 8 ∨ adr (n^3) = 9 := by
  have h : n^3 % 9 = (n % 9)^3 % 9 := Nat.pow_mod n 3 9
  have hr : n % 9 < 9 := Nat.mod_lt n (by decide)
  have key : ∀ r, r < 9 → (r^3 % 9 = 0 ∨ r^3 % 9 = 1 ∨ r^3 % 9 = 8) := by decide
  unfold adr; rw [h]
  rcases key (n % 9) hr with e | e | e <;> simp [e]

/-- Nicomaque : 1³ + … + n³ = T(n)², compté jusqu'à 59. -/
def sc : Nat → Nat | 0 => 0 | n+1 => sc n + (n+1)^3
theorem nicomaque : ∀ n, n < 60 → 4 * sc n = (n*(n+1))^2 := by decide

/-- Le 189 : 4³ + 5³ = T(5)² − T(3)² = 6³ − 3³ = 27 × 7 = 9 × T(6). -/
theorem le_189 : 4^3 + 5^3 = 15^2 - 6^2 ∧ 15^2 - 6^2 = 6^3 - 3^3 ∧ 6^3 - 3^3 = 27*7 ∧ 27*7 = 9*21 := by decide

/-- Deux bosons se posent sur la paire (1, 9) : adresse de (n² − 1)², compté jusqu'à 299. -/
theorem deux_bosons : ∀ n, n < 300 → 2 ≤ n →
    adr ((n*n-1)^2) = (if n % 3 = 0 then 1 else 9) := by decide

/-- Second coefficient : 34N² = 3·(9·11N/3 + N)·… soit 34N² = 102N, seulement pour N = 3. -/
theorem second_coefficient (N : Nat) (h : 1 ≤ N) : 34 * N * N = 102 * N ↔ N = 3 := by
  constructor
  · intro e
    have := Nat.eq_of_mul_eq_mul_right (by omega : 0 < N) e
    omega
  · intro e; subst e; decide

/-- La relation des bosons de SU(3) : Σ f² sur les 9 triples non nuls (en quarts) vaut 4, et 6 × 4 = 24.
    Donnée tirée des matrices de Gell-Mann au script Python ; ici on vérifie la somme. -/
def f2quarts : List Nat := [4, 1, 1, 1, 1, 1, 1, 3, 3]
theorem somme_f2 : f2quarts.foldl (· + ·) 0 = 16 ∧ 6 * 16 / 4 = 24 := by decide
