#!/usr/bin/env python3
"""Générateur du site multipage ONG Happy Mum's.
Chaque page partage le même en-tête, le même menu et le même pied de page."""
import os
import re
OUT = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(OUT) == "_outils": OUT = os.path.dirname(OUT)  # dans le dépôt GitHub, build.py vit dans _outils/
import hashlib
def ASSET_V(rel):
    """Empreinte courte du fichier : change dès que le fichier change, pour que les navigateurs rechargent la nouvelle version."""
    try: return hashlib.md5(open(os.path.join(OUT,"assets",rel),"rb").read()).hexdigest()[:8]
    except OSError: return "1"
U = "https://images.unsplash.com/"
IMG = {
 "hero": "assets/img/terrain-timbe-2022-kits.jpg",
 "about": "assets/img/terrain-timbe-2022-echange.jpg",
 "field": "assets/img/terrain-timbe-2022-groupe.jpg",
 "quiz": U+"photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=1100&q=80",
 "cycle": U+"photo-1517841905240-472988babdf9?auto=format&fit=crop&w=1000&q=80",
 "n1": "assets/img/terrain-timbe-2022-echange.jpg",
 "n2": "assets/img/terrain-timbe-2022-kits.jpg",
 "n3": U+"photo-1521737711867-e3b97375f902?auto=format&fit=crop&w=800&q=80",
}

# Ordre de visite (sert au menu mobile et aux liens précédent / suivant)
PAGES = [
 ("index.html", "Accueil"),
 ("ong.html", "L'ONG"),
 ("domaines.html", "Nos domaines d'intervention"),
 ("programmes.html", "Nos programmes"),
 ("impact.html", "Notre impact"),
 ("actions-terrain.html", "Nos actions terrain"),
 ("innovations.html", "Nos innovations"),
 ("on-explique.html", "ON EXPLIQUE"),
 ("international.html", "Participation à l'international"),
 ("actualites.html", "Actualités"),
 ("nous-soutenir.html", "Nous soutenir"),
 ("contact.html", "Contact"),
]
MAIN = [("index.html","Accueil"),("ong.html","L'ONG"),("domaines.html","Domaines d'intervention"),("programmes.html","Programmes"),
        ("impact.html","Impact"),("actions-terrain.html","Actions terrain"),("innovations.html","Innovations"),("on-explique.html","On explique"),("international.html","International")]
UTIL = [("actualites.html","Actualités"),("contact.html","Contact")]

def nav_active(f, cur):
    return f == cur or (cur.startswith("on-explique") and f == "on-explique.html") or (cur.startswith("actualite-") and f == "actualites.html") or (cur.startswith("international") and f == "international.html")

def header(cur):
    def a(f, label, cls=""):
        act = nav_active(f, cur)
        c = " ".join(x for x in [cls, "active" if act else ""] if x)
        return f'<a href="{f}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}{" aria-current=" + chr(34) + "page" + chr(34) if act else ""}>{label}</a>'
    main = "".join(f"<li>{a(f,l,'oe' if f=='on-explique.html' else '')}</li>" for f,l in MAIN)
    util = "".join(a(f,l,"ulink") for f,l in UTIL)
    mob = "".join(a(f,l) for f,l in PAGES)
    return f'''<a class="skip" href="#contenu">Aller au contenu</a>
<header class="hd">
 <div class="container hd-row">
  <a class="brand" href="index.html" aria-label="ONG Happy Mum's, retour à l'accueil"><img class="logo" src="assets/img/logo-happy-mums-130.png" alt="Happy Mum's" width="112" height="130"><span class="brandname">ONG Happy Mum's</span></a>
  <div class="hd-util">{util}{a("nous-soutenir.html","Nous soutenir <span class=arrow>↗</span>","btn")}<button class="burger" id="menuBtn" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="navlinks">☰</button></div>
 </div>
 <nav class="mainnav" aria-label="Navigation principale"><ul class="container">{main}</ul></nav>
 <nav class="mpanel" id="navlinks" aria-label="Menu"><div class="container">{mob}<a class="btn" href="nous-soutenir.html">Nous soutenir</a></div></nav>
</header>'''

def footer():
    return '''<footer>
 <div class="container">
  <div class="footer-grid">
   <div class="footer-brand"><a class="brand" href="index.html"><span class="logo-tile"><img src="assets/img/logo-happy-mums-130.png" alt="Happy Mum's" width="112" height="130" loading="lazy"></span><span class="brandname" style="color:#fff">ONG Happy Mum's<small style="color:#c6b3bd">Abidjan, Côte d'Ivoire · Fondée en 2019</small></span></a><p>Informer. Éduquer. Agir pour la dignité et les droits des femmes et des filles.</p></div>
   <div><h4>L'organisation</h4><ul><li><a href="ong.html">L'ONG</a></li><li><a href="domaines.html">Domaines d'intervention</a></li><li><a href="programmes.html">Nos programmes</a></li><li><a href="impact.html">Notre impact</a></li></ul></div>
   <div><h4>Nos actions</h4><ul><li><a href="actions-terrain.html">Actions terrain</a></li><li><a href="innovations.html">Nos innovations</a></li><li><a href="on-explique.html">ON EXPLIQUE</a></li><li><a href="international.html">International</a></li><li><a href="actualites.html">Actualités</a></li></ul></div>
   <div><h4>S'engager</h4><ul><li><a href="nous-soutenir.html">Nous soutenir</a></li><li><a href="contact.html">Contact</a></li><li>+225 07 13 51 26 98</li><li><a href="https://wa.me/message/XBW374TYVRKBL1" target="_blank" rel="noopener noreferrer">WhatsApp · écrire à l'ONG</a></li><li><a href="https://www.tiktok.com/@onghappymums" target="_blank" rel="noopener noreferrer">TikTok · @onghappymums</a></li><li><a href="https://www.instagram.com/onghappymums/" target="_blank" rel="noopener noreferrer">Instagram · @onghappymums</a></li><li><a href="https://www.facebook.com/share/1JFg1kaCzz/" target="_blank" rel="noopener noreferrer">Facebook · ONG Happy Mum's</a></li></ul></div>
  </div>
  <nav class="footer-legal" aria-label="Informations légales"><a href="mentions-legales.html">Mentions légales</a><a href="politique-de-confidentialite.html">Politique de confidentialité</a><a href="politique-de-cookies.html">Politique de cookies</a><a href="conditions-generales-utilisation.html">Conditions générales d'utilisation</a><button type="button" class="footer-cookies" data-cookie-settings>Gérer les cookies</button></nav>
  <div class="footer-bottom"><span>© <span data-year>2026</span> ONG Happy Mum's · Tous droits réservés.</span><span>Site officiel de l'organisation · onghappymums.com</span></div>
 </div>
</footer>
<a class="btn mobile-cta" href="nous-soutenir.html">Nous soutenir <span class="arrow">↗</span></a>'''

def pagenav(cur):
    files = [p[0] for p in PAGES]
    key = "on-explique.html" if cur.startswith("on-explique") else cur
    i = files.index(key)
    out = ""
    if i > 0:
        f,l = PAGES[i-1]; out += f'<a class="prev" href="{f}"><small>← Rubrique précédente</small><strong>{l}</strong></a>'
    if i < len(PAGES)-1:
        f,l = PAGES[i+1]; out += f'<a class="next" href="{f}"><small>Rubrique suivante →</small><strong>{l}</strong></a>'
    return f'<nav class="pagenav" aria-label="Rubriques"><div class="container">{out}</div></nav>'

def crumbs(items):
    parts = ['<a href="index.html">Accueil</a>']
    for i,(href,label) in enumerate(items):
        parts.append('<span aria-hidden="true">/</span>')
        parts.append(f'<span aria-current="page">{label}</span>' if i == len(items)-1 else f'<a href="{href}">{label}</a>')
    return f'<nav class="crumbs" aria-label="Fil d\'Ariane">{"".join(parts)}</nav>'

def cta_band(title="Votre engagement peut contribuer à changer des réalités.", text="Partenaire, établissement, bénévole ou donateur : votre soutien rend l'information et les ressources plus accessibles aux femmes et aux jeunes filles.", btn=("nous-soutenir.html","Découvrir comment agir")):
    return f'<section class="cta-band"><div class="container cta-inner"><div><h2>{title}</h2><p>{text}</p></div><a class="btn light" href="{btn[0]}">{btn[1]} <span class="arrow">↗</span></a></div></section>'

SITE = "https://onghappymums.com"
LEGAL_LABELS = {"mentions-legales.html":"Mentions légales","politique-de-confidentialite.html":"Politique de confidentialité","politique-de-cookies.html":"Politique de cookies","conditions-generales-utilisation.html":"Conditions générales d'utilisation"}
SITEMAP = []   # (url, file) des pages indexables
CRUMBS_LD = {}
def url_of(file):
    return SITE + "/" if file == "index.html" else SITE + "/" + file[:-5]

ORG_LD = {"@type":"NGO","@id":SITE+"/#organisation","name":"ONG Happy Mum's","url":SITE+"/","logo":SITE+"/assets/img/logo-happy-mums.png",
  "description":"Organisation non gouvernementale ivoirienne fondée en 2019 à Abidjan, engagée pour la dignité menstruelle, la santé sexuelle et reproductive, les droits des femmes et des filles et le leadership féminin.",
  "foundingDate":"2019","foundingLocation":{"@type":"Place","name":"Abidjan, Côte d'Ivoire"},"areaServed":"Côte d'Ivoire",
  "telephone":"+225 07 13 51 26 98","sameAs":["https://www.tiktok.com/@onghappymums","https://www.instagram.com/onghappymums/","https://www.facebook.com/share/1JFg1kaCzz/"]}

def page(file, title, desc, body, *, scripts=(), body_attr="", cta=True, extra_head="", robots="index, follow", og_image=None, ld_type="WebPage", crumbs_ld=None, nav=True, index_it=True):
    import json
    url = url_of(file)
    img = SITE + "/" + (og_image or "assets/img/og-happy-mums.jpg")
    graph = [{"@type":ld_type,"@id":url+"#page","url":url,"name":title,"description":desc,"inLanguage":"fr","isPartOf":{"@id":SITE+"/#site"},"publisher":{"@id":SITE+"/#organisation"}}]
    if crumbs_ld is None and file != "index.html":
        lab = dict(PAGES).get(file) or LEGAL_LABELS.get(file)
        if file.startswith("on-explique-episode"):
            crumbs_ld = [("Accueil",SITE+"/"),("ON EXPLIQUE",url_of("on-explique.html")),("Épisode "+file[-7:-5],url)]
        elif lab:
            crumbs_ld = [("Accueil",SITE+"/"),(lab,url)]
    if crumbs_ld:
        graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(crumbs_ld)]})
    if file == "index.html":
        graph = [ORG_LD, {"@type":"WebSite","@id":SITE+"/#site","url":SITE+"/","name":"ONG Happy Mum's","inLanguage":"fr","publisher":{"@id":SITE+"/#organisation"}}] + graph
    ld = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False) + '</script>\n'
    if index_it and "noindex" not in robots: SITEMAP.append((url, file))
    html = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#2b1824">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{"video.other" if file.startswith("on-explique-episode") else "website"}">
<meta property="og:site_name" content="ONG Happy Mum's">
<meta property="og:locale" content="fr_CI">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<script>document.documentElement.classList.add('js')</script>
<link rel="preload" href="assets/fonts/manrope-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/dm-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={ASSET_V('css/site.css')}">
{ld}{extra_head}</head>
<body{body_attr}>
{header(file)}
<main id="contenu">
{body}
</main>
{cta_band() if cta else ""}
{pagenav(file) if nav else ""}
{footer()}
<script src="assets/js/site.js?v={ASSET_V('js/site.js')}"></script>
{"".join(f'<script src="assets/js/{s}?v={ASSET_V("js/"+s)}"></script>' for s in scripts)}
</body>
</html>
'''
    # Titres sans point final (évite l'effet « texte d'IA »)
    html = re.sub(r'(<h[1-4]\b[^>]*>)(.*?)(?<![.])\.(\s*</h[1-4]>)', r'\1\2\3', html, flags=re.S)
    open(os.path.join(OUT, file), "w").write(html)

# ------------------------------------------------------------------ ACCUEIL
programs = [
 ("nyale","01 / ÉDUCATION","✿","Atelier Nyalê","Un programme éducatif destiné aux adolescentes de 10 à 18 ans, autour de la santé menstruelle, du leadership féminin, de la confiance en soi et de l'hygiène.","Apprendre · Prendre confiance",[("domaines.html#education","Éducation et prévention des grossesses précoces"),("domaines.html#dignite-menstruelle","Dignité menstruelle")],None),
 ("box","02 / INNOVATION SOCIALE","▣","Box de Dignité","Une initiative d'innovation sociale qui facilite l'accès gratuit aux serviettes hygiéniques dans les toilettes des établissements et espaces partenaires.","Accès · Dignité menstruelle",[("domaines.html#dignite-menstruelle","Dignité menstruelle")],("innovations.html#box","Tout savoir sur la Box")),
 ("rural","03 / MOBILISATION","⌖","Sensibilisation rurale","Des interventions communautaires pour améliorer les connaissances sur la santé menstruelle, la santé reproductive et les droits des femmes et des filles. Des missions de proximité, pour partager des informations fiables et échanger avec les communautés.","Écouter · Informer · Agir",[("domaines.html#dssr","DSSR"),("domaines.html#droits-vbg","Droits et lutte contre les VBG")],("actions-terrain.html","Voir nos missions")),
 ("kits","04 / ACCÈS AUX RESSOURCES","♡","Distribution de kits","Des actions de soutien matériel destinées aux femmes et aux jeunes filles en situation de vulnérabilité : kits d'hygiène et de première nécessité.","Soutien direct",[("domaines.html#dignite-menstruelle","Dignité menstruelle")],None),
 ("empowertalk","05 / LEADERSHIP","◉","EmpowerTalk","Des espaces de dialogue et de partage consacrés au leadership féminin, à l'autonomisation, à la prise de parole et à la participation des femmes dans la société.","Voix · Influence · Action",[("domaines.html#leadership","Leadership féminin et autonomisation")],None),
 ("bo-loucha","06 / CULTURE & LEADERSHIP","▤","Club Le Bô Loucha","Un espace de lecture, de découverte et de développement du leadership des jeunes femmes, basé à Bouaké.","Lire · Découvrir · Grandir",[("domaines.html#leadership","Leadership féminin et autonomisation")],None),
]
domains = [
 ("dssr","01","Santé sexuelle et reproductive et droits associés (DSSR)","Promouvoir l'accès à une information fiable, renforcer les connaissances des adolescentes et des femmes sur leur santé et favoriser l'exercice de leurs droits sexuels et reproductifs.",[("programmes.html#nyale","Atelier Nyalê"),("programmes.html#rural","Sensibilisation rurale"),("on-explique.html","ON EXPLIQUE")]),
 ("dignite-menstruelle","02","Dignité menstruelle et lutte contre la précarité menstruelle","Améliorer l'accès aux produits d'hygiène menstruelle, déconstruire les tabous et contribuer à des environnements scolaires et sociaux plus inclusifs.",[("programmes.html#box","Box de Dignité"),("programmes.html#kits","Distribution de kits"),("innovations.html#cycle","Cycle+")]),
 ("droits-vbg","03","Droits des femmes et des filles et lutte contre les VBG","Contribuer à la prévention des violences basées sur le genre, à la sensibilisation aux droits et à la promotion d'environnements respectueux de la dignité humaine.",[("programmes.html#rural","Sensibilisation rurale"),("innovations.html#quiz","Quiz Dignité")]),
 ("education","04","Éducation et prévention des grossesses précoces","Renforcer les connaissances, les capacités de décision et la confiance des adolescentes à travers des activités éducatives et participatives.",[("programmes.html#nyale","Atelier Nyalê"),("on-explique.html","ON EXPLIQUE")]),
 ("leadership","05","Leadership féminin et autonomisation","Développer les capacités d'expression, de participation, de prise de décision et de leadership des jeunes filles et des femmes.",[("programmes.html#empowertalk","EmpowerTalk"),("programmes.html#bo-loucha","Club Le Bô Loucha")]),
 ("climat","06","Éducation communautaire et résilience climatique","Explorer les liens entre les changements climatiques, les inégalités de genre, l'accès à l'eau, l'hygiène menstruelle et la continuité des services de santé sexuelle et reproductive.",[("#engagement-climat","Notre engagement climat")]),
 ("medias","07","Médias, production audiovisuelle et communication pour le changement social","Produire des vidéos éducatives, des séries animées et des contenus de communication pour informer, déconstruire les idées reçues et porter la voix des femmes et des adolescentes.",[("on-explique.html","ON EXPLIQUE"),("innovations.html#on-explique","Nos outils numériques")]),
]
def prog_card(p):
    pid,num,icon,name,text,tag,_,_ = p
    return f'<a class="program reveal" href="programmes.html#{pid}"><span class="num">{num}</span><div class="icon" aria-hidden="true">{icon}</div><h3>{name}</h3><p>{text}</p><span class="tagline">{tag}</span></a>'

stats = '''<section class="stats" aria-label="Chiffres clés"><div class="container stats-grid">
 <div class="stat"><strong>3 500+</strong><span>Filles et femmes sensibilisées</span></div>
 <div class="stat"><strong>55</strong><span>Boxes de Dignité installées à ce jour</span></div>
 <div class="stat"><strong>25+</strong><span>Localités touchées</span></div>
 <div class="stat"><strong>6</strong><span>Programmes</span></div>
</div></section>'''

news = [
 ('<div class="news-image"><img src="assets/img/saint-viateur-2026-groupe.jpg" alt="Les participantes de la consultation au Collège Saint-Viateur de Bouaké" loading="lazy"></div>',"Décembre 2026 · Plaidoyer","Dignité menstruelle : 28 jeunes filles consultées au Collège Saint-Viateur de Bouaké.","Deuxième consultation du plaidoyer : 52 jeunes filles écoutées au total.","actualite-consultation-dignite-menstruelle-saint-viateur-bouake-2026.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/kkro-2026-groupe.jpg" alt="Les participantes de la consultation au Collège Bonne Semence de Kouassi-Kouassikro" loading="lazy"></div>',"Décembre 2026 · Plaidoyer","Dignité menstruelle : 24 filles de Kouassi-Kouassikro ont pris la parole.","Première consultation du plaidoyer national, avec ARROW et Akina Mama wa Afrika.","actualite-consultation-dignite-menstruelle-kouassi-kouassikro-2026.html","Lire le récit"),
 ('<div class="news-image pattern"><div><b>24</b><span>adolescentes · Kouassi-Kouassikro</span></div></div>',"Décembre 2026 · Éducation","Impact Arcade : une activité interactive au collège de Kouassi-Kouassikro.","24 adolescentes ont travaillé sur les mythes menstruels, l'endométriose, les phases du cycle et l'anatomie reproductive.","impact.html#impact-arcade","Lire les résultats"),
 ('<div class="news-image"><img src="assets/img/ep05-miniature.jpg" alt="Image de l\'épisode 05 de ON EXPLIQUE" loading="lazy"></div>',"Décembre 2026 · ON EXPLIQUE","Quatre épisodes « Mythe ou réalité ? » en ligne.","Les seins, le vagin, le corps après l'accouchement, le désir après 40 ans : quatre idées reçues reprises point par point, avec transcription et explications.","on-explique.html","Regarder les épisodes"),
 ('<div class="news-image"><img src="assets/img/feminicides-2026-conference.jpg" alt="La tribune de la conférence de presse sur les féminicides" loading="lazy" style="object-position:50% 45%"></div>',"Novembre 2026 · Plaidoyer","Féminicides : Happy Mum's à la conférence de presse pour la reconnaissance de ces crimes.","Avec la Ligue Ivoirienne des Droits des Femmes et COMFÉMINISTES CI.","actualite-conference-feminicides-2026.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/nyale-2026-groupe.jpg" alt="Les participantes des Ateliers Nyalê à Bouaké" loading="lazy"></div>',"Janvier 2026 · Éducation","Ateliers Nyalê : une première session au Collège Saint Viateur de Bouaké.","Le corps, les règles, l'estime de soi, et une lettre écrite à son propre corps.","actualite-ateliers-nyale-bouake-2026.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/sourire-rouge-2025-kit.jpg" alt="Une bénéficiaire de l\'Opération Sourire Rouge avec son kit" loading="lazy" style="object-position:50% 35%"></div>',"Décembre 2025 · Terrain","Opération Sourire Rouge : 102 kits d'hygiène distribués à Gonzague Terre Rouge.","Une action de proximité contre la précarité menstruelle, portée par les dons et les partages.","actualite-operation-sourire-rouge-2025.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/leboloucha-2025-groupe.jpg" alt="Des participantes du club de lecture avec le roman Naïma" loading="lazy" style="object-position:50% 40%"></div>',"Novembre 2025 · Culture","Club de lecture Lebôloucha Bouaké : une première rencontre autour de Naïma.","Amour, courage et liberté de choix : un roman de Nania Koulibali et des avis bien partagés.","actualite-club-lecture-leboloucha-bouake-2025.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/empowertalk-2025-affiche.jpg" alt="Affiche du premier EmpowerTalk" loading="lazy" style="object-position:50% 40%"></div>',"Novembre 2025 · Médias","EmpowerTalk : le premier live, sur les histoires et comptines africaines.","Avec Astou Diop, fondatrice de Vijana Collection.","actualite-empowertalk-2025.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/happy-christmas-2024-groupe.jpg" alt="Les enfants de la Fondation Sara en bonnets de Noël" loading="lazy"></div>',"Décembre 2024 · Enfance","Happy Christmas 2024 : la deuxième édition à la Fondation Sara de Bonoua.","Animations, repas partagé et cadeaux.","actualite-happy-christmas-2024.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/irho-lame-2024-groupe.jpg" alt="Les participantes d\'Irho Lamé avec leurs sacs Happy Mum\'s" loading="lazy"></div>',"Octobre 2024 · Terrain","Irho Lamé : santé et dignité des femmes, avec les anciens élèves du village.","Hygiène menstruelle et prévention du cancer.","actualite-irho-lame-2024.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/terrain-abie-2024-groupe.jpg" alt="Les jeunes filles d\'Abié avec leur kit Happy Mum\'s" loading="lazy"></div>',"Août 2024 · Terrain","Abié : près de 200 jeunes filles sensibilisées à l'hygiène menstruelle.","Une journée pour démystifier les règles, avec distribution de kits d'hygiène et de fournitures scolaires.","actualite-abie-2024.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/grand-lahou-2023-groupe.jpg" alt="Les participantes de Grand-Lahou avec leurs sacs Happy Mum\'s" loading="lazy"></div>',"Juin 2023 · Terrain","Grand-Lahou : dignité menstruelle et lutte contre la stigmatisation.","Information, ateliers et sacs d'hygiène pour les filles et les femmes.","actualite-grand-lahou-2023.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/kagbolo-2022-kits.jpg" alt="Les participantes de Kagbolodougou avec leurs kits Happy Mum\'s" loading="lazy"></div>',"Octobre 2022 · Terrain","Kagbolodougou : plus de 500 jeunes filles sensibilisées à l'hygiène menstruelle.","Avec le personnel de santé (Octobre Rose) et l'équipe éducative.","actualite-kagbolodougou-2022.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/gbetitapea-2022-groupe.jpg" alt="Les participantes de Gbetitapea avec leurs kits Happy Mum\'s" loading="lazy"></div>',"Juillet 2022 · Terrain","Gbetitapea : cycle, fécondité et fausses croyances sur la contraception.","Plus de 60 jeunes filles sensibilisées près de Daloa, et des kits pour toutes.","actualite-gbetitapea-daloa-2022.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/anniversaire-2022-certificat.jpg" alt="Remise d\'un certificat de remerciement lors des trois ans de Happy Mum\'s" loading="lazy"></div>',"Juin 2022 · Vie de l'ONG","Happy Mum's fête ses trois ans d'engagement.","Un échange sur le bien-être psychologique des femmes, des membres mis à l'honneur, un repas et le gâteau.","actualite-trois-ans-happy-mums-2022.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/terrain-timbe-2022-groupe.jpg" alt="Les jeunes filles de Timbe et l\'équipe Happy Mum\'s" loading="lazy" style="object-position:45% 50%"></div>',"Juin 2022 · Terrain","Timbe (Katiola) : 158 jeunes filles sensibilisées à l'hygiène menstruelle.","Une journée sur le cycle, l'hygiène et les risques des grossesses précoces, clôturée par une distribution de kits.","actualite-timbe-katiola-2022.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/terrain-adjahui-2022-groupe.jpg" alt="Les jeunes filles d\'Adjahui avec leurs kits Happy Mum\'s" loading="lazy"></div>',"Avril 2022 · Terrain","Adjahui (Port-Bouët) : 60 jeunes filles sensibilisées à l'hygiène menstruelle.","Première activité de l'année 2022, à la paroisse Notre-Dame de la Compassion, avec distribution de kits.","actualite-adjahui-port-bouet-2022.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/team-building-2022-lagune.jpg" alt="Les membres des trois organisations au bord de la lagune" loading="lazy"></div>',"Février 2022 · Vie de l'ONG","Team building avec Give Smiles et Bénévoles en Action – Africa.","Paintball, jeux et programmes 2022 à Yopougon.","actualite-team-building-2022.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/happy-christmas-2021-cadeaux.jpg" alt="Des enfants lèvent leurs cadeaux avec la Mère Noël" loading="lazy" style="object-position:50% 30%"></div>',"Décembre 2021 · Enfance","Happy Christmas : une centaine de jouets pour les enfants de Koumassi Campement.","La première édition, avec la Mère Noël.","actualite-happy-christmas-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/terrain-amamou-2021-groupe.jpg" alt="Les participantes d\'Amamou avec leurs kits" loading="lazy"></div>',"Novembre 2021 · Terrain","Amamou : une centaine de jeunes filles sensibilisées à l'hygiène menstruelle.","Quatre groupes par âge, des sages-femmes et les mamans de l'AFEC pour briser les tabous autour des règles.","actualite-amamou-hygiene-menstruelle.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/jide-2021-droits.jpg" alt="Des enfants tiennent des pancartes sur leurs droits" loading="lazy"></div>',"Novembre 2021 · Enfance","JIDE : une visite à la caserne des pompiers de Bouaké.","Droits de l'enfant, sécurité et bons réflexes.","actualite-jide-pompiers-bouake-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/golikro-2021-groupe.jpg" alt="Le rassemblement sous le manguier de Golikro" loading="lazy"></div>',"Octobre 2021 · Terrain","Golikro : hygiène menstruelle et santé reproductive, près de Bouaké.","Échanges, personnel soignant et kits hygiéniques.","actualite-golikro-bouake-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/pouponniere-yopougon-don.jpg" alt="Remise des dons à la pouponnière de Yopougon-Attié" loading="lazy"></div>',"Octobre 2021 · Enfance","Pouponnière de Yopougon-Attié : lait, couches et repas pour les tout-petits.","Un appel aux dons, puis une visite de solidarité.","actualite-pouponniere-yopougon-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/bhs-2021-lecture.jpg" alt="Des enfants lisent au club Be Happy &amp; Smiles" loading="lazy"></div>',"Juillet – août 2021 · Éducation","Be Happy &amp; Smiles : un club de lecture à l'orphelinat Le Bon Berger de Bouaké.","Avec Give Smiles : lecture, créativité, fête de clôture et fournitures scolaires pour 10 apprenants.","actualite-club-lecture-be-happy-smiles-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/mondoukou-2021-echange.jpg" alt="Échanges avec les jeunes filles de l\'orphelinat de Mondoukou" loading="lazy"></div>',"Mai 2021 · Terrain","Mondoukou : jeux, danse et sensibilisation à l'orphelinat des filles.","Un kit hygiénique pour chaque participante.","actualite-mondoukou-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/gbagbam-2021-groupe.jpg" alt="Les participantes de Gbagbam avec leurs kits Happy Mum\'s" loading="lazy"></div>',"Mai 2021 · Terrain","Gbagbam : hygiène menstruelle, grossesses précoces et écoute des jeunes filles mères.","Une sensibilisation à environ 60 km de Divo.","actualite-gbagbam-divo-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/debrimou-2021-groupe.jpg" alt="Les jeunes filles de Debrimou avec leurs kits Happy Mum\'s" loading="lazy"></div>',"Avril 2021 · Terrain","Debrimou : 98 jeunes filles sensibilisées, 98 kits hygiéniques remis.","Hygiène menstruelle et prévention des grossesses précoces dans la région de Dabou.","actualite-debrimou-dabou-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/kkro-2021-groupe.jpg" alt="Les participantes de Kouassi-Kouassikro avec leurs kits" loading="lazy"></div>',"Février 2021 · Terrain","Kouassi-Kouassikro : 211 kits hygiéniques et une journée pour lever les tabous.","Hygiène menstruelle, démonstrations et échanges.","actualite-kouassi-kouassikro-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/pique-nique-2021-groupe.jpg" alt="Des membres de Happy Mum\'s au Jardin botanique de Bingerville" loading="lazy"></div>',"Janvier 2021 · Familles","Happy Pique-Nique : une journée en famille au Jardin botanique de Bingerville.","Des jeux pour les enfants, du maquillage et des échanges pour les mamans.","actualite-happy-pique-nique-2021.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/assinie-2020-sensibilisation.jpg" alt="Sensibilisation à l\'hygiène menstruelle à Assinie Sagbadou" loading="lazy"></div>',"Décembre 2020 · Terrain","Assinie Sagbadou : hygiène menstruelle le matin, Noël des enfants l'après-midi.","Sensibilisation, kits hygiéniques, jeux et goûter pour toute la communauté.","actualite-assinie-sagbadou-2020.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/jide-2020-akwaba.jpg" alt="Les enfants de La Maison de Bambi à l\'Hôtel monAfrik" loading="lazy"></div>',"Novembre 2020 · Enfance","JIDE 2020 : une journée dans les médias et l'hôtellerie à Bouaké.","Radio Media Plus, RTI Bouaké et le Monafrik Hôtel.","actualite-jide-medias-hotellerie-bouake-2020.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/djimini-2020-groupe.jpg" alt="Les participantes de Djiminikoffikro avec leurs kits Happy Mum\'s" loading="lazy"></div>',"Octobre 2020 · Terrain","Djiminikoffikro : hygiène menstruelle, sport et kits pour les filles et les femmes.","Une sensibilisation dans la région d'Adiaké, avec une séance de sport animée par Sport Fit.","actualite-djiminikoffikro-adiake-2020.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/motiamo-2020-groupe.jpg" alt="Les jeunes filles de Motiamo lèvent leurs kits Happy Mum\'s" loading="lazy"></div>',"Septembre 2020 · Terrain","Motiamo : hygiène menstruelle, prévention des grossesses précoces et 250 kits.","Une journée d'échanges près de Bondoukou, avec le soutien d'Always.","actualite-motiamo-bondoukou-2020.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/christmas-week-2019-espace.jpg" alt="L\'espace jeux de la Plateau Christmas Week" loading="lazy"></div>',"Décembre 2019 · Événement","Plateau Christmas Week : sept jours de fête au bord de la lagune.","Jeux pour enfants, marché de Noël et lounge.","actualite-plateau-christmas-week-2019.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/glissimissi-2019-groupe.jpg" alt="Les enfants de Tabou réunis pour GLISSIMISSI" loading="lazy"></div>',"Décembre 2019 · Enfance","GLISSIMISSI : un arbre de Noël pour 120 enfants en pays Dida.","Coloriage, théâtre, chant, lecture, danse, tam-tam parleur et cadeaux au village de Tabou.","actualite-glissimissi-arbre-de-noel-2019.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/octobre-rose-2019-sport.jpg" alt="Des femmes en t-shirts roses Octobre Rose lèvent le poing" loading="lazy"></div>',"Octobre 2019 · Santé","Octobre Rose au Plateau : sport, sensibilisation et dépistage du cancer du sein.","Avec la Mairie du Plateau.","actualite-octobre-rose-plateau-2019.html","Lire le récit"),
 ('<div class="news-image"><img src="assets/img/meetup-2019-groupe.jpg" alt="Selfie de groupe du premier Meet-Up Happy Mum\'s" loading="lazy"></div>',"Août 2019 · Vie de l'ONG","Premier Meet-Up : l'autonomisation de la jeune fille mère.","Témoignages de LALA Meita Soumahoro et Marie-Josèphe Koutouan.","actualite-meet-up-jeune-fille-mere-2019.html","Lire le récit"),
 (f'<div class="news-image"><img src="{IMG["n2"]}" alt="Jeunes filles découvrant leur kit d\'hygiène" loading="lazy"></div>',"Mobilisation communautaire","La sensibilisation au plus près des communautés.","Écouter, partager des informations fiables et construire des réponses adaptées aux réalités locales.","actions-terrain.html","Voir nos actions terrain"),
 ('<div class="news-image"><img src="assets/img/box-de-dignite.jpg" alt="Une Box de Dignité installée au mur" loading="lazy" style="object-position:50% 20%"></div>',"Innovation","Des outils numériques pour apprendre autrement.","Des ressources pédagogiques accessibles pour prolonger les actions de terrain.","innovations.html","Nos innovations"),
]
NEWS_THEMES = [("terrain","Terrain"),("enfance","Enfance et familles"),("plaidoyer","Plaidoyer et santé"),("education","Éducation et médias"),("ong","Vie de l'ONG")]
def news_theme(cat):
    c = cat.split("·")[-1].strip()
    if c in ("Enfance","Familles"): return "enfance"
    if c in ("Plaidoyer","Santé","Santé publique","Droits des femmes","Démocratie","Francophonie"): return "plaidoyer"
    if c in ("Éducation","Culture","Médias","ON EXPLIQUE","Innovation"): return "education"
    if c in ("Vie de l'ONG","Événement"): return "ong"
    return "terrain"
def news_card(n):
    img,cat,title,text,href,more = n
    y = re.search(r"(20\d\d)", cat)
    return f'<article class="news-card reveal" data-fy="{y.group(1) if y else ""}" data-ft="{news_theme(cat)}">{img}<div class="news-body"><small>{cat}</small><h3>{title}</h3><p>{text}</p><a class="more" href="{href}">{more} →</a></div></article>'

CONSULT_URL = "actualite-consultation-dignite-menstruelle-kouassi-kouassikro-2026.html"
ART40 = "actualite-consultation-dignite-menstruelle-saint-viateur-bouake-2026.html"
CONSULT_FEATURE = f'''<section class="section consult-feature-wrap"><div class="container">
 <article class="consult-feature reveal">
  <div class="cf-media cf-duo">
   <a href="{CONSULT_URL}"><img src="assets/img/kkro-2026-groupe.jpg" alt="Les participantes de la consultation au Collège Bonne Semence de Kouassi-Kouassikro" loading="lazy" width="1600" height="1205"><span class="cf-place">Milieu rural · Kouassi-Kouassikro</span></a>
   <a href="{ART40}"><img src="assets/img/saint-viateur-2026-groupe.jpg" alt="Les participantes de la consultation au Collège Saint-Viateur de Bouaké" loading="lazy"><span class="cf-place">Milieu urbain · Bouaké</span></a>
   <span class="cf-badge">À la une · Plaidoyer national</span>
  </div>
  <div class="cf-body">
   <span class="eyebrow">Décembre 2026 · Kouassi-Kouassikro et Bouaké</span>
   <h2>Dignité menstruelle : 52 filles ont pris la parole.</h2>
   <p>Deux consultations, une en milieu rural et une en milieu urbain, pour notre plaidoyer national avec ARROW et Akina Mama wa Afrika. Avant de parler aux décideurs, nous avons écouté les premières concernées.</p>
   <ul class="cf-figs">
    <li><b>52</b><span>jeunes filles consultées au total</span></li>
    <li><b>24</b><span>en milieu rural, au Collège Bonne Semence de Kouassi-Kouassikro, le 5 décembre</span></li>
    <li><b>28</b><span>en milieu urbain, au Collège Saint-Viateur de Bouaké, le 9 décembre</span></li>
   </ul>
   <p class="cf-note">L'analyse des réponses des deux consultations est en cours. Les résultats complets seront publiés ici.</p>
   <div class="hero-actions"><a class="btn light" href="{CONSULT_URL}">La consultation en milieu rural <span class="arrow">↗</span></a><a class="btn light" href="{ART40}">La consultation en milieu urbain <span class="arrow">↗</span></a></div>
  </div>
 </article>
</div></section>'''
home = f'''<section class="welcome-video" aria-label="Vidéo de présentation de Happy Mum's"><div class="container">
 <div class="wv-frame">
  <video id="welcomeVideo" class="wv-video" src="assets/videos/video-accueil-720.mp4" poster="assets/img/video-accueil-poster.jpg" muted playsinline preload="metadata" width="1280" height="720" aria-describedby="wvDesc"></video>
  <p id="wvDesc" class="sr-only">Vidéo de 50 secondes : le silence autour des règles, la naissance de Happy Mum's en 2019, nos actions de terrain, nos outils (Quiz Dignité, Cycle+, le livret Mon Cycle & Ma Confiance), notre impact (3 500 filles et femmes sensibilisées, 55 Box de Dignité, plus de 25 localités) et notre devise : informer, éduquer, agir pour la dignité des femmes et des filles.</p>
  <button type="button" class="wv-close" id="wvClose" aria-label="Fermer la vidéo et continuer sur le site">✕ <span>Fermer</span></button>
  <div class="wv-controls">
   <button type="button" class="wv-btn" id="wvPlay" aria-label="Mettre la vidéo en pause">❚❚</button>
   <button type="button" class="wv-btn wv-sound" id="wvSound" aria-label="Activer le son">🔇 <span>Activer le son</span></button>
  </div>
 </div>
</div></section>
<section class="hero hero-bg">
 <img class="hero-bg-img" src="assets/img/hero-dignite.jpg" alt="" fetchpriority="high" width="1600" height="1067">
 <div class="container">
  <div class="hero-copy reveal">
   <span class="eyebrow">ONG ivoirienne · Fondée en 2019</span>
   <h1>Faire de la dignité des femmes et des filles <em>une réalité.</em></h1>
   <p class="lead">Depuis 2019, l'ONG Happy Mum's agit pour améliorer les conditions de vie des femmes et des jeunes filles en Côte d'Ivoire. Éducation, santé sexuelle et reproductive, lutte contre la précarité menstruelle, droits et leadership féminin : nous développons des initiatives concrètes face aux inégalités qui pèsent sur leur quotidien.</p>
   <div class="hero-actions"><a class="btn" href="ong.html">Découvrir notre organisation <span class="arrow">↗</span></a><a class="btn ghost" href="programmes.html">Explorer nos actions</a><a class="btn ghost" href="nous-soutenir.html">Devenir partenaire</a><button type="button" class="btn ghost wv-reopen" id="wvReopen" hidden>▶ Revoir notre vidéo (50 s)</button></div>
   <div class="hero-meta"><span class="meta-line"></span><span>Sensibilisation · Accès aux ressources · Innovation sociale · Plaidoyer</span></div>
  </div>
 </div>
</section>
{stats}
{CONSULT_FEATURE}
<section class="section"><div class="container about-grid">
 <div class="about-image reveal"><img src="{IMG['about']}" alt="Une animatrice de Happy Mum's échange avec un groupe de jeunes filles à Timbe" loading="lazy" style="object-position:62% 50%"><span class="image-label">Sensibilisation à Timbe (Katiola), juin 2022</span></div>
 <div class="about-copy reveal"><span class="eyebrow">Qui sommes-nous ?</span><h2>Une organisation engagée pour transformer les réalités vécues par les femmes et les filles.</h2>
  <p>Fondée en 2019 à Abidjan, l'ONG Happy Mum's travaille pour la santé, la dignité et les droits des femmes et des jeunes filles, en ville comme en milieu rural.</p>
  <p>Notre conviction : l'accès à l'information, aux ressources et aux opportunités est un levier essentiel pour que chaque femme et chaque fille puisse exercer ses droits.</p>
  <div class="section-cta"><a class="btn" href="ong.html">Notre histoire et notre équipe <span class="arrow">↗</span></a></div></div>
</div></section>
<section class="section programs"><div class="container">
 <div class="section-head reveal"><div><span class="eyebrow">Nos domaines d'intervention</span><h2>Agir sur les inégalités, accompagner les transformations.</h2></div><p>Sept domaines complémentaires guident nos programmes et nos actions de terrain.</p></div>
 <div class="dom-teaser reveal">{"".join(f'<a href="domaines.html#{d[0]}"><span>{d[1]}</span>{d[2]}</a>' for d in domains)}</div>
 <div class="section-cta"><a class="btn secondary" href="domaines.html">Voir nos domaines d'intervention <span class="arrow">↗</span></a></div>
</div></section>
<section class="section"><div class="container">
 <div class="section-head reveal"><div><span class="eyebrow">Nos programmes</span><h2>Des initiatives concrètes, pensées pour les communautés.</h2></div><p>Six programmes associent éducation, accès aux ressources, expression et autonomisation.</p></div>
 <div class="program-grid">{"".join(prog_card(p) for p in programs[:3])}</div>
 <div class="section-cta"><a class="btn" href="programmes.html">Voir les six programmes <span class="arrow">↗</span></a></div>
</div></section>
<section class="section home-oe"><div class="container home-oe-grid">
 <div class="reveal"><span class="eyebrow">ON EXPLIQUE · Notre espace audiovisuel</span><h2>Parce que comprendre change tout.</h2><p>Des vidéos éducatives pour mieux comprendre son corps, connaître ses droits et questionner les idées reçues. Chaque épisode est transcrit et accompagné d'explications.</p><div class="section-cta"><a class="btn light" href="on-explique.html">Entrer dans ON EXPLIQUE <span class="arrow">↗</span></a></div></div>
 <a class="oe-feature reveal" data-oe-feature href="on-explique.html"><img src="assets/img/ep03-miniature.jpg" alt="" width="1280" height="720"><span class="oe-play" aria-hidden="true"></span><span class="oe-feature-cap"><span><small data-oe-meta>Dernier épisode</small><strong data-oe-title>Le vagin s'élargit-il avec trop de partenaires ?</strong></span><span class="arrow" aria-hidden="true">↗</span></span></a>
</div></section>
<section class="section"><div class="container">
 <div class="section-head reveal"><div><span class="eyebrow">Nos innovations</span><h2>De nouvelles réponses aux enjeux de dignité.</h2></div><p>Ces outils prolongent nos interventions de terrain et ouvrent de nouvelles possibilités d'accès à l'éducation.</p></div>
 <div class="mini-links">
  <a class="mini reveal" href="innovations.html#box"><small>Innovation sociale</small><h3>Box de Dignité</h3><p>L'accès gratuit aux produits menstruels dans les espaces partenaires.</p></a>
  <a class="mini reveal" href="innovations.html#quiz"><small>Apprendre en jouant</small><h3>Quiz Dignité</h3><p>Quiz, jeux et défis en français et en anglais.</p></a>
  <a class="mini reveal" href="innovations.html#cycle"><small>Comprendre son cycle</small><h3>Cycle+</h3><p>Un assistant numérique dédié à l'information menstruelle.</p></a>
 </div>
</div></section>
<section class="section programs"><div class="container">
 <div class="section-head reveal"><div><span class="eyebrow">Actualités</span><h2>Sur le terrain et au-delà.</h2></div><p>Les temps forts, les initiatives et les nouvelles de l'ONG.</p></div>
 <div class="news-grid home-news">{"".join(news_card(n) for n in [x for x in news if not any(u in x[4] for u in (CONSULT_URL,ART40))][:3])}</div>
 <div class="section-cta"><a class="btn secondary" href="actualites.html">Toutes les actualités <span class="arrow">↗</span></a></div>
</div></section>'''
page("index.html","ONG Happy Mum's — Faire de la dignité des femmes et des filles une réalité",
 "ONG ivoirienne fondée en 2019 à Abidjan. Santé sexuelle et reproductive, dignité menstruelle, droits des femmes et des filles, leadership féminin.",
 home, scripts=["on-explique.js"])

# ------------------------------------------------------------------ L'ONG
team = [
 ("sita","equipe-sita-audrey-flore.jpg","Sita Audrey Flore Mamadou\u2011Vehi","Présidente fondatrice",
  "Entrepreneure sociale et dirigeante associative ivoirienne, elle a fondé l'ONG Happy Mum's en 2019. Son engagement s'inscrit au croisement des droits des femmes et des filles, de la santé et des droits sexuels et reproductifs, de l'innovation sociale et du développement durable.",
  ["Sita Audrey Flore Mamadou-Vehi est une entrepreneure sociale et dirigeante associative ivoirienne, fondatrice et présidente de l'ONG Happy Mum's, créée en 2019. Son engagement s'inscrit au croisement des droits des femmes et des filles, de la santé et des droits sexuels et reproductifs, de l'innovation sociale et du développement durable.",
   "Depuis plusieurs années, elle œuvre à faire de l'éducation, de l'accès à l'information et de la mobilisation communautaire des leviers d'amélioration des conditions de vie des femmes et des jeunes filles. À travers Happy Mum's, elle impulse des initiatives de sensibilisation à la santé menstruelle, de prévention des grossesses précoces, de promotion du leadership féminin et de lutte contre les violences basées sur le genre.",
   "Convaincue du potentiel de l'innovation numérique comme outil d'inclusion et d'émancipation, elle contribue au développement de solutions éducatives accessibles, notamment Quiz Dignité et Cycle+, qui associent technologies numériques, apprentissage interactif et éducation à la santé menstruelle. Elle porte également un intérêt particulier à la valorisation du patrimoine féminin africain et à la création de nouveaux espaces d'apprentissage destinés aux jeunes générations.",
   "Son parcours s'enrichit d'expériences et de formations dans les domaines de l'entrepreneuriat, des droits de l'enfant, du leadership et de la programmation sensible aux conflits. Sa participation à des rencontres et initiatives panafricaines et internationales nourrit une vision qui dépasse les interventions communautaires : faire reconnaître les droits, les besoins et les réalités des femmes et des filles comme des priorités du développement et des politiques publiques.",
   "Elle accorde par ailleurs une place croissante à la justice climatique, notamment aux interactions entre les crises environnementales, la précarité menstruelle et la continuité des services de santé sexuelle et reproductive.",
   "À travers son leadership, Sita Audrey Flore Mamadou-Vehi défend une approche du développement dans laquelle les femmes et les filles ne sont pas uniquement bénéficiaires des actions, mais actrices à part entière des transformations sociales, éducatives et institutionnelles.",
   "<strong>Son ambition :</strong> contribuer à faire émerger une génération de femmes et de filles informées de leurs droits, capables de faire des choix éclairés et pleinement actrices de leur avenir."]),
 ("carine","equipe-carine-ehui.jpg","Carine Ehui","Trésorière",
  "Elle rejoint Happy Mum's en 2020 comme bénévole. Devenue trésorière, elle contribue à la gestion financière, au suivi des ressources et à la bonne utilisation des moyens mobilisés pour les programmes de l'ONG.",
  ["Certaines histoires d'engagement commencent par un simple geste de solidarité. Celle de Carine Ehui au sein de l'ONG Happy Mum's commence en 2020, lorsqu'elle rejoint l'organisation en qualité de bénévole.",
   "À ses débuts, elle participe à la dynamique associative et découvre progressivement les réalités de l'engagement communautaire, les exigences du travail de terrain et l'importance de contribuer à des initiatives qui améliorent les conditions de vie des femmes et des jeunes filles.",
   "Au fil de son parcours, son implication au sein de l'organisation évolue. De bénévole, elle devient aujourd'hui Trésorière de l'ONG Happy Mum's, une fonction qui l'inscrit au cœur de la gouvernance et du suivi financier de l'organisation.",
   "Dans ses responsabilités, elle contribue à la gestion financière, au suivi des ressources et à la bonne utilisation des moyens mobilisés pour soutenir les programmes et les activités de l'ONG.",
   "Son parcours illustre une dimension essentielle de la vie associative : la possibilité de grandir au sein d'une organisation, d'y développer ses responsabilités et de participer durablement à sa structuration.",
   "De son engagement bénévole en 2020 à ses responsabilités actuelles, Carine Ehui poursuit son parcours au service de la mission de Happy Mum's."]),
 ("marie-paule","equipe-marie-paule-bindedou.jpg","Marie-Paule Bindedou","Responsable bénévole et animatrice communautaire",
  "Elle met son énergie, son aisance relationnelle et ses capacités d'animation au service des actions de sensibilisation et de proximité. Particulièrement appréciée des enfants, elle transforme les séances en vrais moments d'échange.",
  ["Au sein de l'ONG Happy Mum's, Marie-Paule Bindedou occupe une place essentielle dans la mobilisation communautaire et l'animation des activités de terrain. Responsable bénévole, elle met son énergie, son aisance relationnelle et ses capacités d'animation au service des actions de sensibilisation et de proximité menées par l'organisation.",
   "Elle se distingue par sa capacité à mobiliser les publics, capter l'attention, faciliter les échanges et instaurer une atmosphère propice à la participation. Auprès des femmes, des jeunes filles et des enfants, elle sait adapter son approche, rendre les messages accessibles et transformer les séances de sensibilisation en véritables moments d'interaction et d'apprentissage.",
   "Dotée d'un excellent sens du contact et d'une personnalité dynamique, Marie-Paule apporte une dimension humaine et participative aux interventions communautaires. Sa spontanéité, sa créativité dans l'animation et sa capacité à mettre les participants à l'aise font partie de ses atouts les plus remarquables. Particulièrement appréciée des enfants, elle sait créer un environnement dans lequel ils se sentent écoutés, impliqués et libres de participer.",
   "À travers son engagement, elle contribue à renforcer le lien entre Happy Mum's et les communautés, tout en favorisant une approche de sensibilisation vivante, inclusive et accessible.",
   "<strong>Sa force :</strong> savoir mobiliser les personnes, donner vie aux échanges et faire passer des messages importants avec proximité, énergie et authenticité."]),
]
def team_card(t):
    k,img,n,r,short,full=t
    return f'''<article class="tm-card reveal"><div class="tm-photo"><img src="assets/img/{img}" alt="Portrait de {n}" width="600" height="600" loading="lazy" decoding="async"></div>
  <h3>{n}</h3><p class="tm-role">{r}</p><p class="tm-bio">{short}</p>
  <button type="button" class="tm-more" data-bio="bio-{k}" aria-haspopup="dialog">En savoir plus <span aria-hidden="true">→</span></button></article>'''
def team_dialog(t):
    k,img,n,r,short,full=t
    paras="".join(f"<p>{x}</p>" for x in full)
    return f'''<dialog class="tm-dialog" id="bio-{k}" aria-labelledby="bio-{k}-t"><div class="tm-dialog-in">
  <button type="button" class="tm-close" aria-label="Fermer">×</button>
  <div class="tm-dialog-head"><img src="assets/img/{img}" alt="" width="600" height="600" loading="lazy"><div><h3 id="bio-{k}-t">{n}</h3><p class="tm-role">{r}</p></div></div>
  <div class="tm-dialog-body">{paras}</div></div></dialog>'''

ong = f'''<section class="ph"><div class="container">{crumbs([("ong.html","L'ONG")])}
 <div class="ph-grid"><div><span class="eyebrow">L'ONG Happy Mum's</span><h1>Une organisation engagée pour transformer les réalités vécues par les femmes et les filles.</h1><p class="lead">Fondée en 2019 à Abidjan, en Côte d'Ivoire, l'ONG Happy Mum's agit pour la santé, la dignité et les droits des femmes et des jeunes filles.</p>
  <div class="ph-actions"><a class="btn" href="#histoire">Notre histoire</a><a class="btn secondary" href="#equipe">Notre équipe</a></div></div>
 <div class="ph-img"><img src="{IMG['about']}" alt="Une animatrice de Happy Mum's échange avec un groupe de jeunes filles à Timbe" style="object-position:62% 50%"></div></div>
</div></section>
<section class="section" id="histoire"><div class="container split">
 <div class="prose reveal"><span class="eyebrow">Notre histoire</span><h2>D'un soutien aux jeunes mères à l'éducation menstruelle.</h2>
  <p>L'ONG est née le 12 avril 2019 à Abidjan, déclarée auprès de la Préfecture d'Abidjan. Au départ, elle accompagnait de jeunes mères en situation de précarité.</p>
  <p>Sur le terrain, un constat s'est imposé : beaucoup de grossesses précoces étaient liées au manque d'éducation sur le corps et les règles. Des filles vivaient leurs menstruations dans le silence, la honte ou les moqueries, sans information ni produits. La mission s'est alors recentrée sur l'éducation menstruelle et la santé reproductive.</p>
  <p>Aujourd'hui, nous agissons sur la santé menstruelle, la santé sexuelle et reproductive, l'autonomisation des jeunes filles et des jeunes mères, la prévention des violences basées sur le genre et le leadership féminin.</p></div>
 <div class="prose reveal"><span class="eyebrow">Notre manière d'agir</span><h2>Des approches éducatives, participatives et ancrées localement.</h2>
  <p>Notre engagement repose sur une conviction : l'accès à l'information, aux ressources et aux opportunités permet aux femmes et aux filles d'exercer leurs droits et de participer pleinement à la société.</p>
  <p>Nous intervenons en milieu urbain comme en milieu rural, en associant sensibilisation communautaire, accès aux ressources essentielles, innovation sociale, autonomisation et plaidoyer.</p>
  <div class="quote">« De l'information à l'action, nous voulons que chaque fille puisse faire des choix éclairés et vivre dignement. »<small>Sita Audrey Flore · Fondatrice</small></div></div>
</div></section>
<section class="section programs" id="mission"><div class="container">
 <div class="section-head reveal"><div><span class="eyebrow">Mission, vision, valeurs</span><h2>Ce qui nous guide.</h2></div></div>
 <div class="card-grid">
  <div class="c-card reveal"><div class="symbol">◎</div><h3>Notre mission</h3><p>Renforcer l'accès des femmes et des filles à l'information, aux ressources et aux opportunités nécessaires pour exercer leurs droits et faire leurs propres choix.</p></div>
  <div class="c-card reveal"><div class="symbol">✳</div><h3>Notre vision</h3><p>Une société où chaque femme et chaque fille vit dans la dignité, en sécurité, avec les moyens de décider de son avenir.</p></div>
  <div class="c-card reveal"><div class="symbol">↗</div><h3>Notre approche</h3><p>Éducation, actions de terrain, innovation sociale, plaidoyer et partenariats durables.</p></div>
  <div class="c-card reveal"><div class="symbol">♡</div><h3>Nos valeurs</h3><p>Dignité, respect, égalité, solidarité, participation et redevabilité.</p></div>
 </div>
</div></section>
<section class="section"><div class="container"><div class="big-quote reveal"><span class="eyebrow" style="color:#ff9db0">Notre ambition</span><p style="margin-top:18px">Contribuer à une société dans laquelle aucune fille ne voit son éducation, sa santé, sa dignité ou ses perspectives d'avenir limitées par sa condition sociale ou son genre.</p></div></div></section>
<section class="section team" id="equipe" aria-labelledby="equipe-titre"><div class="container">
 <div class="tm-head reveal"><span class="eyebrow">Notre équipe</span><h2 id="equipe-titre">Les personnes derrière <span class="tm-mark">Happy Mum's</span></h2>
  <p>Une équipe engagée, appuyée sur le terrain par des bénévoles et des relais communautaires.</p></div>
 <div class="tm-grid">{"".join(team_card(t) for t in team)}</div>
 {"".join(team_dialog(t) for t in team)}
 <div class="section-cta"><a class="btn" href="nous-soutenir.html#benevolat">Rejoindre l'équipe comme bénévole <span class="arrow">↗</span></a><a class="btn secondary" href="domaines.html">Nos domaines d'intervention</a></div>
</div></section>'''
page("ong.html","L'ONG — Histoire, mission et équipe · ONG Happy Mum's","Histoire, mission, vision, valeurs et équipe de l'ONG Happy Mum's, fondée en 2019 à Abidjan.", ong, ld_type="AboutPage")

# ------------------------------------------------------------------ DOMAINES
dom_html = "".join(f'''<article class="dom reveal" id="{d[0]}"><div class="dom-num">{d[1]}</div><div><h2>{d[2]}</h2><p>{d[3]}</p></div><div class="dom-links"><small>{"Pour aller plus loin" if d[0]=="climat" else "Programmes et outils liés"}</small><div class="pills">{"".join(f'<a href="{h}">{l}</a>' for h,l in d[4])}</div></div></article>''' for d in domains)
dom = f'''<section class="ph sand"><div class="container">{crumbs([("domaines.html","Nos domaines d'intervention")])}
 <div class="ph-grid"><div><span class="eyebrow">Nos domaines d'intervention</span><h1>Agir sur les inégalités, accompagner les transformations.</h1><p class="lead">Nos interventions s'articulent autour de sept domaines complémentaires. Chacun nourrit nos programmes, nos actions de terrain et nos outils éducatifs.</p></div>
 <aside class="ph-aside"><h2>Les sept domaines</h2><ol>{"".join(f'<li><a href="#{d[0]}"><span>{d[1]}</span>{d[2]}</a></li>' for d in domains)}</ol></aside></div>
</div></section>
<section class="section"><div class="container"><div class="dom-list">{dom_html}</div></div></section>
<section class="section climate" id="engagement-climat"><div class="container climate-grid">
 <div class="reveal"><span class="eyebrow">Notre engagement face aux enjeux climatiques</span><h2>La dignité menstruelle doit aussi être pensée à l'heure des changements climatiques.</h2>
  <p>Les crises climatiques peuvent accentuer les difficultés déjà rencontrées par les femmes et les adolescentes. Happy Mum's souhaite renforcer l'intégration de la justice climatique dans ses actions de santé sexuelle et reproductive et de dignité menstruelle.</p>
  <p>Nous développons cette approche par la réflexion, l'éducation, la sensibilisation et la recherche de solutions adaptées aux réalités locales.</p></div>
 <ul class="reveal"><li>Accès limité à l'eau</li><li>Perturbation des infrastructures sanitaires</li><li>Inondations</li><li>Interruption de certains services essentiels</li></ul>
</div></section>'''
page("domaines.html","Nos domaines d'intervention · ONG Happy Mum's","DSSR, dignité menstruelle, droits des femmes et lutte contre les VBG, éducation, leadership féminin, résilience climatique, médias et communication : les sept domaines d'intervention de Happy Mum's.", dom)

# ------------------------------------------------------------------ PROGRAMMES
def prog_row(p):
    pid,num,icon,name,text,tag,doms,extra = p
    btn = f'<a class="btn secondary" href="{extra[0]}">{extra[1]} <span class="arrow">↗</span></a>' if extra else ""
    return f'''<article class="prog reveal" id="{pid}"><div><span class="num">{num.split(" / ")[0]}</span><div class="icon" aria-hidden="true">{icon}</div></div>
 <div><span class="num">{num.split(" / ")[1]}</span><h2 style="margin-top:8px">{name}</h2><p>{text}</p><span class="tagline">{tag}</span><br>{btn}</div>
 <div class="dom-links"><small>Domaines liés</small><div class="pills">{"".join(f'<a href="{h}">{l}</a>' for h,l in doms)}</div></div></article>'''
prog = f'''<section class="ph"><div class="container">{crumbs([("programmes.html","Nos programmes")])}
 <div class="ph-grid"><div><span class="eyebrow">Nos programmes</span><h1>Des initiatives concrètes, pensées pour répondre aux besoins des communautés.</h1><p class="lead">Nos six programmes associent sensibilisation, accès aux ressources, expression citoyenne et autonomisation.</p></div>
 <aside class="ph-aside"><h2>Les six programmes</h2><ol>{"".join(f'<li><a href="#{p[0]}"><span>{p[1][:2]}</span>{p[3]}</a></li>' for p in programs)}</ol></aside></div>
</div></section>
<section class="section" style="padding-top:20px"><div class="container">{"".join(prog_row(p) for p in programs)}
 <div class="section-cta"><a class="btn" href="contact.html?sujet=Intervention%20%2F%20sensibilisation">Organiser une intervention <span class="arrow">↗</span></a><a class="btn secondary" href="nous-soutenir.html">Soutenir un programme</a></div>
</div></section>'''
page("programmes.html","Nos programmes · ONG Happy Mum's","Atelier Nyalê, Box de Dignité, sensibilisation rurale, distribution de kits, EmpowerTalk et Club Le Bô Loucha.", prog)

# ------------------------------------------------------------------ IMPACT
imp = f'''<section class="ph dark"><div class="container">{crumbs([("impact.html","Notre impact")])}
 <span class="eyebrow">Notre impact</span><h1>Des chiffres. Et surtout, des parcours.</h1><p class="lead">Depuis 2019, nos activités se déploient au contact des communautés, des établissements scolaires et des partenaires locaux.</p>
</div></section>
<section class="section impact" style="padding-top:0"><div class="container">
 <div class="impact-grid reveal">
  <div class="impact-item"><strong>3 500+</strong><h3>Filles et femmes sensibilisées</h3><p>Des temps d'échange et d'information sur la santé, l'hygiène et les droits.</p></div>
  <div class="impact-item"><strong>55</strong><h3>Boxes de Dignité installées à ce jour</h3><p>Des produits menstruels accessibles gratuitement dans les espaces partenaires.</p></div>
  <div class="impact-item"><strong>25+</strong><h3>Localités touchées</h3><p>Des actions conduites dans différentes régions de Côte d'Ivoire.</p></div>
 </div>
 <p class="places">Abidjan (Cocody, Plateau, Port-Bouët) · Tabou · Bondoukou · Adiaké · Assinie · Divo · Bouaké · Katiola · Daloa · Kouassi-Kouassikro · Abié et d'autres localités.</p>
</div></section>
<section class="section" id="impact-arcade"><div class="container"><div class="study reveal">
 <div><span class="eyebrow">L'impact au-delà des distributions</span><h2>Impact Arcade, collège de Kouassi-Kouassikro.</h2>
  <p>En décembre 2026, 24 adolescentes ont participé à une activité éducative interactive consacrée aux mythes menstruels, à l'endométriose, aux phases du cycle et à l'anatomie reproductive.</p>
  <p>L'activité a aussi révélé des besoins d'information. Ces constats nourrissent notre réflexion sur les besoins éducatifs des adolescentes et l'adaptation de nos interventions.</p>
  <div class="section-cta"><a class="btn secondary" href="innovations.html#cycle">Découvrir Cycle+, pour suivre son cycle</a></div></div>
 <div class="study-figs">
  <div class="fig-box"><b>24</b><span>adolescentes ont participé à l'activité</span></div>
  <div class="fig-box"><b>14 sur 24</b><span>déclaraient ne pas suivre leurs menstruations</span><div class="bar" role="img" aria-label="14 sur 24, soit 58 %"><i style="width:58%"></i></div></div>
 </div>
</div></div></section>
<section class="section programs"><div class="container">
 <div class="section-head reveal"><div><span class="eyebrow">Notre cadre</span><h2>Des actions alignées sur les Objectifs de développement durable.</h2></div><p>Nos actions contribuent notamment aux ODD 3, 4, 5, 10 et 17.</p></div>
 <div class="card-grid three">
  <div class="c-card reveal"><h3>Santé et bien-être</h3><p>ODD 3 : information fiable sur la santé menstruelle, sexuelle et reproductive.</p></div>
  <div class="c-card reveal"><h3>Éducation et égalité</h3><p>ODD 4 et 5 : éducation de qualité et égalité entre les femmes et les hommes.</p></div>
  <div class="c-card reveal"><h3>Inégalités et partenariats</h3><p>ODD 10 et 17 : réduire les inégalités et agir avec des partenaires.</p></div>
 </div>
 <div class="section-cta"><a class="btn" href="actions-terrain.html">Voir nos actions terrain <span class="arrow">↗</span></a></div>
</div></section>'''
page("impact.html","Notre impact · ONG Happy Mum's","Chiffres clés et résultats de l'ONG Happy Mum's depuis 2019, dont l'activité Impact Arcade de Kouassi-Kouassikro.", imp)

# ------------------------------------------------------------------ ACTIONS TERRAIN
chrono = [
 ("2019","Premières initiatives à Abidjan et au-delà","Les débuts de l'ONG, autour de l'autonomisation des jeunes femmes et de la santé des femmes. <a href=\"actualite-meet-up-jeune-fille-mere-2019.html\">Le Meet-Up</a> · <a href=\"actualite-octobre-rose-plateau-2019.html\">Octobre Rose</a> · <a href=\"actualite-glissimissi-arbre-de-noel-2019.html\">GLISSIMISSI</a> · <a href=\"actualite-plateau-christmas-week-2019.html\">La Plateau Christmas Week</a>",[
   ("3 août","Cocody, Abidjan","Premier Meet-Up Happy Mum's : autonomisation de la jeune fille mère, avec LALA Meita Soumahoro et Marie-Josèphe Koutouan"),
   ("26 octobre","Plateau, Abidjan","Octobre Rose avec la Mairie du Plateau : sport, sensibilisation et examens cliniques des seins"),
   ("Décembre","Tabou, pays Dida","GLISSIMISSI, arbre de Noël : 120 enfants, sept ateliers culturels et des cadeaux"),
   ("23 – 29 décembre","Espace Coca-Cola, Plateau (Abidjan)","Plateau Christmas Week, organisée par Happy Mum's sous le parrainage du député-maire du Plateau : espace enfants, marché de Noël et lounge")]),
 ("2020","Premières missions rurales","Sensibilisation et distribution de kits dans des villages éloignés d'Abidjan. <a href=\"actualite-motiamo-bondoukou-2020.html\">Le récit de Motiamo</a> · <a href=\"actualite-djiminikoffikro-adiake-2020.html\">Le récit de Djiminikoffikro</a> · <a href=\"actualite-assinie-sagbadou-2020.html\">Le récit d'Assinie Sagbadou</a> · <a href=\"actualite-jide-medias-hotellerie-bouake-2020.html\">La JIDE 2020</a>",[
   ("Septembre","Motiamo (Bondoukou)","Sensibilisation à l'hygiène menstruelle et à la prévention des grossesses précoces, 250 kits remis avec Always"),
   ("Octobre","Djiminikoffikro (Adiaké)","Sensibilisation à l'hygiène menstruelle, séance de sport avec Sport Fit et kits hygiéniques, avec Always"),
   ("Novembre","Bouaké","Journée internationale des droits de l'enfant : découverte de Radio Media Plus, de RTI Bouaké et du Monafrik Hôtel avec les enfants de La Maison de Bambi"),
   ("Décembre","Assinie Sagbadou","Sensibilisation à l'hygiène menstruelle, kits hygiéniques et animation de Noël pour les enfants")]),
 ("2021","Hygiène menstruelle et santé reproductive","Des interventions centrées sur l'hygiène menstruelle et la santé reproductive. <a href=\"actualite-amamou-hygiene-menstruelle.html\">Le récit d'Amamou</a> · <a href=\"actualite-happy-pique-nique-2021.html\">Le Happy Pique-Nique</a> · <a href=\"actualite-club-lecture-be-happy-smiles-2021.html\">Be Happy &amp; Smiles</a> · <a href=\"actualite-kouassi-kouassikro-2021.html\">Kouassi-Kouassikro</a> · <a href=\"actualite-debrimou-dabou-2021.html\">Debrimou</a> · <a href=\"actualite-gbagbam-divo-2021.html\">Gbagbam</a> · <a href=\"actualite-mondoukou-2021.html\">Mondoukou</a> · <a href=\"actualite-pouponniere-yopougon-2021.html\">La pouponnière de Yopougon</a> · <a href=\"actualite-golikro-bouake-2021.html\">Golikro</a> · <a href=\"actualite-jide-pompiers-bouake-2021.html\">JIDE</a>· <a href=\"actualite-happy-christmas-2021.html\">Happy Christmas</a>",[
   ("Janvier","Jardin botanique de Bingerville","Happy Pique-Nique avec les membres et leurs enfants : jeux, ateliers de cuisine et de maquillage"),
   ("20 février","Kouassi-Kouassikro","Sensibilisation des jeunes filles et des femmes à l'hygiène menstruelle, 211 kits hygiéniques remis"),
   ("Avril","Debrimou (Dabou)","Sensibilisation de 98 jeunes filles à l'hygiène menstruelle et à la prévention des grossesses précoces, 98 kits remis"),
   ("Mai","Gbagbam (à 60 km de Divo)","Sensibilisation à l'hygiène menstruelle et aux grossesses précoces, échanges avec des jeunes filles mères"),
   ("29 mai","Orphelinat des filles de Mondoukou","Journée récréative et de sensibilisation à l'hygiène menstruelle, un kit pour chaque participante"),
   ("Juillet – août","Orphelinat Le Bon Berger (Bouaké)","Club de lecture Be Happy & Smiles avec l'association Give Smiles : 10 apprenants, fête de clôture et fournitures scolaires"),
   ("9 octobre","Pouponnière de Yopougon-Attié (Abidjan)","Visite de solidarité : lait infantile, produits alimentaires et couches collectés pour les tout-petits"),
   ("Octobre","Golikro (à 4 km de Bouaké)","Sensibilisation à l'hygiène menstruelle et à la santé reproductive, échanges avec le personnel soignant, kits hygiéniques"),
   ("Novembre","Amamou","Sensibilisation d'une centaine de jeunes filles avec des sages-femmes et l'AFEC, à la quasi-paroisse Sainte-Françoise d'Assise"),
   ("20 novembre","Caserne des sapeurs-pompiers de Bouaké","Journée internationale des droits de l'enfant : visite éducative avec les enfants de La Maison de Bambi et de l'Orphelinat Le Bon Berger, avec Give Smiles et l'UNICEF"),
   ("4 décembre","Koumassi Campement (Abidjan)","Première édition de Happy Christmas : une centaine de jouets offerts aux enfants du quartier")]),
 ("2022","D'Abidjan au centre et à l'ouest du pays","60 jeunes filles à Adjahui en avril, 158 à Timbe en juin, plus de 60 à Gbetitapea en juillet, plus de 500 à Kagbolodougou en octobre, avec distribution de kits. Lire les récits d'<a href=\"actualite-adjahui-port-bouet-2022.html\">Adjahui</a>, de <a href=\"actualite-timbe-katiola-2022.html\">Timbe</a>, de <a href=\"actualite-gbetitapea-daloa-2022.html\">Gbetitapea</a>, de <a href=\"actualite-kagbolodougou-2022.html\">Kagbolodougou</a> et du <a href=\"actualite-team-building-2022.html\">team building</a>.",[
   ("26 février","Yopougon Km 17 (Abidjan)","Team building « Building Strong Organizations » avec Give Smiles et Bénévoles en Action – Africa"),
   ("Avril","Adjahui (Port-Bouët, Abidjan)","Sensibilisation de 60 jeunes filles à l'hygiène menstruelle et aux risques des grossesses précoces, à la paroisse Notre-Dame de la Compassion"),
   ("Juin","Timbe (Katiola)","Sensibilisation à l'hygiène menstruelle et aux risques des grossesses précoces"),
   ("11 juin","Abidjan","Troisième anniversaire de l'ONG : échange sur le bien-être psychologique des femmes, remise de certificats aux membres"),
   ("Juillet","Gbetitapea (Daloa)","Sensibilisation de plus de 60 jeunes filles au cycle menstruel, à la fécondité et à la contraception, avec le planning familial du village"),
   ("15 octobre","Kagbolodougou","Sensibilisation de plus de 500 jeunes filles à l'hygiène menstruelle, vaccination contre le cancer du col de l'utérus (Octobre Rose), kits pour toutes")]),
 ("2023","Dignité menstruelle à Grand-Lahou","Une journée sur la précarité menstruelle, les idées reçues et la stigmatisation. <a href=\"actualite-grand-lahou-2023.html\">Lire le récit de Grand-Lahou</a>",[
   ("17 juin","Grand-Lahou","Sensibilisation à la dignité menstruelle et à la lutte contre la stigmatisation, ateliers en cercle et distribution de sacs d'hygiène")]),
 ("2024","Campagnes et distributions","À Abié, près de 200 jeunes filles sensibilisées, avec kits d'hygiène et fournitures scolaires. Lire les récits d'<a href=\"actualite-abie-2024.html\">Abié</a>, d'<a href=\"actualite-irho-lame-2024.html\">Irho Lamé</a> et de <a href=\"actualite-happy-christmas-2024.html\">Happy Christmas 2024</a>.",[
   ("31 août","Abié","Sensibilisation à l'hygiène menstruelle de près de 200 jeunes filles, distribution de kits d'hygiène et de fournitures scolaires"),
   ("19 octobre","Irho Lamé","Sensibilisation à l'hygiène menstruelle, à la santé féminine et à la prévention du cancer, avec l'Association des anciens élèves d'Irho Lamé"),
   ("","Loviguié","Campagne de sensibilisation et distribution de kits"),
   ("21 décembre","Fondation Sara, Bonoua","Deuxième édition de Happy Christmas : animations, repas partagé et cadeaux pour les enfants")]),
 ("2025","Lecture et solidarité","Le lancement du Club de lecture Lebôloucha à Bouaké et l'Opération Sourire Rouge à Gonzague Terre Rouge. <a href=\"actualite-empowertalk-2025.html\">EmpowerTalk</a> · <a href=\"actualite-club-lecture-leboloucha-bouake-2025.html\">Le club de lecture</a> · <a href=\"actualite-operation-sourire-rouge-2025.html\">L'Opération Sourire Rouge</a>",[
   ("13 novembre","Live TikTok","Lancement d'EmpowerTalk : « Apprendre sans écran : le pouvoir des histoires et comptines africaines », avec Astou Diop"),
   ("Novembre","Restaurant TropicAkan, Bouaké","Première rencontre du Club de lecture Lebôloucha, avec la Librairie AZA"),
   ("Décembre","Gonzague Terre Rouge, Abidjan","Opération Sourire Rouge : 102 kits d'hygiène distribués aux filles et aux femmes")]),
 ("2026","Innovation éducative","Développement d'Atelier Nyalê, de Quiz Dignité et d'initiatives éducatives innovantes. <a href=\"actualite-ateliers-nyale-bouake-2026.html\">Le récit de Bouaké</a> · <a href=\"actualite-conference-feminicides-2026.html\">La conférence sur les féminicides</a> · <a href=\"actualite-consultation-dignite-menstruelle-kouassi-kouassikro-2026.html\">La consultation de Kouassi-Kouassikro</a> · <a href=\"actualite-consultation-dignite-menstruelle-saint-viateur-bouake-2026.html\">La consultation de Saint-Viateur</a>",[
   ("Janvier","Collège Saint Viateur, Bouaké","Première session des Ateliers Nyalê : corps, menstruations, estime de soi et lettre à son corps"),
   ("Février","Établissements scolaires","Lancement officiel de l'Atelier Nyalê"),
   ("25 novembre","Abidjan","Conférence de presse sur les féminicides avec la Ligue Ivoirienne des Droits des Femmes et COMFÉMINISTES CI"),
   ("Décembre","Collège Bonne Semence, Kouassi-Kouassikro","Consultation du plaidoyer national pour la dignité menstruelle avec 24 élèves, soutenue par ARROW et Akina Mama wa Afrika"),
   ("9 décembre","Collège Saint-Viateur, Bouaké","Deuxième consultation du plaidoyer, en milieu urbain, avec 28 jeunes filles (52 au total), soutenue par ARROW et Akina Mama wa Afrika"),
   ("Décembre","Collège de Kouassi-Kouassikro","Impact Arcade : activité éducative interactive avec 24 adolescentes")]),
]
terr = f'''<section class="ph"><div class="container">{crumbs([("actions-terrain.html","Nos actions terrain")])}
 <div class="ph-grid"><div><span class="eyebrow">Nos actions terrain</span><h1>Depuis 2019, des actions au plus près des réalités du terrain.</h1><p class="lead">Interventions éducatives, distributions de ressources, campagnes de sensibilisation et initiatives communautaires : notre parcours s'est construit village après village.</p>
  <div class="ph-actions"><a class="btn" href="#chronologie">La chronologie</a><a class="btn secondary" href="#approche">Notre approche</a></div></div>
 <div class="ph-img"><img src="{IMG['field']}" alt="L'équipe de Happy Mum's et les jeunes filles de Timbe réunies derrière la banderole de la journée de sensibilisation" style="object-position:45% 50%"></div></div>
</div></section>
<section class="section" id="chronologie"><div class="container">
 <div class="section-head reveal"><div><span class="eyebrow">Missions 2019–2026</span><h2>Notre chronologie.</h2></div><p>Les missions documentées, année après année : quand, où, et ce que nous y avons fait.</p></div>
 <div class="chrono">{"".join(f'<div class="chrono-row reveal"><div class="yr">{y}</div><div><h3>{t}</h3><p>{d}</p><ul class="missions">{"".join(f'<li><span class="m-when">{m or y}</span><span class="m-where">{w}</span><span class="m-what">{x}</span></li>' for m,w,x in ms)}</ul></div></div>' for y,t,d,ms in chrono)}</div>
</div></section>
<section class="section programs" id="approche"><div class="container">
 <div class="section-head reveal"><div><span class="eyebrow">Notre approche</span><h2>Aller à la rencontre. Écouter les réalités. Agir.</h2></div><p>Chaque mission part des besoins exprimés par les communautés.</p></div>
 <div class="card-grid three">
  <div class="c-card reveal"><div class="symbol">01</div><h3>Écouter</h3><p>Échanger avec les adolescentes, les mères et les relais communautaires pour comprendre les réalités locales.</p></div>
  <div class="c-card reveal"><div class="symbol">02</div><h3>Informer</h3><p>Partager des informations fiables sur le corps, les règles, la santé reproductive et les droits.</p></div>
  <div class="c-card reveal"><div class="symbol">03</div><h3>Agir</h3><p>Distribuer des kits, installer des Boxes de Dignité et construire des réponses adaptées.</p></div>
 </div>
 <div class="section-cta"><a class="btn" href="impact.html#impact-arcade">Les résultats d'Impact Arcade <span class="arrow">↗</span></a><a class="btn secondary" href="contact.html?sujet=Intervention%20%2F%20sensibilisation">Nous inviter dans votre localité</a></div>
</div></section>'''
page("actions-terrain.html","Nos actions terrain · ONG Happy Mum's","Chronologie des missions de terrain de l'ONG Happy Mum's depuis 2019 en Côte d'Ivoire.", terr)

# ------------------------------------------------------------------ INNOVATIONS
inno = f'''<section class="ph"><div class="container">{crumbs([("innovations.html","Nos innovations")])}
 <div class="ph-grid"><div><span class="eyebrow">Nos innovations</span><h1>De nouvelles réponses aux enjeux de dignité et d'accès à l'information.</h1><p class="lead">Ces initiatives prolongent nos interventions de terrain et ouvrent de nouvelles possibilités d'accès à l'éducation.</p></div>
 <aside class="ph-aside"><h2>Sur cette page</h2><ol><li><a href="#box"><span>01</span>Box de Dignité</a></li><li><a href="#quiz"><span>02</span>Quiz Dignité</a></li><li><a href="#cycle"><span>03</span>Cycle+</a></li><li><a href="#on-explique"><span>04</span>ON EXPLIQUE</a></li></ol></aside></div>
</div></section>
<section class="section boxes" id="box"><div class="container boxes-grid">
 <div class="boxes-copy reveal"><span class="eyebrow">01 · Notre innovation phare</span><h2>La Box de Dignité : une urgence ne devrait jamais devenir un obstacle.</h2><p>Une menstruation peut survenir à tout moment. La Box de Dignité permet aux femmes et aux jeunes filles d'accéder gratuitement à des serviettes hygiéniques dans les toilettes des établissements et espaces partenaires.</p><p>Le dispositif comprend une boîte de distribution, une signalétique visible, un stock initial de serviettes et un suivi du réapprovisionnement avec les partenaires.</p><div class="box-cta"><a class="btn" href="contact.html?sujet=Accueillir%20une%20Box%20de%20Dignit%C3%A9">Accueillir une Box <span class="arrow">↗</span></a><a class="btn secondary" href="nous-soutenir.html#box">Sponsoriser une Box</a></div></div>
 <div>
 <figure class="box-photo reveal"><img src="assets/img/box-de-dignite.jpg" alt="Une Box de Dignité installée au mur, sous l'affiche « Serviettes hygiéniques gratuites ici, servez-vous et pensez aux autres »" width="1200" height="1600" loading="lazy"><figcaption>Une Box de Dignité installée : un distributeur, une affiche, des serviettes en libre accès.</figcaption></figure>
 <div class="box-visual reveal"><span class="box-label">Un geste concret · Un accès essentiel</span><h3>Un établissement solidaire avec les femmes.</h3><div class="price">10 000 FCFA</div><small>Coût indicatif pour l'installation d'une Box de Dignité.</small>
  <div class="box-features"><div class="box-feature">Boîte de distribution</div><div class="box-feature">Signalétique dédiée</div><div class="box-feature">Badge établissement solidaire</div><div class="box-feature">Stock initial de serviettes</div></div>
  <div class="box-progress"><div class="progress-label"><span>Objectif 2027 : 200 Box de Dignité</span><b>55 / 200</b></div><div class="progress"><span></span></div></div></div>
 </div>
</div></section>
<section class="section"><div class="container">
 <div class="feature-row" id="quiz" style="border-top:0;padding-top:0"><figure class="feature-media app-card quiz reveal"><div class="phone"><img src="assets/img/capture-quiz-dignite.jpg" alt="Écran d'accueil de Quiz Dignité : explorer les quiz, défi du jour, jeux éducatifs, escape game, droits des femmes, matrimoine" width="640" height="1203" loading="lazy"></div><figcaption class="app-url">quizdignite.org</figcaption></figure><div class="reveal"><span class="eyebrow">02 · Apprendre en jouant</span><h2>Quiz Dignité</h2><p>Une plateforme éducative interactive, en français et en anglais, pour aborder la santé menstruelle, le corps, les droits, les idées reçues et le matrimoine africain à travers des quiz, des jeux et des défis pédagogiques.</p><div class="section-cta"><a class="btn" href="https://quizdignite.org" target="_blank" rel="noopener noreferrer">Ouvrir Quiz Dignité <span class="arrow">↗</span></a></div></div></div>
 <div class="feature-row" id="cycle"><figure class="feature-media app-card cycle reveal"><div class="phone"><img src="assets/img/capture-cycle-plus.jpg" alt="Écran d'accueil de Cycle+ : suivi du cycle, bouton « J'ai eu mes premières règles », aide et journal du jour" width="640" height="1203" loading="lazy"></div><figcaption class="app-url">cycleplus.netlify.app</figcaption></figure><div class="reveal"><span class="eyebrow">03 · Comprendre son cycle</span><h2>Cycle+</h2><p>Un assistant numérique consacré à l'information et à l'éducation menstruelles, pour mieux comprendre son corps et suivre son cycle.</p><div class="section-cta"><a class="btn" href="https://cycleplus.netlify.app" target="_blank" rel="noopener noreferrer">Ouvrir Cycle+ <span class="arrow">↗</span></a></div></div></div>
 <div class="feature-row" id="on-explique"><div class="feature-media reveal"><img src="assets/img/ep01-anatomie.jpg" alt="Illustration extraite d'un épisode ON EXPLIQUE" loading="lazy"></div><div class="reveal"><span class="eyebrow">04 · Notre espace audiovisuel</span><h2>ON EXPLIQUE</h2><p>Notre espace audiovisuel de sensibilisation, consacré à la vulgarisation des connaissances, à la déconstruction des préjugés et à la promotion des droits.</p><div class="section-cta"><a class="btn" href="on-explique.html">Regarder les épisodes <span class="arrow">↗</span></a></div></div></div>
</div></section>'''
page("innovations.html","Nos innovations : Box de Dignité, Quiz Dignité, Cycle+ · ONG Happy Mum's","Box de Dignité, Quiz Dignité, Cycle+ et ON EXPLIQUE : les innovations de l'ONG Happy Mum's.", inno, og_image="assets/img/og-box-de-dignite.jpg")

# ------------------------------------------------------------------ ON EXPLIQUE
oe = f'''<section class="oe-hero"><div class="container">
 <nav class="crumbs" aria-label="Fil d'Ariane" style="color:#bfa9b5"><a href="index.html">Accueil</a><span aria-hidden="true">/</span><span aria-current="page" style="color:#fff">ON EXPLIQUE</span></nav>
 <div class="oe-hero-grid">
  <div><span class="eyebrow">L'espace audiovisuel de Happy Mum's</span>
   <h1 class="oe-title">ON EXPLIQUE<span>.</span></h1>
   <p class="oe-sign">« Parce que comprendre change tout. »</p>
   <p class="lead">Des vidéos éducatives, des explications accessibles et des contenus de sensibilisation pour mieux comprendre son corps, connaître ses droits et questionner les idées reçues.</p>
   <div class="oe-hero-actions"><a class="btn light" href="#bibliotheque">Voir les épisodes <span class="arrow">↓</span></a><a class="btn ghost" href="#collections">Parcourir les collections</a></div>
   <div class="oe-facts" id="oe-facts"></div></div>
  <a class="oe-feature" data-oe-feature href="on-explique-episode-03.html"><img src="assets/img/ep03-miniature.jpg" alt="" width="1280" height="720"><span class="oe-play" aria-hidden="true"></span><span class="oe-feature-cap"><span><small data-oe-meta>À regarder</small><strong data-oe-title>Le vagin s'élargit-il avec trop de partenaires ?</strong></span><span class="arrow" aria-hidden="true">↗</span></span></a>
 </div>
</div></section>
<section class="section oe-collections" id="collections"><div class="container">
 <div class="section-head"><div><span class="eyebrow">ON EXPLIQUE · Collections</span><h2>Six thèmes pour comprendre.</h2></div><p>Chaque vidéo appartient à une ou plusieurs collections. Celles qui n'ont pas encore d'épisode se rempliront au fil des publications.</p></div>
 <div class="col-grid" id="col-grid"></div>
</div></section>
<section class="section oe-library" id="bibliotheque"><div class="container">
 <div class="section-head"><div><span class="eyebrow">ON EXPLIQUE · Bibliothèque</span><h2>Tous les épisodes.</h2></div><p>Cherchez un sujet ou filtrez par thème. Chaque épisode a sa propre page, avec la transcription et des explications détaillées.</p></div>
 <div class="lib-tools">
  <div class="lib-search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><label for="lib-q" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Rechercher une vidéo</label><input id="lib-q" type="search" placeholder="Rechercher : seins, vagin, mythe…" autocomplete="off"></div>
  <div class="chips" id="chips" role="group" aria-label="Filtrer par collection"></div>
 </div>
 <p class="lib-count" id="lib-count" aria-live="polite"></p>
 <div class="ep-grid" id="ep-grid"><ul class="ep-fallback">
  <li><a href="on-explique-episode-01.html">Épisode 01 · Les seins tombent-ils à cause des rapports sexuels ?</a></li>
  <li><a href="on-explique-episode-02.html">Épisode 02 · Une femme avec des poils manque-t-elle de féminité ?</a></li>
  <li><a href="on-explique-episode-03.html">Épisode 03 · Le vagin s'élargit-il avec trop de partenaires ?</a></li>
  <li><a href="on-explique-episode-04.html">Épisode 04 · Une maman qui a grossi ne prend-elle pas soin d'elle ?</a></li>
  <li><a href="on-explique-episode-05.html">Épisode 05 · Après 40 ans, les femmes ne ressentent-elles plus rien ?</a></li>
  <li><a href="on-explique-episode-06.html">Épisode 06 · L'excision fait-elle d'une fille une vraie femme ?</a></li>
 </ul></div>
</div></section>'''
page("on-explique.html","ON EXPLIQUE — Vidéos éducatives · ONG Happy Mum's","ON EXPLIQUE, l'espace audiovisuel de Happy Mum's : des vidéos éducatives pour comprendre son corps, connaître ses droits et questionner les idées reçues.", oe, scripts=["on-explique.js"], cta=False, ld_type="CollectionPage", og_image="assets/img/ep05-miniature.jpg")

EPS = [("01","Les seins tombent-ils à cause des rapports sexuels ?","Une vidéo animée qui déconstruit l'idée reçue selon laquelle les rapports sexuels feraient tomber les seins, avec transcription et explications.","episode-01-seins.mp4","PT1M28S"),
       ("02","Une femme avec des poils manque-t-elle de féminité ?","Une vidéo animée qui déconstruit l'idée reçue selon laquelle les poils rendraient une femme moins féminine : d'où viennent les poils, ce qui joue sur leur quantité, et quand consulter.","episode-02-poils.mp4","PT1M34S"),
       ("03","Le vagin s'élargit-il avec trop de partenaires ?","Une vidéo animée qui déconstruit l'idée reçue selon laquelle le vagin s'élargirait avec le nombre de rapports ou de partenaires, avec transcription et explications.","episode-03-vagin.mp4","PT1M31S"),
       ("04","Une maman qui a grossi ne prend-elle pas soin d'elle ?","Une vidéo animée sur le corps après l'accouchement : pourquoi prendre du poids n'est pas de la négligence, ce qui joue vraiment, et pourquoi les mamans ont besoin de soutien.","episode-04-corps-apres-accouchement.mp4","PT1M47S"),
       ("05","Après 40 ans, les femmes ne ressentent-elles plus rien ?","Une vidéo animée sur le désir après 40 ans : ce que la ménopause change vraiment, la sécheresse vaginale qui se soigne, et ce qui influence le désir à tout âge.","episode-05-desir-apres-40-ans.mp4","PT1M32S"),
       ("06","L'excision fait-elle d'une fille une vraie femme ?","Une vidéo animée qui déconstruit l'idée reçue selon laquelle l'excision ferait d'une fille une femme : ce qu'est l'excision, ses conséquences, ce que dit la loi ivoirienne et où trouver de l'aide.","episode-06-excision.mp4","PT1M48S")]

EP_SOURCES = {
 "01": [("Breast Ptosis (StatPearls)","Bibliothèque nationale de médecine des États-Unis (NIH)","https://pubmed.ncbi.nlm.nih.gov/33620861/","Causes de l'affaissement des seins : âge, volume des seins, perte de poids, grossesse, changements hormonaux."),
        ("Breast Lift (Mastopexy)","Cleveland Clinic","https://my.clevelandclinic.org/health/treatments/23298-breast-lift","Les seins perdent de leur élasticité avec la gravité, l'âge, la grossesse et les variations de poids."),
        ("Sagging Breasts After Pregnancy","UPMC, centre hospitalier universitaire de Pittsburgh","https://www.upmc.com/healthbeat/pregnancy-childbirth/sagging-breasts-after-pregnancy","Facteurs reconnus : génétique, grossesses, tabac, fortes variations de poids.")],
 "02": [("Syndrome des ovaires polykystiques (aide-mémoire)","Organisation mondiale de la Santé (OMS)","https://www.who.int/fr/news-room/fact-sheets/detail/polycystic-ovary-syndrome","Une pilosité excessive sur le visage ou le corps fait partie des signes du SOPK ; des traitements existent et se choisissent avec la patiente."),
        ("Excessive or unwanted hair in women","MedlinePlus, Bibliothèque nationale de médecine des États-Unis (NIH)","https://medlineplus.gov/ency/article/007622.htm","Les femmes produisent normalement un peu d'androgènes ; le SOPK est une cause fréquente d'excès de poils, qui se retrouve souvent dans la famille."),
        ("Hirsutism – excessive hair in women","Better Health Channel, gouvernement de l'État de Victoria (Australie)","https://www.betterhealth.vic.gov.au/site-5/health/conditionsandtreatments/hirsutism-excessive-hair-women","Ce qu'on juge « trop » de poils dépend beaucoup de la culture ; la génétique joue un rôle important.")],
 "03": [("Is it normal for your vagina to be loose after having sex a few times?","Center for Young Women's Health, Boston Children's Hospital","https://youngwomenshealth.org/askus/is-it-normal-for-vagina-to-look-different-after-sex/","Le « vagin qui se relâche » à cause des rapports est un mythe : le vagin s'étire puis reprend sa forme."),
        ("Vaginal Laxity","Cleveland Clinic","https://my.clevelandclinic.org/health/diseases/vaginal-laxity","Le relâchement vaginal est surtout lié à l'accouchement, au vieillissement et à la ménopause."),
        ("Kegel Exercises","NIDDK, Instituts nationaux de la santé des États-Unis (NIH)","https://www.niddk.nih.gov/health-information/urologic-diseases/kegel-exercises","Grossesse, accouchement et âge peuvent affaiblir le plancher pelvien ; des exercices simples le renforcent."),
        ("La rééducation du périnée après l'accouchement","Hôpitaux universitaires de Genève (HUG)","https://www.hug.ch/obstetrique/reeducation-du-perinee-apres-accouchement","Exercices pour renforcer les muscles du périnée après la naissance.")],
 "04": [("Losing weight after pregnancy","MedlinePlus, Bibliothèque nationale de médecine des États-Unis (NIH)","https://medlineplus.gov/ency/patientinstructions/000586.htm","Retrouver son poids d'avant la grossesse prend en général 6 à 12 mois."),
        ("Le baby blues et la dépression post-partum","Santé.fr, service public d'information en santé (France)","https://www.sante.fr/le-baby-blues-et-la-depression-post-partum","La dépression post-partum est une maladie qui se soigne ; en parler à un professionnel si les symptômes durent plus de deux semaines."),
        ("Dépression post-partum : un accompagnement possible","Santé.fr, service public d'information en santé (France)","https://www.sante.fr/node/8776845","15 à 20 % des femmes qui ont accouché sont concernées ; fatigue, troubles du sommeil et tristesse font partie des signes.")],
 "06": [("Mutilations génitales féminines (aide-mémoire)","Organisation mondiale de la Santé (OMS)","https://www.who.int/fr/news-room/fact-sheets/detail/female-genital-mutilation","Les MGF n'ont aucun bénéfice pour la santé ; douleurs, saignements, infections, problèmes urinaires, menstruels, sexuels, complications à l'accouchement et troubles psychologiques."),
        ("Constitution de la République de Côte d'Ivoire (2016), article 5","République de Côte d'Ivoire, via WIPO Lex","https://www.wipo.int/wipolex/fr/legislation/details/22491","L'article 5 interdit les mutilations génitales féminines."),
        ("Côte d'Ivoire : la loi et les MGF","Orchid Project / 28 Too Many","https://www.orchidproject.org/wp-content/uploads/2019/02/cote_divoire_law_report_v1_august_2018.pdf","La loi n° 98-757 du 23 décembre 1998 interdit et punit les mutilations génitales féminines."),
        ("Engagement national contre les violences basées sur le genre (kit média)","Ministère de la Femme, de la Famille et de l'Enfant","https://famille.gouv.ci/vbg_app/public/storage/vbg/V1_Kit_Media_Engagement_National_VBG.pdf","Le 1308 est une ligne d'urgence nationale gratuite, ouverte 24 h sur 24 et 7 jours sur 7.")],
 "05": [("Ménopause (aide-mémoire)","Organisation mondiale de la Santé (OMS)","https://www.who.int/fr/news-room/fact-sheets/detail/menopause","Sécheresse vaginale et douleurs pendant les rapports font partie des symptômes ; des traitements hormonaux et non hormonaux peuvent les soulager."),
        ("Tout savoir sur la ménopause","Santé publique France, via Santé.fr","https://www.sante.fr/tout-savoir-sur-la-menopause","La ménopause correspond à l'arrêt de la production d'œstrogènes et de progestérone par les ovaires."),
        ("Menopause and sexuality","Office on Women's Health, ministère de la Santé des États-Unis","https://womenshealth.gov/article/menopause-and-sexuality","Lubrifiants, hydratants vaginaux et traitements locaux soulagent la sécheresse ; parler à un soignant en cas de baisse du désir."),
        ("Menopause and sexual issues","Better Health Channel, gouvernement de l'État de Victoria (Australie)","https://www.betterhealth.vic.gov.au/health/healthyliving/menopause-and-sexual-issues","Fatigue, relation de couple, médicaments et pressions du quotidien influencent aussi le désir.")],
}
def ep_sources(num):
    items="".join(f'<li><a href="{u}" target="_blank" rel="noopener noreferrer">{t}</a><span class="src-org">{o}</span><span class="src-note">{n}</span></li>' for t,o,u,n in EP_SOURCES[num])
    return f'''<section class="section ep-sources" id="sources"><div class="container">
 <div class="section-head"><div><span class="eyebrow">Pour aller plus loin</span><h2>Sources officielles</h2></div><p>Les informations de cet épisode s'appuient sur des organismes de santé publique et des hôpitaux universitaires. Cette vidéo informe : elle ne remplace pas une consultation avec un professionnel de santé.</p></div>
 <ol class="src-list">{items}</ol>
</div></section>'''
for num,title,desc,vid,dur in EPS:
    f = f"on-explique-episode-{num}.html"
    ld = f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"VideoObject","name":"{title} — ON EXPLIQUE, épisode {num}","description":"{desc}","thumbnailUrl":"{SITE}/assets/img/ep{num}-miniature.jpg","contentUrl":"{SITE}/assets/videos/{vid}","embedUrl":"{SITE}/on-explique-episode-{num}","publisher":{{"@id":"{SITE}/#organisation"}},"duration":"{dur}","inLanguage":"fr","uploadDate":"2026-12-08"}}</script>\n'
    body = f'''<section class="ph ep-hero" style="padding-bottom:20px"><div class="container">{crumbs([("on-explique.html","ON EXPLIQUE"),(f,f"Épisode {num}")])}
 <span class="eyebrow">ON EXPLIQUE · Mythe ou réalité ? · Épisode {num}</span><h1>{title}</h1>
 <a class="back" href="on-explique.html#bibliotheque">← Tous les épisodes</a>
</div></section>
<section class="oe-player"><div class="container" id="player-root"><div class="vwrap"><video controls playsinline preload="metadata" poster="assets/img/ep{num}-miniature.jpg"><source src="assets/videos/{vid}" type="video/mp4"><track kind="captions" srclang="fr" label="Français" src="assets/videos/{vid[:-4]}.vtt"></video></div><p style="margin-top:18px">{desc}</p></div></section>
{ep_sources(num)}'''
    page(f, f"{title} — ON EXPLIQUE, épisode {num} · Happy Mum's", desc, body, scripts=["on-explique.js"], body_attr=f' data-episode="ep-{num}"', cta=False, extra_head=ld, og_image=f"assets/img/ep{num}-miniature.jpg")

# ------------------------------------------------------------------ ACTUALITÉS
act = f'''<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités")])}
 <span class="eyebrow">Actualités et publications</span><h1>Sur le terrain et au-delà.</h1><p class="lead">Les temps forts, les initiatives, les prises de parole et les nouvelles de l'ONG Happy Mum's.</p>
</div></section>
{CONSULT_FEATURE}
<section class="section" style="padding-top:20px"><div class="container">
 <div class="news-filters" id="newsFilters" hidden>
  <div class="nf-row" role="group" aria-label="Filtrer par année"><span class="nf-label">Année</span><button type="button" class="nf-btn is-active" data-fy="" aria-pressed="true">Toutes</button>{"".join(f'<button type="button" class="nf-btn" data-fy="{y}" aria-pressed="false">{y}</button>' for y in sorted({m.group(1) for n in news if not any(u in n[4] for u in (CONSULT_URL,ART40)) for m in [re.search(r"(20\d\d)", n[1])] if m}, reverse=True))}</div>
  <div class="nf-row" role="group" aria-label="Filtrer par thème"><span class="nf-label">Thème</span><button type="button" class="nf-btn is-active" data-ft="" aria-pressed="true">Tous</button>{"".join(f'<button type="button" class="nf-btn" data-ft="{k}" aria-pressed="false">{v}</button>' for k,v in NEWS_THEMES)}</div>
  <p class="nf-count" id="nfCount" aria-live="polite"></p>
 </div>
 <div class="news-grid" id="newsGrid">{"".join(news_card(n) for n in news if not any(u in n[4] for u in (CONSULT_URL,ART40)))}</div>
 <p class="nf-empty" id="nfEmpty" hidden>Aucun récit pour ce choix. <button type="button" class="nf-reset" id="nfReset">Tout afficher</button></p>
</div></section>
<section class="section programs"><div class="container split">
 <div class="prose reveal"><span class="eyebrow">Suivre Happy Mum's</span><h2>Retrouvez nos actions au quotidien.</h2><p>Nous publions régulièrement nos missions, nos vidéos et nos contenus de sensibilisation sur les réseaux sociaux.</p><div class="section-cta"><a class="btn" href="https://www.tiktok.com/@onghappymums" target="_blank" rel="noopener noreferrer">TikTok · @onghappymums <span class="arrow">↗</span></a><a class="btn secondary" href="https://www.instagram.com/onghappymums/" target="_blank" rel="noopener noreferrer">Instagram · @onghappymums <span class="arrow">↗</span></a><a class="btn secondary" href="https://www.facebook.com/share/1JFg1kaCzz/" target="_blank" rel="noopener noreferrer">Facebook <span class="arrow">↗</span></a></div></div>
 <div class="prose reveal"><span class="eyebrow">Presse et médias</span><h2>Vous préparez un sujet ?</h2><p>Pour une interview, une intervention ou une demande d'information, écrivez-nous en précisant votre média et vos délais.</p><div class="section-cta"><a class="btn secondary" href="contact.html?sujet=Demande%20d%27information">Contacter l'équipe</a></div></div>
</div></section>'''
page("actualites.html","Actualités · ONG Happy Mum's","Actualités, publications et temps forts de l'ONG Happy Mum's.", act, ld_type="CollectionPage")

# ------------------------------------------------------------------ NOUS SOUTENIR
WAVE = "https://pay.wave.com/m/M_ci_07MsmtKLAMZG/c/ci/"
ways = [
 ("partenaire","01","Devenir partenaire","Partenariats techniques, financiers, institutionnels ou opérationnels : construisons ensemble des réponses durables.",("contact.html?sujet=Partenariat","Proposer un partenariat"),True),
 ("box","02","Soutenir une Box de Dignité","Pour 10 000 FCFA, offrez l'accès gratuit aux serviettes hygiéniques dans un établissement partenaire.",("contact.html?sujet=Accueillir%20une%20Box%20de%20Dignit%C3%A9","Soutenir une Box"),False),
 ("programme","03","Accompagner un programme éducatif","Atelier Nyalê, EmpowerTalk, Club Le Bô Loucha : aidez-nous à toucher davantage d'adolescentes et de jeunes femmes.",("contact.html?sujet=Soutenir%20nos%20actions","Accompagner un programme"),False),
 ("don","04","Contribuer à nos actions de terrain","Un don, même modeste, finance des kits, des sessions de sensibilisation et des déplacements vers les localités.",(WAVE,"Faire un don avec Wave"),False),
 ("benevolat","05","Mettre vos compétences à disposition","Santé, éducation, communication, logistique, numérique : vos compétences peuvent servir nos initiatives.",("contact.html?sujet=B%C3%A9n%C3%A9volat%20%2F%20comp%C3%A9tences","Proposer mes compétences"),False),
 ("etablissement","06","Accueillir une intervention","Établissement scolaire, entreprise, communauté : invitez Happy Mum's pour une séance de sensibilisation.",("contact.html?sujet=Intervention%20%2F%20sensibilisation","Nous inviter"),False),
]
partners = ["Les institutions publiques et collectivités territoriales","Les organisations de la société civile","Les fondations et organismes de financement","Les agences de coopération et organisations internationales","Les établissements scolaires et universitaires","Les entreprises engagées dans la responsabilité sociétale","Les professionnels de santé et acteurs communautaires"]
sout = f'''<section class="ph dark"><div class="container">{crumbs([("nous-soutenir.html","Nous soutenir")])}
 <span class="eyebrow">Nous soutenir</span><h1>Votre engagement peut contribuer à changer des réalités.</h1><p class="lead">Soutenir Happy Mum's, c'est contribuer à l'accès à l'information, à la dignité menstruelle, à l'éducation, aux droits et à l'autonomisation des femmes et des jeunes filles.</p>
 <div class="ph-actions"><a class="btn light" href="#partenaire">Devenir partenaire</a><a class="btn ghost" style="color:#fff;border-color:#ffffff55;background:transparent" href="#don">Soutenir nos actions</a><a class="btn ghost" style="color:#fff;border-color:#ffffff55;background:transparent" href="contact.html">Nous contacter</a></div>
</div></section>
<section class="section"><div class="container">
 <div class="section-head reveal"><div><span class="eyebrow">Comment agir</span><h2>Six façons de vous engager.</h2></div><p>Choisissez la forme d'engagement qui vous correspond. Chaque bouton ouvre le bon formulaire ou le bon moyen de paiement.</p></div>
 <div class="ways">{"".join(f'<article class="way reveal{" dark" if d else ""}" id="{i}"><span class="num">{n}</span><h3>{t}</h3><p>{p}</p><a class="btn{" light" if d else ""}" href="{b[0]}"{" target=_blank rel=noopener" if b[0].startswith("http") else ""}>{b[1]} <span class="arrow">↗</span></a></article>' for i,n,t,p,b,d in ways)}</div>
</div></section>
<section class="section programs" id="partenariats"><div class="container split">
 <div class="prose reveal"><span class="eyebrow">Nos engagements et nos partenariats</span><h2>Construire des réponses durables grâce à la coopération.</h2><p>Les défis auxquels font face les femmes et les jeunes filles demandent des réponses coordonnées. Nous sommes ouverts aux partenariats techniques, financiers, institutionnels et opérationnels.</p><div class="section-cta"><a class="btn" href="contact.html?sujet=Partenariat">Parlons de votre engagement <span class="arrow">↗</span></a></div></div>
 <ul class="partners reveal">{"".join(f"<li>{p}</li>" for p in partners)}</ul>
</div></section>'''
page("nous-soutenir.html","Nous soutenir — Partenariats, dons, bénévolat · ONG Happy Mum's","Devenir partenaire, soutenir une Box de Dignité, faire un don ou proposer ses compétences à l'ONG Happy Mum's.", sout, cta=False)

# ------------------------------------------------------------------ CONTACT
opts = ["Demande d'information","Partenariat","Accueillir une Box de Dignité","Soutenir nos actions","Intervention / sensibilisation","Bénévolat / compétences","Presse / médias","Données personnelles","Autre demande"]
cont = f'''<section class="ph"><div class="container">{crumbs([("contact.html","Contact")])}
 <span class="eyebrow">Entrons en contact</span><h1>Une idée, un partenariat, une envie d'agir ?</h1><p class="lead">Vous souhaitez soutenir nos actions, accueillir une Box de Dignité, organiser une intervention ou développer un partenariat ? Écrivez-nous.</p>
</div></section>
<section class="section contact" style="padding-top:10px"><div class="container contact-grid">
 <div class="contact-copy reveal">
  <div class="contact-links" style="margin-top:0">
   <a class="contact-link" href="https://wa.me/message/XBW374TYVRKBL1" target="_blank" rel="noopener noreferrer"><span class="contact-icon">✆</span><span><b>WhatsApp (compte professionnel)</b>Démarrer une discussion avec l'ONG</span></a>
   <a class="contact-link" href="tel:+2250713512698"><span class="contact-icon">☎</span><span><b>Téléphone</b>+225 07 13 51 26 98</span></a>   <div class="contact-link"><span class="contact-icon">⌖</span><span><b>Localisation</b>Abidjan, Côte d'Ivoire</span></div>
   <a class="contact-link" href="https://www.tiktok.com/@onghappymums" target="_blank" rel="noopener noreferrer"><span class="contact-icon">♪</span><span><b>TikTok</b>@onghappymums</span></a>
   <a class="contact-link" href="https://www.instagram.com/onghappymums/" target="_blank" rel="noopener noreferrer"><span class="contact-icon">◎</span><span><b>Instagram</b>@onghappymums</span></a>
   <a class="contact-link" href="https://www.facebook.com/share/1JFg1kaCzz/" target="_blank" rel="noopener noreferrer"><span class="contact-icon">f</span><span><b>Facebook</b>ONG Happy Mum's</span></a>
  </div>
  <div class="wa-card"><img src="assets/img/whatsapp-qr-happy-mums.png" alt="QR code WhatsApp de l'ONG Happy Mum's" width="180" height="178" loading="lazy"><div><b>Écrivez-nous sur WhatsApp</b><p>Scannez ce code avec votre téléphone, ou touchez le bouton depuis votre mobile.</p><a class="btn" href="https://wa.me/message/XBW374TYVRKBL1" target="_blank" rel="noopener noreferrer">Ouvrir WhatsApp <span class="arrow">↗</span></a></div></div>
  <div class="quote" style="margin-top:24px">Nous répondons à chaque message. Pour une demande urgente, privilégiez WhatsApp.<small>L'équipe Happy Mum's</small></div>
 </div>
 <form class="form reveal" id="contactForm" name="contact" method="POST" action="/merci" data-netlify="true" netlify-honeypot="bot-field">
  <input type="hidden" name="form-name" value="contact">
  <p class="hp" aria-hidden="true"><label>Ne pas remplir : <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
  <h2 style="font-size:24px;color:var(--plum);margin-bottom:8px">Écrivez-nous</h2><p>Présentez votre demande. Les champs marqués d'un astérisque sont obligatoires.</p>
  <div class="form-grid">
   <div class="field-input"><label for="name">NOM COMPLET *</label><input id="name" name="nom" maxlength="120" autocomplete="name" required placeholder="Votre nom"></div>
   <div class="field-input"><label for="phone">TÉLÉPHONE</label><input id="phone" name="telephone" maxlength="30" autocomplete="tel" placeholder="+225 ..."></div>
   <div class="field-input full"><label for="email">ADRESSE E-MAIL *</label><input id="email" name="email" type="email" maxlength="160" autocomplete="email" required placeholder="vous@exemple.com"></div>
   <div class="field-input full"><label for="subject">OBJET</label><select id="subject" name="objet">{"".join(f"<option>{o}</option>" for o in opts)}</select></div>
   <div class="field-input full"><label for="message">VOTRE MESSAGE *</label><textarea id="message" name="message" required maxlength="4000" placeholder="Décrivez votre demande ou votre projet. Merci de ne pas indiquer d'informations sur votre santé."></textarea></div>
   <label class="check"><input type="checkbox" name="consentement" value="oui" required> J'accepte que l'ONG Happy Mum's utilise ces informations pour répondre à ma demande.</label>
  </div>
  <button class="btn" type="submit">Envoyer mon message <span class="arrow">↗</span></button>
  <div class="form-status" id="formStatus" role="status" aria-live="polite"></div>
  <p class="privacy">Vos données servent uniquement à vous répondre. Elles sont transmises par notre hébergeur Netlify (États-Unis) et reçues sur la messagerie de l'ONG. Vous avez moins de 18 ans ? Demandez à un parent avant de nous écrire. Pour en savoir plus et exercer vos droits : <a href="politique-de-confidentialite.html">politique de confidentialité</a>.</p>
 </form>
</div></section>'''
page("contact.html","Contact · ONG Happy Mum's","Contacter l'ONG Happy Mum's à Abidjan : téléphone, WhatsApp, e-mail et formulaire.", cont, cta=False, ld_type="ContactPage")
# ------------------------------------------------------------------ PAGES LÉGALES
VERSION = "Version 1.0 du 9 décembre 2026"
def T(txt): return f'<mark class="todo">À compléter : {txt}</mark>'
REP = "Sita Audrey Flore Mamadou-Vehi"
NOTE = ''
CONTACT = '<a href="contact.html?sujet=Donn%C3%A9es%20personnelles">formulaire de contact</a> (objet « Données personnelles »)'
def legal_page(file, h1, lead, desc, body, toc):
    bodyhtml = f'''<section class="ph"><div class="container">{crumbs([(file, LEGAL_LABELS[file])])}
 <span class="eyebrow">Informations légales</span><h1>{h1}</h1><p class="lead">{lead}</p><p class="legal-meta">{VERSION}</p>
 <nav class="legal-toc" aria-label="Sommaire">{"".join(f'<a href="#{i}">{l}</a>' for i,l in toc)}</nav>
</div></section>
<section class="section" style="padding-top:30px"><div class="container"><article class="legal">{NOTE}{body}
<p class="legal-meta" style="margin-top:40px">{VERSION}. Pour toute question : <a href="contact.html">page Contact</a>.</p></article></div></section>'''
    page(file, f"{LEGAL_LABELS[file]} · ONG Happy Mum's", desc, bodyhtml, cta=False, nav=False)

ml = f'''
<h2 id="editeur">1. Éditeur du site</h2>
<p>Le site onghappymums.com est édité par :</p>
<ul>
<li><b>Dénomination :</b> ONG Happy Mum's</li>
<li><b>Forme juridique :</b> association régie par la loi n° 60-315 du 21 septembre 1960 relative aux associations</li>
<li><b>Déclaration :</b> récépissé de dépôt de dossier d'association n° 0886/PA/CAB, délivré le 6 mai 2019 par la Préfecture d'Abidjan (dossier enregistré sous le n° 0647/PA du 12 avril 2019)</li>
<li><b>Arrêté d'autorisation</b> (article 24 de la loi n° 60-315) : en attente de délivrance par le ministère de l'Intérieur et de la Sécurité</li>
<li><b>Siège :</b> Abidjan, Côte d'Ivoire. L'ONG ne dispose pas d'adresse postale.</li>
<li><b>Représentante légale :</b> {REP}, Présidente fondatrice</li>
<li><b>Coordonnées :</b> voir la <a href="contact.html">page Contact</a> (e-mail, téléphone et WhatsApp)</li>
</ul>
<h2 id="publication">2. Directrice de la publication</h2>
<p>{REP}, Présidente fondatrice de l'ONG Happy Mum's.</p>
<h2 id="hebergeur">3. Hébergeur</h2>
<p>Netlify, Inc., 101 2nd Street, Suite 575, San Francisco, CA 94105, États-Unis. Site : <a href="https://www.netlify.com" target="_blank" rel="noopener noreferrer">www.netlify.com</a>. Adresse relevée dans les conditions contractuelles publiées par Netlify..</p>
<h2 id="domaine">4. Nom de domaine</h2>
<p>Nom de domaine : onghappymums.com, enregistré auprès de LWS (Ligne Web Services, 10 rue Penthièvre, 75008 Paris, France).</p>
<h2 id="propriete">5. Propriété intellectuelle</h2>
<p>L'ensemble des contenus du site appartient à l'ONG Happy Mum's, sauf mention contraire : textes, logo, identité visuelle, vidéos ON EXPLIQUE, illustrations et photographies.</p>
<p><b>Tous droits réservés.</b> Aucune reproduction, représentation, modification, diffusion ou réutilisation, totale ou partielle, n'est autorisée sans l'accord écrit et préalable de l'ONG Happy Mum's. Cette règle s'applique quel que soit le support et quel que soit l'usage, y compris éducatif ou non commercial. Les demandes d'autorisation passent par la <a href="contact.html">page Contact</a>.</p>
<p>Partager le lien d'une page, par exemple sur WhatsApp ou les réseaux sociaux, reste libre.</p>
<h2 id="responsabilite">6. Responsabilité</h2>
<p>Les contenus du site, dont les vidéos ON EXPLIQUE, ont une vocation d'information et d'éducation. Ils ne remplacent pas une consultation auprès d'un médecin, d'une sage-femme ou d'un autre professionnel de santé.</p>
<p>L'ONG veille à l'exactitude des informations publiées, mais ne peut garantir qu'elles sont complètes ou à jour à tout moment. Elle ne peut être tenue responsable d'une interruption du site ou d'un problème technique indépendant de sa volonté.</p>
<h2 id="liens">7. Liens externes</h2>
<p>Le site contient des liens vers d'autres sites : Quiz Dignité, Cycle+, WhatsApp, Wave, TikTok, Instagram, Facebook. Ces services ont leurs propres conditions et politiques de confidentialité. L'ONG n'est pas responsable de leur contenu ni de leur fonctionnement.</p>
<h2 id="donnees">8. Données personnelles</h2>
<p>Le traitement des données personnelles est décrit dans la <a href="politique-de-confidentialite.html">politique de confidentialité</a>. Le site ne dépose des cookies de mesure d'audience qu'avec votre accord : voir la <a href="politique-de-cookies.html">politique de cookies</a>.</p>
<h2 id="droit">9. Droit applicable</h2>
<p>Le présent site et ses mentions légales sont soumis au droit ivoirien. Tout litige relève des juridictions compétentes de Côte d'Ivoire.</p>
'''
legal_page("mentions-legales.html","Mentions légales","Qui édite le site onghappymums.com, qui l'héberge, et à quelles conditions ses contenus peuvent être utilisés.","Mentions légales du site de l'ONG Happy Mum's : éditeur, directrice de publication, hébergeur, propriété intellectuelle et droit applicable.", ml,
 [("editeur","Éditeur"),("hebergeur","Hébergeur"),("propriete","Propriété intellectuelle"),("responsabilite","Responsabilité"),("droit","Droit applicable")])

pc = f'''
<p>L'ONG Happy Mum's applique la loi ivoirienne n° 2013-450 du 19 juin 2013 relative à la protection des données à caractère personnel. Cette page explique quelles données le site collecte, pourquoi, avec qui elles sont partagées et comment exercer vos droits.</p>
<h2 id="responsable">1. Responsable du traitement</h2>
<p>ONG Happy Mum's, Abidjan, Côte d'Ivoire, représentée par {REP}, Présidente fondatrice.</p>
<p><b>Pour toute question sur vos données :</b> utilisez le {CONTACT}, ou écrivez à l'adresse e-mail indiquée sur la <a href="contact.html">page Contact</a> en précisant « Données personnelles » dans l'objet.</p>
<h2 id="donnees">2. Données collectées et finalités</h2>
<div class="scroll"><table>
<thead><tr><th>Situation</th><th>Données</th><th>Finalité</th><th>Base</th><th>Durée de conservation</th></tr></thead>
<tbody>
<tr><td>Formulaire de contact</td><td>Nom, e-mail, téléphone (facultatif), objet, message, accord coché</td><td>Répondre à votre demande (information, partenariat, Box de Dignité, intervention, bénévolat, presse)</td><td>Votre demande et votre accord exprès</td><td>Le temps de traiter votre demande et d'assurer son suivi, puis suppression</td></tr>
<tr><td>Visite du site</td><td>Adresse IP, date et heure, page demandée, type de navigateur</td><td>Sécurité et bon fonctionnement du site</td><td>Nécessité technique</td><td>Selon la politique de l'hébergeur Netlify</td></tr>
<tr><td>Mesure d'audience, seulement si vous l'acceptez</td><td>Pages vues, durée de visite, provenance (réseau social, moteur de recherche…), pays et ville approximatifs, type d'appareil. Google Analytics n'enregistre pas votre adresse IP.</td><td>Savoir combien de personnes lisent le site et quels contenus les intéressent, pour mieux informer</td><td>Votre consentement, que vous pouvez retirer à tout moment</td><td>14 mois</td></tr>
</tbody></table></div>
<p>Le site ne propose pour l'instant ni inscription à une newsletter, ni formulaire de don, ni formulaire de bénévolat séparé. Les dons passent par le service Wave, sur son propre site. Cette politique sera mise à jour avant l'ouverture de tout nouveau formulaire.</p>
<p>La mesure d'audience ne se déclenche que si vous cliquez sur « Accepter » dans le bandeau. Si vous refusez, ou si vous ne répondez pas, aucun cookie n'est déposé. Vous pouvez changer d'avis à tout moment avec le lien « Gérer les cookies », en bas de chaque page.</p>
<h2 id="sensibles">3. Données de santé et données des mineures</h2>
<p>Le site ne demande aucune information sur votre santé, vos règles ou votre vie sexuelle. Merci de ne pas en indiquer dans vos messages. Si vous en avez besoin, parlez-en à un professionnel de santé.</p>
<p>Si vous avez moins de 18 ans, demandez l'accord d'un parent ou d'un adulte responsable avant de nous écrire. Vous pouvez demander à tout moment l'effacement des données que vous nous avez transmises lorsque vous étiez mineure.</p>
<p>L'ONG ne publie aucune photographie, vidéo ou témoignage permettant d'identifier une bénéficiaire sans son autorisation écrite. Pour une personne mineure, l'autorisation écrite de ses représentants légaux est exigée.</p>
<h2 id="destinataires">4. Destinataires et prestataires</h2>
<p>Vos données sont lues uniquement par les membres de l'ONG chargés de répondre à votre demande. Elles ne sont ni vendues, ni louées, ni cédées.</p>
<ul>
<li><b>Netlify, Inc.</b> (États-Unis) : hébergement du site et réception des messages du formulaire.</li>
<li><b>Google</b> (service Gmail) : messagerie sur laquelle l'ONG reçoit les notifications du formulaire et vos e-mails.</li>
<li><b>Google</b> (service Google Analytics), seulement si vous l'acceptez : mesure d'audience du site.</li>
</ul>
<h2 id="transferts">5. Transferts hors de Côte d'Ivoire</h2>
<p>Ces prestataires stockent ou traitent des données hors de Côte d'Ivoire, notamment aux États-Unis. La loi n° 2013-450 encadre ces transferts et les soumet à des formalités auprès de l'ARTCI, l'Autorité de protection des données à caractère personnel.</p>
<h2 id="securite">6. Sécurité</h2>
<p>Le site est servi en HTTPS. Le formulaire est protégé contre les envois automatiques par un champ piège et par le filtre anti-spam de Netlify. L'accès aux messages est réservé aux membres habilités de l'ONG.</p>
<h2 id="droits">7. Vos droits</h2>
<p>La loi n° 2013-450 vous donne les droits suivants sur vos données :</p>
<ul>
<li>être informé de leur utilisation ;</li>
<li>y accéder et en obtenir une copie ;</li>
<li>les faire rectifier ou mettre à jour ;</li>
<li>vous opposer à leur traitement pour un motif légitime ;</li>
<li>demander leur effacement, en particulier lorsqu'elles ne sont plus nécessaires ;</li>
<li>demander leur portabilité.</li>
</ul>
<p><b>Comment faire :</b> utilisez le {CONTACT}. Une pièce d'identité ne vous sera demandée qu'en cas de doute raisonnable sur votre identité. L'ONG s'engage à répondre dans un délai de un mois.</p>
<p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez saisir l'ARTCI (Autorité de Régulation des Télécommunications/TIC de Côte d'Ivoire), autorité de protection des données à caractère personnel.</p>
<h2 id="maj">8. Mise à jour</h2>
<p>Cette politique peut évoluer, notamment lors de l'ouverture d'un nouveau formulaire ou de l'ajout d'un outil. La version et la date en vigueur figurent en haut et en bas de cette page.</p>
'''
legal_page("politique-de-confidentialite.html","Politique de confidentialité","Quelles données le site collecte, pourquoi, avec qui elles sont partagées, et comment exercer vos droits.","Politique de confidentialité de l'ONG Happy Mum's : données collectées, finalités, transferts, durées de conservation et droits, selon la loi ivoirienne n° 2013-450.", pc,
 [("responsable","Responsable"),("donnees","Données collectées"),("sensibles","Santé et mineures"),("transferts","Transferts"),("droits","Vos droits")])

ck = f'''
<h2 id="constat">1. Ce que le site dépose, et quand</h2>
<p>Un cookie est un petit fichier enregistré sur votre appareil par un site. Le site de l'ONG Happy Mum's n'en dépose qu'un seul type : les cookies de mesure d'audience de Google Analytics, et uniquement si vous les acceptez.</p>
<p>À votre première visite, un bandeau vous propose d'accepter ou de refuser. Les deux boutons ont la même place. Tant que vous n'avez pas répondu, et si vous refusez, rien n'est déposé. Continuer à naviguer ne vaut pas acceptation.</p>
<p>Votre choix est gardé dans votre navigateur pendant 6 mois, puis le bandeau vous est proposé de nouveau. Vous pouvez changer d'avis à tout moment avec le lien « Gérer les cookies », en bas de chaque page. Si vous retirez votre accord, les cookies de mesure sont effacés.</p>
<h2 id="inventaire">2. Inventaire des services utilisés</h2>
<div class="scroll"><table>
<thead><tr><th>Service</th><th>Rôle</th><th>Cookie déposé</th><th>Données transmises</th></tr></thead>
<tbody>
<tr><td>Google Analytics</td><td>Mesure d'audience : nombre de visiteurs, pages lues, provenance</td><td>Seulement si vous acceptez : _ga et _ga_… (durée : 13 mois au plus)</td><td>Pages vues, durée de visite, provenance, pays et ville approximatifs, type d'appareil. L'adresse IP n'est pas enregistrée.</td></tr>
<tr><td>Votre choix sur les cookies</td><td>Se souvenir de votre réponse au bandeau</td><td>Aucun : le choix est gardé dans la mémoire locale de votre navigateur, sans être envoyé à personne</td><td>Aucune</td></tr>
<tr><td>Netlify</td><td>Hébergement, formulaire de contact</td><td>Aucun</td><td>Adresse IP et données techniques de connexion ; contenu du formulaire si vous l'envoyez</td></tr>
<tr><td>Polices DM Sans et Manrope</td><td>Typographie</td><td>Aucun</td><td>Aucune : les polices sont hébergées sur le site</td></tr>
<tr><td>Vidéos ON EXPLIQUE</td><td>Lecture des épisodes</td><td>Aucun</td><td>Aucune : les vidéos sont hébergées sur le site</td></tr>
<tr><td>WhatsApp, Wave, TikTok, Facebook, LinkedIn</td><td>Liens et boutons de partage</td><td>Aucun tant que vous ne cliquez pas</td><td>Aucune avant le clic ; ensuite, la politique du service concerné s'applique</td></tr>
</tbody></table></div>
<p>Relevé mis à jour le 14 décembre 2026, à l'ajout de la mesure d'audience.</p>
<h2 id="avenir">3. Changer d'avis</h2>
<p><button type="button" class="btn secondary" data-cookie-settings>Gérer mes cookies</button></p>
<p>Vous pouvez aussi effacer les cookies depuis les réglages de votre navigateur. Pour toute question, utilisez le {CONTACT}.</p>
'''
legal_page("politique-de-cookies.html","Politique de cookies","Le site ne dépose des cookies de mesure d'audience qu'avec votre accord. Voici le détail.","Politique de cookies du site de l'ONG Happy Mum's : mesure d'audience Google Analytics soumise à consentement, inventaire des services utilisés.", ck,
 [("constat","Quand et quoi"),("inventaire","Inventaire"),("avenir","Changer d'avis")])

cgu = f'''
<h2 id="objet">1. Objet</h2>
<p>Ces conditions fixent les règles d'utilisation du site onghappymums.com, édité par l'ONG Happy Mum's. En utilisant le site, vous les acceptez.</p>
<h2 id="acces">2. Accès au site</h2>
<p>Le site est accessible gratuitement, sans création de compte. L'ONG peut le modifier, le suspendre ou l'interrompre, notamment pour maintenance, sans préavis.</p>
<h2 id="contenus">3. Nature des contenus</h2>
<p>Les contenus du site, dont les vidéos ON EXPLIQUE, informent et sensibilisent. Ils ne remplacent pas un avis médical, juridique ou psychologique. En cas de doute sur votre santé, consultez un professionnel.</p>
<h2 id="usage">4. Utilisation du formulaire</h2>
<p>Le formulaire de contact doit servir à des demandes réelles. Il est interdit d'y envoyer des messages publicitaires non sollicités, des contenus illicites, injurieux, discriminatoires ou violents, ou d'utiliser l'identité d'une autre personne. L'ONG peut ignorer ou supprimer ces messages.</p>
<h2 id="propriete">5. Propriété intellectuelle</h2>
<p>Tous les contenus du site sont protégés. Toute réutilisation sans accord écrit de l'ONG est interdite, comme le précisent les <a href="mentions-legales.html#propriete">mentions légales</a>. Partager le lien d'une page reste libre.</p>
<h2 id="liens">6. Liens externes</h2>
<p>Les liens vers d'autres sites sont fournis pour votre information. L'ONG n'est pas responsable de leur contenu.</p>
<h2 id="responsabilite">7. Responsabilité</h2>
<p>L'ONG fait son possible pour publier des informations exactes. Elle ne peut être tenue responsable d'un dommage lié à l'utilisation du site, à son indisponibilité ou à un virus provenant d'un service tiers.</p>
<h2 id="donnees">8. Données personnelles</h2>
<p>Voir la <a href="politique-de-confidentialite.html">politique de confidentialité</a> et la <a href="politique-de-cookies.html">politique de cookies</a>.</p>
<h2 id="droit">9. Droit applicable et modification</h2>
<p>Ces conditions sont soumises au droit ivoirien. L'ONG peut les modifier ; la version en vigueur est celle publiée sur cette page, avec sa date.</p>
'''
legal_page("conditions-generales-utilisation.html","Conditions générales d'utilisation","Les règles d'utilisation du site onghappymums.com.","Conditions générales d'utilisation du site de l'ONG Happy Mum's : accès, nature des contenus, formulaire, propriété intellectuelle et droit applicable.", cgu,
 [("objet","Objet"),("contenus","Contenus"),("usage","Formulaire"),("propriete","Propriété intellectuelle"),("droit","Droit applicable")])


# ------------------------------------------------------------------ ARTICLE : TIMBE 2022
import json as _json
ART = "actualite-timbe-katiola-2022.html"
art_title = "Timbe (Katiola) : 158 jeunes filles sensibilisées à l'hygiène menstruelle et aux risques des grossesses précoces"
art_desc = "Le 4 juin 2022, l'ONG Happy Mum's a mené à Timbe, près de Katiola, une journée de sensibilisation sur l'hygiène menstruelle et les grossesses précoces auprès de 158 jeunes filles."
art_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":art_title,"description":art_desc,"datePublished":"2022-06-04","inLanguage":"fr","image":[SITE+"/assets/img/terrain-timbe-2022-groupe.jpg",SITE+"/assets/img/terrain-timbe-2022-kits.jpg",SITE+"/assets/img/terrain-timbe-2022-echange.jpg"],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Timbe, Katiola, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART)}, ensure_ascii=False) + '</script>\n'
art_body = f'''<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART,"Timbe, juin 2022")])}
 <span class="eyebrow">Actions terrain · Samedi 4 juin 2022</span><h1>Timbe (Katiola) : 158 jeunes filles sensibilisées à l'hygiène menstruelle</h1>
 <p class="lead">Une journée en milieu rural sur le cycle menstruel, l'hygiène et les risques des grossesses précoces, clôturée par une distribution de kits.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/terrain-timbe-2022-groupe.jpg" alt="L'équipe de Happy Mum's et les jeunes filles de Timbe réunies derrière la banderole « Je suis une jeune fille, j'ai droit à une hygiène menstruelle saine »" width="1600" height="1068" style="aspect-ratio:1600/1068"><figcaption>Timbe, 4 juin 2022. Sur la banderole : « Je suis une jeune fille, j'ai droit à une hygiène menstruelle saine. »</figcaption></figure>
 <article class="legal">
  <p>Le samedi 4 juin 2022, l'ONG Happy Mum's s'est rendue à Timbe, dans la région de Katiola, pour une nouvelle campagne de sensibilisation sur la gestion de l'hygiène menstruelle en milieu rural et sur les risques des grossesses précoces.</p>
  <p>Nous avons échangé avec <b>158 jeunes filles âgées de 9 à 28 ans</b>. Au programme : comprendre son cycle menstruel, prendre soin de son corps et connaître les dangers des grossesses précoces.</p>
  <h2>Ce que nous ont confié les professionnelles du terrain</h2>
  <p>Une sage-femme présente ce jour-là nous a raconté l'histoire d'une jeune fille de 14 ou 15 ans, transférée en urgence pour une césarienne peu de temps auparavant. La mère et le bébé ont survécu. Beaucoup d'autres jeunes filles n'ont pas cette chance. Ce récit rappelle à quel point l'éducation à la santé reproductive est vitale.</p>
  <p>La directrice d'une école primaire nous a aussi expliqué que de nombreuses élèves manquent l'école faute de protections hygiéniques adaptées. Ce constat renforce notre détermination : la précarité menstruelle ne doit plus empêcher les filles d'aller à l'école en Côte d'Ivoire.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/terrain-timbe-2022-echange.jpg" alt="Une animatrice de Happy Mum's échange avec un groupe de jeunes filles" loading="lazy" width="1600" height="1068" style="aspect-ratio:3/2"><figcaption>Un moment d'échange en petit groupe.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/terrain-timbe-2022-kits.jpg" alt="Des jeunes filles découvrent le contenu de leur kit d'hygiène" loading="lazy" width="1600" height="1068" style="aspect-ratio:3/2"><figcaption>La découverte des kits d'hygiène.</figcaption></figure>
  </div>
  <h2>Des kits d'hygiène pour chaque participante</h2>
  <p>La journée s'est terminée par la distribution de kits hygiéniques : serviettes hygiéniques, déodorants, brosses à dents, savons de bain et produits de soin.</p>
  <h2>Merci</h2>
  <p>Merci à Madame le Sous-préfet, qui a mobilisé les filles du village et le personnel de santé local pour rendre cette rencontre possible, et à Monsieur Alex pour son soutien. Merci à Adrns for the Child pour sa contribution, à Nano pour les serviettes hygiéniques, et à nos bénévoles pour leur engagement.</p>
  <h2>Notre conviction</h2>
  <p>La Côte d'Ivoire ne se limite pas à Abidjan. Notre défi est de parcourir le pays pour porter cette information vitale jusque dans les zones les plus reculées. Chaque fille a droit à une éducation complète et à des conditions sanitaires dignes.</p>
  <div class="section-cta"><a class="btn" href="actions-terrain.html">Voir toutes nos actions terrain <span class="arrow">↗</span></a><a class="btn secondary" href="nous-soutenir.html#don">Soutenir une prochaine mission</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>'''
page(ART, "Timbe (Katiola), juin 2022 : sensibilisation à l'hygiène menstruelle · ONG Happy Mum's", art_desc, art_body, nav=False, extra_head=art_ld, og_image="assets/img/terrain-timbe-2022-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Timbe, juin 2022",url_of(ART))])


# ------------------------------------------------------------------ ARTICLE : ABIÉ 2024
ART2 = "actualite-abie-2024.html"
a2_title = "Abié : près de 200 jeunes filles sensibilisées à l'hygiène menstruelle"
a2_desc = "Le 31 août 2024, l'ONG Happy Mum's a réuni près de 200 jeunes filles au village d'Abié pour une séance de sensibilisation à l'hygiène menstruelle, avec distribution de kits d'hygiène et de fournitures scolaires."
a2_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a2_title,"description":a2_desc,"datePublished":"2024-08-31","inLanguage":"fr","image":[SITE+"/assets/img/terrain-abie-2024-groupe.jpg",SITE+"/assets/img/terrain-abie-2024-kits.jpg",SITE+"/assets/img/terrain-abie-2024-femmes.jpg"],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Abié, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART2)}, ensure_ascii=False) + '</script>\n'
a2_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART2,"Abié, août 2024")])}
 <span class="eyebrow">Actions terrain · Samedi 31 août 2024</span><h1>Abié : près de 200 jeunes filles sensibilisées à l'hygiène menstruelle</h1>
 <p class="lead">Une journée pour informer, démystifier les règles et repartir avec un kit d'hygiène et des fournitures scolaires.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/terrain-abie-2024-groupe.jpg" alt="Des jeunes filles d'Abié avec leur kit Happy Mum's devant le bâtiment du Conseil régional de la Mé" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>Abié, 31 août 2024 : les participantes avec leur kit.</figcaption></figure>
 <article class="legal">
  <p>Le samedi 31 août 2024, Happy Mum's a organisé une grande séance de sensibilisation au village d'Abié. Près de <b>200 jeunes filles</b> se sont réunies autour d'un thème essentiel : l'hygiène menstruelle.</p>
  <p>L'objectif était simple : les informer, démystifier les règles et leur donner les moyens de vivre cette période en confiance et en sécurité. Chaque participante est repartie avec un kit d'hygiène et des fournitures scolaires, pour répondre aux besoins immédiats et soutenir sa scolarité.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/terrain-abie-2024-kits.jpg" alt="Des jeunes filles lèvent leurs sacs Happy Mum's aux côtés d'une membre de l'équipe" loading="lazy" width="1200" height="1600" style="aspect-ratio:3/4"></figure>
   <figure class="pl-fig"><img src="assets/img/terrain-abie-2024-femmes.jpg" alt="Des jeunes femmes et des mères d'Abié montrent leurs sacs Happy Mum's" loading="lazy" width="960" height="720" style="aspect-ratio:4/3;height:100%"><figcaption>Les jeunes femmes et les mères étaient aussi présentes.</figcaption></figure>
  </div>
  <h2>Une journée portée par la communauté</h2>
  <p>Cette journée a été possible grâce à la mobilisation des acteurs locaux. Les chefs communautaires nous ont accueillies chaleureusement et ont mobilisé les familles. Leur engagement montre combien l'implication de la communauté compte dans la lutte contre la précarité menstruelle.</p>
  <p>Les infirmiers du village ont, eux aussi, apporté un soutien précieux, avec leur expertise médicale et leur attention à la santé des jeunes filles.</p>
  <h2>Merci</h2>
  <p>Merci à nos bénévoles, qui ont travaillé sans relâche pour que chaque fille reparte avec des produits essentiels et des connaissances utiles au quotidien. Merci à toutes celles et ceux qui nous soutiennent : grâce à vous, Happy Mum's continue d'agir concrètement pour les filles et les femmes de Côte d'Ivoire.</p>
  <p>Ensemble, nous avançons vers un avenir où chaque fille pourra vivre ses règles dans la dignité, sans honte ni obstacle.</p>
  <div class="section-cta"><a class="btn" href="actions-terrain.html">Voir toutes nos actions terrain <span class="arrow">↗</span></a><a class="btn secondary" href="nous-soutenir.html#don">Soutenir une prochaine mission</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART2, "Abié, août 2024 : sensibilisation à l'hygiène menstruelle · ONG Happy Mum's", a2_desc, a2_body, nav=False, extra_head=a2_ld, og_image="assets/img/terrain-abie-2024-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Abié, août 2024",url_of(ART2))])


# ------------------------------------------------------------------ ARTICLE : ADJAHUI (PORT-BOUËT) 2022
ART3 = "actualite-adjahui-port-bouet-2022.html"
a3_title = "Adjahui (Port-Bouët) : 60 jeunes filles sensibilisées à l'hygiène menstruelle et aux grossesses précoces"
a3_desc = "Le 9 avril 2022, l'ONG Happy Mum's a lancé sa première activité de l'année à la paroisse Notre-Dame de la Compassion d'Adjahui, à Port-Bouët, avec 60 jeunes filles."
a3_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a3_title,"description":a3_desc,"datePublished":"2022-04-09","inLanguage":"fr","image":[SITE+"/assets/img/terrain-adjahui-2022-groupe.jpg",SITE+"/assets/img/terrain-adjahui-2022-echange.jpg",SITE+"/assets/img/terrain-adjahui-2022-kits.jpg"],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Adjahui, Port-Bouët, Abidjan, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART3)}, ensure_ascii=False) + '</script>\n'
a3_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART3,"Adjahui, avril 2022")])}
 <span class="eyebrow">Actions terrain · Samedi 9 avril 2022</span><h1>Adjahui (Port-Bouët) : 60 jeunes filles sensibilisées à l'hygiène menstruelle</h1>
 <p class="lead">La première activité de l'année 2022, à la paroisse Notre-Dame de la Compassion, sur les règles, l'hygiène et les risques des grossesses précoces.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/terrain-adjahui-2022-groupe.jpg" alt="Les jeunes filles d'Adjahui et l'équipe Happy Mum's avec les sacs de kits, sous un abri en bois" width="1000" height="563" style="aspect-ratio:1000/563"><figcaption>Adjahui, Port-Bouët, 9 avril 2022.</figcaption></figure>
 <article class="legal">
  <p>Le samedi 9 avril 2022, l'ONG Happy Mum's a lancé sa première activité de l'année à la paroisse Notre-Dame de la Compassion d'Adjahui, à Port-Bouët. Cette campagne s'inscrivait dans notre combat contre la précarité menstruelle, le manque d'information sur les règles et les risques des grossesses précoces.</p>
  <p>Nous avons échangé avec <b>60 jeunes filles</b> du village sur l'hygiène menstruelle et la santé reproductive. Notre objectif : lever les tabous, rappeler l'importance d'une hygiène saine pendant les règles, et parler des dangers des grossesses précoces, qui freinent encore la scolarité et l'épanouissement de nombreuses filles.</p>
  <h2>Un vrai temps d'échange</h2>
  <p>Les participantes ont pu poser leurs questions, partager leurs inquiétudes et recevoir des conseils pratiques pour mieux gérer leurs règles. Ces échanges sincères ont beaucoup compté pour des filles souvent mal informées ou confrontées aux mythes qui entourent les menstruations.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/terrain-adjahui-2022-echange.jpg" alt="Une animatrice de Happy Mum's montre une serviette hygiénique à une jeune fille" loading="lazy" width="563" height="1000" style="aspect-ratio:3/4;object-position:50% 35%"><figcaption>Une démonstration pendant la séance.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/terrain-adjahui-2022-kits.jpg" alt="Les sacs Happy Mum's et les paquets de serviettes hygiéniques prêts à être distribués" loading="lazy" width="1000" height="563" style="aspect-ratio:3/4"><figcaption>Les kits prêts à être distribués.</figcaption></figure>
  </div>
  <h2>Un kit d'hygiène pour chacune</h2>
  <p>Chaque participante a reçu un kit hygiénique avec des serviettes, du savon et d'autres produits essentiels. Un geste concret pour vivre ses règles dignement, là où l'accès aux produits d'hygiène reste souvent limité.</p>
  <h2>Merci</h2>
  <p>Merci au curé de la paroisse et aux femmes de l'Association des Femmes Catholiques pour leur accueil chaleureux et leur mobilisation. Leur soutien a créé un climat de confiance, propice aux échanges.</p>
  <p>Cette journée marque une étape de plus dans notre engagement : mettre fin à la précarité menstruelle et faire avancer l'éducation des jeunes filles partout dans le pays.</p>
  <div class="section-cta"><a class="btn" href="actions-terrain.html">Voir toutes nos actions terrain <span class="arrow">↗</span></a><a class="btn secondary" href="nous-soutenir.html#don">Soutenir une prochaine mission</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART3, "Adjahui (Port-Bouët), avril 2022 : sensibilisation à l'hygiène menstruelle · ONG Happy Mum's", a3_desc, a3_body, nav=False, extra_head=a3_ld, og_image="assets/img/terrain-adjahui-2022-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Adjahui, avril 2022",url_of(ART3))])


# ------------------------------------------------------------------ ARTICLE : AMAMOU (date à préciser)
ART4 = "actualite-amamou-hygiene-menstruelle.html"
a4_title = "Amamou : une centaine de jeunes filles sensibilisées à l'hygiène menstruelle"
a4_desc = "Le 28 novembre 2021 à Amamou, l'ONG Happy Mum's a réuni une centaine de jeunes filles à la quasi-paroisse Sainte-Françoise d'Assise pour parler d'hygiène menstruelle, de grossesses à risque et des tabous autour des règles."
a4_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a4_title,"description":a4_desc,"datePublished":"2021-11-28","inLanguage":"fr","image":[SITE+"/assets/img/terrain-amamou-2021-groupe.jpg",SITE+"/assets/img/terrain-amamou-2021-cercle.jpg",SITE+"/assets/img/terrain-amamou-2021-kits.jpg",SITE+"/assets/img/terrain-amamou-2021-equipe.jpg"],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Amamou, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART4)}, ensure_ascii=False) + '</script>\n'
a4_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART4,"Amamou, novembre 2021")])}
 <span class="eyebrow">Actions terrain · Dimanche 28 novembre 2021</span><h1>Amamou : une centaine de jeunes filles sensibilisées à l'hygiène menstruelle</h1>
 <p class="lead">Une journée à la quasi-paroisse Sainte-Françoise d'Assise, avec des sages-femmes, les mamans de l'AFEC et les monitrices de Happy Mum's.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/terrain-amamou-2021-groupe.jpg" alt="Les participantes d'Amamou et une membre de l'équipe Happy Mum's avec leurs sacs de kits" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>Amamou, 28 novembre 2021.</figcaption></figure>
 <article class="legal">
  <p>Happy Mum's a organisé une journée de sensibilisation à Amamou, au sein de la quasi-paroisse Sainte-Françoise d'Assise. L'activité s'est très bien déroulée. Une <b>centaine de jeunes filles</b> ont bénéficié des conseils de sages-femmes, de mamans de l'AFEC (Association des Femmes de l'Église Catholique) et des monitrices de Happy Mum's.</p>
  <h2>Des échanges par tranche d'âge</h2>
  <p>Les participantes ont été réparties en quatre groupes selon leur âge. Chaque groupe a pu parler des questions qui le concernaient vraiment : la gestion de l'hygiène menstruelle, l'hygiène corporelle, les grossesses à risque et les tabous autour des règles.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/terrain-amamou-2021-cercle.jpg" alt="Une sage-femme et une monitrice de Happy Mum's échangent en cercle avec un groupe de jeunes filles" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>Un groupe de discussion, en cercle.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/terrain-amamou-2021-kits.jpg" alt="Une monitrice de Happy Mum's remet les kits aux participantes" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>La remise des kits.</figcaption></figure>
  </div>
  <h2>Briser les tabous</h2>
  <p>Pendant les échanges, les jeunes filles ont partagé des idées reçues qui circulent entre elles. Certaines avaient entendu que faire du vélo pouvait « dévierger » une fille, ou que mâcher du chewing-gum pouvait élargir le sexe d'une femme.</p>
  <p>Ces croyances sont très répandues. Elles montrent à quel point l'éducation à la santé reproductive reste nécessaire. Les sages-femmes et les monitrices ont pris le temps d'expliquer ce qui est vrai, et ce qui ne l'est pas.</p>
  <div class="pl-note" style="margin:26px 0"><p><b>Pour aller plus loin :</b> la série <a href="on-explique.html">ON EXPLIQUE</a> déconstruit d'autres idées reçues sur le corps des femmes, comme celle du <a href="on-explique-episode-03.html">vagin qui s'élargirait avec les rapports</a>.</p></div>
  <h2>Merci</h2>
  <p>Merci à l'abbé Donald, qui nous a tout de suite donné son accord pour mener cette sensibilisation dans sa paroisse. Son soutien a été essentiel pour apporter ces informations aux jeunes filles d'Amamou. Merci aussi aux sages-femmes et aux mamans de l'AFEC.</p>
  <figure class="pl-fig" style="margin:26px 0"><img src="assets/img/terrain-amamou-2021-equipe.jpg" alt="L'équipe de Happy Mum's devant la banderole de la journée, aux côtés d'un prêtre de la paroisse" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>L'équipe Happy Mum's à Amamou.</figcaption></figure>
  <h2>Un espace pour poser ses questions</h2>
  <p>Cette journée a renforcé les connaissances des jeunes filles sur l'hygiène menstruelle et corporelle. Elle leur a aussi offert un espace où elles se sont senties à l'aise pour poser leurs questions et parler de ce qui les inquiète. Happy Mum's poursuit ce travail, pour que chaque fille comprenne son corps et prenne soin de sa santé.</p>
  <div class="section-cta"><a class="btn" href="actions-terrain.html">Voir toutes nos actions terrain <span class="arrow">↗</span></a><a class="btn secondary" href="nous-soutenir.html#don">Soutenir une prochaine mission</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART4, "Amamou, novembre 2021 : sensibilisation à l'hygiène menstruelle · ONG Happy Mum's", a4_desc, a4_body, nav=False, extra_head=a4_ld, og_image="assets/img/terrain-amamou-2021-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Amamou, novembre 2021",url_of(ART4))])


# ------------------------------------------------------------------ ARTICLE : ATELIERS NYALÊ, BOUAKÉ 2026
ART5 = "actualite-ateliers-nyale-bouake-2026.html"
a5_title = "Ateliers Nyalê : accompagner les adolescentes vers une meilleure connaissance de soi"
a5_desc = "Le mercredi 28 janvier 2026, au Collège Saint Viateur de Bouaké, Happy Mum's a tenu la première session des Ateliers Nyalê : corps, menstruations, estime de soi et lettre à son corps."
a5_imgs = ["nyale-2026-groupe.jpg","nyale-2026-selfie.jpg","nyale-2026-lettre-1.jpg","nyale-2026-lettre-2.jpg"]
a5_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a5_title,"description":a5_desc,"datePublished":"2026-01-28","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a5_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Collège Saint Viateur, Bouaké, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART5)}, ensure_ascii=False) + '</script>\n'
a5_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART5,"Ateliers Nyalê, Bouaké 2026")])}
 <span class="eyebrow">Éducation · Mercredi 28 janvier 2026 · Bouaké</span><h1>Ateliers Nyalê : accompagner les adolescentes vers une meilleure connaissance de soi</h1>
 <p class="lead">Première session au Collège Saint Viateur de Bouaké : parler de son corps, des règles et de l'estime de soi, dans un cadre d'écoute et de confiance.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/nyale-2026-groupe.jpg" alt="Les participantes des Ateliers Nyalê avec leurs sacs Happy Mum's, devant un bâtiment du Collège Saint Viateur de Bouaké" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>Les participantes de la première session, au Collège Saint Viateur de Bouaké.</figcaption></figure>
 <article class="legal">
  <p>Portés par l'ONG Happy Mum's, les <b>Ateliers Nyalê</b> sont des espaces éducatifs et participatifs consacrés à l'épanouissement des adolescentes, à la connaissance de leur corps, à la santé menstruelle et au renforcement de l'estime de soi.</p>
  <h2>Une première session à Bouaké</h2>
  <p>Le mercredi 28 janvier 2026, une première session s'est tenue au <b>Collège Saint Viateur de Bouaké</b>. Les participantes ont pu parler librement de leur corps, des menstruations et de l'acceptation de soi, dans un cadre d'écoute et de confiance.</p>
  <p>Échanges, activités participatives, exercices d'expression personnelle : peu à peu, les adolescentes ont pris la parole, partagé leurs préoccupations et questionné certains tabous autour de la santé menstruelle.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/nyale-2026-selfie.jpg" alt="Sita Audrey Flore, de Happy Mum's, en selfie avec des participantes souriantes" loading="lazy" width="1600" height="900" style="aspect-ratio:16/9"><figcaption>Un moment partagé avec les participantes.</figcaption></figure>
  <h2>Une lettre à son corps</h2>
  <p>Un temps fort de la rencontre a été l'écriture d'une lettre à son corps. Cet exercice d'introspection invitait chacune à poser sur elle-même un regard plus bienveillant et à renforcer son estime personnelle. En voici deux, reproduites sans le nom de leur autrice.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/nyale-2026-lettre-1.jpg" alt="Lettre manuscrite d'une participante : elle se trouve belle, aime sa démarche et sa forme, et dit que les moqueries sur son physique ne l'atteindront pas" loading="lazy" width="1600" height="1198" style="aspect-ratio:4/3"><figcaption>« … je suis belle et splendide. »</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/nyale-2026-lettre-2.jpg" alt="Lettre manuscrite d'une participante à son corps : elle l'aime bien, même si ce n'était pas le cas il y a quelques années, et sait qu'il est encore en train de se développer" loading="lazy" width="1536" height="973" style="aspect-ratio:1536/973"><figcaption>« Il faut savoir que je t'aime bien. »</figcaption></figure>
  </div>
  <p>La séance s'est terminée par une ronde de compliments, pour valoriser l'expression positive de soi et le respect de chacune.</p>
  <h2>Grandir sans honte ni jugement</h2>
  <p>Avec les Ateliers Nyalê, Happy Mum's veut contribuer à l'éducation, à l'autonomie et au bien-être des adolescentes, en leur ouvrant des espaces où elles peuvent s'informer, s'exprimer et grandir sans honte ni jugement.</p>
  <p>Cette première session marque le début d'un accompagnement qui veut faire de la connaissance de soi un vrai levier d'épanouissement et d'autonomie.</p>
  <div class="section-cta"><a class="btn" href="programmes.html#nyale">Découvrir l'Atelier Nyalê <span class="arrow">↗</span></a><a class="btn secondary" href="contact.html?sujet=Atelier%20Nyal%C3%AA">Accueillir un atelier dans votre établissement</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART5, "Ateliers Nyalê à Bouaké, janvier 2026 · ONG Happy Mum's", a5_desc, a5_body, nav=False, extra_head=a5_ld, og_image="assets/img/nyale-2026-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Ateliers Nyalê, Bouaké 2026",url_of(ART5))])


# ------------------------------------------------------------------ ARTICLE : CLUB DE LECTURE LEBÔLOUCHA BOUAKÉ 2025
ART6 = "actualite-club-lecture-leboloucha-bouake-2025.html"
a6_title = "Club de lecture Lebôloucha Bouaké : une première rencontre placée sous le signe du partage"
a6_desc = "Le 15 novembre 2025, le Club de lecture Lebôloucha Bouaké, porté par Happy Mum's avec la Librairie AZA, a tenu sa première rencontre autour du roman Naïma de Nania Koulibali."
a6_imgs = ["leboloucha-2025-groupe.jpg","leboloucha-2025-livre.jpg","leboloucha-2025-lecture.jpg"]
a6_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a6_title,"description":a6_desc,"datePublished":"2025-11-15","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a6_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Restaurant TropicAkan, Bouaké, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART6)}, ensure_ascii=False) + '</script>\n'
a6_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART6,"Club de lecture, Bouaké 2025")])}
 <span class="eyebrow">Culture · Samedi 15 novembre 2025 · Bouaké</span><h1>Club de lecture Lebôloucha Bouaké : une première rencontre placée sous le signe du partage</h1>
 <p class="lead">Un roman, une table au jardin et des avis qui ne se ressemblent pas : la première séance du club, au restaurant TropicAkan.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <article class="legal">
  <div class="card-grid two" style="margin:0 0 34px">
   <figure class="pl-fig"><img src="assets/img/leboloucha-2025-groupe.jpg" alt="Trois participantes du club de lecture, souriantes, tiennent chacune un exemplaire du roman Naïma dans un jardin" width="736" height="1000" style="aspect-ratio:736/1000"><figcaption>Des participantes de la première rencontre.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/leboloucha-2025-livre.jpg" alt="Deux exemplaires du roman Naïma de Nania Koulibali posés sur une table" loading="lazy" width="736" height="1000" style="aspect-ratio:736/1000"><figcaption>Naïma, de Nania Koulibali.</figcaption></figure>
  </div>
  <p>Le samedi 15 novembre 2025, le <b>Club de lecture Lebôloucha Bouaké</b> a tenu sa première rencontre au restaurant TropicAkan, à Bouaké.</p>
  <h2>Naïma, de Nania Koulibali</h2>
  <p>Pour cette première séance, les participantes ont échangé autour d'un roman de Nania Koulibali. Il raconte l'histoire de Naïma, promise par son père à son cousin Khalil, dont la vie prend une autre direction lorsqu'elle rencontre Saïd. L'amour, le courage, la liberté de choix et la capacité de chacun à décider de son avenir ont nourri les discussions.</p>
  <h2>Des avis partagés</h2>
  <p>Les échanges ont porté sur les impressions de lecture, la construction de l'histoire et les choix de l'autrice. Le roman a plu pour sa facilité de lecture. Certaines participantes l'ont toutefois trouvé assez scolaire, avec un dénouement prévisible dès les premiers chapitres. Ces avis différents ont donné lieu à des discussions animées, et parfois à des lectures inattendues.</p>
  <figure class="pl-fig" style="margin:30px auto;max-width:420px"><img src="assets/img/leboloucha-2025-lecture.jpg" alt="Une participante lit le roman, assise dans le jardin parmi les fleurs" loading="lazy" width="498" height="1080" style="aspect-ratio:498/1080"><figcaption>Un moment de lecture.</figcaption></figure>
  <h2>Lire pour se rencontrer</h2>
  <p>Cette première rencontre a installé un espace convivial, où la lecture devient un prétexte pour réfléchir, s'exprimer et se rencontrer.</p>
  <p>Le club bénéficie de l'accompagnement de la <b>Librairie AZA</b>, partenaire du projet. Avec cette initiative, Happy Mum's veut encourager la lecture, stimuler l'esprit critique et favoriser les échanges culturels et intellectuels au sein de la communauté.</p>
  <div class="section-cta"><a class="btn" href="contact.html?sujet=Club%20de%20lecture%20Leb%C3%B4loucha">Rejoindre le club <span class="arrow">↗</span></a><a class="btn secondary" href="actualites.html">Toutes les actualités</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART6, "Club de lecture Lebôloucha Bouaké, novembre 2025 · ONG Happy Mum's", a6_desc, a6_body, nav=False, extra_head=a6_ld, og_image="assets/img/leboloucha-2025-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Club de lecture, Bouaké 2025",url_of(ART6))])


# ------------------------------------------------------------------ ARTICLE : OPÉRATION SOURIRE ROUGE 2025
ART7 = "actualite-operation-sourire-rouge-2025.html"
a7_title = "Opération Sourire Rouge : 102 kits d'hygiène distribués à Gonzague Terre Rouge"
a7_desc = "Le 27 décembre 2025, Happy Mum's a mené une nouvelle édition de l'Opération Sourire Rouge contre la précarité menstruelle : 102 kits d'hygiène distribués aux filles et aux femmes de Gonzague Terre Rouge."
a7_imgs = ["sourire-rouge-2025-kit.jpg","sourire-rouge-2025-equipe.jpg","sourire-rouge-2025-distribution.jpg"]
a7_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a7_title,"description":a7_desc,"datePublished":"2025-12-27","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a7_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Gonzague Terre Rouge, Abidjan, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART7)}, ensure_ascii=False) + '</script>\n'
a7_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART7,"Opération Sourire Rouge 2025")])}
 <span class="eyebrow">Terrain · Samedi 27 décembre 2025 · Abidjan</span><h1>Opération Sourire Rouge : 102 kits d'hygiène distribués à Gonzague Terre Rouge</h1>
 <p class="lead">Une action de proximité contre la précarité menstruelle, rendue possible par les dons et les partages.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <article class="legal">
  <div class="card-grid two" style="margin:0 0 34px">
   <figure class="pl-fig"><img src="assets/img/sourire-rouge-2025-kit.jpg" alt="Une bénéficiaire souriante tient son kit Happy Mum's à côté d'une membre de l'équipe" width="1200" height="1600" style="aspect-ratio:3/4"><figcaption>Une bénéficiaire et son kit.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/sourire-rouge-2025-equipe.jpg" alt="Une membre de l'équipe Happy Mum's pose avec une jeune femme qui tient son kit" loading="lazy" width="1200" height="1600" style="aspect-ratio:3/4"><figcaption>Gonzague Terre Rouge, 27 décembre 2025.</figcaption></figure>
  </div>
  <p>Le samedi 27 décembre 2025, Happy Mum's a organisé une nouvelle édition de l'<b>Opération Sourire Rouge</b>, une initiative consacrée à la lutte contre la précarité menstruelle.</p>
  <h2>102 kits distribués</h2>
  <p>L'activité était d'abord prévue dans les communes de Koumassi et de Port-Bouët. Elle s'est finalement déroulée dans le quartier de <b>Gonzague Terre Rouge</b>, où <b>102 kits d'hygiène</b> ont été remis aux filles et aux femmes.</p>
  <figure class="pl-fig" style="margin:30px auto;max-width:460px"><img src="assets/img/sourire-rouge-2025-distribution.jpg" alt="Des femmes et des enfants rassemblés autour du coffre d'une voiture pendant la distribution des kits, au bord d'une route" loading="lazy" width="1079" height="1525" style="aspect-ratio:1079/1525"><figcaption>La distribution, au bord de la route.</figcaption></figure>
  <h2>Comprendre les réalités du quartier</h2>
  <p>Cette action de proximité a permis d'aller à la rencontre des habitantes et de mieux comprendre ce que vivent de nombreuses filles et femmes : la difficulté à se procurer des protections hygiéniques, et ce que cela change à leur quotidien.</p>
  <p>Avec l'Opération Sourire Rouge, Happy Mum's poursuit son engagement pour la dignité menstruelle, l'accès à l'hygiène et de meilleures conditions de vie pour les filles et les femmes.</p>
  <h2>Merci</h2>
  <p>Cette opération a été possible grâce aux dons, aux partages et au soutien de toutes les personnes mobilisées pour cette cause.</p>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html#don">Soutenir la prochaine édition <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART7, "Opération Sourire Rouge, décembre 2025 · ONG Happy Mum's", a7_desc, a7_body, nav=False, extra_head=a7_ld, og_image="assets/img/sourire-rouge-2025-kit.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Opération Sourire Rouge 2025",url_of(ART7))])


# ------------------------------------------------------------------ ARTICLE : 3 ANS DE HAPPY MUM'S (2022)
ART8 = "actualite-trois-ans-happy-mums-2022.html"
a8_title = "Happy Mum's célèbre ses trois années d'engagement pour les femmes et les jeunes filles"
a8_desc = "Le 11 juin 2022, l'ONG Happy Mum's a fêté ses trois ans : un échange sur le bien-être psychologique des femmes, des certificats de remerciement aux membres, un repas et le gâteau d'anniversaire."
a8_imgs = ["anniversaire-2022-certificat.jpg","anniversaire-2022-echange.jpg","anniversaire-2022-public.jpg","anniversaire-2022-repas.jpg","anniversaire-2022-gateau.jpg"]
a8_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a8_title,"description":a8_desc,"datePublished":"2022-06-11","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a8_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"mainEntityOfPage":url_of(ART8)}, ensure_ascii=False) + '</script>\n'
a8_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART8,"Trois ans de Happy Mum's")])}
 <span class="eyebrow">Vie de l'ONG · Samedi 11 juin 2022</span><h1>Happy Mum's célèbre ses trois années d'engagement pour les femmes et les jeunes filles</h1>
 <p class="lead">Un échange sur la santé mentale, des membres mis à l'honneur, un repas partagé et un gâteau pour trois ans d'actions.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/anniversaire-2022-certificat.jpg" alt="Une membre reçoit son certificat de remerciement aux côtés d'une représentante de Happy Mum's, devant des ballons et les lettres HAPPY" width="1080" height="720" style="aspect-ratio:3/2"><figcaption>La remise des certificats de remerciement.</figcaption></figure>
 <article class="legal">
  <p>Le 11 juin 2022, Happy Mum's a fêté son <b>troisième anniversaire</b> lors d'une cérémonie qui a réuni ses membres et ses soutiens autour de trois années d'engagement pour les femmes et les jeunes filles.</p>
  <h2>Parler du bien-être psychologique des femmes</h2>
  <p>La journée s'est ouverte sur un échange consacré au <b>bien-être psychologique des femmes</b>, animé par Mme Carole Dakin. La gestion des émotions, l'importance de la santé mentale et les difficultés psychologiques que les femmes rencontrent au quotidien ont été au cœur de son intervention.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/anniversaire-2022-echange.jpg" alt="Mme Carole Dakin parle au micro, assise dans un fauteuil en rotin" loading="lazy" width="1080" height="718" style="aspect-ratio:3/2"><figcaption>Mme Carole Dakin anime l'échange sur le bien-être psychologique des femmes.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/anniversaire-2022-public.jpg" alt="Des invités applaudissent, assis à une table dressée" loading="lazy" width="1080" height="720" style="aspect-ratio:3/2"><figcaption>Les invités pendant l'échange.</figcaption></figure>
  </div>
  <h2>Les membres à l'honneur</h2>
  <p>Des certificats de remerciement et des présents ont été remis aux membres qui se sont particulièrement investis dans les initiatives de l'ONG. Ce moment a salué tout ce que les membres et les bénévoles apportent au développement des activités de Happy Mum's.</p>
  <h2>Un repas, puis le gâteau</h2>
  <p>Les participants ont ensuite partagé un repas, avant de couper le gâteau, symbole de trois années d'existence, de mobilisation et d'actions pour les droits et le bien-être des femmes et des jeunes filles.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/anniversaire-2022-repas.jpg" alt="Des participantes partagent un repas autour d'une longue table" loading="lazy" width="1080" height="720" style="aspect-ratio:3/2"><figcaption>Le repas partagé.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/anniversaire-2022-gateau.jpg" alt="Le gâteau d'anniversaire décoré du logo Happy Mum's et d'une rose rouge" loading="lazy" width="1080" height="720" style="aspect-ratio:3/2"><figcaption>Le gâteau des trois ans.</figcaption></figure>
  </div>
  <h2>Merci</h2>
  <p>Cette célébration a aussi été l'occasion de remercier les membres, les bénévoles, les partenaires et les soutiens de Happy Mum's. Leur contribution permet à l'ONG de poursuivre sa mission : lutter contre la précarité menstruelle et améliorer les conditions de vie des femmes et des jeunes filles.</p>
  <div class="section-cta"><a class="btn" href="ong.html">Découvrir l'ONG <span class="arrow">↗</span></a><a class="btn secondary" href="nous-soutenir.html">Rejoindre l'aventure</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART8, "Les trois ans de Happy Mum's, juin 2022 · ONG Happy Mum's", a8_desc, a8_body, nav=False, extra_head=a8_ld, og_image="assets/img/anniversaire-2022-certificat.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Trois ans de Happy Mum's",url_of(ART8))])


# ------------------------------------------------------------------ ARTICLE : HAPPY PIQUE-NIQUE 2021
ART9 = "actualite-happy-pique-nique-2021.html"
a9_title = "Happy Pique-Nique 2021 : une journée de détente et d'épanouissement au Jardin botanique de Bingerville"
a9_desc = "Le samedi 23 janvier 2021, Happy Mum's a réuni ses membres et leurs enfants au Jardin botanique de Bingerville : jeux et ateliers de cuisine pour les enfants, maquillage et échanges pour les mamans."
a9_imgs = ["pique-nique-2021-groupe.jpg","pique-nique-2021-repas.jpg","pique-nique-2021-enfants.jpg","pique-nique-2021-maquillage-1.jpg","pique-nique-2021-maquillage-2.jpg","pique-nique-2021-echanges.jpg"]
a9_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a9_title,"description":a9_desc,"datePublished":"2021-01-23","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a9_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Jardin botanique de Bingerville, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART9)}, ensure_ascii=False) + '</script>\n'
a9_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART9,"Happy Pique-Nique 2021")])}
 <span class="eyebrow">Familles · Samedi 23 janvier 2021 · Bingerville</span><h1>Happy Pique-Nique 2021 : une journée de détente et d'épanouissement au Jardin botanique de Bingerville</h1>
 <p class="lead">Les membres de l'ONG et leurs enfants réunis sous les palmiers, pour une journée de jeux, d'ateliers et de partage.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/pique-nique-2021-groupe.jpg" alt="Un groupe de membres de Happy Mum's sourit sous les palmiers du Jardin botanique de Bingerville" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Des membres de Happy Mum's au Jardin botanique de Bingerville.</figcaption></figure>
 <article class="legal">
  <p>Le samedi 23 janvier 2021, Happy Mum's a organisé le <b>Happy Pique-Nique</b> au Jardin botanique de Bingerville. Les membres de l'ONG et leurs enfants, les <b>Happy Kids</b>, s'y sont retrouvés pour une journée de détente, de loisirs et de partage, en pleine nature.</p>
  <h2>Des jeux et des ateliers pour les enfants</h2>
  <p>Les enfants ont eu leurs propres activités : des jeux, du coloriage et des ateliers de cuisine pour apprendre à préparer des plats simples et sains, en éveillant leur créativité et leur goût pour une alimentation équilibrée.</p>
  <h2>Un atelier de maquillage pour les mamans</h2>
  <p>De leur côté, les mamans ont profité d'un atelier de maquillage animé par des professionnels : un moment pour prendre soin de soi.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/pique-nique-2021-enfants.jpg" alt="Trois enfants allongés sur une nappe blanche dessinent et colorient" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Coloriage sur la nappe.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/pique-nique-2021-maquillage-1.jpg" alt="Une maquilleuse maquille une participante assise sur une nappe" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>L'atelier de maquillage des mamans.</figcaption></figure>
  </div>
  <h2>Un temps pour les mamans</h2>
  <p>Au-delà des jeux, la journée a permis aux mamans d'échanger, de partager leurs expériences de parents et de renforcer les liens entre les familles présentes.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/pique-nique-2021-repas.jpg" alt="Les participantes partagent un repas autour d'une longue table basse posée sur l'herbe" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Le repas partagé sous les arbres.</figcaption></figure>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/pique-nique-2021-echanges.jpg" alt="Des participantes discutent, assises sur des nappes et des coussins dans l'herbe" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Des échanges entre mamans.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/pique-nique-2021-maquillage-2.jpg" alt="Une maquilleuse retouche les sourcils d'une participante assise sur une natte" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Un moment pour prendre soin de soi.</figcaption></figure>
  </div>
  <h2>Le bien-être en famille</h2>
  <p>Avec le Happy Pique-Nique, Happy Mum's a voulu rappeler l'importance des loisirs, de l'épanouissement des enfants et des moments de qualité en famille. Cette initiative s'inscrit dans une démarche de bien-être familial, de parentalité positive et de cohésion sociale.</p>
  <div class="section-cta"><a class="btn" href="ong.html">Découvrir l'ONG <span class="arrow">↗</span></a><a class="btn secondary" href="actualites.html">Toutes les actualités</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART9, "Happy Pique-Nique 2021 à Bingerville · ONG Happy Mum's", a9_desc, a9_body, nav=False, extra_head=a9_ld, og_image="assets/img/pique-nique-2021-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Happy Pique-Nique 2021",url_of(ART9))])


# ------------------------------------------------------------------ ARTICLE : MOTIAMO 2020
ART10 = "actualite-motiamo-bondoukou-2020.html"
a10_title = "Motiamo (2020) : sensibilisation à la gestion de l'hygiène menstruelle et prévention des grossesses précoces"
a10_desc = "Le 12 septembre 2020, Happy Mum's a mené une journée de sensibilisation à Motiamo, près de Bondoukou : hygiène menstruelle, prévention des grossesses précoces et 250 kits hygiéniques offerts avec le soutien d'Always."
a10_imgs = ["motiamo-2020-groupe.jpg","motiamo-2020-echange.jpg","motiamo-2020-equipe.jpg","motiamo-2020-kits.jpg","motiamo-2020-joie.jpg"]
a10_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a10_title,"description":a10_desc,"datePublished":"2020-09-12","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a10_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Motiamo, Bondoukou, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART10)}, ensure_ascii=False) + '</script>\n'
a10_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART10,"Motiamo 2020")])}
 <span class="eyebrow">Terrain · Samedi 12 septembre 2020 · Bondoukou</span><h1>Motiamo (2020) : sensibilisation à l'hygiène menstruelle et prévention des grossesses précoces</h1>
 <p class="lead">Une journée d'échanges dans un village proche de Bondoukou, et 250 kits hygiéniques remis aux jeunes filles.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/motiamo-2020-groupe.jpg" alt="Une grande photo de groupe : les jeunes filles de Motiamo lèvent leurs kits Happy Mum's, avec l'équipe accroupie au premier rang" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Les participantes et l'équipe de Happy Mum's à Motiamo.</figcaption></figure>
 <article class="legal">
  <p>Le 12 septembre 2020, Happy Mum's a organisé une journée de sensibilisation à <b>Motiamo</b>, un village situé à environ 7 km de Bondoukou, dans le nord-est de la Côte d'Ivoire. Cette action faisait partie de nos interventions en milieu rural pour promouvoir la gestion de l'hygiène menstruelle et prévenir les grossesses précoces.</p>
  <h2>Informer les jeunes filles et briser les tabous</h2>
  <p>L'objectif : renforcer les connaissances des jeunes filles sur les menstruations, l'hygiène menstruelle et la prévention des grossesses précoces.</p>
  <p>Les règles restent souvent entourées de tabous, de fausses croyances et de stigmatisation. Cette journée a donc offert aux participantes un espace pour s'informer et échanger. Lors de sessions interactives, elles ont posé leurs questions, partagé leurs préoccupations et parlé des difficultés qu'elles rencontrent pendant leurs règles.</p>
  <p>Les échanges ont aussi porté sur la prévention des grossesses précoces, l'importance de l'école, l'autonomie et la capacité à prendre des décisions éclairées.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/motiamo-2020-echange.jpg" alt="Une animatrice de Happy Mum's parle avec des jeunes filles assises sur des chaises" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Un temps d'échange avec les participantes.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/motiamo-2020-equipe.jpg" alt="L'équipe de Happy Mum's devant la banderole de la journée de sensibilisation" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>L'équipe devant la banderole de la journée.</figcaption></figure>
  </div>
  <h2>250 kits hygiéniques distribués</h2>
  <p>À la fin de la journée, <b>250 kits hygiéniques</b> ont été remis aux jeunes filles. Chaque kit contenait des serviettes hygiéniques, de l'eau de Cologne, de la poudre à laver, de l'eau de Javel et du savon.</p>
  <p>L'idée : faciliter l'accès aux produits essentiels pour vivre ses règles dans de bonnes conditions, surtout pour les filles qui manquent de moyens ou n'ont pas de point de vente à proximité.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/motiamo-2020-kits.jpg" alt="Cinq membres de l'équipe tiennent des kits Happy Mum's, avec de nombreux sacs préparés à leurs pieds" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Les kits prêts à être distribués.</figcaption></figure>
  <h2>Un partenariat pour la dignité menstruelle</h2>
  <p>Cette journée a bénéficié du soutien d'<b>Always</b>, qui a offert les kits hygiéniques distribués aux participantes.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/motiamo-2020-joie.jpg" alt="Une membre de l'équipe prend un selfie avec des jeunes filles qui lèvent les bras et rient" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Un selfie avant le départ.</figcaption></figure>
  <p>Avec cette action, Happy Mum's a poursuivi son engagement pour l'accès à l'information, la dignité menstruelle et l'autonomie des jeunes filles en milieu rural. Elle rappelle aussi l'importance d'apporter l'éducation à la santé menstruelle au plus près des communautés, et de lever les obstacles qui empêchent encore beaucoup de filles de vivre leurs règles sereinement.</p>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART10, "Motiamo (Bondoukou), septembre 2020 · ONG Happy Mum's", a10_desc, a10_body, nav=False, extra_head=a10_ld, og_image="assets/img/motiamo-2020-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Motiamo 2020",url_of(ART10))])


# ------------------------------------------------------------------ ARTICLE : CONSULTATION KOUASSI-KOUASSIKRO 2026
ART11 = "actualite-consultation-dignite-menstruelle-kouassi-kouassikro-2026.html"
a11_title = "Consultation sur la dignité menstruelle : 24 filles de Kouassi-Kouassikro ont pris la parole"
a11_desc = "Le 5 décembre 2026, Happy Mum's a mené au Collège Bonne Semence de Kouassi-Kouassikro la première consultation de son plaidoyer national pour la dignité menstruelle, avec ARROW et Akina Mama wa Afrika."
a11_imgs = ["kkro-2026-groupe.jpg","kkro-2026-participantes.jpg","kkro-2026-banderole.jpg","kkro-2026-quiz.jpg"]
a11_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a11_title,"description":a11_desc,"datePublished":"2026-12-05","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a11_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Collège Bonne Semence, Kouassi-Kouassikro, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART11)}, ensure_ascii=False) + '</script>\n'
a11_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART11,"Consultation de Kouassi-Kouassikro")])}
 <span class="eyebrow">Plaidoyer · Samedi 5 décembre 2026 · Kouassi-Kouassikro</span><h1>Consultation sur la dignité menstruelle : 24 filles de Kouassi-Kouassikro ont pris la parole</h1>
 <p class="lead">Avant de porter leurs préoccupations aux décideurs, Happy Mum's a d'abord écouté les premières concernées.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/kkro-2026-groupe.jpg" alt="Les participantes de la consultation, avec leurs sacs Happy Mum's, devant la banderole du projet de plaidoyer national au Collège Bonne Semence" width="1600" height="1205" style="aspect-ratio:1600/1205"><figcaption>Les participantes au Collège Bonne Semence de Kouassi-Kouassikro.</figcaption></figure>
 <article class="legal">
  <p>Le 5 décembre 2026, Happy Mum's a organisé la <b>première consultation de son plaidoyer national pour la dignité menstruelle</b>, au Collège Bonne Semence de Kouassi-Kouassikro, avec le soutien d'<b>ARROW</b> et d'<b>Akina Mama wa Afrika</b>.</p>
  <p>Cette démarche participative recueille les expériences, les besoins et les recommandations des filles, pour construire des propositions de plaidoyer fondées sur leurs réalités. Avant de s'adresser aux autorités locales, aux élus et aux leaders communautaires, l'ONG a choisi de donner la parole aux premières concernées.</p>
  <h2>Une matinée d'écoute</h2>
  <p>De 9 h à 14 h, <b>24 élèves de 4e et de 3e</b> ont répondu à un questionnaire anonyme. Chaque question était lue et expliquée, pour que toutes comprennent les sujets abordés et puissent s'exprimer librement. Un jeu participatif a ensuite facilité les échanges et la prise de parole, dans un cadre bienveillant et sans jugement.</p>
  <p>L'équipe du Service de santé scolaire et universitaire – Santé des adolescents et des jeunes (SSSU-SAJ) de Kouassi-Kouassikro a accompagné la séance, avec le Dr Boka Armel Dessi, médecin-chef, et M. Ouattara Daouda, infirmier. Leur présence a offert une écoute complémentaire et la possibilité d'orienter les participantes si besoin.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/kkro-2026-banderole.jpg" alt="La banderole « Dignité menstruelle pour toutes » du projet de plaidoyer national, avec les logos de Happy Mum's, d'ARROW et d'Akina Mama wa Afrika" loading="lazy" width="1205" height="1600" style="aspect-ratio:1205/1600"><figcaption>« Dignité menstruelle pour toutes » : la banderole du projet.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/kkro-2026-quiz.jpg" alt="Un téléphone affiche une question de Quiz Dignité : « Une bonne hygiène est recommandée pendant les règles », réponse Réalité" loading="lazy" width="1205" height="1600" style="aspect-ratio:1205/1600"><figcaption>Une question de Quiz Dignité pendant la séance.</figcaption></figure>
  </div>
  <h2>Ce que révèle la consultation</h2>
  <p>Les réponses montrent plusieurs difficultés dans la gestion des règles :</p>
  <ul>
   <li><b>19 filles sur 24</b> avaient reçu peu ou pas d'explications avant leurs premières règles.</li>
   <li><b>19 filles sur 23</b> ne savaient pas prévoir la date de leurs prochaines règles.</li>
   <li><b>17 filles sur 24</b> avaient déjà dû rester à la maison ou quitter l'école plus tôt à cause de leurs règles.</li>
  </ul>
  <p>Les échanges ont aussi fait ressortir le coût des protections menstruelles, et des manques dans les installations sanitaires de l'établissement, notamment pour se changer dans de bonnes conditions.</p>
  <h2>Les recommandations des filles</h2>
  <p>Invitées à s'adresser directement aux décideurs, les participantes ont formulé des demandes concrètes, liées à leur quotidien.</p>
  <blockquote>« Je vous demande de m'aider à cause de mes règles douloureuses. Je n'ai pas les moyens d'acheter des serviettes jetables. »</blockquote>
  <blockquote>« J'ai l'honneur de vous solliciter de votre haute bienveillance de nous accorder des latrines. »</blockquote>
  <p>Trois priorités se dégagent de leurs réponses :</p>
  <ul>
   <li>faciliter l'accès à des protections menstruelles gratuites ou moins chères ;</li>
   <li>mieux prendre en charge les douleurs menstruelles ;</li>
   <li>garantir des toilettes propres et adaptées dans les établissements scolaires.</li>
  </ul>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/kkro-2026-participantes.jpg" alt="Des participantes de la consultation posent avec leurs sacs Happy Mum's devant la banderole du projet" loading="lazy" width="1600" height="1205" style="aspect-ratio:1600/1205"><figcaption>Des participantes devant la banderole « Dignité menstruelle pour toutes ».</figcaption></figure>
  <h2>De la consultation au plaidoyer</h2>
  <p>Cette première consultation en milieu rural est une étape du plaidoyer national pour la dignité menstruelle. Une deuxième consultation est prévue en milieu urbain, avec l'objectif de toucher au moins 50 filles et de comparer les réalités des deux milieux.</p>
  <p>Les résultats permettront de consolider les recommandations, puis de porter la voix des filles auprès des autorités locales, des élus et des leaders communautaires. Happy Mum's défend un plaidoyer qui part des expériences vécues et reconnaît aux adolescentes un rôle actif dans les décisions qui touchent à leur santé, leur dignité et leurs conditions de vie.</p>
  <h2>Merci</h2>
  <p>Merci à la direction du Collège Bonne Semence pour son accueil, à l'équipe du SSSU-SAJ pour son accompagnement, et aux 24 participantes pour leur confiance et la qualité de leurs contributions.</p>
  <p>Une deuxième consultation, en milieu urbain, a suivi le 9 décembre 2026 au Collège Saint-Viateur de Bouaké, avec 28 jeunes filles. <a href="actualite-consultation-dignite-menstruelle-saint-viateur-bouake-2026.html">Lire le récit</a>.</p>
  <p><b>Leurs réalités doivent être entendues. Leurs recommandations doivent nourrir les décisions.</b></p>
  <p class="legal-note">Partenaires de soutien : ARROW et Akina Mama wa Afrika.</p>
  <div class="section-cta"><a class="btn" href="contact.html">Nous contacter <span class="arrow">↗</span></a><a class="btn secondary" href="impact.html#impact-arcade">Voir l'impact</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART11, "Consultation sur la dignité menstruelle à Kouassi-Kouassikro, décembre 2026 · ONG Happy Mum's", a11_desc, a11_body, nav=False, extra_head=a11_ld, og_image="assets/img/kkro-2026-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Consultation de Kouassi-Kouassikro",url_of(ART11))])


# ------------------------------------------------------------------ ARTICLE : GBETITAPEA 2022
ART12 = "actualite-gbetitapea-daloa-2022.html"
a12_title = "Gbetitapea (2022) : sensibilisation à l'hygiène menstruelle et à la santé sexuelle et reproductive"
a12_desc = "Le 16 juillet 2022, Happy Mum's a sensibilisé plus de 60 jeunes filles à Gbetitapea, sur l'axe Daloa-Issia : cycle menstruel, période de fécondité, fausses croyances sur la contraception et kits hygiéniques."
a12_imgs = ["gbetitapea-2022-groupe.jpg","gbetitapea-2022-echange.jpg","gbetitapea-2022-parole.jpg","gbetitapea-2022-animation.jpg","gbetitapea-2022-kits.jpg","gbetitapea-2022-equipe.jpg"]
a12_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a12_title,"description":a12_desc,"datePublished":"2022-07-16","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a12_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Gbetitapea, Daloa, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART12)}, ensure_ascii=False) + '</script>\n'
a12_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART12,"Gbetitapea 2022")])}
 <span class="eyebrow">Terrain · Samedi 16 juillet 2022 · Daloa</span><h1>Gbetitapea (2022) : hygiène menstruelle et santé sexuelle et reproductive</h1>
 <p class="lead">Plus de 60 jeunes filles, des questions franches sur le cycle et la contraception, et des kits remis à toutes les participantes.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/gbetitapea-2022-groupe.jpg" alt="Les participantes de Gbetitapea lèvent leurs kits Happy Mum's devant la banderole « J'ai droit à une hygiène menstruelle saine »" width="1000" height="656" style="aspect-ratio:1000/656"><figcaption>Les participantes devant la banderole « J'ai droit à une hygiène menstruelle saine ».</figcaption></figure>
 <article class="legal">
  <p>Le 16 juillet 2022, Happy Mum's a mené une mission de sensibilisation à <b>Gbetitapea</b>, un village situé à environ 11 km sur l'axe Daloa-Issia, connu pour ses singes sacrés qui vivent aux côtés des habitants.</p>
  <p>Cette intervention faisait partie de nos actions en milieu rural pour la gestion de l'hygiène menstruelle et l'éducation à la santé sexuelle et reproductive.</p>
  <h2>Plus de 60 jeunes filles sensibilisées</h2>
  <p>Nous avons échangé avec plus d'une soixantaine de jeunes filles sur les règles, le cycle menstruel et la prévention des grossesses non désirées.</p>
  <p>Un constat est vite ressorti : les règles ne semblaient pas être un sujet tabou dans le village, mais beaucoup de participantes ne connaissaient pas la période de fécondité ni le fonctionnement du cycle. Certaines ont aussi parlé de rapports sexuels non protégés, et de pratiques populaires censées éviter une grossesse.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/gbetitapea-2022-echange.jpg" alt="Deux animatrices de Happy Mum's échangent avec des jeunes filles assises en cercle" loading="lazy" width="1000" height="656" style="aspect-ratio:1000/656"><figcaption>Les échanges avec les jeunes filles.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/gbetitapea-2022-parole.jpg" alt="Une participante prend la parole debout, au milieu du cercle" loading="lazy" width="1000" height="656" style="aspect-ratio:1000/656"><figcaption>Une participante prend la parole.</figcaption></figure>
  </div>
  <h2>Déconstruire les fausses croyances</h2>
  <p>Les participantes ont décrit plusieurs pratiques : boire de l'eau glacée, une décoction de Djeka ou du vinaigre après un rapport, ou utiliser la contraception d'urgence de façon répétée.</p>
  <p>Face à ces témoignages, nous avons fait appel à une responsable du planning familial du village. Elle a expliqué ce que valent réellement ces pratiques, et leurs limites pour éviter une grossesse.</p>
  <p>Les participantes ont aussi été encouragées à se rapprocher des professionnels de santé, pour obtenir des informations fiables, connaître les méthodes contraceptives disponibles et être accompagnées.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/gbetitapea-2022-animation.jpg" alt="Une animatrice de Happy Mum's anime la séance au milieu des participantes assises" loading="lazy" width="1000" height="656" style="aspect-ratio:1000/656"><figcaption>Un moment d'animation pendant la séance.</figcaption></figure>
  <h2>Des kits hygiéniques pour toutes</h2>
  <p>La séance s'est terminée par la distribution de kits hygiéniques à toutes les participantes : un soutien concret, en plus des échanges, pour accéder aux produits nécessaires pendant les règles.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/gbetitapea-2022-kits.jpg" alt="Des dizaines de kits Happy Mum's alignés sur des bancs" loading="lazy" width="1000" height="656" style="aspect-ratio:1000/656"><figcaption>Les kits prêts à être remis.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/gbetitapea-2022-equipe.jpg" alt="Quatre membres de l'équipe Happy Mum's discutent, assises sur un muret" loading="lazy" width="1000" height="656" style="aspect-ratio:1000/656"><figcaption>L'équipe de Happy Mum's.</figcaption></figure>
  </div>
  <h2>Au plus près des réalités</h2>
  <p>Cette mission a montré qu'il faut aller au-delà de l'hygiène menstruelle : les filles ont besoin de comprendre leur cycle, leur période de fécondité et la contraception. Elle rappelle l'importance d'adapter nos actions à ce que les communautés expriment, et de faciliter l'accès des adolescentes à une information fiable sur leur santé sexuelle et reproductive.</p>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART12, "Gbetitapea (Daloa), juillet 2022 · ONG Happy Mum's", a12_desc, a12_body, nav=False, extra_head=a12_ld, og_image="assets/img/gbetitapea-2022-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Gbetitapea 2022",url_of(ART12))])


# ------------------------------------------------------------------ ARTICLE : ASSINIE SAGBADOU 2020
ART13 = "actualite-assinie-sagbadou-2020.html"
a13_title = "Assinie Sagbadou (2020) : sensibilisation à l'hygiène menstruelle et animation de Noël"
a13_desc = "Le 5 décembre 2020, Happy Mum's a passé une journée à Assinie Sagbadou : sensibilisation à l'hygiène menstruelle, kits hygiéniques pour les participantes et animation de Noël pour les enfants du village."
a13_imgs = ["assinie-2020-sensibilisation.jpg","assinie-2020-preparation.jpg","assinie-2020-coffre.jpg","assinie-2020-distribution.jpg","assinie-2020-jeux.jpg","assinie-2020-arrivee.jpg"]
a13_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a13_title,"description":a13_desc,"datePublished":"2020-12-05","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a13_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Assinie Sagbadou, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART13)}, ensure_ascii=False) + '</script>\n'
a13_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART13,"Assinie Sagbadou 2020")])}
 <span class="eyebrow">Terrain · Samedi 5 décembre 2020 · Assinie</span><h1>Assinie Sagbadou (2020) : hygiène menstruelle et animation de Noël</h1>
 <p class="lead">Le matin, une sensibilisation pour les filles et les femmes. L'après-midi, une fête de Noël pour les enfants du village.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/assinie-2020-sensibilisation.jpg" alt="Des jeunes filles en t-shirt rose, assises en cercle sur une terrasse, écoutent une animatrice de Happy Mum's" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>La séance de sensibilisation du matin.</figcaption></figure>
 <article class="legal">
  <p>Le 5 décembre 2020, Happy Mum's a organisé une journée d'activités à <b>Assinie Sagbadou</b>. Au programme : une sensibilisation à la gestion de l'hygiène menstruelle en milieu rural, puis une animation festive pour Noël.</p>
  <p>L'objectif : rendre l'information sur la santé menstruelle accessible aux jeunes filles et aux femmes, tout en offrant aux enfants du village un moment de détente et de fête.</p>
  <h2>Informer sur l'hygiène menstruelle</h2>
  <p>La matinée a réuni des jeunes filles, des femmes et des membres de la communauté. Les échanges ont porté sur les bons gestes d'hygiène pendant les règles, l'utilisation des protections hygiéniques, l'hygiène personnelle, et les mythes et idées reçues autour des règles.</p>
  <p>Les participantes ont posé leurs questions, exprimé leurs préoccupations et partagé leurs expériences, dans un cadre d'écoute. Ces discussions ont rappelé combien une information fiable aide à mieux comprendre ses règles et à préserver son bien-être.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/assinie-2020-preparation.jpg" alt="Des membres de l'équipe, certaines avec un bonnet de Noël, préparent les kits au milieu des serviettes hygiéniques et des savons" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>La préparation des kits.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/assinie-2020-coffre.jpg" alt="Une membre de l'équipe à côté d'un coffre de voiture rempli de sacs, de seaux et de paquets" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Le chargement, avant le départ.</figcaption></figure>
  </div>
  <h2>Des kits hygiéniques pour les participantes</h2>
  <p>Après la sensibilisation, les participantes ont reçu des kits hygiéniques, avec notamment des serviettes, du savon et d'autres produits essentiels. Le but : faciliter l'accès aux produits nécessaires pour vivre ses règles plus dignement et plus sereinement.</p>
  <h2>Noël pour les enfants du village</h2>
  <p>L'après-midi, place à l'animation de Noël pour les enfants : jeux, activités récréatives, performances culturelles et moments de partage. Un goûter leur a été offert, dans une ambiance festive, avec les familles et les membres de la communauté.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/assinie-2020-jeux.jpg" alt="Des enfants jouent aux chaises musicales sur le sable, sous les regards amusés des familles" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Les chaises musicales, un grand moment de l'après-midi.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/assinie-2020-distribution.jpg" alt="Une membre de l'équipe distribue le goûter à une foule d'enfants assis sous un arbre" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Le goûter offert aux enfants.</figcaption></figure>
  </div>
  <h2>Une journée pour toute la communauté</h2>
  <p>À Assinie Sagbadou, Happy Mum's a réuni sensibilisation, accès aux produits d'hygiène et loisirs pour les enfants. Cette journée reflète notre approche : associer éducation, prévention et actions de proximité pour améliorer les conditions de vie des filles, des femmes et des enfants.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/assinie-2020-arrivee.jpg" alt="Une membre de l'équipe pose devant les grandes lettres « I love Assinie » à l'entrée de la ville" loading="lazy" width="1600" height="1067" style="aspect-ratio:3/2"><figcaption>Arrivée à Assinie.</figcaption></figure>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART13, "Assinie Sagbadou, décembre 2020 · ONG Happy Mum's", a13_desc, a13_body, nav=False, extra_head=a13_ld, og_image="assets/img/assinie-2020-sensibilisation.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Assinie Sagbadou 2020",url_of(ART13))])


# ------------------------------------------------------------------ ARTICLE : BE HAPPY & SMILES 2021
ART14 = "actualite-club-lecture-be-happy-smiles-2021.html"
a14_title = "Be Happy & Smiles (2021) : un club de lecture pour éveiller le goût de lire et révéler les talents des enfants"
a14_desc = "En juillet et août 2021, Happy Mum's et l'association Give Smiles ont mené la phase pilote du club de lecture Be Happy & Smiles à l'orphelinat Le Bon Berger de Bouaké, avec 10 apprenants."
a14_imgs = ["bhs-2021-lecture.jpg","bhs-2021-animation.jpg","bhs-2021-enfants.jpg","bhs-2021-repas.jpg","bhs-2021-groupe.jpg"]
a14_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a14_title,"description":a14_desc,"datePublished":"2021-08-31","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a14_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Orphelinat Le Bon Berger, Bouaké, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART14)}, ensure_ascii=False) + '</script>\n'
a14_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART14,"Be Happy & Smiles 2021")])}
 <span class="eyebrow">Éducation · Juillet – août 2021 · Bouaké</span><h1>Be Happy &amp; Smiles (2021) : un club de lecture pour éveiller le goût de lire</h1>
 <p class="lead">Deux mois de lecture, de créativité et de talents révélés à l'orphelinat Le Bon Berger, avec l'association Give Smiles.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/bhs-2021-lecture.jpg" alt="Des enfants feuillettent des albums illustrés autour d'une table" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Un atelier de lecture au club Be Happy &amp; Smiles.</figcaption></figure>
 <article class="legal">
  <p>En juillet et août 2021, Happy Mum's et l'association <b>Give Smiles</b> ont lancé la phase expérimentale du club de lecture <b>« Be Happy &amp; Smiles »</b> à l'orphelinat Le Bon Berger, à Bouaké.</p>
  <p>Pendant les vacances scolaires, ce club a offert aux enfants un cadre éducatif et récréatif pour découvrir la lecture, développer leur créativité et exprimer leurs talents.</p>
  <h2>Deux mois de lecture et de créativité</h2>
  <p>Pendant ces deux mois, les dix apprenants ont participé à des animations autour de la lecture et de l'expression artistique. Histoires, échanges et activités créatives les ont encouragés à développer leur imagination, à partager leurs idées et à prendre confiance en eux.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/bhs-2021-animation.jpg" alt="Un animateur bénévole montre un livre aux enfants assis autour de la table, devant une petite bibliothèque" loading="lazy" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Un animateur bénévole avec les enfants.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/bhs-2021-enfants.jpg" alt="Les apprenants en t-shirts blancs assortis posent devant un mur décoré" loading="lazy" width="576" height="577" style="aspect-ratio:1"><figcaption>Les apprenants le jour de la fête de clôture.</figcaption></figure>
  </div>
  <h2>Une clôture sous le signe de l'expression artistique</h2>
  <p>La phase pilote s'est terminée par une fête de clôture, où les enfants ont montré ce qu'ils avaient appris. Sketches, chants, poèmes et danses : chacun a pu mettre en valeur son talent et partager le fruit de son travail avec le public.</p>
  <p>Cette fête a aussi réuni les enfants, les animateurs et les bénévoles du projet autour d'un moment convivial.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/bhs-2021-repas.jpg" alt="Les enfants partagent un repas autour d'une longue table, avec des assiettes vertes et des gobelets jaunes" loading="lazy" width="1080" height="1081" style="aspect-ratio:1;max-width:620px;margin:auto"><figcaption>Le repas partagé pendant la fête de clôture.</figcaption></figure>
  <h2>Des fournitures pour la rentrée</h2>
  <p>À l'approche de la rentrée, Happy Mum's et Give Smiles ont remis des fournitures scolaires aux dix apprenants, pour les aider à reprendre l'école avec le matériel nécessaire.</p>
  <h2>Lire, créer, grandir</h2>
  <p>Cette phase expérimentale a montré tout l'intérêt des activités éducatives et culturelles pour accompagner les enfants. Be Happy &amp; Smiles a associé lecture, créativité, expression artistique et soutien à la scolarité, et offert aux dix apprenants des vacances riches en découvertes.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/bhs-2021-groupe.jpg" alt="Les enfants, les bénévoles de Happy Mum's et de Give Smiles réunis pour une photo de groupe" loading="lazy" width="1081" height="1080" style="aspect-ratio:1;max-width:620px;margin:auto"><figcaption>Les enfants et les bénévoles de Happy Mum's et de Give Smiles.</figcaption></figure>
  <p>Merci à l'orphelinat Le Bon Berger pour son accueil, et aux bénévoles dont l'engagement a rendu ce projet possible.</p>
  <ul class="legal-facts">
   <li><b>Organisations porteuses :</b> ONG Happy Mum's et association Give Smiles</li>
   <li><b>Lieu :</b> orphelinat Le Bon Berger, Bouaké</li>
   <li><b>Période :</b> juillet – août 2021</li>
   <li><b>Bénéficiaires :</b> 10 apprenants</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actualite-club-lecture-leboloucha-bouake-2025.html">Le club de lecture Lebôloucha</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART14, "Club de lecture Be Happy & Smiles, Bouaké 2021 · ONG Happy Mum's", a14_desc, a14_body, nav=False, extra_head=a14_ld, og_image="assets/img/bhs-2021-lecture.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Be Happy & Smiles 2021",url_of(ART14))])


# ------------------------------------------------------------------ ARTICLE : DEBRIMOU 2021
ART15 = "actualite-debrimou-dabou-2021.html"
a15_title = "Debrimou (2021) : sensibilisation à l'hygiène menstruelle et prévention des grossesses précoces"
a15_desc = "Le 17 avril 2021, Happy Mum's a sensibilisé 98 jeunes filles à Debrimou, dans la région de Dabou, à l'hygiène menstruelle et à la prévention des grossesses précoces, et leur a remis 98 kits hygiéniques."
a15_imgs = ["debrimou-2021-groupe.jpg","debrimou-2021-echange.jpg","debrimou-2021-cercle.jpg","debrimou-2021-kits.jpg","debrimou-2021-animatrices.jpg"]
a15_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a15_title,"description":a15_desc,"datePublished":"2021-04-17","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a15_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Debrimou, Dabou, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART15)}, ensure_ascii=False) + '</script>\n'
a15_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART15,"Debrimou 2021")])}
 <span class="eyebrow">Terrain · Samedi 17 avril 2021 · Dabou</span><h1>Debrimou (2021) : hygiène menstruelle et prévention des grossesses précoces</h1>
 <p class="lead">98 jeunes filles sensibilisées, et 98 kits hygiéniques remis à la fin de la séance.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/debrimou-2021-groupe.jpg" alt="Les jeunes filles de Debrimou lèvent leurs kits Happy Mum's devant la banderole « J'ai droit à une hygiène menstruelle saine »" width="1280" height="960" style="aspect-ratio:4/3"><figcaption>Les participantes et leurs kits, devant la banderole de la campagne.</figcaption></figure>
 <article class="legal">
  <p>Le 17 avril 2021, Happy Mum's a organisé une campagne de sensibilisation à <b>Debrimou</b>, dans la région de Dabou, autour de deux sujets : la gestion de l'hygiène menstruelle et la prévention des grossesses précoces.</p>
  <p>L'objectif : renforcer les connaissances des jeunes filles sur leur santé menstruelle et reproductive, et leur offrir un espace pour parler de sujets encore souvent entourés de tabous.</p>
  <h2>98 jeunes filles sensibilisées</h2>
  <p>La campagne a réuni <b>98 jeunes filles</b>, autour des bons gestes d'hygiène pendant les règles et de la prévention des grossesses non désirées.</p>
  <p>Les participantes ont posé leurs questions, partagé leurs préoccupations et raconté leurs expériences. Les discussions ont aussi porté sur les risques des grossesses précoces, et sur l'importance d'une information fiable pour prendre des décisions éclairées sur sa santé.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/debrimou-2021-echange.jpg" alt="Deux animatrices de Happy Mum's échangent avec des jeunes filles assises en cercle" loading="lazy" width="1280" height="960" style="aspect-ratio:4/3"><figcaption>Les échanges en petit groupe.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/debrimou-2021-cercle.jpg" alt="Des jeunes filles souriantes discutent, assises en cercle sur des chaises bleues" loading="lazy" width="1280" height="960" style="aspect-ratio:4/3"><figcaption>Un espace pour poser ses questions librement.</figcaption></figure>
  </div>
  <h2>98 kits hygiéniques</h2>
  <p>À la fin de la séance, chaque participante a reçu un kit hygiénique pour l'aider à gérer ses règles et prendre soin de son hygiène. Chaque kit contenait :</p>
  <ul>
   <li>trois paquets de serviettes hygiéniques ;</li>
   <li>un sachet de poudre à laver ;</li>
   <li>un sachet d'eau de Javel, pour l'entretien des serviettes réutilisables ;</li>
   <li>une brosse à dents ;</li>
   <li>un sachet de dentifrice ;</li>
   <li>un paquet de cotons-tiges.</li>
  </ul>
  <p>Cette distribution a complété les échanges par une aide concrète, avec des produits essentiels à l'hygiène de tous les jours.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/debrimou-2021-kits.jpg" alt="Les bénévoles de Happy Mum's assemblent les kits au milieu des serviettes et des produits d'hygiène" loading="lazy" width="1280" height="960" style="aspect-ratio:4/3"><figcaption>L'équipe assemble les kits sur place.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/debrimou-2021-animatrices.jpg" alt="Deux animatrices de Happy Mum's, documents en main, devant les participantes et les kits" loading="lazy" width="960" height="1280" style="aspect-ratio:3/4"><figcaption>Les animatrices pendant la séance.</figcaption></figure>
  </div>
  <h2>L'information au plus près des filles</h2>
  <p>Avec cette campagne, Happy Mum's a poursuivi ses actions de proximité pour la santé menstruelle et reproductive des adolescentes. Elle rappelle l'importance d'espaces accessibles, où les jeunes filles peuvent s'informer, poser leurs questions et mieux comprendre leur corps et leur santé.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> 17 avril 2021</li>
   <li><b>Localité :</b> Debrimou, région de Dabou</li>
   <li><b>Bénéficiaires :</b> 98 jeunes filles</li>
   <li><b>Thèmes :</b> hygiène menstruelle et prévention des grossesses précoces</li>
   <li><b>Action complémentaire :</b> distribution de 98 kits hygiéniques</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART15, "Debrimou (Dabou), avril 2021 · ONG Happy Mum's", a15_desc, a15_body, nav=False, extra_head=a15_ld, og_image="assets/img/debrimou-2021-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Debrimou 2021",url_of(ART15))])


# ------------------------------------------------------------------ ARTICLE : DJIMINIKOFFIKRO 2020
ART16 = "actualite-djiminikoffikro-adiake-2020.html"
a16_title = "Djiminikoffikro (2020) : sensibilisation à l'hygiène menstruelle et bien-être des filles et des femmes"
a16_desc = "Le dimanche 11 octobre 2020, Happy Mum's a mené à Djiminikoffikro, région d'Adiaké, une sensibilisation à l'hygiène menstruelle, une séance de sport avec Sport Fit et une distribution de kits hygiéniques."
a16_imgs = ["djimini-2020-groupe.jpg","djimini-2020-sensibilisation.jpg","djimini-2020-sportfit.jpg","djimini-2020-kits.jpg"]
a16_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a16_title,"description":a16_desc,"datePublished":"2020-10-11","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a16_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Djiminikoffikro, Adiaké, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART16)}, ensure_ascii=False) + '</script>\n'
a16_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART16,"Djiminikoffikro 2020")])}
 <span class="eyebrow">Terrain · Dimanche 11 octobre 2020 · Adiaké</span><h1>Djiminikoffikro (2020) : hygiène menstruelle et bien-être des filles et des femmes</h1>
 <p class="lead">Une sensibilisation, une séance de sport avec Sport Fit et des kits hygiéniques pour les participantes.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/djimini-2020-groupe.jpg" alt="Les participantes de Djiminikoffikro, en t-shirts roses, lèvent leurs kits Happy Mum's avec l'équipe accroupie au premier rang" width="1080" height="810" style="aspect-ratio:4/3"><figcaption>Les participantes et l'équipe de Happy Mum's à Djiminikoffikro.</figcaption></figure>
 <article class="legal">
  <p>Le dimanche 11 octobre 2020, Happy Mum's a organisé une campagne de sensibilisation à la gestion de l'hygiène menstruelle à <b>Djiminikoffikro</b>, dans la région d'Adiaké.</p>
  <p>Cette intervention faisait partie de nos actions pour rendre l'information sur la santé menstruelle accessible aux filles et aux femmes en milieu rural, où le manque de produits d'hygiène et les tabous compliquent souvent la gestion des règles.</p>
  <h2>Informer et déconstruire les idées reçues</h2>
  <p>La journée a été rythmée par des échanges ouverts avec les jeunes filles et les femmes du village : les bons gestes d'hygiène pendant les règles, la bonne utilisation des serviettes hygiéniques et l'importance de l'hygiène personnelle.</p>
  <p>Plusieurs mythes et idées fausses sur les règles ont aussi été abordés, pour mieux comprendre le cycle menstruel et faire reculer les préjugés. Les participantes ont pu poser leurs questions, exprimer leurs préoccupations et recevoir des conseils pratiques.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/djimini-2020-sensibilisation.jpg" alt="Une animatrice de Happy Mum's parle à un groupe de filles et de femmes assises sous un arbre" loading="lazy" width="1080" height="810" style="aspect-ratio:4/3"><figcaption>La séance de sensibilisation sous les arbres.</figcaption></figure>
  <h2>Le sport au service du bien-être</h2>
  <p>En complément, une séance d'activité physique a été organisée avec l'équipe de <b>Sport Fit</b>. Elle a montré les bienfaits du mouvement, encouragé un mode de vie actif, et rappelé la place de l'activité physique dans le bien-être, y compris pendant les règles.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/djimini-2020-sportfit.jpg" alt="Trois coachs de Sport Fit posent devant la banderole de la campagne" loading="lazy" width="1080" height="810" style="aspect-ratio:4/3"><figcaption>L'équipe de Sport Fit devant la banderole de la campagne.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/djimini-2020-kits.jpg" alt="Des jeunes filles montrent leurs kits Happy Mum's, avec deux membres de l'équipe accroupies devant elles" loading="lazy" width="1080" height="810" style="aspect-ratio:4/3"><figcaption>La remise des kits.</figcaption></figure>
  </div>
  <h2>Des kits hygiéniques</h2>
  <p>À la fin de la rencontre, les participantes ont reçu des kits hygiéniques, avec notamment des serviettes, du savon et d'autres produits essentiels. Le but : faciliter l'accès aux produits nécessaires pour vivre ses règles plus sainement et plus dignement, là où les ressources sont souvent limitées.</p>
  <h2>Éducation et bien-être, ensemble</h2>
  <p>À Djiminikoffikro, Happy Mum's a réuni sensibilisation, activité physique et produits d'hygiène pour répondre à plusieurs besoins à la fois. Cette action reflète notre approche de proximité, qui place l'éducation menstruelle, l'accès à l'information et le bien-être des filles et des femmes au cœur de nos interventions.</p>
  <p>Merci à <b>Always</b>, partenaire de cette journée, et à l'équipe de <b>Sport Fit</b>.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> dimanche 11 octobre 2020</li>
   <li><b>Localité :</b> Djiminikoffikro, région d'Adiaké</li>
   <li><b>Thème principal :</b> gestion de l'hygiène menstruelle</li>
   <li><b>Activité complémentaire :</b> séance de sport avec Sport Fit</li>
   <li><b>Action de soutien :</b> distribution de kits hygiéniques</li>
   <li><b>Partenaires :</b> Always et Sport Fit</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART16, "Djiminikoffikro (Adiaké), octobre 2020 · ONG Happy Mum's", a16_desc, a16_body, nav=False, extra_head=a16_ld, og_image="assets/img/djimini-2020-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Djiminikoffikro 2020",url_of(ART16))])


# ------------------------------------------------------------------ ARTICLE : GBAGBAM 2021
ART17 = "actualite-gbagbam-divo-2021.html"
a17_title = "Gbagbam (2021) : sensibilisation à l'hygiène menstruelle et prévention des grossesses précoces"
a17_desc = "Le samedi 8 mai 2021, Happy Mum's a mené une sensibilisation à Gbagbam, à environ 60 km de Divo : hygiène menstruelle, prévention des grossesses précoces et échanges avec des jeunes filles mères."
a17_imgs = ["gbagbam-2021-groupe.jpg","gbagbam-2021-echange.jpg","gbagbam-2021-kits.jpg"]
a17_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a17_title,"description":a17_desc,"datePublished":"2021-05-08","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a17_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Gbagbam, Divo, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART17)}, ensure_ascii=False) + '</script>\n'
a17_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART17,"Gbagbam 2021")])}
 <span class="eyebrow">Terrain · Samedi 8 mai 2021 · Divo</span><h1>Gbagbam (2021) : hygiène menstruelle et prévention des grossesses précoces</h1>
 <p class="lead">Une sensibilisation pour les jeunes filles, et un temps d'écoute avec les jeunes filles mères du village.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/gbagbam-2021-groupe.jpg" alt="Les participantes de Gbagbam montrent leurs kits Happy Mum's devant un bâtiment" width="1280" height="960" style="aspect-ratio:4/3"><figcaption>Les participantes de Gbagbam et leurs kits.</figcaption></figure>
 <article class="legal">
  <p>Le samedi 8 mai 2021, Happy Mum's a organisé une campagne de sensibilisation à <b>Gbagbam</b>, un village situé à environ 60 km de Divo, autour de la gestion de l'hygiène menstruelle et de la prévention des grossesses précoces.</p>
  <p>Cette intervention faisait partie de nos actions en milieu rural pour aider les jeunes filles à accéder à une information fiable sur leur santé menstruelle et reproductive.</p>
  <h2>Informer les jeunes filles sur leur santé</h2>
  <p>L'objectif : renforcer les connaissances des participantes sur les règles, les bons gestes d'hygiène et les enjeux des grossesses précoces. Nous avons accordé une attention particulière à l'accès à l'information en milieu rural, où il est souvent difficile pour les adolescentes d'obtenir des réponses fiables sur leur corps et leur santé.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/gbagbam-2021-echange.jpg" alt="Une animatrice lit un document devant des jeunes filles et des femmes assises sous un préau" loading="lazy" width="1280" height="960" style="aspect-ratio:4/3"><figcaption>La séance de sensibilisation sous le préau.</figcaption></figure>
  <h2>Un temps d'échange avec les jeunes filles mères</h2>
  <p>La rencontre a aussi permis d'échanger avec des jeunes filles mères de la communauté. Ces discussions ont offert un espace d'écoute et de partage sur leurs expériences, leur quotidien et les difficultés qu'elles rencontrent.</p>
  <p>Les échanges ont rappelé combien l'accompagnement, la solidarité et le soutien de la communauté comptent pour les jeunes mères.</p>
  <figure class="pl-fig" style="margin:30px auto;max-width:720px"><img src="assets/img/gbagbam-2021-kits.jpg" alt="Une membre de l'équipe Happy Mum's pose avec deux participantes et leurs kits devant la banderole « J'ai droit à une hygiène menstruelle saine »" loading="lazy" width="1280" height="960" style="aspect-ratio:4/3"><figcaption>Devant la banderole « J'ai droit à une hygiène menstruelle saine ».</figcaption></figure>
  <h2>L'information, quel que soit le lieu de vie</h2>
  <p>À Gbagbam, Happy Mum's a poursuivi son engagement pour l'éducation à la santé menstruelle et reproductive, la prévention des grossesses précoces et la prise en compte des réalités des jeunes filles mères. Cette action rappelle qu'il faut rapprocher la sensibilisation des communautés rurales, pour que chaque jeune fille ait accès à une information adaptée, où qu'elle vive.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> samedi 8 mai 2021</li>
   <li><b>Localité :</b> Gbagbam, à environ 60 km de Divo</li>
   <li><b>Thèmes :</b> hygiène menstruelle et prévention des grossesses précoces</li>
   <li><b>Public :</b> jeunes filles et jeunes filles mères</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART17, "Gbagbam (Divo), mai 2021 · ONG Happy Mum's", a17_desc, a17_body, nav=False, extra_head=a17_ld, og_image="assets/img/gbagbam-2021-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Gbagbam 2021",url_of(ART17))])

# ------------------------------------------------------------------ ARTICLE : GLISSIMISSI 2019
ART18 = "actualite-glissimissi-arbre-de-noel-2019.html"
a18_title = "GLISSIMISSI (2019) : un arbre de Noël sous le signe de la culture et de l'épanouissement des enfants en pays Dida"
a18_desc = "En décembre 2019, Happy Mum's a organisé GLISSIMISSI, un arbre de Noël pour 120 enfants du village de Tabou, en pays Dida : sept ateliers, une présentation au chef du village et des cadeaux."
a18_imgs = ["glissimissi-2019-groupe.jpg","glissimissi-2019-danse.jpg","glissimissi-2019-chef.jpg","glissimissi-2019-coloriage.jpg","glissimissi-2019-cadeaux.jpg","glissimissi-2019-sachets.jpg","glissimissi-2019-preparation.jpg","glissimissi-2019-monitrices.jpg"]
a18_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a18_title,"description":a18_desc,"datePublished":"2019-12","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a18_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Tabou, pays Dida, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART18)}, ensure_ascii=False) + '</script>\n'
a18_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART18,"GLISSIMISSI 2019")])}
 <span class="eyebrow">Enfance · Décembre 2019 · Pays Dida</span><h1>GLISSIMISSI (2019) : un arbre de Noël pour la culture et l'épanouissement des enfants</h1>
 <p class="lead">120 enfants du village de Tabou, sept ateliers, et une fête partagée avec toute la communauté.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/glissimissi-2019-groupe.jpg" alt="Une centaine d'enfants souriants en t-shirts orange et bleus, réunis avec les monitrices pour une photo de groupe" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>Les enfants et les monitrices de GLISSIMISSI.</figcaption></figure>
 <article class="legal">
  <p>En décembre 2019, Happy Mum's a organisé <b>GLISSIMISSI</b>, un arbre de Noël pour les enfants du village de <b>Tabou</b>, en pays Dida. <b>120 enfants</b> ont profité d'une journée festive et éducative, faite d'activités ludiques, créatives et culturelles.</p>
  <p>Au-delà de la fête, la journée voulait favoriser l'épanouissement des enfants, éveiller leur créativité et valoriser les liens communautaires et les traditions culturelles.</p>
  <h2>Sept ateliers pour apprendre et s'exprimer</h2>
  <ul>
   <li><b>Coloriage :</b> explorer les couleurs et laisser parler son imagination.</li>
   <li><b>Théâtre :</b> des exercices et de petites scènes pour s'exprimer et prendre confiance en soi.</li>
   <li><b>Savoir-vivre :</b> le respect, la politesse et les bonnes manières dans la vie en communauté.</li>
   <li><b>Chant :</b> un moment d'expression musicale et de partage.</li>
   <li><b>Lecture :</b> découvrir des histoires et prendre goût à la lecture.</li>
   <li><b>Danse :</b> s'exprimer par le mouvement et le rythme.</li>
   <li><b>Tam-tam parleur :</b> une initiation aux traditions orales et aux instruments traditionnels.</li>
  </ul>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/glissimissi-2019-danse.jpg" alt="Les enfants en t-shirts orange dansent et frappent dans leurs mains, entourés des habitants" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>La danse, sous les arbres du village.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/glissimissi-2019-coloriage.jpg" alt="Deux coloriages d'enfants en tenue traditionnelle ivoirienne, posés sur une natte" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>L'atelier coloriage.</figcaption></figure>
  </div>
  <h2>Une fête qui met les enfants à l'honneur</h2>
  <p>La journée s'est terminée par la présentation des activités au chef du village, puis par une distribution de cadeaux aux enfants. Un moment pour valoriser ce qu'ils avaient réalisé, et partager les temps forts de la journée avec la communauté.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/glissimissi-2019-chef.jpg" alt="Un notable du village salue les enfants en t-shirts orange" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>La présentation des activités au chef du village.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/glissimissi-2019-cadeaux.jpg" alt="Des dizaines de cadeaux emballés au pied d'un sapin de Noël décoré, dans le village" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>Les cadeaux au pied du sapin.</figcaption></figure>
  </div>
  <h2>Derrière la fête</h2>
  <p>Avant le jour J, il a fallu tout préparer : les sachets de friandises, les cadeaux et les ateliers.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/glissimissi-2019-sachets.jpg" alt="Des jeunes remplissent des sachets de bonbons autour d'une table" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>La préparation des sachets de friandises.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/glissimissi-2019-preparation.jpg" alt="Deux membres de l'équipe trient des biscuits et des friandises sur une table" loading="lazy" width="1192" height="1600" style="aspect-ratio:1192/1600"><figcaption>Le tri des goûters.</figcaption></figure>
  </div>
  <h2>Apprendre en s'amusant</h2>
  <p>Avec GLISSIMISSI, Happy Mum's a proposé un Noël qui associe divertissement, apprentissage, expression artistique et découverte culturelle. Cette journée montre l'importance que l'ONG accorde à l'éducation non formelle, à la créativité des enfants et au patrimoine culturel local.</p>
  <figure class="pl-fig" style="margin:30px auto;max-width:460px"><img src="assets/img/glissimissi-2019-monitrices.jpg" alt="Deux monitrices en pagne kita et foulard assortis posent sur une terrasse" loading="lazy" width="1192" height="1600" style="aspect-ratio:1192/1600"><figcaption>Deux monitrices de la journée.</figcaption></figure>
  <p>Merci aux habitants du village et aux monitrices mobilisées pour leur contribution à cette journée.</p>
  <ul class="legal-facts">
   <li><b>Initiative :</b> GLISSIMISSI</li>
   <li><b>Période :</b> décembre 2019</li>
   <li><b>Localité :</b> village de Tabou, en pays Dida</li>
   <li><b>Bénéficiaires :</b> 120 enfants</li>
   <li><b>Activités :</b> sept ateliers éducatifs, artistiques et culturels</li>
   <li><b>Temps fort :</b> présentation au chef du village et distribution de cadeaux</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART18, "GLISSIMISSI, arbre de Noël 2019 · ONG Happy Mum's", a18_desc, a18_body, nav=False, extra_head=a18_ld, og_image="assets/img/glissimissi-2019-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("GLISSIMISSI 2019",url_of(ART18))])


# ------------------------------------------------------------------ ARTICLE : GOLIKRO 2021
ART19 = "actualite-golikro-bouake-2021.html"
a19_title = "Golikro (2021) : sensibilisation à l'hygiène menstruelle et à la santé reproductive"
a19_desc = "Le 16 octobre 2021, Happy Mum's a organisé une campagne de sensibilisation à Golikro, à environ 4 km de Bouaké : hygiène menstruelle, santé reproductive, échanges avec le personnel soignant et kits hygiéniques."
a19_imgs = ["golikro-2021-groupe.jpg","golikro-2021-echange.jpg","golikro-2021-discussion.jpg","golikro-2021-kits.jpg"]
a19_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a19_title,"description":a19_desc,"datePublished":"2021-10-16","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a19_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Golikro, Bouaké, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART19)}, ensure_ascii=False) + '</script>\n'
a19_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART19,"Golikro 2021")])}
 <span class="eyebrow">Terrain · 16 octobre 2021 · Bouaké</span><h1>Golikro (2021) : hygiène menstruelle et santé reproductive</h1>
 <p class="lead">Une campagne pour les jeunes filles d'un village à environ 4 km du centre de Bouaké.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/golikro-2021-groupe.jpg" alt="Une grande assemblée de femmes, de jeunes filles et d'enfants assis sous un manguier à Golikro" width="960" height="720" style="aspect-ratio:4/3"><figcaption>Le rassemblement sous le manguier du village.</figcaption></figure>
 <article class="legal">
  <p>Le 16 octobre 2021, Happy Mum's a mené une campagne de sensibilisation à <b>Golikro</b>, un village situé à environ 4 km du centre-ville de Bouaké, dans le cadre de ses actions pour la santé menstruelle et reproductive des jeunes filles.</p>
  <p>Cette initiative a permis de renforcer les connaissances des adolescentes sur la gestion de l'hygiène menstruelle, tout en abordant des questions essentielles liées à leur santé reproductive.</p>
  <h2>Informer et donner la parole</h2>
  <p>Les jeunes filles ont pu échanger sur leurs préoccupations, leurs questions et les difficultés qu'elles rencontrent pendant leurs règles.</p>
  <p>Les animatrices et animateurs ont partagé des conseils pratiques sur l'hygiène personnelle et les bons gestes pendant les règles, dans un cadre propice à l'écoute et à l'expression.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/golikro-2021-echange.jpg" alt="Une animatrice en pagne lit un document devant des jeunes filles assises sous une tente" loading="lazy" width="720" height="960" style="aspect-ratio:3/4"><figcaption>Un temps d'échange sous la tente.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/golikro-2021-discussion.jpg" alt="Une femme montre une serviette hygiénique à un groupe de femmes et de jeunes filles assises en cercle" loading="lazy" width="720" height="960" style="aspect-ratio:3/4"><figcaption>Discussion en petit groupe autour des protections.</figcaption></figure>
  </div>
  <h2>Rapprocher les jeunes filles des professionnels de santé</h2>
  <p>Un temps d'échange avec le personnel soignant de la localité a aussi eu lieu, pour faciliter le dialogue entre les adolescentes et les professionnels de santé.</p>
  <p>L'idée : encourager le recours aux services de santé locaux et améliorer l'accès des jeunes filles à des informations fiables sur leur santé reproductive.</p>
  <h2>Des kits hygiéniques</h2>
  <p>Des kits hygiéniques ont été distribués aux participantes. Ils contenaient des serviettes hygiéniques, du savon et d'autres produits utiles pour accompagner les jeunes filles pendant leurs règles.</p>
  <figure class="pl-fig" style="margin:30px auto;max-width:460px"><img src="assets/img/golikro-2021-kits.jpg" alt="Des membres de l'équipe remplissent des sacs Happy Mum's avec des savons et des produits d'hygiène" loading="lazy" width="720" height="960" style="aspect-ratio:3/4"><figcaption>La préparation des kits dans les sacs Happy Mum's.</figcaption></figure>
  <h2>Le droit à l'information et à la dignité menstruelle</h2>
  <p>Avec cette initiative, Happy Mum's voulait rappeler qu'une hygiène menstruelle adéquate et une information fiable sur le corps et la santé comptent pour le bien-être et l'autonomie des jeunes filles.</p>
  <p>Cette action s'inscrivait dans notre volonté de lutter contre les tabous autour des règles et de rapprocher l'éducation à la santé des communautés rurales.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> 16 octobre 2021</li>
   <li><b>Localité :</b> Golikro, à environ 4 km du centre-ville de Bouaké</li>
   <li><b>Thèmes :</b> hygiène menstruelle et santé reproductive</li>
   <li><b>Public :</b> adolescentes et jeunes filles</li>
   <li><b>Activités :</b> échanges, conseils pratiques, rencontre avec le personnel soignant, kits hygiéniques</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART19, "Golikro (Bouaké), octobre 2021 · ONG Happy Mum's", a19_desc, a19_body, nav=False, extra_head=a19_ld, og_image="assets/img/golikro-2021-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Golikro 2021",url_of(ART19))])


# ------------------------------------------------------------------ ARTICLE : GRAND-LAHOU 2023
ART20 = "actualite-grand-lahou-2023.html"
a20_title = "Grand-Lahou (2023) : sensibilisation à la dignité menstruelle et lutte contre la stigmatisation"
a20_desc = "Le 17 juin 2023, Happy Mum's était à Grand-Lahou pour parler de précarité menstruelle, de dignité et de stigmatisation, avec les filles et les femmes de la communauté."
a20_imgs = ["grand-lahou-2023-groupe.jpg","grand-lahou-2023-cercle.jpg","grand-lahou-2023-femmes.jpg","grand-lahou-2023-kits.jpg"]
a20_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a20_title,"description":a20_desc,"datePublished":"2023-06-17","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a20_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Grand-Lahou, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART20)}, ensure_ascii=False) + '</script>\n'
a20_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART20,"Grand-Lahou 2023")])}
 <span class="eyebrow">Terrain · 17 juin 2023 · Grand-Lahou</span><h1>Grand-Lahou (2023) : dignité menstruelle et lutte contre la stigmatisation</h1>
 <p class="lead">La précarité menstruelle, ce n'est pas seulement le manque de serviettes. C'est aussi le silence, les idées reçues et la honte.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/grand-lahou-2023-groupe.jpg" alt="Une cinquantaine de jeunes filles lèvent leurs sacs Happy Mum's devant la banderole de la journée" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Les participantes et leurs sacs Happy Mum's, devant la banderole de la journée.</figcaption></figure>
 <article class="legal">
  <p>Le 17 juin 2023, à <b>Grand-Lahou</b>, Happy Mum's s'est penchée sur la précarité menstruelle et sur ce qu'elle change dans la vie des filles et des femmes.</p>
  <p>Car la précarité menstruelle ne se résume pas au manque de protections hygiéniques. Elle passe aussi par le manque d'information, les idées reçues, la stigmatisation et les discriminations autour des règles.</p>
  <h2>Comprendre la précarité menstruelle</h2>
  <p>Les règles sont un phénomène naturel, et pourtant elles restent pour beaucoup une source de honte et d'exclusion. Quand une fille n'a pas accès à des produits d'hygiène ni à des toilettes adaptées, elle peut manquer l'école ou renoncer à ses activités du quotidien.</p>
  <p>Le silence sur les douleurs de règles, le manque de soutien de la famille et de l'entourage, et certaines pratiques d'hygiène inadaptées rendent les choses encore plus difficiles.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/grand-lahou-2023-cercle.jpg" alt="Une animatrice en t-shirt Happy Mum's échange avec des jeunes filles assises en cercle sur l'herbe" loading="lazy" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Un atelier en cercle, à l'ombre.</figcaption></figure>
  <p>La dignité menstruelle, c'est donc plus que des serviettes disponibles. C'est aussi une information fiable, des infrastructures adaptées et un environnement qui respecte les droits et la santé des filles et des femmes.</p>
  <h2>L'éducation, levier de changement</h2>
  <p>L'éducation menstruelle aide à déconstruire les mythes, à réduire la stigmatisation et à mieux comprendre son corps et son cycle.</p>
  <p>Elle doit aussi associer les garçons, les familles et les communautés, pour faire évoluer les regards et permettre de parler des règles sans honte ni discrimination.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/grand-lahou-2023-femmes.jpg" alt="Des femmes, certaines avec leur bébé, tiennent leurs sacs Happy Mum's devant la banderole" loading="lazy" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Les femmes de la communauté étaient aussi présentes.</figcaption></figure>
  <h2>Une dignité menstruelle pour toutes</h2>
  <p>Sensibilisations, ateliers éducatifs, distributions de produits hygiéniques : c'est avec ces actions que Happy Mum's lutte contre la précarité menstruelle en Côte d'Ivoire.</p>
  <figure class="pl-fig" style="margin:30px auto;max-width:460px"><img src="assets/img/grand-lahou-2023-kits.jpg" alt="Deux membres de l'équipe Happy Mum's remplissent des sacs avec du savon, du dentifrice et des brosses à dents" loading="lazy" width="901" height="1600" style="aspect-ratio:901/1600"><figcaption>La préparation des sacs avant la distribution.</figcaption></figure>
  <p>L'intervention de Grand-Lahou va dans ce sens : informer, prévenir la stigmatisation et défendre les droits des filles et des femmes.</p>
  <p>Notre but : que la dignité menstruelle soit une réalité pour toutes, quelle que soit leur situation sociale ou l'endroit où elles vivent.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> 17 juin 2023</li>
   <li><b>Localité :</b> Grand-Lahou</li>
   <li><b>Thèmes :</b> précarité et dignité menstruelles, lutte contre la stigmatisation</li>
   <li><b>Public :</b> jeunes filles et femmes de la communauté</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART20, "Grand-Lahou, juin 2023 · ONG Happy Mum's", a20_desc, a20_body, nav=False, extra_head=a20_ld, og_image="assets/img/grand-lahou-2023-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Grand-Lahou 2023",url_of(ART20))])


# ------------------------------------------------------------------ ARTICLE : HAPPY CHRISTMAS 2021
ART21 = "actualite-happy-christmas-2021.html"
a21_title = "Happy Christmas 2021 : une première édition placée sous le signe du partage et de la joie"
a21_desc = "Le samedi 4 décembre 2021, Happy Mum's a organisé la première édition de Happy Christmas à Koumassi Campement, à Abidjan : une centaine de jouets offerts aux enfants du quartier."
a21_imgs = ["happy-christmas-2021-cadeaux.jpg","happy-christmas-2021-mere-noel.jpg","happy-christmas-2021-enfants.jpg"]
a21_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a21_title,"description":a21_desc,"datePublished":"2021-12-04","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a21_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Koumassi Campement, Abidjan, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART21)}, ensure_ascii=False) + '</script>\n'
a21_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART21,"Happy Christmas 2021")])}
 <span class="eyebrow">Enfance · Samedi 4 décembre 2021 · Abidjan</span><h1>Happy Christmas 2021 : une première édition sous le signe du partage et de la joie</h1>
 <p class="lead">Une centaine de jouets pour les enfants de Koumassi Campement, à l'approche des fêtes.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin:0 auto 40px;max-width:560px"><img src="assets/img/happy-christmas-2021-cadeaux.jpg" alt="Des enfants en t-shirts « Joyeux Noël » lèvent leurs cadeaux autour de la Mère Noël, à côté d'un sapin décoré" width="867" height="1156" style="aspect-ratio:867/1156"><figcaption>Les cadeaux levés bien haut, avec la Mère Noël.</figcaption></figure>
 <article class="legal">
  <p>Le samedi 4 décembre 2021, Happy Mum's a organisé la première édition de <b>Happy Christmas</b> à <b>Koumassi Campement</b>, un quartier populaire d'Abidjan. Le but : offrir aux enfants du quartier un moment de joie avant les fêtes, avec une distribution de cadeaux de Noël.</p>
  <p>Pour cette première édition, nous nous étions fixé un défi : offrir <b>une centaine de jouets</b>. Grâce à la mobilisation des partenaires et des bénévoles, l'objectif a été atteint.</p>
  <h2>Une journée de fête</h2>
  <p>Danses, moments de convivialité et photos avec la Mère Noël ont rythmé la journée. Mais le temps fort, celui que tous les enfants attendaient, c'était la distribution des cadeaux.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/happy-christmas-2021-mere-noel.jpg" alt="La Mère Noël danse avec de jeunes enfants sous une tente décorée de ballons" loading="lazy" width="1024" height="501" style="aspect-ratio:1024/501"><figcaption>La Mère Noël au milieu des enfants.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/happy-christmas-2021-enfants.jpg" alt="Des dizaines d'enfants assis sous une tente bleue attendent la distribution" loading="lazy" width="1024" height="501" style="aspect-ratio:1024/501"><figcaption>Les enfants du quartier, réunis sous la tente.</figcaption></figure>
  </div>
  <h2>Des souvenirs heureux</h2>
  <p>La joie des enfants en recevant leurs jouets restera le souvenir de cette première édition. Au-delà des cadeaux, Happy Christmas leur a offert un moment d'attention, de fête et de partage.</p>
  <h2>Merci</h2>
  <p>Happy Mum's remercie toutes les personnes qui ont contribué à cette journée, par leurs dons, leur soutien logistique ou leur engagement bénévole. Grâce à elles, cette première édition a vu le jour et les enfants ont vécu un moment inoubliable.</p>
  <ul class="legal-facts">
   <li><b>Initiative :</b> Happy Christmas, première édition</li>
   <li><b>Date :</b> samedi 4 décembre 2021</li>
   <li><b>Lieu :</b> Koumassi Campement, Abidjan</li>
   <li><b>Objectif atteint :</b> une centaine de jouets offerts</li>
   <li><b>Au programme :</b> danses, photos avec la Mère Noël, distribution de cadeaux</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART21, "Happy Christmas 2021, Koumassi · ONG Happy Mum's", a21_desc, a21_body, nav=False, extra_head=a21_ld, og_image="assets/img/happy-christmas-2021-cadeaux.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Happy Christmas 2021",url_of(ART21))])


# ------------------------------------------------------------------ ARTICLE : JIDE 2021
ART22 = "actualite-jide-pompiers-bouake-2021.html"
a22_title = "JIDE 2021 : une visite éducative à la caserne des pompiers de Bouaké"
a22_desc = "Le 20 novembre 2021, pour la Journée internationale des droits de l'enfant, Happy Mum's a emmené les enfants du Groupe scolaire La Maison de Bambi et de l'Orphelinat Le Bon Berger à la caserne des sapeurs-pompiers de Bouaké."
a22_imgs = ["jide-2021-groupe.jpg","jide-2021-ambulance.jpg","jide-2021-droits.jpg","jide-2021-mains.jpg","jide-2021-fresque.jpg"]
a22_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a22_title,"description":a22_desc,"datePublished":"2021-11-20","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a22_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Bouaké, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART22)}, ensure_ascii=False) + '</script>\n'
a22_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART22,"JIDE 2021")])}
 <span class="eyebrow">Enfance · 20 novembre 2021 · Bouaké</span><h1>JIDE 2021 : une visite éducative à la caserne des pompiers de Bouaké</h1>
 <p class="lead">Fêter les droits de l'enfant en découvrant ceux qui protègent et qui secourent.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/jide-2021-groupe.jpg" alt="Une vingtaine d'enfants en t-shirts bleus attendent dans la cour de la caserne" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>Les enfants à leur arrivée à la caserne.</figcaption></figure>
 <article class="legal">
  <p>Le 20 novembre 2021, pour la <b>Journée internationale des droits de l'enfant (JIDE)</b>, Happy Mum's a organisé une visite éducative à la <b>caserne des sapeurs-pompiers de Bouaké</b>, pour les enfants du <b>Groupe scolaire La Maison de Bambi</b> et de l'<b>Orphelinat Le Bon Berger</b>.</p>
  <p>L'idée : célébrer les droits de l'enfant, tout en aidant les enfants à comprendre le rôle des services de secours et les grands principes de prévention et de sécurité.</p>
  <h2>À la découverte du métier de sapeur-pompier</h2>
  <p>Accueillis par les sapeurs-pompiers, les enfants ont découvert leurs différentes missions. Ils ont appris que les pompiers ne font pas qu'éteindre des incendies : ils interviennent aussi sur les accidents de la route et dans bien d'autres opérations de secours.</p>
  <h2>Les véhicules et les équipements</h2>
  <p>La visite s'est poursuivie avec les véhicules, les lances et le matériel utilisés en intervention. Des démonstrations ont montré aux enfants comment les pompiers se préparent avant de partir en mission. Curiosité, admiration… et beaucoup de questions sur ce métier.</p>
  <figure class="pl-fig" style="margin:30px auto;max-width:460px"><img src="assets/img/jide-2021-ambulance.jpg" alt="Des enfants regardent l'intérieur d'une ambulance des sapeurs-pompiers, où se tient un pompier en uniforme" loading="lazy" width="1200" height="1600" style="aspect-ratio:3/4"><figcaption>La découverte de l'intérieur d'une ambulance.</figcaption></figure>
  <h2>Les bons réflexes en cas d'urgence</h2>
  <p>Les échanges ont aussi porté sur ce qu'il faut faire face à un incendie ou à un accident : garder son calme, reconnaître une situation dangereuse et connaître les numéros d'urgence.</p>
  <h2>Le droit à la sécurité et à la protection</h2>
  <p>Avec cette activité, Happy Mum's a voulu rappeler que le droit à la sécurité et à la protection fait partie des droits fondamentaux de chaque enfant. Découvrir les services de secours, c'était une façon concrète et pratique de parler de ces droits.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/jide-2021-droits.jpg" alt="Des enfants, le visage peint en bleu, tiennent des pancartes sur leurs droits : aller à l'école, avoir un nom, être protégé de la violence" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>« J'ai le droit d'aller à l'école », « J'ai le droit d'être protégé de la violence et de l'exploitation »…</figcaption></figure>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/jide-2021-mains.jpg" alt="Des enfants gantés posent leurs mains peintes sur un grand panneau noir" loading="lazy" width="1235" height="1600" style="aspect-ratio:1235/1600"><figcaption>Chacun laisse l'empreinte de sa main.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/jide-2021-fresque.jpg" alt="Panneau couvert d'empreintes de mains bleues, avec l'inscription « Journée mondiale de l'enfance Bouaké 2021 »" loading="lazy" width="1200" height="1600" style="aspect-ratio:3/4"><figcaption>La fresque terminée.</figcaption></figure>
  </div>
  <p>Cette visite a offert aux enfants une expérience instructive et enrichissante : la découverte d'un métier essentiel, et des connaissances utiles pour leur sécurité au quotidien.</p>
  <p>Merci à <b>Give Smiles</b> et à l'<b>UNICEF</b>, partenaires de cette journée, ainsi qu'aux sapeurs-pompiers de Bouaké pour leur accueil.</p>
  <ul class="legal-facts">
   <li><b>Occasion :</b> Journée internationale des droits de l'enfant (JIDE)</li>
   <li><b>Date :</b> 20 novembre 2021</li>
   <li><b>Lieu :</b> caserne des sapeurs-pompiers de Bouaké</li>
   <li><b>Enfants :</b> Groupe scolaire La Maison de Bambi et Orphelinat Le Bon Berger</li>
   <li><b>Thèmes :</b> droits de l'enfant, prévention, sécurité, réflexes en cas d'urgence</li>
   <li><b>Partenaires :</b> Give Smiles et l'UNICEF</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART22, "JIDE 2021, caserne des pompiers de Bouaké · ONG Happy Mum's", a22_desc, a22_body, nav=False, extra_head=a22_ld, og_image="assets/img/jide-2021-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("JIDE 2021",url_of(ART22))])


# ------------------------------------------------------------------ ARTICLE : JIDE 2020
ART23 = "actualite-jide-medias-hotellerie-bouake-2020.html"
a23_title = "JIDE 2020 à Bouaké : une journée de découverte au cœur des médias et de l'hôtellerie"
a23_desc = "Pour la Journée internationale des droits de l'enfant 2020, Happy Mum's a fait découvrir aux enfants du Groupe scolaire La Maison de Bambi la radio, la télévision et l'hôtellerie, à Bouaké."
a23_imgs = ["jide-2020-akwaba.jpg","jide-2020-radio.jpg","jide-2020-rti.jpg","jide-2020-rti-accueil.jpg","jide-2020-statue.jpg","jide-2020-hotel-visite.jpg"]
a23_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a23_title,"description":a23_desc,"datePublished":"2020-11","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a23_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Bouaké, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART23)}, ensure_ascii=False) + '</script>\n'
a23_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART23,"JIDE 2020")])}
 <span class="eyebrow">Enfance · Novembre 2020 · Bouaké</span><h1>JIDE 2020 à Bouaké : une journée au cœur des médias et de l'hôtellerie</h1>
 <p class="lead">Une radio, une télévision, un hôtel… et une tortue de 23 ans.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/jide-2020-akwaba.jpg" alt="Les enfants en t-shirts et casquettes Happy Mum's devant le mur « Akwaba à l'Hôtel monAfrik »" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>« Akwaba à l'Hôtel monAfrik ».</figcaption></figure>
 <article class="legal">
  <p>Pour la <b>Journée internationale des droits de l'enfant (JIDE) 2020</b>, Happy Mum's a organisé une journée de découverte pour les enfants du <b>Groupe scolaire La Maison de Bambi</b>, à Bouaké.</p>
  <p>L'objectif : célébrer les droits de l'enfant avec des activités éducatives et ludiques, et ouvrir de nouveaux horizons aux enfants en leur faisant découvrir des métiers et des lieux de travail.</p>
  <h2>À la découverte des médias</h2>
  <p>La matinée a commencé chez <b>Radio Media Plus</b>, où les enfants ont découvert le fonctionnement d'une station de radio. Accueillis par l'équipe, ils ont été initiés aux métiers de journaliste et d'animateur, et aux étapes de la production radio.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/jide-2020-radio.jpg" alt="Les enfants dans les locaux de Radio Media + CI, 103 FM Bouaké" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Chez Radio Media + CI, 103 FM Bouaké.</figcaption></figure>
  <p>La découverte s'est poursuivie à <b>RTI Bouaké</b>, avec Tata Éloise comme guide. Les enfants ont rencontré le directeur, des journalistes, des animateurs et des cadreurs, qui leur ont présenté leurs métiers et raconté leur parcours. La visite d'un plateau de tournage leur a montré les coulisses de la production audiovisuelle.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/jide-2020-rti.jpg" alt="Les enfants et une accompagnatrice devant le logo de la RTI" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Devant la RTI.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/jide-2020-rti-accueil.jpg" alt="Une petite fille en casquette rose derrière le comptoir d'accueil de RTI Bouaké" loading="lazy" width="1600" height="899" style="aspect-ratio:1600/899"><figcaption>À l'accueil de RTI Bouaké.</figcaption></figure>
  </div>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/jide-2020-statue.jpg" alt="Les enfants posent avec un homme devant une statue de joueurs de tambour" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Photo de groupe pendant la journée.</figcaption></figure>
  <h2>Une immersion dans l'hôtellerie</h2>
  <p>L'après-midi, direction le <b>Monafrik Hôtel</b>, pour découvrir un tout autre univers professionnel : l'hôtellerie.</p>
  <p>Le moment qui a le plus marqué les enfants ? La rencontre avec <b>Caroline</b>, une tortue de 23 ans, qui les a émerveillés.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/jide-2020-hotel-visite.jpg" alt="Une femme en robe blanche présente l'hôtel aux enfants, dans un jardin devant un bungalow" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>La visite de l'hôtel.</figcaption></figure>
  <h2>Apprendre autrement</h2>
  <p>Avec cette journée, Happy Mum's a voulu offrir aux enfants une autre façon d'apprendre : découvrir, observer et échanger avec des professionnels.</p>
  <p>Cette JIDE a rappelé l'importance du droit à l'éducation, à la culture, aux loisirs et à l'épanouissement. Les enfants ont exploré des lieux nouveaux et découvert des métiers qui feront peut-être naître des vocations.</p>
  <h2>Merci</h2>
  <p>Happy Mum's remercie la Fondation Dr Moussoh, le Groupe scolaire La Maison de Bambi, Radio Media Plus CI Bouaké, RTI Bouaké et le Monafrik Hôtel Bouaké pour leur contribution à cette journée.</p>
  <ul class="legal-facts">
   <li><b>Occasion :</b> Journée internationale des droits de l'enfant (JIDE) 2020</li>
   <li><b>Lieu :</b> Bouaké</li>
   <li><b>Enfants :</b> Groupe scolaire La Maison de Bambi</li>
   <li><b>Étapes :</b> Radio Media Plus, RTI Bouaké, Monafrik Hôtel</li>
   <li><b>Avec le soutien de :</b> Fondation Dr Moussoh</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART23, "JIDE 2020, médias et hôtellerie à Bouaké · ONG Happy Mum's", a23_desc, a23_body, nav=False, extra_head=a23_ld, og_image="assets/img/jide-2020-akwaba.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("JIDE 2020",url_of(ART23))])


# ------------------------------------------------------------------ ARTICLE : KAGBOLODOUGOU 2022
ART24 = "actualite-kagbolodougou-2022.html"
a24_title = "Kagbolodougou (2022) : une campagne de sensibilisation à l'hygiène menstruelle auprès de plus de 500 jeunes filles"
a24_desc = "Le 15 octobre 2022, Happy Mum's a sensibilisé plus de 500 jeunes filles de Kagbolodougou à l'hygiène menstruelle, avec le personnel de santé (vaccination Octobre Rose) et l'équipe éducative. Kits hygiéniques pour toutes."
a24_imgs = ["kagbolo-2022-kits.jpg","kagbolo-2022-rassemblement.jpg","kagbolo-2022-cycle.jpg","kagbolo-2022-classe.jpg","kagbolo-2022-ecole.jpg"]
a24_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a24_title,"description":a24_desc,"datePublished":"2022-10-15","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a24_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Kagbolodougou, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART24)}, ensure_ascii=False) + '</script>\n'
a24_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART24,"Kagbolodougou 2022")])}
 <span class="eyebrow">Terrain · 15 octobre 2022 · Kagbolodougou</span><h1>Kagbolodougou (2022) : plus de 500 jeunes filles sensibilisées à l'hygiène menstruelle</h1>
 <p class="lead">Une journée avec le personnel de santé et l'équipe éducative, en plein Octobre Rose.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/kagbolo-2022-kits.jpg" alt="Des dizaines d'élèves en uniforme bleu et blanc posent avec leurs sacs Happy Mum's dans la cour de l'école" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Les participantes et leurs kits Happy Mum's.</figcaption></figure>
 <article class="legal">
  <p>Le 15 octobre 2022, Happy Mum's a organisé une campagne de sensibilisation à la gestion de l'hygiène menstruelle à <b>Kagbolodougou</b>. <b>Plus de 500 jeunes filles</b> y ont pris part : la preuve que la santé menstruelle compte pour toute la communauté.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/kagbolo-2022-rassemblement.jpg" alt="Des centaines d'élèves en uniforme rassemblées dans la cour, assises sur des chaises blanches" loading="lazy" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Le rassemblement dans la cour.</figcaption></figure>
  <h2>La santé des femmes au programme</h2>
  <p>Le personnel de santé s'est impliqué dans la sensibilisation et a mené une campagne de <b>vaccination contre le cancer du col de l'utérus</b>, dans le cadre d'Octobre Rose.</p>
  <p>Cette présence a permis de parler plus largement de santé féminine et de prévention avec les jeunes filles.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/kagbolo-2022-cycle.jpg" alt="Une soignante en blouse rose trace au tableau une frise des jours du cycle menstruel, entourée d'adultes" loading="lazy" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Au tableau, la frise des jours du cycle.</figcaption></figure>
  <h2>L'équipe éducative, pour la suite</h2>
  <p>Le personnel éducatif a joué un rôle important. Son encadrement a facilité les échanges avec les participantes et le bon déroulement des activités.</p>
  <p>À la fin de la campagne, les membres de l'équipe éducative se sont engagés à <b>poursuivre la sensibilisation après le départ de l'ONG</b>, notamment sur l'hygiène menstruelle et la prévention des grossesses précoces.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/kagbolo-2022-classe.jpg" alt="Une animatrice Happy Mum's devant le tableau d'une classe pleine, des élèves lèvent la main" loading="lazy" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Les questions fusent en classe.</figcaption></figure>
  <h2>Des kits pour toutes</h2>
  <p>La journée s'est poursuivie avec des échanges et la remise de kits hygiéniques à toutes les participantes. Une action de plus pour lutter contre la précarité menstruelle et améliorer l'accès des jeunes filles à l'information et aux produits d'hygiène, surtout en milieu rural.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/kagbolo-2022-ecole.jpg" alt="Une membre de l'équipe Happy Mum's, le bras levé, pose avec des écolières devant le panneau de l'école" loading="lazy" width="1600" height="901" style="aspect-ratio:1600/901"><figcaption>Devant l'école, avant le départ.</figcaption></figure>
  <p>Avec cette campagne, Happy Mum's réaffirme son engagement pour la dignité menstruelle, la santé des adolescentes et l'éducation à la santé sexuelle et reproductive.</p>
  <h2>Merci</h2>
  <p>Merci à la communauté de Kagbolodougou, au personnel de santé et à l'équipe éducative pour leur accueil, leur mobilisation et leur contribution à cette journée.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> 15 octobre 2022</li>
   <li><b>Localité :</b> Kagbolodougou</li>
   <li><b>Participantes :</b> plus de 500 jeunes filles</li>
   <li><b>Thèmes :</b> hygiène menstruelle, santé féminine, prévention des grossesses précoces</li>
   <li><b>Avec :</b> le personnel de santé (vaccination contre le cancer du col de l'utérus, Octobre Rose) et l'équipe éducative</li>
   <li><b>Distribution :</b> kits hygiéniques pour toutes les participantes</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART24, "Kagbolodougou, octobre 2022 · ONG Happy Mum's", a24_desc, a24_body, nav=False, extra_head=a24_ld, og_image="assets/img/kagbolo-2022-kits.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Kagbolodougou 2022",url_of(ART24))])


# ------------------------------------------------------------------ ARTICLE : KOUASSI-KOUASSIKRO 2021
ART25 = "actualite-kouassi-kouassikro-2021.html"
a25_title = "Kouassi-Kouassikro (2021) : une journée de sensibilisation à la gestion de l'hygiène menstruelle"
a25_desc = "Le samedi 20 février 2021, Happy Mum's a sensibilisé les jeunes filles et les femmes de Kouassi-Kouassikro à l'hygiène menstruelle et a remis 211 kits hygiéniques."
a25_imgs = ["kkro-2021-groupe.jpg","kkro-2021-demo.jpg","kkro-2021-participante.jpg","kkro-2021-kits.jpg","kkro-2021-banderole.jpg","kkro-2021-tshirt.jpg"]
a25_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a25_title,"description":a25_desc,"datePublished":"2021-02-20","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a25_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Kouassi-Kouassikro, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART25)}, ensure_ascii=False) + '</script>\n'
a25_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART25,"Kouassi-Kouassikro 2021")])}
 <span class="eyebrow">Terrain · Samedi 20 février 2021 · Kouassi-Kouassikro</span><h1>Kouassi-Kouassikro (2021) : une journée pour parler d'hygiène menstruelle</h1>
 <p class="lead">Des échanges pour lever les tabous, et 211 kits hygiéniques remis aux participantes.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/kkro-2021-groupe.jpg" alt="Des jeunes filles et des femmes posent avec leurs sacs Happy Mum's et des seaux devant la banderole de la journée" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Les participantes et leurs kits, devant la banderole de la journée.</figcaption></figure>
 <article class="legal">
  <p>Le samedi 20 février 2021, Happy Mum's a organisé une journée de sensibilisation à la gestion de l'hygiène menstruelle dans la commune de <b>Kouassi-Kouassikro</b>. Le but : informer les jeunes filles et les femmes sur les bons gestes pendant les règles, et faire reculer les tabous et les idées reçues qui entourent encore les menstruations, surtout en milieu rural.</p>
  <h2>Informer et libérer la parole</h2>
  <p>Sessions de sensibilisation et échanges se sont succédé autour de plusieurs thèmes : l'hygiène personnelle pendant les règles, les différentes façons de gérer ses menstruations, et les croyances liées au cycle.</p>
  <p>Les intervenants ont aussi donné des conseils pratiques : comment utiliser une serviette hygiénique, bien se laver les mains, entretenir les protections réutilisables. Les participantes ont pu poser leurs questions et raconter leur expérience, dans un cadre fait pour écouter et apprendre.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/kkro-2021-demo.jpg" alt="Une animatrice montre une culotte et une serviette hygiénique à une participante, sous une tente" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Démonstration : comment placer une serviette.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/kkro-2021-participante.jpg" alt="Une participante s'entraîne à placer une serviette hygiénique devant les autres" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>À une participante d'essayer.</figcaption></figure>
  </div>
  <h2>211 kits hygiéniques distribués</h2>
  <p>À la fin des échanges, <b>211 kits hygiéniques</b> ont été remis aux participantes. Au total :</p>
  <ul>
   <li>633 serviettes hygiéniques ;</li>
   <li>211 savons ;</li>
   <li>211 sachets d'eau de Javel ;</li>
   <li>211 sachets de poudre à laver ;</li>
   <li>62 préservatifs, pour sensibiliser à la santé sexuelle et reproductive et à la prévention des infections sexuellement transmissibles et des grossesses non désirées.</li>
  </ul>
  <p>Ces produits devaient aider les participantes à gérer leur hygiène menstruelle, en complément de ce qu'elles avaient appris pendant la journée.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/kkro-2021-kits.jpg" alt="Des dizaines de sacs Happy Mum's remplis, posés au sol devant une porte verte" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Les kits, prêts à être distribués.</figcaption></figure>
  <h2>Toute une communauté mobilisée</h2>
  <p>Les participantes ont pu parler librement d'un sujet encore souvent passé sous silence. Les autorités locales, les bénévoles et les intervenants ont contribué au bon déroulement de la journée et à la mobilisation de la communauté.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/kkro-2021-banderole.jpg" alt="Une membre de l'équipe Happy Mum's sourit devant la banderole « Je suis une jeune fille, j'ai droit à une hygiène menstruelle saine »" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Le thème de la journée.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/kkro-2021-tshirt.jpg" alt="Dos d'un t-shirt noir imprimé « Je suis une jeune fille, j'ai droit à une hygiène menstruelle saine »" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Le même message, sur les t-shirts de l'équipe.</figcaption></figure>
  </div>
  <p>Avec cette action à Kouassi-Kouassikro, Happy Mum's poursuit son engagement contre la précarité menstruelle, pour que les jeunes filles et les femmes aient accès à une information fiable, à des ressources adaptées et à une meilleure prise en compte de leur santé.</p>
  <h2>Merci</h2>
  <p>Merci aux autorités locales de Kouassi-Kouassikro, aux bénévoles, aux intervenants et à toutes les personnes qui ont contribué à cette journée.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> samedi 20 février 2021</li>
   <li><b>Lieu :</b> commune de Kouassi-Kouassikro</li>
   <li><b>Public :</b> jeunes filles et femmes</li>
   <li><b>Thème :</b> « Je suis une jeune fille, j'ai droit à une hygiène menstruelle saine »</li>
   <li><b>Distribution :</b> 211 kits (633 serviettes, 211 savons, 211 sachets d'eau de Javel, 211 sachets de poudre à laver, 62 préservatifs)</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART25, "Kouassi-Kouassikro, février 2021 · ONG Happy Mum's", a25_desc, a25_body, nav=False, extra_head=a25_ld, og_image="assets/img/kkro-2021-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Kouassi-Kouassikro 2021",url_of(ART25))])


# ------------------------------------------------------------------ ARTICLE : OCTOBRE ROSE 2019
ART26 = "actualite-octobre-rose-plateau-2019.html"
a26_title = "Octobre Rose 2019 : « Ma santé, ma priorité, je me fais dépister du cancer du sein »"
a26_desc = "Le 26 octobre 2019, Happy Mum's et la Mairie du Plateau ont organisé une journée de sport, de sensibilisation et de dépistage du cancer du sein."
a26_imgs = ["octobre-rose-2019-sport.jpg","octobre-rose-2019-etirements.jpg","octobre-rose-2019-discours.jpg","octobre-rose-2019-depistage.jpg","octobre-rose-2019-kakemono.jpg"]
a26_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a26_title,"description":a26_desc,"datePublished":"2019-10-26","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a26_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Plateau, Abidjan, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART26)}, ensure_ascii=False) + '</script>\n'
a26_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART26,"Octobre Rose 2019")])}
 <span class="eyebrow">Santé · 26 octobre 2019 · Plateau, Abidjan</span><h1>Octobre Rose 2019 : « Ma santé, ma priorité, je me fais dépister du cancer du sein »</h1>
 <p class="lead">Du sport, des réponses de professionnels et un examen clinique des seins, avec la Mairie du Plateau.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/octobre-rose-2019-sport.jpg" alt="Des dizaines de femmes en t-shirts roses Octobre Rose, assises dans l'herbe, lèvent le poing" width="900" height="600" style="aspect-ratio:3/2"><figcaption>La séance de sport en plein air.</figcaption></figure>
 <article class="legal">
  <p>Le 26 octobre 2019, Happy Mum's et la <b>Mairie du Plateau</b> ont organisé une journée de sensibilisation et de dépistage du cancer du sein, sur le thème : <b>« Ma santé, ma priorité, je me fais dépister du cancer du sein »</b>.</p>
  <p>Organisée pour Octobre Rose, cette journée voulait mobiliser les femmes autour de la prévention, de l'importance du dépistage et de l'attention à porter à leur santé.</p>
  <h2>Le sport pour le bien-être</h2>
  <p>La journée a commencé par une séance de sport en plein air. L'occasion d'encourager les participantes à bouger régulièrement et à prendre soin de leur bien-être.</p>
  <p>Ce moment a aussi installé une ambiance conviviale avant de parler santé des seins.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/octobre-rose-2019-etirements.jpg" alt="Deux femmes en t-shirts roses font des étirements, les bras au-dessus de la tête" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Les étirements.</figcaption></figure>
  <h2>Informer pour mieux prévenir</h2>
  <p>Des professionnels de santé spécialisés dans la prise en charge du cancer du sein ont animé une session de sensibilisation : facteurs de risque, signes d'alerte et importance d'un dépistage précoce.</p>
  <p>Les participantes ont pu poser leurs questions pour mieux comprendre la maladie et les gestes de prévention.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/octobre-rose-2019-discours.jpg" alt="Une intervenante en t-shirt rose parle au micro, à côté du kakémono de la journée" loading="lazy" width="900" height="600" style="aspect-ratio:3/2"><figcaption>Une prise de parole pendant la journée.</figcaption></figure>
  <h2>Un dépistage pour les participantes</h2>
  <p>La journée s'est poursuivie avec des <b>examens cliniques des seins</b>, réalisés par des équipes médicales qualifiées. Les femmes présentes ont ainsi pu bénéficier d'une évaluation clinique : une étape importante dans le suivi de leur santé.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/octobre-rose-2019-depistage.jpg" alt="Une soignante en blouse rose et gants parle avec une participante assise sur une table d'examen" loading="lazy" width="900" height="600" style="aspect-ratio:3/2"><figcaption>Avant l'examen clinique.</figcaption></figure>
  <h2>La santé des femmes, une priorité</h2>
  <p>Avec cette journée, Happy Mum's a renforcé l'information sur le cancer du sein et encouragé les femmes à faire de la prévention et du suivi médical une priorité.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/octobre-rose-2019-kakemono.jpg" alt="Deux participantes posent de part et d'autre du kakémono Octobre Rose 2019 de Happy Mum's et de la commune du Plateau" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Le kakémono de la journée : parcours de santé, témoignages et dépistage gratuit.</figcaption></figure>
  <h2>Merci</h2>
  <p>Merci à la Mairie du Plateau pour son partenariat, ainsi qu'aux professionnels de santé et à toutes les participantes.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> 26 octobre 2019</li>
   <li><b>Lieu :</b> Plateau, Abidjan</li>
   <li><b>Partenaire :</b> Mairie du Plateau</li>
   <li><b>Thème :</b> « Ma santé, ma priorité, je me fais dépister du cancer du sein »</li>
   <li><b>Au programme :</b> sport en plein air, sensibilisation par des professionnels de santé, examens cliniques des seins</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART26, "Octobre Rose 2019 au Plateau · ONG Happy Mum's", a26_desc, a26_body, nav=False, extra_head=a26_ld, og_image="assets/img/octobre-rose-2019-sport.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Octobre Rose 2019",url_of(ART26))])

# ------------------------------------------------------------------ ARTICLE : MEET-UP 2019
ART27 = "actualite-meet-up-jeune-fille-mere-2019.html"
a27_title = "Première édition du Meet-Up Happy Mum's : l'autonomisation de la jeune fille mère au cœur des échanges"
a27_desc = "Le samedi 3 août 2019, Happy Mum's a organisé à Cocody la première édition de son Meet-Up, sur l'autonomisation de la jeune fille mère, avec LALA Meita Soumahoro et Marie-Josèphe Koutouan."
a27_imgs = ["meetup-2019-groupe.jpg","meetup-2019-panel.jpg","meetup-2019-temoignage.jpg","meetup-2019-selfie.jpg"]
a27_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a27_title,"description":a27_desc,"datePublished":"2019-08-03","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a27_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Cocody, Abidjan, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART27)}, ensure_ascii=False) + '</script>\n'
a27_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART27,"Meet-Up 2019")])}
 <span class="eyebrow">Vie de l'ONG · Samedi 3 août 2019 · Cocody</span><h1>Premier Meet-Up Happy Mum's : l'autonomisation de la jeune fille mère</h1>
 <p class="lead">Le tout premier rendez-vous de l'ONG : des témoignages, des conseils et l'envie d'aller plus loin.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/meetup-2019-groupe.jpg" alt="Une trentaine de participantes et participants posent pour un selfie de groupe dans une salle" width="874" height="345" style="aspect-ratio:874/345"><figcaption>Le selfie de groupe de la première édition.</figcaption></figure>
 <article class="legal">
  <p>Le samedi 3 août 2019, Happy Mum's a organisé à <b>Cocody</b> la première édition de son <b>Meet-Up</b>, sur le thème : <b>« L'autonomisation de la jeune fille mère »</b>.</p>
  <p>La rencontre a réuni des jeunes filles mères autour d'un même objectif : encourager leur autonomie économique et sociale, valoriser leur potentiel et leur donner des pistes concrètes pour construire leur avenir.</p>
  <h2>Des témoignages pour inspirer</h2>
  <p>Deux intervenantes, <b>LALA Meita Soumahoro</b> et <b>Marie-Josèphe Koutouan</b>, ont partagé leur expérience et leurs conseils.</p>
  <p>Elles ont parlé de persévérance, de la façon de se fixer des objectifs, et de l'entrepreneuriat comme chemin possible vers l'autonomie économique.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/meetup-2019-panel.jpg" alt="Une intervenante parle au micro devant le public, assise à côté d'une autre intervenante" loading="lazy" width="900" height="600" style="aspect-ratio:3/2"><figcaption>Les intervenantes face au public.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/meetup-2019-temoignage.jpg" alt="Une intervenante témoigne au micro" loading="lazy" width="874" height="403" style="aspect-ratio:874/403"><figcaption>Un témoignage.</figcaption></figure>
  </div>
  <p>Marie-Josèphe Koutouan, promotrice du leadership féminin, a raconté une partie de son parcours pour encourager les participantes à croire en leurs capacités, à poursuivre leurs ambitions et à tenir bon face aux difficultés.</p>
  <h2>Révéler le potentiel des jeunes filles mères</h2>
  <p>Pour Audrey Mamadou, responsable de Happy Mum's, cette première édition devait créer un espace de motivation et d'échanges autour de l'entrepreneuriat et du potentiel des jeunes femmes.</p>
  <p>L'idée : les aider à dépasser les limites que leur situation personnelle ou sociale pouvait leur imposer, et à voir de nouvelles perspectives.</p>
  <figure class="pl-fig" style="margin:30px auto;max-width:620px"><img src="assets/img/meetup-2019-selfie.jpg" alt="Un groupe de jeunes femmes souriantes en selfie" loading="lazy" width="720" height="629" style="aspect-ratio:720/629"><figcaption>Sourires de fin de rencontre.</figcaption></figure>
  <h2>Une première étape</h2>
  <p>Ce premier Meet-Up lançait une initiative appelée à se prolonger dans d'autres régions de Côte d'Ivoire, notamment en milieu rural.</p>
  <p>Happy Mum's voulait aussi étendre ses actions aux jeunes filles scolarisées confrontées à une grossesse précoce, pour les accompagner vers l'autonomie.</p>
  <p>Avec ce rendez-vous, Happy Mum's affirmait dès 2019 son engagement pour l'autonomisation des jeunes filles mères, le leadership féminin et l'accès à de nouvelles opportunités économiques et sociales.</p>
  <ul class="legal-facts">
   <li><b>Événement :</b> Meet-Up Happy Mum's, première édition</li>
   <li><b>Date :</b> samedi 3 août 2019</li>
   <li><b>Lieu :</b> Cocody, Abidjan</li>
   <li><b>Thème :</b> « L'autonomisation de la jeune fille mère »</li>
   <li><b>Intervenantes :</b> LALA Meita Soumahoro et Marie-Josèphe Koutouan</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART27, "Meet-Up 2019, autonomisation de la jeune fille mère · ONG Happy Mum's", a27_desc, a27_body, nav=False, extra_head=a27_ld, og_image="assets/img/meetup-2019-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Meet-Up 2019",url_of(ART27))])


# ------------------------------------------------------------------ ARTICLE : MONDOUKOU 2021
ART28 = "actualite-mondoukou-2021.html"
a28_title = "Mondoukou (2021) : une journée récréative et de sensibilisation à la gestion menstruelle"
a28_desc = "Le 29 mai 2021, Happy Mum's a passé une journée à l'orphelinat des filles de Mondoukou : jeux, danse, ateliers sur les règles et kits hygiéniques pour chaque participante."
a28_imgs = ["mondoukou-2021-echange.jpg","mondoukou-2021-kit.jpg","mondoukou-2021-preparation.jpg","mondoukou-2021-dons.jpg"]
a28_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a28_title,"description":a28_desc,"datePublished":"2021-05-29","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a28_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Mondoukou, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART28)}, ensure_ascii=False) + '</script>\n'
a28_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART28,"Mondoukou 2021")])}
 <span class="eyebrow">Terrain · 29 mai 2021 · Mondoukou</span><h1>Mondoukou (2021) : une journée de jeux et de sensibilisation à l'orphelinat des filles</h1>
 <p class="lead">Apprendre en s'amusant, parler des règles sans tabou, et repartir avec un kit.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/mondoukou-2021-echange.jpg" alt="Des membres de l'équipe Happy Mum's échangent avec des jeunes filles assises autour de longues tables bleues" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>Les échanges autour de la table.</figcaption></figure>
 <article class="legal">
  <p>Le 29 mai 2021, Happy Mum's a organisé une journée récréative et de sensibilisation à la gestion de l'hygiène menstruelle à l'<b>orphelinat des filles de Mondoukou</b>.</p>
  <p>L'idée : offrir aux jeunes filles un moment convivial pour apprendre et échanger, tout en renforçant leurs connaissances sur les règles et les bons gestes d'hygiène.</p>
  <h2>Apprendre en s'amusant</h2>
  <p>Jeux, ateliers de danse, activités artistiques : la journée a alterné les moments ludiques et créatifs. Dans cette ambiance détendue, les participantes ont pu s'exprimer librement, partager leurs préoccupations et poser leurs questions.</p>
  <h2>Briser les tabous</h2>
  <p>Des ateliers de sensibilisation, animés par des intervenants spécialisés, ont abordé plusieurs sujets : l'importance de l'hygiène pendant les règles, les mythes et idées reçues, et les ressources qui existent pour accompagner les jeunes filles.</p>
  <p>Objectif : leur donner des informations pratiques et les aider à mieux comprendre leur corps et leur cycle.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/mondoukou-2021-kit.jpg" alt="Une membre de l'équipe Happy Mum's présente un kit devant la banderole de la journée" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>La présentation du kit.</figcaption></figure>
  <h2>Un kit pour chaque participante</h2>
  <p>À la fin de la journée, chaque participante a reçu un kit hygiénique, avec notamment des serviettes, du savon et d'autres produits d'hygiène.</p>
  <p>Ces kits complétaient la sensibilisation, pour que les jeunes filles aient sous la main de quoi gérer leurs règles.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/mondoukou-2021-preparation.jpg" alt="Deux membres de l'équipe trient des déodorants, savons et brosses à dents pour les kits" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>La préparation des kits.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/mondoukou-2021-dons.jpg" alt="Des cartons de serviettes hygiéniques et des sacs de dons déchargés d'un minibus" loading="lazy" width="1600" height="1067" style="aspect-ratio:1600/1067"><figcaption>L'arrivée des cartons et des sacs.</figcaption></figure>
  </div>
  <p>Avec cette journée à Mondoukou, Happy Mum's a poursuivi son engagement pour la dignité menstruelle, l'accès à l'information et le bien-être des jeunes filles, en particulier celles qui vivent des situations de vulnérabilité.</p>
  <p>Merci à <b>Always</b>, partenaire de cette journée.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> 29 mai 2021</li>
   <li><b>Lieu :</b> orphelinat des filles de Mondoukou</li>
   <li><b>Au programme :</b> jeux, danse, activités artistiques, ateliers sur la santé menstruelle</li>
   <li><b>Distribution :</b> un kit hygiénique par participante</li>
   <li><b>Partenaire :</b> Always</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART28, "Mondoukou, mai 2021 · ONG Happy Mum's", a28_desc, a28_body, nav=False, extra_head=a28_ld, og_image="assets/img/mondoukou-2021-echange.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Mondoukou 2021",url_of(ART28))])


# ------------------------------------------------------------------ ARTICLE : PLATEAU CHRISTMAS WEEK 2019
ART29 = "actualite-plateau-christmas-week-2019.html"
a29_title = "Plateau Christmas Week 2019 : une semaine placée sous le signe de la fête et de la convivialité"
a29_desc = "Du 23 au 29 décembre 2019, la Plateau Christmas Week a animé l'espace Coca-Cola du bord lagunaire : un espace enfants, un marché de Noël et un lounge."
a29_imgs = ["christmas-week-2019-affiche.jpg","christmas-week-2019-espace.jpg","christmas-week-2019-jeux.jpg","christmas-week-2019-market.jpg"]
a29_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a29_title,"description":a29_desc,"datePublished":"2019-12-23","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a29_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Espace Coca-Cola, bord lagunaire, Plateau, Abidjan"},"mainEntityOfPage":url_of(ART29)}, ensure_ascii=False) + '</script>\n'
a29_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART29,"Plateau Christmas Week 2019")])}
 <span class="eyebrow">Événement · 23 au 29 décembre 2019 · Plateau, Abidjan</span><h1>Plateau Christmas Week 2019 : une semaine de fête et de convivialité</h1>
 <p class="lead">Sept jours, trois espaces : des jeux pour les enfants, un marché de Noël et un lounge, au bord de la lagune.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin:0 auto 40px;max-width:520px"><img src="assets/img/christmas-week-2019-affiche.jpg" alt="Une membre de l'équipe pose devant la grande affiche Plateau Christmas Week 2019 de l'ONG Happy Mum's" width="715" height="960" style="aspect-ratio:715/960"><figcaption>Devant l'affiche de l'événement : du 23 au 29 décembre, entrée gratuite.</figcaption></figure>
 <article class="legal">
  <p>Du 23 au 29 décembre 2019, l'<b>espace Coca-Cola</b>, sur le bord lagunaire du Plateau, a accueilli la <b>Plateau Christmas Week</b> : une semaine d'animations pour fêter la fin d'année.</p>
  <p>L'événement était organisé par Happy Mum's, sous le parrainage de M. Ehouo Jacques Gabriel, député-maire de la commune du Plateau, avec le soutien de Solibra, Coca-Cola et MTN.</p>
  <p>Trois espaces thématiques attendaient les familles et les visiteurs de tous âges, autour de la magie de Noël, de la découverte et du partage.</p>
  <h2>Plateau Christmas Kids, pour les enfants</h2>
  <p>Un espace entièrement consacré aux plus jeunes : jeux, ateliers créatifs, spectacles et animations. Temps fort : la rencontre avec le Père Noël, pour vivre pleinement l'ambiance des fêtes.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/christmas-week-2019-espace.jpg" alt="Des familles dans l'espace jeux, près d'une girafe décorative, au bord de la lagune" loading="lazy" width="960" height="720" style="aspect-ratio:4/3"><figcaption>L'espace jeux en fin de journée.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/christmas-week-2019-jeux.jpg" alt="Des enfants jouent autour d'un trampoline, sous les tours du Plateau" loading="lazy" width="960" height="720" style="aspect-ratio:4/3"><figcaption>Le trampoline, très demandé.</figcaption></figure>
  </div>
  <h2>Plateau Christmas Market, les produits locaux</h2>
  <p>Le marché de Noël réunissait des stands d'exposition-vente et de restauration. On pouvait y découvrir des produits locaux et artisanaux, trouver des idées de cadeaux et goûter des spécialités ivoiriennes et internationales.</p>
  <p>Un espace fait aussi pour se retrouver entre familles et amis.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/christmas-week-2019-market.jpg" alt="Un stand de vêtements en pagne et un mannequin, sous un abri, au marché de Noël" loading="lazy" width="960" height="720" style="aspect-ratio:4/3"><figcaption>Un stand de créations en pagne au marché.</figcaption></figure>
  <h2>Plateau Christmas Lounge, la pause détente</h2>
  <p>Pensé pour se relaxer, le lounge offrait une ambiance chaleureuse et feutrée. On s'y retrouvait autour d'une boisson chaude ou froide, en musique.</p>
  <h2>Une fête au cœur du Plateau</h2>
  <p>Pendant sept jours, la Plateau Christmas Week a fait de l'espace Coca-Cola un lieu de rencontre et de divertissement, où plusieurs générations ont fêté Noël ensemble.</p>
  <p>Au programme : des animations pour les enfants, des produits à découvrir, de quoi se restaurer et se détendre, dans une ambiance conviviale.</p>
  <p>Merci à la commune du Plateau et à son député-maire pour leur parrainage, ainsi qu'à Solibra, Coca-Cola et MTN pour leur soutien.</p>
  <ul class="legal-facts">
   <li><b>Événement :</b> Plateau Christmas Week 2019</li>
   <li><b>Dates :</b> du 23 au 29 décembre 2019</li>
   <li><b>Lieu :</b> espace Coca-Cola, bord lagunaire, Plateau</li>
   <li><b>Trois espaces :</b> Christmas Kids (jeux), Christmas Market (marché), Christmas Lounge (détente)</li>
   <li><b>Organisation :</b> ONG Happy Mum's</li>
   <li><b>Parrainage :</b> M. Ehouo Jacques Gabriel, député-maire de la commune du Plateau</li>
   <li><b>Partenaires :</b> Solibra, Coca-Cola, MTN</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actualites.html">Toutes les actualités</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART29, "Plateau Christmas Week 2019 · ONG Happy Mum's", a29_desc, a29_body, nav=False, extra_head=a29_ld, og_image="assets/img/christmas-week-2019-affiche.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Plateau Christmas Week 2019",url_of(ART29))])


# ------------------------------------------------------------------ ARTICLE : TEAM BUILDING 2022
ART30 = "actualite-team-building-2022.html"
a30_title = "Team building 2022 : trois organisations réunies autour du renforcement de leurs capacités collectives"
a30_desc = "Le samedi 26 février 2022, Happy Mum's, Give Smiles et Bénévoles en Action – Africa se sont retrouvés à l'International Paintball Club de Yopougon pour une journée de team building : « Building Strong Organizations »."
a30_imgs = ["team-building-2022-paintball.jpg","team-building-2022-lagune.jpg","team-building-2022-echange.jpg","team-building-2022-kakemono.jpg"]
a30_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a30_title,"description":a30_desc,"datePublished":"2022-02-26","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a30_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"International Paintball Club, Yopougon Km 17, Abidjan"},"mainEntityOfPage":url_of(ART30)}, ensure_ascii=False) + '</script>\n'
a30_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART30,"Team building 2022")])}
 <span class="eyebrow">Vie de l'ONG · Samedi 26 février 2022 · Yopougon</span><h1>Team building 2022 : trois organisations, une journée pour se renforcer ensemble</h1>
 <p class="lead">Happy Mum's, Give Smiles et Bénévoles en Action – Africa, autour du thème « Building Strong Organizations ».</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/team-building-2022-paintball.jpg" alt="Les participants en tenue de paintball, masques et gilets, posent ensemble" width="912" height="684" style="aspect-ratio:4/3"><figcaption>Prêts pour le paintball.</figcaption></figure>
 <article class="legal">
  <p>Le samedi 26 février 2022, les membres de Happy Mum's, de <b>Give Smiles</b> et de <b>Bénévoles en Action – Africa</b> se sont retrouvés à l'<b>International Paintball Club</b>, à Yopougon Km 17, pour une journée de team building sur le thème <b>« Building Strong Organizations »</b>.</p>
  <p>Le but : renforcer la cohésion entre les membres des trois organisations, échanger et consolider les liens entre des acteurs engagés dans le développement communautaire.</p>
  <h2>Des activités pour souder les équipes</h2>
  <p>Matchs de paintball, détente à la piscine, jeux et défis collectifs : la journée a été bien remplie.</p>
  <p>Au-delà du jeu, ces activités ont fait travailler la communication, la confiance et l'esprit d'équipe, loin du cadre habituel.</p>
  <p>Un repas partagé a ensuite prolongé ces moments d'échange.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/team-building-2022-lagune.jpg" alt="Les participants assis en cercle sur l'herbe, au bord de la lagune" loading="lazy" width="960" height="541" style="aspect-ratio:960/541"><figcaption>Les échanges au bord de la lagune.</figcaption></figure>
  <h2>Les programmes de 2022</h2>
  <p>Chaque organisation a ensuite présenté son programme pour 2022 : ses objectifs, ses projets et ses grandes orientations. De quoi mieux comprendre les priorités de chacune et repérer des occasions de travailler ensemble.</p>
  <p>À la fin des échanges, les trois organisations ont décidé de <b>multiplier les activités communes</b>, pour donner plus de portée à leurs actions, notamment pour le bien-être des jeunes filles, des femmes et des enfants.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/team-building-2022-echange.jpg" alt="Un intervenant debout s'adresse aux membres des trois organisations, assis sous les palmiers" loading="lazy" width="960" height="541" style="aspect-ratio:960/541"><figcaption>La présentation des programmes.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/team-building-2022-kakemono.jpg" alt="Une membre de Happy Mum's pose à côté du kakémono de présentation de l'ONG" loading="lazy" width="719" height="960" style="aspect-ratio:719/960"><figcaption>Le kakémono de Happy Mum's.</figcaption></figure>
  </div>
  <h2>Les bases d'une collaboration</h2>
  <p>Cette journée a resserré les liens entre les trois organisations et ouvert des pistes d'action communes.</p>
  <p>Pour Happy Mum's, c'était l'occasion de rappeler que la collaboration, la cohésion et le partage d'expériences rendent les actions plus fortes, au bénéfice des communautés.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> samedi 26 février 2022</li>
   <li><b>Lieu :</b> International Paintball Club, Yopougon Km 17</li>
   <li><b>Organisations :</b> Happy Mum's, Give Smiles, Bénévoles en Action – Africa</li>
   <li><b>Thème :</b> « Building Strong Organizations »</li>
   <li><b>Au programme :</b> paintball, piscine, jeux et défis, repas, présentation des programmes 2022</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actualites.html">Toutes les actualités</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART30, "Team building 2022 · ONG Happy Mum's", a30_desc, a30_body, nav=False, extra_head=a30_ld, og_image="assets/img/team-building-2022-paintball.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Team building 2022",url_of(ART30))])


# ------------------------------------------------------------------ ARTICLE : POUPONNIERE YOPOUGON 2021
ART31 = "actualite-pouponniere-yopougon-2021.html"
a31_title = "Visite à la pouponnière de Yopougon-Attié (2021) : une action de solidarité au profit des tout-petits"
a31_desc = "Le samedi 9 octobre 2021, Happy Mum's s'est rendue à la pouponnière de Yopougon-Attié, à Abidjan, avec les dons collectés pour les tout-petits : lait infantile, couches, produits alimentaires."
a31_imgs = ["pouponniere-yopougon-don.jpg","pouponniere-yopougon-equipe.jpg","pouponniere-yopougon-colis.jpg"]
a31_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a31_title,"description":a31_desc,"datePublished":"2021-10-09","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a31_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Pouponnière de Yopougon-Attié, Abidjan"},"mainEntityOfPage":url_of(ART31)}, ensure_ascii=False) + '</script>\n'
a31_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART31,"Pouponnière de Yopougon 2021")])}
 <span class="eyebrow">Enfance · Samedi 9 octobre 2021 · Yopougon</span><h1>Pouponnière de Yopougon-Attié (2021) : un élan de solidarité pour les tout-petits</h1>
 <p class="lead">Lait, couches, repas : un appel aux dons, puis une visite pour tout remettre.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/pouponniere-yopougon-don.jpg" alt="Une membre de la pouponnière reçoit un sac de riz des mains d'une bénévole, devant les dons posés au sol" width="960" height="720" style="aspect-ratio:4/3"><figcaption>La remise des dons à la pouponnière.</figcaption></figure>
 <article class="legal">
  <p>Le samedi 9 octobre 2021, Happy Mum's s'est rendue à la <b>pouponnière de Yopougon-Attié</b>, à Abidjan, pour une visite de solidarité et de partage.</p>
  <p>Le but : soutenir les tout-petits accueillis par la structure, en mobilisant les personnes de bonne volonté autour de leurs besoins de tous les jours.</p>
  <h2>Un appel aux dons</h2>
  <p>Avant la visite, Happy Mum's a relayé la liste des produits dont la pouponnière avait besoin pour fonctionner et pour le bien-être des enfants : alimentation, lait infantile, produits d'hygiène et couches pour chaque âge.</p>
  <p>La liste comprenait :</p>
  <ul>
   <li>Nursie 1 et 2 ;</li>
   <li>Blédilait Croissance 3 ;</li>
   <li>du lait en poudre pour le petit-déjeuner ;</li>
   <li>des yaourts pour le goûter des enfants à partir de 6 mois ;</li>
   <li>des pommes de terre ;</li>
   <li>des petits pois ;</li>
   <li>des œufs ;</li>
   <li>des céréales infantiles ;</li>
   <li>des couches jetables en tailles 3–5 kg, 5–10 kg et 9–18 kg.</li>
  </ul>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/pouponniere-yopougon-equipe.jpg" alt="Quatre femmes lèvent des boîtes de lait infantile dans la salle de la pouponnière" loading="lazy" width="720" height="960" style="aspect-ratio:3/4"><figcaption>Les boîtes de lait infantile.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/pouponniere-yopougon-colis.jpg" alt="Des cartons de lait, de céréales et des sacs de couches posés au sol" loading="lazy" width="960" height="720" style="aspect-ratio:4/3"><figcaption>Les colis prêts à être rangés.</figcaption></figure>
  </div>
  <h2>La solidarité pour la petite enfance</h2>
  <p>Avec cette action, Happy Mum's a voulu attirer l'attention sur les besoins des enfants accueillis en pouponnière et encourager chacun à participer à leur bien-être.</p>
  <p>Cette visite s'inscrit dans notre solidarité envers les enfants en situation de vulnérabilité. Elle rappelle combien la mobilisation de la communauté compte pour leur prise en charge.</p>
  <h2>Merci</h2>
  <p>Merci à toutes les personnes qui ont répondu à l'appel, et à celles qui ont proposé leur aide.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> samedi 9 octobre 2021</li>
   <li><b>Lieu :</b> pouponnière de Yopougon-Attié, Abidjan</li>
   <li><b>Dons :</b> lait infantile, produits alimentaires, céréales, couches</li>
   <li><b>Bénéficiaires :</b> les tout-petits accueillis à la pouponnière</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actualites.html">Toutes les actualités</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART31, "Pouponnière de Yopougon-Attié, octobre 2021 · ONG Happy Mum's", a31_desc, a31_body, nav=False, extra_head=a31_ld, og_image="assets/img/pouponniere-yopougon-don.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Pouponnière de Yopougon 2021",url_of(ART31))])


# ------------------------------------------------------------------ ARTICLE : IRHO LAME 2024
ART32 = "actualite-irho-lame-2024.html"
a32_title = "Irho Lamé (2024) : une mobilisation communautaire autour de la santé et de la dignité des femmes"
a32_desc = "Le 19 octobre 2024, Happy Mum's a mené une sensibilisation à Irho Lamé sur l'hygiène menstruelle, la santé féminine et la prévention du cancer, avec l'Association des anciens élèves d'Irho Lamé."
a32_imgs = ["irho-lame-2024-groupe.jpg","irho-lame-2024-cercle.jpg","irho-lame-2024-animation.jpg","irho-lame-2024-equipe.jpg"]
a32_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a32_title,"description":a32_desc,"datePublished":"2024-10-19","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a32_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Irho Lamé, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART32)}, ensure_ascii=False) + '</script>\n'
a32_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART32,"Irho Lamé 2024")])}
 <span class="eyebrow">Terrain · 19 octobre 2024 · Irho Lamé</span><h1>Irho Lamé (2024) : la communauté mobilisée pour la santé et la dignité des femmes</h1>
 <p class="lead">Une journée de sensibilisation, portée par l'Association des anciens élèves d'Irho Lamé.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/irho-lame-2024-groupe.jpg" alt="Des femmes et des jeunes filles d'Irho Lamé posent avec leurs sacs Happy Mum's, devant la banderole « Brisons les tabous »" width="960" height="720" style="aspect-ratio:4/3"><figcaption>Les participantes, derrière la banderole « Brisons les tabous ».</figcaption></figure>
 <article class="legal">
  <p>Le 19 octobre 2024, Happy Mum's a mené une activité de sensibilisation à <b>Irho Lamé</b>, avec les femmes et les jeunes filles de la communauté.</p>
  <p>Au cœur de la journée : l'hygiène menstruelle, la santé des femmes, la prévention du cancer et l'autonomisation des filles.</p>
  <h2>Une journée portée par la communauté</h2>
  <p>La réussite de cette journée doit beaucoup à l'<b>Association des anciens élèves d'Irho Lamé</b>. Elle a aidé à organiser l'activité, mobilisé les femmes et les jeunes filles, et réservé un bel accueil à l'équipe de Happy Mum's.</p>
  <p>Grâce à cette implication, les échanges se sont faits dans un cadre de confiance.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/irho-lame-2024-cercle.jpg" alt="Des dizaines de jeunes filles forment un grand cercle dans une cour" loading="lazy" width="960" height="720" style="aspect-ratio:4/3"><figcaption>Le grand cercle de la journée.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/irho-lame-2024-animation.jpg" alt="Une animatrice de Happy Mum's, le bras autour d'une participante, parle devant les autres jeunes filles" loading="lazy" width="960" height="720" style="aspect-ratio:4/3"><figcaption>Un moment d'animation.</figcaption></figure>
  </div>
  <h2>Contre les tabous</h2>
  <p>Avec cette action, Happy Mum's voulait sensibiliser la communauté à des sujets essentiels pour la santé des femmes et des filles, comme l'hygiène menstruelle et la prévention du cancer.</p>
  <p>Elle s'inscrit dans un engagement plus large pour l'éducation menstruelle, la solidarité entre femmes et l'autonomisation des filles.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/irho-lame-2024-equipe.jpg" alt="L'équipe de Happy Mum's et des membres de la communauté posent devant une maison" loading="lazy" width="960" height="720" style="aspect-ratio:4/3"><figcaption>L'équipe et la communauté d'Irho Lamé.</figcaption></figure>
  <h2>Merci</h2>
  <p>Merci à l'Association des anciens élèves d'Irho Lamé pour l'organisation, la mobilisation et l'accueil. Elle a beaucoup compté dans la réussite de cette journée.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> 19 octobre 2024</li>
   <li><b>Localité :</b> Irho Lamé</li>
   <li><b>Public :</b> femmes et jeunes filles de la communauté</li>
   <li><b>Thèmes :</b> hygiène menstruelle, santé féminine, prévention du cancer, autonomisation des filles</li>
   <li><b>Avec :</b> l'Association des anciens élèves d'Irho Lamé</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actions-terrain.html">Voir toutes nos actions terrain</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART32, "Irho Lamé, octobre 2024 · ONG Happy Mum's", a32_desc, a32_body, nav=False, extra_head=a32_ld, og_image="assets/img/irho-lame-2024-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Irho Lamé 2024",url_of(ART32))])


# ------------------------------------------------------------------ ARTICLE : HAPPY CHRISTMAS 2024
ART33 = "actualite-happy-christmas-2024.html"
a33_title = "Happy Christmas 2024 : une deuxième édition placée sous le signe du partage à Bonoua"
a33_desc = "Le 21 décembre 2024, Happy Mum's a organisé la deuxième édition de Happy Christmas à la Fondation Sara, à Bonoua : animations, repas partagé et cadeaux pour les enfants."
a33_imgs = ["happy-christmas-2024-groupe.jpg","happy-christmas-2024-cadeaux.jpg","happy-christmas-2024-fondation.jpg"]
a33_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a33_title,"description":a33_desc,"datePublished":"2024-12-21","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a33_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Fondation Sara, Bonoua, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART33)}, ensure_ascii=False) + '</script>\n'
a33_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART33,"Happy Christmas 2024")])}
 <span class="eyebrow">Enfance · 21 décembre 2024 · Bonoua</span><h1>Happy Christmas 2024 : la deuxième édition, à la Fondation Sara de Bonoua</h1>
 <p class="lead">Des animations, un repas partagé et des cadeaux, pour offrir aux enfants un vrai moment de Noël.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/happy-christmas-2024-groupe.jpg" alt="Une quarantaine d'enfants en bonnets de Père Noël et t-shirts blancs posent ensemble sous une tente" width="960" height="720" style="aspect-ratio:4/3"><figcaption>Les enfants de la Fondation Sara, en bonnets de Noël.</figcaption></figure>
 <article class="legal">
  <p>Le 21 décembre 2024, Happy Mum's a organisé la <b>deuxième édition de Happy Christmas</b> à la <b>Fondation Sara</b>, à Bonoua. Le but : offrir aux enfants un moment de joie, de convivialité et de fête avant la fin de l'année.</p>
  <p>La première édition avait eu lieu en 2021 à Koumassi Campement. <a href="actualite-happy-christmas-2021.html">Lire le récit de Happy Christmas 2021</a>.</p>
  <h2>Une journée pour les enfants</h2>
  <p>Le programme tenait en trois temps forts :</p>
  <ul>
   <li>des animations festives ;</li>
   <li>un repas partagé, dans une ambiance conviviale ;</li>
   <li>une distribution de cadeaux, pour la magie de Noël.</li>
  </ul>
  <p>Au-delà des jeux et des cadeaux, la journée voulait surtout offrir aux enfants un moment d'attention et de partage, et des souvenirs heureux.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/happy-christmas-2024-cadeaux.jpg" alt="Les enfants lèvent leurs cadeaux, ballons, jouets et poupées, entourés de l'équipe" loading="lazy" width="960" height="720" style="aspect-ratio:4/3"><figcaption>Ballons, jouets et grands sourires.</figcaption></figure>
  <h2>La solidarité au cœur de Happy Christmas</h2>
  <p>Cette journée a été possible grâce à la mobilisation de partenaires et de personnes qui voulaient contribuer au bonheur des enfants. Un appel aux dons avait été lancé en amont pour soutenir l'organisation.</p>
  <p>Avec Happy Christmas, Happy Mum's poursuit son engagement pour le bien-être des enfants : que chacun, quelle que soit sa situation, ait droit à des moments de joie.</p>
  <figure class="pl-fig" style="margin:30px auto;max-width:420px"><img src="assets/img/happy-christmas-2024-fondation.jpg" alt="Panneau « Bienvenue à la Fondation Sara » avec un cœur formé de mains colorées" loading="lazy" width="718" height="960" style="aspect-ratio:718/960"><figcaption>Bienvenue à la Fondation Sara.</figcaption></figure>
  <h2>Merci</h2>
  <p>Merci aux partenaires et à toutes les personnes qui ont contribué à cette deuxième édition.</p>
  <ul class="legal-facts">
   <li><b>Initiative :</b> Happy Christmas, deuxième édition</li>
   <li><b>Date :</b> 21 décembre 2024</li>
   <li><b>Lieu :</b> Fondation Sara, Bonoua</li>
   <li><b>Au programme :</b> animations, repas partagé, distribution de cadeaux</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actualites.html">Toutes les actualités</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART33, "Happy Christmas 2024, Bonoua · ONG Happy Mum's", a33_desc, a33_body, nav=False, extra_head=a33_ld, og_image="assets/img/happy-christmas-2024-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Happy Christmas 2024",url_of(ART33))])


# ------------------------------------------------------------------ ARTICLE : FEMINICIDES 2026
ART34 = "actualite-conference-feminicides-2026.html"
a34_title = "Féminicides en Côte d'Ivoire : Happy Mum's prend part à une conférence de presse pour interpeller sur la reconnaissance de ces crimes"
a34_desc = "Le 25 novembre 2026, Happy Mum's a participé à la conférence de presse de la Ligue Ivoirienne des Droits des Femmes et de COMFÉMINISTES CI sur les féminicides en Côte d'Ivoire."
a34_imgs = ["feminicides-2026-conference.jpg","feminicides-2026-ligue.jpg","feminicides-2026-comfeministes.jpg"]
a34_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a34_title,"description":a34_desc,"datePublished":"2026-11-25","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a34_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Abidjan, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART34)}, ensure_ascii=False) + '</script>\n'
a34_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART34,"Conférence sur les féminicides")])}
 <span class="eyebrow">Plaidoyer · 25 novembre 2026</span><h1>Féminicides en Côte d'Ivoire : Happy Mum's à la conférence de presse pour la reconnaissance de ces crimes</h1>
 <p class="lead">Reconnaissance juridique, statistiques nationales, réponse des institutions : une interpellation des pouvoirs publics.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin:0 auto 40px;max-width:520px"><img src="assets/img/feminicides-2026-conference.jpg" alt="Les intervenantes à la tribune de la conférence de presse, devant les micros, à côté du kakémono #LegiferezSurLeFeminicide" width="960" height="1280" style="aspect-ratio:3/4"><figcaption>La tribune de la conférence de presse.</figcaption></figure>
 <article class="legal">
  <p>Le 25 novembre 2026, Happy Mum's a pris part à une conférence de presse sur les féminicides en Côte d'Ivoire, organisée par la <b>Ligue Ivoirienne des Droits des Femmes</b> et la <b>Coalition des Organisations et Militantes Féministes de Côte d'Ivoire (COMFÉMINISTES CI)</b>.</p>
  <p>Happy Mum's y était représentée par <b>Kady Touré</b>.</p>
  <h2>Rendre les féminicides visibles</h2>
  <p>Les échanges ont porté sur plusieurs enjeux : la reconnaissance juridique du féminicide, sa prise en compte dans les statistiques nationales, et une réponse institutionnelle et législative à la hauteur de la gravité de ces crimes.</p>
  <p>Les organisations présentes ont insisté sur la nécessité de mieux documenter ces violences, de les faire apparaître dans les données nationales et de leur donner une vraie place dans le droit ivoirien.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/feminicides-2026-ligue.jpg" alt="Une participante pose devant le kakémono de La Ligue : « Le féminicide existe. Où est la loi qui l'encadre ? »" loading="lazy" width="960" height="1280" style="aspect-ratio:3/4"><figcaption>« Le féminicide existe. Où est la loi qui l'encadre ? »</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/feminicides-2026-comfeministes.jpg" alt="Une participante pose devant le kakémono de COMFÉMINISTES CI" loading="lazy" width="960" height="1280" style="aspect-ratio:3/4"><figcaption>Le kakémono de COMFÉMINISTES CI.</figcaption></figure>
  </div>
  <h2>Interpeller les pouvoirs publics</h2>
  <p>Cette conférence a permis d'interpeller les pouvoirs publics : les féminicides doivent être mieux pris en compte dans les politiques publiques, dans la collecte des données et dans la loi.</p>
  <p>En y participant, Happy Mum's réaffirme son engagement pour les droits des femmes et des filles et contre les violences basées sur le genre, pour une société où les violences faites aux femmes sont reconnues, documentées et combattues.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> 25 novembre 2026</li>
   <li><b>Organisateurs :</b> Ligue Ivoirienne des Droits des Femmes et COMFÉMINISTES CI</li>
   <li><b>Représentante de Happy Mum's :</b> Kady Touré</li>
   <li><b>Enjeux :</b> reconnaissance juridique du féminicide, statistiques nationales, réponse institutionnelle et législative</li>
  </ul>
  <div class="section-cta"><a class="btn" href="nous-soutenir.html">Soutenir nos actions <span class="arrow">↗</span></a><a class="btn secondary" href="actualites.html">Toutes les actualités</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART34, "Conférence de presse sur les féminicides, novembre 2026 · ONG Happy Mum's", a34_desc, a34_body, nav=False, extra_head=a34_ld, og_image="assets/img/feminicides-2026-conference.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Conférence sur les féminicides",url_of(ART34))])


# ------------------------------------------------------------------ ARTICLE : EMPOWERTALK 2025
ART35 = "actualite-empowertalk-2025.html"
a35_title = "EmpowerTalk : apprendre, s'inspirer et transmettre autrement"
a35_desc = "Le 13 novembre 2025, Happy Mum's a lancé EmpowerTalk en direct sur TikTok. Premier thème : « Apprendre sans écran : le pouvoir des histoires et comptines africaines », avec Astou Diop et Doris Mel."
a35_imgs = ["empowertalk-2025-affiche.jpg"]
a35_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a35_title,"description":a35_desc,"datePublished":"2025-11-13","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a35_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"mainEntityOfPage":url_of(ART35)}, ensure_ascii=False) + '</script>\n'
a35_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART35,"EmpowerTalk 2025")])}
 <span class="eyebrow">Médias · 13 novembre 2025 · Live TikTok</span><h1>EmpowerTalk : apprendre, s'inspirer et transmettre autrement</h1>
 <p class="lead">Un rendez-vous en direct pour parler de féminité, de dignité, de genre, d'éducation et de culture.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin:0 auto 40px;max-width:520px"><img src="assets/img/empowertalk-2025-affiche.jpg" alt="Affiche du premier EmpowerTalk en live TikTok, le 13 novembre 2025 à 20 h GMT, avec Astou Diop et Doris Mel" width="1080" height="1200" style="aspect-ratio:1080/1200"><figcaption>L'affiche du premier EmpowerTalk.</figcaption></figure>
 <article class="legal">
  <p>Le 13 novembre 2025, Happy Mum's a lancé <b>EmpowerTalk</b> : un espace d'échange, d'inspiration et de réflexion sur la féminité, la dignité, le genre, l'éducation et la culture.</p>
  <p>Pensé comme un rendez-vous régulier, EmpowerTalk donne la parole à des invitées et des invités aux parcours variés, pour partager des idées, des conseils et des réflexions sur des sujets de société.</p>
  <h2>Premier rendez-vous : apprendre sans écran</h2>
  <p>Pour ce premier live, EmpowerTalk a reçu <b>Astou Diop</b>, fondatrice de Vijana Collection, avec <b>Doris Mel</b> à la modération.</p>
  <p>Le thème : <b>« Apprendre sans écran : le pouvoir des histoires et comptines africaines »</b>.</p>
  <p>La rencontre a montré la place des histoires et des comptines africaines dans l'éducation des enfants. Elle a aussi ouvert la réflexion : comment reconnecter les plus jeunes à leur culture, éveiller leur curiosité et développer leur créativité, loin des écrans ?</p>
  <h2>Faire circuler les idées</h2>
  <p>Avec EmpowerTalk, Happy Mum's crée un lieu de dialogue sur l'éducation, la culture, les droits des femmes et l'épanouissement de chacun.</p>
  <p>Avec ces rencontres en direct, l'ONG veut valoriser les expériences, encourager la transmission des savoirs et rendre accessibles des réflexions utiles au quotidien.</p>
  <ul class="legal-facts">
   <li><b>Format :</b> live TikTok</li>
   <li><b>Date :</b> 13 novembre 2025, 20 h GMT</li>
   <li><b>Thème :</b> « Apprendre sans écran : le pouvoir des histoires et comptines africaines »</li>
   <li><b>Invitée :</b> Astou Diop, fondatrice de Vijana Collection</li>
   <li><b>Modératrice :</b> Doris Mel</li>
  </ul>
  <div class="section-cta"><a class="btn" href="on-explique.html">Voir aussi ON EXPLIQUE <span class="arrow">↗</span></a><a class="btn secondary" href="actualites.html">Toutes les actualités</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART35, "EmpowerTalk, novembre 2025 · ONG Happy Mum's", a35_desc, a35_body, nav=False, extra_head=a35_ld, og_image="assets/img/empowertalk-2025-affiche.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("EmpowerTalk 2025",url_of(ART35))])


# ------------------------------------------------------------------ INTERNATIONAL
ART36 = "international-consultation-jeunes-francophonie-2026.html"
a36_title = "Notre présidente à la Consultation des jeunes en amont du XXᵉ Sommet de la Francophonie"
a36_desc = "Les 1er et 2 octobre 2026, la présidente de Happy Mum's a participé à Lomé à la Consultation des jeunes organisée par le RIJF en amont du XXᵉ Sommet de la Francophonie."
a36_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a36_title,"description":a36_desc,"datePublished":"2026-10-01","inLanguage":"fr","image":[SITE+"/assets/img/lome-2026-pupitre.jpg",SITE+"/assets/img/lome-2026-scene.jpg",SITE+"/assets/img/lome-2026-rijf.jpg",SITE+"/assets/img/lome-2026-groupe.jpg"],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Lomé, Togo"},"mainEntityOfPage":url_of(ART36)}, ensure_ascii=False) + '</script>\n'
a36_body = f"""<section class="ph"><div class="container">{crumbs([("international.html","International"),(ART36,"Consultation des jeunes, Lomé 2026")])}
 <span class="eyebrow">International · 1er et 2 octobre 2026 · Lomé, Togo</span><h1>Notre présidente à la Consultation des jeunes en amont du XXᵉ Sommet de la Francophonie</h1>
 <p class="lead">Deux jours d'échanges entre jeunes de l'espace francophone, sur le thème « Réinvestir dans la paix pour une prospérité partagée et une stabilité durable ».</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin:0 auto 40px;max-width:520px"><img src="assets/img/lome-2026-pupitre.jpg" alt="La présidente de Happy Mum's au pupitre, devant l'écran de la Consultation des jeunes en amont du XXᵉ Sommet de la Francophonie" width="900" height="1600" style="aspect-ratio:900/1600"><figcaption>Au pupitre de la Consultation des jeunes, à Lomé.</figcaption></figure>
 <article class="legal">
  <p>Les 1er et 2 octobre 2026, la présidente de Happy Mum's a participé à la <b>Consultation des jeunes</b> organisée à <b>Lomé</b>, au Togo, en amont du <b>XXᵉ Sommet de la Francophonie</b>. Cette rencontre, à l'initiative du <b>Réseau international de la jeunesse de la Francophonie (RIJF)</b>, a réuni des jeunes de tout l'espace francophone autour d'un enjeu central : « Réinvestir dans la paix pour une prospérité partagée et une stabilité durable ».</p>
  <h2>Porter la voix des jeunes et les réalités du terrain</h2>
  <p>Pendant deux jours, les participants ont partagé leurs réalités, leurs expériences et leurs propositions face aux défis de leur génération.</p>
  <p>Forte de son expérience de terrain à la tête de Happy Mum's, la présidente a pris part aux réflexions sur plusieurs grands enjeux : la paix, l'emploi et l'employabilité, les opportunités économiques, la participation citoyenne et la place des jeunes dans les instances de décision.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/lome-2026-scene.jpg" alt="La présidente de Happy Mum's sur scène aux côtés d'un participant qui lit au micro" loading="lazy" width="1600" height="1066" style="aspect-ratio:1600/1066"><figcaption>Sur scène, pendant la consultation.</figcaption></figure>
  <h2>Des recommandations pour le Sommet</h2>
  <p>Les échanges ont débouché sur des recommandations : la contribution des jeunes au XXᵉ Sommet de la Francophonie.</p>
  <p>Ces propositions devaient être portées au Sommet par deux représentants du RIJF, une femme et un homme.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/lome-2026-rijf.jpg" alt="La présidente de Happy Mum's pose avec Omar Didi, président du RIJF, devant l'hôtel de la consultation" loading="lazy" width="960" height="1280" style="aspect-ratio:3/4"><figcaption>Avec Omar Didi, président du RIJF.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/lome-2026-groupe.jpg" alt="La présidente de Happy Mum's avec d'autres participantes de la consultation, badges au cou" loading="lazy" width="960" height="1280" style="aspect-ratio:3/4"><figcaption>Avec d'autres participantes.</figcaption></figure>
  </div>
  <h2>Un dialogue francophone</h2>
  <p>Cette consultation a été un moment de dialogue, d'apprentissage et de partage entre jeunes d'horizons différents.</p>
  <p>La présence de la présidente de Happy Mum's a aussi permis de faire entendre les réalités que l'organisation rencontre sur le terrain, et de nourrir les réflexions sur la jeunesse et le développement dans l'espace francophone.</p>
  <h2>Merci</h2>
  <p>Happy Mum's remercie le Réseau international de la jeunesse de la Francophonie (RIJF) pour cet espace de dialogue, ainsi que l'Organisation internationale de la Francophonie (OIF) pour son accompagnement.</p>
  <ul class="legal-facts">
   <li><b>Événement :</b> Consultation des jeunes en amont du XXᵉ Sommet de la Francophonie</li>
   <li><b>Dates :</b> 1er et 2 octobre 2026</li>
   <li><b>Lieu :</b> Lomé, Togo</li>
   <li><b>Organisateur :</b> Réseau international de la jeunesse de la Francophonie (RIJF), avec l'accompagnement de l'OIF</li>
   <li><b>Thème :</b> « Réinvestir dans la paix pour une prospérité partagée et une stabilité durable »</li>
  </ul>
  <div class="section-cta"><a class="btn" href="international.html">Toutes nos participations à l'international</a><a class="btn secondary" href="ong.html">Découvrir l'ONG</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="international.html">← Participation à l'international</a></p>
</div></section>"""
page(ART36, "Consultation des jeunes, Sommet de la Francophonie 2026 · ONG Happy Mum's", a36_desc, a36_body, nav=False, extra_head=a36_ld, og_image="assets/img/lome-2026-pupitre.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Participation à l'international",url_of("international.html")),("Consultation des jeunes, Lomé 2026",url_of(ART36))])

# ------------------------------------------------------------------ INTERNATIONAL : ADDIS-ABEBA 2026
ART37 = "international-addis-abeba-cphia-2026.html"
a37_title = "Addis-Abeba 2026 : Happy Mum's au cœur des réflexions sur la souveraineté sanitaire en Afrique"
a37_desc = "Du 21 au 27 novembre 2026, la présidente de Happy Mum's a participé à la Youth Pre-Conference (YPC 2026) et à la CPHIA 2026 à Addis-Abeba, en tant que Sponsored Youth Delegate."
a37_imgs = ["addis-2026-cphia.jpg","addis-2026-aicc.jpg","addis-2026-union-africaine.jpg"]
a37_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a37_title,"description":a37_desc,"datePublished":"2026-11-21","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a37_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Addis-Abeba, Éthiopie"},"mainEntityOfPage":url_of(ART37)}, ensure_ascii=False) + '</script>\n'
a37_body = f"""<section class="ph"><div class="container">{crumbs([("international.html","International"),(ART37,"Addis-Abeba 2026")])}
 <span class="eyebrow">International · 21 au 27 novembre 2026 · Addis-Abeba, Éthiopie</span><h1>Addis-Abeba 2026 : Happy Mum's au cœur des réflexions sur la souveraineté sanitaire en Afrique</h1>
 <p class="lead">YPC 2026 et 5ᵉ Conférence internationale sur la santé publique en Afrique (CPHIA 2026).</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin:0 auto 40px;max-width:520px"><img src="assets/img/addis-2026-cphia.jpg" alt="La présidente de Happy Mum's assise sur la scène de la CPHIA 2026, devant le panneau « Africa's Health Security and Sovereignty »" width="1205" height="1600" style="aspect-ratio:1205/1600"><figcaption>Sur la scène de la CPHIA 2026.</figcaption></figure>
 <article class="legal">
  <p>Du 21 au 27 novembre 2026, la présidente de Happy Mum's a participé à la <b>Youth Pre-Conference (YPC 2026)</b> et à la <b>5ᵉ Conférence internationale sur la santé publique en Afrique (CPHIA 2026)</b>, à Addis-Abeba, en Éthiopie, en tant que <b>Sponsored Youth Delegate</b>.</p>
  <p>Ces rencontres ont réuni des acteurs de la santé publique, des institutions et des jeunes engagés autour de l'avenir des systèmes de santé africains, de leur autonomie et de leur capacité à répondre aux besoins des populations.</p>
  <h2>Penser la souveraineté sanitaire depuis l'Afrique</h2>
  <p>Les échanges ont tourné autour de questions de fond : qui décide des orientations de santé ? Qui finance les systèmes de santé ? Qui produit les ressources ? Et quelle place ont les jeunes dans les réponses aux défis sanitaires du continent ?</p>
  <p>Au-delà des politiques et des stratégies, ces réflexions ont rappelé une chose : la souveraineté sanitaire se mesure aussi à la possibilité, pour chacun, d'accéder à des soins adaptés et d'exercer pleinement ses droits en santé.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/addis-2026-aicc.jpg" alt="La présidente de Happy Mum's devant le mur de l'Addis International Convention Center" loading="lazy" width="1600" height="1205" style="aspect-ratio:1600/1205"><figcaption>Devant l'Addis International Convention Center.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/addis-2026-union-africaine.jpg" alt="La présidente de Happy Mum's devant l'emblème de l'Union africaine" loading="lazy" width="1205" height="1600" style="aspect-ratio:1205/1600"><figcaption>Devant l'emblème de l'Union africaine.</figcaption></figure>
  </div>
  <h2>La santé des femmes et des filles au centre</h2>
  <p>Pour Happy Mum's, la souveraineté sanitaire de l'Afrique se joue aussi dans le quotidien des adolescentes et des femmes.</p>
  <p>Elle passe par l'accès à une information fiable, à des services de santé sexuelle et reproductive de qualité, à la contraception, à des soins maternels dignes et à une prise en charge adaptée des violences basées sur le genre.</p>
  <p>Elle suppose aussi de reconnaître le droit des femmes et des filles à disposer de leur corps et à prendre des décisions éclairées sur leur santé.</p>
  <h2>Des solutions locales</h2>
  <p>Les réponses aux défis de santé publique ne viennent pas seulement des grandes institutions. Elles se construisent aussi dans les communautés, par l'éducation, la sensibilisation et des innovations pensées au plus près des gens.</p>
  <p>C'est dans cet esprit que Happy Mum's développe plusieurs initiatives :</p>
  <ul>
   <li><b>Cycle+</b>, un assistant numérique dédié à la santé menstruelle ;</li>
   <li><b>Quiz Dignité</b>, une plateforme éducative sur la santé, les droits et la dignité des filles ;</li>
   <li><b>Box de Dignité</b>, pour améliorer l'accès aux protections menstruelles.</li>
  </ul>
  <p>Ces solutions montrent la volonté de l'organisation d'apporter, à son échelle, des réponses concrètes aux enjeux de santé et de dignité. <a href="innovations.html">Découvrir nos innovations</a>.</p>
  <h2>Porter le terrain à l'international</h2>
  <p>La participation à Addis-Abeba a permis d'inscrire les expériences menées dans les communautés dans une réflexion à l'échelle du continent.</p>
  <p>Elle a aussi montré combien la voix des jeunes et des organisations de terrain compte dans les débats sur les politiques de santé et les priorités de l'Afrique.</p>
  <p>Pour Happy Mum's, construire la souveraineté sanitaire africaine, c'est aussi donner aux femmes et aux filles une vraie place dans les décisions sur leur santé, leurs droits et leur avenir.</p>
  <ul class="legal-facts">
   <li><b>Événements :</b> Youth Pre-Conference (YPC 2026) et 5ᵉ Conférence internationale sur la santé publique en Afrique (CPHIA 2026)</li>
   <li><b>Dates :</b> du 21 au 27 novembre 2026</li>
   <li><b>Lieu :</b> Addis-Abeba, Éthiopie</li>
   <li><b>Statut :</b> Sponsored Youth Delegate</li>
  </ul>
  <div class="section-cta"><a class="btn" href="international.html">Toutes nos participations à l'international</a><a class="btn secondary" href="innovations.html">Nos innovations</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="international.html">← Participation à l'international</a></p>
</div></section>"""
page(ART37, "Addis-Abeba 2026, CPHIA · ONG Happy Mum's", a37_desc, a37_body, nav=False, extra_head=a37_ld, og_image="assets/img/addis-2026-cphia.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Participation à l'international",url_of("international.html")),("Addis-Abeba 2026",url_of(ART37))])

# ------------------------------------------------------------------ INTERNATIONAL : MAPUTO 2026
ART38 = "international-maputo-femnet-2026.html"
a38_title = "Maputo 2026 : Happy Mum's au 6ᵉ Festival des filles et des jeunes femmes africaines"
a38_desc = "Du 10 au 13 novembre 2026, la présidente de Happy Mum's a participé à Maputo au 6ᵉ Festival des filles et des jeunes femmes africaines de FEMNET, sur le thème « Umu Ada – Daughters of the Soil »."
a38_imgs = ["maputo-2026-certificats.jpg","maputo-2026-atelier.jpg","maputo-2026-lecture.jpg","maputo-2026-femnet.jpg","maputo-2026-portrait.jpg"]
a38_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a38_title,"description":a38_desc,"datePublished":"2026-11-10","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a38_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Maputo, Mozambique"},"mainEntityOfPage":url_of(ART38)}, ensure_ascii=False) + '</script>\n'
a38_body = f"""<section class="ph"><div class="container">{crumbs([("international.html","International"),(ART38,"Maputo 2026")])}
 <span class="eyebrow">International · 10 au 13 novembre 2026 · Maputo, Mozambique</span><h1>Maputo 2026 : Happy Mum's au 6ᵉ Festival des filles et des jeunes femmes africaines</h1>
 <p class="lead">« Umu Ada – Daughters of the Soil », avec FEMNET, dans la ville du Protocole de Maputo.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/maputo-2026-certificats.jpg" alt="La présidente de Happy Mum's avec trois participantes, certificats en main, devant la bâche de FEMNET" width="1600" height="1205" style="aspect-ratio:1600/1205"><figcaption>Avec d'autres participantes du festival.</figcaption></figure>
 <article class="legal">
  <p>Du 10 au 13 novembre 2026, la présidente de Happy Mum's a participé à la <b>6ᵉ édition du Festival des filles et des jeunes femmes africaines</b>, organisée par <b>FEMNET – African Women's Development and Communication Network</b>, à <b>Maputo</b>, au Mozambique, sur le thème <b>« Umu Ada – Daughters of the Soil »</b>.</p>
  <p>Le lieu avait une portée symbolique : Maputo a donné son nom au <b>Protocole de Maputo</b>, texte historique pour les droits des femmes en Afrique, adopté 23 ans avant cette édition du festival.</p>
  <h2>Un espace de dialogue</h2>
  <p>Le festival a réuni des filles et des jeunes femmes de tout le continent pour partager leurs expériences, confronter leurs réalités et réfléchir aux défis des mouvements féministes africains.</p>
  <p>Les échanges ont porté sur :</p>
  <ul>
   <li>les droits des filles et des femmes, et l'autonomie corporelle ;</li>
   <li>la santé et les droits sexuels et reproductifs ;</li>
   <li>la justice réparatrice ;</li>
   <li>les mouvements anti-droits ;</li>
   <li>les violences numériques ;</li>
   <li>la solidarité et les mobilisations féministes.</li>
  </ul>
  <p>Les participantes ont aussi travaillé sur la Charte africaine des réparations portée par les filles et les jeunes femmes, sur la place des mouvements féministes et sur les ressources nécessaires pour soutenir leurs actions dans la durée.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/maputo-2026-atelier.jpg" alt="La présidente de Happy Mum's attentive pendant un atelier, entourée d'autres participantes" loading="lazy" width="1600" height="1205" style="aspect-ratio:1600/1205"><figcaption>Pendant un atelier.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/maputo-2026-lecture.jpg" alt="La présidente de Happy Mum's lit un texte au micro, à côté d'une autre participante" loading="lazy" width="1205" height="1600" style="aspect-ratio:1205/1600"><figcaption>Prise de parole au micro.</figcaption></figure>
  </div>
  <h2>Faire vivre le Protocole de Maputo</h2>
  <p>Au-delà des débats, cette édition a rappelé qu'il faut continuer à appliquer les engagements pris pour les droits des femmes et des filles sur le continent.</p>
  <p>Se retrouver à Maputo, 23 ans après l'adoption du Protocole, a donné un écho particulier aux discussions sur l'autonomie corporelle, la dignité, les droits sexuels et reproductifs et la participation des jeunes femmes aux décisions qui les concernent.</p>
  <h2>Des rencontres pour la suite</h2>
  <p>Cette participation a aussi été faite de rencontres, de témoignages et d'échanges avec des militantes africaines engagées dans leurs communautés.</p>
  <p>Pour Happy Mum's, c'était l'occasion de comparer les réalités du terrain ivoirien avec celles d'autres mouvements du continent, de créer de nouveaux liens et d'enrichir sa réflexion sur les droits des filles et des femmes.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/maputo-2026-femnet.jpg" alt="La présidente de Happy Mum's montre la carte de l'Afrique sur la bâche de FEMNET" loading="lazy" width="1205" height="1600" style="aspect-ratio:1205/1600"><figcaption>Devant la bâche de FEMNET.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/maputo-2026-portrait.jpg" alt="La présidente de Happy Mum's pose à l'entrée de l'hôtel du festival" loading="lazy" width="1205" height="1600" style="aspect-ratio:1205/1600"><figcaption>À Maputo.</figcaption></figure>
  </div>
  <h2>Merci</h2>
  <p>Happy Mum's remercie FEMNET pour son invitation et pour cet espace de dialogue, de partage et de réflexion.</p>
  <p><b>23 ans après, les engagements doivent vivre. Les filles et les jeunes femmes africaines doivent être au cœur de leur mise en œuvre.</b></p>
  <ul class="legal-facts">
   <li><b>Événement :</b> 6ᵉ Festival des filles et des jeunes femmes africaines</li>
   <li><b>Organisateur :</b> FEMNET – African Women's Development and Communication Network</li>
   <li><b>Dates :</b> du 10 au 13 novembre 2026</li>
   <li><b>Lieu :</b> Maputo, Mozambique</li>
   <li><b>Thème :</b> « Umu Ada – Daughters of the Soil »</li>
  </ul>
  <div class="section-cta"><a class="btn" href="international.html">Toutes nos participations à l'international</a><a class="btn secondary" href="ong.html">Découvrir l'ONG</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="international.html">← Participation à l'international</a></p>
</div></section>"""
page(ART38, "Maputo 2026, Festival FEMNET · ONG Happy Mum's", a38_desc, a38_body, nav=False, extra_head=a38_ld, og_image="assets/img/maputo-2026-certificats.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Participation à l'international",url_of("international.html")),("Maputo 2026",url_of(ART38))])

# ------------------------------------------------------------------ INTERNATIONAL : DAKAR 2026
ART39 = "international-dakar-assises-democratie-2026.html"
a39_title = "Dakar 2026 : la présidente de Happy Mum's intervient aux Assises africaines de la démocratie"
a39_desc = "Du 24 au 26 juin 2026, la présidente de Happy Mum's est intervenue aux Assises africaines de la démocratie à Dakar, au panel « La force de ceux qui arrivent », avec Fadel Barro et Arlande Pro."
a39_imgs = ["dakar-2026-panel.jpg","dakar-2026-micro.jpg","dakar-2026-banniere.jpg","dakar-2026-kakemono.jpg"]
a39_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a39_title,"description":a39_desc,"datePublished":"2026-06-24","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a39_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Dakar, Sénégal"},"mainEntityOfPage":url_of(ART39)}, ensure_ascii=False) + '</script>\n'
a39_body = f"""<section class="ph"><div class="container">{crumbs([("international.html","International"),(ART39,"Dakar 2026")])}
 <span class="eyebrow">International · 24 au 26 juin 2026 · Dakar, Sénégal</span><h1>Dakar 2026 : la présidente de Happy Mum's intervient aux Assises africaines de la démocratie</h1>
 <p class="lead">Au panel « La force de ceux qui arrivent », sur la place de la nouvelle génération dans la démocratie africaine.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/dakar-2026-panel.jpg" alt="Les intervenants du panel assis sur scène, devant le kakémono « La force des sociétés »" width="1600" height="1066" style="aspect-ratio:1600/1066"><figcaption>Le panel « La force de ceux qui arrivent ».</figcaption></figure>
 <article class="legal">
  <p>Du 24 au 26 juin 2026, la présidente de Happy Mum's a participé aux <b>Assises africaines de la démocratie</b>, organisées à <b>Dakar</b>, au Sénégal, par la <b>Fondation de l'innovation pour la démocratie</b>, sur le thème <b>« La force des sociétés »</b>.</p>
  <p>Elle est intervenue au panel <b>« La force de ceux qui arrivent »</b>, aux côtés de Fadel Barro et Arlande Pro.</p>
  <h2>Une jeunesse déjà en mouvement</h2>
  <p>Cette intervention a mis en lumière la place de la nouvelle génération dans la construction démocratique en Afrique.</p>
  <p>La force de ceux qui arrivent, c'est celle d'une génération qui n'attend plus qu'on lui fasse une place dans les espaces de décision. Elle crée ses propres lieux d'expression, porte ses revendications et transforme ses préoccupations en actions concrètes.</p>
  <p>Cette génération propose aussi d'autres façons de penser et de vivre la démocratie : plus attentive aux jeunes, aux femmes et aux communautés souvent invisibles, et qui va au-delà des élections pour inclure l'engagement citoyen, la solidarité et l'innovation sociale.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/dakar-2026-micro.jpg" alt="La présidente de Happy Mum's prend la parole au micro pendant le panel" loading="lazy" width="1066" height="1600" style="aspect-ratio:1066/1600"><figcaption>La prise de parole au panel.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/dakar-2026-kakemono.jpg" alt="La présidente de Happy Mum's devant le kakémono des troisièmes Assises africaines de la démocratie" loading="lazy" width="1200" height="1600" style="aspect-ratio:3/4"><figcaption>Aux troisièmes Assises africaines de la démocratie.</figcaption></figure>
  </div>
  <h2>Repenser la participation et le leadership</h2>
  <p>Les échanges ont aussi rappelé la responsabilité des jeunes dans la transformation des sociétés africaines. Il ne s'agit plus seulement de réclamer une place, mais de contribuer au changement, de questionner les systèmes en place et de proposer de nouvelles pistes.</p>
  <p>Pour la présidente de Happy Mum's, cette prise de parole a été un honneur, et un rappel de la responsabilité de sa génération : ouvrir des chemins, faire tomber les barrières et montrer, par l'action, que la transformation sociale a déjà commencé.</p>
  <h2>Faire entendre le terrain</h2>
  <p>Avec cette participation, Happy Mum's était aussi représentée dans un espace de réflexion continental sur la démocratie, la participation citoyenne et les transformations sociales.</p>
  <p>L'organisation veut faire entendre les réalités des femmes, des filles et des communautés là où se pense l'avenir des sociétés africaines.</p>
  <figure class="pl-fig" style="margin:30px 0"><img src="assets/img/dakar-2026-banniere.jpg" alt="La présidente de Happy Mum's devant la bâche « La force des sociétés », Dakar, 24 au 26 juin 2026" loading="lazy" width="1600" height="1200" style="aspect-ratio:4/3"><figcaption>« La force des sociétés », Dakar, 24 au 26 juin 2026.</figcaption></figure>
  <p><b>Nous ne sommes pas simplement ceux qui arrivent. Nous sommes déjà une force.</b></p>
  <ul class="legal-facts">
   <li><b>Événement :</b> troisièmes Assises africaines de la démocratie, « La force des sociétés »</li>
   <li><b>Dates :</b> du 24 au 26 juin 2026</li>
   <li><b>Lieu :</b> Dakar, Sénégal</li>
   <li><b>Organisateur :</b> Fondation de l'innovation pour la démocratie</li>
   <li><b>Panel :</b> « La force de ceux qui arrivent », avec Fadel Barro et Arlande Pro</li>
  </ul>
  <div class="section-cta"><a class="btn" href="international.html">Toutes nos participations à l'international</a><a class="btn secondary" href="ong.html">Découvrir l'ONG</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="international.html">← Participation à l'international</a></p>
</div></section>"""
page(ART39, "Dakar 2026, Assises africaines de la démocratie · ONG Happy Mum's", a39_desc, a39_body, nav=False, extra_head=a39_ld, og_image="assets/img/dakar-2026-panel.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Participation à l'international",url_of("international.html")),("Dakar 2026",url_of(ART39))])

INTL = [
 ('<div class="news-image"><img src="assets/img/addis-2026-aicc.jpg" alt="La présidente de Happy Mum\'s à Addis-Abeba" loading="lazy"></div>',"Novembre 2026 · Santé publique","Addis-Abeba : YPC 2026 et CPHIA 2026, sur la souveraineté sanitaire en Afrique.","En tant que Sponsored Youth Delegate.",ART37,"Lire le récit"),
 ('<div class="news-image"><img src="assets/img/maputo-2026-certificats.jpg" alt="Participantes du Festival FEMNET à Maputo" loading="lazy"></div>',"Novembre 2026 · Droits des femmes","Maputo : le 6ᵉ Festival des filles et des jeunes femmes africaines de FEMNET.","« Umu Ada – Daughters of the Soil », 23 ans après le Protocole de Maputo.",ART38,"Lire le récit"),
 ('<div class="news-image"><img src="assets/img/lome-2026-scene.jpg" alt="La présidente de Happy Mum\'s sur scène à Lomé" loading="lazy"></div>',"Octobre 2026 · Francophonie","Consultation des jeunes en amont du XXᵉ Sommet de la Francophonie.","Notre présidente à Lomé, avec le RIJF : paix, emploi, participation des jeunes.",ART36,"Lire le récit"),
 ('<div class="news-image"><img src="assets/img/dakar-2026-panel.jpg" alt="Le panel « La force de ceux qui arrivent » à Dakar" loading="lazy"></div>',"Juin 2026 · Démocratie","Dakar : les Assises africaines de la démocratie, panel « La force de ceux qui arrivent ».","Avec Fadel Barro et Arlande Pro.",ART39,"Lire le récit"),
]
intl_body = f"""<section class="ph"><div class="container">{crumbs([("international.html","Participation à l'international")])}
 <span class="eyebrow">International</span><h1>Participation à l'international</h1>
 <p class="lead">Rencontres, consultations et forums hors de Côte d'Ivoire : là où Happy Mum's porte l'expérience de son terrain et la voix des femmes et des filles.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <div class="news-grid">{"".join(news_card(n) for n in INTL)}</div>
</div></section>"""
page("international.html", "Participation à l'international · ONG Happy Mum's", "Les participations de l'ONG Happy Mum's à des rencontres, consultations et forums internationaux.", intl_body, ld_type="CollectionPage")


# ------------------------------------------------------------------ ARTICLE : CONSULTATION SAINT-VIATEUR 2026
ART40 = "actualite-consultation-dignite-menstruelle-saint-viateur-bouake-2026.html"
a40_title = "Plaidoyer pour la dignité menstruelle : 28 jeunes filles participent à une consultation en milieu urbain"
a40_desc = "Le 9 décembre 2026, Happy Mum's a réuni 28 jeunes filles au Collège Saint-Viateur de Bouaké pour la deuxième consultation de son plaidoyer pour la dignité menstruelle. 52 jeunes filles consultées au total."
a40_imgs = ["saint-viateur-2026-groupe.jpg","saint-viateur-2026-postit.jpg","saint-viateur-2026-mur.jpg"]
a40_ld = '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"NewsArticle","headline":a40_title,"description":a40_desc,"datePublished":"2026-12-09","inLanguage":"fr","image":[SITE+"/assets/img/"+i for i in a40_imgs],"author":{"@id":SITE+"/#organisation"},"publisher":{"@id":SITE+"/#organisation"},"contentLocation":{"@type":"Place","name":"Collège Saint-Viateur, Bouaké, Côte d'Ivoire"},"mainEntityOfPage":url_of(ART40)}, ensure_ascii=False) + '</script>\n'
a40_body = f"""<section class="ph"><div class="container">{crumbs([("actualites.html","Actualités"),(ART40,"Consultation Saint-Viateur 2026")])}
 <span class="eyebrow">Plaidoyer · 9 décembre 2026 · Collège Saint-Viateur, Bouaké</span><h1>Plaidoyer pour la dignité menstruelle : 28 jeunes filles participent à une consultation en milieu urbain</h1>
 <p class="lead">Après Kouassi-Kouassikro en milieu rural, la deuxième consultation s'est tenue en ville, à Bouaké.</p>
</div></section>
<section class="section" style="padding-top:10px"><div class="container">
 <figure class="pl-fig" style="margin-bottom:40px"><img src="assets/img/saint-viateur-2026-groupe.jpg" alt="Les participantes du Collège Saint-Viateur posent avec leurs sacs Happy Mum's devant la banderole du projet de plaidoyer national" width="1600" height="1205" style="aspect-ratio:1600/1205"><figcaption>Les participantes devant la banderole du projet de plaidoyer national pour la dignité menstruelle.</figcaption></figure>
 <article class="legal">
  <p>Le 9 décembre 2026, Happy Mum's a organisé une <b>deuxième consultation participative</b> pour son plaidoyer en faveur de la dignité menstruelle. L'objectif : que les besoins des jeunes filles en matière de santé et d'hygiène menstruelles soient mieux pris en compte.</p>
  <p>Cette rencontre, en milieu urbain, s'est tenue au <b>Collège Saint-Viateur de Bouaké</b>. Elle a réuni <b>28 jeunes filles</b> dans un espace d'échange et d'expression. Elle fait suite à une première consultation en milieu rural, le 5 décembre 2026 à Kouassi-Kouassikro, avec 24 participantes. <a href="{CONSULT_URL}">Lire le récit de la première consultation</a>.</p>
  <p>Le but de cette démarche : recueillir l'expérience des adolescentes, mieux comprendre les difficultés qu'elles rencontrent pendant leurs règles et faire émerger leurs propositions pour améliorer leur quotidien.</p>
  <figure class="pl-fig" style="margin:30px 0"><video src="assets/videos/saint-viateur-2026-joie.mp4" autoplay muted loop playsinline preload="metadata" width="1280" height="720" style="width:100%;height:auto;border-radius:18px;display:block" aria-label="Les participantes lèvent joyeusement leurs sacs Happy Mum's devant la banderole"></video><figcaption>La joie des participantes à la fin de la consultation.</figcaption></figure>
  <h2>Deux contextes, une même nécessité : écouter</h2>
  <p>En consultant les adolescentes en milieu rural puis en milieu urbain, Happy Mum's veut tenir compte de la diversité de leurs réalités. L'accès à l'information, aux protections menstruelles, aux sanitaires et à un accompagnement adapté n'est pas le même partout.</p>
  <p>Leur donner la parole, c'est mieux comprendre leurs préoccupations, et bâtir le plaidoyer à partir de ce qu'elles vivent.</p>
  <div class="card-grid two" style="margin:30px 0">
   <figure class="pl-fig"><img src="assets/img/saint-viateur-2026-postit.jpg" alt="Des élèves écrivent sur des post-it posés sur la bâche du Mur des Tabous, étalée au sol" loading="lazy" width="1600" height="1205" style="aspect-ratio:1600/1205"><figcaption>Les post-it du Mur des Tabous.</figcaption></figure>
   <figure class="pl-fig"><img src="assets/img/saint-viateur-2026-mur.jpg" alt="Deux élèves tiennent le Mur des Tabous couvert de post-it : « Quelle idée reçue sur les femmes aimerais-tu voir disparaître ? »" loading="lazy" width="1600" height="1205" style="aspect-ratio:1600/1205"><figcaption>« Quelle idée reçue sur les femmes aimerais-tu voir disparaître ? »</figcaption></figure>
  </div>
  <h2>52 jeunes filles consultées</h2>
  <p>Avec 24 participantes à la première consultation et 28 à la deuxième, <b>52 jeunes filles</b> ont pris part à cette démarche.</p>
  <p>Leurs contributions viendront nourrir les réflexions et les recommandations du plaidoyer pour la dignité menstruelle.</p>
  <p>Avec cette initiative, Happy Mum's rappelle que les adolescentes doivent être des actrices à part entière des décisions qui concernent leur corps, leur santé et leur avenir.</p>
  <p><b>La dignité menstruelle ne peut pas se construire sans écouter celles qui vivent les règles. Leur parole doit être entendue, prise en compte et portée là où se prennent les décisions.</b></p>
  <p>Merci à <b>ARROW</b> et à <b>Akina Mama wa Afrika</b> pour leur soutien au projet de plaidoyer national pour la dignité menstruelle, et à la direction du Collège Saint-Viateur pour son accueil.</p>
  <ul class="legal-facts">
   <li><b>Date :</b> 9 décembre 2026</li>
   <li><b>Lieu :</b> Collège Saint-Viateur, Bouaké (milieu urbain)</li>
   <li><b>Participantes :</b> 28 jeunes filles</li>
   <li><b>Première consultation :</b> 5 décembre 2026, Kouassi-Kouassikro (milieu rural), 24 participantes</li>
   <li><b>Total :</b> 52 jeunes filles consultées</li>
   <li><b>Avec le soutien de :</b> ARROW et Akina Mama wa Afrika</li>
  </ul>
  <div class="section-cta"><a class="btn" href="{CONSULT_URL}">La consultation de Kouassi-Kouassikro <span class="arrow">↗</span></a><a class="btn secondary" href="actualites.html">Toutes les actualités</a></div>
 </article>
 <p style="margin-top:40px"><a class="back" href="actualites.html">← Toutes les actualités</a></p>
</div></section>"""
page(ART40, "Consultation au Collège Saint-Viateur de Bouaké, décembre 2026 · ONG Happy Mum's", a40_desc, a40_body, nav=False, extra_head=a40_ld, og_image="assets/img/saint-viateur-2026-groupe.jpg", crumbs_ld=[("Accueil",SITE+"/"),("Actualités",url_of("actualites.html")),("Consultation Saint-Viateur 2026",url_of(ART40))])

LEGAL_LABELS["404.html"]="Page introuvable"; LEGAL_LABELS["merci.html"]="Message envoyé"
page("404.html","Page introuvable · ONG Happy Mum's","Cette page n'existe pas ou a été déplacée.", '''<section class="ph"><div class="container"><span class="eyebrow">Erreur 404</span><h1>Cette page est introuvable.</h1><p class="lead">Le lien est peut-être ancien, ou l'adresse contient une faute. Voici les pages les plus consultées.</p>
<div class="ph-actions"><a class="btn" href="/">Retour à l'accueil</a><a class="btn secondary" href="/on-explique">ON EXPLIQUE</a><a class="btn secondary" href="/programmes">Nos programmes</a><a class="btn secondary" href="/contact">Contact</a></div></div></section>''', cta=False, nav=False, robots="noindex, follow")
page("merci.html","Message envoyé · ONG Happy Mum's","Votre message a bien été transmis à l'ONG Happy Mum's.", '''<section class="ph"><div class="container"><span class="eyebrow">Contact</span><h1>Merci, votre message a bien été envoyé.</h1><p class="lead">L'équipe Happy Mum's vous répondra par e-mail. Pour une demande urgente, écrivez-nous sur WhatsApp.</p>
<div class="ph-actions"><a class="btn" href="index.html">Retour à l'accueil</a><a class="btn secondary" href="https://wa.me/message/XBW374TYVRKBL1" target="_blank" rel="noopener noreferrer">WhatsApp</a></div></div></section>''', cta=False, nav=False, robots="noindex, follow")

open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>2026-12-08</lastmod></url>\n" for u,_ in SITEMAP) + "</urlset>\n")
open(os.path.join(OUT,"robots.txt"),"w").write("# ONG Happy Mum's\nUser-agent: *\nAllow: /\nDisallow: /merci\n\nSitemap: https://onghappymums.com/sitemap.xml\n")

print("ok", len(SITEMAP), "pages dans le sitemap")

# ------------------------------------------------------------------ IMAGES ADAPTÉES (srcset 800 px)
import re as _re, glob as _glob
from PIL import Image as _Image
def _variant(name):
    src=os.path.join(OUT,"assets/img",name); base,ext=os.path.splitext(name)
    if ext.lower() not in (".jpg",".jpeg") or base.endswith("-800"): return None
    w,h=_Image.open(src).size
    if w<=1000: return None
    v=f"{base}-800{ext}"; dst=os.path.join(OUT,"assets/img",v)
    if not os.path.exists(dst) or os.path.getmtime(dst)<os.path.getmtime(src):
        im=_Image.open(src).convert("RGB"); im.thumbnail((800,800*h//w+1)); im.save(dst,quality=80,optimize=True,progressive=True)
    return v,w
def _srcset(m):
    tag=m.group(0)
    if "srcset=" in tag: return tag
    name=m.group(1); r=_variant(name)
    if not r: return tag
    v,w=r
    return tag.replace(f'src="assets/img/{name}"',f'src="assets/img/{name}" srcset="assets/img/{v} 800w, assets/img/{name} {w}w" sizes="(max-width:820px) 100vw, 800px"',1)
for _f in _glob.glob(os.path.join(OUT,"*.html")):
    _h=open(_f).read(); _n=_re.sub(r'<img [^>]*src="assets/img/([\w.\-]+)"[^>]*>',_srcset,_h)
    if _n!=_h: open(_f,"w").write(_n)
