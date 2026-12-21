"""Run python3 _src/build.py, then commit the generated GitHub Pages HTML."""
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent.parent
languages = dict(fi="Suomi", en="English", sv="Svenska", de="Deutsch")
apps = dict(junatnyt=("JunatNyt", "1554670309", "junatnyt"),
            nyssenyt=("NysseNyt", "1543016028", "nyssenyt"),
            bahnjetzt=("BahnJetzt", "6823252257", "movede"))
email = 'selectedinnovations@gmail.com'
mail = f'<a href="mailto:{email}">{email}</a>'
domain = "https://agiage.org"


def path(lang, slug=''):
    base = '/' if lang == 'fi' else f'/{lang}/'
    return base + (slug + '/' if slug else '')


def render(lang):
    data = {}
    for line in (root / '_src' / (lang + '.txt')).read_text().splitlines():
        if line.strip():
            key, val = line.split(' ', 1)
            assert key not in data, key
            data[key] = escape(val).replace('@mail', mail)
    t = data.__getitem__

    def page(slug, title, description, body):
        urls = {code: path(code, slug) for code in languages}
        alternates = '\n'.join(f'<link rel="alternate" hreflang="{code}" href="{domain}{url}">'
                               for code, url in urls.items())
        switch = ' '.join(f'<a href="{url}" lang="{code}" hreflang="{code}" aria-label="{languages[code]}"'
                          + (' aria-current="page"' if lang == code else '') + f'>{code.upper()}</a>'
                          for code, url in urls.items())
        content = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Agiage.org</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#050505">
<link rel="canonical" href="{domain}{urls[lang]}">
{alternates}
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header><a class="brand" href="{path(lang)}"><b aria-hidden="true">A</b><span>Agiage<span>.org</span></span></a>
<nav aria-label="{t('language')}">{switch}</nav></header>
<main>{body}</main>
<footer><span>© 2026 Ari Vakkuri</span><a href="{path(lang)}#support">{t('support')}</a>
<a href="{path(lang)}#privacy">{t('web')}</a></footer>
</body></html>
"""
        dest = root / urls[lang][1:]
        dest.mkdir(exist_ok=True, parents=True)
        (dest / 'index.html').write_text(content)

    cards = []
    for slug, (name, apple, package) in apps.items():
        icon = f'<img src="/{slug}.png" width="70" height="70" alt="">'
        cards.append(f"""<article id="{slug}">
{icon}<h2>{name}</h2><p>{t(slug)}</p>
<div class="stores"><a href="https://apps.apple.com/app/id{apple}">App Store ↗</a>
<a href="https://play.google.com/store/apps/details?id=com.selectedinnovations.{package}">Google Play ↗</a></div>
<a class="policy" href="{path(lang, slug)}" aria-label="{name} · {t('policy')}">{t('policy')} →</a>
</article>""")
        sections = ['local', 'train', 'quiz', 'crash'] if slug == 'junatnyt' else ['local']
        if slug == 'nyssenyt':
            sections += ['finland']
        if slug != 'junatnyt':
            sections += ['germany']
        sections += ['map', 'analytics', 'ads', 'buy', 'transfer', 'duration', 'rights']
        notes = ''
        for key in sections:
            extra = ''
            if key == 'rights':
                extra = f'<p>{t("request")}</p>'
            elif key == 'analytics':
                extra = f'<p>{t("search" if slug == "junatnyt" else "terms")}</p>'
            notes += f'<section id="{key}"><h2>{t(key+"-title")}</h2><p>{t(key)}</p>{extra}</section>\n'
        more = ''
        if slug == 'bahnjetzt':
            url = 'https://www.bahnjetzt.de/'
            more = f'<a href="{url}{"datenschutz/" if lang == "de" else "en/privacy/"}">BahnJetzt.de · {t("policy")} ↗</a>'
            more += f'<a href="{url}{"impressum/" if lang == "de" else "en/imprint/"}">{t("legal")} ↗</a>'
        page(slug, name + ' · ' + t('policy'), name + ' · ' + t('local'), f"""
<div class="document">
<a href="{path(lang)}#{slug}">← {t('apps')}</a>
<div class="identity">{icon}<div><strong>{name}</strong><div>{t('date')}</div></div></div>
<h1>{t('policy')}</h1>
<p>{t('controller')}</p>
{notes}
<section><h2>{t('sources')}</h2>
<div class="references">{more}
<a href="https://policies.google.com/privacy?hl={lang}">Google ↗</a>
<a href="https://firebase.google.com/support/privacy">Firebase ↗</a>
<a href="https://support.google.com/analytics/answer/7667196?hl={lang}">Google Analytics ↗</a>
<a href="https://www.apple.com/legal/privacy/">Apple ↗</a>
<a href="https://aws.amazon.com/privacy/">AWS ↗</a>
<a href="https://tietosuoja.fi/">Tietosuojavaltuutetun toimisto ↗</a></div></section>
</div>""")

    page('', t('headline'), t('headline') + ' · JunatNyt, NysseNyt &amp; BahnJetzt', f"""
<div class="intro"><h1>{t('headline')}</h1>
<svg viewBox="0 0 360 142" aria-hidden="true" fill="none" stroke="#ffd400" stroke-width="8">
<path d="M8 123h90q10 0 18-8l89-89q8-8 18-8h129"/>
<path stroke="#eee" d="M8 18h90q10 0 18 8l89 89q8 8 18 8h129"/>
<path d="M8 71h344" stroke="#9685f7"/>
<g fill="#111" stroke-width="6">
<circle cx="48" cy="123" r="8"/><circle cx="271" cy="18" r="8"/>
<circle cx="70" cy="18" r="8" stroke="white"/><circle cx="317" cy="123" r="8" stroke="white"/>
<circle cx="251" cy="71" r="8" stroke="#9685f7"/><circle cx="161" cy="71" r="15" stroke="white"/>
</g></svg></div>
<div class="cards">{''.join(cards)}</div>
<section id="support"><h2>{t('support')}</h2><p>{t('contact')}</p>{mail}</section>
<section id="privacy"><h2>{t('web')}</h2><p>{t('hosting')}</p>
<p>{t('controller')}</p><p>{t('rights')}</p>
<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub · {t('policy')} ↗</a></section>""")


for code in languages:
    render(code)
