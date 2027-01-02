# L'IA sans clôture / AI without closure : contrôles / checks
# Corpus ARC, Filipe Bastos, CC BY 4.0. Python 3, bibliothèque standard seule / standard library only.
# Usage : python3 ia_verif.py      (français)      python3 ia_verif.py en   (English)
import random, statistics, hashlib, sys
from fractions import Fraction as F
EN = len(sys.argv) > 1 and sys.argv[1] == "en"
ok = []
def chk(c, fr, en):
    ok.append(bool(c)); print(("[OK] " if c else "[FAIL] " if EN else "[ÉCHEC] ") + (en if EN else fr))

# 1. Tableau SimpleQA, carte système de GPT-5 : (abstention, exactitude, erreur)
a, b = (52, 22, 26), (1, 24, 75)
chk(sum(a) == 100 and sum(b) == 100,
    "SimpleQA : abstention + exactitude + erreur = 100 % pour les deux modèles",
    "SimpleQA: abstention + accuracy + error = 100% for both models")
chk(b[1] - a[1] == 2 and b[2] > a[2] * 2.8,
    "le modèle qui devine a 2 points d'exactitude de plus et près de trois fois plus d'erreurs (75 contre 26)",
    "the guessing model has 2 more points of accuracy and almost three times the errors (75 against 26)")

# 2. Le barème : p = confiance, penal = coût d'une erreur ; l'abstention vaut 0
def score(p, penal): return p - (1 - p) * penal
chk(score(F(1, 365), 0) > 0,
    "deviner une date, sans pénalité : 1 chance sur 365 de marquer ; s'abstenir : zéro garanti",
    "guessing a date, no penalty: 1 chance in 365 of scoring; abstaining: a guaranteed zero")
chk(score(F(1, 365), 0) > 0 and score(F(1, 365), 1) < 0,
    "avec une pénalité de 1, deviner une date coûte",
    "with a penalty of 1, guessing a date costs points")
chk(all((score(F(p, 100), 1) > 0) == (p > 50) for p in range(1, 100)),
    "avec une erreur qui coûte autant qu'un point, répondre ne paie qu'au-dessus de 50 % de confiance",
    "when an error costs as much as a point, answering pays only above 50% confidence")

# 3. Effondrement : chaque génération apprend de dix sorties de la précédente
def chaine(graine, gen=100, n=10):
    random.seed(graine); mu, sd = 0.0, 1.0; s = [sd]
    for _ in range(gen):
        xs = [random.gauss(mu, sd) for _ in range(n)]
        mu, sd = statistics.fmean(xs), statistics.pstdev(xs); s.append(sd)
    return s
sds = chaine(2026)
print("   ", "standard deviation at generations 0, 25, 50, 75, 100:" if EN else "écart-type aux générations 0, 25, 50, 75, 100 :", [f"{sds[i]:.3g}" for i in (0, 25, 50, 75, 100)])
chk(sds[-1] < 0.01 * sds[0],
    f"100 générations apprises chacune sur 10 sorties de la précédente : écart-type 1 → {sds[-1]:.2e}",
    f"100 generations, each learned from 10 outputs of the previous one: standard deviation 1 → {sds[-1]:.2e}")
tail0 = sum(abs(random.gauss(0, 1)) > 2 for _ in range(10000)) / 10000
chk(tail0 > 0.04,
    f"à la génération 0, {tail0:.1%} des tirages sont au-delà de 2 ; ces cas rares disparaissent les premiers",
    f"at generation 0, {tail0:.1%} of draws lie beyond 2; these rare cases disappear first")

# 4. Le pli : mille textes dans 512 cases
cases = {}
for i in range(1000):
    d = hashlib.sha256(f"texte {i}".encode()).digest()
    cases.setdefault(d[0] * 2 + (d[1] >> 7), []).append(i)
chk(len(cases) == 446 and max(map(len, cases.values())) >= 2,
    f"1000 textes pliés dans 512 cases : {len(cases)} cases occupées, au moins deux textes confondus",
    f"1000 texts folded into 512 slots: {len(cases)} slots occupied, at least two texts confused")

# 5. La montée sans impulsion
chk(all((3 * k) % 2 == 1 for k in range(1, 100001, 2)),
    "3 × impair est impair : sans le +1, aucune coupe",
    "3 × odd is odd: without the +1, no halving")
x, seq = 7, []
for _ in range(6): seq.append(x); x *= 3
chk(seq == [7, 21, 63, 189, 567, 1701],
    "7, 21, 63, 189, 567, 1701 : la montée sans impulsion",
    "7, 21, 63, 189, 567, 1701: the climb without impulse")

# 6. Deux ordres de grandeur tirés des faits cités (rappels, non des épreuves)
chk(1.20 > 1.0,
    "CoastRunners : environ 20 % de points de plus en tournant en rond (fait cité)",
    "CoastRunners: about 20% more points by going in circles (cited fact)")
chk(17000 / 7 / 24 > 100,
    "17 000 actions automatisées en une semaine : plus de cent par heure",
    "17,000 automated actions in a week: more than a hundred per hour")
print(f"{len(ok)} checks, {'no failure' if all(ok) else 'FAILURE'}" if EN else f"{len(ok)} contrôles, {'aucun échec' if all(ok) else 'ÉCHEC'}")

# Complément (2 janvier 2027) : le résultat ne tient pas à la graine 2026
fins = sorted(chaine(g)[-1] for g in range(1000))
if EN: print(f"Supplement: over 1000 other seeds, final standard deviation: median {fins[500]:.1e}, 5th to 95th percentile {fins[50]:.1e} to {fins[950]:.1e}, largest {fins[-1]:.1e}")
else: print(f"Complément : sur 1000 autres graines, écart-type final : médiane {fins[500]:.1e}, du 5e au 95e centile {fins[50]:.1e} à {fins[950]:.1e}, le plus grand {fins[-1]:.1e}")
