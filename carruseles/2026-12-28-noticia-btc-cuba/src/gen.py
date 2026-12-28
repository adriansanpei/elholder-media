import json,re
r=sorted(json.load(open('src/btc-1m.json')))
i=[k for k,x in enumerate(r) if x[0]==1798442340][0]
r=r[i-29:i+1]
W,H=560,470;hi=48480;lo=47660
y=lambda v:(hi-v)/(hi-lo)*H
s=f'<svg width="700" height="{H+20}" style="position:absolute;left:50px;top:170px;overflow:visible">'
for k,(t,l,h,o,c,v) in enumerate(r):
    x=10+k*17.6;col='#5EE0A8' if c>=o else '#FF4D6D'
    s+=f'<line x1="{x}" x2="{x}" y1="{y(h):.1f}" y2="{y(l):.1f}" stroke="{col}" stroke-width="2.5"/><rect x="{x-6}" y="{y(max(o,c)):.1f}" width="12" height="{max(3,abs(y(o)-y(c))):.1f}" rx="2" fill="{col}"/>'
yy=y(48000)
s+=f'<line x1="0" x2="{W-40}" y1="{yy}" y2="{yy}" stroke="#fff" stroke-width="2" stroke-dasharray="7 8" opacity=".75"/><rect x="0" y="{yy-46}" width="130" height="38" rx="8" fill="#0a1a2c"/><text x="6" y="{yy-17}" fill="#fff" font-family="IT" font-weight="900" font-size="32">$48,000</text></svg>'
h=open('../2026-12-14-noticia-lula-burbuja-ia/src/slide.html').read()
a=h.index('<div id="foto">');b=h.index('<div id="bar">')
h=h[:a]+f'''<div id="foto"><img class="p" src="trump.jpg"><div class="sh"></div>
 <div id="chip" style="padding:10px 24px">Bitcoin, minuto a minuto</div>
 {s}<div class="fade"></div></div>
'''+h[b:]
h=h.replace('IA · MERCADOS','BITCOIN · CUBA')
a=h.index('<h1>');b=h.index('</div>',a)
h=h[:a]+'''<h1>Bitcoin cae de $48,000 <span class="a">tras el ataque de EE.UU. a Cuba</span></h1>
 <p>Trump anunció un “ataque de precisión” en el puerto de La Habana. <b>Bitcoin perdió unos $750 en 15 minutos.</b></p>
'''+h[b:]
h=h.replace('right:-20px;top:0;width:560px;height:760px;object-fit:cover;object-position:50% 15%','right:-60px;top:0;width:560px;height:740px;object-fit:cover;object-position:50% 0')
h=h.replace('object-position:50% 0}','object-position:50% 0;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 30%)}').replace('<div class="sh"></div>','')
open('src/slide.html','w').write(h)
