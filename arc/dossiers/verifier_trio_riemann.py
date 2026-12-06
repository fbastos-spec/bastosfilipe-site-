#!/usr/bin/env python3
"""Reproduit trois comptes finis du dossier ARC sur le tour de six.

Exécution avec Python 3 : python3 verifier_trio_riemann.py
Les calculs utilisent uniquement des entiers et la bibliothèque standard.
"""

from collections import Counter
from math import gcd, isqrt


def crible(borne):
    """Retourne une table de primalité indexée de 0 à borne, bornes incluses."""
    premier = bytearray([1]) * (borne + 1)
    premier[:2] = bytes(2)
    for p in range(2, isqrt(borne) + 1):
        if premier[p]:
            debut = p * p
            premier[debut::p] = bytes(1 + (borne - debut) // p)
    return premier


def verifier_surplus(premier):
    """Compare premiers et composés sur les deux rails dans [4, 10^k]."""
    reference = {
        1000: (80, 86, 86, 80, 6),
        10000: (611, 616, 1055, 1050, 5),
        100000: (4784, 4806, 11882, 11860, 22),
        1000000: (39231, 39265, 127435, 127401, 34),
    }
    print("Borne | premiers rail 1 | premiers rail 5 | composés rail 1 | composés rail 5 | écart")
    for borne, attendu in reference.items():
        rails = (range(7, borne + 1, 6), range(5, borne + 1, 6))
        p1, p5 = (sum(premier[n] for n in rail) for rail in rails)
        c1, c5 = len(rails[0]) - p1, len(rails[1]) - p5
        assert (p1, p5, c1, c5, p5 - p1) == attendu
        assert p5 - p1 == c1 - c5
        print(borne, p1, p5, c1, c5, p5 - p1, sep=" | ")


def verifier_compensations():
    """Compte les poids b_q et les extrêmes de leur cumul sur un bloc complet."""
    # Ordre des colonnes : +1, 1−q, 0, minimum du cumul, maximum du cumul.
    reference = {
        35: (68, 2, 140, -23, 23),
        55: (108, 2, 220, -36, 36),
        65: (128, 2, 260, -43, 43),
        1225: (2448, 2, 4900, -816, 816),
    }
    print("\nq | poids +1 | poids 1−q | poids 0 | cumul minimal | cumul maximal")
    for q, attendu in reference.items():
        effectifs = Counter()
        cumul = minimum = maximum = 0
        for n in range(1, 6 * q + 1):
            poids = 0
            if gcd(n, 6) == 1:
                poids = 1 - q if n % q == 0 else 1
            effectifs[poids] += 1
            cumul += poids
            minimum = min(minimum, cumul)
            maximum = max(maximum, cumul)
        mesure = (effectifs[1], effectifs[1 - q], effectifs[0], minimum, maximum)
        assert mesure == attendu
        assert cumul == 0
        print(q, *mesure, sep=" | ")


def decomposer(n, petits_premiers):
    """Retourne les couples (premier, exposant) de la factorisation de n."""
    facteurs = []
    for p in petits_premiers:
        if p * p > n:
            break
        if n % p == 0:
            exposant = 0
            while n % p == 0:
                exposant += 1
                n //= p
            facteurs.append((p, exposant))
    if n > 1:
        facteurs.append((n, 1))
    return facteurs


def symbole_quadratique(discriminant, p):
    """Calcule le symbole de Legendre pour un premier impair par le critère d'Euler."""
    residu = pow(discriminant, (p - 1) // 2, p)
    return -1 if residu == p - 1 else residu


def verifier_progression(premier):
    """Classe tous les n = 18 480k + 1 jusqu'à trois millions avec k ≥ 1."""
    pas, borne = 18480, 3000000
    petits_premiers = [p for p in range(2, isqrt(borne) + 1) if premier[p]]
    places = range(pas + 1, borne + 1, pas)
    assert len(places) == 162
    assert places[-1] == 2993761
    reference = {-9239: (20, 33, 3, 106), -582119: (27, 26, 3, 106)}
    print("\nDiscriminant | premiers inertes | premiers scindés | puissances propres | multifactoriels")
    for discriminant, attendu in reference.items():
        inertes = scindes = multifactoriels = 0
        puissances = []
        for n in places:
            facteurs = decomposer(n, petits_premiers)
            if len(facteurs) > 1:
                multifactoriels += 1
                continue
            p, exposant = facteurs[0]
            symbole = symbole_quadratique(discriminant, p)
            if exposant > 1:
                puissances.append((p, exposant))
                assert symbole**exposant == 1
            elif symbole == -1:
                inertes += 1
            else:
                assert symbole == 1  # Aucun premier ramifié dans l'échantillon.
                scindes += 1
        mesure = (inertes, scindes, len(puissances), multifactoriels)
        assert mesure == attendu
        assert puissances == [(769, 2), (881, 2), (1231, 2)]
        print(discriminant, *mesure, sep=" | ")
    print("Carrés rencontrés : 769² = 591361, 881² = 776161, 1231² = 1515361.")


if __name__ == "__main__":
    table = crible(1000000)
    verifier_surplus(table)
    verifier_compensations()
    verifier_progression(table)
