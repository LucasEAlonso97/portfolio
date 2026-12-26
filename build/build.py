# -*- coding: utf-8 -*-
"""Genera index.html (ES) y en/index.html (EN) del portfolio en formato 'islas'.

Uso:  python3 build/build.py
El email de contacto no está escrito acá: se lee del index.html publicado.
"""
import json, os, re, sys
from html import escape as e

sys.path.insert(0, os.path.dirname(__file__))
from content import ES, EN, SITE, GH, LINKEDIN, TT_DEMO

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = re.search(r'href="mailto:([^"]+)"', open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()).group(1)

WORLD_COLORS = {
    'trabajo': ('#15803D', '#E4F3E9', '#14532D'),
    'proyectos': ('#4338CA', '#E9E8FB', '#312E81'),
    'estudio': ('#B45309', '#FDF1E1', '#78350F'),
    'quien': ('#BE185D', '#FCE7F1', '#831843'),
}

ICONS = {
    'trabajo': '<path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/><rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M3 12.5h18"/>',
    'proyectos': '<path d="m8 9-4 3 4 3"/><path d="m16 9 4 3-4 3"/><path d="m13.5 5-3 14"/>',
    'estudio': '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/>',
    'quien': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>',
    'islas': '<circle cx="7" cy="7" r="3"/><circle cx="17" cy="7" r="3"/><circle cx="7" cy="17" r="3"/><circle cx="17" cy="17" r="3"/>',
    'contacto': '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/>',
    'ok': '<path d="M20 6 9 17l-5-5"/>',
}


def icon(name, size=22, stroke=1.8):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def ext(href, text, cls='', t=None):
    sr = f'<span class="sr-only"> {e(t["ui"]["new_tab"])}</span>' if t else ''
    return f'<a href="{href}" target="_blank" rel="noopener noreferrer"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{text}{sr}</a>'


def world_style(wid):
    c, soft, ink = WORLD_COLORS[wid]
    return f'--w:{c};--w-soft:{soft};--w-ink:{ink}'


def world_head(t, idx, wid):
    w = t['worlds'][idx]
    return (f'<div class="world-head"><span class="world-badge">{icon(wid, 18)}{e(t["ui"]["world"])} 0{idx + 1} · {e(w["title"])}</span></div>')


def next_world(t, idx):
    worlds = t['worlds']
    if idx + 1 < len(worlds):
        nxt = worlds[idx + 1]
        return (f'<nav class="next" aria-label="{e(t["ui"]["next_world"])}"><a href="#{nxt["id"]}" class="next-link" style="{world_style(nxt["id"])}">'
                f'<span class="next-k">{e(t["ui"]["next_world"])}</span><span class="next-t">{icon(nxt["id"], 20)}{e(nxt["title"])} →</span></a>'
                f'<a href="#islas" class="next-back">← {e(t["ui"]["back_worlds"])}</a></nav>')
    return (f'<nav class="next" aria-label="{e(t["ui"]["contact"])}"><a href="#contacto" class="next-link" style="--w:#1B1A17;--w-soft:#ECE9E1;--w-ink:#1B1A17">'
            f'<span class="next-k">{e(t["ui"]["next_world"])}</span><span class="next-t">{icon("contacto", 20)}{e(t["ui"]["contact"])} →</span></a>'
            f'<a href="#islas" class="next-back">← {e(t["ui"]["back_worlds"])}</a></nav>')


# ---------------------------------------------------------------- vistas

def view_intro(t):
    i = t['intro']
    islands = [{'id': w['id'], 'title': w['title'], 'c': WORLD_COLORS[w['id']][0], 'soft': WORLD_COLORS[w['id']][1],
                'ink': WORLD_COLORS[w['id']][2], 'icon': icon(w['id'], 26)} for w in t['worlds']]
    w0 = t['worlds'][0]
    dvd = (f'<a href="#{w0["id"]}" class="blob dvd" style="{world_style(w0["id"])}" data-go="{w0["id"]}" '
           f'data-islands="{e(json.dumps(islands, ensure_ascii=False))}" data-corner="{e(i["corner"])}" aria-hidden="true" tabindex="-1">'
           f'<span class="disc" aria-hidden="true"></span>'
           f'<span class="blob-ic">{islands[0]["icon"]}</span><span class="blob-t">{e(w0["title"])}</span></a>')
    sr = ''.join(f'<a href="#{w["id"]}">{e(w["title"])}</a>' for w in t['worlds'])
    return f'''
<section class="view view-intro" id="v-inicio" data-view="inicio" aria-labelledby="intro-title">
  {dvd}
  <nav class="sr-only" aria-label="{e(t["ui"]["menu_label"])}">{sr}</nav>
  <div class="intro">
    <img class="intro-photo" src="/img/lucas-perfil-400.jpg" srcset="/img/lucas-perfil-200.jpg 200w, /img/lucas-perfil-400.jpg 400w, /img/lucas-perfil-600.jpg 600w, /img/lucas-perfil-800.jpg 800w" sizes="(max-width:860px) 124px, 196px" alt="Lucas Alonso" width="400" height="400">
    <h1 class="intro-title" id="intro-title" tabindex="-1">{e(i["hello"])}</h1>
    <p class="intro-line">{e(i["line"])}</p>
    <a href="#islas" class="btn btn-dark btn-lg intro-cta" data-go="islas">{e(i["cta"])} <span class="arrow" aria-hidden="true">→</span></a>
    <p class="intro-quick">{e(i["quick"])} <a href="{t["cv"]}" download>{e(i["quick_cv"])}</a> {e(i["or"])} <a href="mailto:{EMAIL}">{e(i["quick_contact"])}</a>.</p>
  </div>
</section>'''


def view_hub(t):
    h = t['hub']
    cards = []
    for n, w in enumerate(t['worlds']):
        tags = ''.join(f'<li>{e(x)}</li>' for x in w['tags'])
        cards.append(f'''
    <a href="#{w["id"]}" class="world-card" style="{world_style(w["id"])}">
      <span class="wc-top"><span class="wc-icon">{icon(w["id"], 26)}</span><span class="wc-num">0{n + 1}</span></span>
      <span class="wc-title">{e(w["title"])}</span>
      <span class="wc-tease">{e(w["tease"])}</span>
      <ul class="wc-tags">{tags}</ul>
      <span class="wc-enter">{e(t["ui"]["enter"])} <span aria-hidden="true">→</span></span>
    </a>''')
    now = ''.join(
        f'<li style="{world_style(k) if k in WORLD_COLORS else "--w:#16A34A;--w-soft:#E4F3E9"}"><span class="now-dot"></span><span>{txt}</span></li>'
        for k, txt in h['now'])
    tldr = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in h['tldr'])
    return f'''
<section class="view view-hub" id="v-islas" data-view="islas" aria-labelledby="hub-title">
  <div class="wrap hub">
    <div class="hub-main">
      <p class="eyebrow">{e(h["eyebrow"])}</p>
      <h2 class="h-xl" id="hub-title" tabindex="-1">{e(h["title"])}</h2>
      <p class="lead">{e(h["sub"])}</p>
      <ul class="now-strip">{now}</ul>
      <div class="world-grid">{"".join(cards)}
      </div>
    </div>
    <aside class="hub-side">
      <div class="now-card">
        <div class="now-head"><img src="/img/lucas-perfil-200.jpg" srcset="/img/lucas-perfil-200.jpg 200w, /img/lucas-perfil-400.jpg 400w" sizes="56px" alt="" width="200" height="200"><p class="now-title">{e(h["now_title"])}</p></div>
        <ul class="now-list">{now}</ul>
      </div>
      <div class="tldr">
        <p class="tldr-title">{e(h["tldr_title"])}</p>
        <dl>{tldr}</dl>
        <div class="tldr-actions">
          <a href="{t["cv"]}" download class="btn btn-dark">{e(t["ui"]["download_cv"])} ↓</a>
          <a href="#contacto" class="btn btn-ghost">{e(t["ui"]["contact"])}</a>
        </div>
      </div>
    </aside>
  </div>
</section>'''


def view_trabajo(t):
    d = t['trabajo']
    stats = ''.join(f'<div class="stat"><span class="stat-n">{e(n)}</span><span class="stat-l">{e(l)}</span></div>' for n, l in d['stats'])
    jobs = ''.join(f'''
      <li class="job"><span class="job-when">{e(j["when"])}</span>
        <h4 class="job-title">{e(j["org"])} <span>· {e(j["role"])}</span></h4>
        <p>{e(j["text"])}</p></li>''' for j in d['jobs'])
    steps = ''.join(f'<li class="step"><span class="step-n">0{n + 1}</span><strong>{e(a)}</strong><span>{e(b)}</span></li>' for n, (a, b) in enumerate(d['ai_steps']))
    checks = ''.join(f'<li>{icon("ok", 16, 2.4)}{e(c)}</li>' for c in d['ai_checks'])
    stack = ''.join(f'<div class="stack-g"><h4>{e(g)}</h4><ul class="chips">{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div>' for g, items in d['stack'])
    return f'''
<section class="view view-world" id="v-trabajo" data-view="trabajo" style="{world_style("trabajo")}" aria-labelledby="trabajo-title">
  <div class="wrap">
    {world_head(t, 0, "trabajo")}
    <h2 class="h-xl" id="trabajo-title" tabindex="-1">{e(d["title"])}</h2>
    <p class="lead">{e(d["sub"])}</p>
    <div class="stats">{stats}</div>
    <div class="cols">
      <div>
        <h3 class="h-md">{e(d["jobs_title"])}</h3>
        <ol class="jobs">{jobs}
        </ol>
      </div>
      <div class="ai-box">
        <h3 class="h-md">{e(d["ai_title"])}</h3>
        <p class="muted">{e(d["ai_sub"])}</p>
        <ol class="steps">{steps}</ol>
        <p class="ai-check-title">{e(d["ai_check_title"])}</p>
        <ul class="checks">{checks}</ul>
      </div>
    </div>
    <h3 class="h-md">{e(d["stack_title"])}</h3>
    <div class="stack">{stack}</div>
    {next_world(t, 0)}
  </div>
</section>'''


def demo_login(t, c):
    if not c.get('demo_login'):
        return ''
    title, note = c['demo_login']
    user, pwd = TT_DEMO
    return (f'<div class="demo-login"><p class="dl-title">{e(title)}</p>'
            f'<dl><div><dt>Email</dt><dd><code>{e(user)}</code></dd></div><div><dt>{"Contraseña" if t["lang"] == "es" else "Password"}</dt><dd><code>{e(pwd)}</code></dd></div></dl>'
            f'<p class="dl-note">{e(note)}</p></div>')


def case_panel(t, c, first):
    L = t['proyectos']['labels']
    checks = ''.join(f'<li>✓ {e(x)}</li>' for x in c['checks'])
    nums = ''.join(f'<div class="cnum"><span>{e(n)}</span><small>{e(l)}</small></div>' for n, l in c['nums'])
    decisions = ''.join(f'<li>{d}</li>' for d in c['decisions'])
    tags = ''.join(f'<li>{e(x)}</li>' for x in c['tags'])
    src, w, h, alt = c['img']
    tall = h > w
    arch = '<span class="arch-arrow" aria-hidden="true">↓</span>'.join(f'<span class="arch-box">{e(a)}</span>' for a in c['arch'])
    btns = ''
    if c['demo']:
        btns += ext(c['demo'], f'{e(t["ui"]["demo"])} →', 'btn btn-w', t)
    btns += ext(c['code'], f'{e(t["ui"]["code"])} ↗', 'btn btn-ghost', t)
    return f'''
      <div class="case" role="tabpanel" id="panel-{c["id"]}" aria-labelledby="tab-{c["id"]}"{"" if first else " hidden"}>
        <div class="case-text">
          <h3 class="case-name">{e(c["name"])}</h3>
          <p class="case-tag">{e(c["tagline"])}</p>
          {f'<p class="impact"><span aria-hidden="true">👥</span> {e(c["impact"])}</p>' if c.get("impact") else ''}
          <ul class="case-checks">{checks}</ul>
          <div class="case-nums">{nums}</div>
          <div class="ps">
            <div><h4>{e(L["problem"])}</h4><p>{e(c["problem"])}</p></div>
            <div><h4>{e(L["solution"])}</h4><p>{e(c["solution"])}</p></div>
          </div>
          <h4>{e(L["decisions"])}</h4>
          <ul class="decisions">{decisions}</ul>
          <ul class="chips">{tags}</ul>
          <div class="case-btns">{btns}</div>
          {demo_login(t, c)}
        </div>
        <div class="case-media{" tall" if tall else ""}">
          <div class="case-shot"><img loading="lazy" decoding="async" src="{src}" alt="{e(alt)}" width="{w}" height="{h}"></div>
          <div class="arch">{arch}<span class="arch-note">✓ {e(c["arch_note"])}</span></div>
        </div>
      </div>'''


def view_proyectos(t):
    d = t['proyectos']
    tabs = ''.join(
        f'<button type="button" role="tab" id="tab-{c["id"]}" aria-controls="panel-{c["id"]}" aria-selected="{"true" if n == 0 else "false"}"{"" if n == 0 else " tabindex=" + chr(34) + "-1" + chr(34)}>{e(c["name"])}</button>'
        for n, c in enumerate(d['cases']))
    tabs += f'<button type="button" role="tab" id="tab-otros" aria-controls="panel-otros" aria-selected="false" tabindex="-1">{e(d["labels"]["others"])}</button>'
    panels = ''.join(case_panel(t, c, n == 0) for n, c in enumerate(d['cases']))
    others = ''
    for o in d['others']:
        src, w, h, alt = o['img']
        links = (ext(o['demo'], 'Demo ↗', '', t) if o['demo'] else '') + ext(o['code'], f'{e(t["ui"]["code"])} ↗', '', t)
        others += f'''
          <article class="other"><img loading="lazy" decoding="async" src="{src}" alt="{e(alt)}" width="{w}" height="{h}">
            <div class="other-body"><h4>{e(o["name"])}</h4><p>{e(o["text"])}</p><p class="mono small">{e(o["tech"])}</p><p class="other-links">{links}</p></div></article>'''
    return f'''
<section class="view view-world" id="v-proyectos" data-view="proyectos" style="{world_style("proyectos")}" aria-labelledby="proyectos-title">
  <div class="wrap">
    {world_head(t, 1, "proyectos")}
    <h2 class="h-xl" id="proyectos-title" tabindex="-1">{e(d["title"])}</h2>
    <p class="lead">{e(d["sub"])}</p>
    <div class="tabs" role="tablist" aria-label="{e(t["worlds"][1]["title"])}">{tabs}</div>
    <div class="panels">{panels}
      <div class="case others-panel" role="tabpanel" id="panel-otros" aria-labelledby="tab-otros" hidden>
        <div class="others">{others}
        </div>
      </div>
    </div>
    {next_world(t, 1)}
  </div>
</section>'''


def view_estudio(t):
    d = t['estudio']
    g = d['degree']
    years = ''.join(
        f'<li class="{"done" if y < g["current"] else "now" if y == g["current"] else ""}"><span>{y}</span><small>{e(g["year_word"])}</small></li>'
        for y in range(1, g['years'] + 1))
    facts = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in g['facts'])
    courses = ''.join(f'<li><strong>{e(a)}</strong><span>{e(b)} · {e(c)}</span></li>' for a, b, c in d['courses'])
    en = d['english']
    return f'''
<section class="view view-world" id="v-estudio" data-view="estudio" style="{world_style("estudio")}" aria-labelledby="estudio-title">
  <div class="wrap">
    {world_head(t, 2, "estudio")}
    <h2 class="h-xl" id="estudio-title" tabindex="-1">{e(d["title"])}</h2>
    <p class="lead">{e(d["sub"])}</p>
    <div class="study-grid">
      <article class="card degree">
        <p class="eyebrow w">{e(g["year_label"])}</p>
        <h3 class="h-lg">{e(g["name"])}</h3>
        <p class="muted">{e(g["school"])}</p>
        <ol class="years" aria-label="{e(g["year_label"])}">{years}</ol>
        <dl class="facts">{facts}</dl>
        <a href="#proyectos" data-tab="planner" class="inline-link">{e(g["link_text"])} →</a>
      </article>
      <article class="card english">
        <p class="eyebrow w">{e(en["title"])}</p>
        <p class="big-level">{e(en["level"])}</p>
        <p>{e(en["text"])}</p>
      </article>
    </div>
    <h3 class="h-md">{e(d["courses_title"])}</h3>
    <ul class="courses">{courses}</ul>
    {next_world(t, 2)}
  </div>
</section>'''


def view_quien(t):
    d = t['quien']
    about = ''.join(f'<p>{e(p)}</p>' for p in d['about'])
    traits = ''.join(f'<li>{e(x)}</li>' for x in d['traits'])
    hobbies = ''.join(f'<li><span class="emoji" aria-hidden="true">{em}</span>{e(name)}</li>' for em, name in d['hobbies'])
    code_items = ', '.join(f'<span class="str">"{e(x)}"</span>' for x in d['hobby_words'])
    langs = ' · '.join(f'<b>{e(a)}</b> {e(b)}' for a, b in d['langs'])
    recos = ''.join(f'''
        <figure class="reco"><blockquote>“{e(r["q"])}”</blockquote>
          <figcaption><span class="avatar">{e(r["ini"])}</span><span><strong>{e(r["name"])}</strong><small>{e(r["role"])}</small></span></figcaption></figure>'''
                    for r in d['recos'])
    return f'''
<section class="view view-world" id="v-quien" data-view="quien" style="{world_style("quien")}" aria-labelledby="quien-title">
  <div class="wrap">
    {world_head(t, 3, "quien")}
    <h2 class="h-xl" id="quien-title" tabindex="-1">{e(d["title"])}</h2>
    <div class="who">
      <div class="who-text">{about}
        {f'<ul class="traits">{traits}</ul>' if traits else ''}
        <p class="muted small who-meta">{langs}</p>
      </div>
      <div class="off">
        <p class="off-title">{e(d["off_title"])}</p>
        <pre class="code" aria-hidden="true"><span class="kw">const</span> {e(d["off_code_var"])} = [{code_items}];</pre>
        <ul class="hobbies">{hobbies}</ul>
      </div>
    </div>
    <h3 class="h-md">{e(d["reco_title"])}</h3>
    <div class="recos">{recos}
    </div>
    <p class="muted small">{e(d["reco_note"])}</p>
    {next_world(t, 3)}
  </div>
</section>'''


def view_contacto(t):
    d = t['contacto']
    return f'''
<section class="view view-contact" id="v-contacto" data-view="contacto" aria-labelledby="contacto-title">
  <div class="wrap">
    <div class="contact-card">
      <h2 class="h-xl" id="contacto-title" tabindex="-1">{e(d["title"])}</h2>
      <p class="lead">{e(d["sub"])}</p>
      <div class="contact-btns">
        <a href="mailto:{EMAIL}" class="btn btn-green btn-lg">{e(d["write"])} →</a>
        {ext(LINKEDIN, "LinkedIn", "btn btn-ghost-dark", t)}
        {ext(GH, "GitHub", "btn btn-ghost-dark", t)}
      </div>
      <div class="contact-btns">
        <a href="{t["cv"]}" download class="btn btn-ghost-dark">{e(t["ui"]["download_cv"])} ↓</a>
        <a href="{t["cv_other"]}" download class="btn btn-ghost-dark">{e(t["ui"]["cv_other"])} ↓</a>
      </div>
      <p class="contact-mod">{e(d["modality"])}</p>
    </div>
    <p class="back-center"><a href="#islas">← {e(t["ui"]["back_worlds"])}</a></p>
  </div>
</section>'''


def topbar(t):
    pills = ''.join(f'<a href="#{w["id"]}" data-nav="{w["id"]}" style="{world_style(w["id"])}">{e(w["title"])}</a>' for w in t['worlds'])
    other = 'ES' if t['lang'] == 'en' else 'EN'
    cur = t['lang'].upper()
    return f'''
<header class="topbar">
  <div class="topbar-in">
    <a href="#islas" class="logo">lucas<span>.</span>alonso</a>
    <nav class="pills" aria-label="{e(t["ui"]["menu_label"])}">{pills}</nav>
    <div class="top-r">
      <p class="lang" aria-label="{e(t["ui"]["lang_label"])}"><span aria-current="true">{cur}</span><a href="{t["other_path"]}" hreflang="{other.lower()}" class="lang-link">{other}</a></p>
      <a href="{t["cv"]}" download class="btn btn-ghost btn-sm hide-sm">{e(t["ui"]["cv"])} ↓</a>
      <a href="#contacto" data-nav="contacto" class="btn btn-dark btn-sm">{e(t["ui"]["contact"])}</a>
    </div>
  </div>
</header>'''


def bottombar(t):
    items = [('islas', t['ui']['worlds'])] + [(w['id'], w['title']) for w in t['worlds']]
    links = ''.join(f'<a href="#{i}" data-nav="{i}" style="{world_style(i) if i in WORLD_COLORS else "--w:#1B1A17"}">{icon(i, 22)}<span>{e(lbl)}</span></a>' for i, lbl in items)
    return f'<nav class="bottombar" aria-label="{e(t["ui"]["menu_label"])}">{links}</nav>'


CSS = open(os.path.join(os.path.dirname(__file__), 'site.css'), encoding='utf-8').read()
JS = open(os.path.join(os.path.dirname(__file__), 'site.js'), encoding='utf-8').read()


def page(t):
    ld = {"@context": "https://schema.org", "@type": "Person", "name": "Lucas Ezequiel Alonso", "alternateName": "Lucas Alonso",
          "jobTitle": "Semi Senior Full Stack Developer", "url": SITE + t['path'], "image": SITE + "/img/lucas-perfil-800.jpg",
          "address": {"@type": "PostalAddress", "addressLocality": "Buenos Aires", "addressCountry": "AR"},
          "alumniOf": {"@type": "CollegeOrUniversity", "name": "Universidad Abierta Interamericana"},
          "sameAs": [LINKEDIN, GH],
          "knowsAbout": ["Node.js", "NestJS", "TypeScript", "React", "Next.js", "PostgreSQL", "Supabase", "REST APIs", "QA", "AWS"]}
    titles = {w['id']: f'{w["title"]} · Lucas Alonso' for w in t['worlds']}
    titles.update({'inicio': t['title'], 'islas': f'{t["ui"]["worlds"]} · Lucas Alonso', 'contacto': f'{t["ui"]["contact"]} · Lucas Alonso'})
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["description"])}">
<meta name="theme-color" content="#F5F3EE">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["description"])}">
<meta property="og:image" content="{SITE}{t["og_image"]}?v=3">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{SITE}{t["path"]}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{t["og_image"]}?v=3">
<link rel="canonical" href="{SITE}{t["path"]}">
<link rel="alternate" hreflang="es" href="{SITE}/"><link rel="alternate" hreflang="en" href="{SITE}/en/"><link rel="alternate" hreflang="x-default" href="{SITE}/">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<script>document.documentElement.classList.add('js');</script>
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script>
<script defer src="/_vercel/insights/script.js"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body data-view="inicio">
<a class="skip" href="#islas">{e(t["ui"]["skip"])}</a>
{topbar(t)}
<main id="main">
{view_intro(t)}
{view_hub(t)}
{view_trabajo(t)}
{view_proyectos(t)}
{view_estudio(t)}
{view_quien(t)}
{view_contacto(t)}
</main>
<footer class="foot"><p>{e(t["footer"])}</p></footer>
{bottombar(t)}
<script>window.VIEW_TITLES={json.dumps(titles, ensure_ascii=False)};
{JS}</script>
</body>
</html>
'''


if __name__ == '__main__':
    for t, out in [(ES, 'index.html'), (EN, 'en/index.html')]:
        with open(os.path.join(ROOT, out), 'w', encoding='utf-8') as f:
            f.write(page(t))
        print('ok', out)
