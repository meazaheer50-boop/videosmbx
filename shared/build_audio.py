import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/tts')
import voice
S=json.load(open('script.json')); durs={}
for l in S:
    a=voice.say(l['text'],l['tone']); a=a.astype(np.float32)
    sf.write(f"audio/{l['id']}.wav",a,voice.SR); durs[l['id']]=len(a)/voice.SR
    print(l['id'],round(durs[l['id']],2),flush=True)
json.dump(durs,open('audio/durs.json','w'))
pre={'cname':0.35,'apply1':0.45,'done':0.15}
t=3.2; lines=[]
for i,l in enumerate(S):
    if l['id']=='why': t+=0.9
    t+=pre.get(l['id'],0)
    lines.append({'id':l['id'],'scene':l['scene'],'start':round(t,3),'dur':round(durs[l['id']],3),'text':l['text'],'tone':l['tone']})
    t+=durs[l['id']]+l['after']
json.dump({'lines':lines,'total':round(t+0.8,2)},open('timeline.json','w'),indent=1)
print('total',round(t+0.8,1))
