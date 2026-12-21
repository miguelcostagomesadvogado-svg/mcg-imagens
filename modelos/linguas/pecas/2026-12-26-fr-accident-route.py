DIA = '2026-12-26'; HORA = '1600'; LINGUA = 'fr'; AREA = 'ACCIDENT · PORTUGAL'
SLIDES = [
    photo('2026-12-26-fr-route-b.jpg', '40% 35%') + """<div class="bottom"><div class="sticker" style="margin-bottom:44px">ACCIDENTS EN HAUSSE AU PORTUGAL</div><div class="lab">ACCIDENT DE LA ROUTE</div>
<h1 style="font-size:58px">Accident au Portugal. <em>Vous êtes rentrée en France.</em></h1><div class="swipe">GLISSEZ ▶▶</div></div>""",
    deco_mapa() + """<div class="wrap"><div class="lab">1 · CE QUE VOUS PENSEZ</div><div class="bubble">«&nbsp;Je dois tout régler là-bas, en portugais, avec un assureur que je ne connais pas.&nbsp;»</div>
<div class="x"><i>✖</i>Pas forcément.</div></div>""",
    deco_mapa() + """<div class="wrap"><div class="lab">2 · LA RÈGLE</div><h1>L'assureur portugais <em>a un représentant en France.</em></h1>
<p>Chaque assureur automobile doit désigner un représentant dans les autres pays de l'Union. <b>Il traite votre demande en français, depuis la France.</b></p><div class="law">Directive 2009/103/CE · art. 21</div></div>""",
    deco_mapa(.6) + """<div class="wrap"><div class="lab">3 · LE DÉLAI</div><h1>Trois mois <em>pour vous répondre.</em></h1>
<p>Dans les trois mois suivant votre demande, l'assureur doit faire une offre motivée ou expliquer son refus. <b>Sans offre dans ce délai, des intérêts sont dus.</b></p><div class="law">Directive 2009/103/CE · art. 22</div></div>""",
    deco_mapa(.6) + """<div class="wrap"><div class="lab">4 · À GARDER</div><h1>Vos preuves <em>valent de l'or.</em></h1>
<div class="warn">Constat amiable, photos, rapport de la GNR ou de la PSP (la police portugaise), certificats médicaux et factures. <b>Gardez tout, dès le premier jour.</b></div></div>""",
    photo('miguel-oficial-emigrantes.jpg', 'center 20%') + """<div class="bottom"><div class="lab">VOS DROITS NE RESTENT PAS AU PORTUGAL</div>
<h1 style="font-size:48px">Rentrée en France. <em>Vos droits aussi.</em></h1>""" + COM['fr'].format('vous le saviez&nbsp;? Oui ou non.') + CONTACT_L['fr'] + """<div class="mini">Enregistrez et partagez. Contenu informatif.</div></div>""",
]
