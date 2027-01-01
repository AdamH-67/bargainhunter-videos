# narrator = Kokoro preset "af_heart"; Jack = bm_george; Mia = bf_emma; nurse = bf_isabella. All synthetic presets.
import sys,re,json,wave,numpy as np
SID=dict(N=3,J=26,M=21,K=22,P=22)
if sys.argv[1]=='say':
    import sherpa_onnx as so
    m='../vo/dl/kokoro-multi-lang-v1_0/'
    def mk(lx):return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=m+'model.onnx',voices=m+'voices.bin',tokens=m+'tokens.txt',data_dir=m+'espeak-ng-data',dict_dir=m+'dict',lexicon=m+lx),num_threads=4)))
    US=mk('lexicon-us-en.txt');GB=mk('lexicon-gb-en.txt');t=.7;out=[np.zeros(int(.7*24000),'float32')];L=[]
    for l in open('lines.txt'):
        i,who,s,g,sp=l.strip().split('|');a=(US if who=='N' else GB).generate(s,sid=SID[who],speed=float(sp));x=np.array(a.samples,'float32');e=np.where(np.abs(x)>.012)[0];x=x[max(0,e[0]-300):e[-1]+1200];x[-300:]*=np.linspace(1,0,300)
        x*=.09/np.sqrt((x[np.abs(x)>.01]**2).mean())
        if who=='P':
            F=np.fft.rfft(x);h=np.fft.rfftfreq(len(x),1/24000);F*=1/(1+(380/np.maximum(h,1))**6)/(1+(h/3100)**8);x=np.tanh(np.fft.irfft(F,len(x)).astype('float32')*9)*.11
        d=len(x)/24000;L.append(dict(id=i,who=who,text=s,t=round(t,3),d=round(d,3)));n=int(float(g)*24000);out+=[x,np.zeros(n,'float32')];t+=d+n/24000
    x=np.concatenate(out);x=x/np.abs(x).max()*.9;w=wave.open('vo.wav','wb');w.setparams((1,2,24000,0,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes());json.dump(dict(dur=len(x)/24000,lines=L),open('vo.json','w'));print(len(x)/24000)
else:
    from faster_whisper import WhisperModel
    import subprocess;raw=subprocess.run('ffmpeg -v error -i vo.wav -ar 16000 -ac 1 -f f32le -'.split(),capture_output=True).stdout;x=np.frombuffer(raw,'float32');J=json.load(open('vo.json'));M=WhisperModel('base.en',compute_type='int8')
    for l in J['lines']:
        a=np.pad(x[int(max(0,l['t']-.1)*16000):int((l['t']+l['d']+.1)*16000)],(0,8000));s,_=M.transcribe(a,word_timestamps=True,language='en');ws=[w for q in s for w in q.words];tx=l['text'].split()
        n=lambda z:re.sub(r'[^a-z0-9]','',z.lower())
        if [n(w.word) for w in ws]!=[n(b) for b in tx]:print(l['id'],'heard:',''.join(w.word for w in ws))
        if len(ws)==len(tx):l['w']=[[b,round(max(l['t'],l['t']-.1+a_.start),2)] for a_,b in zip(ws,tx)]
        else:
            c=np.cumsum([0]+[len(b)+1+(4 if b[-1] in '.,?' else 0) for b in tx]);l['w']=[[b,round(l['t']+l['d']*c[k]/c[-1],2)] for k,b in enumerate(tx)]
    json.dump(J,open('vo.json','w'))
