"""Publicação automática no Instagram e no Facebook (MCG Advogado).

Corre numa GitHub Action de 15 em 15 minutos. Lê os ficheiros agenda/*.json,
publica os que estão aprovados e cuja hora (Lisboa) já chegou, e regista o
resultado. Usa só a API oficial da Meta (Graph API).

Segredos necessários no GitHub (Settings > Secrets and variables > Actions):
  META_TOKEN   token de acesso da Página do Facebook (de longa duração)
  IG_USER_ID   id da conta profissional do Instagram ligada à Página
  FB_PAGE_ID   id da Página do Facebook
Opcional (variável): GRAPH_VERSION, por omissão v25.0
"""

import datetime as dt
import glob
import json
import re
import os
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

LX = ZoneInfo("Europe/Lisbon")
# CONTA_DIR: pasta-base da conta (vazio = MCG)
CONTA_DIR = os.environ.get("CONTA_DIR", "").strip().strip("/")
_base = (lambda x: os.path.join(CONTA_DIR, x) if CONTA_DIR else x)
AGENDA = _base("agenda")
MAX_ATRASO_H = 6  # peças com mais atraso não saem sozinhas (vão para agenda/atrasadas)
MAX_TENTATIVAS = 3
# Horas por rede (publicar/horarios.json, só MCG): {"facebook": {"20:00": "17:00"}} faz com que
# uma peça marcada para as 20:00 nas duas redes saia no Facebook às 17:00 e no Instagram às 20:00.
try:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "horarios.json"), encoding="utf-8") as _f:
        HORARIOS = {} if CONTA_DIR else json.load(_f)
except (OSError, ValueError):
    HORARIOS = {}

def _limpar_token(t):
    """Aceita o token mesmo que tenha sido colado com aspas, vírgula ou com o prefixo "access_token":."""
    t = (t or "").strip()
    if ":" in t:
        t = t.split(":")[-1]
    return t.strip().strip(",").strip().strip('"').strip("'").strip()


TOKEN = _limpar_token(os.environ.get("META_TOKEN", ""))
IG = os.environ.get("IG_USER_ID", "").strip()
PAGE = os.environ.get("FB_PAGE_ID", "").strip()
VER = os.environ.get("GRAPH_VERSION", "").strip() or "v25.0"
REPO = os.environ.get("GITHUB_REPOSITORY", "miguelcostagomesadvogado-svg/mcg-imagens")
BRANCH = os.environ.get("GITHUB_REF_NAME", "main")
API = f"https://graph.facebook.com/{VER}"


class ErroMeta(Exception):
    pass


def agora():
    return dt.datetime.now(LX)


def url_imagem(caminho):
    return f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{urllib.parse.quote(caminho)}"


def pedido(metodo, caminho, dados=None):
    dados = dict(dados or {})
    dados["access_token"] = TOKEN
    corpo = urllib.parse.urlencode(dados).encode()
    url = f"{API}/{caminho}"
    if metodo == "GET":
        req = urllib.request.Request(url + "?" + corpo.decode())
    else:
        req = urllib.request.Request(url, data=corpo, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        txt = e.read().decode(errors="replace")
        try:
            msg = json.loads(txt).get("error", {}).get("message", txt)
        except Exception:
            msg = txt
        raise ErroMeta(f"{caminho}: {msg}") from None


# ---------- Instagram ----------

def ig_esperar(cid, tentativas=40):
    for _ in range(tentativas):
        st = pedido("GET", cid, {"fields": "status_code"}).get("status_code")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            raise ErroMeta(f"contentor {cid} com estado {st}")
        time.sleep(5)
    raise ErroMeta(f"contentor {cid} não ficou pronto a tempo")


def limitar_hashtags(leg, maximo=5):
    """O Instagram só aceita 5 hashtags: mantém as 5 primeiras e retira as restantes."""
    vistos = [0]
    def troca(m):
        vistos[0] += 1
        return m.group(0) if vistos[0] <= maximo else ""
    leg = re.sub(r"(?<!\S)#\w+", troca, leg)
    return re.sub(r"[ \t]+(\n|$)", r"\1", re.sub(r"[ \t]{2,}", " ", leg))


def ig_publicar(peca):
    tipo, imgs, leg = peca["tipo"], peca.get("imagens", []), limitar_hashtags(peca.get("legenda", ""))
    if tipo == "texto":
        return None  # o Instagram não aceita publicações só com texto
    if tipo == "story":
        ids = []
        for i in imgs:
            c = pedido("POST", f"{IG}/media", {"image_url": url_imagem(i), "media_type": "STORIES"})["id"]
            ig_esperar(c)
            ids.append(pedido("POST", f"{IG}/media_publish", {"creation_id": c})["id"])
        return ",".join(ids)
    if tipo == "imagem" or len(imgs) == 1:
        c = pedido("POST", f"{IG}/media", {"image_url": url_imagem(imgs[0]), "caption": leg})["id"]
        ig_esperar(c)
        return pedido("POST", f"{IG}/media_publish", {"creation_id": c})["id"]
    if tipo == "reel":
        c = ig_contentor_reel(peca, leg)
        return pedido("POST", f"{IG}/media_publish", {"creation_id": c})["id"]
    if tipo == "carrossel":
        filhos = []
        for i in imgs[:20]:
            c = pedido("POST", f"{IG}/media", {"image_url": url_imagem(i), "is_carousel_item": "true"})["id"]
            filhos.append(c)
        for c in filhos:
            ig_esperar(c)
        c = pedido("POST", f"{IG}/media", {"media_type": "CAROUSEL", "children": ",".join(filhos), "caption": leg})["id"]
        ig_esperar(c)
        return pedido("POST", f"{IG}/media_publish", {"creation_id": c})["id"]
    raise ErroMeta(f"tipo desconhecido: {tipo}")


def ig_contentor_reel(peca, leg):
    """Cria o contentor do Reel no Instagram e espera que o vídeo fique processado (até ~10 min)."""
    dados = {"media_type": "REELS", "video_url": url_imagem(peca["video"]), "caption": leg, "share_to_feed": "true"}
    if peca.get("reel_teste"):
        # Reel de teste (decisão do Dr. Miguel, 5 dez. 2026): só é mostrado a quem não segue a conta e não aparece
        # no perfil. Passagem ao perfil MANUAL: é o Dr. Miguel que carrega em «Partilhar com todos» na aplicação.
        dados.pop("share_to_feed")
        dados["trial_params"] = json.dumps({"graduation_strategy": "MANUAL"})
    if peca.get("conteudo_ia"):
        # etiqueta da Meta «conteúdo feito com IA» (Dr. Miguel, 2 jan. 2027: ligá-la sempre nos Reels com avatar)
        dados["is_ai_generated"] = "true"
    if peca.get("capa"):
        # capa desenhada (imagem); prevalece sobre capa_ms (21 dez. 2026: capas com a boca a meio de uma palavra)
        dados["cover_url"] = url_imagem(peca["capa"])
    elif peca.get("capa_ms") is not None:
        dados["thumb_offset"] = str(int(peca["capa_ms"]))
    c = pedido("POST", f"{IG}/media", dados)["id"]
    ig_esperar(c, tentativas=120)
    return c


# ---------- Facebook ----------

def fb_reel(peca, leg, so_testar=False):
    """Reel na Página do Facebook (API de Reels: início, envio do ficheiro, fim). Com so_testar, não chega a publicar."""
    vid = pedido("POST", f"{PAGE}/video_reels", {"upload_phase": "start"})["video_id"]
    # Envia o ficheiro do próprio repositório (a Action tem-no em disco); não depende do robots.txt do GitHub.
    with open(peca["video"], "rb") as fh:
        corpo = fh.read()
    req = urllib.request.Request(
        f"https://rupload.facebook.com/video-upload/{VER}/{vid}", data=corpo, method="POST",
        headers={"Authorization": f"OAuth {TOKEN}", "offset": "0", "file_size": str(len(corpo)),
                 "Content-Type": "application/octet-stream"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            res = json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        raise ErroMeta(f"envio do Reel ao Facebook: {e.read().decode(errors='replace')[:300]}") from None
    if not res.get("success", True):
        raise ErroMeta(f"envio do Reel ao Facebook: {res}")
    if so_testar:
        return pedido("GET", vid, {"fields": "status"}).get("status")
    if peca.get("capa"):
        fb_capa(vid, peca["capa"])
    fim = {"upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED", "description": leg}
    if peca.get("conteudo_ia"):
        fim["is_ai_generated"] = "true"  # etiqueta da Meta «conteúdo feito com IA»
    r = pedido("POST", f"{PAGE}/video_reels", fim)
    if not r.get("success", True):
        raise ErroMeta(f"fim do Reel no Facebook: {r}")
    return vid


def fb_capa(vid, caminho):
    """Põe a capa desenhada no Reel do Facebook. Se a Meta recusar, o Reel sai com a capa automática."""
    limite = "----mcgcapa"
    with open(caminho, "rb") as fh:
        img = fh.read()
    corpo = (f"--{limite}\r\nContent-Disposition: form-data; name=\"is_preferred\"\r\n\r\ntrue\r\n"
             f"--{limite}\r\nContent-Disposition: form-data; name=\"source\"; filename=\"capa.jpg\"\r\n"
             f"Content-Type: image/jpeg\r\n\r\n").encode() + img + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(f"{API}/{vid}/thumbnails", data=corpo, method="POST",
                                 headers={"Authorization": f"OAuth {TOKEN}",
                                          "Content-Type": f"multipart/form-data; boundary={limite}"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            print("capa do Reel no Facebook:", r.read().decode()[:200])
    except Exception as e:  # noqa: BLE001
        msg = e.read().decode(errors="replace")[:300] if hasattr(e, "read") else str(e)
        print("AVISO: a Meta recusou a capa do Reel no Facebook; fica a automática.", msg)


def fb_foto(caminho, extra):
    """Envia uma fotografia para a Página. Primeiro pelo URL; se a Meta não a conseguir ir buscar
    («Missing or invalid image file», como a 27 dez. 2026), envia o próprio ficheiro."""
    try:
        return pedido("POST", f"{PAGE}/photos", {"url": url_imagem(caminho), **extra})
    except ErroMeta as e:
        if "image" not in str(e).lower() or not os.path.exists(caminho):
            raise
        print("AVISO: o Facebook não leu o URL da imagem; envio o ficheiro.", caminho)
    limite = "----mcgfoto"
    partes = b""
    for k, v in {**extra, "access_token": TOKEN}.items():
        partes += f"--{limite}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n".encode() + str(v).encode() + b"\r\n"
    with open(caminho, "rb") as fh:
        img = fh.read()
    partes += (f"--{limite}\r\nContent-Disposition: form-data; name=\"source\"; filename=\"foto.jpg\"\r\n"
               f"Content-Type: image/jpeg\r\n\r\n").encode() + img + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(f"{API}/{PAGE}/photos", data=partes, method="POST",
                                 headers={"Content-Type": f"multipart/form-data; boundary={limite}"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        txt = e.read().decode(errors="replace")
        try:
            msg = json.loads(txt).get("error", {}).get("message", txt)
        except Exception:
            msg = txt
        raise ErroMeta(f"{PAGE}/photos (ficheiro): {msg}") from None


def fb_publicar(peca):
    tipo, imgs, leg = peca["tipo"], peca.get("imagens", []), limitar_hashtags(peca.get("legenda", ""))
    if tipo == "texto":
        return pedido("POST", f"{PAGE}/feed", {"message": leg})["id"]
    if tipo == "story":
        ids = []
        for i in imgs:
            foto = pedido("POST", f"{PAGE}/photos", {"url": url_imagem(i), "published": "false"})["id"]
            r = pedido("POST", f"{PAGE}/photo_stories", {"photo_id": foto})
            ids.append(str(r.get("post_id") or r.get("id") or foto))
        return ",".join(ids)
    if tipo == "imagem" or len(imgs) == 1:
        r = fb_foto(imgs[0], {"message": leg})
        return r.get("post_id") or r["id"]
    if tipo == "reel":
        return fb_reel(peca, leg)
    if tipo == "carrossel":
        dados = {"message": leg}
        for n, i in enumerate(imgs):
            foto = fb_foto(i, {"published": "false"})["id"]
            dados[f"attached_media[{n}]"] = json.dumps({"media_fbid": foto})
        return pedido("POST", f"{PAGE}/feed", dados)["id"]
    raise ErroMeta(f"tipo desconhecido: {tipo}")


# ---------- primeiro comentário ----------

def comentar(peca, rede, rid):
    """Escreve o primeiro comentário (campo 'comentario') logo a seguir à publicação.
    Não se aplica a stories. Uma falha aqui nunca anula a publicação: fica registada."""
    texto = (peca.get("comentario") or "").strip()
    if not texto or peca.get("tipo") == "story" or not rid or rid == "não aplicável":
        return None
    feitos = peca.setdefault("comentado", {})
    if rede in feitos:
        return None
    time.sleep(5)  # dá tempo à publicação para ficar disponível
    try:
        cid = pedido("POST", f"{rid}/comments", {"message": texto}).get("id")
        feitos[rede] = cid or "ok"
        print(f"Comentário OK {rede} {cid}")
        return None
    except ErroMeta as e:
        msg = f"{agora():%Y-%m-%d %H:%M} {rede}: {e}"
        peca.setdefault("erros_comentario", []).append(msg)
        print(f"Comentário ERRO {msg}")
        return msg


# ---------- Caixinha de perguntas: recolha semanal dos comentários ----------

PERGUNTAS = _base("perguntas")


def recolher_perguntas(forcar=False):
    """Ao domingo (a partir das 04h00), junta as dúvidas deixadas nos comentários das
    publicações dos últimos 7 dias em perguntas/AAAA-MM-DD.md, para a "Pergunta da semana".
    Privacidade (Dr. Miguel, 31 dez. 2026): guarda só quantas perguntas há em cada publicação, nunca o texto."""
    hoje = agora()
    if not forcar and (hoje.weekday() != 6 or hoje.hour < 4):
        return None
    destino = os.path.join(PERGUNTAS, f"{hoje:%Y-%m-%d}.md")
    if os.path.exists(destino):
        return None
    limite = hoje - dt.timedelta(days=7)
    contagem, vistos = {}, set()
    for caminho in sorted(glob.glob(os.path.join(AGENDA, "publicado", "*.json"))):
        with open(caminho, encoding="utf-8") as f:
            peca = json.load(f)
        if peca.get("tipo") == "story" or not peca.get("publicado_em"):
            continue
        try:
            quando_pub = dt.datetime.strptime(peca["publicado_em"], "%Y-%m-%d %H:%M").replace(tzinfo=LX)
        except ValueError:
            continue
        if quando_pub < limite:
            continue
        proprios = {(peca.get("comentario") or "").strip()}
        for rede, rid in (peca.get("feito") or {}).items():
            if not rid or rid == "não aplicável":
                continue
            try:
                if rede == "instagram":
                    dados = pedido("GET", f"{rid}/comments", {"fields": "text,username", "limit": "100"}).get("data", [])
                    itens = [(c.get("text") or "") for c in dados if c.get("username") != "mcg.advogado"]
                else:
                    dados = pedido("GET", f"{rid}/comments", {"fields": "message,from", "limit": "100"}).get("data", [])
                    itens = [(c.get("message") or "") for c in dados if (c.get("from") or {}).get("id") != PAGE]
            except ErroMeta as e:
                print(f"Perguntas: não li {rede} {rid}: {e}")
                continue
            for t in itens:
                t = re.sub(r"@[\w.]+", "", t).strip()
                if len(t) < 15 or "?" not in t or t in proprios:
                    continue
                chave = t.lower()
                if chave in vistos:
                    continue
                vistos.add(chave)
                contagem[(os.path.basename(caminho)[:-5], rede)] = contagem.get((os.path.basename(caminho)[:-5], rede), 0) + 1
    os.makedirs(PERGUNTAS, exist_ok=True)
    linhas = [f"# Perguntas da semana até {hoje:%d/%m/%Y}", "",
              "Contagem automática. O texto das perguntas não se guarda aqui: ler nos comentários da publicação.",
              "Responder sempre em termos gerais, sem identificar quem perguntou.", ""]
    if contagem:
        for (origem, rede), n in contagem.items():
            linhas.append(f"- ({origem}) {rede}: {n} pergunta(s)")
    else:
        linhas.append("- (nenhuma pergunta nos comentários desta semana)")
    with open(destino, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print(f"Perguntas guardadas em {destino}: {sum(contagem.values())}")
    return destino


# ---------- Comentários dos seguidores: recolha e respostas aprovadas ----------
# comentarios/pendentes/<rede>-<id>.json  -> comentários à espera de resposta
#   o Claude escreve "resposta"; o Dr. Miguel aprova -> "aprovado": true -> a Action responde
#   "ignorar": true -> arquiva sem responder
# comentarios/respondidos/ e comentarios/ignorados/ -> arquivo
# PRIVACIDADE (repositório público; decisão do Dr. Miguel de 31 dez. 2026): NUNCA guardar aqui o texto dos
# comentários, nem nomes, nem @. Guarda-se só o registo (IDs, datas, estado) e a ligação à publicação; o texto
# lê-se na própria rede. O nome do ficheiro impede guias e respostas repetidas: não apagar os registos.

COMENT = _base("comentarios")
DIAS_COMENT = 7
MIN_ENTRE_RECOLHAS = 10


def _ja_tratado(nome):
    return any(os.path.exists(os.path.join(COMENT, d, nome)) for d in ("pendentes", "respondidos", "ignorados", "guias-enviados"))


# ---------- guias por palavra-chave (decisão do Dr. Miguel de 1 e 2 dez. 2026) ----------
# Quem comenta a palavra-chave de um guia ATIVO (guias/guias.json) recebe-o sozinho:
# só por mensagem privada (Direct/Messenger; exige pages_messaging e instagram_manage_messages no token), com uma
# resposta pública a avisar que seguiu. Se a Meta recusar o Direct, NÃO se responde em público (regra do Dr. Miguel):
# o comentário fica em comentarios/pendentes/ para se ver.
# Fica registado em comentarios/guias-enviados/. Só guias com "ativo": true (aprovados pelo Dr. Miguel).
GUIAS = _base("guias")


def antigas():
    """Publicações antigas com palavras próprias (comentarios/publicacoes-antigas.json, Dr. Miguel, 26 dez. 2026)."""
    try:
        with open(os.path.join(COMENT, "publicacoes-antigas.json"), encoding="utf-8") as f:
            return json.load(f).get("publicacoes", [])
    except (OSError, ValueError):
        return []


def rotulo(pid, texto):
    """Nome da publicação nos registos: a etiqueta fixa das antigas (não muda se a legenda for editada) ou a 1.ª linha."""
    for a in antigas():
        if pid in (a.get("instagram"), a.get("facebook")):
            return a["etiqueta"]
    return (texto or "").split("\n")[0][:120]


def procurar_antigas():
    """Só leitura: mostra os IDs das publicações cuja legenda contém o texto "procurar" (para preencher a lista)."""
    for a in antigas():
        alvo = _norm(a.get("procurar"))
        for ponto, campo, campos in ((f"{IG}/media", "caption", "id,caption,permalink,timestamp,comments_count"),
                                     (f"{PAGE}/published_posts", "message", "id,message,permalink_url,created_time")):
            dados, n, achados = {"fields": campos, "limit": "100" if campo == "caption" else "50"}, 0, 0
            try:
                for _ in range(20):
                    d = pedido("GET", ponto, dados)
                    for x in d.get("data", []):
                        n += 1
                        if alvo and alvo in _norm(x.get(campo)):
                            achados += 1
                            print(f"ANTIGA {ponto.split('/')[-1]} n.º {n}: {x['id']} | {x.get('timestamp') or x.get('created_time')} | "
                                  f"coment={x.get('comments_count')} | {x.get('permalink') or x.get('permalink_url')} | {(x.get(campo) or '')[:90]!r}")
                    prox = ((d.get("paging") or {}).get("cursors") or {}).get("after")
                    if not prox or not (d.get("paging") or {}).get("next"):
                        break
                    dados["after"] = prox
            except ErroMeta as e:
                print(f"ANTIGA {ponto.split('/')[-1]}: ERRO {e}")
            print(f"ANTIGA {ponto.split('/')[-1]}: {achados} encontradas em {n}")
        for rede in ("instagram", "facebook"):
            if a.get(rede):
                try:
                    k = len(pedido("GET", f"{a[rede]}/comments", {"fields": "id", "limit": "50"}).get("data", []))
                    print(f"ANTIGA leitura {rede} {a[rede]}: ok ({k} comentários)")
                except ErroMeta as e:
                    print(f"ANTIGA leitura {rede} {a[rede]}: ERRO {e}")


def _norm(t):
    import unicodedata
    t = unicodedata.normalize("NFD", (t or "").lower())
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    return " ".join(re.sub(r"[^a-z0-9 ]", " ", t).split())


def guia_pedido(texto, pub_txt=None):
    """Devolve o guia pedido no comentário (ou None). Só comentários curtos, para não apanhar conversas.
    Um guia com "so_em" só conta nos comentários a publicações cuja 1.ª linha contenha um desses textos
    (ex.: «Bom Natal» só no Reel de Natal de 23 dez. 2026, para não responder a votos de boas festas noutras peças)."""
    caminho = os.path.join(GUIAS, "guias.json")
    if not os.path.exists(caminho):
        return None
    try:
        with open(caminho, encoding="utf-8") as f:
            guias = json.load(f)
    except ValueError as e:
        print(f"Guias: guias.json inválido ({e})")
        return None
    def sing(t):  # «acidentes» -> «acidente», «emigrantes» -> «emigrante»
        return " ".join(w[:-1] if len(w) > 4 and w.endswith("s") else w for w in t.split())
    nt = _norm(texto)
    if not nt or len(nt.split()) > 6:
        return None
    nt = sing(nt)
    for g in guias:
        if not g.get("ativo") or not g.get("link"):
            continue
        if g.get("so_em") and not any(_norm(x) in _norm(pub_txt or "") for x in g["so_em"]):
            continue
        if any(f" {_norm(x)} " in f" {_norm(texto)} " for x in g.get("exceto", [])):
            continue  # ex.: «obrigado pelo guia» não é um pedido
        for frase in [g["palavra"]] + list(g.get("aceita", [])):
            if f" {sing(_norm(frase))} " in f" {nt} ":
                return g
    return None


def enviar_guia(rede, alvo, item, g, pub_txt, link_pub):
    titulo, link = g["titulo"], g["link"]
    reg = {"rede": rede, "alvo": alvo, "comentario_id": item[0],
           "quando": item[3].strftime("%Y-%m-%d %H:%M"), "publicacao": pub_txt, "link": link_pub,
           "guia": g["palavra"], "tratado_em": f"{agora():%Y-%m-%d %H:%M}"}
    # Pedido do Dr. Miguel (21 dez. 2026): além do guia, pedir gosto, guardar, partilhar e seguir a página.
    privado = (f"Olá! Aqui tem o guia «{titulo}»:\n{link}\n\n"
               "Se o guia lhe for útil, deixe um gosto na publicação, guarde-a e partilhe-a com quem possa precisar. "
               "Siga também a página, para ver as próximas publicações e os novos guias. "
               "Assim conseguimos ajudar mais pessoas a conhecer os seus direitos.\n\n"
               "Miguel Costa Gomes · Advogado · C.P. 11209P\n"
               "Informação geral. Não dispensa a análise do caso concreto por um advogado.")
    # Seguimento (Dr. Miguel, 24 dez. 2026): a mensagem do guia é a única privada que a Meta deixa enviar por
    # comentário, por isso a pergunta à pessoa vai dentro dela. Só com guias/seguimento.json ativo.
    seg = _seguimento_cfg()
    if seg and (seg.get("pergunta") or "").strip() and not g.get("privado") and g["palavra"] not in seg.get("excluir", []):
        privado = privado.replace("\n\nSe o guia lhe for útil", f"\n\n{seg['pergunta'].strip()}\n\nSe o guia lhe for útil", 1)
        reg["pergunta"] = True
    if g.get("privado"):  # texto próprio do guia (ex.: FERRAMENTAS e BOM NATAL, em «tu», Dr. Miguel, 23 dez. 2026)
        privado = g["privado"].replace("{link}", link)
    destino = json.dumps({"comment_id": item[0]})
    for conta in ([PAGE, IG] if rede == "instagram" else [PAGE]):
        try:
            pedido("POST", f"{conta}/messages", {"recipient": destino, "message": json.dumps({"text": privado})})
            reg["privado"] = "enviado"
            reg.pop("privado_erro", None)
            break
        except ErroMeta as e:
            reg["privado_erro"] = str(e)[:300]
    # Regra do Dr. Miguel (2 dez. 2026): o guia só segue por Direct. Nunca responder em público com o endereço.
    publico = "Enviei-lhe o guia por mensagem privada. Se não o vir, espreite os pedidos de mensagem."
    publico = g.get("publico") or publico
    try:
        if reg.get("privado") != "enviado":
            raise ErroMeta("mensagem privada não enviada; sem resposta pública")
        ponto = f"{item[0]}/replies" if rede == "instagram" else f"{item[0]}/comments"
        reg["resposta_id"] = pedido("POST", ponto, {"message": publico}).get("id")
        reg["resposta"] = publico
    except ErroMeta as e:
        reg["resposta_erro"] = str(e)[:300]
    pasta = "guias-enviados" if reg.get("privado") else "pendentes"
    if pasta == "pendentes":  # nada saiu: fica à vista para resposta à mão
        reg.update({"resposta": "", "aprovado": False})
    os.makedirs(os.path.join(COMENT, pasta), exist_ok=True)
    with open(os.path.join(COMENT, pasta, f"{rede}-{item[0]}.json"), "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
    print(f"Guia {g['palavra']} ({rede} {item[0]}): privado {reg.get('privado') or 'NÃO'} | resposta pública {'sim' if reg.get('resposta_id') else 'NÃO'}")


# ---------- seguimento dos guias (decisão do Dr. Miguel de 24 dez. 2026) ----------
# Objetivo: quem recebeu um guia e não voltou a escrever tem um segundo contacto, dois dias depois.
# LIMITE DA META: por cada comentário só se pode enviar UMA mensagem privada (a do guia). Uma segunda só é
# possível se a pessoa responder, e nas 24 horas seguintes. Por isso o seguimento tem duas partes:
#   1) «pergunta»: frase acrescentada à mensagem privada do guia, para a pessoa responder (ver enviar_guia);
#   2) «respostas_publicas»: «dias» depois do envio, UMA resposta pública curta no comentário de quem pediu o
#      guia, se ninguém voltou a escrever nesse fio. Vale para os guias enviados a partir de «desde».
# Tudo em guias/seguimento.json. Só corre com "ativo": true (o Dr. Miguel aprova primeiro os textos) e nunca
# antes de «inicio». Não toca nos guias com texto próprio (FERRAMENTAS, BOM NATAL) nem nos de «excluir».
def _seguimento_cfg():
    try:
        with open(os.path.join(GUIAS, "seguimento.json"), encoding="utf-8") as f:
            cfg = json.load(f)
        if not cfg.get("ativo") or agora().date() < dt.date.fromisoformat(cfg["inicio"]):
            return None
    except (OSError, ValueError, KeyError, TypeError):
        return None
    return cfg


def _hora_meta(txt):
    return dt.datetime.fromisoformat(txt.replace("Z", "+00:00").replace("+0000", "+00:00")).astimezone(LX)


def seguimento_guias(so_ver=False):
    """Segunda resposta pública a quem recebeu um guia há «dias» dias e não voltou a escrever. Uma só por pedido.
    so_ver=True: só mostra o que seria enviado, sem publicar nada."""
    cfg = _seguimento_cfg()
    textos = [t.strip() for t in (cfg or {}).get("respostas_publicas", []) if (t or "").strip()]
    if not cfg or not textos:
        if so_ver:
            print("Seguimento dos guias: desligado (guias/seguimento.json sem \"ativo\": true, antes de «inicio» ou sem textos).")
        return 0
    n = agora()
    h0, h1 = (list(cfg.get("horas") or []) + [9, 21])[:2]
    if not so_ver and not (h0 <= n.hour < h1):  # nada de notificações de noite
        return 0
    try:
        desde = dt.date.fromisoformat(cfg.get("desde") or cfg["inicio"])
    except ValueError:
        return 0
    dias, max_dias = float(cfg.get("dias", 2)), float(cfg.get("max_dias", 6))
    excluir, limite = set(cfg.get("excluir", [])), int(cfg.get("max_por_ciclo", 5))
    try:
        proprios = {g["palavra"] for g in json.load(open(os.path.join(GUIAS, "guias.json"), encoding="utf-8")) if g.get("privado")}
    except (OSError, ValueError, KeyError):
        proprios = set()
    candidatos = []
    for caminho in glob.glob(os.path.join(COMENT, "guias-enviados", "*.json")):
        try:
            with open(caminho, encoding="utf-8") as f:
                r = json.load(f)
            enviado = dt.datetime.strptime(r["tratado_em"], "%Y-%m-%d %H:%M").replace(tzinfo=LX)
        except (OSError, ValueError, KeyError):
            continue
        if r.get("privado") != "enviado" or r.get("seguimento") or r.get("guia") in (excluir | proprios):
            continue
        idade = (n - enviado).total_seconds() / 86400
        if enviado.date() < desde or idade < dias or idade > max_dias:
            continue
        candidatos.append((enviado, caminho, r))
    feitos = 0
    for enviado, caminho, r in sorted(candidatos, key=lambda x: x[0]):
        if feitos >= limite:
            break
        rede, cid = r.get("rede"), r.get("comentario_id")
        alvo = r.get("alvo") or cid
        try:  # a pessoa (ou outra) voltou a escrever no fio depois do guia? Então segue o circuito normal dos comentários.
            if rede == "instagram":
                fio = pedido("GET", f"{alvo}/replies", {"fields": "id,username,timestamp", "limit": "50"}).get("data", [])
                outros = [x for x in fio if x.get("username") != "mcg.advogado" and _hora_meta(x["timestamp"]) > enviado]
            else:
                fio = pedido("GET", f"{alvo}/comments", {"fields": "id,from,created_time", "limit": "50"}).get("data", [])
                outros = [x for x in fio if (x.get("from") or {}).get("id") != PAGE and _hora_meta(x["created_time"]) > enviado]
            if outros:
                r["seguimento"] = {"estado": "dispensado", "motivo": "voltaram a escrever no fio", "quando": f"{n:%Y-%m-%d %H:%M}"}
            else:
                texto = textos[sum(map(ord, str(cid))) % len(textos)]
                if so_ver:
                    print(f"Seguimento (só ver) {rede} {cid} | guia {r.get('guia')} de {r['tratado_em']} | «{texto}»")
                    feitos += 1
                    continue
                ponto = f"{cid}/replies" if rede == "instagram" else f"{cid}/comments"
                rid = pedido("POST", ponto, {"message": texto}).get("id")
                r["seguimento"] = {"estado": "enviado", "quando": f"{n:%Y-%m-%d %H:%M}", "id": rid, "texto": texto}
                feitos += 1
                print(f"Seguimento do guia {r.get('guia')} ({rede} {cid}): resposta pública publicada")
        except ErroMeta as e:
            r["seguimento_erros"] = int(r.get("seguimento_erros", 0)) + 1
            r["seguimento_erro"] = str(e)[:300]
            if r["seguimento_erros"] >= 2:  # comentário apagado ou recusado pela Meta: não insiste
                r["seguimento"] = {"estado": "erro", "quando": f"{n:%Y-%m-%d %H:%M}"}
            print(f"Seguimento do guia ({rede} {cid}): erro {e}")
        if so_ver:
            continue
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(r, f, ensure_ascii=False, indent=2)
    return feitos


def _limpar_txt(t):
    return re.sub(r"@[\w.]+", "", t or "").strip()


def _sem_textos(c):
    """Privacidade: tira do registo o texto do comentário e o da resposta (que pode repetir dados da pessoa)."""
    c.pop("comentario", None)
    if c.get("resposta"):
        c["resposta"] = "(texto não guardado; ver na publicação)"
    return c


def _pendentes_do_fio(itens, eu):
    """itens: lista (id, texto, autor_e_eu, quando) do fio (comentário + respostas).
    Devolve os comentários de terceiros feitos depois da última intervenção da MCG."""
    itens = sorted(itens, key=lambda x: x[3])
    ultimo_meu = max([i for i, it in enumerate(itens) if it[2]], default=-1)
    return [it for it in itens[ultimo_meu + 1:] if not it[2]]


def diag_fontes_fb():
    """Diagnóstico (25 dez. 2026): em que listas da Página aparecem as publicações recentes e quantos comentários têm.
    Serve para encontrar publicações que o leitor de comentários não vê (ex.: Reel partilhado a partir do Instagram).
    Não mostra nomes nem textos de comentários."""
    lim = agora() - dt.timedelta(days=4)
    for ponto, campos in ((f"{PAGE}/feed", "id,message,created_time,status_type,comments.limit(0).summary(true)"),
                          (f"{PAGE}/published_posts", "id,message,created_time,status_type,comments.limit(0).summary(true)"),
                          (f"{PAGE}/video_reels", "id,description,created_time,comments.limit(0).summary(true)"),
                          (f"{PAGE}/videos", "id,description,created_time,comments.limit(0).summary(true)")):
        try:
            d = pedido("GET", ponto, {"fields": campos, "limit": "50"}).get("data", [])
        except ErroMeta as e:
            print(f"DIAG {ponto.split('/')[-1]}: ERRO {e}")
            continue
        print(f"DIAG {ponto.split('/')[-1]}: {len(d)} itens")
        for x in d:
            try:
                if hora(x["created_time"]) < lim:
                    continue
            except Exception:
                pass
            t = (x.get("message") or x.get("description") or "").split("\n")[0][:45]
            n = ((x.get("comments") or {}).get("summary") or {}).get("total_count")
            print(f"DIAG   {x['id']} | {x.get('created_time','')[:16]} | {x.get('status_type','')} | coment={n} | {t}")



def recolher_comentarios(forcar=False):
    os.makedirs(os.path.join(COMENT, "pendentes"), exist_ok=True)
    marca = os.path.join(COMENT, "ultima-recolha.txt")
    if not forcar and os.path.exists(marca):
        try:
            ult = dt.datetime.strptime(open(marca).read().strip(), "%Y-%m-%d %H:%M").replace(tzinfo=LX)
            if (agora() - ult).total_seconds() < MIN_ENTRE_RECOLHAS * 60:
                return 0
        except ValueError:
            pass
    limite = agora() - dt.timedelta(days=DIAS_COMENT)
    novos = 0
    ainda, lidas = set(), set()

    def guardar_pend(rede, alvo, item, pub_txt, link):
        nonlocal novos
        nome = f"{rede}-{item[0]}.json"
        ainda.add(nome)
        pend = os.path.join(COMENT, "pendentes", nome)
        if _ja_tratado(nome):
            # Pedido de guia que ficou nos pendentes (ex.: «Acidentes» antes de 16 dez. 2026): envia agora.
            if os.path.exists(pend) and not os.path.exists(os.path.join(COMENT, "guias-enviados", nome)):
                try:
                    with open(pend, encoding="utf-8") as f:
                        antigo = json.load(f)
                except ValueError:
                    return
                g = None if antigo.get("aprovado") else guia_pedido(_limpar_txt(item[1]), pub_txt)
                if g:
                    os.remove(pend)
                    enviar_guia(rede, alvo, item, g, pub_txt, link)
            return
        texto = _limpar_txt(item[1])
        if not texto:
            return
        g = guia_pedido(texto, pub_txt)
        if g:
            enviar_guia(rede, alvo, item, g, pub_txt, link)
            return
        dados = {"rede": rede, "alvo": alvo, "comentario_id": item[0],
                 "quando": item[3].strftime("%Y-%m-%d %H:%M"), "publicacao": pub_txt, "link": link,
                 "resposta": "", "aprovado": False}
        with open(os.path.join(COMENT, "pendentes", nome), "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        novos += 1

    def hora(txt):
        return dt.datetime.fromisoformat(txt.replace("Z", "+00:00").replace("+0000", "+00:00")).astimezone(LX)

    # Instagram
    try:
        media = pedido("GET", f"{IG}/media", {"fields": "id,caption,permalink,timestamp,comments_count", "limit": "100"}).get("data", [])
    except ErroMeta as e:
        print(f"Comentários IG: {e}")
        media = None
    if media is not None:
        lidas.add("instagram")
    media = media or []
    # Publicações antigas (ex.: promovidas nas campanhas) também recebem pedidos de guia. Para não gastar
    # pedidos à Meta, as que têm mais de DIAS_COMENT dias só se leem quando o número de comentários muda.
    cache_p = os.path.join(COMENT, "contagens.json")
    try:
        cache = json.load(open(cache_p, encoding="utf-8"))
    except (OSError, ValueError):
        cache = {}
    for m in media:
        n = m.get("comments_count") or 0
        if not n:
            continue
        if hora(m["timestamp"]) < limite and cache.get(m["id"]) == n:
            continue
        cache[m["id"]] = n
        pub = rotulo(m["id"], m.get("caption"))
        try:
            lst = pedido("GET", f"{m['id']}/comments", {"fields": "id,text,username,timestamp,replies{id,text,username,timestamp}", "limit": "50"}).get("data", [])
        except ErroMeta as e:
            print(f"Comentários IG {m['id']}: {e}")
            lidas.discard("instagram")
            continue
        for c in lst:
            fio = [(c["id"], c.get("text"), c.get("username") == "mcg.advogado", hora(c["timestamp"]))]
            for r in (c.get("replies") or {}).get("data", []):
                fio.append((r["id"], r.get("text"), r.get("username") == "mcg.advogado", hora(r["timestamp"])))
            for it in _pendentes_do_fio(fio, "mcg.advogado"):
                if it[3] >= limite:
                    guardar_pend("instagram", c["id"], it, pub, m.get("permalink", ""))
    if media:
        with open(cache_p, "w", encoding="utf-8") as f:
            json.dump(cache, f)
    # Anúncios do Instagram cuja publicação não está nas últimas 100 (ver comentarios/anuncios.json).
    try:
        ig_anuncios = (json.load(open(os.path.join(COMENT, "anuncios.json"), encoding="utf-8")).get(str(PAGE)) or {}).get("instagram", [])
    except (OSError, ValueError):
        ig_anuncios = []
    ig_anuncios = list(dict.fromkeys(ig_anuncios + [a["instagram"] for a in antigas() if a.get("instagram")]))
    ja_lidas = {m["id"] for m in media}
    links = {}
    for mid in ig_anuncios:
        if mid in ja_lidas:
            continue
        try:
            lst = pedido("GET", f"{mid}/comments", {"fields": "id,text,username,timestamp,replies{id,text,username,timestamp}", "limit": "50"}).get("data", [])
        except ErroMeta as e:
            print(f"Comentários IG anúncio {mid}: {e}")
            continue
        for c in lst:
            fio = [(c["id"], c.get("text"), c.get("username") == "mcg.advogado", hora(c["timestamp"]))]
            for r in (c.get("replies") or {}).get("data", []):
                fio.append((r["id"], r.get("text"), r.get("username") == "mcg.advogado", hora(r["timestamp"])))
            for it in _pendentes_do_fio(fio, "mcg.advogado"):
                if it[3] >= limite:
                    if not _ja_tratado(f"instagram-{it[0]}.json") and mid not in links:
                        try:  # sem o texto guardado, a ligação é o caminho para ler o comentário
                            links[mid] = pedido("GET", mid, {"fields": "permalink"}).get("permalink", "")
                        except ErroMeta:
                            links[mid] = ""
                    guardar_pend("instagram", c["id"], it, rotulo(mid, "Anúncio no Instagram"), links.get(mid, ""))

    # Facebook (publicações e Reels da Página)
    posts = []
    lidas.add("facebook")
    # Publicações de anúncios: não aparecem no /feed e a chave da Página não as consegue listar (ads_posts dá
    # «Not enough permission»), mas lê-lhes os comentários se souber os IDs. A lista está em
    # comentarios/anuncios.json (ver a nota lá dentro; atualizar quando se criam anúncios).
    try:
        anuncios = (json.load(open(os.path.join(COMENT, "anuncios.json"), encoding="utf-8")).get(str(PAGE)) or {})
    except (OSError, ValueError):
        anuncios = {}
    for ponto, campos in ((f"{PAGE}/feed", "id,message,permalink_url,created_time"),
                          (f"{PAGE}/video_reels", "id,description,permalink_url,created_time")):
        try:
            posts += pedido("GET", ponto, {"fields": campos, "limit": "50"}).get("data", [])
        except ErroMeta as e:
            print(f"Comentários FB {ponto}: {e}")
            if ponto.endswith("/feed"):
                lidas.discard("facebook")
    for pid in anuncios.get("facebook", []):
        posts.append({"id": pid, "message": "Anúncio no Facebook", "permalink_url": f"https://www.facebook.com/{pid}", "_anuncio": True})
    for a in antigas():
        if a.get("facebook"):
            posts.append({"id": a["facebook"], "message": a["etiqueta"], "permalink_url": f"https://www.facebook.com/{a['facebook']}", "_anuncio": True})
    vistos = set()
    for p in posts:
        if p["id"] in vistos:
            continue
        vistos.add(p["id"])
        pub = rotulo(p["id"], p.get("message") or p.get("description"))
        try:
            lst = pedido("GET", f"{p['id']}/comments", {"fields": "id,message,from,created_time,comments.limit(25){id,message,from,created_time}", "limit": "50"}).get("data", [])
        except ErroMeta as e:
            print(f"Comentários FB {p['id']}: {e}")
            if not p.get("_anuncio"):
                lidas.discard("facebook")
            continue
        for c in lst:
            eu = lambda x: (x.get("from") or {}).get("id") == PAGE
            fio = [(c["id"], c.get("message"), eu(c), hora(c["created_time"]))]
            for r in (c.get("comments") or {}).get("data", []):
                fio.append((r["id"], r.get("message"), eu(r), hora(r["created_time"])))
            for it in _pendentes_do_fio(fio, PAGE):
                if it[3] >= limite:
                    guardar_pend("facebook", c["id"], it, pub, p.get("permalink_url", ""))

    # Já respondidos à mão (ou apagados): saem dos pendentes, se ainda não foram aprovados.
    for caminho in glob.glob(os.path.join(COMENT, "pendentes", "*.json")):
        nome = os.path.basename(caminho)
        if nome.split("-")[0] not in lidas or nome in ainda:
            continue
        with open(caminho, encoding="utf-8") as f:
            c = json.load(f)
        if c.get("aprovado"):
            continue
        _sem_textos(c)
        c["respondido_a_mao"] = f"{agora():%Y-%m-%d %H:%M}"
        os.makedirs(os.path.join(COMENT, "respondidos"), exist_ok=True)
        with open(os.path.join(COMENT, "respondidos", nome), "w", encoding="utf-8") as f:
            json.dump(c, f, ensure_ascii=False, indent=2)
        os.remove(caminho)
    with open(marca, "w") as f:
        f.write(f"{agora():%Y-%m-%d %H:%M}")
    if novos:
        print(f"Comentários novos por responder: {novos}")
    return novos


BANNER_DIRECT = "marca/banner-direct.jpg"
TEXTO_PRIVADO = ("Olá! Deixei-lhe resposta no seu comentário. "
                 "Miguel Costa Gomes · Advogado · C.P. 11209P · mcgadvogado.pt")


def enviar_banner_privado(c):
    """Resposta privada (Direct/Messenger) a quem comentou, com o banner do escritório.

    Só para comentários marcados com "banner": true (quem pediu ajuda ou fez uma
    pergunta concreta). A Meta só permite UMA mensagem privada por comentário, até
    7 dias depois do comentário. Tenta enviar o banner; se a Meta não aceitar a
    imagem, envia um texto curto de identificação.
    """
    if not c.get("banner") or c.get("banner_enviado_em"):
        return
    destino = json.dumps({"comment_id": c.get("comentario_id") or c["alvo"]})
    img = json.dumps({"attachment": {"type": "image", "payload": {"url": url_imagem(BANNER_DIRECT), "is_reusable": True}}})
    try:
        r = pedido("POST", f"{PAGE}/messages", {"recipient": destino, "message": img})
        c["banner_enviado_em"] = f"{agora():%Y-%m-%d %H:%M}"
        c["banner_resultado"] = "banner (imagem)"
    except ErroMeta as e1:
        try:
            pedido("POST", f"{PAGE}/messages", {"recipient": destino, "message": json.dumps({"text": TEXTO_PRIVADO})})
            c["banner_enviado_em"] = f"{agora():%Y-%m-%d %H:%M}"
            c["banner_resultado"] = f"só texto (a imagem foi recusada: {e1})"
        except ErroMeta as e2:
            c["banner_erro"] = f"{agora():%Y-%m-%d %H:%M} {e2}"
    print(f"Direct {c.get('rede')} {c.get('alvo')}: {c.get('banner_resultado') or c.get('banner_erro')}")


def ver_permissoes():
    """Mostra as permissões do token (nunca o token) para confirmar o envio de Directs."""
    try:
        d = pedido("GET", "debug_token", {"input_token": TOKEN}).get("data", {})
        print("Tipo:", d.get("type"), "| válido:", d.get("is_valid"), "| expira:", d.get("expires_at"))
        print("Permissões:", ", ".join(sorted(d.get("scopes", []))))
        faltam = [p for p in ("pages_messaging", "instagram_manage_messages") if p not in d.get("scopes", [])]
        print("Para Directs faltam:", ", ".join(faltam) if faltam else "nada")
        # Teste de leitura dos comentários dos anúncios (comentarios/anuncios.json), sem mostrar conteúdo.
        try:
            an = (json.load(open(os.path.join(COMENT, "anuncios.json"), encoding="utf-8")).get(str(PAGE)) or {})
        except (OSError, ValueError):
            an = {}
        print("Anúncios na lista para esta Página:", len(an.get("facebook", [])), "FB,", len(an.get("instagram", [])), "IG")
        for rede, ids, campos in (("FB", an.get("facebook", [])[:3], "id,created_time"), ("IG", an.get("instagram", [])[-3:], "id,timestamp")):
            for i in ids:
                try:
                    n = len(pedido("GET", f"{i}/comments", {"fields": campos, "limit": "50"}).get("data", []))
                    print(f"Leitura anúncio {rede} ...{i[-6:]}: ok ({n} comentários)")
                except ErroMeta as e:
                    print(f"Leitura anúncio {rede} ...{i[-6:]}: ERRO {str(e)[:160]}")
    except ErroMeta as e:
        print("Erro ao ler permissões:", e)


def responder_aprovadas():
    feitas = []
    for caminho in sorted(glob.glob(os.path.join(COMENT, "pendentes", "*.json"))):
        with open(caminho, encoding="utf-8") as f:
            c = json.load(f)
        destino = None
        if c.get("ignorar"):
            destino = "ignorados"
        elif c.get("aprovado") and (c.get("resposta") or "").strip():
            try:
                if c["rede"] == "instagram":
                    rid = pedido("POST", f"{c['alvo']}/replies", {"message": c["resposta"].strip()}).get("id")
                else:
                    rid = pedido("POST", f"{c['alvo']}/comments", {"message": c["resposta"].strip()}).get("id")
                c["respondido_em"] = f"{agora():%Y-%m-%d %H:%M}"
                c["resposta_id"] = rid
                destino = "respondidos"
                enviar_banner_privado(c)
            except ErroMeta as e:
                c["erro"] = f"{agora():%Y-%m-%d %H:%M} {e}"
                c["aprovado"] = False
                print(f"Resposta ERRO {caminho}: {e}")
        if destino or c.get("erro"):
            if destino:
                _sem_textos(c)
                os.makedirs(os.path.join(COMENT, destino), exist_ok=True)
                novo = os.path.join(COMENT, destino, os.path.basename(caminho))
            else:
                novo = caminho
            with open(novo, "w", encoding="utf-8") as f:
                json.dump(c, f, ensure_ascii=False, indent=2)
            if destino:
                os.remove(caminho)
                feitas.append(os.path.basename(caminho))
    if feitas:
        print("Comentários tratados: " + ", ".join(feitas))
    return feitas


# ---------- métricas dos Reels de teste ----------

METRICAS_REEL = ["views", "reach", "likes", "comments", "shares", "saved", "total_interactions", "ig_reels_avg_watch_time"]


def metricas_reels_teste():
    """Vai buscar as métricas dos Reels de teste publicados há 6 h a 7 dias (no máximo de 3 em 3 horas por Reel)
    e guarda-as na própria peça (campo "metricas"), para o relatório diário ordenado."""
    for caminho in sorted(glob.glob(os.path.join(AGENDA, "publicado", "*.json"))):
        with open(caminho, encoding="utf-8") as f:
            peca = json.load(f)
        mid = (peca.get("feito") or {}).get("instagram")
        if not (peca.get("reel_teste") and mid and peca.get("publicado_em")):
            continue
        try:
            pub = dt.datetime.strptime(peca["publicado_em"], "%Y-%m-%d %H:%M").replace(tzinfo=LX)
        except ValueError:
            continue
        idade_h = (agora() - pub).total_seconds() / 3600
        if not 6 <= idade_h <= 24 * 7:
            continue
        ant = (peca.get("metricas") or {}).get("em")
        if ant:
            try:
                if (agora() - dt.datetime.strptime(ant, "%Y-%m-%d %H:%M").replace(tzinfo=LX)).total_seconds() < 3 * 3600:
                    continue
            except ValueError:
                pass
        valores, lista = {}, list(METRICAS_REEL)
        while lista:
            try:
                r = pedido("GET", f"{mid}/insights", {"metric": ",".join(lista)})
                for m in r.get("data", []):
                    v = (m.get("values") or [{}])[0].get("value", m.get("total_value", {}).get("value"))
                    valores[m["name"]] = v
                break
            except ErroMeta as e:
                # uma métrica não suportada faz falhar o pedido todo: tira a última e tenta de novo
                print(f"Métricas {os.path.basename(caminho)}: {e}")
                lista.pop()
        if not peca.get("link"):
            try:
                peca["link"] = pedido("GET", mid, {"fields": "permalink"}).get("permalink", "")
            except ErroMeta:
                pass
        valores["em"] = f"{agora():%Y-%m-%d %H:%M}"
        valores["horas"] = round(idade_h)
        peca["metricas"] = valores
        guardar(caminho, peca)


# ---------- ciclo principal ----------

def ler_hora(txt):
    t = dt.datetime.fromisoformat(txt)
    return t if t.tzinfo else t.replace(tzinfo=LX)


def hora_rede(peca, rede):
    """Hora de saída da peça numa rede: campo "quando_<rede>" da peça, senão a regra de
    horarios.json para a hora de "quando" (só em peças com as duas redes), senão "quando"."""
    quando = ler_hora(peca["quando"])
    try:
        if peca.get("quando_" + rede):
            return ler_hora(peca["quando_" + rede])
        regra = (HORARIOS.get(rede) or {}).get(f"{quando:%H:%M}")
        if regra and len(peca.get("redes", [])) > 1:
            h, m = str(regra).split(":")
            return quando.replace(hour=int(h), minute=int(m))
    except (ValueError, TypeError, AttributeError):
        pass
    return quando


def guardar(caminho, peca):
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(peca, f, ensure_ascii=False, indent=2)
        f.write("\n")


def mover(caminho, pasta):
    os.makedirs(os.path.join(AGENDA, pasta), exist_ok=True)
    shutil.move(caminho, os.path.join(AGENDA, pasta, os.path.basename(caminho)))


def estado(linhas):
    linhas = list(linhas)
    with open(os.path.join(AGENDA, "ESTADO.md"), "w", encoding="utf-8") as f:
        f.write("# Estado da publicação automática\n\n" + "\n".join(linhas) + "\n")


def verificar():
    """Confirma que o token e os ids funcionam (corrida manual 'verificar')."""
    linhas = [f"Última verificação: {agora():%Y-%m-%d %H:%M} (Lisboa)", ""]
    ok = True
    try:
        p = pedido("GET", PAGE, {"fields": "name"})
        linhas.append(f"- Página do Facebook: OK ({p.get('name')})")
    except ErroMeta as e:
        ok = False
        linhas.append(f"- Página do Facebook: ERRO — {e}")
    try:
        u = pedido("GET", IG, {"fields": "username"})
        linhas.append(f"- Instagram: OK (@{u.get('username')})")
        lim = pedido("GET", f"{IG}/content_publishing_limit", {"fields": "quota_usage,config"})
        linhas.append(f"- Limite de publicações do Instagram nas últimas 24 h: {json.dumps(lim.get('data', lim), ensure_ascii=False)}")
    except ErroMeta as e:
        ok = False
        linhas.append(f"- Instagram: ERRO — {e}")
    linhas.insert(1, "Ligação à Meta: ATIVA" if ok else "Ligação à Meta: COM ERRO")
    estado(linhas)
    print("\n".join(linhas))
    return ok


def _estado_ativo():
    try:
        with open(os.path.join(AGENDA, "ESTADO.md"), encoding="utf-8") as f:
            return "Ligação à Meta: ATIVA" in f.read()
    except OSError:
        return False


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else "publicar"
    if not (TOKEN and IG and PAGE):
        estado([
            "Ligação à Meta: NÃO CONFIGURADA",
            "",
            "Faltam os segredos META_TOKEN, IG_USER_ID e FB_PAGE_ID no GitHub.",
            "As peças aprovadas ficam guardadas na agenda e saem quando a ligação estiver ativa.",
        ])
        print("Segredos em falta: nada publicado.")
        return
    if modo == "verificar":
        verificar()
        return
    if modo == "perguntas":
        recolher_perguntas(forcar=True)
        return
    if modo == "permissoes":
        ver_permissoes()
        procurar_antigas()
        diag_fontes_fb()
        return
    if modo == "comentarios":
        responder_aprovadas()
        recolher_comentarios(forcar=True)
        seguimento_guias()
        return
    if modo == "seguimento":  # só mostra o que o seguimento dos guias enviaria; não publica nada
        seguimento_guias(so_ver=True)
        return
    # Se a ligação à Meta falhar, não mexe na agenda (as peças não contam tentativas).
    try:
        pedido("GET", PAGE, {"fields": "id"})
    except ErroMeta as e:
        estado(["Ligação à Meta: COM ERRO", "", f"Última tentativa: {agora():%Y-%m-%d %H:%M} (Lisboa)", f"- {e}",
                "As peças aprovadas ficam guardadas e saem quando a ligação voltar."])
        print(f"Ligação à Meta com erro: {e}")
        return

    publicadas, erros, erros_coment = [], [], []
    for caminho in sorted(glob.glob(os.path.join(AGENDA, "*.json"))):
        with open(caminho, encoding="utf-8") as f:
            peca = json.load(f)
        if peca.get("teste") and peca.get("tipo") == "reel":
            # Teste: cria o contentor do Reel no Instagram e confirma que o vídeo é aceite. Não publica nada.
            res = []
            if "instagram" in peca.get("redes", []):
                try:
                    ig_contentor_reel(peca, limitar_hashtags(peca.get("legenda", "")))
                    res.append("Instagram OK: aceitou e processou o vídeo")
                except ErroMeta as e:
                    res.append(f"Instagram ERRO: {e}")
            if "facebook" in peca.get("redes", []):
                try:
                    st = fb_reel(peca, "", so_testar=True)
                    res.append(f"Facebook OK: vídeo enviado, estado {json.dumps(st, ensure_ascii=False)}")
                except ErroMeta as e:
                    res.append(f"Facebook ERRO: {e}")
            peca["teste_resultado"] = f"{agora():%Y-%m-%d %H:%M} " + " | ".join(res) + " (nada publicado)"
            print(f"TESTE {os.path.basename(caminho)}: {peca['teste_resultado']}")
            guardar(caminho, peca)
            mover(caminho, "testes")
            publicadas.append(os.path.basename(caminho) + " (teste, não publicado)")
            continue
        if not peca.get("aprovado"):
            continue
        if peca.get("tipo") == "apagar":
            # Apaga publicações já feitas (só a pedido expresso do Dr. Miguel): "ids": {"facebook": "...", "instagram": "..."}.
            # Uma única tentativa por rede; o resultado fica em "apagado".
            res = peca.setdefault("apagado", {})
            for rede, rid in (peca.get("ids") or {}).items():
                if rede in res:
                    continue
                try:
                    pedido("POST", str(rid), {"method": "delete"})
                    res[rede] = "apagado"
                except ErroMeta as e:
                    res[rede] = f"ERRO: {e}"
                print(f"APAGAR {os.path.basename(caminho)} {rede}: {res[rede]}")
            peca["apagado_em"] = f"{agora():%Y-%m-%d %H:%M}"
            guardar(caminho, peca)
            mover(caminho, "publicado")
            publicadas.append(os.path.basename(caminho) + " (apagar)")
            continue
        quando = ler_hora(peca["quando"])
        redes = peca.get("redes", ["instagram", "facebook"])
        horas = {r: hora_rede(peca, r) for r in redes}
        if min(horas.values(), default=quando) > agora():
            continue
        atraso = (agora() - quando).total_seconds() / 3600
        if atraso > MAX_ATRASO_H and not peca.get("publicar_atrasado"):
            peca["nota"] = f"Não publicada: {atraso:.0f} h de atraso. Mude 'quando' para publicar."
            guardar(caminho, peca)
            mover(caminho, "atrasadas")
            continue
        feito = peca.setdefault("feito", {})
        novo = falhou = False
        for rede in redes:
            if rede in feito or horas[rede] > agora():
                continue
            if quando > agora() and peca.get("tentativas_cedo", 0) >= MAX_TENTATIVAS:
                continue  # falhou 3 vezes antes da hora principal: volta a tentar a essa hora
            try:
                rid = ig_publicar(peca) if rede == "instagram" else fb_publicar(peca)
                feito[rede] = rid or "não aplicável"
                novo = True
                print(f"OK {os.path.basename(caminho)} {rede} {rid}")
                erro_c = comentar(peca, rede, rid)
                if erro_c:
                    erros_coment.append(f"{os.path.basename(caminho)} — {erro_c}")
            except ErroMeta as e:
                peca.setdefault("erros", []).append(f"{agora():%Y-%m-%d %H:%M} {rede}: {e}")
                falhou = True
                print(f"ERRO {os.path.basename(caminho)} {rede}: {e}")
        if all(r in feito for r in peca.get("redes", [])):
            peca["publicado_em"] = f"{agora():%Y-%m-%d %H:%M}"
            guardar(caminho, peca)
            mover(caminho, "publicado")
            publicadas.append(os.path.basename(caminho))
        elif falhou and quando > agora():
            # Falhou numa rede com hora antecipada: não conta para as 3 tentativas da peça.
            peca["tentativas_cedo"] = peca.get("tentativas_cedo", 0) + 1
            guardar(caminho, peca)
        elif falhou:
            peca["tentativas"] = peca.get("tentativas", 0) + 1
            guardar(caminho, peca)
            if peca["tentativas"] >= MAX_TENTATIVAS:
                mover(caminho, "erros")
                erros.append(os.path.basename(caminho))
        elif novo:
            # Saiu numa rede; a outra tem hora própria mais tarde (hora_rede).
            guardar(caminho, peca)
            publicadas.append(f"{os.path.basename(caminho)} ({', '.join(sorted(feito))}; falta a outra rede à hora dela)")

    # Peças já publicadas nas últimas 12 h que ficaram sem o primeiro comentário
    # (ex.: publicadas por uma versão antiga do script): comenta agora, uma única tentativa.
    for caminho in sorted(glob.glob(os.path.join(AGENDA, "publicado", "*.json"))):
        with open(caminho, encoding="utf-8") as f:
            peca = json.load(f)
        forcar = bool(peca.get("comentar_agora"))
        if not peca.get("comentario") or not peca.get("publicado_em"):
            continue
        if peca.get("erros_comentario") and not forcar:
            continue
        try:
            quando_pub = dt.datetime.strptime(peca["publicado_em"], "%Y-%m-%d %H:%M").replace(tzinfo=LX)
        except ValueError:
            continue
        if (agora() - quando_pub).total_seconds() > 12 * 3600 and not forcar:
            continue
        if forcar:
            # nova tentativa pedida à mão: limpa erros antigos e não repete se o texto já lá estiver
            peca.pop("comentar_agora", None)
            peca.pop("erros_comentario", None)
            for rede, rid in (peca.get("feito") or {}).items():
                if rede in (peca.get("comentado") or {}):
                    continue
                try:
                    campo = "text" if rede == "instagram" else "message"
                    lst = pedido("GET", f"{rid}/comments", {"fields": campo, "limit": "50"}).get("data", [])
                    if any((c.get(campo) or "").strip() == peca["comentario"].strip() for c in lst):
                        peca.setdefault("comentado", {})[rede] = "já existia"
                except ErroMeta:
                    pass
        mudou = False
        for rede, rid in (peca.get("feito") or {}).items():
            if rede in (peca.get("comentado") or {}):
                continue
            mudou = True
            erro_c = comentar(peca, rede, rid)
            if erro_c:
                erros_coment.append(f"{os.path.basename(caminho)} — {erro_c}")
        if mudou:
            guardar(caminho, peca)
            publicadas.append(os.path.basename(caminho) + " (só comentário)")

    try:
        recolher_perguntas()
    except Exception as e:  # a recolha nunca pode travar a publicação
        print(f"Perguntas: erro {e}")
    try:
        metricas_reels_teste()
    except Exception as e:  # as métricas nunca podem travar a publicação
        print(f"Métricas dos Reels de teste: erro {e}")
    for func in (responder_aprovadas, recolher_comentarios, seguimento_guias):
        try:
            func()
        except Exception as e:  # os comentários nunca podem travar a publicação
            print(f"Comentários: erro {e}")
    if os.path.isdir(COMENT):
        git("add", "-A", COMENT)  # o ciclo em curso faz o commit e o push

    linhas = ["Ligação à Meta: ATIVA", "", f"Última execução: {agora():%Y-%m-%d %H:%M} (Lisboa)"]
    if publicadas:
        linhas.append("Publicadas nesta execução: " + ", ".join(publicadas))
    if erros:
        linhas.append("Com erro (ver agenda/erros/): " + ", ".join(erros))
    if erros_coment:
        linhas.append("Primeiro comentário NÃO publicado (a peça saiu): " + "; ".join(erros_coment))
    if glob.glob(os.path.join(AGENDA, "erros", "*.json")):
        linhas.append("Há peças em agenda/erros/ por resolver.")
    if publicadas or erros or erros_coment or (CONTA_DIR and not _estado_ativo()):
        estado(linhas)


def git(*args):
    import subprocess
    return subprocess.run(["git", *args], capture_output=True, text=True)


def ciclo(minutos=345, intervalo=120):
    """Vigia a agenda durante ~5h45: atualiza do GitHub, publica o que estiver na hora e guarda o resultado."""
    fim = time.time() + minutos * 60
    while True:
        git("stash", "-q")
        git("pull", "--rebase", "-q")
        git("stash", "pop", "-q")
        # Corre num processo novo para usar sempre a versão mais recente deste ficheiro
        # (alterações feitas durante a execução de ~6 h passam a valer logo).
        import subprocess
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "publicar"])
        if r.returncode != 0:
            print(f"Erro inesperado (código {r.returncode})")
        git("add", "-A", AGENDA)
        if os.path.isdir(PERGUNTAS):
            git("add", "-A", PERGUNTAS)
        if os.path.isdir(COMENT):
            git("add", "-A", COMENT)
        if git("diff", "--cached", "--quiet").returncode != 0:
            git("commit", "-q", "-m", "Agenda: resultado da publicação")
            for _ in range(3):
                git("pull", "--rebase", "-q")
                if git("push", "-q").returncode == 0:
                    break
                time.sleep(5)
        if time.time() + intervalo > fim:
            break
        time.sleep(intervalo)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "ciclo":
        ciclo()
    else:
        main()
