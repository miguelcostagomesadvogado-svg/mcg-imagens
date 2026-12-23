# Série de 30 Reels com avatar (pedido do Dr. Miguel, 22 dez. 2026)

O Reel «Foi despedido? O prazo já está a contar» (22 dez., `agenda/publicado/2026-12-22-1800-reel-avatar-despedimento-prazo.json`)
teve muito sucesso. Pedido: 30 Reels iguais no molde, cada um com **tema, fato e fundo diferentes**.

- `plano.json`: os 30 Reels (guião exato para a voz, ganchos, guia, fato, fundo, legenda e primeiro comentário). Gera-se com `gerar_plano.py`.
- Molde: ~10 s, pergunta + consequência, montagem com `reels/avatar/reel.py` (legendas palavra a palavra, gancho, «COM GUIA», fecho do guia, botão Seguir).
- Render no HeyGen: voz «Miguel Costa Gomes - Advogado», motor HeyGen Voice, velocidade 1,1x, «Gestos e tom: Sem estilo · Sutil», 9:16, limpo (sem legendas, ícones ou grafismos do HeyGen).
- Cada Reel leva um visual (look) novo do avatar, criado no HeyGen com o `fato` e o `fundo` do plano. Não repetir visuais nem usar os 8 antigos.
- Depois de gerado e montado, atualizar `estado` no plano (`gerado`, `agendado`) e agendar um por dia às 18h00.

## O que se aprendeu no 1.º Reel (23 dez. 2026, aprovado pelo Dr. Miguel)
- Custos reais: visual novo 2 créditos, vídeo de 10 a 13 s 4 créditos (6 por Reel).
- Visual: página do avatar «Miguel Costa Gomes - Advogado» → «Novo visual» → «Gerar com IA» → descrever fato e fundo (mesma pessoa, vertical 9:16, plano médio, de frente, aspeto de fotografia real) → «Salvar como look» no melhor dos dois → «Concluído».
- Vídeo: passar o rato sobre o visual novo → ícone de vídeo → «Seguinte: Script» → colar o guião → «Próximo: Entrega» → Voz: motor HeyGen Voice, velocidade 1,1x, «Aplicar alterações» → «Gerar vídeo» (cerca de 2 minutos) → «Baixar» a 1080p.
- O ficheiro vai para a pasta Transferências do PC (C:\Users\Utilizador\Downloads): pedir acesso só de leitura e trazê-lo com device_stage_files. O fetch/ não serve (tira o som).
- A capa sai de um fotograma do fim do render (boca fechada); conferir sempre.
- CAPAS (Dr. Miguel, 23 dez. 2026, «já falámos nisso»): nunca olhos fechados, a pestanejar ou boca aberta. Conferir cada capa AMPLIADA (montar.py grava /tmp/out/capaN.jpg) antes de agendar; se estiver mal, repetir com CAPA_T=0.2, 0.5, 0.7… até ficar bem.
- LEGENDAS: conferir sempre os «troços» que o reel.py imprime (um por frase, com duração proporcional ao tamanho da frase). Se uma vírgula do guião não tiver pausa na voz, passar o texto sem essa vírgula (GUIAO="..." python3 montar.py ...). O reel.py já ignora o resto de ruído que o HeyGen deixa depois da última palavra.
- Depois de «Baixar», o ficheiro pode demorar mais de 40 s a chegar à pasta Transferências e vem com o título que o HeyGen inventa (ver o nome na janela «Baixar vídeo»). Com a barra de transferências do Chrome aberta, os botões de baixo sobem cerca de 46 px: usar find/ref em vez de coordenadas.
- FATOS (Dr. Miguel, 23 dez. 2026): estilo italiano de luxo, tipo Prada e Gucci (alfaiataria italiana, corte justo, lapelas marcadas, trespasse, lenço de bolso), uns com gravata e outros sem. Descrever o estilo no pedido do visual, sem pôr marcas nem logótipos na imagem. Os 23 fatos por gerar no plano.json já estão assim.
