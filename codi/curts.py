# vídeos verticals 1080x1920: python3 curts.py veus|calor es|en stills t1,t2 | video sortida.mp4
import skia,sys,re,math,subprocess,numpy as np
W,H=1080,1920; name,lang=sys.argv[1:3]; ES=lang=='es'
F=[skia.Typeface.MakeFromFile(x) for x in ('B1.ttf','B2.ttf')]; S=skia.SamplingOptions(skia.CubicResampler.Mitchell()); LIN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
# trossos d'àudio del vídeo llarg (inici, final)
CUTS={'veus':[(273.02,301.0)],'calor':[(0,16.0),(249.35,268.45)]}[name]
def loc(t):
    o=0
    for a,b in CUTS:
        if a-.02<=t<=b+.02: return o+t-a
        o+=b-a
DUR=sum(b-a for a,b in CUTS)
# (inici al vídeo llarg, pla, fotograma inicial, final, guany, centre x inicial, final, zoom inicial, final)
SH={'veus':[(273.02,'MICb',1,173,1.15,.50,.50,1.0,1.14),(280.2,'GR',1,100,1.25,.36,.42,1.0,1.06),(284.35,'GR',101,198,1.3,.44,.36,1.22,1.3),(288.4,'QT',1,80,1.7,.5,.5,1,1.12),(291.7,'QT',25,79,1.7,.5,.5,1.12,1.2),(294.0,'WT2b',70,134,1.25,.5,.5,1,1.04),(296.7,'FS3',60,117,1.0,.5,.5,1,1.06),(299.1,'BS',375,420,1.25,.5,.5,1,1.04)],
'calor':[(0,'A',1,117,1.28,.5,.5,1,1),(4.83,'A',118,187,1.28,.56,.60,1,1),(8.6,'C',2,62,1.35,.5,.5,1,1),(11.8,'H',2,102,1.0,.5,.5,1,1),(249.35,'BT2b',73,166,1.1,.5,.5,1,1.06),(253.2,'BT3b',1,269,1.1,.5,.5,1,1.18),(264.42,'BT4b',2,98,1.1,.5,.5,1,1)]}[name]
import importlib,os
if os.path.exists('ov.py'): exec(open('ov.py').read())
SL=[(loc(s[0]),)+s[1:] for s in SH]
# subtítols: de l'srt, en trossos curts
def ts(x): h,m,s=x.replace(',','.').split(':'); return int(h)*3600+int(m)*60+float(s)
CAP=[]
WEAK=set('el la los las un una de del en a al que y o más su lo se no por para con sin ese esa casi hay ha era es unos cada como sobre hasta donde me mí mi the a an of in on to that and or from it it\'s is was were they their there this no not by at with every than about into had have you your i we as one two hundred'.split())
def part(ws):
    N=len(ws); B=[(0,None)]+[(1e9,None)]*N
    for j in range(1,N+1):
        for i in range(max(0,j-7),j):
            x=' '.join(ws[i:j]); L=len(x)
            if L>30 and j-i>1 or any(w[-1] in '.?' for w in ws[i:j-1]): continue
            q=((L-19)/6)**2*(1 if L<19 else .7)+(0 if ws[j-1][-1] in '.,?' else 1.2)+(7 if j<N and ws[j-1].lower() in WEAK else 0)+(3 if L<9 else 0)+(2.5 if any(w[-1]==',' for w in ws[i:j-1]) else 0)
            if B[i][0]+q<B[j][0]: B[j]=(B[i][0]+q,i)
    g=[];j=N
    while j: i=B[j][1]; g.insert(0,ws[i:j]); j=i
    return g
for b in open('/mnt/project-files/canal/video-01/'+('subtitulos-es.srt' if ES else 'subtitles-en.srt')).read().strip().split('\n\n'):
    l=b.split('\n'); a,e=map(ts,l[1].split(' --> ')); 
    if loc(a+.05) is None or loc(e-.15) is None: continue
    ws=' '.join(l[2:]).split(); g=part(ws)
    g=[' '.join(x) for x in g]; n=sum(len(x)+2 for x in g); t=loc(a+.05)-.05
    for x in g: d=(e-a)*(len(x)+2)/n; CAP.append([t,t+d,x]); t+=d
CAP[0][0]=0
for p,q in zip(CAP,CAP[1:]):
    if q[0]-p[1]<.6: p[1]=q[0]
if sys.argv[3]=='cap': print(*['%.2f %s'%(p[0],p[2]) for p in CAP],sep=' | '); sys.exit()
def text(c,s,x,y,z,col=0xFFFFFFFF,a=1,f=1,al='c'):
    if a<=0: return 0
    f=skia.Font(F[f],z); f.setSubpixel(True); w=f.measureText(s); x-={'c':w/2,'r':w,'l':0}[al]
    for b,k in ((18,.75),(5,.7)): c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=skia.Color(8,4,2,int(255*k*a)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,b)))
    c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=(col&0xFFFFFF)|(int(255*a)<<24))); return w
def num(v): s=f'{int(round(v)):,}'; return s.replace(',','.') if ES else s
OR=0xFFFFB066
def unit(c,v,u,y,z,a):
    s=num(v); f=skia.Font(F[1],z); w=f.measureText(s); w2=skia.Font(F[0],z*.5).measureText(u); x=(W-w-w2-14)/2; text(c,s,x,y,z,a=a,al='l'); text(c,u,x+w+14,y,z*.5,OR,a,0,'l')
def two(c,A,y,a,z=104):
    for i,s in enumerate(A): text(c,s,W/2,y+i*z*1.02,z,a=a)
rng=np.random.default_rng(3); GR=[skia.Image.fromarray(np.dstack([np.repeat(rng.normal(128,20,(960,540,1)).clip(0,255),3,2),np.full((960,540),255)]).astype(np.uint8).copy()) for _ in range(6)]
VG=skia.GradientShader.MakeLinear([(0,0),(0,H)],[0xA0000000,0x30000000,0x00000000,0x78000000,0x78000000,0x90000000],[0,.27,.42,.65,.76,1])
def rd(k,j): return skia.Image.open(f'f/{k}/{j:04d}.jpg')
def frame(c,i):
    t=i/24; n=[q for q in range(len(SL)) if SL[q][0]<=t+1e-6][-1]; a0,k,j0,j1,G,x0,x1,z0,z1=SL[n]; b0=SL[n+1][0] if n+1<len(SL) else DUR; tt=t-a0; u=min(1,tt/(b0-a0)); fr=max(1,round((b0-a0)*24)-1)
    j=j0+(j1-j0)*min(1,(i-math.ceil(a0*24-1e-6))/fr) if abs((j1-j0)/fr-1)>.06 else min(j1,j0+i-math.ceil(a0*24-1e-6)); e=ease(u) if name=='veus' else u; z=(z0+(z1-z0)*e)*H/1080; cx=x0+(x1-x0)*e
    dst=skia.Rect.MakeXYWH(min(0,max(W-1920*z,W/2-cx*1920*z)),(H-1080*z)/2,1920*z,1080*z); P=lambda a=1:skia.Paint(Alphaf=a,ColorFilter=skia.ColorFilters.Matrix([G,0,0,0,0,0,G,0,0,0,0,0,G,0,0,0,0,0,1,0]))
    q=skia.Surface(W,H); d=q.getCanvas(); ja=int(j); d.drawImageRect(rd(k,ja),dst,S,P())
    if j-ja>.08: d.drawImageRect(rd(k,ja+1),dst,S,P(j-ja))
    im=q.makeImageSnapshot(); c.drawImage(im,0,0)
    q=skia.Surface(270,480); m=[1.7,0,0,0,-.95,0,1.7,0,0,-.95,0,0,1.7,0,-.95,0,0,0,1,0]; q.getCanvas().drawImageRect(im,skia.Rect.MakeWH(270,480),LIN,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m))); b=q.makeImageSnapshot()
    for sg,g in ((3,.28),(14,.38)):
        r=skia.Surface(270,480); r.getCanvas().drawImage(b,0,0,skia.SamplingOptions(),skia.Paint(ImageFilter=skia.ImageFilters.Blur(sg,sg))); c.drawImageRect(r.makeImageSnapshot(),skia.Rect.MakeWH(W,H),LIN,skia.Paint(BlendMode=skia.BlendMode.kScreen,Alphaf=g))
    c.drawPaint(skia.Paint(Shader=VG)); c.drawImageRect(GR[i%6],skia.Rect.MakeWH(W,H),LIN,skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Alphaf=.28))
    fl=0
    for s in SL[1:]:
        if s[1]!=k or s[0]!=a0 or True:
            if s[1] in ('QT','WT2b','FS3','BS','BT2b') and abs(t-s[0])<.1: fl=max(fl,.75*(1-abs(t-s[0])/.1))
    if fl: c.drawColor(skia.Color(0,0,0,int(255*fl)))
    over(c,t,k,tt,b0-a0)
    for a,b,s in CAP:
        if a<=t<b:
            p=ease((t-a)/.12); L=[s]
            if len(s)>17:
                w=s.split(); h=min(range(1,len(w)),key=lambda h:abs(len(' '.join(w[:h]))-len(' '.join(w[h:])))) if len(w)>1 else 0; L=[' '.join(w[:h]),' '.join(w[h:])] if h else L
            c.save(); c.translate(W/2,1330); c.scale(.94+.06*p,.94+.06*p)
            for r,x in enumerate(L): text(c,x,0,(r-(len(L)-1)/2)*112+30,108,a=min(1,.35+p))
            c.restore()
def over(c,t,k,tt,l):
    if name=='veus':
        two(c,['¿Grabaron el infierno','a 12 km bajo tierra?'] if ES else ['Did they record hell','7 miles down?'],330,1-ease((t-6.6)/.4))
        if k=='MICb': text(c,'Reconstrucción' if ES else 'Reconstruction',W/2,505,46,OR,ease((tt-.5)/.4),0)
        v={'WT2b':5000,'FS3':6500}.get(k); 
        if v: unit(c,v,'m',400,190,ease(tt/.2))
    else:
        two(c,['¿Por qué tuvieron','que parar?'] if ES else ['Why did they','have to stop?'],330,1-ease((t-8.2)/.3))
        if k=='C': unit(c,100+2000*(tt/l)**1.6*1,'m',400,210,ease(tt/.2))
        if k=='H': unit(c,2100+10162*ease(tt/3.3),'m',400,210,1)
        if k=='BT2b': unit(c,100+80*ease((tt-1.55)/1.3),'°C',400,230,1)
        if k=='BT3b': unit(c,180,'°C',400,230,1-ease((tt-7)/.4))
s=skia.Surface(W,H); c=s.getCanvas()
if sys.argv[3]=='stills':
    T=[float(x) for x in sys.argv[4].split(',')]; o=skia.Surface(270*7,480*math.ceil(len(T)/7)); 
    for n,x in enumerate(T): c.clear(0xff000000); frame(c,int(x*24)); o.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(n%7*270,n//7*480,270,480),LIN)
    o.makeImageSnapshot().save(f'{name}-{lang}.jpg',skia.kJPEG,90)
else:
    src='/mnt/project-files/descensos/video-01/final/'+('el-pozo-mas-profundo-es.mp4' if ES else 'the-deepest-hole-en.mp4'); N=int(DUR*24)
    fa=';'.join(f'[1:a]atrim={a}:{b+(.12 if n+1<len(CUTS) else 0)},asetpts=PTS-STARTPTS[a{n}]' for n,(a,b) in enumerate(CUTS))+';'+('[a0][a1]acrossfade=d=0.12[x]' if len(CUTS)>1 else '[a0]anull[x]')+f';[0:v]unsharp=3:3:0.7:3:3:0[v];[x]afade=t=in:d=0.03,afade=t=out:st={DUR-.45}:d=0.45[o]'
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','24','-i','-','-i',src,'-filter_complex',fa,'-map','[v]','-map','[o]','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-threads','1','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[4]],stdin=subprocess.PIPE)
    for i in range(N): c.clear(0xff000000); frame(c,i); ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait()
