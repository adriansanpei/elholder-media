import json,sys
D=json.load(open('src/ndx.json'))
def build(key,big,sub,cap,lab_pk,lab_lo,lab_end,out,end_at=None):
    s=D[key]
    if end_at: s=[x for x in s if x[0]<=end_at]
    v=[x[1] for x in s]; n=len(v)
    W,H=1072,400; lo_v,hi_v=min(v)*0.97,max(v)*1.02
    xy=[(i*W/(n-1),H-(y-lo_v)/(hi_v-lo_v)*H) for i,y in enumerate(v)]
    ilo=v.index(min(v)); ipk=v.index(max(v[:ilo]))
    P=lambda a,b:'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in xy[a:b+1])
    area='M0,%d L'%H+' L'.join(f'{x:.1f},{y:.1f}' for x,y in xy)+f' L{W},{H} Z'
    (xp,yp),(xl,yl),(xe,ye)=xy[ipk],xy[ilo],xy[-1]
    st='fill="none" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" filter="url(#gl)"'
    html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'IT';font-weight:700;src:url('../../../fonts/inter-tight-latin-700-normal.woff2')}}
@font-face{{font-family:'IT';font-weight:900;src:url('../../../fonts/inter-tight-latin-900-normal.woff2')}}
html,body{{margin:0}}*{{box-sizing:border-box}}
body{{width:1200px;height:800px;position:relative;overflow:hidden;font-family:'IT';color:#fff;background:radial-gradient(ellipse at 20% 0%,#163a5c 0%,#0b1d31 55%,#071423 100%)}}
.big{{position:absolute;left:64px;top:46px;font-weight:900;font-size:150px;line-height:1;letter-spacing:-.05em;color:#5EE0A8;text-shadow:0 0 50px rgba(94,224,168,.5)}}
.sub{{position:absolute;left:470px;top:72px;width:690px;font-weight:900;font-size:44px;line-height:1.08;letter-spacing:-.02em}}
.sub b{{color:#4FC3FF;text-shadow:0 0 24px rgba(79,195,255,.5)}}
.sub small{{display:block;margin-top:10px;font-weight:700;font-size:24px;color:#9FB3C6;letter-spacing:0}}
svg{{position:absolute;left:64px;top:280px;overflow:visible}}
.lab{{position:absolute;background:#0b1d31;border-radius:10px;padding:8px 14px;font-weight:900;font-size:24px;white-space:nowrap}}
.pie{{position:absolute;left:64px;bottom:34px}}.pie img{{width:170px}}
</style></head><body>
<div class="big">{big}</div>
<div class="sub">{sub}<small>{cap}</small></div>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4FC3FF" stop-opacity=".2"/><stop offset="1" stop-color="#4FC3FF" stop-opacity="0"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<path d="{area}" fill="url(#g)"/>
<path d="{P(0,ipk)}" stroke="#4FC3FF" {st}/>
<path d="{P(ipk,ilo)}" stroke="#FF4D6D" {st}/>
<path d="{P(ilo,n-1)}" stroke="#5EE0A8" {st}/>
<circle cx="{xl:.1f}" cy="{yl:.1f}" r="11" fill="#fff" stroke="#FF4D6D" stroke-width="5"/>
<circle cx="{xe:.1f}" cy="{ye:.1f}" r="11" fill="#fff" stroke="#5EE0A8" stroke-width="5"/>
</svg>
<div class="lab" style="left:{64+xp-60:.0f}px;top:{280+yp-70:.0f}px;color:#DCE6EF">{lab_pk}</div>
<div class="lab" style="left:{64+xl+(26 if xl<300 else -90):.0f}px;top:{280+yl+(-22 if xl<300 else 26):.0f}px;color:#FF4D6D">{lab_lo}</div>
<div class="lab" style="left:{64+xe-250:.0f}px;top:{280+ye-74:.0f}px;color:#5EE0A8">{lab_end}</div>
<div class="pie"><img src="../../../brand/logo-horizontal-transparente.png"></div>
</body></html>'''
    open(f'src/{out}.html','w').write(html)
build('i26','+34%','del fondo de la guerra a junio:<br>el <b>pánico</b> pasó','Nasdaq 100, enero – junio 2026','Antes de la guerra','Fondo: −12%','Junio: máximo histórico','grafica-iran',end_at='2026-06-02')
build('c20','+84%','del fondo del COVID a fin de año, con el <b>dinero impreso</b>','Nasdaq 100, 2020','Llega el COVID','Fondo: −28%','Cierre 2020','grafica-covid')
