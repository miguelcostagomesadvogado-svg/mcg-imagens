# Fotografias já usadas — NÃO REPETIR

Regra do Dr. Miguel (9 nov. 2026): **nunca repetir fotografias em publicações novas**.

Todas as fotografias do Unsplash já descarregadas estão registadas em `fetch/*.txt`
(uma linha `nome.jpg URL` por foto). Antes de usar uma fotografia nova:

1. Tira o identificador da imagem do URL devolvido pelo `download_asset`
   (ex.: `photo-1758876201660-103984519266`).
2. `grep -l "<identificador>" fetch/*.txt` — se aparecer, essa fotografia JÁ FOI USADA: escolhe outra.
3. Não reutilizar ficheiros que já estão em `fotos/` em peças novas
   (exceção: as fotografias oficiais do próprio Dr. Miguel, ver abaixo).

## Fotografias oficiais do Dr. Miguel (regra de 3 dez. 2026)
No diapositivo final dos carrosséis e **sempre que a imagem do Dr. Miguel for usada** (Reels, Stories, avatar,
peça «Quem é o advogado», anúncios, site), usar só estas fotografias, enviadas por ele:
- `fotos/miguel-oficial-secretaria.jpg` (1080x1350, retrato mais próximo, braços cruzados, no escritório): **fecho por omissão dos carrosséis**, com `'center 0%'`; também nos Reels (cartão e cena final).
- `fotos/miguel-oficial-retrato.jpg` (1296x1616, corpo quase inteiro, de pé no escritório).
- `fotos/miguel-oficial-emigrantes.jpg` (1296x1616, à secretária com portátil em videochamada, bandeira e globo): só em temas de emigrantes/avenças.
`fotos/miguel-cover.jpg` (a fotografia de perfil das redes) fica **só para o avatar** (círculo pequeno nos Reels e botão «Seguir»), que tem de coincidir com o perfil; o Dr. Miguel não vai mudar a fotografia de perfil tão cedo. Estas fotografias podem repetir-se.

Evitar também repetir o mesmo modelo (a mesma pessoa) em fotografias diferentes da mesma série
de fotógrafo. Privilegiar senhoras atraentes, com ar profissional, sempre coerentes com o tema.

- 2026-11-12: heranca-mulher-documento.jpg (capa carrossel), heranca-idosa-retrato.jpg (story 08h30), heranca-mesa-papeis.jpg (story 21h), abandono-sofa-telefone.jpg (imagem 18h)
- 2026-11-13: online-mulher-blazer-cartao.jpg (capa carrossel), online-mulher-cama-cartao.jpg (story 08h30), online-mulher-recebe-encomenda.jpg (story 21h), irs-mulher-contas.jpg (imagem 18h)
- 2026-11-14: queixa-mulher-estrada-noite.jpg (capa carrossel), queixa-policia-carro.jpg (story 08h30), queixa-mulher-noite-rua.jpg (story 21h), viacao-carros-colisao.jpg (imagem 18h)
- 2026-11-15: dividas-casal-sofa.jpg (capa carrossel), dividas-mulher-maos-cabeca.jpg (story 21h), achado-notas-chao.jpg (imagem 18h); não usadas: dividas-casal-cozinha.jpg (mesmo casal da capa), achado-mulher-carteira.jpg, achado-carteira-maos.jpg
- 2026-11-16: itinere-bicicleta-caida.jpg (capa carrossel A), itinere-pessoa-bicicleta-passeio.jpg (story 21h), parental-mae-filha-caminho.jpg (capa carrossel B), parental-mulher-mao-crianca.jpg (story 22h), citacao-mulher-sofa.jpg (imagem 10h30), citacao-papel-maos.jpg (imagem 18h); não usadas: itinere-mulher-bicicleta-estrada.jpg, parental-mulher-crianca-neve.jpg, experimental-aperto-maos.jpg, experimental-mulher-papeis.jpg
- 2026-11-17: ipc-mae-abraco-cama.jpg (capa carrossel 19h00, pensão e inflação)
- 2026-11-19: ipc-mulher-mesa-chamada.jpg (capa carrossel 19h00, aumento da pensão); não usadas: ipc-mae-filha-bolas.jpg, ipc-mulher-mesa-telemovel.jpg
- 2026-11-17: avos-avo-abraca-neta.jpg (capa carrossel 12h30), avos-avo-pequeno-almoco.jpg (story 21h), domicilio-mulher-porta.jpg (capa carrossel 20h00), domicilio-porta-noite.jpg (story 22h), emails-mulher-portatil-2.jpg (imagem 10h30), fiador-mulher-sofa.jpg (imagem 18h); não usadas: emails-mulher-portatil.jpg, fiador-papel-maos.jpg (já usada a 16 nov.)
- 2026-11-18: sofia-carro-mao-cabeca.jpg (capa carrossel 19h00, história da Sofia — despedimento), sofia-carro-janela-2.jpg (diapositivo 2), sofia-carro-janela.jpg (diapositivo 3); a mesma modelo é a protagonista da história — não voltar a usar esta modelo noutras peças

## 2026-11-18
ferias-mulher-hotel-mala.jpg (capa 12h30), ferias-mulher-mala-relva.jpg (story 21h), procuracao-mulher-assina.jpg (10h30), fatura-senhora-calculadora.jpg (18h), infiltracao-balde-gota.jpg (capa 20h), infiltracao-bolor.jpg (story 22h)

## 2026-11-19
partilha-mulher-janela-casa.jpg (capa 12h30), partilha-mulher-chaves.jpg (story 21h), penhora-mulher-tapa-rosto.jpg (capa 20h), penhora-mulher-maos-rosto.jpg (story 22h), desconto-mulher-ferramentas.jpg (10h30), seguro-entrega-chave.jpg (18h); não usadas: partilha-mulher-porta-antiga.jpg (mulher a rir), seguro-maos-chave.jpg

## 2026-11-20 — Reels «Como trabalho» (pesquisa + passo a passo)
reelpesq-partilhas-mulher-oculos.jpg, reelpesq-divorcio-mulher-parede.jpg, reelpesq-alimentos-mae-sala.jpg, reelpesq-acidente-mulher-exterior.jpg, reelpesq-despedimento-mulher-azul.jpg, reelpesq-penal-mulher-noite.jpg; não usadas: reelpesq-cand02 (parece menor — nunca usar), reelpesq-cand05, reelpesq-cand10, reelpesq-cand12, reelpesq-cand11 (de costas, Pequim — não usar); a cand04 falhou o download
- 2026-11-20 (Reel «advogado em Portugal»): reelpesq-portugal-mulher-janela.jpg; não usadas: reelpt-cand01 a 07 e 09 (a cand04 parece muito jovem — não usar)

## 2026-11-21
falso-mulher-quadro-parede.jpg (capa 12h30), falso-mulher-museu.jpg (story 21h), chuva-mulher-retrato.jpg (capa 20h), chuva-mulher-janela.jpg (story 22h), devolve-mulher-cadeira.jpg (10h30), fora-mulher-telefone-hotel.jpg (18h); miguel-cover.jpg nos fechos; não usadas: falso-mulher-galeria-escura.jpg, chuva-mulher-vidro.jpg, devolve-mulher-fita-caixa.jpg

## 2026-11-22
persi-mulher-carta-cozinha.jpg (capa 12h30, história da Joana), persi-mulher-abraca-papeis.jpg (fecho 12h30), persi-mulher-mesa-pequeno-almoco.jpg (story 21h) — a mesma modelo; heranca-ue-mulher-blazer.jpg (capa 20h, história da Teresa, Património), heranca-ue-mulher-mala.jpg (fecho 20h), heranca-ue-mulher-documentos.jpg (story 22h) — a mesma modelo; imagem-mae-fotografa-filha.jpg (10h30), pais-idosos-maos.jpg (18h)

## 2026-11-23
lesao-mulher-palete.jpg (capa 12h30 e crachá do fecho, história da Carla), lesao-mulher-armazem-caixas.jpg (story 21h), natal-mae-filha-cama2.jpg (capa 20h, história da Daniela), natal-mae-filha-cama.jpg (fecho 20h) — a mesma modelo; natal-mae-filha-chao.jpg (story 22h), legitima-mae-filha-abraco.jpg (10h30), alcool-mulher-conduz-reflexo.jpg (18h); não usadas: lesao-mulher-armazem-pc.jpg, legitima-mae-filha-parque.jpg, alcool-mulher-conduz-noite.jpg

## 2026-11-24
menor-mae-filho-sofa, menor-mae-filho-retrato, menor-mae-filho-tv, faturas-empresaria-fato, faturas-empresaria-retrato, faturas-empresaria-caderno, credito-mulher-cartao, senhorio-chave-porta

## 2026-11-26
colacao-mulher-album.jpg (capa 12h30, história da Beatriz), colacao-album-maos.jpg (story 21h), divcredito-mulher-anel.jpg (capa 20h, história da Teresa, Património), divcredito-maos-anel.jpg (story 22h), ferias-mulher-mala.jpg (10h30), tgv-mulher-caixas.jpg (18h); miguel-cover.jpg nos fechos; não usada: tgv-mulher-caixa.jpg

## 2026-11-27
bf-mulher-encomenda.jpg (capa 12h30, história da Mariana), bf-mulher-porta.jpg (story 21h), ita-muleta-bengala.jpg (capa 20h, história da Cláudia), camara-vigilancia-parede.jpg (10h30), cao-mulher-labrador.jpg (18h); miguel-cover.jpg no fecho das 12h30; não usadas: ita-mulher-muletas.jpg (sorridente, não serve), cao-mulher-campo.jpg

## 2026-11-28
vd-mulher-telefone-escuro.jpg (capa 12h30, história da Catarina), vd-mulher-telefone-escuro-2.jpg (fecho 12h30) — a mesma modelo; vd-mulher-mao-rosto.jpg (story 21h), viuva-senhora-sofa.jpg (capa 20h, história da Isabel), viuva-alianca-mao.jpg (story 22h), marquise-varandas-fechadas.jpg (10h30), terreno-mulher-portao.jpg (18h); miguel-cover.jpg no fecho das 20h; não usadas: marquise-varanda-noite.jpg, terreno-mulher-vedacao.jpg

## 2026-11-29
couvert-pao-cesto.jpg (10h30), multa-mulher-conduz-2.jpg (capa 12h30, história da Raquel), multa-mulher-conduz.jpg (story 21h), senhoria-mulher-cozinha.jpg (capa 20h, história da Margarida, Património), senhoria-mulher-cozinha-2.jpg (fecho 20h) — a mesma modelo; senhoria-mulher-porta.jpg (story 22h); miguel-cover.jpg no fecho das 12h30; não usada: couvert-mulher-mesa.jpg

## 2026-11-30
revisao-fisio-ombro.jpg (capa 12h30, história da Sónia), revisao-fisio-ombro-2.jpg (story 21h), dados-mulher-telemovel.jpg (18h); miguel-cover.jpg no fecho das 12h30; natal-mae-filho-arvore.jpg (capa 20h, história da Andreia), natal-mae-filho-prenda.jpg (story 22h), identificacao-mulher-cartao.jpg (10h30); miguel-cover.jpg no fecho das 20h; não usadas: dados-mulher-blazer.jpg, policia-agente-notas.jpg (emblemas visíveis)

## 2026-12-01
natal-mae-filha-troca.jpg (capa 12h30, história da Filipa), natal-menina-arvore.jpg (fecho 12h30, a mesma modelo), mealheiro-porco.jpg (story 21h), gravar-maos-telemovel.jpg (10h30), mae-bebe-colo.jpg (18h), empresaria-negro.jpg (capa 20h, história da Teresa, Património), empresaria-cardigan.jpg (story 22h); miguel-cover.jpg no fecho das 20h; não usadas: aliancas-papel.jpg, gravar-mulher-telemovel.jpg, mae-crianca-chao.jpg

## 2026-12-01 (para 2 dez.)
limitacoes-capacete-vermelho.jpg (capa carrossel 13h00 de 2 dez., direitos depois do acidente de trabalho); miguel-cover.jpg no fecho; não usadas: limitacoes-capacete-laranja.jpg (mesma modelo da capa — não usar), limitacoes-capacete-papel.jpg, limitacoes-engenheira.jpg, limitacoes-mulher-fabrica.jpg; NUNCA usar: limitacoes-mulher-pulso.jpg e limitacoes-mulher-mao-rosto.jpg (pulsos com fita adesiva, conotação errada)

## 2026-12-02
divorcio-mulher-anel-branco.jpg (10h30), teletrabalho-mae-bebe-secretaria.jpg (capa 12h30, história da Marta), inquilina-janela-planta.jpg (capa 20h, história da Inês); miguel-cover.jpg nos fechos das 12h30 e 20h; não usadas: teletrabalho-mae-filha-cadeira.jpg, divorcio-maos-juntas.jpg, inquilina-chaves-casas.jpg, inquilina-quarto-cama.jpg (tem um homem)

## 2026-12-02 (Como trabalhamos 09h00)
consulta-mulher-telefone-janela.jpg (capa 09h00, consulta jurídica passo a passo); miguel-cover.jpg no fecho; não usadas: consulta-mulher-telefone-portatil.jpg (logótipo Dell no portátil), consulta-mulher-fato-telemovel.jpg (logótipo Apple no telemóvel)

- 2026-12-03: heranca-natal-mulher-arvore.jpg, patrimonio-mulher-pensativa-vermelho.jpg, prenda-mulher-caixa-vermelha.jpg, dividas-mulher-mesa-rosto.jpg

## 2026-12-03 (Como trabalhamos 09h00)
avenca-pt-mulher-eletricos.jpg (photo-1562250883-5b8fa0be26ab, «Em Portugal») + avenca-paris-homem-parede.jpg (photo-1788999459297-3ee217645618, «Em Paris»), imagem dividida pedida pelo Dr. Miguel (portuguesa em Portugal, português em Paris); não usadas: avenca-mulher-oculos-documentos.jpg, avenca-pt-mulher-telefone-rua.jpg, avenca-pt-mulher-azulejos.jpg, avenca-paris-homem-torre.jpg, avenca-paris-homem-frente-torre.jpg, avenca-mulher-telefone-sorriso.jpg, avenca-mulher-secretaria-telemovel.jpg (portátil com logótipo), avenca-mulher-fato-papeis.jpg; NÃO usar (já usadas antes, descarregadas por engano): avenca-mulher-telefone-janela.jpg (= consulta-mulher-telefone-janela.jpg), avenca-mulher-telefone-computador.jpg (= reelpesq-cand10.jpg)

SUBSTITUÍDA a pedido do Dr. Miguel (3 dez., 08h40): a imagem das 09h00 usa avenca-pt-paris-montagem.jpg (imagem enviada por ele, recortada sem os dizeres nem a bandeira); as fotos avenca-pt-mulher-eletricos.jpg e avenca-paris-homem-parede.jpg ficam por usar.

## 2026-12-03 (carrossel das avenças, 11 diapositivos — substitui as versões anteriores de hoje)
avenca-pt-paris-capa.jpg (capa; recorte de avenca-pt-paris-montagem.jpg, imagem enviada pelo Dr. Miguel), av8-essential-d.jpg (photo-1713526716830, Essential), av8-plus-a.jpg (photo-1507206130118, Essential Plus Videoconferência), av8-traducoes-c.jpg (photo-1650784854652, Certified Translations), av8-premium-a.jpg (photo-1573496359142, Personal Lawyer Premium), avenca-paris-homem-parede.jpg (photo-1788999459297, Premium Emigrantes), av8-premium-b.jpg (photo-1619358494796, Super Premium), av8-premium-c.jpg (photo-1636191284490, Super Premium Emigrantes), av8-tailor-c.jpg (photo-1791457392380, Tailor-Made); miguel-cover.jpg no fecho.
Não usadas: av8-essential-a/b/e/f/g/h, av8-plus-b/c, av8-traducoes-a/b (b tem título de revista), av8-premiumemig-a e av8-superemig-a (a mesma modelo), av8-super-a/b, av8-superemig-b, av8-tailor-a/b, avenca-pt-mulher-eletricos.jpg, avenca-mulher-oculos-documentos.jpg. NÃO usar: av8-essential-c.jpg (t-shirt com letras, pouco profissional).

ALTERAÇÃO (3 dez., a pedido do Dr. Miguel): a capa do carrossel das avenças passou a usar avenca-capa-portatil-carta.jpg (portátil, envelope com lacre e carta, enviada por ele); avenca-pt-paris-capa.jpg deixou de ser usada. Fotografias dele guardadas para os diapositivos 5, 6, 8, 9 e 10 (av8-miguel-*.jpg), ainda por aplicar.

APLICADAS (3 dez., depois do «ok» do Dr. Miguel): av8-miguel-traducoes.jpg (5), av8-miguel-premium-videochamada.jpg (6), av8-miguel-super-premium.jpg (8), av8-miguel-super-premium-emigrantes.jpg (9, recortada: bandeira e logótipo do portátil ficam fora), av8-miguel-tailor-made.jpg (10). Deixaram de ser usadas: av8-traducoes-c, av8-premium-a, av8-premium-b, av8-premium-c, av8-tailor-c.

Diapositivo 9 (3 dez., a pedido do Dr. Miguel): passa a usar av8-miguel-super-premium-emigrantes-quadro.jpg em moldura, fotografia quase inteira (bandeira e portátil à vista, por decisão dele) e texto reduzido a duas linhas.

CORREÇÃO (3 dez.): a imagem do portátil, envelope e carta (avenca-capa-portatil-carta.jpg) era para o Essential (diapositivo 3), não para a capa. A capa voltou a avenca-pt-paris-capa.jpg; av8-essential-d.jpg deixou de ser usada.

Diapositivo 7 (3 dez., fotografia enviada pelo Dr. Miguel): av8-miguel-premium-emigrantes-quadro.jpg em moldura (videochamada, pasta «Premium Emigrantes», globo e bandeira), texto em três linhas. avenca-paris-homem-parede.jpg deixou de ser usada no carrossel.

Diapositivo 11 (3 dez., fotografia enviada pelo Dr. Miguel): av8-miguel-fecho-retrato.jpg no fecho do carrossel das avenças, em vez de miguel-cover.jpg.

## 2026-12-03 — campanha «Consulta jurídica MCG» (anúncio Meta)
consulta-mulher-frente-portatil.jpg (imagem do anúncio); não usadas: consulta-mulher-blazer-portatil.jpg (modelo desfocada, livro com rosto em primeiro plano), consulta-mulher-casaco-portatil.jpg (expressão aborrecida), consulta-mulher-loura-portatil.jpg, consulta-mulher-sofa-portatil.jpg
- 2026-12-03 (12h55): fotografias oficiais do Dr. Miguel guardadas (miguel-oficial-secretaria/retrato/emigrantes.jpg); fecho do carrossel das 20h (Leonor) refeito com miguel-oficial-secretaria.jpg; Reels (modelos/reels-pesquisa/gen.py e reels/kit/marca.py) passam a usar a mesma fotografia.
- 2026-12-04 · senhorio-agua-mulher-torneira.jpg · despedimento-mulher-portatil.jpg · condominio-mulher-elevador.jpg · viacao-mulher-carro-cabeca.jpg

## 2026-12-04 (Como trabalhamos 09h00 · acidentes de trabalho)
acidtrab-fisioterapia-braco.jpg (photo-1772122028843, capa: fisioterapia ao braço); miguel-oficial-secretaria.jpg no fecho. Não usadas: acidtrab-mulher-cotovelo-dor.jpg (photo-1768839722722, top curto, pouco profissional), acidtrab-mulher-capacete.jpg (photo-1618674622492, a sorrir, horizontal).

## 2026-12-05 (07h00 · carrossel «O Advogado comenta», 4 notícias)
comenta5-capa-mulher-telemovel-b.jpg (photo-1599149535927, capa); comenta5-textil-mulher-costura.jpg (photo-1626784579980); comenta5-chaves-mulher-recebe.jpg (photo-1782332315764); comenta5-emigrar-mulher-aeroporto.jpg (photo-1603792835233); comenta5-conduzir-mulher-volante.jpg (photo-1529926290624); miguel-oficial-secretaria.jpg no fecho. Não usadas: comenta5-capa-mulher-telemovel-a.jpg (a rir, não condiz com notícias), comenta5-emigrar-mulher-mala-rua.jpg (de costas, escura); comenta5-chaves-mao-dinheiro.jpg e comenta5-conduzir-mulher-dia.jpg já tinham sido usadas noutras peças.

## 2026-12-05 e 2026-12-06 (MCG Semanal n.º 1: carrossel de sábado 10h00 e Reel de domingo 19h30)
comenta5-emigrar-mulher-mala-rua.jpg (photo-1643216456371, Reel de domingo, em movimento de câmara). O carrossel não leva fotografias de banco de imagens: usa a capa do n.º 1 (fotografia miguel_12 do Drive). Capa do PDF: miguel_12; editorial: miguel_07.
- 2026-12-05: 2026-12-05-burla.jpg (photo-1653762379954), 2026-12-05-horas.jpg (photo-1713946598572), 2026-12-05-heranca.jpg (photo-1756312177607), 2026-12-05-reforma.jpg (photo-1643216456371)

## 2026-12-05 (Como trabalhamos 09h00 · «Esteja onde estiver», imagem)
ct-distancia-blazer-videochamada.jpg (photo-1616587226157, senhora de blazer em videochamada no portátil). Não usadas: ct-distancia-videoconferencia.jpg (photo-1760346547318, de costas, rosto não visível), ct-distancia-auscultadores.jpg (photo-1759984782172, t-shirt, menos profissional).
- 2026-12-06 · 2026-12-06-pode-chefe.jpg (photo-1758521540356) · 2026-12-06-a-cuidadora.jpg (photo-1762955911431) · 2026-12-06-b-patrimonio.jpg (photo-1709231968060) · 2026-12-06-mito-filho.jpg (photo-1758598738288) · não usada: 2026-12-06-a-mae.jpg (photo-1675179181640)
- 2026-12-07 · 2026-12-07-pode-volante.jpg (photo-1520088096110, volante com logótipo desfocado) · 2026-12-07-a-obra.jpg (photo-1553946550) · 2026-12-07-b-avo.jpg (photo-1577048982771) · 2026-12-07-termo.jpg (photo-1698047681465) · não usadas: 2026-12-07-pode-telemovel.jpg (photo-1711843295008), 2026-12-07-pode-telemovel2.jpg (photo-1670718296097), 2026-12-07-a-obra2.jpg (photo-1659353588817), 2026-12-07-b-avo2.jpg (photo-1706510410403, já usada a 23 nov.)
- 2026-12-08: 2026-12-08-emig-janela-aviao.jpg (capa carrossel extra 19h, emigrantes no Natal — o Dr. Miguel quis avião, não comboio); não usadas: emig-mala-rosa, emig-aeroporto, emig-carrinho, emig-camisa, emig-pista, emig-bege, emig-mangas, emig-escada, emig-casaco, emig-cabine
- 2026-12-08: 2026-12-08-pode-luzes.jpg (10h30) · 2026-12-08-a-mae1.jpg (12h30) · 2026-12-08-mala.jpg (18h00) · 2026-12-08-b-senhoria.jpg (20h00); não usadas: pode-loja, a-mae2, aeroporto
- 2026-12-09: 2026-12-09-pode-noiva.jpg (photo-1748040073588, 10h30) · 2026-12-09-a-arvore.jpg (photo-1670787223448, 12h30) · 2026-12-09-b-chaves.jpg (photo-1743487014165, 20h00); não usadas: a-luzes, a-loja, pode-casal
- 2026-12-09 (extra, O Advogado comenta, motos de água): 2026-12-09-mota-agua-colegas.jpg (photo-1554132267); também na versão com a primeira página do JN (0905-imagem.jpg, capa: fotos/2026-12-09-capa-jn.jpg, foto do Dr. Miguel); não usadas: mota-agua-senhora (photo-1741231953663), mota-agua-duas (photo-1680238577907)
- 2026-12-10-pode-chamine.jpg (photo-1732734109647) · 1030 imagem
- 2026-12-10-a-arvore2.jpg (photo-1765817445317) · 1230 carrossel
- 2026-12-10-b-assina.jpg (photo-1781888695510) · 2000 carrossel
- 2026-12-11-pode-viagem.jpg (photo-1722496074455) · 1030 imagem
- 2026-12-11-a-encomenda.jpg (photo-1772158397194) · 1230 carrossel
- viacao-carro-fumo.jpg (photo-1643323921193) · 2000 carrossel (descarregada a 14 nov., nunca publicada)

## 2026-12-11 (Como trabalhamos 11h00 · partilhas e heranças)
ct-herancas-mulher-moldura.jpg (photo-1508443069306, capa: senhora com moldura de fotografia de família); miguel-oficial-secretaria.jpg no fecho. Não usadas: ct-herancas-mulher-mesa.jpg (photo-1568048448285, a sorrir, pouca ligação ao tema); ct-herancas-mulher-album.jpg (photo-1701546858919, já usada a 26 nov.).

## 2026-12-11 (MCG Semanal n.º 2 · acidentes de viação)
semanal-n2-mulher-carro-telefone.jpg (photo-1738773627398, capa da revista: senhora encostada a um carro, mão na cabeça; não voltar a usar esta modelo). Não usadas: semanal-n2-mulher-sai-carro.jpg (photo-1561035045, rosto tapado), semanal-n2-mulher-carro-noite.jpg (photo-1786206089358, pouca ligação ao tema).
semanal-n2-reel-mulher-carro-mao-cabeca.jpg (photo-1681296115470, Reel de domingo 13 dez.: senhora de óculos escuros dentro do carro, mão na cabeça; não voltar a usar esta modelo). Não usadas: semanal-n2-reel-mulher-preocupada-volante.jpg (photo-1753155423540, plano demasiado fechado), semanal-n2-reel-homem-carro-mao-rosto.jpg (photo-1677538461290, muito escura).
- 2026-12-12: moedas-b (1030), redes-a (1230), heranca-a (2000); descarregadas e não usadas: moedas-a, redes-b (repetida), heranca-b

## 2026-12-12 (Como trabalhamos 11h00 · horário e línguas, imagem)
ct-horario-portatil-a.jpg (photo-1739993747244, senhora ruiva ao portátil à noite, luzes ao fundo; não voltar a usar esta modelo). Não usadas: ct-horario-secretaria-tablet.jpg (photo-1773332598414, vista de cima, rosto meio tapado pela chávena), ct-horario-noite-cidade.jpg (photo-1758773263238, de costas), ct-horario-mesa-luz-baixa.jpg (photo-1640130182464, muito escura, pessoa pequena).

## 2026-12-12 (Como trabalhamos 19h00 · Avenças 1/8 · Essential, carrossel recuperado de 6 dez.)
ct-essential-cadeira-telemovel.jpg (photo-1632282003613, capa: senhora de óculos a escrever no telemóvel, numa poltrona clara; não voltar a usar esta modelo); miguel-oficial-retrato.jpg no fecho. Não usadas: ct-essential-sofa-rosa.jpg (photo-1614366483613, boa, a sorrir no sofá; fica disponível), ct-essential-sofa-cinzento.jpg (photo-1792489067838, sem telemóvel; fica disponível), ct-essential-sofa-preto.jpg (photo-1739208974969, deitada, pouco profissional), ct-essential-sofa-branco.jpg (photo-1712219034377, imprópria, não usar), ct-essential-chao-telemovel.jpg (photo-1694407899371, rosto cortado).

## 2026-12-13
2026-12-13-ferias-a.jpg (photo-1637855192324, 10h30, senhora de camisola vermelha na secretária; logótipo do monitor desfocado); 2026-12-13-encomenda-a.jpg (photo-1640092258176, 12h30, senhora com caixa junto à árvore de Natal); 2026-12-13-patrimonio-e.jpg (photo-1758565811025, 20h00, senhora a ler numa sala elegante); miguel-cover.jpg nos fechos. Não usadas: encomenda-b (photo-1671721193817, disponível), patrimonio-a/b (photo-1750032517235 e 1750032517124, roupa imprópria para Património, não usar), patrimonio-c/d (já usadas antes), patrimonio-f (photo-1749704647390, disponível).

## 2026-12-13 (Como trabalhamos 10h00 · Avenças 3/8 · Certified Translations, carrossel)
ct-traducoes-fato-pasta.jpg (photo-1718622476148, capa: senhora de blazer com pasta azul ao peito; não voltar a usar esta modelo); miguel-oficial-secretaria.jpg no fecho. Não usadas: ct-traducoes-vestido-folha.jpg (photo-1646032540224, boa, blazer preto e pasta branca, de perfil; fica disponível), ct-traducoes-pasta-b.jpg (photo-1736939666674, fundo branco de estúdio, com portátil), ct-traducoes-fato-branco.jpg (photo-1686628120260, capa de diploma com emblema, não usar).

## 2026-12-13 (Como trabalhamos 16h00 · consulta jurídica, 100 €, imagem recuperada de 7 dez.)
ct-consulta100-caneta-cadeira.jpg (photo-1553605455, senhora de óculos vermelhos, pensativa, com caneta; inscrição da caneta desfocada; não voltar a usar esta modelo). Não usadas: ct-consulta100-verde-assina.jpg (photo-1786206432184, a assinar numa festa, vestido decotado, pouco adequada), ct-consulta100-assina-b.jpg (photo-1761671614144, preto e branco, só mãos, nomes no papel, não usar), ct-consulta100-janela.jpg (photo-1773688199528, noiva em robe, não usar), ct-consulta100-mesa.jpg (photo-1632088691097), ct-consulta100-secretaria-escreve.jpg (photo-1682988670855), ct-consulta100-camisa-branca.jpg (photo-1616740795271), ct-consulta100-papeis-teclado.jpg (photo-1623177623389) e ct-consulta100-prancheta.jpg (photo-1762341111239): sem rosto; ct-consulta100-camisa-le.jpg (photo-1621873783043, revista e copo de vinho), ct-consulta100-folha-preto.jpg (photo-1624260473744, rosto tapado), ct-consulta100-dossier.jpg (photo-1679508057008, é um homem); photo-1765650113679 pedida e não descarregada.

## 2026-12-14 (pacote diário, refeito a pedido do Dr. Miguel)
2026-12-14-online-b.jpg (photo-1713810189207, senhora loira em videochamada ao telemóvel) 10h30; 2026-12-14-at-a.jpg (photo-1652354989460, ombro ligado) carrossel A; 2026-12-14-viacao-b.jpg (photo-1760804462197, carro branco com a frente danificada) 18h00; 2026-12-14-emig-b.jpg (photo-1792067804081, senhora loira de blazer a fechar a mala do carro) carrossel B; miguel-cover.jpg nos fechos. Descarregadas e não usadas: familia-a (photo-1795151986140), acidente-a (photo-1788610504668), luzes-a (photo-1765107127496), luzes-b (photo-1766582888708), transito-a (photo-1623311785782), emig-a (photo-1772466669620, matrículas visíveis). Não usar (já constavam de fetch antigos): carta-a, carta-b, chave-a, online-a, viacao-a.

## 2026-12-14 (Como trabalhamos 16h00 · família e menores, carrossel recuperado de 8 dez.)
ct-familia-abraco-rua.jpg (photo-1762175029293, capa: mãe ruiva de olhos fechados abraçada ao filho loiro; não voltar a usar esta modelo); miguel-oficial-retrato.jpg no fecho. Não usadas: ct-familia-colo.jpg (photo-1475609471617, rosto da mãe tapado, criança a chorar), ct-familia-varanda.jpg (photo-1793317131180, preto e branco), ct-familia-bracos.jpg (photo-1704389796314, preto e branco, mãe de costas), ct-familia-segura.jpg (photo-1663159338533, muito escura, pessoas pequenas).
- 2026-12-15: 2026-12-15-jantar-a.jpg (photo-1662515246937) imagem 10h30 jantar de Natal · 2026-12-15-alternada-a.jpg (photo-1694402705670) carrossel A residência alternada · 2026-12-15-emprestimo-a.jpg (photo-1758691032009) carrossel B Património empréstimo · descarregadas e não usadas: jantar-b (1704312421210), alternada-b (1759198055433), emprestimo-b (1622031174531)

## 2026-12-15 (Como trabalhamos 10h00 · Direito do trabalho, carrossel)
ct-trabalho-secretaria.jpg (photo-1762341104634, capa: senhora de cabelo preto comprido, de preto, à secretária; não voltar a usar esta modelo); miguel-oficial-secretaria.jpg no fecho. Não usadas: ct-trabalho-prateleira.jpg (photo-1584611139207, senhora de óculos num armazém, a sorrir; boa, fica disponível), ct-trabalho-oculos.jpg (photo-1757353614837, fundo de estúdio, braços cruzados), ct-trabalho-concentrada.jpg (photo-1753340328020, de perfil a escrever, copo em primeiro plano), ct-trabalho-camisa-branca.jpg (photo-1628587259967, pose de moda, não usar), ct-trabalho-camisa-azul.jpg (photo-1760351561005, logótipo no portátil e letras na parede, não usar).

## 2026-12-15 (Como trabalhamos 19h00 · Avenças 2/8 · Essential Plus Videoconferência, carrossel recuperado de 9 dez.)
ct-eplus-auscultadores.jpg (photo-1760349748527, capa: senhora de cabelo curto com auscultadores, caneta e caderno, ao portátil; não voltar a usar esta modelo); miguel-oficial-retrato.jpg no fecho. Não usadas: ct-eplus-mesa-c.jpg (photo-1663524789655, senhora de cabelo curto ao telefone e ao portátil; boa, fica disponível), ct-eplus-mesa-b.jpg (photo-1663524789648, a mesma senhora, sem rosto), ct-eplus-camisola-azul.jpg (photo-1581668181500, de costas), ct-eplus-mesa-d.jpg (photo-1683534239440, de óculos a escrever, pequena na imagem), ct-eplus-mesa-e.jpg (photo-1730343464487, de auscultadores, ar aborrecido), ct-eplus-mesa-f.jpg (photo-1718279596703, de costas), ct-eplus-pasta-mesa.jpg (photo-1765650114537, banco de jardim), ct-eplus-cadeira.jpg (photo-1620639875403, marca na camisola, não usar), ct-eplus-bege.jpg (photo-1587613990051, na cama, logótipo no portátil), ct-eplus-de-pe.jpg (photo-1739300293504, logótipo no portátil, não usar), ct-eplus-folha.jpg (photo-1598966474753, aplicação visível no telemóvel), ct-eplus-mesa-portatil.jpg (photo-1689626697446, sem rosto), ct-eplus-secretaria.jpg (photo-1669255034434, estúdio de podcast), ct-eplus-video-telemovel.jpg (photo-1763742131638, só o ecrã do telemóvel).
- 2026-12-16: 2026-12-16-estrangeiro-chamada.jpg (10h30), 2026-12-16-experimental-loja.jpg (12h30), 2026-12-16-inquilina-porta.jpg (20h00); rejeitadas: estrangeiro-telemovel (marca no boné), experimental-loja-b, inquilina-casa

## 2026-12-16 (Como trabalhamos 10h00 · Avenças 4/8 · Personal Lawyer Premium, carrossel)
ct-premium-chamada-portatil.jpg (photo-1759903553683, capa: senhora de óculos e casaco de ganga claro ao telemóvel, com portátil, junto a uma janela com vista de cidade; não voltar a usar esta modelo); miguel-oficial-secretaria.jpg no fecho. Não usadas: ct-premium-escritorio-claro.jpg (photo-1792489067821, de perfil à secretária com o telemóvel; boa, fica disponível), ct-premium-escritorio-b.jpg (photo-1792489067771, a mesma senhora, atrás de um vidro), ct-premium-esplanada.jpg (photo-1765648684593, nome de café e marca do portátil visíveis, não usar), ct-premium-fato-riso.jpg (photo-1770871820934, a rir às gargalhadas, pouco adequada), ct-premium-fato-secretaria.jpg (photo-1762864239994, pose de moda, não usar), ct-premium-mesa-chamada.jpg (photo-1683349378951, fundo cor-de-rosa de estúdio), ct-premium-sentada-chamada.jpg (photo-1777196975554, na rua, num banco).

## 2026-12-16 (Como trabalhamos 16h00 · consulta jurídica, parecer escrito, imagem recuperada de 10 dez.)
ct-parecer-camisola-verde.jpg (photo-1578904105689, senhora de cabelo ruivo encaracolado e camisola verde a ler num café; não voltar a usar esta modelo). Não usadas: ct-parecer-blazer-cinzento.jpg (photo-1605515593661, a ler uma revista, luz fraca), ct-parecer-folha-branca.jpg (photo-1616834427288, mapa com nome de parque, sem rosto, não usar), ct-parecer-jornal-casaco.jpg (photo-1633815354474, jornal, pose de moda), ct-parecer-oculos.jpg (photo-1574263424237, grande plano de perfil, sem documento), ct-parecer-secretaria-a.jpg (photo-1698743403383, de costas) e ct-parecer-secretaria-b.jpg (photo-1698059133660, de perfil, pequena na imagem).
- 2026-12-17: 2026-12-17-garagem-a.jpg (photo-1774980736633) imagem 10h30 garagem · 2026-12-17-imi-a.jpg (photo-1782332315734, senhora de macacão preto com pasta à porta de casa) carrossel A IMI herança · 2026-12-17-lda-b.jpg (photo-1775163024488, mãos sobre impressos à mesa) carrossel B Património Lda · descarregadas e não usadas: garagem-b (1670800870981), garagem-c (1621779938022), imi-b (1758925403705), lda-a (1726594701898, logótipo kaffie, não usar)

## 2026-12-17 (Como trabalhamos 10h00 · O escritório, formas de pagamento, imagem)
ct-pagamento-banco.jpg (photo-1700190830742, senhora de cabelo preto apanhado, top branco e calças lilases, ao telemóvel na cozinha, com portátil; não voltar a usar esta modelo). Não usadas: ct-pagamento-cadeira.jpg (photo-1679286367419, senhora de camisola branca ao telemóvel num sofá; boa, fica disponível), ct-pagamento-chao.jpg (photo-1713526720041, sentada no chão com telemóvel e portátil; disponível), ct-pagamento-telemovel-maos.jpg (photo-1636928332666, só mãos), ct-pagamento-portatil-castanho.jpg (photo-1577482668043, caixa de produto com marca, não usar), ct-pagamento-cadeira-cinza.jpg (photo-1610414329036, marca visível, não usar), ct-pagamento-cafe.jpg (photo-1598221860268, pequena na imagem), ct-pagamento-cartao-telemovel.jpg (photo-1711397818310, é um homem), ct-pagamento-carteira-a/b.jpg (photo-1623295291831 e 1623295291838, só mãos e cartões com marca), ct-pagamento-casaco-branco.jpg (photo-1619040086465, na rua, autocarro), ct-pagamento-casaco-verde.jpg (photo-1707394315382, logótipo no portátil, não usar), ct-pagamento-castanho.jpg (photo-1623619096678, rosto tapado pelo cabelo), ct-pagamento-cartao-azul.jpg (photo-1597463330912, só mão), ct-pagamento-mesa-cartao.jpg (photo-1654263937085, só mãos e terminal), ct-pagamento-terminal.jpg (photo-1556742521, marca no terminal, não usar).

## 2026-12-17 (Como trabalhamos 19h00 · consulta jurídica, carta com prazo, imagem recuperada de 14 dez.)
ct-carta-olha-baixo.jpg (photo-1554062428, grande plano de senhora de cabelo apanhado e argolas, a olhar para baixo, séria; não voltar a usar esta modelo). Não usadas: ct-carta-vestido-branco.jpg (photo-1692343271723, envelope entregue em mão, sem rosto; disponível), ct-carta-notas.jpg (photo-1585554414795, senhora loira de preto a escrever num caderno; disponível), ct-carta-camisa-azul.jpg (photo-1610387879421, a sorrir com revistas), ct-carta-blazer-branco.jpg (photo-1629726343583, estilista com fita métrica e desenhos), ct-carta-blazer-sombra.jpg (photo-1772442164600, a sorrir, muito escura), ct-carta-janela.jpg (photo-1687054250524, de costas), ct-carta-sombra.jpg (photo-1712844409085, só mão e carta manuscrita), ct-carta-envelope-castanho.jpg (photo-1735050871590, só envelope), ct-carta-pasta-caneca.jpg (photo-1571510176404, rosto tapado, texto na capa), ct-carta-sofa.jpg (photo-1599875333731, pequena, de chapéu), ct-carta-dossier-a/b.jpg (photo-1646617747565 e 1646617747563) e ct-carta-papel-lapis.jpg (photo-1646617747571): sem rosto; ct-carta-envelope.jpg (photo-1549009810, texto no envelope), ct-carta-escreve.jpg (photo-1733685372616, de costas), ct-carta-mao-na-cabeca.jpg (photo-1560543685, preto e branco), ct-carta-mesa-cinzento.jpg (photo-1622843058463, muito escura), ct-carta-mesa-le.jpg (photo-1543900399, fora da idade pedida), ct-carta-papel-vermelho.jpg (photo-1588766036491, sem rosto), ct-carta-porta.jpg (photo-1673106020385, sem rosto), ct-carta-poltrona.jpg (photo-1627231603588, de máscara), ct-carta-sala.jpg (photo-1660581839602, pequena e escura), ct-carta-mesa-escreve.jpg (photo-1653157908299, estudante a escrever), ct-carta-caderno.jpg (photo-1544654825, sem rosto).

## 2026-12-18 (tarefa diária)
2026-12-18-entrevista-a.jpg (photo-1698047682091, entrevista, recrutadora de óculos a cumprimentar candidata) · 1030 pode-entrevista-gravidez
2026-12-18-natal-a.jpg (photo-1674049405554, senhora junto à árvore de Natal a ler) · 1230 carrossel Sandra
2026-12-18-tornozelo-a.jpg (photo-1786053801739, senhora de vestido vermelho com tornozelo ligado, num banco à porta de casa) · 2000 carrossel Rita
Não usada: 2026-12-18-natal-b.jpg (photo-1546967810, senhora de camisola verde a ler junto à árvore; disponível)

## 2026-12-18 (Como trabalhamos 10h00 · Acidentes de viação, carrossel)
ct-viacao-pescoco-amarelo.jpg (photo-1775498688268, capa: senhora de cabelo castanho comprido e t-shirt amarela, com as mãos no pescoço, séria; não voltar a usar esta modelo); miguel-oficial-retrato.jpg no fecho. Não usadas: ct-viacao-de-pe.jpg (photo-1541446998555, senhora de franja e casaco preto junto a um carro azul; boa, fica disponível), ct-viacao-janela.jpg (photo-1717367199086, de perfil dentro do carro; disponível), ct-viacao-volante.jpg (photo-1532444632092, pensativa ao volante, símbolo da marca no volante, não usar), ct-viacao-chamada-b.jpg (photo-1646641503203, de cachecol dentro do carro, pose de moda), ct-viacao-chamada-a.jpg (photo-1685893417834, de costas), ct-viacao-ombro.jpg (photo-1728088734765, pose de moda), ct-viacao-pescoco-branco.jpg (photo-1711819400768, sem rosto), ct-viacao-dentro.jpg (photo-1664828308091, preto e branco), ct-viacao-ao-lado.jpg (photo-1664828308234, matrícula visível, não usar), ct-viacao-carro-preto.jpg (photo-1602011748723, matrícula e marca visíveis, não usar), ct-viacao-pneu.jpg (photo-1647543209042, pose de moda à noite, não usar).
- 2026-12-18 · viacao-v3-ferida-ambulancia.jpg (imagem gerada no Canva, capa do «Como trabalhamos – Acidentes de viação») · não usadas: viacao-v2-primeirossocorros.jpg, viacao-v2-paramedico.jpg, viacao-v2-bombeiros-vitima.jpg, viacao-v2-bombeiros-carro.jpg, viacao-v2-estrada-noite.jpg, viacao-v2-cabeca-carro.jpg (já usada a 4 dez.)

## 2026-12-18 (MCG Semanal n.º 3 · Reel de 20 dez., 19h30)
semanal-n3-pai-filha-arvore.jpg (photo-1730389658572, pai e mãe a puxar uma manta com a filha, junto à árvore de Natal; plano 1) · semanal-n3-mae-filha-prendas.jpg (photo-1730389658758, mãe e filha com uma prenda, junto à árvore; plano 2). Não usadas: semanal-n3-pai-filha-maos.jpg (photo-1730389658656, disponível); semanal-n3-mae-filha-arvore.jpg (photo-1706510410403, já usada antes: não usar). Capa do carrossel: capa do MCG Semanal n.º 3 (fotografia do Dr. Miguel, miguel_13).
- 2026-12-18 · MCG Semanal n.º 3, capa nova (pedido do Dr. Miguel): semanal-n3-capa-operario-gorro.jpg (photo-1722898414188, operário de gorro preto e casaco amarelo de alta visibilidade, barba grisalha, sério; logótipo do casaco apagado; não voltar a usar este modelo). Não usadas: semanal-n3-capa-homem-fato-macaco.jpg (photo-1783323085468) e semanal-n3-capa-homem-braco-partido.jpg (photo-1734445007221), disponíveis.
## 2026-12-19
2026-12-19-mala-1.jpg (photo-1758520387756, senhora de óculos com sacos de compras num centro comercial; 10h30) · 2026-12-19-tir-4b.jpg (photo-1581573878663, senhora de rosa a arrumar caixas de mudança na cozinha, logótipos desfocados; 12h30 capa e fecho) · 2026-12-19-deserdar-1.jpg (photo-1646617747569, senhora a escrever à mesa; 20h00 capa). Não usadas: tir-1/tir-2 (photo-1716827172262/-172675), tir-3 (photo-1597149116861), mala-2 (photo-1758520387491).

## 2026-12-19 (Como trabalhamos 11h00 · Qual pacote para quem?, imagem única)
ct-pacotes-mesa.jpg (photo-1731801612481, senhora de cabelo escuro comprido e t-shirt branca, de perfil, com um copo de café, num café; recortada acima do portátil, que tem o símbolo da marca; não voltar a usar esta modelo). Não usadas: ct-pacotes-janela.jpg (photo-1692660229286, senhora pequena ao fundo de uma sala com janelas altas; disponível), ct-pacotes-oculos.jpg (photo-1590155373867, rosto meio tapado por um jornal, pose de moda), ct-pacotes-olha-portatil.jpg (photo-1657804117970, símbolo da marca do portátil em grande, não usar), ct-pacotes-portatil-branca.jpg (photo-1617630012152, sentada no chão junto à janela, símbolo da marca do portátil visível, não usar).

- 2026-12-20: 2026-12-20-alcool-3.jpg (1030, jovens com estrelinhas), 2026-12-20-baixa-1.jpg (1230 capa, médico e tala), 2026-12-20-venda-1.jpg (2000 capa, família a assinar)

## 2026-12-20 (Como trabalhamos 10h00 · Avenças 5/8, Personal Lawyer Premium Emigrantes, carrossel)
ct-premium-emig-tablet-janela.jpg (photo-1747741744101, capa: senhora loira de cabelo pelos ombros e blusa estampada preta e laranja, de perfil, com um tablet junto a uma janela; não voltar a usar esta modelo); miguel-oficial-secretaria.jpg no fecho. Não usadas: ct-premium-emig-cafe-portatil-chamada.jpg (photo-1765648684576) e ct-premium-emig-cafe-telemovel.jpg (photo-1765648763952): senhora de camisa branca ao telemóvel numa esplanada, marca do portátil visível, só com recorte; ct-premium-emig-janela-portatil.jpg (photo-1539070061595, símbolo da marca do portátil em grande, não usar); ct-premium-emig-janela-sorri.jpg (photo-1782061816997, jovem de t-shirt junto a uma janela com arranha-céus, texto na t-shirt); ct-premium-emig-sofa-portatil.jpg (photo-1646323354823, senhora ruiva de óculos no sofá com tablet, luz de candeeiro; disponível); ct-premium-emig-varanda-cidade.jpg (photo-1781254876844, de costas); ct-premium-emig-varanda-telemovel.jpg (photo-1596950555925, de máscara, cidade identificável, não usar).

## 2026-12-20 (carrossel extra de 21 dez., 19h00)
2026-12-20-dobro-1.jpg (capa do carrossel «Mito ou lei?» devolução em dobro); miguel-oficial-secretaria.jpg no fecho

- 2026-12-21: 2026-12-21-carro-2.jpg (1030, mãe com o filho ao colo no carro), 2026-12-21-culpa-1.jpg (1230 capa, pulso ligado), 2026-12-21-divorcio-1.jpg (2000 capa, casal afastado no sofá); miguel-cover.jpg e miguel-oficial-retrato.jpg nos fechos. Não usadas: carro-1 (autocarro, disponível), carro-3 (bebé à janela do carro, disponível), culpa-2 (repetida de limitacoes-mulher-pulso, não usar)

## 2026-12-21 (Como trabalhamos 10h00 · Consulta jurídica, «Que documentos enviar?», imagem única, guia CONSULTA)
ct-docs-extra-3.jpg (photo-1716545617957, senhora loira de cabelo comprido, óculos de massa e blazer azul-escuro, com o telemóvel e um portátil fechado, numa esplanada; não voltar a usar esta modelo). Não usadas: ct-docs-telemovel-mesa.jpg (photo-1684833757559, a fotografar papéis numa mesa, sem rosto; convites de casamento), ct-docs-papel-olha.jpg (photo-1692188839861, a fotografar um mapa, sem rosto), ct-docs-mesa-telemovel-a/b.jpg (photo-1695374688340 e 1695374688755, sem rosto), ct-docs-casaco-papeis.jpg (photo-1662919633691, preto e branco), ct-docs-extra-1.jpg (photo-1643700419516, de costas), ct-docs-extra-2.jpg (photo-1649403862105, de costas), ct-docs-rosa-pastas.jpg (photo-1768875820800, pastas coloridas, sem rosto), ct-docs-blazer-telemovel.jpg (photo-1630589608376, marca no telemóvel, não usar), ct-docs-mesa-c.jpg (photo-1635766675856, sem rosto, revistas), ct-docs-camisa-azul.jpg (photo-1629397693644, de costas), ct-docs-secretaria.jpg (photo-1762558978967, texto na t-shirt e marca do portátil, não usar), ct-docs-laco.jpg (photo-1791084165627, pequena e escura).

- 2026-12-22: 2026-12-22-horario-1.jpg (1030, photo-1753161618072, senhora loira numa loja de roupa ao telemóvel), 2026-12-22-bullying-1.jpg (1230 capa, photo-1785595440393, senhora loira com a cabeça entre os braços; portátil com símbolo de marca escondido pela película), 2026-12-22-obra-2.jpg (2000 capa) e 2026-12-22-obra-1.jpg (2000 fecho), mesma senhora loira de camisa preta numa cozinha moderna (photo-1771862860802 e -814; não voltar a usar esta modelo); miguel-cover.jpg no fecho de 1230. Não usadas: bullying-2 (photo-1592806088932, jovem a tapar a cara, escuro; disponível), bullying-3 (já usada antes e com marca na camisola, não usar), obra-3 (photo-1758565810993, senhora de costas numa cozinha; disponível).

## 2026-12-22 (Como trabalhamos 10h00 · Áreas, Portugueses no estrangeiro, carrossel, guia ESTRANGEIRO)
ct-emig-arvore.jpg (photo-1708610993265, capa: senhora de cabelo castanho comprido, gorro cinzento e casaco preto, de olhos fechados e a sorrir, à neve, com decorações de Natal ao fundo; a mala com símbolo de marca fica tapada pelo texto; não voltar a usar esta modelo); miguel-oficial-retrato.jpg no fecho. Não usadas: ct-emig-aeroporto-sorri.jpg (photo-1788631934024, senhora de tranças ao telefone num aeroporto; mala com símbolo de marca, só com recorte), ct-emig-ruiva-a.jpg e ct-emig-ruiva-b.jpg (photo-1701344435437 e photo-1701344435787, jovem ruiva de boina com mala antiga junto a um lago; disponíveis), ct-emig-neve-mala.jpg (photo-1674000480720, casaco rosa, sentada numa mala na neve, pose de moda), ct-emig-plataforma.jpg (photo-1761395021105, de costas numa estação), ct-emig-estacao-espera.jpg (photo-1686121707209, de costas), ct-emig-floral-pedra.jpg (photo-1786428013844, de costas, verão), ct-emig-passeio-vermelha.jpg (photo-1713972193953, de costas), ct-emig-rua-sol.jpg (photo-1731695036537, silhueta), ct-emig-terminal.jpg (photo-1738170213099, de costas), ct-emig-sai-predio.jpg (photo-1729794531163, de costas, letreiro de loja, não usar), ct-emig-plataforma-vermelha.jpg (photo-1778881304957, sem pessoa em destaque), ct-emig-casaco-mala.jpg (photo-1494274782939, só a mão e a mala; disponível para pormenor).

## 2026-12-23
2026-12-23-voo-1.jpg (1030, photo-1628445419644, painel de partidas, pessoas de costas), 2026-12-23-doente-1.jpg (1230 capa, photo-1584541010075, senhora ruiva de óculos a tossir no sofá), miguel-cover.jpg (1230 fecho), 2026-12-23-cao-1.jpg (1800, photo-1786920415697, senhora de óculos com cão pequeno ao colo), 2026-12-23-renda-1.jpg (2000 capa e fecho, photo-1582142582231, senhora de cabelo encaracolado e óculos com telemóvel no sofá). Não usadas: doente-2 (photo-1612373914372), doente-3 (photo-1640087974611), cao-2 (photo-1741872458628).

## 2026-12-23 (Como trabalhamos 10h00 · Avenças 6/8, Personal Lawyer Super Premium, carrossel, guia CONSULTA; capa mudada a pedido do Dr. Miguel para uma família)
ct-sp-fam-sofa-a.jpg (photo-1672710184054, capa: pai de casaco verde, filho de óculos com um urso de peluche e mãe de cabelo preto comprido e camisola branca, num sofá verde, sala clara com árvore de Natal; não voltar a usar esta família); miguel-oficial-secretaria.jpg no fecho. Não usadas: ct-sp-escritorio.jpg (photo-1726860770564, senhora de fato azul-escuro sentada de perfil a sorrir num escritório; era a capa da primeira versão, que não chegou a sair; disponível), ct-sp-janela.jpg (photo-1726860771031, a mesma senhora à janela; disponível), ct-sp-jornal.jpg (photo-1753199452269, senhora pequena ao fundo de uma sala, de perfil), ct-sp-biblioteca.jpg (photo-1763444186194, preto e branco, pose de moda), ct-sp-secretaria.jpg (photo-1685541088069, senhora de casaco de malha a abraçar-se à secretária; disponível), ct-sp-estante.jpg (photo-1762341120551, jovem de conjunto preto junto a uma estante; disponível).
Famílias não usadas: ct-sp-fam-passeio.jpg (photo-1795151805955, pai com a filha ao colo e mãe de vestido branco, à porta de uma casa senhorial; disponível), ct-sp-fam-sol.jpg (photo-1779893529822, pais em traje de cerimónia com a filha, ao pôr do sol; disponível), ct-sp-fam-campo.jpg (photo-1643130420837, pais com a filha ao colo num campo; tatuagens visíveis), ct-sp-fam-cadeira.jpg e ct-sp-fam-parede.jpg (photo-1683650666858 e photo-1683650666910, mãe com dois filhos, sem pai; disponíveis), ct-sp-fam-sofa-b.jpg (photo-1740679954227, pais com a filha no sofá, caras pouco visíveis), ct-sp-fam-blocos.jpg (photo-1770872937716, pais a ver o filho pequeno brincar; criança de costas), ct-sp-fam-natal.jpg (photo-1762315318961, avós e crianças no Natal), ct-sp-fam-outono-a.jpg e ct-sp-fam-outono-b.jpg (photo-1742750276970 e photo-1742750278026, casal com bebé no outono), ct-sp-fam-estrada.jpg (photo-1651262225163, família ao longe num caminho), ct-sp-fam-relva.jpg (photo-1789887309186, família deitada na relva, ao longe), ct-sp-fam-caminho.jpg (photo-1792865728606, três adultos), ct-sp-fam-de-pe.jpg (photo-1720734497644, criança de costas, estampado na t-shirt, não usar), ct-sp-fam-piscina.jpg (photo-1749000092519, três adultos, não usar).
