import numpy as np,soundfile as sf,sherpa_onnx as so,difflib,re
from scipy.signal import resample_poly
from gen import load
T=load('super'); nz=lambda s:re.sub(r'[^\w ]','',s.lower()).strip()
X={'yt-es':'El vídeo completo está en YouTube, en Altitud Negativa.','yt-en':'The full video is on YouTube, on Negative Altitude.','sh-es':'El vídeo completo está en nuestro canal, Altitud Negativa.','sh-en':'The full video is on our channel, Negative Altitude.'}
W='sherpa-onnx-whisper-small/small-'
for l in ('es','en'):
    R=so.OfflineRecognizer.from_whisper(W+'encoder.int8.onnx',W+'decoder.int8.onnx',W+'tokens.txt',language=l,num_threads=4)
    for k in ('yt-'+l,'sh-'+l):
        best=None
        for tr in range(4):
            g=so.GenerationConfig(); g.sid=1; g.speed=1.; g.num_steps=16+4*tr; g.extra={'lang':l}
            r=T.generate(X[k],g); a=np.array(r.samples); sr=r.sample_rate; q=np.flatnonzero(np.abs(a)>.024*np.abs(a).max()); a=a[max(0,q[0]-int(.02*sr)):q[-1]+int(.1*sr)]
            s=R.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(4000),resample_poly(a,160,sr//100),np.zeros(8000)]).astype('float32')); R.decode_stream(s); t=s.result.text
            m=difflib.SequenceMatcher(None,nz(X[k]),nz(t)).ratio()
            if best is None or m>best[0]: best=(m,len(a)/sr,t); sf.write(f'/tmp/s/{k}.wav',a,sr)
            if m>.98: break
        print(k,best,flush=True)
