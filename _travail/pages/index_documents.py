#!/usr/bin/env python3
"""Index des documents du site (dossiers, volumes, articles) pour la recherche de documents.

Écrit assets/documents.json. Lancé à chaque publication par le workflow « Index de recherche ».
Usage : python3 _travail/pages/index_documents.py [racine du site]
"""
import html
import json
import re
import sys
from pathlib import Path

RACINE = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

MOIS = {
    "janvier": 1, "février": 2, "fevrier": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6,
    "juillet": 7, "août": 8, "aout": 8, "septembre": 9, "octobre": 10, "novembre": 11,
    "décembre": 12, "decembre": 12,
    "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6, "july": 7,
    "august": 8, "september": 9, "october": 10, "november": 11, "december": 12,
    "janeiro": 1, "fevereiro": 2, "março": 3, "abril": 4, "maio": 5, "junho": 6, "julho": 7,
    "agosto": 8, "setembro": 9, "outubro": 10, "dezembro": 12,
}
DATE_RE = re.compile(r"(\d{1,2})(?:er)?\s+(?:de\s+)?([A-Za-zÀ-ÿç]+)\s+(?:de\s+)?(20\d\d)")


def texte(fragment):
    s = re.sub(r"<(script|style)\b.*?</\1>", " ", fragment, flags=re.S | re.I)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s).strip()


def meta(page, nom):
    m = re.search(r'<meta name="%s" content="([^"]*)"' % re.escape(nom), page)
    return html.unescape(m.group(1)).strip() if m else ""


def date_iso(s):
    for m in DATE_RE.finditer(s):
        mois = MOIS.get(m.group(2).lower())
        if mois:
            return "%s-%02d-%02d" % (m.group(3), mois, int(m.group(1)))
    return ""


def version_de(dossier, corps):
    m = re.search(r"_v(\d+)_(\d+)", dossier)
    if m:
        return "%s.%s" % (m.group(1), m.group(2))
    m = re.search(r"(?:Version|version|Versão|versão)\s+(\d+(?:[.,]\d+)?)", corps[:1500])
    if m:
        return m.group(1).replace(",", ".")
    m = re.search(r"[ÉE]tat\s+(\d+)", corps[:1500])
    return ("état " + m.group(1)) if m else ""


def dossiers():
    out = []
    for f in sorted((RACINE / "arc/dossiers/lire").glob("*/index.html")):
        page = f.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"<main\b.*?</main>", page, re.S)
        corps_html = m.group(0) if m else page
        corps = texte(corps_html)
        corps = re.sub(r"^(Bibliothèque des documents / Dossier|Library / Paper|Library / Dossier|Biblioteca / Dossiê)\s*", "", corps)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", corps_html, re.S)
        titre = meta(page, "citation_title") or (texte(h1.group(1)) if h1 else f.parent.name)
        # Sous-titre : ce qui suit le titre, jusqu'à la phrase « Version texte » / « Text version ».
        sous = ""
        dsub = re.search(r'<p class="d-sub">(.*?)</p>', corps_html, re.S)
        if dsub:
            sous = texte(dsub.group(1))
        elif corps.startswith(titre):
            reste = corps[len(titre):]
            k = re.search(r"(Version texte|Text version|Versão em texto|Versão texto)", reste)
            if k and k.start() < 300:
                sous = reste[: k.start()].strip()
        nom = f.parent.name
        if nom.endswith("_zh"):
            langue = "zh"
        elif nom.endswith("_en") or "Text version" in corps[:600]:
            langue = "en"
        elif nom.endswith("_pt") or "Versão em texto" in corps[:600]:
            langue = "pt"
        else:
            langue = meta(page, "citation_language") or "fr"
        debut = corps[:2500]
        vm = re.search(r"(?:Version|Versão)\s+\d+(?:[.,]\d+)?,?\s+([^.]{0,40}20\d\d)", debut)
        date = date_iso(vm.group(1)) if vm else ""
        if not date:
            date = date_iso(debut)
        if not date:
            d = meta(page, "citation_publication_date")
            if re.match(r"\d{4}/\d{2}(/\d{2})?$", d):
                date = d.replace("/", "-")
        sous = re.sub(r"\s*(English edition|Edição portuguesa|Édition anglaise)\.?\s*$", "", sous).strip()
        pdf = meta(page, "citation_pdf_url").replace("https://bastosfilipe.com", "")
        resume = ""
        rm = re.search(r"(?:Résumé|Abstract|Resumo)\.?\s+(.{40,400}?[.!?])\s", corps)
        if rm:
            resume = rm.group(1)
        out.append({
            "type": "Dossier",
            "titre": titre,
            "sous_titre": sous,
            "url": "/arc/dossiers/lire/%s/" % f.parent.name,
            "pdf": pdf,
            "langue": langue,
            "version": version_de(f.parent.name, corps),
            "date": date,
            "resume": resume,
            "texte": re.sub(r"(Version texte|Text version|Versão em texto).{0,420}?CC BY 4\.0\.\s*", "", corps, count=1)[:1200],
        })
    return out


def volumes():
    out = []
    p = RACINE / "arc/corpus.json"
    if not p.exists():
        return out
    d = json.loads(p.read_text(encoding="utf-8"))
    for v in d.get("volumes", []):
        out.append({
            "type": "Volume",
            "titre": "Volume %s, %s" % (v.get("numero"), v.get("titre", "")),
            "sous_titre": v.get("sous_titre", ""),
            "url": "/arc/volumes/%s/" % v.get("slug", ""),
            "pdf": "",
            "langue": "fr",
            "version": "",
            "date": "",
            "resume": "",
            "texte": v.get("resume_fr", "")[:1200],
        })
    return out


def articles():
    out = []
    p = RACINE / "bibliotheque-des-documents/index.html"
    if not p.exists():
        return out
    page = p.read_text(encoding="utf-8")
    for a in re.findall(r'<article class="pub">(.*?)</article>', page, re.S):
        h3 = re.search(r"<h3>(.*?)</h3>", a, re.S)
        if not h3:
            continue
        lien = re.search(r'href="([^"]+)"', h3.group(1)) or re.search(r'<a class="lien" href="([^"]+)"', a)
        para = re.search(r"<p>(.*?)</p>", a, re.S)
        ver = re.search(r'<span class="ver">(.*?)</span>', a, re.S)
        tag = re.search(r'<span class="tag">(.*?)</span>', a, re.S)
        out.append({
            "type": "Article",
            "titre": texte(h3.group(1)),
            "sous_titre": texte(tag.group(1)) if tag else "",
            "url": html.unescape(lien.group(1)) if lien else "/bibliotheque-des-documents/",
            "pdf": "",
            "langue": "fr",
            "version": texte(ver.group(1)) if ver else "",
            "date": "",
            "resume": "",
            "texte": texte(para.group(1)) if para else "",
        })
    return out


def main():
    docs = dossiers() + volumes() + articles()
    cible = RACINE / "assets/documents.json"
    cible.write_text(json.dumps({"documents": docs}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    n = {}
    for d in docs:
        n[d["type"]] = n.get(d["type"], 0) + 1
    sans_date = [d["url"] for d in docs if d["type"] == "Dossier" and not d["date"]]
    print("documents.json :", n, "; dossiers sans date :", len(sans_date))
    for u in sans_date:
        print("  sans date :", u)


if __name__ == "__main__":
    main()
