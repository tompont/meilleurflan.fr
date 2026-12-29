"""Génère les pages guides de meilleurflan.fr avec un gabarit commun.

Usage : python3 tools/articles.py  (depuis la racine du dépôt)
Le contenu des nouveaux articles vit dans tools/content/*.html ;
les anciens articles sont relus depuis leur fichier et réhabillés.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://meilleurflan.fr'
TODAY = __import__('datetime').date.today().isoformat()

GTM_HEAD = """<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-P65HT52M');</script>
<!-- End Google Tag Manager -->"""
GTM_BODY = """<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-P65HT52M"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->"""

# Ordre = ordre d'affichage dans « À lire aussi » et le sitemap.
PAGES = [
    dict(slug='meilleur-flan-lyon', short='Les meilleurs flans de Lyon', teaser='Croix-Rousse, Brotteaux, Presqu\'île : les adresses repérées.', kind='Adresses'),
    dict(slug='meilleur-flan-paris', short='Les meilleurs flans de Paris', teaser='Concours, chefs et boulangeries de quartier.', kind='Adresses'),
    dict(slug='meilleur-flan-marseille', short='Les meilleurs flans de Marseille', teaser='Le palmarès du concours et les adresses des guides.', kind='Adresses', rel=['meilleur-flan-lyon', 'guide-flan-patissier', 'savoir-si-flan-cuit']),
    dict(slug='meilleur-flan-toulouse', short='Les meilleurs flans de Toulouse', teaser='Le flan primé, le bar à flans et les pâtisseries du centre.', kind='Adresses', rel=['meilleur-flan-marseille', 'guide-flan-patissier', 'savoir-si-flan-cuit']),
    dict(slug='recette-flan-patissier', short='Recette du flan pâtissier', teaser='La méthode pas à pas, et les erreurs à éviter.', kind='Recette'),
    dict(slug='conservation-flan', short='Combien de temps se conserve un flan ?', teaser='Frigo, congélation, transport : les bons réflexes.', kind='Guide'),
    dict(slug='flan-far-clafoutis-difference', short='Flan, far, clafoutis : les différences', teaser='Quatre desserts cousins, quatre façons de faire.', kind='Guide'),
    dict(slug='flan-pate-pas-cuite', short='Pâte du flan pas cuite en dessous', teaser='Grille du bas, pâte froide, cuisson à blanc : les solutions.', kind='Guide', rel=['savoir-si-flan-cuit', 'recette-flan-patissier', 'guide-flan-patissier']),
    dict(slug='flan-trop-liquide', short='Flan trop liquide ou qui ne prend pas', teaser='Ébullition, fécule, repos : les causes et les solutions.', kind='Guide', rel=['savoir-si-flan-cuit', 'recette-flan-patissier', 'flan-pate-pas-cuite']),
    dict(slug='savoir-si-flan-cuit', short='Savoir si un flan est cuit', teaser='Tremblement, lame, couleur : les 5 signes.', kind='Guide', legacy=True, rel=['flan-trop-liquide', 'flan-pate-pas-cuite', 'recette-flan-patissier']),
    dict(slug='difference-flan-flan-patissier', short='Flan ou flan pâtissier ?', teaser='Pâte, amidon, cuisson : ce qui les distingue.', kind='Guide', legacy=True),
    dict(slug='guide-flan-patissier', short='Reconnaître un bon flan', teaser='Appareil, pâte, vanille, caramel : les critères.', kind='Guide', legacy=True),
    dict(slug='faq', short='Questions fréquentes', teaser='Le classement, les votes, les photos et le flan.', kind='FAQ'),
]
BY_SLUG = {p['slug']: p for p in PAGES}

EMOJI = re.compile('[\U0001F300-\U0001FAFF\u2300-\u23FF\u2600-\u27BF\uFE0F]\\s?')


def related(slug, n=3):
    rel = BY_SLUG[slug].get('rel')
    if rel:
        picks = [BY_SLUG[r] for r in rel]
        cards = '\n'.join(
            f'      <a href="/{p["slug"]}" class="related-card"><strong>{html.escape(p["short"])}</strong><span>{html.escape(p["teaser"])}</span></a>'
            for p in picks)
        return f"""  <nav class="related" aria-label="À lire aussi">
    <span class="related-label">À lire aussi</span>
    <div class="related-grid">
{cards}
    </div>
  </nav>"""
    order = [p for p in PAGES if p['slug'] != slug]
    i = next(k for k, p in enumerate(PAGES) if p['slug'] == slug)
    picks = (order[i:] + order[:i])[:n]
    cards = '\n'.join(
        f'      <a href="/{p["slug"]}" class="related-card"><strong>{html.escape(p["short"])}</strong><span>{html.escape(p["teaser"])}</span></a>'
        for p in picks)
    return f"""  <nav class="related" aria-label="À lire aussi">
    <span class="related-label">À lire aussi</span>
    <div class="related-grid">
{cards}
    </div>
  </nav>"""


def page(slug, title, description, og_title, og_desc, ld, h1, meta_line, body, cta=True):
    p = BY_SLUG[slug]
    crumbs_ld = {
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Accueil', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Guides', 'item': SITE + '/faq#guides'},
            {'@type': 'ListItem', 'position': 3, 'name': p['short'], 'item': f'{SITE}/{slug}'},
        ],
    }
    graph = ld + [crumbs_ld]
    ld_json = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2)
    cta_html = """  <div class="cta-block">
    <h2>Les flans les mieux notés</h2>
    <p>Le classement participatif, ville par ville. Vote pour tes adresses préférées ou ajoute celle qui manque.</p>
    <a href="/" class="cta-btn">Voir le classement</a>
  </div>
""" if cta else ''
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
{GTM_HEAD}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{SITE}/{slug}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#FAF7F2">

<meta property="og:type" content="article">
<meta property="og:url" content="{SITE}/{slug}">
<meta property="og:title" content="{html.escape(og_title)}">
<meta property="og:description" content="{html.escape(og_desc)}">
<meta property="og:site_name" content="MeilleurFlan.fr">
<meta property="og:locale" content="fr_FR">
<meta property="og:image" content="{SITE}/assets/flan.jpg">
<meta name="twitter:card" content="summary_large_image">

<script type="application/ld+json">
{ld_json}
</script>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=Schibsted+Grotesk:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/mf.css">
<link rel="stylesheet" href="/assets/article.css">
</head>
<body>
{GTM_BODY}

<div class="hd-bar">
<header class="mf-wrap hd">
  <a href="/" class="logo" aria-label="meilleurflan.fr, accueil"><img class="logo-mark" src="/assets/flan-carre.jpg" alt="" width="36" height="36"><span>meilleurflan<span class="logo-tld">.fr</span></span></a>
  <nav class="hd-nav" aria-label="Navigation principale">
    <a href="/faq" class="hd-link">FAQ</a>
    <a href="/" class="mf-btn mf-btn--ink">Voir le classement</a>
  </nav>
</header>
</div>

<main class="art">
  <ol class="crumbs">
    <li><a href="/">Accueil</a></li>
    <li>{html.escape(p['kind'])}</li>
  </ol>
  <h1>{h1}</h1>
  <p class="art-meta">{meta_line}</p>

{body.strip()}

{cta_html}{related(slug)}
  <a href="/stickers" class="stk-promo">
    <img src="/assets/stickers/sticker-flan-in-flan-we-trust.webp" alt="Sticker In Flan We Trust" width="900" height="307" loading="lazy">
    <span class="stk-promo-txt"><strong>Le sticker flan, bientôt imprimé</strong><span>In Flan We Trust et la part à paillettes. On lance l'impression s'il y a assez de monde : laisse ton e&#8209;mail pour être prévenu.</span></span>
    <span class="stk-promo-go" aria-hidden="true">Je le veux →</span>
  </a>
</main>

<footer class="ft">
  <div class="mf-wrap">
    <p class="ft-trust"><button type="button" class="ft-sticker" aria-label="In Flan We Trust, changer les couleurs">In Flan We Trust</button><a href="/stickers" class="ft-sticker-link">Le vrai sticker flan arrive →</a></p>
    <div class="ft-links">
      <span>meilleurflan.fr, le classement participatif des flans pâtissiers</span>
      <span><a href="/">Classement</a><a href="/faq">FAQ</a><a href="/recette-flan-patissier">Recette</a></span>
    </div>
  </div>
</footer>
<script src="/assets/trust.js" defer></script>
</body>
</html>
"""


def article_ld(slug, headline, description, published, modified, faq=None, extra=None):
    ld = [{
        '@type': 'Article',
        'headline': headline,
        'description': description,
        'url': f'{SITE}/{slug}',
        'datePublished': published,
        'dateModified': modified,
        'inLanguage': 'fr-FR',
        'author': {'@type': 'Organization', 'name': 'MeilleurFlan.fr', 'url': SITE},
        'publisher': {'@type': 'Organization', 'name': 'MeilleurFlan.fr', 'url': SITE},
    }]
    if faq:
        ld.append({'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]})
    if extra:
        ld.extend(extra)
    return ld


def fr_date(iso):
    mois = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
    y, m, d = iso.split('-')
    return f'{int(d)} {mois[int(m) - 1]} {y}'


def faq_html(faq):
    items = '\n'.join(f'    <details><summary>{html.escape(q)}</summary><div><p>{a}</p></div></details>' for q, a in faq)
    return f'  <div class="faq">\n{items}\n  </div>'


def build_new(spec):
    faq = spec.get('faq') or []
    if spec['slug'] == 'faq':
        from specs import FAQ_BODY
        body = FAQ_BODY
    else:
        body = open(os.path.join(ROOT, 'tools', 'content', spec['slug'] + '.html'), encoding='utf-8').read()
        body = body.replace('<!--FAQ-->', '  <h2>Questions fréquentes</h2>\n' + faq_html([(q, a_html) for q, _, a_html in faq]) if faq else '')
    plain_faq = [(q, a) for q, a, _ in faq]
    ld = article_ld(spec['slug'], spec['headline'], spec['description'], spec.get('published', TODAY), TODAY,
                    faq=plain_faq, extra=spec.get('ld_extra'))
    if spec['slug'] == 'faq':
        ld = [{'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in plain_faq]}]
    meta = spec.get('meta_line', f'Mis à jour le {fr_date(TODAY)}')
    return page(spec['slug'], spec['title'], spec['description'], spec.get('og_title', spec['headline']),
                spec['description'], ld, html.escape(spec['h1']), meta, body, cta=spec.get('cta', True))


def build_legacy(slug):
    src = open(os.path.join(ROOT, slug + '.html'), encoding='utf-8').read()
    get = lambda pat: re.search(pat, src, re.S).group(1)
    title = html.unescape(get(r'<title>(.*?)</title>'))
    desc = html.unescape(get(r'<meta name="description" content="(.*?)">'))
    og_title = html.unescape(get(r'<meta property="og:title" content="(.*?)">'))
    og_desc = html.unescape(get(r'<meta property="og:description" content="(.*?)">'))
    ld_raw = json.loads(get(r'<script type="application/ld\+json">\s*(.*?)\s*</script>'))
    graph = [g for g in ld_raw.get('@graph', [ld_raw]) if g.get('@type') != 'BreadcrumbList']
    for g in graph:
        if g.get('@type') == 'Article':
            g['dateModified'] = TODAY
    main = get(r'<main class="(?:article-wrap|art)">(.*?)</main>')
    h1 = get(r'<h1>(.*?)</h1>')
    main = re.sub(r'\s*<ol class="crumbs">.*?</ol>', '', main, flags=re.S)
    main = re.sub(r'\s*<span class="article-label">.*?</span>', '', main, flags=re.S)
    main = re.sub(r'\s*<h1>.*?</h1>', '', main, count=1, flags=re.S)
    main = re.sub(r'\s*<p class="art-meta">.*?</p>', '', main, count=1, flags=re.S)
    main = re.sub(r'\s*<div class="cta-block">.*?</div>', '', main, flags=re.S)
    main = re.sub(r'\s*<nav class="related".*?</nav>', '', main, flags=re.S)
    main = re.sub(r'\s*<a href="/stickers" class="stk-promo">.*?</a>', '', main, flags=re.S)
    main = re.sub(r'\s*<div class="criteria-icon">.*?</div>', '', main, flags=re.S)
    main = EMOJI.sub('', main)
    main = re.sub(r'\s*style="[^"]*"', '', main)
    published = next((g.get('datePublished') for g in graph if g.get('@type') == 'Article'), TODAY)
    meta = f'Publié le {fr_date(published)} · mis à jour le {fr_date(TODAY)}'
    return page(slug, title, desc, og_title, og_desc, graph, h1, meta, main)


def sitemap():
    urls = [('', 'daily', '1.0')] + [(p['slug'], 'monthly', '0.8') for p in PAGES] + [('stickers', 'monthly', '0.7')]
    rows = '\n'.join(f"""  <url>
    <loc>{SITE}/{u}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>{f}</changefreq>
    <priority>{pr}</priority>
  </url>""" for u, f, pr in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n'


if __name__ == '__main__':
    import sys
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    from specs import SPECS
    for p in PAGES:
        out = build_legacy(p['slug']) if p.get('legacy') else build_new(SPECS[p['slug']])
        open(os.path.join(ROOT, p['slug'] + '.html'), 'w', encoding='utf-8').write(out)
        print('ok', p['slug'])
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap())
    print('ok sitemap')
