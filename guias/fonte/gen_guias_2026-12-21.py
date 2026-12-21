#!/usr/bin/env python3
"""Gera a fonte HTML dos guias novos (21 dez. 2026), no molde de guias/fonte/pensao-de-alimentos.html.
Textos vistos pelo Dr. Miguel a 11 dez. 2026 (conversa «Ideias de baixo custo»). Sem números de artigos."""
import re, sys, os

MOLDE = open("/home/claude/mcg-imagens/guias/fonte/pensao-de-alimentos.html", encoding="utf-8").read()
CSS = re.search(r"<style>.*?</style>", MOLDE, re.S).group(0).replace("</style>", "body{font-size:12.4pt}h2{font-size:15.5pt;margin-bottom:1.6mm}.it{margin-bottom:8.5mm}.n{flex:0 0 11mm;height:11mm}.topo p{font-size:11.6pt}.caixa{margin-top:6mm}.caixa li{font-size:11pt}.lema{margin-top:9mm}</style>")
PE1 = ('<div class="pe"><div><b>Miguel Costa Gomes · Advogado · C.P. 11209P</b><br>+20 anos de experiência como Advogado</div>'
       '<div>miguelcostagomes-11209P@adv.oa.pt<br>+351 960 225 890 · mcgadvogado.pt</div></div>')
PE2 = ('<div class="pe"><div><b>Miguel Costa Gomes · Advogado · C.P. 11209P</b><br>miguelcostagomes-11209P@adv.oa.pt · +351 960 225 890</div>'
       '<div>Informação geral, atualizada em dezembro de 2026.<br>Não dispensa a análise do caso concreto por um advogado.</div></div>')

G = {
 "despedimento": dict(
  t1="Despedimento:", t2="o que fazer, passo a passo", mini="DESPEDIMENTO · O QUE FAZER, PASSO A PASSO", corte=5,
  intro="Oito pontos, em linguagem simples, para quem foi despedido ou vai deixar a empresa: o que não assinar, o que guardar e os prazos que não pode deixar passar.",
  pts=[
   ("Fale com um advogado logo que possível", "Antes de assinar qualquer papel ou de aceitar valores. Há prazos curtos, e o que se assina nos primeiros dias é difícil de corrigir depois."),
   ("Não assine nada no momento", "Acordos e declarações de quitação levam‑se para casa, com cópia, para ler com calma."),
   ("Peça a comunicação por escrito", "Um despedimento dito de boca deixa dúvidas sobre a data e os motivos. Peça que lhe entreguem a decisão por escrito e guarde o envelope ou o e‑mail."),
   ("Guarde o contrato, os recibos, os horários e as mensagens", "Mostram quanto ganhava, há quanto tempo trabalhava e o que foi combinado. Faça cópias antes de perder o acesso ao e‑mail e aos sistemas da empresa."),
   ("Atenção aos 60 dias", "A oposição ao despedimento apresenta‑se no tribunal, em formulário próprio. Passados 60 dias sobre a comunicação escrita do despedimento, ou sobre a cessação do contrato, se for posterior, o tribunal já não a aprecia."),
   ("Atenção ao prazo de um ano", "Salários, férias, subsídios e outros valores em dívida deixam de poder ser exigidos um ano depois de o contrato terminar."),
   ("Confira as contas finais", "Férias, subsídios de férias e de Natal e a compensação, quando devida. Peça as contas por escrito e compare‑as com os seus recibos."),
   ("Peça a declaração para o subsídio de desemprego", "É a empresa que a entrega. Peça‑a logo, para não atrasar o pedido do subsídio."),
  ],
  cx=["Contrato de trabalho e aditamentos", "Recibos de vencimento", "Carta ou e‑mail do despedimento", "Registos de horários e de férias",
      "Mensagens e e‑mails com a empresa", "Contas finais e comprovativo do pagamento", "Declaração para o desemprego", "Nomes de colegas que assistiram"]),
 "divorcio": dict(
  t1="Divórcio:", t2="os primeiros passos", mini="DIVÓRCIO · OS PRIMEIROS PASSOS", corte=4,
  intro="Sete pontos, em linguagem simples, para quem está a pensar em divorciar‑se ou acabou de se separar: os caminhos possíveis, o que tem de ficar acordado e o que não deve fazer à pressa.",
  pts=[
   ("Fale com um advogado logo que possível", "Antes de sair de casa, de assinar um acordo ou de mexer em contas. As primeiras decisões pesam em tudo o que vem depois."),
   ("Há dois caminhos", "Um casal que se entenda em tudo resolve o divórcio na conservatória do registo civil. A falta de acordo leva o processo para o tribunal."),
   ("Saiba o que tem de ficar acordado", "Contam os filhos menores, a casa de morada de família, os alimentos, os bens comuns e os animais de companhia."),
   ("Não saia de casa nem leve os filhos sem se aconselhar primeiro", "São decisões com consequências para a casa e para a vida dos filhos. Em caso de perigo, a segurança vem primeiro: peça ajuda de imediato."),
   ("Reúna os documentos", "Certidão de casamento, rendimentos, créditos e bens. Com os documentos à frente, percebe‑se depressa o que há para decidir."),
   ("Não assine acordos sob pressão", "O que ficar escrito sobre os filhos e a casa vale por muitos anos. Leve o texto para casa e leia‑o com calma."),
   ("Guarde os extratos e não esvazie contas comuns", "Os extratos mostram o que existia à data da separação. Levantamentos feitos à pressa acabam por ser discutidos mais tarde."),
  ],
  cx=["Certidão de casamento", "Certidões de nascimento dos filhos", "Declarações de IRS e recibos", "Extratos das contas bancárias",
      "Contratos de crédito", "Documentos da casa e dos carros", "Despesas dos filhos", "Mensagens importantes"]),
 "arguido": dict(
  t1="Foi constituído arguido:", t2="o que fazer", mini="CONSTITUÍDO ARGUIDO · O QUE FAZER", corte=5,
  intro="Oito pontos, em linguagem simples, para quem foi constituído arguido ou recebeu uma convocatória da polícia ou do tribunal: os seus direitos e os cuidados a ter desde o primeiro dia.",
  pts=[
   ("Fale com um advogado antes de prestar declarações", "Qualquer arguido pode escolher advogado ou pedir que lhe seja nomeado um defensor."),
   ("Ser arguido não é ser condenado", "É uma posição no processo, com direitos próprios."),
   ("Pode ficar em silêncio", "Sobre os factos, ninguém o pode obrigar a responder."),
   ("Na identificação, diga a verdade", "Quanto ao nome, à morada e aos restantes dados de identidade, a lei exige respostas verdadeiras."),
   ("Leia o que assina e peça cópia", "Os autos e os termos ficam no processo. Leia tudo antes de assinar e, se algo não corresponder ao que disse, peça a correção."),
   ("Cumpra o termo de identidade e residência", "Mudanças de casa e ausências superiores a cinco dias têm de ser comunicadas ao processo."),
   ("Abra sempre o correio", "As notificações seguem para a morada que indicou. Uma carta por abrir pode trazer uma data ou um prazo."),
   ("Não fale do caso com o queixoso, com testemunhas nem nas redes sociais", "O que disser ou escrever pode chegar ao processo."),
  ],
  cx=["Notificações e convocatórias recebidas", "O termo de identidade e residência", "Cópia do que assinou", "Datas e horas das diligências",
      "Nomes de quem pode testemunhar", "Mensagens e documentos sobre os factos", "Envelopes do correio recebido", "Comprovativo da morada atual"]),
 "senhorios-rendas-em-atraso": dict(
  t1="Senhorios:", t2="o inquilino deixou de pagar", mini="SENHORIOS · O INQUILINO DEIXOU DE PAGAR", corte=5,
  intro="Oito pontos, em linguagem simples, para o senhorio que tem rendas em atraso: o que a lei lhe dá, o que tem de fazer por escrito e o que nunca deve fazer por conta própria.",
  pts=[
   ("Fale com um advogado logo que possível", "Antes de enviar cartas ou de combinar prazos com o inquilino. Nestes casos, um passo mal dado pode atrasar tudo."),
   ("Tenha o contrato e os recibos em ordem", "O contrato escrito e os recibos emitidos mostram o que é devido e desde quando."),
   ("O atraso tem um custo para o inquilino", "As rendas em atraso vencem uma indemnização de 20&nbsp;% a favor do senhorio."),
   ("Três meses mudam tudo", "Com três meses de rendas por pagar, o senhorio ganha o direito de pôr fim ao contrato."),
   ("Comunique sempre por escrito", "Nestes casos, a forma da comunicação conta. Guarde cópia de tudo o que enviar e os comprovativos de entrega."),
   ("O inquilino ainda pode regularizar", "Depois de notificado, dispõe de um mês para pagar tudo, com a indemnização, e manter o contrato."),
   ("Não deixe acumular", "A lei dá ao senhorio apenas alguns meses para reagir ao atraso."),
   ("Nunca mude a fechadura nem corte a água ou a luz", "O despejo faz‑se pelas vias legais."),
  ],
  cx=["Contrato de arrendamento", "Recibos de renda emitidos", "Extratos com as rendas recebidas", "Cartas enviadas e avisos de receção",
      "Mensagens trocadas com o inquilino", "Lista das rendas em atraso", "Identificação dos fiadores", "Fotografias do estado da casa"]),
 "responsabilidades-parentais": dict(
  t1="Pais separados:", t2="responsabilidades parentais", mini="PAIS SEPARADOS · RESPONSABILIDADES PARENTAIS", corte=5,
  intro="Oito pontos, em linguagem simples, para pais que se separaram ou se vão separar: quem decide o quê, como se fixa a vida dos filhos e o que fazer quando o combinado não é cumprido.",
  pts=[
   ("Fale com um advogado logo que possível", "Antes de combinar regimes de boca ou de tomar decisões sozinho. O que se faz nos primeiros meses tende a ficar."),
   ("As decisões importantes continuam a ser dos dois", "A separação não retira a nenhum dos pais a palavra nas questões de particular importância da vida do filho."),
   ("O critério é a criança", "O interesse dela pesa mais do que a vontade de qualquer dos pais quando se fixam a residência e os convívios."),
   ("Ponha o acordo por escrito e peça a homologação", "Um acordo de boca é difícil de provar e de fazer cumprir."),
   ("Cumpra o que ficou fixado, mesmo em conflito", "O incumprimento pode ser levado ao tribunal."),
   ("Registe faltas e atrasos", "De preferência por mensagens escritas, com as datas."),
   ("Não leve a criança para fora do país por decisão sua", "Uma mudança para outro Estado exige o acordo dos dois pais ou uma decisão do tribunal."),
   ("Não use os filhos como mensageiros", "Os assuntos dos adultos tratam‑se entre adultos, por escrito se for preciso."),
  ],
  cx=["Certidões de nascimento dos filhos", "Acordo ou sentença, se existir", "Calendário dos convívios", "Mensagens sobre os filhos",
      "Registo de faltas e atrasos", "Despesas de saúde e de escola", "Horários de trabalho de cada um", "Contactos da escola e do médico"]),
 "acidente-de-trabalho-falta-de-seguranca": dict(
  t1="Acidente de trabalho", t2="por falta de segurança", mini="ACIDENTE DE TRABALHO · FALTA DE SEGURANÇA", corte=5,
  intro="Oito pontos, em linguagem simples, para quem se magoou no trabalho porque faltaram condições de segurança: o que muda na indemnização, o que deve registar e os prazos a cumprir.",
  pts=[
   ("Fale com um advogado logo que possível", "Antes de assinar declarações sobre o acidente ou de aceitar que não há nada a fazer."),
   ("Nem todos os acidentes valem o mesmo", "Uma falha da empresa nas regras de segurança alarga a indemnização à totalidade dos prejuízos, incluindo os não patrimoniais."),
   ("O seguro não desaparece", "As prestações normais continuam asseguradas pela seguradora."),
   ("Pense no que faltou", "Formação, equipamento de proteção, máquinas protegidas, andaimes seguros."),
   ("Fotografe o local antes de ser alterado", "Guarde também os nomes dos colegas que viram o acidente."),
   ("Pergunte pela inspeção do trabalho", "A ACT tem de ser avisada pela empresa nas 24 horas seguintes a um acidente grave."),
   ("Não aceite que a culpa foi sua sem o caso ser analisado", "Um descuido não basta para tirar o direito à reparação."),
   ("Atenção aos prazos", "O acidente comunica‑se à empresa em 48 horas, e o recurso ao tribunal tem de acontecer no ano seguinte à alta."),
  ],
  cx=["Participação do acidente", "Fotografias do local e da máquina", "Nomes dos colegas que viram", "Registos da formação recebida",
      "Equipamento de proteção entregue", "Relatórios e boletins clínicos", "Recibos de vencimento", "Cartas da seguradora"]),
 "emigrantes-assuntos-em-portugal": dict(
  t1="Vive no estrangeiro?", t2="Os seus assuntos em Portugal", mini="EMIGRANTES · ASSUNTOS EM PORTUGAL", corte=4,
  intro="Sete pontos, em linguagem simples, para portugueses que vivem fora e têm casa, terrenos, heranças, processos ou outros assuntos em Portugal.",
  pts=[
   ("Fale com um advogado em Portugal logo que possível", "Antes de marcar viagens ou de deixar o assunto para as férias. Muita coisa pode ser adiantada à distância."),
   ("Muitas vezes não precisa de vir a Portugal", "Uma procuração e reuniões por videoconferência resolvem grande parte dos assuntos."),
   ("Mantenha a morada atualizada nas Finanças", "É para lá que seguem as notificações."),
   ("Os prazos correm mesmo estando fora", "Uma carta por abrir pode ter um prazo a contar."),
   ("Tenha cópias digitais dos documentos", "Identificação, NIF, cadernetas prediais e escrituras."),
   ("Morreu um familiar com bens em Portugal?", "As Finanças esperam a participação do óbito até ao fim do terceiro mês seguinte, mesmo que os herdeiros vivam fora."),
   ("Não deixe casas e terrenos ao abandono", "Saiba quem tem as chaves e quem paga o IMI e o condomínio."),
  ],
  cx=["Documento de identificação e NIF", "Morada atualizada nas Finanças", "Cadernetas prediais e escrituras", "Procurações já passadas",
      "Contactos de quem tem as chaves", "Recibos de IMI e de condomínio", "Cartas recebidas em Portugal", "Certidões de óbito e de nascimento"]),
}


def item(n, h, p):
    return f'<div class="it"><div class="n">{n}</div><div><h2>{h}</h2><p>{p}</p></div></div>'


def html(g):
    titulo = f'{g["t1"]} {g["t2"]}'
    its = [item(i + 1, h, p) for i, (h, p) in enumerate(g["pts"])]
    c = g["corte"]
    cx = "".join(f"<li>{x}</li>" for x in g["cx"])
    return (f'<!doctype html><html lang="pt-PT"><head><meta charset="utf-8"><title>{titulo}</title>{CSS}</head><body>'
            f'<div class="pg"><div class="topo"><div class="selo">GUIA MCG ADVOGADO · DEZEMBRO DE 2026</div>'
            f'<h1>{g["t1"]}<br><em>{g["t2"]}</em></h1><p>{g["intro"]}</p></div>'
            f'<div class="corpo">{"".join(its[:c])}</div>{PE1}</div>\n'
            f'<div class="pg"><div class="mini">{g["mini"]}</div><div class="corpo">{"".join(its[c:])}</div>'
            f'<div class="caixa"><h3>O que convém guardar</h3><ul>{cx}</ul></div>'
            f'<div class="lema">O Advogado é o escudo e a espada do seu Cliente.</div>{PE2}</div></body></html>')


if __name__ == "__main__":
    out = sys.argv[1]
    for slug, g in G.items():
        with open(os.path.join(out, slug + ".html"), "w", encoding="utf-8") as f:
            f.write(html(g))
        print(slug)
