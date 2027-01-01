# choose the best take per line (words right first, then liveliest pitch), build vo.wav + vo.json with word times
import sys,re,json,wave,glob,difflib,numpy as np
from faster_whisper import WhisperModel
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768,w.getframerate()
p=sys.argv[1];M=WhisperModel('base.en',compute_type='int8',cpu_threads=2);SR=24000
N={'41':'forty one','40':'forty','20':'twenty','10':'ten','12':'twelve','9':'nine','3':'three','1':'one'}
def norm(s):
    s=s.lower().replace('-',' ');s=re.sub(r'\d+',lambda m:N.get(m[0],m[0]),s);return re.sub(r"[^a-z ]",'',s).split()
def pitch(y):
    r=[]
    for k in range(0,len(y)-1200,600):
        f=y[k:k+1200]
        if f.std()<.02:continue
        a=np.correlate(f,f,'full')[1199:];q=60+a[60:340].argmax()
        if a[q]>.5*a[0]:r.append(12*np.log2(SR/q/100))
    return np.std(r) if len(r)>4 else 0
import os
from types import SimpleNamespace as NS
CF=f'cache{p}.json';CA=json.load(open(CF)) if os.path.exists(CF) else {}
def words(f,x16):
    if f not in CA:
        seg,_=M.transcribe(np.pad(x16,(1600,8000)),language='en',word_timestamps=True,beam_size=1,condition_on_previous_text=False);CA[f]=[[w.word,w.start,w.end] for q in seg for w in q.words];json.dump(CA,open(CF,'w'),default=float)
    return [NS(word=a,start=b,end=c) for a,b,c in CA[f]]
res={};t=.7;out=[np.zeros(int(.7*SR),'f4')];L=[]
for l in open(f'../light{p}/lines.txt'):
    i,who,s,g,_=l.strip().split('|');best=None
    for f in sorted(glob.glob(f'tk{p}/{i}_*.wav')):
        x,sr=rd(f);assert sr==SR;e=np.where(np.abs(x)>.02*np.abs(x).max())[0];x=x[max(0,e[0]-900):e[-1]+2600].copy();x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200)
        x16=np.interp(np.arange(0,len(x),1.5),np.arange(len(x)),x).astype('f4');ws=words(f,x16);h=''.join(w.word for w in ws)
        a,b=norm(s),norm(h);acc=difflib.SequenceMatcher(None,a,b).ratio();d=len(x)/SR;rate=len(s)/d;sc=acc*10+min(pitch(x),5)*.25-(max(0,9-rate)+max(0,rate-20))*.4
        if best is None or sc>best[0]:best=(sc,f,x,ws,h,acc,rate)
    sc,f,x,ws,h,acc,rate=best
    if acc<.999:print('CHECK',i,round(acc,2),h)
    x=x*.085/np.sqrt((x[np.abs(x)>.01]**2).mean());pk=np.abs(x).max();x=np.tanh(x*1.1)/1.1 if pk>.6 else x
    if who=='P':
        F=np.fft.rfft(x);hz=np.fft.rfftfreq(len(x),1/SR);F*=1/(1+(330/np.maximum(hz,1))**6)/(1+(hz/3300)**8);x=(np.tanh(np.fft.irfft(F,len(x))*7)*.13).astype('f4')
    d=len(x)/SR;tx=s.split();e=dict(id=i,who=who,text=s,t=round(t,3),d=round(d,3))
    if len(ws)==len(tx):e['w']=[[b,round(t+max(0,a.start-.1),2)] for a,b in zip(ws,tx)]
    else:
        c=np.cumsum([0]+[len(b)+1+(4 if b[-1] in '.,?' else 0) for b in tx]);s0=ws[0].start-.1 if ws else 0;e1=ws[-1].end-.1 if ws else d;e['w']=[[b,round(t+s0+(e1-s0)*c[k]/c[-1],2)] for k,b in enumerate(tx)]
    L.append(e);print(i,f[-5],round(d,2),round(rate,1),end=' | ');n=int(float(g)*SR*(1 if float(g)>2 else .8));out+=[x,np.zeros(n,'f4')];t+=d+n/SR
x=np.concatenate(out);x=x/np.abs(x).max()*.9;w=wave.open(f'../light{p}/vo.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes());E_=np.array([np.sqrt((x[k:k+2000]**2).mean()) for k in range(0,len(x),2000)]);E_=np.minimum(1,E_/np.percentile(E_[E_>.01],88));json.dump(dict(dur=len(x)/SR,env=[round(float(v),2) for v in E_],lines=L),open(f'../light{p}/vo.json','w'));print('\nTOTAL',len(x)/SR)
