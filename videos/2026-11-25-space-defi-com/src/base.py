# Renders the static layers for one clip: shots[k] = full frame with speaker k active (k=-1 none)
import json,sys
from playwright.sync_api import sync_playwright
SPK=[('ben','Ben Walker','@bensroom','defi.com'),('monica','Mónica Talán','@monitalan','defi.com'),('isra','Isra','@isracryptoeth','El Holder'),('adrian','Adrián','@adriansanpei','El Holder')]
def html(title,active):
    cells=''
    for i,(k,n,h,org) in enumerate(SPK):
        cells+=f'''<div class="c {'on' if i==active else ''}"><div class="ring"><img src="/home/claude/space/pfp/{k}.jpg"></div><div class="n">{n}</div><div class="h">{h}</div></div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:IT;font-weight:700;src:url('/home/claude/space/it700.ttf')}}@font-face{{font-family:IT;font-weight:800;src:url('/home/claude/space/it800.ttf')}}@font-face{{font-family:IT;font-weight:900;src:url('/home/claude/space/it900.ttf')}}
body{{margin:0;font-family:IT;color:#fff}}.s{{width:1080px;height:1920px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 75% 8%,#1a4069 0%,#0B1E33 48%,#071423 100%)}}
.hd{{position:absolute;left:60px;top:262px;display:flex;align-items:center;gap:22px}}.hd .lg{{height:58px}}.hd .x{{font-size:30px;font-weight:800;color:#6f869c}}
.dc{{display:flex;align-items:center;gap:12px;font-size:36px;font-weight:800;letter-spacing:-.02em}}.dc img{{width:54px;height:54px;border-radius:14px}}
.pill{{position:absolute;left:60px;top:356px;font-size:24px;font-weight:900;letter-spacing:.14em;color:#4FC3F7;display:flex;align-items:center;gap:12px}}
.pill i{{width:12px;height:12px;border-radius:50%;background:#FF5A64;box-shadow:0 0 14px #FF5A64}}
h1{{position:absolute;left:60px;top:400px;width:900px;margin:0;font-weight:900;font-size:74px;line-height:1.02;letter-spacing:-.035em}}h1 b{{color:#4FC3F7;font-weight:900;text-shadow:0 0 34px rgba(79,195,247,.45)}}
.row{{position:absolute;left:60px;top:720px;width:900px;display:flex;justify-content:space-between}}
.c{{width:215px;text-align:center;opacity:.38}}.c.on{{opacity:1}}
.ring{{width:164px;height:164px;margin:0 auto;border-radius:50%;padding:7px;border:5px solid rgba(255,255,255,.18)}}.c.on .ring{{border-color:#4FC3F7;box-shadow:0 0 38px rgba(79,195,247,.6)}}
.ring img{{width:164px;height:164px;border-radius:50%;object-fit:cover;display:block}}
.n{{margin-top:16px;font-size:30px;font-weight:900;letter-spacing:-.02em}}.h{{margin-top:4px;font-size:22px;font-weight:700;color:#8fa6bb}}
</style></head><body><div class="s">
<div class="hd"><img class="lg" src="/home/claude/elholder-media/brand/logo-horizontal-transparente.png"><span class="x">×</span><span class="dc"><img src="/home/claude/space/pfp/deficom.png">defi.com</span></div>
<div class="pill"><i></i>X SPACE · TU DINERO, TU IDENTIDAD</div>
<h1>{title}</h1>
<div class="row">{cells}</div>
</div></body></html>'''
def render(title,out):
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--allow-file-access-from-files"]);pg=b.new_page(viewport={'width':1080,'height':1920})
        for a in (-1,0,1,2,3):
            open('/home/claude/space/r/_b.html','w').write(html(title,a))
            pg.goto('file:///home/claude/space/r/_b.html');pg.wait_for_timeout(250)
            pg.screenshot(path=f'{out}_{a}.png')
        b.close()
if __name__=='__main__': render(sys.argv[1],sys.argv[2])
