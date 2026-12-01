# builds clip JSON (output-timeline words/speakers) + assembled audio for each clip
import json,subprocess,sys
from clips import CLIPS
tr=json.load(open('/home/claude/space/tr.json'))
PAD_IN,PAD_OUT,MAXGAP,KEEP=0.12,0.22,0.9,0.32
ALLW=sorted((w[0],w[1]) for s in tr for w in s['w'] if w[2].strip())
def build(cid):
    c=CLIPS[cid];items=[]   # (src_s, src_e, word, spk)
    for idx,spk,txt in c['segs']:
        ow=[w for w in tr[idx]['w'] if w[2].strip()]
        # time as function of char fraction over original words
        tot=sum(len(w[2].strip()) for w in ow);pts=[(0,ow[0][0])];acc=0
        for w in ow: acc+=len(w[2].strip());pts.append((acc/tot,w[1]))
        def T(f):
            for (f0,t0),(f1,t1) in zip(pts,pts[1:]):
                if f<=f1+1e-9: return t0+(t1-t0)*(f-f0)/max(1e-9,f1-f0)
            return pts[-1][1]
        nw=txt.split();nt=sum(len(x) for x in nw);acc=0
        for x in nw:
            s=T(acc/nt);acc+=len(x);e=T(acc/nt);items.append([s,e,x,spk])
    # pieces: split where gap between consecutive words > MAXGAP or goes backwards
    pieces=[];cur=[items[0]]
    for a,b in zip(items,items[1:]):
        if b[0]-a[1]>MAXGAP or b[0]<a[1]-0.5: pieces.append(cur);cur=[b]
        else: cur.append(b)
    pieces.append(cur)
    out_words=[];spk=[];segs=[];t=0;prev_end=None
    for i,p in enumerate(pieces):
        s=p[0][0]-(PAD_IN if i==0 else KEEP);e=p[-1][1]+(PAD_OUT if i==len(pieces)-1 else KEEP)
        nxt=[a for a,_ in ALLW if a>=p[-1][1]-0.03];prv=[z for _,z in ALLW if z<=p[0][0]+0.03]
        if nxt: e=min(e,max(p[-1][1]+0.04,nxt[0]-0.03))
        if prv: s=max(s,min(p[0][0]-0.04,prv[-1]+0.03))
        if prev_end is not None and s<prev_end: s=prev_end
        prev_end=e;segs.append((s,e))
        for ws,we,x,k in p:
            out_words.append([round(t+ws-s,3),round(t+we-s,3),x])
            if not spk or spk[-1][1]!=k: spk.append([round(max(0,t+ws-s-0.15),3),k])
        t+=e-s
    fc=''.join(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={e-s-0.03:.3f}:d=0.03[a{i}];" for i,(s,e) in enumerate(segs))
    fc+=''.join(f'[a{i}]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=0:a=1,acompressor=threshold=-22dB:ratio=3:attack=8:release=180:makeup=4dB,loudnorm=I=-14:TP=-1.5:LRA=7,afade=t=in:d=0.12,afade=t=out:st={t-0.3:.3f}:d=0.3[o]'
    subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/space/space.mp3','-filter_complex',fc,'-map','[o]','-ar','48000','-ac','2',f'/home/claude/space/r/a{cid}.wav'],check=True)
    json.dump({'id':cid,'title':c['title'],'dur':round(t,3),'words':out_words,'spk':spk,'audio':f'/home/claude/space/r/a{cid}.wav','pieces':segs},open(f'/home/claude/space/r/c{cid}.json','w'),ensure_ascii=False)
    print(cid,'dur',round(t,1),'pieces',len(segs),[(round(a,1),round(b,1)) for a,b in segs],'spk',spk)
for cid in ([int(x) for x in sys.argv[1:]] or CLIPS): build(cid)
