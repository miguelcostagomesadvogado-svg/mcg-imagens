from comp import *
AT,VI,TR,HE,TB='Acidentes de trabalho','Acidentes de viação','Trabalho','Heranças','Carta do tribunal'
L98='Lei n.º 98/2009, '
carro=lambda x,y,c,f=1:f'<g transform="translate({x} {y}) scale({f} 1)"><path d="M0 70q0-26 26-30l34-6 34-34h86l44 38 30 6q16 4 16 26v28H0z" fill="{c}"/><path d="M76 34l24-24h32v24zM142 10h32l26 24h-58z" fill="#F7F3E9"/><circle cx="62" cy="98" r="25" fill="#0d1628"/><circle cx="62" cy="98" r="10" fill="#c9ced6"/><circle cx="208" cy="98" r="25" fill="#0d1628"/><circle cx="208" cy="98" r="10" fill="#c9ced6"/></g>'
visor=f'<svg width="920" height="520" viewBox="0 0 920 520"><rect width="920" height="520" rx="40" fill="#0d1628"/><rect x="30" y="30" width="860" height="460" rx="14" fill="#c9ced6"/><rect x="30" y="330" width="860" height="160" fill="#5b6473"/><path d="M60 410H860" stroke="#fff" stroke-width="8" stroke-dasharray="60 40"/>{carro(160,255,"#14223B")}{carro(760,255,"#B3372F",-1)}<path d="M446 262l14 26 28-12-14 28 24 18-32 4-4 30-20-22-28 14 10-28-26-16 30-4z" fill="#E2C482"/><g stroke="#E2C482" stroke-width="9" fill="none"><path d="M70 130V70h60M790 70h60v60M850 390v60h-60M130 450H70v-60"/></g><circle cx="460" cy="100" r="0"/></svg>'
pess=lambda x,c='#E2C482':f'<g transform="translate({x} 0)" fill="{c}"><circle cx="0" cy="34" r="32"/><path d="M-54 138q0-62 54-62t54 62z"/></g>'
casa=f'<svg width="920" height="590" viewBox="0 0 920 590"><path d="M460 20L170 210h580z" fill="#B3372F"/><rect x="210" y="210" width="500" height="210" fill="#F7F3E9"/><g fill="#14223B"><rect x="425" y="290" width="70" height="130"/><rect x="265" y="270" width="95" height="85"/><rect x="560" y="270" width="95" height="85"/></g><path d="M460 420v22M170 452H750M170 448v20M460 440v28M750 448v20" stroke="#E2C482" stroke-width="7" fill="none" stroke-linecap="round"/><g transform="translate(0 474) scale(1 .82)">{pess(170)}{pess(460)}{pess(750)}</g></svg>'
banco='<svg width="130" height="100" viewBox="0 0 130 100"><path d="M65 4L8 34h114zM14 84h102v12H14z" fill="#14223B"/><path d="M28 42v36M53 42v36M77 42v36M102 42v36" stroke="#14223B" stroke-width="11"/></svg>'
bancos='<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px">'+''.join(f'<div class="p" style="border-radius:16px;height:210px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px">{banco}<b style="font:700 54px/1 C;color:#B3372F">?</b></div>' for _ in range(6))+'</div>'
corpo_fig='<svg width="920" height="560" viewBox="0 0 920 560"><g fill="#14223B"><circle cx="230" cy="72" r="56"/><path d="M120 190q0-46 46-46h128q46 0 46 46v160q0 22-22 22t-22-22V216h-10v324H174V216h-10v134q0 22-22 22t-22-22z"/><circle cx="690" cy="72" r="56"/><path d="M580 190q0-46 46-46h128q46 0 46 46v160q0 22-22 22t-22-22V216h-10v324H634V216h-10v134q0 22-22 22t-22-22z"/></g><circle cx="230" cy="290" r="26" fill="#E2C482"/><g fill="none" stroke="#B3372F"><circle cx="690" cy="290" r="32" fill="#B3372F"/><circle cx="690" cy="290" r="54" stroke-width="7"/><circle cx="690" cy="290" r="76" stroke-width="5"/></g><path d="M400 290h110M480 262l32 28-32 28" stroke="#8C6518" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/><g font-family="P" font-weight="800" font-size="36" text-anchor="middle" fill="#14223B"><text x="456" y="230">acidente</text></g></svg><div style="display:grid;grid-template-columns:1fr 1fr;text-align:center;font-weight:800;font-size:38px;margin-top:6px"><span>Antes</span><span>Depois</span></div>'
rel=lambda n,u:f'<div style="text-align:center"><div style="margin:auto;width:520px;height:520px;border-radius:50%;border:14px solid #14223B;display:flex;flex-direction:column;align-items:center;justify-content:center"><b style="font:700 230px/.95 C;letter-spacing:-8px">{n}</b><b style="font-size:46px">{u}</b></div></div>'
env='<svg width="920" height="480" viewBox="0 0 920 480"><rect x="60" y="30" width="800" height="430" rx="14" fill="#fff"/><path d="M60 44l400 250L860 44" fill="none" stroke="#14223B" stroke-width="8"/><g transform="rotate(-8 640 350)"><rect x="500" y="300" width="300" height="104" rx="12" fill="none" stroke="#B3372F" stroke-width="8"/><text x="650" y="368" font-family="P" font-weight="800" font-size="42" text-anchor="middle" fill="#B3372F">15 DIAS</text></g><g fill="#dfe3e8"><rect x="110" y="330" width="260" height="18"/><rect x="110" y="366" width="200" height="18"/></g></svg>'
chave='<svg width="920" height="400" viewBox="0 0 920 400"><rect x="520" y="10" width="300" height="380" rx="10" fill="#8C6518"/><rect x="552" y="42" width="236" height="140" fill="none" stroke="#F7F3E9" stroke-width="6"/><rect x="552" y="212" width="236" height="146" fill="none" stroke="#F7F3E9" stroke-width="6"/><circle cx="566" cy="200" r="26" fill="#14223B"/><path d="M566 190v22" stroke="#E2C482" stroke-width="8"/><g fill="none" stroke="#14223B" stroke-width="24"><circle cx="140" cy="200" r="62"/><path d="M202 200h230M370 200v54M420 200v44"/></g><path d="M446 150l56 100M502 150l-56 100" stroke="#B3372F" stroke-width="18" stroke-linecap="round"/></svg>'
G={'ACIDENTE':'Acidente de trabalho: o que a lei lhe garante','VIAÇÃO':'Acidente de viação: o que fazer, passo a passo','DESPEDIMENTO':'Despedimento: o que fazer, passo a passo','EMIGRANTE':'Herdou em Portugal e vive no estrangeiro? O que fazer, passo a passo','CONSULTA':'A sua consulta jurídica, passo a passo'}
# (data, slug, abertura, área, palavra, fundo capa, capa(...), [5.. (fundo, html)], fecho, formato, angulo, hashtags, legenda, comentário)
P=[]
def add(*a,**k):P.append((a,k))
add('2027-01-11','faltou-consulta-seguradora','A',AT,'ACIDENTE','n',dict(img='2027-01-01-peao-e.jpg',tit='Faltou à *consulta* da seguradora?',sub='O que conta é o motivo. E a prova dele.',modo='S',s=104,h=800,pos='60% 50%'),[
('c',corpo('A lei olha para o *motivo da falta.*',doc('Convocatória',[('Consulta','Ortopedia'),('Hora',''),('Situação','!Não compareceu')]),'Faltar com um motivo sério não é o mesmo que recusar o tratamento. Diga o que aconteceu e junte prova.')),
('o',corpo('O mesmo dia, *duas situações*',lados(('Com motivo',['Estava doente nesse dia','A convocatória não chegou','Não teve transporte'],'Explique e prove.'),('Sem motivo',['Não avisou','Não pediu nova data','Deixou de se tratar'],'Pode perder parte ou toda a indemnização.')),'A redução ou a perda só se coloca se a falta injustificada causar a incapacidade ou agravar o dano.',L98+'art. 30.º, n.º 2',80)),
('n',corpo('O que *escrever* à seguradora',msg('Seguradora','Não pude comparecer à consulta do dia marcado, pelo motivo que indico. Junto o comprovativo e peço uma nova data.','Recebemos a sua mensagem.'),'Escreva logo que possa. Se falar por telefone, confirme depois por escrito.')),
('w',corpo('Quatro papéis *para guardar*',pasta('A minha consulta',['A convocatória e a data em que chegou','A prova do motivo da falta','O pedido de nova consulta','A resposta da seguradora']),'E vá à consulta seguinte. Recusar o tratamento sem motivo pode sair caro.'))],
(1,'O motivo conta.|*A prova também.*'),'antes-depois','problema-solucao','#AcidenteDeTrabalho #Seguradora #Sinistrado',
'''Faltou à consulta marcada pela seguradora depois de um acidente de trabalho?
@
A falta, só por si, não apaga o acidente. A lei exige que a pessoa acidentada cumpra o tratamento, mas olha para o motivo.

O que diz o artigo 30.º da Lei n.º 98/2009:
1. Deve seguir o tratamento indicado pelo médico da seguradora, sem perder o direito de pedir um exame no tribunal.
2. Se a incapacidade ou o agravamento resultarem de uma recusa ou falta injustificada, a indemnização pode ser reduzida ou excluída.
3. Recusar uma cirurgia que ponha a vida em risco considera-se sempre justificado.

Por isso, se faltou, escreva logo que possa: diga o motivo, junte a prova e peça nova data. Guarde a convocatória, com o dia em que a recebeu.''','Já recebeu uma convocatória depois da data da consulta? Comente sim ou não. Para o guia, comente ACIDENTE. 📄')
add('2027-01-12','guardar-antes-de-sair-do-local','B',VI,'VIAÇÃO','n',dict(img='2026-12-30-carro-b.jpg',tit='O que guardar antes de *sair do local*',sub='Depois do acidente, a estrada fica limpa.',modo='S',s=100,h=790,pos='40% 50%'),[
('n',corpo('Fotografe *antes de mexer*',visor,'Se for seguro: a posição dos carros, as marcas no chão, os sinais e os danos. Primeiro de longe, depois de perto.')),
('c',corpo('Os dados do *outro carro*',doc('Anotar no local',[('Matrícula',''),('Seguradora',''),('N.º da apólice',''),('Condutor','!Nome e contacto'),('Hora e local','')]),'Sem a matrícula, tudo fica mais difícil. <span style="white-space:nowrap">Fotografe-a</span> também.')),
('o',corpo('Quem viu *vai-se embora* primeiro','<div style="display:grid;gap:24px">'+''.join(f'<div class="p" style="border-radius:16px;padding:26px 34px;display:flex;gap:30px;align-items:center;margin-left:{i*40}px;margin-right:{80-i*40}px"><svg width="110" height="130" viewBox="-60 0 120 140">{pess(0,"#14223B")}</svg><div style="flex:1;font-size:36px"><b>{t}</b><i style="display:block;height:16px;background:#dfe3e8;margin-top:18px"></i></div></div>' for i,t in enumerate(('Nome','Telefone','O que viu')))+'</div>','Peça o contacto das testemunhas enquanto ainda lá estão. Se houve feridos ou não há acordo, chame as autoridades.')),
('c',corpo('*8 dias* para participar',cal(8,cols=4),'Em regra, é o prazo máximo para comunicar o acidente à seguradora. O melhor é fazê-lo logo.','Decreto-Lei n.º 291/2007, art. 34.º',104))],
(0,'Primeiro, a segurança.|*Depois, a prova.*'),'lista','funcional','#AcidenteDeViação #SeguroAutomóvel #Trânsito',
'''O que deve guardar antes de sair do local do acidente?
@
Primeiro, a segurança: colete, triângulo e 112 se houver feridos. Depois, se for seguro, a prova:

1. Fotografias da posição dos carros, das marcas no chão, dos sinais e dos danos.
2. Matrícula, seguradora, número da apólice e contacto do outro condutor.
3. Nome e telefone das testemunhas, antes de elas irem embora.
4. A declaração amigável, se estiverem de acordo sobre o que aconteceu.
5. A participação à seguradora: no mais curto prazo possível e, em regra, até 8 dias depois do acidente ou do dia em que soube dele (artigo 34.º do Decreto-Lei n.º 291/2007).

Se teve dores, vá ao médico e guarde o relatório, mesmo que pareça pouco.''','Tem uma declaração amigável no carro? Comente sim ou não. Para o guia, comente VIAÇÃO. 📄')
add('2027-01-14','chefia-deixou-de-falar-assedio','C',TR,'DESPEDIMENTO','n',dict(img='2026-12-28-apelido-d.jpg',tit='«A chefia *deixou de me falar.*»',sub='Retirou-me as tarefas. É assédio?',modo='S',s=108,pos='50% 50%',h=830),[
('c',corpo('Primeiro, as tarefas.|Depois, *o silêncio.*','<div class="p" style="margin:0 40px;padding:36px 50px;transform:rotate(-2deg);font-size:40px"><p style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:4px solid #14223B;padding-bottom:14px"><b>As minhas tarefas</b><span class="ei">Exemplo ilustrativo</span></p>'+''.join(f'<p style="padding:calc(20px*var(--g)) 0;border-bottom:2px solid #e6e0d2;text-decoration:line-through;text-decoration-color:#B3372F;text-decoration-thickness:6px;color:#5b6473">{x}</p>' for x in('Atender clientes','Preparar a reunião de equipa','Responder aos fornecedores','Fechar o mês'))+'</div>','Ficar na empresa sem trabalho e sem resposta pode não ser só mau ambiente.')),
('o',corpo('O que a lei *chama assédio*',soma('<b>Um comportamento indesejado</b>, no trabalho ou no acesso a ele','<b>O objetivo ou o efeito</b> de perturbar, constranger ou humilhar a pessoa','<b>Pode ser assédio,</b> mesmo que ninguém o admita'),'Não é preciso provar a intenção: a lei fala em objetivo ou efeito.','Código do Trabalho, art. 29.º')),
('n',corpo('Nem tudo *é assédio*',lados(('Pode não ser',['Uma ordem de que não gostou','Uma crítica ao trabalho, feita com respeito','Uma mudança explicada'],'Pode ser só gestão.'),('Pode ser',['Ficar sem tarefas','Ser excluído das reuniões','Ser humilhado à frente dos outros'],'Olhe para o conjunto.'),('?','!')),'Cada caso depende dos factos, da duração e da prova.')),
('w',corpo('Comece *um diário*',doc('O que aconteceu',[('Dia e hora','14 de janeiro, 9h30'),('Facto','!Fiquei fora da reunião'),('Quem viu',''),('Prova','Mensagem ou e-mail')],1),'Escreva no próprio dia, com factos e sem adjetivos. Guarde cópia fora do computador da empresa, só do que lhe diz respeito.'))],
(2,'Escreva hoje o que *amanhã vai esquecer.*'),'perguntas-respostas','duvida-frequente','#Assédio #Trabalho #DireitosDoTrabalhador',
'''«A chefia retirou-me as tarefas e deixou de me falar. É assédio?»
@
Pode ser. O Código do Trabalho (artigo 29.º) fala em comportamento indesejado, com o objetivo ou o efeito de perturbar ou constranger a pessoa, afetar a sua dignidade ou criar um ambiente hostil, humilhante ou desestabilizador.

Uma ordem dura ou uma crítica respeitosa, em regra, não chegam. Ficar sem tarefas, fora das reuniões e sem resposta já pode contar, sobretudo quando se repete.

O que a lei prevê:
1. O assédio é proibido e pode dar direito a indemnização.
2. Pode ser apresentada queixa à ACT (no setor público, à Inspeção-Geral de Finanças).
3. Em regra, quem denuncia e quem testemunha não pode ser castigado por isso, salvo se agir com dolo.

Comece por um diário: data, facto, quem viu e que prova existe.''','O que custa mais: uma crítica à frente de todos ou o silêncio? Responda numa palavra. Para o guia, comente DESPEDIMENTO. 📄')
add('2027-01-15','irmao-vive-na-casa-da-heranca','A',HE,'EMIGRANTE','n',dict(img='2026-12-27-doacao-3.jpg',tit='Um irmão vive *na casa da herança*',sub='E não paga nada aos outros.',modo='S',s=104,h=810,pos='62% 30%'),[
('n',corpo('Uma casa.|*Três herdeiros.*',casa,'Até à partilha, nenhum é dono de um quarto ou de um andar. Cada um tem parte na herança inteira.','',104)),
('c',corpo('Viver lá *não é proibido*',lados(('Em regra, pode',['Usar a casa como casa','Mantê-la cuidada','Receber os irmãos'],'Usa o que também é seu.'),('Não pode',['Impedir os outros de a usar','Arrendá-la sozinho','Agir como único dono'],'Os outros também têm direitos.')),'O uso por um não pode tirar o uso aos restantes. Um acordo entre todos pode mudar esta regra.','Código Civil, arts. 1404.º e 1406.º')),
('o',corpo('E se *mudou a fechadura?*',chave,'Quem impede os outros de usar a casa pode ter de os indemnizar. Por isso conta tanto provar que pediu a chave e que ela foi recusada.')),
('w',corpo('Por esta *ordem*',passos([('Peça por escrito','O acesso à casa ou um valor pelo uso.'),('Guarde a resposta','Ou a prova de que não respondeu.'),('Proponha um acordo','Quem usa, quem paga, até quando.'),('Se não resultar','Há a partilha, no notário ou no tribunal.')]),'Uma conversa à mesa não deixa prova. Uma mensagem deixa.'))],
(1,'Viver na casa *não é ficar com ela.*'),'pov','emocional','#Herança #Irmãos #Partilhas',
'''Um dos irmãos ficou a viver na casa dos pais e não paga nada aos outros. Pode?
@
Em regra, um herdeiro pode usar a casa, desde que não impeça os outros de a usarem também (artigos 1404.º e 1406.º do Código Civil). Viver lá, só por si, não o obriga sempre a pagar.

A situação muda quando há oposição: se os outros pediram para usar a casa e ele recusou, mudou a fechadura ou se comporta como único dono, pode ter de os indemnizar. Os tribunais já o reconheceram entre comproprietários. Tudo depende da prova.

Três cuidados:
1. Peça por escrito o acesso ou um valor pelo uso.
2. Guarde a resposta.
3. Se chegarem a acordo, escrevam quem usa, quem paga as despesas e até quando.

Há regras próprias para o viúvo ou a viúva que vive na casa de família e quando existe testamento ou acordo entre todos.''','Na sua família, quem ficou com a chave da casa dos pais? Basta uma palavra. Para o guia, comente EMIGRANTE. 📄')
add('2027-01-18','carta-do-tribunal-o-que-ver-primeiro','B',TB,'CONSULTA','n',dict(img='2026-12-28-apelido-e.jpg',tit='O que ver primeiro numa *carta do tribunal*',sub='Quatro pontos, antes de responder.',modo='S',s=96,h=790,pos='60% 50%'),[
('c',corpo('Leia *estes quatro*',doc('Carta do tribunal',[(nm(1)+' Quem envia','Tribunal e n.º do processo'),(nm(2)+' O que é','!Citação'),(nm(3)+' Prazo','!Para responder'),(nm(4)+' Chegada','O dia em que a recebeu')],-1).replace('270px 1fr','340px 1fr'),'Guarde o envelope. Escreva nele o dia em que a carta chegou e quem a recebeu.')),
('n',corpo('*Citação* ou notificação?',lados(('Citação',['Há uma ação contra si','É chamado ao processo pela primeira vez'],'É aqui que se defende.'),('Notificação',['Comunica um ato','Ou chama-o para alguma coisa'],'Leia o que lhe pedem.'),('','')),'A palavra costuma vir logo no início da carta.','Código de Processo Civil, art. 219.º')),
('o',corpo('O prazo *não é sempre igual*',barras([('Ação comum: contestar',30,'30 dias','#14223B'),('Execução: opor-se',20,'20 dias','#8C6518'),('Injunção: pagar ou opor-se',15,'15 dias','#B3372F')],30),'São os prazos em regra. Vale o que a sua carta indicar, e pode haver dias a somar.')),
('c',corpo('Os fins de semana *também contam*','<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:14px">'+''.join(f'<b style="text-align:center;font-size:30px">{x}</b>' for x in 'STQQSSD')+''.join(f'<div style="height:calc(130px*var(--g));border-radius:12px;display:flex;align-items:center;justify-content:center;font:700 46px C;{"background:#E2C482" if k%7>4 else "background:#fff"}">{k+1}</div>' for k in range(21))+'</div>','Em regra, os prazos do processo são seguidos. Param nas férias judiciais, salvo nos processos urgentes.','Código de Processo Civil, art. 138.º'))],
(2,'Abra a carta.|*Anote o dia.*'),'passo-a-passo','funcional','#Tribunal #CartaDoTribunal #Prazos',
'''Chegou uma carta do tribunal. O que deve ver primeiro?
@
1. Quem envia: o tribunal e o número do processo.
2. O que é: uma citação dá conhecimento de que há uma ação contra si e chama-o a defender-se; uma notificação comunica outro ato ou chama-o para alguma coisa.
3. O prazo para responder.
4. O dia em que a carta chegou e quem a recebeu.

Os prazos mudam com o processo. Em regra, são 30 dias para contestar uma ação comum, 20 dias para se opor a uma execução e 15 dias numa injunção. Pode haver dias a somar e há processos com prazos próprios, por isso vale o que a sua carta indicar.

Em regra, os prazos contam-se em dias seguidos, com fins de semana, e param nas férias judiciais, salvo nos processos urgentes. Se acabarem num dia em que o tribunal está fechado, passam para o dia útil seguinte.

Não responder raramente ajuda.''','Abre logo as cartas registadas ou deixa para depois? Comente «logo» ou «depois». Para o guia, comente CONSULTA. 📄')
add('2027-01-19','seguradora-nao-da-os-papeis','C',AT,'ACIDENTE','n',dict(img='2026-12-31-extrato-a.jpg',tit='«A seguradora *não me dá os papéis.*»',sub='Tenho direito a eles?',modo='S',s=100,h=800,pos='50% 60%',zoom=1.35,org='50% 75%'),[
('o',corpo('*Sim.*','<p style="font:700 74px/1.18 C;letter-spacing:-1px">Pode pedir cópia de todos os documentos do seu processo.</p><div style="display:flex;gap:22px;margin-top:50px">'+''.join(f'<div class="p" style="flex:1;height:260px;transform:rotate({r}deg);padding:28px"><i style="display:block;height:16px;background:#14223B;width:70%"></i>'+'<i style="display:block;height:12px;background:#dfe3e8;margin-top:22px"></i>'*5+'</div>' for r in(-4,2,-2,4))+'</div>','A qualquer momento, desde que o peça. Não é preciso esperar pela alta.',L98+'art. 36.º',230)),
('c',corpo('O que *pedir*',pasta('O meu processo',['Boletim de exame','Boletim de alta','Radiografias, ressonâncias e relatórios','Registo dos períodos de incapacidade']),'A lei diz «todos os documentos respeitantes ao seu processo». Esta lista é só o começo.')),
('n',corpo('Peça *por escrito*',msg('Seguradora','Peço cópia de todos os documentos do meu processo de acidente de trabalho, incluindo o boletim de alta e os exames, ao abrigo do artigo 36.º da Lei n.º 98/2009.'),'Indique o número do processo e a data do acidente. Guarde a prova do envio.')),
('c',corpo('O boletim *tem prazo*',cal(30,cols=6),'Até 30 dias depois do exame ou da alta, devem entregar-lhe um exemplar do boletim.',L98+'art. 35.º, n.º 5',96))],
(0,'Os papéis|contam a história.|*Peça-os.*'),'perguntas-respostas','duvida-frequente','#AcidenteDeTrabalho #Seguradora #Sinistrado',
'''«A seguradora não me dá os papéis. Tenho direito a eles?»
@
Sim. O artigo 36.º da Lei n.º 98/2009 dá à pessoa acidentada no trabalho o direito a receber, em qualquer momento e a seu pedido, cópia de todos os documentos do seu processo, designadamente o boletim de alta e os exames que estejam na seguradora.

Além disso (artigo 35.º):
1. No fim do tratamento, o médico emite o boletim de alta, com a causa, o grau de incapacidade e as razões.
2. Em regra, um exemplar é-lhe entregue até 30 dias depois.
3. Logo após os atos, a seguradora entrega um documento com os períodos de incapacidade e, se for o caso, a data da alta.

Peça por escrito, com o número do processo e a data do acidente, e guarde a prova do envio. Estes papéis ajudam a perceber se concorda com a alta e com a incapacidade atribuída.''','Deram-lhe cópia dos exames depois do acidente? Comente sim ou não. Para o guia, comente ACIDENTE. 📄')
add('2027-01-20','salario-em-atraso-o-que-juntar','B',TR,'DESPEDIMENTO','n',dict(img='dividas-mulher-blazer-rosto.jpg',tit='Salário em atraso: o que *juntar antes de agir*',sub='Papéis, contas e dois prazos.',modo='S',s=92,pos='50% 48%',h=790),[
('c',corpo('Faça *primeiro a conta*',talao('O que falta receber',[('Outubro','Pago'),('Novembro','!Falta metade'),('Dezembro','!Falta tudo'),('Subsídio de Natal','!Falta tudo')]),'Escreva o valor, o mês e o dia em que devia ter sido pago. É por aqui que tudo começa.')),
('o',corpo('A pasta *do trabalhador*',pasta('Salários',['Contrato e recibos','Extratos do banco, com os depósitos','Mensagens sobre o atraso','Horários e folgas trabalhadas']).replace('#E2C482','#F7F3E9'),'Junte tudo antes de se zangar. Depois pode perder o acesso ao e-mail e às escalas.')),
('n',corpo('*Dois prazos* para conhecer',linha([('15 dias','Pode suspender o contrato, com aviso escrito'),('60 dias','A falta de pagamento passa a ser culposa')],1),'Ao fim de 60 dias, pode haver justa causa para sair com direito a indemnização. São decisões diferentes e cada uma tem regras.','Código do Trabalho, arts. 325.º e 394.º')),
('c',corpo('Não falte *sem avisar*',cal(8,cols=4),'Para suspender o contrato, comunique por escrito ao empregador e à ACT com pelo menos 8 dias de antecedência. Deixar de aparecer é outra coisa, e pode prejudicá-lo.','Código do Trabalho, art. 325.º',104))],
(1,'Primeiro os papéis.|*Depois a decisão.*'),'lista','problema-solucao','#SalárioEmAtraso #Trabalho #DireitosDoTrabalhador',
'''Salário em atraso: o que juntar antes de agir?
@
1. Contrato de trabalho e recibos.
2. Extratos do banco, que mostram o que entrou e o que não entrou.
3. Mensagens e e-mails sobre o atraso.
4. Horários, folgas trabalhadas e trabalho suplementar.
5. Uma folha com o mês, o valor e o dia em que cada pagamento era devido.

Depois, dois prazos do Código do Trabalho:
· Passados 15 dias sobre o vencimento, pode, em regra, suspender o contrato, com comunicação escrita ao empregador e à ACT, com 8 dias de antecedência (artigo 325.º).
· Quando o atraso chega aos 60 dias, a falta de pagamento considera-se culposa e pode haver justa causa para terminar o contrato (artigo 394.º). Há um prazo de 30 dias para o fazer, por escrito e com os factos.

Suspender e terminar são decisões diferentes, com consequências diferentes. Deixar simplesmente de ir trabalhar pode prejudicá-lo.''','O seu recibo chega antes ou depois do dinheiro? Comente «antes» ou «depois». Para o guia, comente DESPEDIMENTO. 📄')
add('2027-01-21','outro-condutor-nao-quer-assinar','A',VI,'VIAÇÃO','n',dict(img='ct-viacao-de-pe.jpg',tit='O outro condutor *não quer assinar*',sub='A declaração amigável não é o único caminho.',modo='B',s=92,pos='50% 20%'),[
('c',corpo('Falta *uma assinatura*','<div class="p" style="margin:0 10px;padding:40px 46px;transform:rotate(-2deg)"><p style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:4px solid #14223B;padding-bottom:14px"><b style="font-size:40px">Declaração amigável</b><span class="ei">Exemplo ilustrativo</span></p><div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:30px;font-size:34px">'+''.join(f'<div><b>Veículo {v}</b>'+'<i style="display:block;height:16px;background:#dfe3e8;margin-top:22px"></i>'*4+f'<div style="height:130px;border-bottom:4px solid #14223B;margin-top:16px;position:relative">{s}</div><span style="font-size:27px;color:#5b6473">Assinatura</span></div>' for v,s in(('A','<svg width="300" height="120" viewBox="0 0 300 120"><path d="M10 90C50 10 70 10 66 80s40-60 60-20 20 30 50-10 30 50 110 10" fill="none" stroke="#14223B" stroke-width="6" stroke-linecap="round"/></svg>'),('B','<svg width="300" height="120" viewBox="0 0 300 120"><ellipse cx="150" cy="66" rx="130" ry="44" fill="none" stroke="#B3372F" stroke-width="6"/></svg>')))+'</div></div>','Ninguém é obrigado a assinar. E não deve assinar o que não corresponde ao que aconteceu.')),
('n',corpo('O que *muda?*',lados(('Duas assinaturas',['Em regra, presume-se que o acidente foi como está escrito'],'A seguradora pode provar o contrário.'),('Uma assinatura',['Pode participar o acidente na mesma','A versão tem de ser demonstrada'],'Precisa de mais prova.'),('2','1')),'A recusa do outro não o impede de comunicar o acidente à sua seguradora.','Decreto-Lei n.º 291/2007, art. 35.º')),
('o',corpo('O que *ocupa* esse espaço',pasta('Em vez da assinatura',['Fotografia da matrícula e dos danos','Contacto de quem viu','Auto da polícia ou da GNR','A sua parte da declaração, preenchida']).replace('#E2C482','#F7F3E9'),'Se não há acordo, chame as autoridades ao local e peça o número da participação.')),
('w',corpo('Depois, *a seguradora*',linha([('1','Recebe a participação'),('2 dias úteis','Faz o primeiro contacto'),('8 dias úteis','Conclui a peritagem, em regra')],1),'Os 8 dias contam-se depois dos 2 primeiros. Se for preciso desmontar o carro, o prazo é maior.','Decreto-Lei n.º 291/2007, art. 36.º'))],
(2,'Sem assinatura,|*conta a prova.*'),'pov','problema-solucao','#AcidenteDeViação #DeclaraçãoAmigável #SeguroAutomóvel',
'''O outro condutor não quer assinar a declaração amigável. E agora?
@
Ninguém é obrigado a assinar. E a recusa não o impede de participar o acidente à sua seguradora (artigo 35.º do Decreto-Lei n.º 291/2007).

A diferença está na prova. Quando a declaração tem as duas assinaturas, presume-se, em regra, que o acidente aconteceu como lá está, salvo se a seguradora provar o contrário. Com uma só, a sua versão tem de ser demonstrada.

No local:
1. Chame a polícia ou a GNR.
2. Fotografe a matrícula, os danos e a posição dos carros.
3. Peça o contacto das testemunhas.
4. Preencha e assine a sua parte.

Depois da participação, a seguradora tem, em regra, 2 dias úteis para o primeiro contacto e mais 8 dias úteis para concluir a peritagem, ou 12 se for preciso desmontar o veículo.

Nunca assine uma versão com que não concorda só para resolver depressa.''','Já lhe aconteceu o outro condutor não querer assinar? Comente sim ou não. Para o guia, comente VIAÇÃO. 📄')
add('2027-01-22','contas-bancarias-de-quem-morreu','B',HE,'EMIGRANTE','n',dict(img='2026-12-27-doacao-1.jpg',tit='Como saber que *contas bancárias* deixou quem morreu',sub='Há um registo central, e a família pode pedi-lo.',modo='S',s=86,h=780,pos='70% 40%'),[
('o',corpo('Não precisa de ir *banco a banco*',bancos,'O Banco de Portugal tem uma base de dados das contas abertas em Portugal. Os herdeiros podem pedir a informação de quem morreu.')),
('c',corpo('O que o mapa *mostra*',doc('Mapa de contas',[('Banco','Nome da instituição'),('Conta','Número e tipo'),('Titulares','E quem a podia movimentar'),('Datas','Abertura e encerramento'),('Saldo','!Não consta')],1),'Diz onde há conta. O valor pede-se depois a cada banco.')),
('n',corpo('O que *juntar ao pedido*',pasta('Pedido ao Banco de Portugal',['Identificação de quem pede','Identificação de quem morreu','Prova de que é herdeiro']),'Em regra, a prova é a habilitação de herdeiros. Confirme no Banco de Portugal que documentos aceita no seu caso.')),
('w',corpo('Do mapa *à partilha*',passos([('Mapa de contas','Saber em que bancos procurar.'),('Pedido a cada banco','Saldo no dia da morte e movimentos.'),('Relação de bens','Declarar às Finanças o que existia.'),('Partilha','Dividir entre os herdeiros.')]),'Peça por escrito e guarde as respostas. Evitam dúvidas entre a família.'))],
(0,'Antes de dividir,|é preciso *saber o que há.*'),'passo-a-passo','funcional','#Herança #BancoDePortugal #Herdeiros',
'''Morreu um familiar e ninguém sabe em que bancos tinha conta. Como se descobre?
@
O Banco de Portugal tem uma Base de Dados de Contas, com as contas abertas em instituições que operam em Portugal. Um herdeiro pode pedir o mapa das contas de quem morreu.

O mapa indica o banco, o tipo de conta, os titulares, as pessoas autorizadas a movimentá-la e as datas de abertura e de encerramento. Não indica o saldo.

O que costuma ser pedido:
1. Identificação de quem pede.
2. Identificação de quem morreu.
3. Prova de que é herdeiro, em regra a habilitação de herdeiros.

Com o mapa na mão, pede-se a cada banco o saldo à data da morte e, se fizer falta, os movimentos. Esses valores entram na relação de bens e na partilha.

Contas noutros países não aparecem neste mapa.''','Na sua família, alguém sabe onde estão as contas todas? Comente sim ou não. Para o guia, comente EMIGRANTE. 📄')
add('2027-01-25','carro-na-oficina-quem-paga-transporte','C',VI,'VIAÇÃO','n',dict(img='2026-12-30-demissao-b.jpg',tit='«O meu carro está *na oficina.*»',sub='Quem paga o transporte?',modo='S',s=108,pos='50% 42%',h=830),[
('c',corpo('Guarde *cada talão*',talao('Semana sem carro',[('Táxi','18 €'),('Comboio','12 €'),('Autocarro','6 €'),('Carro alugado','90 €')],('A reclamar','126 €'),-2),'Estas despesas podem entrar na indemnização. Sem comprovativo, é difícil demonstrá-las.')),
('n',corpo('O carro de *substituição*',soma('O acidente deixou o carro <b>parado</b>','A seguradora responsável <b>assume a responsabilidade exclusiva</b>','Tem direito a um <b>carro semelhante</b>'),'O direito começa na data em que a seguradora assume a responsabilidade exclusiva.','Decreto-Lei n.º 291/2007, art. 42.º')),
('o',corpo('Até *quando?*',lados(('Há reparação',['Durante o tempo da reparação','Em oficina escolhida por si, o tempo indicado na peritagem'],'Acaba com a reparação.'),('Perda total',['O carro não vai ser reparado'],'Acaba quando o pagamento fica à sua disposição.'),('','')),'E os dias antes de a seguradora assumir a responsabilidade? O transporte pode ser pedido à parte.','Decreto-Lei n.º 291/2007, art. 42.º')),
('w',corpo('Peça *por escrito*','<div style="background:#14223B;border-radius:44px">'+msg('Seguradora','O meu carro está imobilizado desde o acidente. Peço um veículo de substituição e junto os comprovativos das despesas de transporte.')+'</div>','Indique o número do processo, a oficina e os dias em que precisa do carro.'))],
(1,'Carro parado.|*Talões guardados.*'),'perguntas-respostas','duvida-frequente','#AcidenteDeViação #CarroDeSubstituição #SeguroAutomóvel',
'''«O meu carro está na oficina depois do acidente. Quem paga o transporte?»
@
Se a culpa foi do outro condutor, em regra a seguradora dele.

O artigo 42.º do Decreto-Lei n.º 291/2007 dá direito a um veículo de substituição de características semelhantes, a partir da data em que a seguradora assume a responsabilidade exclusiva pelo acidente.

Até quando:
1. Se o carro é reparado, pelo tempo da reparação. Se a oficina foi escolhida por si, conta o tempo necessário indicado na peritagem.
2. Se é perda total, até a seguradora pôr o pagamento à sua disposição.

E nos dias em que ficou sem carro de substituição? As despesas de transporte a mais podem ser indemnizadas, nos termos gerais. Por isso, guarde os talões de táxi, comboio, autocarro ou aluguer.

Se a culpa foi sua ou é repartida, a resposta pode ser outra, e conta também o que diz a sua apólice.''','Sem carro uma semana, como ia trabalhar? Responda numa palavra. Para o guia, comente VIAÇÃO. 📄')
add('2027-01-26','injuncao-divida-que-nao-reconhece','A',TB,'CONSULTA','n',dict(img='2027-01-01-recibo-c.jpg',tit='Uma dívida que *não reconhece?*',sub='E uma injunção na caixa do correio.',modo='S',s=108,pos='50% 58%',h=830),[
('n',corpo('Parece uma cobrança.|*É mais do que isso.*',env,'A injunção é um pedido feito a um serviço do tribunal. Ficar calado pode dar razão a quem cobra.')),
('c',corpo('*15 dias* para responder',cal(15,cols=5),'Em regra, conta-se desde a notificação. Nesse prazo, pode pagar ou opor-se.','Regime anexo ao DL n.º 269/98, art. 12.º',100)),
('o',corpo('Dois *caminhos*',lados(('Opõe-se',['Explica por escrito porque não deve','O caso segue para um juiz'],'Há discussão.'),('Não responde',['O pedido pode ganhar força de título executivo','Pode abrir caminho à penhora'],'Fica muito mais difícil discutir.')),'Quem foi notificado pessoalmente e avisado, e não se opôs, perde em regra a maior parte das defesas.','Regime anexo ao DL n.º 269/98, arts. 14.º e 14.º-A')),
('w',corpo('Antes de responder, *procure*',pasta('A dívida',['Quem pede e que contrato invoca','Recibos do que já pagou','As datas: a dívida pode ser antiga','Se o nome e o NIF são mesmo os seus']),'Não pague só para acabar com o assunto, nem deite a carta fora.'))],
(2,'Não reconhece a dívida?|*Diga-o a tempo.*'),'tipos-de','prazo','#Injunção #Dívidas #Tribunal',
'''Chegou uma injunção de uma dívida que não reconhece. Pode ignorar?
@
Não é boa ideia. A injunção não é uma simples carta de cobrança: é um pedido apresentado num serviço do tribunal.

Em regra, tem 15 dias a contar da notificação para pagar ou para se opor. Se se opuser, o caso segue para um juiz. Se não responder, o pedido pode passar a valer como título executivo, que abre caminho à penhora.

Desde a Lei n.º 117/2019, quem foi notificado pessoalmente, avisado das consequências e não se opôs perde, em regra, os meios de defesa que podia ter usado, com algumas exceções (artigo 14.º-A).

Antes de responder, veja:
1. Quem pede e que contrato invoca.
2. Se já pagou, no todo ou em parte.
3. As datas, porque a dívida pode ter prescrito. Em regra, a prescrição tem de ser invocada por quem a quer usar.
4. Se o nome e o NIF são os seus.

Guarde o envelope, com a data em que o recebeu.''','Já lhe pediram dinheiro por uma dívida que não era sua? Comente sim ou não. Para o guia, comente CONSULTA. 📄')
add('2027-01-27','como-sei-se-deixou-testamento','C',HE,'EMIGRANTE','n',dict(img='2026-12-31-janela-a.jpg',tit='«O meu pai *deixou testamento?*»',sub='Como se sabe, sem ter de perguntar à família.',modo='B',s=100,pos='50% 30%'),[
('o',corpo('Em vida, segredo.|*Depois, um pedido.*',lados(('Em vida',['Só o próprio pode saber ou autorizar','Os filhos não têm acesso'],'É confidencial.'),('Depois da morte',['Qualquer pessoa pode perguntar','Não precisa de ser herdeiro'],'Pede-se uma certidão.'),('','')),'O pedido faz-se ao Instituto dos Registos e do Notariado, pela internet ou na Conservatória dos Registos Centrais.')),
('c',corpo('O que diz *a certidão*',doc('Certidão',[('Testamento','!Existe'),('Data','Dia em que foi feito'),('Onde','Cartório'),('Conteúdo','!Não consta')],-1),'Diz se há testamento e onde está. Não diz a quem ficou cada coisa.')),
('n',corpo('Tenha *à mão*',pasta('Dados de quem morreu',['Nome completo e data de nascimento','Nome dos pais e naturalidade','Data e local da morte','Número do registo de óbito, se o tiver']),'Se morreu no estrangeiro, é pedida a certidão de óbito e, se for preciso, a tradução. O pedido tem um custo.')),
('w',corpo('Três *passos*',linha([('1','Certidão: existe ou não'),('2','Cartório: onde foi feito'),('3','Cópia: o que lá está')],0),'Só com a cópia se sabe o que foi deixado. E o testamento não afasta, em regra, a parte que a lei reserva aos filhos e ao cônjuge.'))],
(0,'Não adivinhe.|*Peça a certidão.*'),'perguntas-respostas','duvida-frequente','#Testamento #Herança #Família',
'''«Como sei se o meu pai deixou testamento?»
@
Depois da morte, qualquer pessoa pode pedir uma certidão que diz se existe ou não testamento. Não precisa de ser herdeiro nem de ter a autorização da família. Em vida do próprio, essa informação é confidencial.

Como se faz:
1. Pede-se ao Instituto dos Registos e do Notariado, pela internet ou na Conservatória dos Registos Centrais, em Lisboa.
2. Indicam-se os dados de quem morreu: nome, data de nascimento, pais, naturalidade, data e local da morte.
3. Paga-se o valor indicado no pedido.

A certidão diz se há testamento, a data e o cartório. Não revela o conteúdo. Para o conhecer, pede-se cópia onde ele foi feito.

Se morreu no estrangeiro, prepare a certidão de óbito e, se for necessário, a tradução. Um testamento feito noutro país pode não aparecer nesta pesquisa.

Mesmo com testamento, a lei reserva, em regra, uma parte da herança aos filhos, ao cônjuge e, na falta de filhos, aos pais.''','Na sua família fala-se de testamentos ou é assunto proibido? Comente «fala-se» ou «proibido». Para o guia, comente EMIGRANTE. 📄')
add('2027-01-28','ja-tinha-dores-antes-do-acidente','B',AT,'ACIDENTE','n',dict(img='ct-viacao-pescoco-branco.jpg',tit='Já tinha dores *antes do acidente?*',sub='O que dizer ao médico.',modo='T',s=104,pos='50% 40%'),[
('c',corpo('Conte *as duas partes*',corpo_fig,'O que já doía e o que mudou depois do acidente. As duas coisas interessam.')),
('n',corpo('Esconder *pode custar caro*',lados(('Contou',['O médico compara o antes e o depois','A dor antiga, só por si, não lhe tira a reparação'],'Protege o seu direito.'),('Escondeu',['Descobre-se num exame antigo','A seguradora põe tudo em dúvida'],'Pode perder a reparação integral.')),'Ter uma fragilidade anterior não exclui o direito, salvo se a tiver ocultado.',L98+'art. 11.º, n.º 1')),
('o',corpo('O acidente *piorou-a?*',barras([('Dor antes do acidente',1,'','#8C6518'),('Dor depois do acidente',3,'','#B3372F')],3),'Em regra, a incapacidade avalia-se como se tudo resultasse do acidente. Há desconto se já recebia pensão ou capital, ou se já tinha incapacidade permanente.',L98+'art. 11.º, n.os 2 e 3')),
('w',corpo('Leve isto *escrito*',doc('Para a consulta',[('Antes','Onde doía e desde quando'),('No acidente','Como caiu, onde bateu'),('Depois','!O que deixou de fazer'),('Exames','Os antigos e os novos')],1),'Peça ao médico que registe o que lhe disse. O que não fica escrito é fácil de esquecer.'))],
(1,'Diga a verdade toda.|*Também o protege.*'),'antes-depois','funcional','#AcidenteDeTrabalho #Saúde #Sinistrado',
'''Já tinha dores nas costas antes do acidente de trabalho. Deve dizê-lo ao médico?
@
Sim. Esconder é que pode prejudicar.

O artigo 11.º da Lei n.º 98/2009 diz que uma fragilidade anterior não exclui o direito à reparação integral, salvo quando tiver sido ocultada.

E se o acidente agravou uma lesão ou doença que já existia?
1. Em regra, a incapacidade avalia-se como se tudo resultasse do acidente.
2. Não é assim se, por essa lesão anterior, já recebe pensão ou recebeu um capital.
3. Se já tinha uma incapacidade permanente, a reparação corresponde à diferença.

Na consulta, diga:
· o que lhe doía antes e desde quando;
· como foi o acidente e onde bateu;
· o que deixou de conseguir fazer depois;
· que exames tem, antigos e novos.

Peça que fique registado e, mais tarde, peça cópia.''','Costuma levar uma lista escrita quando vai ao médico? Comente sim ou não. Para o guia, comente ACIDENTE. 📄')
add('2027-01-29','testemunha-posso-faltar-ao-trabalho','C',TB,'CONSULTA','n',dict(img='ct-sp-estante.jpg',tit='«Fui chamada *como testemunha.*»',sub='Posso faltar ao trabalho?',modo='B',s=98,pos='50% 0%'),[
('c',corpo('É uma *falta justificada*',doc('Registo de faltas',[('Motivo','!Ida ao tribunal'),('Comprovativo','Notificação e declaração'),('Situação','!Justificada')],-2),'Ir ao tribunal quando se é chamado é cumprir uma obrigação legal. Em regra, não perde o salário nem outros direitos.','Código do Trabalho, arts. 249.º e 255.º')),
('o',corpo('Avise *5 dias antes*',cal(5,cols=5),'Se a data já é conhecida, comunique ao empregador com pelo menos 5 dias de antecedência. Se não for possível, logo que possa. Sem aviso, a falta pode ser injustificada.','Código do Trabalho, art. 253.º',104)),
('n',corpo('E se *não for* ao tribunal?',lados(('Não pode ir',['Avise antes da data','Explique o motivo','Junte a prova'],'Pode ser justificado.'),('Não aparece',['Falta sem explicação'],'Pode ter multa e ser levada ao tribunal.')),'Em regra, a testemunha tem o dever de comparecer e de dizer a verdade.','Código de Processo Civil, arts. 417.º e 508.º')),
('w',corpo('As despesas *podem ser pagas*',talao('Ida ao tribunal',[('Comboio','12 €'),('Autocarro','4 €'),('Estacionamento','6 €')],('A pedir','22 €')),'Num processo civil, pode pedir as despesas de deslocação e uma compensação. Peça até ao fim da audiência.','Código de Processo Civil, art. 525.º'))],
(2,'Foi chamada?|*Avise, vá e guarde a prova.*'),'perguntas-respostas','duvida-frequente','#Testemunha #Tribunal #Trabalho',
'''«Fui chamada como testemunha. Posso faltar ao trabalho?»
@
Pode. Quem falta para cumprir uma obrigação legal tem, em regra, a falta justificada (artigo 249.º do Código do Trabalho) e não perde o salário nem outros direitos (artigo 255.º).

O que deve fazer:
1. Avise o empregador com 5 dias de antecedência, se a data já é conhecida. Se não for possível, logo que possa (artigo 253.º).
2. Mostre a notificação.
3. No tribunal, peça uma declaração de presença, com as horas.

Se não puder mesmo ir, avise o tribunal antes e junte a prova. Faltar sem justificação pode dar multa, e o juiz pode mandar que a testemunha seja levada ao tribunal.

Num processo civil, a testemunha pode pedir as despesas de deslocação e uma compensação até ao fim da audiência (artigo 525.º do Código de Processo Civil). Num processo crime, há regras próprias.''','Já foi testemunha num tribunal? Comente sim ou não. Para o guia, comente CONSULTA. 📄')
add('2027-02-01','recebeu-uma-nota-de-culpa','A',TR,'DESPEDIMENTO','n',dict(img='creditos-mulher-papel.jpg',tit='Recebeu uma *nota de culpa?*',sub='Ainda não é um despedimento.',modo='S',s=108,h=800,pos='45% 50%'),[
('c',corpo('É uma *acusação por escrito*',doc('Nota de culpa',[('Factos','!O que dizem que fez'),('Quando','Datas e local'),('Intenção','!Despedir'),('Recebida em','Anote o dia')],-2),'A empresa diz o que lhe aponta e que pretende despedir. Ainda falta ouvir a sua versão.','Código do Trabalho, art. 353.º')),
('o',corpo('*10 dias úteis* para responder',cal(10,uteis=True),'Os fins de semana e os feriados não contam. Comece no próprio dia: é pouco tempo para reunir prova.','Código do Trabalho, art. 355.º',92)),
('n',corpo('Nesses dias *pode*',passos([('Consultar o processo','Veja em que se baseiam.'),('Responder por escrito','Facto a facto, com calma.'),('Juntar documentos','Mensagens, horários, e-mails.'),('Indicar testemunhas','E pedir outras diligências.')]),'Não é obrigado a responder. Mas é a altura de ficar escrita a sua versão.','Código do Trabalho, art. 355.º')),
('w',corpo('Depois, *a decisão*',linha([('1','Nota de culpa'),('2','A sua resposta'),('3','Provas'),('4','Decisão escrita')],3),'Em regra, a empresa tem 30 dias, depois de concluídas as diligências, para decidir por escrito e explicar porquê. Até lá, o contrato mantém-se, mesmo que o mandem esperar em casa com salário.','Código do Trabalho, arts. 354.º e 357.º'))],
(0,'Não assine|à pressa.|*Conte os dias.*'),'passo-a-passo','prazo','#NotaDeCulpa #Despedimento #Trabalho',
'''Recebeu uma nota de culpa? Ainda não é um despedimento.
@
A nota de culpa é o documento em que a empresa descreve os factos que lhe aponta e, com a comunicação que a acompanha, diz que pretende despedir. A partir daí corre um prazo curto.

Tem 10 dias úteis para consultar o processo e responder por escrito, juntar documentos e pedir diligências, como ouvir testemunhas (artigo 355.º do Código do Trabalho).

Durante o processo:
1. A empresa pode mandá-lo ficar em casa, mas mantém o pagamento do salário (artigo 354.º).
2. Assinar que recebeu o documento não é o mesmo que concordar. Leia o que assina.
3. A decisão tem de ser escrita e fundamentada. Em regra, a empresa tem 30 dias para a tomar depois de concluídas as diligências ou de recebidos os pareceres (artigo 357.º).

Há regras próprias para grávidas, pais em licença, representantes sindicais e microempresas.

Anote o dia em que a recebeu, guarde o envelope e escreva já o que se lembra, com datas.''','Sabia que se pode consultar o processo antes de responder? Comente sim ou não. Para o guia, comente DESPEDIMENTO. 📄')
