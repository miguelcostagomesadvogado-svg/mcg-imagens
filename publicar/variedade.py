#!/usr/bin/env python3
"""Verifica a variedade de formatos e ângulos das peças (agenda/CRIATIVOS-META.md).

Uso: python3 publicar/variedade.py [dias_para_tras=14]
Lê agenda/*.json (por publicar) e agenda/publicado/*.json. Ignora os Reels de teste.
Avisos:
  - peça a partir de 2026-12-09 sem "formato" ou "angulo" (ou com valor desconhecido);
  - duas peças do mesmo dia com o mesmo ângulo;
  - dois carrosséis informativos seguidos com o mesmo formato;
  - ângulos que faltam nos últimos 7 dias;
  - peças em inglês/francês (campo "lingua", agenda/LINGUAS.md): palavras proibidas pelo Estatuto da OA,
    hashtags obrigatórias, bloco de contactos e nota final na língua certa; cadência da semana.
No fim diz qual é o próximo formato informativo da rotação.
Termina com código 1 se houver avisos nas peças ainda por publicar.
"""
import glob
import json
import os
import sys
from datetime import datetime, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANGULOS = ["funcional", "emocional", "prazo", "duvida-frequente", "problema-solucao", "sazonal"]
ROTACAO = ["lista", "perguntas-respostas", "antes-depois", "passo-a-passo", "tipos-de", "pov"]
OUTROS = ["historia", "pode-nao-pode", "como-trabalhamos", "mito-ou-lei", "reel-curto", "reel",
          "story", "mcg-semanal", "imagem"]
DESDE = "2026-12-09"


def carregar(dias):
    limite = (datetime.now() - timedelta(days=dias)).strftime("%Y-%m-%d")
    pecas = []
    for pasta, pendente in (("agenda", True), ("agenda/publicado", False)):
        for f in glob.glob(os.path.join(RAIZ, pasta, "*.json")):
            nome = os.path.basename(f)
            if "reel-teste" in nome:
                continue
            try:
                p = json.load(open(f, encoding="utf-8"))
            except Exception as e:
                print(f"ERRO a ler {nome}: {e}")
                continue
            if not isinstance(p, dict) or p.get("reel_teste") or "quando" not in p:
                continue
            if p["quando"][:10] < limite:
                continue
            p["_nome"], p["_pendente"] = nome, pendente
            pecas.append(p)
    return sorted(pecas, key=lambda p: p["quando"])


# agenda/LINGUAS.md (Dr. Miguel, 11 dez. 2026)
PROIBIDAS = {
    "en": ["specialist", "specialised", "specialized", "expert", "call us", "contact us", "book a", "book your",
           "message us", "dm us", "get in touch", "reach out", "guarantee", "we win", "we won", "free consultation",
           "consultation"],
    "fr": ["spécialiste", "spécialisé", "expert", "appelez", "contactez", "prenez rendez-vous", "écrivez-nous",
           "garanti", "gratuit", "nous gagnons", "consultation"],
}
OBRIGATORIO = {
    "en": ["Lawyer in Portugal (Advogado) · C.P. 11209P", "+351 960 225 890", "miguelcostagomes-11209P@adv.oa.pt",
           "It does not replace a lawyer's analysis", "Portuguese and English"],
    "fr": ["Avocat au Portugal (Advogado) · C.P. 11209P", "+351 960 225 890", "miguelcostagomes-11209P@adv.oa.pt",
           "Il ne remplace pas l'analyse", "Portugais et anglais · bonne compréhension du français"],
    "pt-en": ["Miguel Costa Gomes · Advogado · C.P. 11209P", "+351 960 225 890", "In English:"],
    "pt-fr": ["Miguel Costa Gomes · Advogado · C.P. 11209P", "+351 960 225 890", "En français :"],
}
CADENCIA = {"en": 2, "fr": 1}  # por semana (segunda a domingo), ver agenda/LINGUAS.md


def verificar_lingua(p):
    lg = p.get("lingua")
    if lg not in OBRIGATORIO:
        return [f'língua desconhecida "{lg}" (en, fr, pt-en ou pt-fr)']
    txt = (p.get("legenda", "") + "\n" + p.get("comentario", "")).lower()
    erros = []
    base = lg.split("-")[-1]
    for w in PROIBIDAS.get(base, []):
        if w in txt:
            erros.append(f'palavra proibida "{w}" (Estatuto da OA)')
    for w in OBRIGATORIO[lg]:
        if w.lower() not in txt:
            erros.append(f'falta «{w}» na legenda')
    tags = [t for t in p.get("legenda", "").split() if t.startswith("#")]
    if "#Portugal" not in tags or "#DefendaOsSeusDireitos" not in tags:
        erros.append("faltam #Portugal e #DefendaOsSeusDireitos")
    if len(tags) > 5:
        erros.append(f"{len(tags)} hashtags (máximo 5)")
    if p.get("tipo") in ("carrossel", "imagem") and not p.get("comentario"):
        erros.append("falta o primeiro comentário")
    if len(p.get("legenda", "")) > 2200:
        erros.append("legenda com mais de 2200 caracteres")
    return erros


def cadencia(pecas):
    hoje = datetime.now()
    seg = hoje - timedelta(days=hoje.weekday())
    for k, sem in (("esta semana", seg), ("próxima semana", seg + timedelta(days=7))):
        ini, fim = sem.strftime("%Y-%m-%d"), (sem + timedelta(days=6)).strftime("%Y-%m-%d")
        cont = {lg: sum(1 for p in pecas if p.get("lingua") == lg and ini <= p["quando"][:10] <= fim) for lg in CADENCIA}
        falta = [f"{lg} ({n}/{CADENCIA[lg]})" for lg, n in cont.items() if n < CADENCIA[lg]]
        print(f"  · línguas {k} ({ini} a {fim}): " + (", ".join(f"{lg} {n}" for lg, n in cont.items()))
              + (f" — faltam: {', '.join(falta)}" if falta else " — completo"))


def main():
    dias = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    pecas = carregar(dias)
    avisos_pend = 0

    def aviso(p, txt):
        nonlocal avisos_pend
        marca = "PENDENTE" if p["_pendente"] else "publicada"
        print(f"  ! [{marca}] {p['_nome']}: {txt}")
        if p["_pendente"]:
            avisos_pend += 1

    print(f"{'quando':16}  {'tipo':10} {'formato':20} {'angulo':17} ficheiro")
    for p in pecas:
        print(f"{p['quando']:16}  {p.get('tipo',''):10} {p.get('formato','-'):20} "
              f"{p.get('angulo','-'):17} {p['_nome']}{'  (por publicar)' if p['_pendente'] else ''}")

    print("\nAvisos:")
    por_dia = {}
    ultimo_inf = None
    for p in pecas:
        dia = p["quando"][:10]
        fmt, ang = p.get("formato"), p.get("angulo")
        if dia >= DESDE:
            if not fmt:
                aviso(p, 'falta "formato"')
            elif fmt not in ROTACAO + OUTROS:
                aviso(p, f'formato desconhecido "{fmt}"')
            if not ang:
                aviso(p, 'falta "angulo"')
            elif ang not in ANGULOS:
                aviso(p, f'ângulo desconhecido "{ang}"')
        if ang and p.get("serie") != "proximidade":  # Proximidade (fim de semana) é sempre emocional: não conta
            if ang in por_dia.setdefault(dia, {}):
                aviso(p, f'mesmo ângulo "{ang}" que {por_dia[dia][ang]} no mesmo dia')
            por_dia[dia][ang] = p["_nome"]
        if p.get("lingua"):
            for txt in verificar_lingua(p):
                aviso(p, txt)
        if fmt in ROTACAO and not p.get("lingua"):  # as peças EN/FR não contam para a rotação diária
            if ultimo_inf and ultimo_inf[0] == fmt:
                aviso(p, f'mesmo formato informativo "{fmt}" que {ultimo_inf[1]}')
            ultimo_inf = (fmt, p["_nome"])

    hoje = datetime.now().strftime("%Y-%m-%d")
    semana = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    usados = {p.get("angulo") for p in pecas if semana <= p["quando"][:10] <= hoje}
    faltam = [a for a in ANGULOS if a not in usados]
    if faltam and any(p.get("angulo") for p in pecas):
        print(f"  · ângulos sem peça nos últimos 7 dias: {', '.join(faltam)} (usar nos próximos dias)")
    if avisos_pend == 0:
        print("  (nenhum nas peças por publicar)")

    cadencia(pecas)

    prox = ROTACAO[0] if not ultimo_inf else ROTACAO[(ROTACAO.index(ultimo_inf[0]) + 1) % len(ROTACAO)]
    print(f"\nPróximo formato de carrossel informativo: {prox}")
    sys.exit(1 if avisos_pend else 0)


if __name__ == "__main__":
    main()
