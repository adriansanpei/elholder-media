# comp.py clip.json -> mp4. clip.json: {id,title,start,end,words:[[s,e,w],...],spk:[[t_from, idx],...]}
import json,sys,subprocess,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont
import base
W,H,FPS=1080,1920,30
ACC=(79,195,247);WH=(255,255,255)
F=ImageFont.truetype('/home/claude/space/it900.ttf',70)
def chunks(words,maxc=20,maxl=2):
    # group words into caption cards of up to maxl lines, maxc chars per line; break on long pauses / sentence ends
    cards=[];lines=[[]];n=0
    def flush():
        nonlocal lines,n
        if any(lines): cards.append([l for l in lines if l])
        lines=[[]];n=0
    for i,(s,e,w) in enumerate(words):
        w=w.strip()
        if not w: continue
        gap=i>0 and s-words[i-1][1]>0.7
        if gap: flush()
        if n and n+1+len(w)>maxc:
            if len(lines)>=maxl: flush()
            else: lines.append([]);n=0
        lines[-1].append((s,e,w));n+=len(w)+(1 if n else 0)
        if w[-1] in '.?!' or w.endswith('».') or w.endswith('?»') : flush()
    flush()
    out=[]
    for cd in cards:
        ws=[w for l in cd for w in l]
        if len(cd)==2 and len(ws)>2:
            best=None
            for k in range(1,len(ws)):
                a=len(' '.join(x[2] for x in ws[:k]));b=len(' '.join(x[2] for x in ws[k:]))
                if max(a,b)<=maxc+2 and (best is None or abs(a-b)<best[0]): best=(abs(a-b),k)
            if best: cd=[ws[:best[1]],ws[best[1]:]]
        out.append(cd)
    return out
def main(cj,test=None):
    c=json.load(open(cj));cid=c['id'];t0=0;dur=c['dur']
    base.render(c['title'],f'/home/claude/space/r/b{cid}')
    shots={a:np.array(Image.open(f'/home/claude/space/r/b{cid}_{a}.png').convert('RGB')) for a in (-1,0,1,2,3)}
    subprocess.run(['ffmpeg','-v','error','-y','-i',c['audio'],'-ac','1','-ar','16000','/home/claude/space/r/_a.wav'],check=True)
    w=wave.open('/home/claude/space/r/_a.wav');a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
    hop=160;env=np.sqrt(np.convolve(a*a,np.ones(640)/640,'same'))[::hop];env=env/(np.percentile(env,98)+1e-6);env=np.clip(env,0,1)**1.25
    words=[[s-t0,e-t0,x] for s,e,x in c['words']];cards=chunks(words)
    spans=[(cd[0][0][0],cd[-1][-1][1],cd) for cd in cards]
    spk=sorted(c['spk']);NB=46;bw=10;gap=9;x0=60+(900-(NB*(bw+gap)-gap))//2;cy=1090
    frames=range(int(dur*FPS)) if test is None else test
    if test is None:
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',c['audio'],'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t',str(dur),'-movflags','+faststart',f'/home/claude/space/r/clip{cid}.tmp.mp4'],stdin=subprocess.PIPE)
    for fi in frames:
        t=fi/FPS;act=-1
        for ts,k in spk:
            if t>=ts-t0: act=k
        im=Image.fromarray(shots[act]);d=ImageDraw.Draw(im)
        # waveform: bars mirror around cy, scrolling window of ~1.5 s centered on t
        for b in range(NB):
            tt=t+(b-NB/2)*0.035;j=int(tt*100)
            v=env[j] if 0<=j<len(env) else 0
            h=int(6+v*70*(0.55+0.45*np.cos((b-NB/2)/NB*np.pi)));x=x0+b*(bw+gap)
            d.rounded_rectangle([x,cy-h,x+bw,cy+h],5,fill=ACC if act>=0 else (70,95,120))
        # caption card
        cur=None
        for s,e,cd in spans:
            if s-0.12<=t<e+0.45: cur=cd
        if cur:
            lh=88;y=1215+(2-len(cur))*lh//2
            st=[x[0] for l in cur for x in l if x[0]<=t+0.05];hot=max(st) if st else None
            for ln in cur:
                txt=' '.join(x[2] for x in ln);tw=d.textlength(txt,font=F);x=60+(900-tw)/2
                for s,e,wd in ln:
                    on=(s==hot and t<cur[-1][-1][1]+0.25)
                    d.text((x,y),wd,font=F,fill=ACC if on else WH)
                    x+=d.textlength(wd+' ',font=F)
                y+=lh
        # progress
        d.rounded_rectangle([60,1436,960,1444],4,fill=(34,58,84));d.rounded_rectangle([60,1436,60+max(8,int(900*t/dur)),1444],4,fill=ACC)
        if test is None: ff.stdin.write(im.tobytes())
        else: im.save(f'/home/claude/space/r/f{cid}_{fi}.jpg',quality=85)
    if test is None:
        ff.stdin.close();rc=ff.wait()
        if rc==0: subprocess.run(['mv',f'/home/claude/space/r/clip{cid}.tmp.mp4',f'/home/claude/space/r/clip{cid}.mp4'])
        print('rc',rc)
if __name__=='__main__':
    main(sys.argv[1],[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None)
