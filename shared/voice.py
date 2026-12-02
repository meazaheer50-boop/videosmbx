"""Free expressive TTS on Kokoro: tone (voice blend), pace, pitch, emphasis, pauses.
Script markup:  *word*  = emphasis (lengthened stressed vowel, neighbours de-stressed, slight lift)
                [p:0.4] = pause of 0.4 s inside a line
"""
import re, numpy as np, soundfile as sf, subprocess, tempfile, os
from kokoro_onnx import Kokoro
K = Kokoro(os.path.join(os.path.dirname(__file__),'kokoro-v1.0.onnx'), os.path.join(os.path.dirname(__file__),'voices-v1.0.bin'))
SR = 24000
VOICE = 'af_heart'     # ONE voice for everything; tone = prosody only
TONES = {   # pitch (semitones), speed factor, gain (dB)
  'warm':    (0.0, 1.00, 0.0),
  'bright':  (0.5, 1.03, 1.0),
  'clear':   (0.0, 0.98, 0.5),
  'calm':    (-0.3, 0.95, -1.0),
  'serious': (-0.7, 0.92, 0.0),
}
def style(tone=None):
    return K.get_voice_style(VOICE)
VOW = 'aeiouɑɐɒæəɘɚɛɜɝɞɪɨʊʉʌɔoʏøœɤɯyɵ'
def emph_word(ph):
    # lengthen the vowel right after the primary stress mark
    i = ph.find('ˈ')
    if i<0: ph='ˈ'+ph; i=0
    j=i+1
    while j<len(ph) and ph[j] not in VOW: j+=1
    while j<len(ph) and ph[j] in VOW+'ː': j+=1
    if 'ː' not in ph[i:j]: ph=ph[:j]+'ː'+ph[j:]
    return ph
def line_phonemes(text):
    """phoneme string per part; *word* emphasised via whole-sentence phonemes + word index"""
    parts=[]
    for seg in re.split(r'(\[p:[0-9.]+\])', text):
        m=re.match(r'\[p:([0-9.]+)\]',seg)
        if m: parts.append(('pause',float(m.group(1)))); continue
        if not seg.strip(): continue
        words=seg.split(); emph=[]; on=False
        for i,w in enumerate(words):
            c=w.strip('.,!?;:')
            if c.startswith('*'): on=True
            if on: emph.append(i)
            if c.endswith('*'): on=False
        plain=seg.replace('*','')
        ph=K.tokenizer.phonemize(plain,'en-us').strip()
        pw=ph.split(' ')
        if emph and len(pw)==len(words):
            for i in emph:
                pw[i]=emph_word(pw[i])
                if i>0 and 'ˈ' in pw[i-1] and pw[i-1].count('ˈ')==1 and len(pw[i-1])<6: pw[i-1]=pw[i-1].replace('ˈ','ˌ')
        elif emph: print('  [emphasis skipped, word count mismatch]', plain)
        parts.append(('ph',' '.join(pw)))
    return parts
def pitch_shift(a, semis):
    if abs(semis)<0.01: return a
    with tempfile.TemporaryDirectory() as d:
        sf.write(d+'/i.wav',a,SR)
        subprocess.run(['ffmpeg','-v','error','-y','-i',d+'/i.wav','-af',f'rubberband=pitch={2**(semis/12):.5f}:formant=preserved',d+'/o.wav'],check=True)
        b,_=sf.read(d+'/o.wav'); return b.astype(np.float32)
def say(text, tone='warm', speed=1.0, pitch=0.0, gain_db=0.0):
    tp,ts,tg=TONES.get(tone,TONES['warm']); pitch+=tp; speed*=ts; gain_db+=tg
    st=style(); chunks=[]
    for kind,v in line_phonemes(text):
        if kind=='pause': chunks.append(np.zeros(int(v*SR),np.float32)); continue
        a,_=K.create(v, voice=st, speed=speed, is_phonemes=True)
        chunks.append(a)
    a=np.concatenate(chunks); a=pitch_shift(a,pitch)
    return a*(10**(gain_db/20))
