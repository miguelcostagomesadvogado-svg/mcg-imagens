#!/usr/bin/env python3
"""Verifica a variedade de formatos e ângulos das peças (agenda/CRIATIVOS-META.md).

Uso: python3 publicar/variedade.py [dias_para_tras=14]
Lê agenda/*.json (por publicar) e agenda/publicado/*.json. Ignora os Reels de teste.
Avisos:
  - peça a partir de 2026-12-09 sem "formato" ou "angulo" (ou com valor desconhecido);
  - duas peças do mesmo dia com o mesmo ângulo;
  - dois carrosséis informativos seguidos com o mesmo formato;
  - ângulos que faltam nos últimos 7 dias.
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
        if ang:
            if ang in por_dia.setdefault(dia, {}):
                aviso(p, f'mesmo ângulo "{ang}" que {por_dia[dia][ang]} no mesmo dia')
            por_dia[dia][ang] = p["_nome"]
        if fmt in ROTACAO:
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

    prox = ROTACAO[0] if not ultimo_inf else ROTACAO[(ROTACAO.index(ultimo_inf[0]) + 1) % len(ROTACAO)]
    print(f"\nPróximo formato de carrossel informativo: {prox}")
    sys.exit(1 if avisos_pend else 0)


if __name__ == "__main__":
    main()
