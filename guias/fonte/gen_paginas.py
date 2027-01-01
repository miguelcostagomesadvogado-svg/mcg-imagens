#!/usr/bin/env python3
"""Gera as páginas dos guias no site (mcgadvogado.pt/guias/<slug>.html) a partir dos HTML de guias/fonte/.
Pedido do Dr. Miguel (21 dez. 2026): o link da mensagem abre uma página do site, com o botão
«Descarregar o guia em PDF» bem visível logo no topo, o menu do site, a área e as redes.
Uso: python3 gen_paginas.py <pasta do repositório mcg-advogado-site>"""
import glob, html, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = sys.argv[1]
B = "https://mcgadvogado.pt/"
AREA = {
    "acidente-de-trabalho": ("acidentes-de-trabalho.html", "Acidentes de trabalho"),
    "acidente-de-trabalho-falta-de-seguranca": ("acidentes-de-trabalho.html", "Acidentes de trabalho"),
    "acidente-de-viacao": ("acidentes-de-viacao.html", "Acidentes de viação"),
    "arguido": ("defesa-criminal.html", "Defesa criminal"),
    "consulta-juridica": ("consulta-juridica.html", "Consulta jurídica"),
    "despedimento": ("direito-do-trabalho.html", "Direito do trabalho"),
    "divorcio": ("familia-e-menores.html", "Família e menores"),
    "responsabilidades-parentais": ("familia-e-menores.html", "Família e menores"),
    "pensao-de-alimentos": ("familia-e-menores.html", "Família e menores"),
    "emigrantes-assuntos-em-portugal": ("portugueses-no-estrangeiro.html", "Emigrantes"),
    "heranca-emigrantes": ("partilhas-e-herancas.html", "Partilhas e heranças"),
    "senhorios-rendas-em-atraso": ("arrendamento.html", "Arrendamento"),
    "reclamar-de-seguradora": ("consulta-juridica.html", "Consulta jurídica"),
    "fraude-bancaria": ("consulta-juridica.html", "Consulta jurídica"),
    "avencas": ("avencas.html", "Avenças"),
}
ORDEM = ["acidente-de-trabalho", "acidente-de-trabalho-falta-de-seguranca", "acidente-de-viacao", "reclamar-de-seguradora", "despedimento",
         "divorcio", "responsabilidades-parentais", "pensao-de-alimentos", "heranca-emigrantes",
         "emigrantes-assuntos-em-portugal", "arguido", "senhorios-rendas-em-atraso", "fraude-bancaria", "avencas", "consulta-juridica"]

molde = open(os.path.join(SITE, "divorcio.html"), encoding="utf-8").read()
TOPO = molde[molde.index('<a class="skip"'):molde.index('<main id="conteudo">')]
TOPO = TOPO.replace('href="en/divorcio.html"', 'href="en/"')
FIM = molde[molde.index('<footer class="foot">'):]

CSS = """<style>
.g-pdf{font-size:1.05rem;padding:.95rem 1.5rem}
.g-pts{list-style:none;margin:0;padding:0;display:grid;gap:1.6rem;counter-reset:g}
.g-pts>li{display:grid;grid-template-columns:2.6rem minmax(0,1fr);gap:.9rem;counter-increment:g}
.g-pts>li:before{content:counter(g);width:2.6rem;height:2.6rem;border-radius:50%;background:#14223b;color:#e3c167;display:grid;place-items:center;font-family:'Libre Caslon Text',serif;font-weight:700;font-size:1.15rem}
.g-pts h2{font-size:1.25rem;margin:.25rem 0 .35rem;text-align:left}
.g-pts p,.g-pts ul{margin:0}.g-pts ul{padding-left:1.1rem;display:grid;gap:.35rem}
.g-pts .lei{font-weight:600;font-size:.92rem}
.g-outros{margin:0;padding:0;list-style:none;display:grid;gap:.5rem}
</style>"""


def ler(slug):
    s = open(os.path.join(AQUI, slug + ".html"), encoding="utf-8").read()
    titulo = html.unescape(re.search(r"<title>(.*?)</title>", s).group(1))
    intro = re.search(r'<div class="topo">.*?</h1>\s*<p>(.*?)</p>', s, re.S).group(1)
    pts = re.findall(r'<div class="it"><div class="n">\d+</div><div><h2>(.*?)</h2>(.*?)</div></div>', s, re.S)
    cx = re.search(r'<div class="caixa"><h3>(.*?)</h3><ul>(.*?)</ul>', s, re.S)
    return dict(slug=slug, titulo=titulo, intro=intro, pts=pts, cx_t=cx.group(1), cx=re.findall(r"<li>(.*?)</li>", cx.group(2), re.S))


def cabeca(titulo, desc, url, extra=""):
    t = html.escape(titulo, quote=True); d = html.escape(re.sub(r"<[^>]+>", "", desc), quote=True)
    return f"""<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<base href="{B}">
<title>{t} | Guia MCG Advogado</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_PT">
<meta property="og:site_name" content="MCG Advogado">
<meta property="og:title" content="{t} | Guia MCG Advogado">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{B}img/miguel-costa-gomes-advogado.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&family=Public+Sans:wght@400;500;600&display=swap">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#14223b">
<link rel="stylesheet" href="style.css">
{CSS}{extra}
</head>
<body>
"""


def pagina(g, todos):
    slug = g["slug"]; url = f"{B}guias/{slug}.html"; pdf = f"guias/{slug}.pdf"
    area, area_n = AREA[slug]
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": g["titulo"], "inLanguage": "pt-PT",
          "url": url, "dateModified": "2026-12-21", "author": {"@id": B + "#miguel-costa-gomes"},
          "publisher": {"@id": B + "#escritorio"}, "isPartOf": {"@id": B + "#site"}}
    botao = f'<a class="btn g-pdf" href="{pdf}" download>Descarregar o guia em PDF</a>'
    pts = "".join(f"<li><div><h2>{h}</h2>{c}</div></li>" for h, c in g["pts"])
    outros = "".join(f'<li><a href="guias/{o["slug"]}.html">{o["titulo"]}</a></li>' for o in todos if o["slug"] != slug)
    return (cabeca(g["titulo"], g["intro"], url, f'\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
            + TOPO + f"""<main id="conteudo">
<section class="hero hero-area"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="./">Início</a> <span aria-hidden="true">/</span> <a href="guias/">Guias</a> <span aria-hidden="true">/</span> {g["titulo"]}</nav>
  <p class="h1-kicker">Guia MCG Advogado · dezembro de 2026</p>
  <h1>{g["titulo"]}</h1>
  <p class="lead">{g["intro"]}</p>
  <div class="actions">{botao}</div>
  <p class="small">O guia completo está nesta página. O PDF tem duas páginas e é o mesmo texto, para guardar ou imprimir.</p>
</div></section>

<section class="band"><div class="wrap two">
  <div>
    <ol class="g-pts">{pts}</ol>
  </div>
  <div class="stack">
    <aside class="card" aria-label="{g["cx_t"]}">
      <p class="eyebrow">{g["cx_t"]}</p>
      <ul class="docs">{"".join(f"<li>{x}</li>" for x in g["cx"])}</ul>
    </aside>
    <aside class="card card-plain" aria-label="Guardar o guia">
      <p class="eyebrow">Guardar o guia</p>
      <div class="actions">{botao}</div>
      <p class="small">Mais sobre este tema: <a href="{area}">{area_n}</a>.</p>
    </aside>
    <aside class="card card-plain" aria-label="Quem escreveu este guia">
      <p class="eyebrow">Quem escreveu este guia</p>
      <p><b>Miguel Costa Gomes</b>, advogado com a cédula profissional 11209P e mais de 20 anos de prática em tribunal.</p>
      <p class="small">Informação geral, atualizada em dezembro de 2026. Não dispensa a análise do caso concreto por um advogado.</p>
    </aside>
  </div>
</div></section>

<section class="band band-soft"><div class="wrap">
  <h2>Outros guias</h2>
  <ul class="g-outros">{outros}</ul>
</div></section>
</main>
""" + FIM)


def indice(todos):
    url = B + "guias/"
    itens = "".join(f'<li><a href="guias/{o["slug"]}.html"><b>{o["titulo"]}</b></a><br><span class="small">{o["intro"]}</span></li>' for o in todos)
    return (cabeca("Guias práticos", "Guias em linguagem simples sobre acidentes de trabalho e de viação, despedimento, divórcio, filhos, pensão de alimentos, heranças, arrendamento, defesa criminal e outros.", url)
            + TOPO + f"""<main id="conteudo">
<section class="hero hero-area"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="./">Início</a> <span aria-hidden="true">/</span> Guias</nav>
  <p class="h1-kicker">Guias MCG Advogado</p>
  <h1>Guias práticos, passo a passo</h1>
  <p class="lead">Guias curtos, em linguagem simples, para ler aqui ou descarregar em PDF.</p>
</div></section>
<section class="band"><div class="wrap">
  <ul class="g-outros" style="gap:1.2rem">{itens}</ul>
</div></section>
</main>
""" + FIM)


todos = [ler(s) for s in ORDEM]
assert len(todos) == len(glob.glob(os.path.join(AQUI, "*.html"))), "há guias em fonte/ fora da lista ORDEM"
for g in todos:
    assert g["pts"] and g["cx"], g["slug"]
    open(os.path.join(SITE, "guias", g["slug"] + ".html"), "w", encoding="utf-8").write(pagina(g, todos))
open(os.path.join(SITE, "guias", "index.html"), "w", encoding="utf-8").write(indice(todos))
print(len(todos), "páginas +", "índice")
