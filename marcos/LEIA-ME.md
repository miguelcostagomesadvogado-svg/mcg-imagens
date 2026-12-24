# Marcos de seguidores (pedido do Dr. Miguel, 23 dez. 2026)

Peças prontas para o dia em que as contas chegarem a 2.000 seguidores no Instagram e a 7.000 no Facebook.
Cada uma é um carrossel de 2 imagens, só para a rede respetiva: `2000-instagram.json` e `7000-facebook.json`.

> **2.000 no Instagram: já publicado à mão pelo Dr. Miguel a 24 dez. 2026 (com música). Não agendar.** Falta só o dos 7.000 no Facebook.

**Não estão agendadas.** Quando o Dr. Miguel disser que o marco foi atingido e der o «sim»:
1. Copiar o `.json` para `agenda/AAAA-MM-DD-HHMM-marco-<rede>.json`, pôr em `quando` a hora de saída (nunca antes das 09h00; não coincidir com outra peça) e `"aprovado": true`.
2. Correr `python3 publicar/variedade.py` e fazer push. O publicador trata do resto (publicação e primeiro comentário).

Imagens geradas por `modelos/marcos-seguidores/gen.py`. Fotografias em `fotos/marco-*.jpg` (registo em `fotos/USADAS.md`).
Para um marco futuro (3.000, 8.000…): mudar o número e as fotografias no gerador; as fotografias não se repetem.
