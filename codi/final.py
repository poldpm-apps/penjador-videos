# pantalla final dels verticals: python3 final.py es|en yt|sh still|sortida.mp4   (yt = Instagram i TikTok, sh = YouTube Shorts)
import skia,sys,subprocess,numpy as np,soundfile as sf
W,H,FPS=1080,1920,24; lang,xarxa,out=sys.argv[1:4]; ES=lang=='es'; C='/mnt/project-files/canal/'
VID,TEMPS=C+f'video-01/miniatura-{lang}.jpg','5:42'
F=[skia.Typeface.MakeFromFile(x) for x in ('B1.ttf','B2.ttf')]; S=skia.SamplingOptions(skia.CubicResampler.Mitchell())
cl=lambda x:min(1,max(0,x)); out3=lambda x:1-(1-cl(x))**4; back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
AM,DK=0xFFFFA64D,0xFF140B07
mini=skia.Image.open(VID); ico=skia.Image.open(C+'imatges/icona-800.png')
veu,sr=sf.read(f'{xarxa}-{lang}.wav'); DUR=max(4.6,.35+len(veu)/sr+1.1); N=int(DUR*FPS); DUR=N/FPS
def tx(c,s,x,y,z,col=DK,f=1,mx=None):
    f=skia.Font(F[f],z); f.setSubpixel(True); w=f.measureText(s)
    if mx and w>mx: f.setSize(z*mx/w)
    c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=col))
L=84; TW=W-2*L
def frame(c,i):
    t=i/FPS; c.clear(DK)
    p=out3(t/.3); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,H*(1-p),W,H))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((W*.5,H*.5),1250,[0xFFFFB566,0xFFF58A2B])))
    q=out3((t-.08)/.4); c.save(); c.translate(0,140*(1-q))
    a,b=('Mira el vídeo','completo') if ES else ('Watch the','full video'); tx(c,a,L,410,204,mx=TW); tx(c,b,L,612,204,mx=TW); c.restore()
    # miniatura real del vídeo, amb el botó de reproduir
    q=back((t-.18)/.45); h=TW*9/16; y=690; r=skia.Rect.MakeXYWH(L,y,TW,h); rr=skia.RRect.MakeRectXY(r,22,22)
    if t>.18:
        c.save(); c.translate(W/2,y+h/2); c.scale(.8+.2*q,.8+.2*q); c.translate(-W/2,-y-h/2)
        c.drawRRect(rr.makeOffset(0,22),skia.Paint(AntiAlias=True,Color=0x70301000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)))
        c.save(); c.clipRRect(rr,True); z=1+.035*t/DUR; c.translate(W/2,y+h/2); c.scale(z,z); c.translate(-W/2,-y-h/2); c.drawImageRect(mini,r,S); c.restore()
        k=1+.07*max(0,np.sin((t-.9)*5.2))*(t>.9); c.save(); c.translate(W/2-150,y+h/2); c.scale(k,k)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-105,-74,210,148),40,40),skia.Paint(AntiAlias=True,Color=0xFFFF0033)); pa=skia.Path(); pa.moveTo(-30,-42); pa.lineTo(46,0); pa.lineTo(-30,42); pa.close(); c.drawPath(pa,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)); c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(L+TW-136,y+h-78,112,56),10,10),skia.Paint(AntiAlias=True,Color=0xD0000000)); tx(c,TEMPS,L+TW-120,y+h-36,46,0xFFFFFFFF)
        c.restore()
    q=out3((t-.4)/.4); c.save(); c.translate(0,160*(1-q)); y=1318
    if t>.4:
        c.save(); cc=skia.Path(); cc.addCircle(L+105,y+105,105); c.clipPath(cc,True); c.drawImageRect(ico,skia.Rect.MakeXYWH(L,y,210,210),S); c.restore()
        a=('en YouTube' if ES else 'on YouTube') if xarxa=='yt' else ('en nuestro canal' if ES else 'on our channel')
        tx(c,a,L+246,y+80,88,mx=TW-246); tx(c,'Altitud Negativa' if ES else 'Negative Altitude',L+246,y+186,112,mx=TW-246)
    c.restore(); c.restore()
s=skia.Surface(W,H); c=s.getCanvas()
if out=='still':
    o=skia.Surface(360*5,640)
    for n,i in enumerate((2,5,9,14,60)): frame(c,i); o.getCanvas().drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(n*360,0,360,640),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
    o.makeImageSnapshot().save(f'fi-{lang}-{xarxa}.jpg',skia.kJPEG,92); print(DUR)
else:
    n=int(DUR*48000); T=np.arange(n)/48000; rng=np.random.default_rng(1)
    hit=.55*np.sin(2*np.pi*(46*T+14*(1-np.exp(-T*18))))*np.exp(-T*3.2)*np.minimum(1,T/.004)+.10*rng.normal(size=n)*np.exp(-T*16)
    from scipy.signal import resample_poly
    v=resample_poly(veu,48000,sr) if sr!=48000 else veu; v=v/np.sqrt(np.mean(v[np.abs(v)>.02]**2))*.19; k=int(.35*48000); m=hit*.8; m[k:k+len(v)]+=v[:n-k]; m=np.tanh(m*1.05)*.72/.8; m[-4800:]*=np.linspace(1,0,4800)
    sf.write(out+'.wav',np.column_stack([m,m]),48000)
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','24','-i','-','-i',out+'.wav','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',out],stdin=subprocess.PIPE)
    for i in range(N): frame(c,i); ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait()
