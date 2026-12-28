DIA = '2026-12-29'; HORA = '1600'; LINGUA = 'en'; AREA = 'Renting out a home'
_m = ''.join(f'<div style="height:104px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:35px;background:#fff">Month {k}</div>' for k in range(1, 13))
import math as _ma
_tk = ''.join('<line x1="{:.1f}" y1="{:.1f}" x2="{:.1f}" y2="{:.1f}" stroke="#14223B" stroke-width="9"/>'.format(
    540 + 400 * _ma.sin(_ma.radians(a)), 450 - 400 * _ma.cos(_ma.radians(a)), 540 + 350 * _ma.sin(_ma.radians(a)), 450 - 350 * _ma.cos(_ma.radians(a))) for a in [k * 12 for k in range(30)])
SLIDES = [
    capa('creditos-mulher-doc.jpg', 'height:860px;left:-60px;bottom:-10px', 'Can you <span class="g">raise the rent?</span>',
         'For landlords in Portugal: the four rules.', 'With guide: comment SENHORIO', tam=128,
         grad='linear-gradient(#14223B 0,#14223B 32%,#14223B66 42%,#14223B00 54%,#14223B00 76%,#14223Bf2)'),
    ('c', f'''<div class="a" style="left:80px;right:70px;top:140px"><h1 style="font-size:96px">Not in the <span class="g">first year.</span></h1>
<p style="margin-top:20px;font-size:39px">Unless the lease sets its own written rule, the first increase can only be asked for one year after the lease starts.</p></div>
<div class="a" style="left:80px;right:80px;top:560px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">{_m}</div>
<div class="a" style="left:80px;right:80px;top:930px;height:104px;border-radius:12px;background:#B3372F;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:40px">After 12 months: first increase</div>
<div class="a" style="left:80px;right:80px;top:1066px"><p>After that, once a year.</p><p style="margin-top:16px"><span class="lei">Civil Code, art. 1077</span></p></div>'''),
    ('n', '''<div class="a" style="left:80px;right:80px;top:140px"><h1 style="font-size:98px">You do not <span class="g">choose the figure.</span></h1></div>
<div class="a" style="left:130px;width:820px;top:408px;background:#fff;color:#14223B;padding:38px 54px 28px;transform:rotate(-2deg);box-shadow:0 26px 70px #0007;font-size:42px">
<p style="display:flex;justify-content:space-between;align-items:baseline;font-size:27px;color:#5b6473;margin-bottom:12px"><b style="font-size:34px;color:#14223B">Rent update</b>Illustrative example</p>
<div style="display:flex;justify-content:space-between;border-bottom:2px dashed #b9bec7;padding:18px 0"><span>Rent today</span><b>€1,000.00</b></div>
<div style="display:flex;justify-content:space-between;border-bottom:2px dashed #b9bec7;padding:18px 0"><span>2027 coefficient</span><b>× 1.0256</b></div>
<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:26px"><span style="font-weight:800">New rent</span><span style="font:700 88px/1 C">€1,025.60</span></div></div>
<div class="a" style="left:80px;right:80px;bottom:134px;font-size:39px">Each year the official coefficient is published in Diário da República, the official gazette. It applies unless you agreed another rule in writing.<br><b class="g" style="font-size:27px">Civil Code, art. 1077 · Notice No. 24199/2026/2</b></div>'''),
    ('c', f'''<div class="a" style="left:80px;right:60px;top:140px"><h1 style="font-size:100px">A text message <span class="g">is not enough.</span></h1></div>
<div class="a" style="left:110px;width:860px;top:400px;height:440px;background:#fff;transform:rotate(2deg);box-shadow:0 24px 70px #14223b44;padding:36px 56px;font-size:36px">
<div style="border-bottom:4px solid #14223B;padding-bottom:12px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:40px">Letter to the tenant</b><span style="font-size:27px;color:#5b6473">Illustrative example</span></div>
<div style="display:grid;grid-template-columns:1fr 58px;row-gap:26px;margin-top:30px;align-items:center"><b>Coefficient applied and new rent</b>{num(1)}<b>Signature of the landlord</b>{num(2)}<b>Registered post, with acknowledgement of receipt</b>{num(3)}</div></div>
<div class="a" style="left:80px;right:80px;top:890px;display:grid;grid-template-columns:58px 1fr;gap:20px 26px;font-size:36px;line-height:1.28;align-items:start">{num(1)}<p>Without these figures, the notice is incomplete.</p>{num(2)}<p>It must be in writing and signed.</p>{num(3)}<p>Or by hand, with the tenant signing a copy to confirm receipt.</p></div>
<div class="a" style="left:80px;top:1190px"><b class="g" style="font-size:27px">Civil Code, art. 1077 · Law No. 6/2006 (NRAU), art. 9</b></div>'''),
    ('o', f'''<svg class="a" width="1080" height="900" style="top:100px;left:0" viewBox="0 0 1080 900">{_tk}</svg>
<div class="a" style="left:0;right:0;top:345px;text-align:center"><h1 style="font-size:330px;line-height:.95;letter-spacing:-14px">30</h1><p style="font-weight:800;font-size:60px;line-height:1.1">days</p></div>
<div class="a" style="left:80px;right:80px;top:1000px;text-align:center;font-size:40px;line-height:1.3">The minimum notice before the new rent applies. <b>Keep the receipt.</b><br><b style="font-size:27px">Civil Code, art. 1077</b></div>'''),
    fecho('en', 'miguel-oficial-secretaria.jpg', 'height:1350px;left:0;top:270px', 'One year. One letter.<br><span class="g">30 days.</span>', 'SENHORIO', fundo='#14223B', tam=84, larg=920, topo=140, grad='linear-gradient(#14223B 27%,#14223B00 40%,#14223B00 66%,#0b0f18 93%)'),
]
