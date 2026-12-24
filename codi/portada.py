# portades verticals (Shorts, Instagram, TikTok), 1080x1920: python3 portada.py
# el text queda dins del 3:4 central, que és el que ensenya la graella d'Instagram
import skia
W,H=1080,1920; F=[skia.Typeface.MakeFromFile(x) for x in ('B1.ttf','B2.ttf')]; S=skia.SamplingOptions(skia.CubicResampler.Mitchell())
OR,WH=0xFFFFB066,0xFFFFFFFF
# pla, fotograma, zoom, centre x (0-1), punt vertical de la imatge que va a dalt de tot (0-1), guany; línies (text, unitat)
P={'calor':('BT3b',34,1.14,.5,.0,1.25,dict(es=[('180','°C'),'a 12 km','bajo tierra'],en=[('180','°C'),'7 miles','underground'])),
   'veus':('MICb',120,1.1,.5,.25,1.2,dict(es=['¿Voces','del infierno?'],en=['Voices','from hell?']))}
def tx(c,s,x,y,z,col,f=1):
    f=skia.Font(F[f],z); f.setSubpixel(True)
    for b,k in ((30,.8),(8,.6)): c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=skia.Color(8,4,2,int(255*k)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,b)))
    c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=col)); return f.measureText(s)
amp=lambda s,z:skia.Font(F[1],z).measureText(s)
for n,(k,j,z,cx,top,G,T) in P.items():
    im=skia.Image.open(f'f/{k}/{j:04d}.jpg')
    for l,L in T.items():
        s=skia.Surface(W,H); c=s.getCanvas(); c.clear(0xFF080402); q=z*H/im.height(); w,h=im.width()*q,im.height()*q
        c.drawImageRect(im,skia.Rect.MakeXYWH(W/2-cx*w,-top*h,w,h),S,skia.Paint(ColorFilter=skia.ColorFilters.Matrix([G,0,0,0,0,0,G,0,0,0,0,0,G,0,0,0,0,0,1,0])))
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[0x30000000,0,0,0xB8080402,0xFF080402,0xFF080402],[0,.2,.45,.68,.82,1] if top>.2 else [0,.2,.45,.7,.99,1])))
        M=80; TW=W-2*M; y=1600; R=[]
        for x in reversed(L):
            if isinstance(x,tuple): R.append((x,330,y)); y-=300
            else: z2=min(230,TW/amp(x,100)*100); R.append((x,z2,y)); y-=z2*.98
        if isinstance(L[0],tuple):  # xifra: les línies de sota, totes a la mateixa mida
            z2=min(r[1] for r in R[:-1]); z2=min(z2,190); R=[(L[2],z2,1600),(L[1],z2,1600-z2*.98),(L[0],400,1600-2*z2*.98-20)]
        else: z2=min(r[1] for r in R); R=[(L[1],z2,1580),(L[0],z2,1580-z2*.98)]
        for x,z2,y in R:
            if isinstance(x,tuple): a=tx(c,x[0],M-8,y,z2,WH); tx(c,x[1],M+a+14,y,z2*.6,OR)
            else: tx(c,x,M,y,z2,WH)
        s.makeImageSnapshot().save(f'portada-{n}-{l}.jpg',skia.kJPEG,93)
