import json,numpy as np,soundfile as sf,subprocess
SR=24000; tl=json.load(open('timeline.json')); sf_=json.load(open('audio/sfx_times.json'))
import sys; sys.path.insert(0,'/home/claude/tts')
TON={'warm':0.0,'bright':1.0,'clear':0.5,'calm':-1.0,'serious':0.0}
N=int((tl['total']+0.5)*SR); out=np.zeros(N,np.float32)
for l in tl['lines']:
    a,_=sf.read(f"audio/{l['id']}.wav"); a=a.astype(np.float32)
    rms=np.sqrt(np.mean(a**2))+1e-9; a=a*(0.08/rms)*10**(TON[l['tone']]/20)
    i=int(l['start']*SR); out[i:i+len(a)]+=a[:N-i]
rng=np.random.default_rng(1)
def click(t):
    n=int(0.05*SR); x=np.arange(n)/SR; s=(rng.standard_normal(n)*np.exp(-x*220)*0.5+np.sin(2*np.pi*1800*x)*np.exp(-x*160)*0.35)
    s=s.astype(np.float32)*0.18; i=int(t*SR); out[i:i+n]+=s[:N-i]
def key(t):
    n=int(0.03*SR); x=np.arange(n)/SR; s=(rng.standard_normal(n)*np.exp(-x*400)*0.6+np.sin(2*np.pi*(1100+rng.integers(-150,150))*x)*np.exp(-x*300)*0.3)
    s=s.astype(np.float32)*0.10; i=int(t*SR); out[i:i+n]+=s[:N-i]
for t in sf_['clicks']: click(t)
for t in sf_['keys']: key(t)
sf.write('audio/mix_raw.wav',out,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio/mix_raw.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=9','-ar','48000','audio/mix.wav'],check=True)
print('mixed')
