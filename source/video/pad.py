import numpy as np, soundfile as sf, sys
total=float(sys.argv[1]); out=sys.argv[2]; msr=48000; n=int(total*msr); t=np.arange(n)/msr
hz=lambda m:440*2**((m-69)/12)
chords=[[48,52,55,59,64],[45,52,55,60,64],[41,48,52,57,64],[43,50,55,59,62]]
pad=np.zeros(n); seg=4.0
for ci in range(int(total/seg)+2):
    ch=chords[ci%4]; t0=ci*seg-0.8; t1=t0+seg+1.6; i0=max(0,int(t0*msr)); i1=min(n,int(t1*msr))
    if i0>=i1: continue
    tt=t[i0:i1]; env=np.clip((tt-t0)/1.2,0,1)*np.clip((t1-tt)/1.2,0,1); env=env*env*(3-2*env)
    sig=sum(np.sin(2*np.pi*hz(m)*tt)+0.6*np.sin(2*np.pi*hz(m)*1.003*tt+1)+0.15*np.sin(4*np.pi*hz(m)*tt) for m in ch)
    pad[i0:i1]+=sig*env
from scipy.signal import lfilter
pad=lfilter([0.08],[1,-0.92],pad); pad/=np.max(np.abs(pad))
pad*=np.clip(t/2,0,1)*np.clip((total-t)/3,0,1); sf.write(out,pad.astype(np.float32),msr)
