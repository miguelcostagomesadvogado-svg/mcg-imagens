"""Guia «Como reclamar de uma seguradora em Portugal» (palavra SEGURO), jan. 2027. Rascunho para aprovação do Dr. Miguel.
Lido a 1 jan. 2027: RJCS (DL 72/2008) arts. 60, 100, 101, 102, 104, 115, 121, 122, 146; DL 291/2007 arts. 36 a 39; páginas da ASF (reclamações, provedor, meios de litígio) e CIMPAS."""
import importlib.util
sp=importlib.util.spec_from_file_location('m','gen_guias_2026-12-21.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
G=dict(t1="Como reclamar de uma seguradora",t2="em Portugal",mini="COMO RECLAMAR DE UMA SEGURADORA · PASSO A PASSO",corte=5,
intro="Nove pontos, em linguagem simples, para quem recebeu uma recusa, uma proposta baixa ou nenhuma resposta: o que pedir, a quem reclamar e quem pode mesmo decidir.",
pts=[
("Fale com um advogado logo que possível","Antes de aceitar um valor ou assinar um recibo de quitação. O que se escreve à seguradora nos primeiros dias pesa em tudo o que vem depois."),
("Participe e guarde prova","O prazo é o que estiver no contrato. Se o contrato nada disser, são oito dias a contar de quando soube. Conte o que aconteceu, com datas, e guarde o comprovativo de que enviou. <span class=\"lei\">Regime do contrato de seguro, art.&nbsp;100.º</span>"),
("Peça a recusa por escrito","Peça que lhe indiquem a cláusula ou o facto em que se baseiam e uma cópia da apólice, incluindo as condições gerais e especiais. Leia sobretudo as exclusões e a franquia."),
("No seguro automóvel, a seguradora tem prazos","<ul><li>Primeiro contacto: dois dias úteis.</li><li>Dizer se assume a responsabilidade nos danos materiais: em regra, mais 30 dias úteis. O prazo pode ser mais curto ou mais longo em certos casos.</li><li>Com feridos: em regra, 45 dias a contar do pedido de indemnização, se já houver alta e o dano for quantificável.</li></ul><span class=\"lei\">Decreto‑Lei n.º&nbsp;291/2007, arts.&nbsp;36.º e 37.º</span>",),
("A proposta é baixa?","No seguro automóvel, a proposta tem de ser razoável. Se for manifestamente insuficiente, a seguradora pode ter de pagar juros a dobrar sobre a diferença fixada pelo tribunal; nos danos corporais, há exceções. <span class=\"lei\">Decreto‑Lei n.º&nbsp;291/2007, arts.&nbsp;38.º e 39.º</span>"),
("Reclame primeiro à própria seguradora","Dirija‑se ao serviço de gestão de reclamações, por escrito. Não tem custos. A resposta deve chegar, em regra, em 20 dias úteis, ou 30 nos casos especialmente complexos."),
("Depois, o provedor do cliente","Pode recorrer a ele se não lhe responderem ou se não concordar com a resposta. Aprecia a reclamação em 30 dias, ou 45 nos casos mais complexos. Faz recomendações, mas a seguradora pode não as aceitar."),
("Saiba quem pode decidir","<ul><li>A autoridade dos seguros (ASF) esclarece e fiscaliza as seguradoras. Não decide quem teve culpa nem fixa a sua indemnização.</li><li>O centro de arbitragem dos seguros (CIMPAS) faz mediação e arbitragem.</li><li>Os julgados de paz tratam de causas até 15.000 euros.</li><li>Os tribunais decidem quando não há acordo.</li></ul>"),
("Não deixe passar os prazos","Não conte com a reclamação para parar os prazos da lei. Os direitos do contrato de seguro prescrevem, em regra, em cinco anos; a indemnização por acidente de viação, em regra, em três. No acidente de trabalho o caminho é outro: o processo corre no tribunal do trabalho e tem prazos próprios. <span class=\"lei\">Regime do contrato de seguro, art.&nbsp;121.º; Código Civil, art.&nbsp;498.º</span>"),
],
cx=["Apólice e condições do contrato","Participação e comprovativo do envio","Cartas e e‑mails da seguradora","Fotografias e testemunhas","Relatórios médicos e faturas","Orçamentos e relatório da peritagem","Reclamação e respetiva resposta","Datas de tudo, numa folha"])
h=m.html(G)
r=open('despedimento.html').read();r=r[r.index('<div class="redes">'):r.rindex('<div class="pe">')]
i=h.rindex('<div class="pe">');h=(h[:i]+r+h[i:]).replace('DEZEMBRO DE 2026','JANEIRO DE 2027').replace('dezembro de 2026','janeiro de 2027')
h=h.replace('</style>','.it{margin-bottom:5.2mm}body{font-size:11.8pt}p,li{text-align:left!important}.topo{padding-top:12mm;padding-bottom:8mm}.corpo{padding-top:7mm}</style>',1)
h=h.replace('<p><ul>','<ul>').replace('</ul></p>','</ul>').replace('</ul><span','</ul><p><span')
for w in('400','600','700'):pass
lf=''.join(f"@font-face{{font-family:Lora;font-weight:{w};font-style:{s};src:url(node_modules/@fontsource/lora/files/lora-latin-{w}-{s}.woff2)}}" for w,s in((400,'italic'),(700,'normal')))
open('reclamar-de-seguradora.html','w').write(h)
open('print.html','w').write(h.replace('<style>','<style>'+lf,1));0 and None
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page();g.goto('file:///tmp/v/print.html');g.evaluate('document.fonts.ready')
  g.pdf(path='guia.pdf',prefer_css_page_size=True,print_background=True);b.close()
