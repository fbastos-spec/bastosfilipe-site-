#!/usr/bin/env python3
"""Pose les balises Google Scholar (citation_*) sur les pages de lecture des dossiers.
Source des valeurs : le bloc JSON-LD de la page (titre, date, langue) et son lien PDF.
Idempotent : une page déjà balisée est laissée telle quelle. Mode --controle : ne modifie rien,
sort en erreur si une page de lecture n'a pas ses balises ou pointe vers un PDF absent.
Ajout du 13 décembre 2026 : les pages de lecture n'avaient jamais porté ces balises."""
import sys, os, re, json, html, glob

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = "https://bastosfilipe.com"

MOIS = {m: i + 1 for i, m in enumerate(["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"])}
MONTHS = {m: i + 1 for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])}

def date_visible(t):
    """Première date de l'en-tête visible de la page, au format de Scholar (AAAA/MM/JJ ou AAAA/MM)."""
    i = t.find("<main")
    b = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t[i if i >= 0 else t.find("<body"):]))[:1500]
    best = None
    for m in re.finditer(r"(\d{1,2})(?:er)? (" + "|".join(MOIS) + r") (20\d\d)", b):
        best = (m.start(), f"{m.group(3)}/{MOIS[m.group(2)]:02d}/{int(m.group(1)):02d}"); break
    for m in re.finditer(r"(" + "|".join(MONTHS) + r") (?:(\d{1,2}), )?(20\d\d)", b):
        v = f"{m.group(3)}/{MONTHS[m.group(1)]:02d}" + (f"/{int(m.group(2)):02d}" if m.group(2) else "")
        if best is None or m.start() < best[0]:
            best = (m.start(), v)
        break
    return best[1] if best else None

LD_RX = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)

def attr(t, rx):
    m = re.search(rx, t)
    return html.unescape(m.group(1)) if m else ""

def titre_vrai(t):
    """Le titre de la pièce : celui de la balise <title>, qui n'a jamais été fautive."""
    title = attr(t, r"<title>([^<]*)</title>")
    og = attr(t, r'<meta property="og:title" content="([^"]*)"')
    return og if og and title.startswith(og) else title.split(" · ")[0]

def balises(page):
    """Rend (texte corrigé, bloc de balises, erreur, liste des corrections de métadonnées)."""
    t = open(page, encoding="utf-8").read()
    slug = os.path.basename(os.path.dirname(page))
    e = lambda s: html.escape(s, quote=True)
    T = titre_vrai(t)
    url = attr(t, r'<link rel="canonical" href="([^"]+)"')
    desc = attr(t, r'<meta name="description" content="([^"]*)"')
    date = None
    corr = []
    m = LD_RX.search(t)
    if m:
        d = json.loads(m.group(2))
        propre = html.unescape(d.get("headline", "")) == T
        dp = d.get("datePublished")
        if propre and dp and re.fullmatch(r"\d{4}-\d{2}-\d{2}", dp):
            date = dp.replace("-", "/")
        else:
            date = date_visible(t)
        avant = json.dumps(d, sort_keys=True)
        if not propre:  # le bloc portait le titre et le résumé d'une autre pièce
            d["headline"] = T
            if desc:
                d["description"] = desc
            d["url"] = url
            corr.append("JSON-LD")
        if date and len(date) == 10 and not d.get("datePublished"):
            d["datePublished"] = date.replace("/", "-")
        if json.dumps(d, sort_keys=True) != avant:
            t = t[:m.start(2)] + json.dumps(d, ensure_ascii=False) + t[m.end(2):]
    else:
        date = date_visible(t)
    for prop in ("og:title", "twitter:title"):
        mm = re.search(r'(<meta (?:property|name)="%s" content=")([^"]*)(")' % prop, t)
        if mm and html.unescape(mm.group(2)) != T:
            t = t[:mm.start(2)] + e(T) + t[mm.end(2):]
            corr.append(prop)
    propre_pdf = f"/arc/dossiers/{slug}.pdf"
    liens = re.findall(r'href="(/arc/(?:dossiers|pdf)/[^"/]+\.pdf)"', t)
    pdf = propre_pdf if os.path.exists(os.path.join(RACINE, propre_pdf.lstrip("/"))) else next((l for l in liens if os.path.exists(os.path.join(RACINE, l.lstrip("/")))), None)
    if not pdf:
        return t, None, "PDF introuvable", corr
    if not (T and date and url):
        return t, None, "titre, date ou adresse introuvable", corr
    bloc = "\n".join([
        f'<meta name="citation_title" content="{e(T)}">',
        '<meta name="citation_author" content="Bastos, Filipe">',
        f'<meta name="citation_publication_date" content="{date}">',
        f'<meta name="citation_language" content="{e(attr(t, r"<html[^>]* lang=.([a-zA-Z-]+)") or "fr")}">',
        f'<meta name="citation_pdf_url" content="{SITE}{pdf}">',
        f'<meta name="citation_abstract_html_url" content="{e(url)}">',
    ])
    return t, bloc, None, corr

def main():
    controle = "--controle" in sys.argv
    pages = sorted(glob.glob(os.path.join(RACINE, "arc/dossiers/lire/*/index.html")))
    faits, deja, erreurs = 0, 0, []
    for p in pages:
        rel = os.path.relpath(p, RACINE)
        brut = open(p, encoding="utf-8").read()
        if "citation_pdf_url" in brut:
            deja += 1
            t, bloc, err, corr = balises(p)
            if corr:
                erreurs.append(f"{rel} : métadonnées d'une autre pièce ({', '.join(corr)})")
            continue
        if controle:
            erreurs.append(f"{rel} : balises Scholar absentes")
            continue
        t, bloc, err, corr = balises(p)
        if err:
            erreurs.append(f"{rel} : {err}")
            continue
        m = re.search(r'<link rel="canonical"[^>]*>', t)
        if not m or m.start() > t.find("</head>"):
            erreurs.append(f"{rel} : canonical absent de l'en-tête")
            continue
        t = t[:m.end()] + "\n" + bloc + t[m.end():]
        open(p, "w", encoding="utf-8").write(t)
        faits += 1
        if corr:
            print(f"  corrigé {rel.split('/')[-2]} : {', '.join(corr)}")
    print(f"pages de lecture : {len(pages)} ; balisées maintenant : {faits} ; déjà balisées : {deja} ; erreurs : {len(erreurs)}")
    for x in erreurs:
        print("  " + x)
    sys.exit(1 if erreurs else 0)

if __name__ == "__main__":
    main()
