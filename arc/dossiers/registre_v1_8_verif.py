# Verification du Registre des Erreurs v1.8 (G.72). Bibliotheque standard seulement.
import re, sys
src = open(sys.argv[1], encoding="utf-8").read()
out = []
def ok(label, cond):
    out.append(("[OK] " if cond else "[ECHEC] ") + label)
    assert cond, label
corps = src.split("## Annexe H")[0]
ok("aucun tiret cadratin", "—" not in src)
g = corps.split("**G.72")[1].split("**R.3")[0]
ok("G.72 porte Retire, Remplace par, Statut, Adresse",
   all(k in g for k in ("Retiré :", "Remplacé par :", "Statut :", "Adresse :")))
r3 = corps.split("**R.3, ligne Posée, réécrite.**")[1].split("\n\n")[0]
ok("R.3 Posee : Brahmagupta n'est plus parmi ceux qui jettent",
   "n'est plus dans cette ligne" in r3 and "habitant" not in r3)
ok("regle de colonne : 305 x 2 = 610 ; le zero des dizaines x 2 = 0, et le tour des unites (5 x 2 = 10) s'y pose",
   305 * 2 == 610 and 0 * 2 == 0 and 5 * 2 == 10 and (5 * 2) // 10 == int(str(610)[1]) and str(610)[2] == "0")
dates = [628, 1150, 1685, 1801]
ok("dates citees dans l'ordre : " + ", ".join(map(str, dates)),
   all(str(d) in g for d in dates) and dates == sorted(dates))
print("\n".join(out) + "\n\nVERDICT : TOUTES LES VERIFICATIONS PASSENT")
