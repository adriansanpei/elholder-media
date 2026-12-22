from playwright.sync_api import sync_playwright
D="""19 nov,111.5,115.1,92.72,97.17
20 nov,89.86,92.56,83.05,88.91
23 nov,93.65,94.24,84.61,87.64
24 nov,83.4,83.49,75.61,81.91
25 nov,77.93,85.92,73.85,82.79
27 nov,84.99,93.39,84.51,91.88
30 nov,96.62,109,95.66,106.45
1 dic,104.89,113.16,101.4,110.76
2 dic,106.9,114.77,106.31,111.78
3 dic,116.84,123.2,115.5,121.04
4 dic,120.52,128.27,111.52,126
7 dic,118.8,120.15,113.73,115.68
8 dic,114.6,120.24,110.48,116.8
9 dic,115.86,121.55,114.36,118.47
10 dic,120.18,124.29,115.05,116.2
11 dic,117.55,124,114.55,121.64
14 dic,117.55,131.18,117.25,123.21
15 dic,125.81,131.84,123.31,129.22
16 dic,132.76,134.57,125.36,131.4
17 dic,134.45,139.89,129.96,137.5
18 dic,137.66,155.99,136.09,155.07
21 dic,150.56,150.71,136.66,148.5
22 dic,143.51,146.5,135.14,137"""
rows=[(r.split(',')[0],*map(float,r.split(',')[1:])) for r in D.split('\n')]
CSS="""@font-face{font-family:IT;font-weight:700;src:url(../../../fonts/inter-tight-latin-700-normal.woff2)}
@font-face{font-family:IT;font-weight:900;src:url(../../../fonts/inter-tight-latin-900-normal.woff2)}
*{margin:0;box-sizing:border-box}body{width:1200px;background:linear-gradient(160deg,#1B3C59,#0E2233);color:#fff;font-family:IT;font-weight:700;padding:52px 56px 44px;position:relative}
h1{font-size:58px;font-weight:900;line-height:1.05;letter-spacing:-1px}p.s{font-size:28px;color:#B5C2D0;margin-top:12px}
img.l{position:absolute;right:56px;bottom:40px;height:56px}text{font-family:IT}"""
W,H=1088,620;T,B=20,560
y=lambda v:T+(162-v)/(162-68)*(B-T)
s=f'<svg width="{W}" height="{H}">'
for a,b,c in((156,137,'#FF4D6D'),(137,100,'#5EE0A8')):
  s+=f'<rect x="700" y="{y(a)}" width="388" height="{y(b)-y(a)}" fill="{c}" opacity=".18"/>'
st=30
for i,(d,o,h,l,c) in enumerate(rows):
  x=14+i*st;col='#5EE0A8' if c>=o else '#FF4D6D'
  s+=f'<line x1="{x}" x2="{x}" y1="{y(h)}" y2="{y(l)}" stroke="{col}" stroke-width="3"/><rect x="{x-9}" y="{y(max(o,c))}" width="18" height="{max(3,abs(y(o)-y(c)))}" fill="{col}"/>'
  if i in(0,7,14,21): s+=f'<text x="{x}" y="{B+42}" fill="#B5C2D0" font-size="24" text-anchor="{"start" if i==0 else "middle"}">{d}</text>'
for v,t,c in((156,'STOP LOSS','#FF4D6D'),(137,'PRECIO HOY','#FFFFFF'),(112,'TAKE PROFIT 1','#5EE0A8'),(100,'TAKE PROFIT 2','#5EE0A8')):
  s+=f'<line x1="700" x2="{W}" y1="{y(v)}" y2="{y(v)}" stroke="{c}" stroke-width="4"/>'
  yy=y(v)+(36 if v!=100 else 36)
  s+=f'<text x="716" y="{yy}" fill="{c}" font-size="28" font-weight="700">{t}</text><text x="{W-12}" y="{yy+4}" fill="{c}" font-size="38" font-weight="900" text-anchor="end">${v:.0f}</text>'
s+='</svg>'
one=f'<h1>Mi short en Anthropic (ANT)</h1><p class="s">Precio diario en dólares, del 19 de noviembre al 22 de diciembre de 2026</p><div style="margin-top:34px">{s}</div><div style="height:56px"></div><img class="l" src="../../../brand/logo-horizontal-transparente.png">'
# desbloqueos, millones de acciones
U=[('15 dic','ya salieron',303),('5 ene','',303),('19 ene','',353),('2 feb','',353),('Tras el reporte anual','',1700),('17 may','a más tardar',3000)]
b=''
for n,m,v in U:
  col='#6F8499' if m=='ya salieron' else '#4FC3FF' if v>=1700 else '#fff'
  tag=f'<span style="color:#B5C2D0;font-size:22px;display:block">{m}</span>' if m else ''
  b+=f'<div style="display:flex;align-items:center;margin-top:20px;height:64px"><div style="width:285px;font-size:28px;line-height:1.1">{n}{tag}</div><div style="width:{v/3000*600:.0f}px;height:52px;border-radius:10px;background:{col}"></div><div style="margin-left:16px;font-size:34px;font-weight:900;color:{col}">{v:,} M</div></div>'
two=f'<h1 style="font-size:120px;color:#4FC3FF;text-shadow:0 0 40px rgba(79,195,255,.45)">3,000 millones</h1><h1 style="margin-top:6px;font-size:44px">de acciones se liberan a más tardar el 17 de mayo</h1><p class="s">Tope de acciones de ANT que se podrán vender en cada desbloqueo, en millones (M)</p><div style="margin-top:30px">{b}</div><p class="s" style="margin-top:34px;width:760px;font-size:24px">Se muestran los desbloqueos más importantes hasta mayo. El calendario sigue hasta noviembre de 2027.</p><img class="l" src="../../../brand/logo-horizontal-transparente.png">'
with sync_playwright() as p:
  br=p.chromium.launch()
  for n,h in(('trade',one),('desbloqueos',two)):
    open(n+'.html','w').write(f'<meta charset=utf8><style>{CSS}</style><body>{h}</body>')
    pg=br.new_page(viewport={'width':1200,'height':400},device_scale_factor=1.5)
    import os;pg.goto('file://'+os.path.abspath(n+'.html'));pg.wait_for_timeout(500)
    pg.screenshot(path=f'../{n}.png',full_page=True)
