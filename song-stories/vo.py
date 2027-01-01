import sys,re,json,wave,numpy as np
if sys.argv[1]=='say':
    import sherpa_onnx as so
    m='../vo/dl/kokoro-multi-lang-v1_0/';k=so.OfflineTtsKokoroModelConfig(model=m+'model.onnx',voices=m+'voices.bin',tokens=m+'tokens.txt',data_dir=m+'espeak-ng-data',dict_dir=m+'dict',lexicon=m+'lexicon-us-en.txt')
    tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=k,num_threads=4)));out=[np.zeros(3600,'float32')];t=.15;L=[]
    for l in open('lines.txt'):
        i,s,g=l.strip().split('|');sp={'eggs':.88,'yest':.95,'maybe':.82,'asked':.93,'wish':.93,'emb':.93,'lost':.95}.get(i,1.04)
        a=tts.generate(s,sid=3,speed=sp);x=np.array(a.samples,'float32');e=np.where(np.abs(x)>.012)[0];x=x[max(0,e[0]-300):e[-1]+1200];x[-300:]*=np.linspace(1,0,300);d=len(x)/24000;L.append(dict(id=i,text=s,t=round(t,3),d=round(d,3)));n=int(float(g)*24000);out+=[x,np.zeros(n,'float32')];t+=d+n/24000
    x=np.concatenate(out);x=x/np.abs(x).max()*.9;w=wave.open('vo.wav','wb');w.setparams((1,2,24000,0,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes());json.dump(dict(dur=len(x)/24000,lines=L),open('vo.json','w'));print(len(x)/24000)
else:
    from faster_whisper import WhisperModel
    import subprocess;raw=subprocess.run('ffmpeg -v error -i vo.wav -ar 16000 -ac 1 -f f32le -'.split(),capture_output=True).stdout;x=np.frombuffer(raw,'float32');J=json.load(open('vo.json'));M=WhisperModel('base.en',compute_type='int8');bad=0
    for l in J['lines']:
        a=x[int(max(0,l['t']-.1)*16000):int((l['t']+l['d']+.1)*16000)];a=np.pad(a,(0,8000));s,_=M.transcribe(a,word_timestamps=True,language='en');ws=[w for q in s for w in q.words];tx=l['text'].split();ws=ws[:len(tx)]
        n=lambda z:re.sub(r'[^a-z0-9]','',z.lower());ok=len(ws)==len(tx)
        if not ok or any(n(a.word)!=n(b) for a,b in zip(ws,tx)):print(l['id'],'heard:',''.join(w.word for w in ws));bad+=1
        if ok:l['w']=[[b,round(l['t']-.1+a.start,2)] for a,b in zip(ws,tx)]
        else:
            tot=sum(len(b)+2 for b in tx);c=0;l['w']=[]
            for b in tx:l['w'].append([b,round(l['t']+l['d']*c/tot,2)]);c+=len(b)+2
    json.dump(J,open('vo.json','w'));print('mismatches',bad)
