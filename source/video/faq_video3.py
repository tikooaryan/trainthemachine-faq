import math, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1920,1080,30
INK=(33,33,33); PAPER=(255,255,255); SIG=(107,127,232); SIGDK=(79,96,199); MUTE=(95,99,110)
GREEN=(0,168,74); RED=(229,57,53); CARD=(246,247,251); LINE=(225,228,238)
YEL=(255,214,10); BLU=(66,133,244); PUR=(156,39,176); DOTS=[(66,133,244),(0,200,83),(255,234,0),(255,0,0),(156,39,176)]; NAVY=(31,36,51)
G="/usr/share/fonts/truetype/google-fonts/"
from functools import lru_cache
@lru_cache(None)
def _f(path,size): return ImageFont.truetype(path,size)
def _dm(size):
    f=_f(G+"ofl/dmsans/DMSans[opsz,wght].ttf",size)
    return f
WS="/home/claude/fonts/WorkSans.ttf"
@lru_cache(None)
def _w(size,wt):
    f=ImageFont.truetype(WS,size); f.set_variation_by_axes([wt]); return f
POP=lambda s:_w(s,650)
POPM=lambda s:_w(s,500)
DM=lambda s:_w(s,400)
WL=lambda s:_w(s,200)
HF=lambda s:_f(G+"ofl/comicrelief/ComicRelief-Regular.ttf",s)
HFB=lambda s:_f(G+"ofl/comicrelief/ComicRelief-Bold.ttf",s)


import sys as _sys; _sys.path.insert(0,"/home/claude/tts")
from lines import LINES
import json as _json
_META=_json.load(open("/home/claude/tts/meta.json"))
def _disp(t):
    t=("…"+t) if t[:1].islower() else t
    return t.replace("'","’").replace("...","…").replace("train the machine dot com","trainthemachine.com")
CAPS={}
for sc,ls in LINES.items():
    CAPS[sc]=[]
    for i,(st,tx) in enumerate(ls):
        dur=_META[f"{sc}_{i}"][1]
        end=ls[i+1][0] if i+1<len(ls) else st+dur+0.6
        CAPS[sc].append((st,end,_disp(tx)))
SC="s1"

def cl(x): return max(0.0,min(1.0,x))
def ease(x): x=cl(x); return x*x*(3-2*x)
def back(x):
    x=cl(x); c=1.7; return 1+ (c+1)*(x-1)**3 + c*(x-1)**2
def lerp(a,b,t): return a+(b-a)*t
def mix(c1,c2,t): return tuple(int(lerp(a,b,t)) for a,b in zip(c1,c2))

def text(d,xy,s,f,fill=INK,anchor="la",alpha=1.0,bg=PAPER):
    d.text(xy,s,font=f,fill=mix(bg,fill,alpha),anchor=anchor)

def face(d,cx,cy,r,color,happy=True,alpha=1.0,bg=PAPER):
    col=mix(bg,color,alpha); ink=mix(bg,INK,alpha)
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col,outline=ink,width=max(3,int(r*0.07)))
    er=r*0.11
    for ex in (-0.35,0.35):
        d.ellipse([cx+ex*r-er,cy-0.25*r-er,cx+ex*r+er,cy-0.25*r+er],fill=ink)
    w=max(3,int(r*0.09))
    if happy: d.arc([cx-0.5*r,cy-0.25*r,cx+0.5*r,cy+0.55*r],20,160,fill=ink,width=w)
    else: d.arc([cx-0.45*r,cy+0.2*r,cx+0.45*r,cy+0.8*r],200,340,fill=ink,width=w)

def model_box(d,cx,cy,pulse=0.0,label="Model"):
    w,h=360,300
    g=int(10*pulse)
    d.rounded_rectangle([cx-w/2-g,cy-h/2-g,cx+w/2+g,cy+h/2+g],radius=40,fill=NAVY)
    # little network
    pts=[(-100,-60),(-100,20),(0,-90),(0,-20),(0,50),(100,-50),(100,30)]
    for i in range(2):
        for j in range(2,5):
            d.line([cx+pts[i][0],cy+pts[i][1]-10,cx+pts[j][0],cy+pts[j][1]-10],fill=(107,127,232),width=3)
    for j in range(2,5):
        for k in range(5,7):
            d.line([cx+pts[j][0],cy+pts[j][1]-10,cx+pts[k][0],cy+pts[k][1]-10],fill=(107,127,232),width=3)
    for i,(x,y) in enumerate(pts):
        c=DOTS[i%5] if pulse<=0.3 or (i+int(pulse*10))%3!=0 else (255,255,255)
        d.ellipse([cx+x-12,cy+y-22,cx+x+12,cy+y+2],fill=c)
    text(d,(cx,cy+h/2-40),label,POPM(40),fill=(255,255,255),anchor="mm",bg=NAVY)

def arrow(d,x1,y1,x2,y2,col=INK,w=8,prog=1.0):
    x2p=lerp(x1,x2,prog); y2p=lerp(y1,y2,prog)
    d.line([x1,y1,x2p,y2p],fill=col,width=w)
    if prog>0.95:
        a=math.atan2(y2-y1,x2-x1); s=26
        d.polygon([(x2,y2),(x2-s*math.cos(a-0.5),y2-s*math.sin(a-0.5)),(x2-s*math.cos(a+0.5),y2-s*math.sin(a+0.5))],fill=col)

REAL_T=0.0
import re as _re
def chunk_line(text):
    parts=_re.findall(r"[^,.?!…]+[,.?!…]*",text)
    out=[]
    for p in parts:
        p=p.strip()
        if not p: continue
        w=p.split()
        while len(w)>7:
            out.append(" ".join(w[:5])); w=w[5:]
        if w:
            if out and len(w)<=2 and len(out[-1].split())<=4 and not out[-1].endswith(('.','?','!','…')): out[-1]=out[-1]+" "+" ".join(w)
            else: out.append(" ".join(w))
    return out
def weight(c):
    return len(c)+(6 if c.endswith('…') else 3 if c.endswith(('.','?','!')) else 1.5 if c.endswith(',') else 0)
def build_chunks(start,dur,text):
    ch=chunk_line(text); tot=sum(weight(c) for c in ch); t=start+0.05; res=[]
    for c in ch:
        d=dur*weight(c)/tot; res.append((t,t+d,c)); t+=d
    return res
CHUNKS={}
def caption(d,t,caps=None):
    t=REAL_T
    for (a,b,s) in CHUNKS.get(SC,[]):
        if a<=t<b+0.25:
            al=ease((t-a)/0.12)*ease((b+0.25-t)/0.12)
            f=_w(50,600); w=d.textlength(s,font=f)
            x0=960-w/2-44; x1=960+w/2+44
            bgc=mix(PAPER,(28,30,38),al*0.92)
            d.rounded_rectangle([x0,948,x1,1036],radius=44,fill=bgc)
            d.text((960,992),s,font=f,fill=mix(bgc,(255,255,255),al),anchor="mm")
            break

def bars(d,x,y,happy,sad,alpha=1.0,hl=None):
    f=DM(40)
    for i,(lab,v) in enumerate((("Happy",happy),("Sad",sad))):
        yy=y+i*110
        text(d,(x,yy+30),lab,POPM(40),alpha=alpha,anchor="lm")
        d.rounded_rectangle([x+170,yy+5,x+170+420,yy+55],radius=14,fill=mix(PAPER,LINE,alpha))
        if v>0.01:
            col=(RED if lab=='Sad' else GREEN) if hl==lab else INK
            d.rounded_rectangle([x+170,yy+5,x+170+420*v,yy+55],radius=14,fill=mix(PAPER,col,alpha))

def stamp(d,cx,cy,s,col,prog,size=78):
    if prog<=0: return
    sc=back(prog); f=HFB(int(size*sc)) if sc>0.05 else HFB(4)
    text(d,(cx,cy),s,f,fill=col,anchor="mm")


LOGO_PTS=[(15,12),(45,22),(15,32),(45,42),(15,52)]
def draw_logo(d,x,y,sc=1.0,prog=1.0,alpha=1.0,text_on=True):
    pts=[(x+px*sc,y+py*sc) for px,py in LOGO_PTS]
    for i in range(4):
        lp=ease((prog*6-i-0.6))
        if lp>0:
            x1,y1=pts[i]; x2,y2=pts[i+1]
            d.line([x1,y1,lerp(x1,x2,lp),lerp(y1,y2,lp)],fill=mix(PAPER,(107,127,232),alpha),width=max(2,int(1.6*sc)))
    for i,(px,py) in enumerate(pts):
        dp=back(prog*6-i)
        if dp>0:
            r=6*sc*dp
            d.ellipse([px-r,py-r,px+r,py+r],fill=mix(PAPER,DOTS[i],alpha))
    if text_on:
        ta=ease(prog*3-1.6)*alpha
        if ta>0: d.text((x+88*sc,y+42*sc),"Train the Machine",font=WL(int(40*sc)),fill=mix(PAPER,(0,0,0),ta),anchor="ls")

ORDER=["s1","s2","s3","s4","s5","s6","s7","s8"]
def chrome(d,t):
    draw_logo(d,48,22,0.85)
    i=ORDER.index(SC)
    for k in range(8):
        cx=1720+k*24; col=SIG if k==i else (LINE if k>i else (170,180,235))
        r=8 if k==i else 6
        d.ellipse([cx-r,52-r,cx+r,52+r],fill=col)

TRAIN=[(YEL,True)]*4+[(BLU,False)]*4
POS=[(260+ (i%4)*160, 290+(i//4)*215) for i in range(8)]

def S1(t):
    global SC; SC='s1'
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im)
    draw_logo(d,960-430*1.25/2-20,120,1.6,prog=cl(t/1.6))
    a=ease((t-0.4)/0.8)
    text(d,(960,350),"FAQ",POPM(34),fill=SIGDK,anchor="mm",alpha=a)
    y=lerp(560,500,ease((t-0.4)/1.0))
    text(d,(960,y),"“We already have AI textbooks.",POP(84),anchor="mm",alpha=a)
    a2=ease((t-1.2)/0.8)
    text(d,(960,y+120),"Why do we need this?”",POP(84),fill=SIG,anchor="mm",alpha=a2)
    a3=ease((t-2.4)/0.8)
    text(d,(960,y+250),"a question teachers ask us",HF(48),fill=MUTE,anchor="mm",alpha=a3)
    caption(d,t,CAPS[SC])
    return im

def book(d,x,y,s=1.0,alpha=1.0):
    w,h=520*s,360*s
    d.rounded_rectangle([x,y,x+w,y+h],radius=20,fill=mix(PAPER,CARD,alpha),outline=mix(PAPER,INK,alpha),width=5)
    d.line([x+w/2,y+10,x+w/2,y+h-10],fill=mix(PAPER,LINE,alpha),width=4)
    for i in range(6):
        yy=y+60*s+i*45*s
        d.line([x+40*s,yy,x+w/2-40*s,yy],fill=mix(PAPER,LINE,alpha),width=6)
        d.line([x+w/2+40*s,yy,x+w-40*s - (60*s if i==5 else 0),yy],fill=mix(PAPER,LINE,alpha),width=6)

def S2(t):
    global SC; SC='s2'
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im); chrome(d,t)
    a=ease(t/0.7)
    book(d,300,260,1.1,alpha=a)
    a2=ease((t-1.0)/0.8)
    text(d,(1020,330),"Chapter 4: Bias",POP(56),alpha=a2,anchor="lm")
    for i,s in enumerate(["A model learns patterns from data.","Sometimes it learns the wrong one.","This is called bias."]):
        ai=ease((t-1.8-i*1.0)/0.7)
        text(d,(1020,440+i*80),s,DM(44),fill=MUTE,alpha=ai,anchor="lm")
    a4=ease((t-5.6)/0.6)
    text(d,(1020,720),"Read it. Nod. Forget it?",HFB(56),fill=SIGDK,alpha=a4,anchor="lm")
    caption(d,t,CAPS[SC])
    return im

def S3(t):
    global SC; SC='s3'
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im); chrome(d,t)
    text(d,(960,110),"In Train the Machine, students train the model themselves",POP(52),anchor="mm",alpha=ease(t/0.8))
    mx,my=1420,480
    fly=[1.6+i*0.9 for i in range(8)]
    pulse=0
    for i,((c,h),(x,y)) in enumerate(zip(TRAIN,POS)):
        appear=ease((t-0.4-i*0.12)/0.5)
        face(d,x,y+4*math.sin(t*2.2+i),62,c,h,alpha=appear)
        text(d,(x,y+92),"happy" if h else "sad",HF(32),fill=MUTE,anchor="mm",alpha=appear)
        p=ease((t-fly[i])/0.8)
        if 0<p<1:
            face(d,lerp(x,mx,p),lerp(y,my,p),lerp(40,16,p),c,h)
        if p>=1: pulse=max(pulse,1-cl((t-fly[i]-0.8)/0.6))
    if t>7.8:
        hl=ease((t-7.8)/0.6)*(1-ease((t-12.4)/0.5))
        if hl>0:
            for row in range(2):
                y=290+row*215
                d.rounded_rectangle([170,y-78,840,y+118],radius=30,outline=mix(PAPER,SIG,hl),width=7)
    model_box(d,mx,my,pulse)
    prog=cl((t-1.6)/(8*0.9+0.8))
    d.rounded_rectangle([1240,700,1600,730],radius=14,fill=LINE)
    d.rounded_rectangle([1240,700,1240+360*prog,730],radius=14,fill=SIG)
    text(d,(1420,770),"training… done!" if prog>=1 else "training…",HF(40),fill=MUTE,anchor="mm")
    caption(d,t,CAPS[SC])
    if t>7.8:
        a=ease((t-7.8)/0.6)*(1-ease((t-12.4)/0.5))
        text(d,(505,790),"hmm… all yellow?   all blue?",HFB(44),fill=SIGDK,anchor="mm",alpha=a)
    return im

def S4(t):
    global SC; SC='s4'
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im); chrome(d,t)
    text(d,(960,110),"Now they test it",POP(56),anchor="mm",alpha=ease(t/0.6))
    a=ease((t-0.6)/0.6)
    fx=lerp(-100,300,back((t-0.6)/1.0))
    face(d,fx,480,120,BLU,True,alpha=1.0)
    text(d,(300,660),"a blue face… smiling",HF(40),fill=MUTE,anchor="mm",alpha=ease((t-1.4)/0.6))
    arrow(d,450,480,660,480,prog=ease((t-2.0)/0.6))
    model_box(d,860,480,pulse=cl((t-2.6)/0.4)*(1-cl((t-3.4)/0.4)))
    arrow(d,1060,480,1170,480,prog=ease((t-3.4)/0.5))
    sad=ease((t-3.8)/1.0)*0.93; happy=ease((t-3.8)/1.0)*0.07
    bars(d,1190,380,happy,sad,alpha=ease((t-3.7)/0.4),hl="Sad")
    stamp(d,1480,660,"SAD. Very sure.",INK,cl((t-5.2)/0.4))
    stamp(d,960,800,"Confident. And wrong.",RED,cl((t-6.6)/0.5))
    caption(d,t,CAPS[SC])
    return im

def S5(t):
    global SC; SC='s5'
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im); chrome(d,t)
    text(d,(960,110),"What did it actually learn?",POP(56),anchor="mm",alpha=ease(t/0.6))
    for i,((c,h),(x,y)) in enumerate(zip(TRAIN,POS)):
        xx=x+260; a=ease((t-0.3-i*0.08)/0.4)
        face(d,xx,y+60,62,c,h,alpha=a)
    hl=ease((t-2.4)/0.8)
    if hl>0:
        for row,(c,lab) in enumerate((((200,150,0),"yellow = happy"),(BLU,"blue = sad"))):
            y=350+row*215
            d.rounded_rectangle([430,y-85,1150,y+85],radius=30,outline=mix(PAPER,SIG,hl),width=8)
            text(d,(1200,y),lab,HFB(60),fill=c,anchor="lm",alpha=hl)
    text(d,(960,800),"It never learned smiles. It learned colours.",POP(60),fill=SIGDK,anchor="mm",alpha=ease((t-4.6)/0.8))
    caption(d,t,CAPS[SC])
    return im

MIXED=TRAIN+[(BLU,True),(BLU,True),(YEL,False),(YEL,False)]
def S6(t):
    global SC; SC='s6'
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im); chrome(d,t)
    text(d,(960,110),"So the students fix the data",POP(56),anchor="mm",alpha=ease(t/0.6))
    pos=[(230+(i%6)*130,330+(i//6)*160) for i in range(12)]
    for i,((c,h),(x,y)) in enumerate(zip(MIXED,pos)):
        a=1.0 if i<8 else ease((t-0.8-(i-8)*0.35)/0.5)
        r=55 if i<8 else 55*back((t-0.8-(i-8)*0.35)/0.5)
        if r>2: face(d,x,y,r,c,h,alpha=a)
        if i>=8 and a>0.5:
            text(d,(x,y+80),"new!",HF(28),fill=SIGDK,anchor="mm",alpha=a)
    model_box(d,1450,400,pulse=cl((t-3.0)/0.5)*(1-cl((t-4.4)/0.5)),label="Retrained")
    arrow(d,1000,400,1250,400,prog=ease((t-2.4)/0.6))
    ft=ease((t-7.0)/0.8)
    if ft>0:
        face(d,1010,760,85,BLU,True,alpha=ft)
        arrow(d,1115,760,1185,760,prog=ease((t-7.6)/0.4))
        happy=ease((t-8.0)/0.9)*0.9; sad=ease((t-8.0)/0.9)*0.1
        bars(d,1200,690,happy,sad,alpha=ease((t-7.9)/0.3),hl="Happy")
    stamp(d,1640,940-30,"",SIG,0)
    stamp(d,500,790,"Now it sees the smile.",GREEN,cl((t-9.4)/0.5),size=62)
    caption(d,t,CAPS[SC])
    return im

def laptop(d,x,y,alpha=1.0):
    d.rounded_rectangle([x,y,x+520,y+330],radius=20,fill=mix(PAPER,INK,alpha))
    d.rounded_rectangle([x+25,y+25,x+495,y+305],radius=10,fill=mix(PAPER,CARD,alpha))
    d.polygon([(x-50,y+340),(x+570,y+340),(x+610,y+380),(x-90,y+380)],fill=mix(PAPER,INK,alpha))
    face(d,x+160,y+165,70,BLU,True,alpha=alpha,bg=CARD)
    arrow(d,x+250,y+165,x+320,y+165,col=mix(CARD,INK,alpha),w=6)
    d.rounded_rectangle([x+340,y+120,x+470,y+210],radius=14,fill=mix(CARD,GREEN,alpha))
    text(d,(x+405,y+165),"Happy",POPM(30),fill=(255,255,255),anchor="mm",alpha=alpha,bg=mix(CARD,GREEN,alpha))

def S7(t):
    global SC; SC='s7'
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im); chrome(d,t)
    a=ease(t/0.7); book(d,200,260,0.95,alpha=a)
    text(d,(447,680),"A textbook explains AI.",POP(48),anchor="mm",alpha=ease((t-0.6)/0.7))
    a2=ease((t-1.8)/0.7); laptop(d,1180,250,alpha=a2)
    text(d,(1440,680),"Train the Machine",POP(48),fill=SIG,anchor="mm",alpha=ease((t-2.4)/0.7))
    text(d,(1440,740),"lets students see it work.",POP(48),fill=SIG,anchor="mm",alpha=ease((t-2.4)/0.7))
    text(d,(960,830),"Keep the textbook. Let this be where its ideas come alive.",HFB(46),fill=INK,anchor="mm",alpha=ease((t-4.6)/0.8))
    caption(d,t,CAPS[SC])
    return im

def S8(t):
    global SC; SC='s8'
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im)
    draw_logo(d,960-560/2*1.0-120,250,2.4,prog=cl(t/1.8))
    text(d,(960,520),"Learn AI by training it yourself.",DM(52),fill=MUTE,anchor="mm",alpha=ease((t-1.2)/0.8))
    b=ease((t-3.6)/0.6)
    if b>0:
        s_=lerp(0.85,1.0,back((t-3.6)/0.6)); w,h=760*s_,120*s_
        d.rounded_rectangle([960-w/2,690-h/2,960+w/2,690+h/2],radius=60,fill=mix(PAPER,SIG,b))
        text(d,(960,690),"Try a free lesson",POP(int(52*s_)),fill=(255,255,255),anchor="mm",alpha=b,bg=SIG)
    text(d,(960,820),"trainthemachine.com",POPM(46),fill=INK,anchor="mm",alpha=ease((t-4.0)/0.6))
    return im

STRETCH={}
OUTDIR="/home/claude/vid3"
SCENES=[("s1",S1,7.2),("s2",S2,9.8),("s3",S3,16.2),("s4",S4,9.6),("s5",S5,9.2),("s6",S6,15.6),("s7",S7,9.6),("s8",S8,8.0)]

def fade(img,t,dur):
    a=min(ease(t/0.4),ease((dur-t)/0.4))
    if a>=1: return img
    return Image.blend(Image.new("RGB",(W,H),PAPER),img,a)

_SLOW=_json.load(open("/home/claude/tts/meta_slow.json"))["v1"]
REAL_STARTS={}
for _sc,_dur in [(a,c) for (a,b,c) in SCENES]:
    ls=LINES[_sc]; k=1.0
    for i,(st,tx) in enumerate(ls):
        d_=_SLOW[f"{_sc}_{i}"]
        if i+1<len(ls): k=max(k,(d_+0.9)/(ls[i+1][0]-st))
        else: k=max(k,(st+d_+1.0)/_dur)
    k=round(k,3); STRETCH[_sc]=k
    REAL_STARTS[_sc]=[st*k for st,_ in ls]
    CHUNKS[_sc]=[]
    for i,(st,tx) in enumerate(ls):
        CHUNKS[_sc]+=build_chunks(st*k,_SLOW[f"{_sc}_{i}"],_disp(tx))

if __name__=="__main__":
    mode=sys.argv[1]
    out=OUTDIR
    if mode=="stills":
        for name,fn,dur,tt in [(n,f,du,x) for (n,f,du) in SCENES for x in [du*0.8]]:
            fn(tt).save(f"{out}/still_{name}.png")
    elif mode=="at":
        d=dict((n,f) for n,f,_ in SCENES); d[sys.argv[2]](float(sys.argv[3])).save(f"{out}/at_{sys.argv[2]}_{sys.argv[3]}.png")
    else:
        names=sys.argv[2:] or [s[0] for s in SCENES]
        for name,fn,dur in SCENES:
            if name not in names: continue
            tmp=f"{out}/{name}.tmp.mp4"
            p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
            k=STRETCH.get(name,1.0); D=dur*k
            n=int(round(D*FPS))
            for i in range(n):
                t=i/FPS; REAL_T=t
                p.stdin.write(fade(fn(t/k),t,D).tobytes())
            p.stdin.close()
            if p.wait()==0: os.replace(tmp,f"{out}/{name}.mp4")
            print("done",name,flush=True)
