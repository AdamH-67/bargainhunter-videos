import numpy as np,json,wave,subprocess
SR=48000;J=json.load(open('vo.json'));D=J['dur'];n=int(D*SR)+SR;rng=np.random.default_rng(2);L={l['id']:l for l in J['lines']};mus=np.zeros((2,n));fx=np.zeros((2,n))
raw=subprocess.run(f'ffmpeg -v error -i vo.wav -af highpass=f=75,equalizer=f=250:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.6 -ar {SR} -ac 1 -f f32le -'.split(),capture_output=True).stdout;v=np.zeros(n);r=np.frombuffer(raw,'f4');v[:len(r)]=r[:n]
T=lambda d:np.arange(int(d*SR))/SR
def add(b,t,x,g=1,pan=0):
    i=int(max(t,0)*SR);m=min(len(x),n-i)
    if m>0:b[0,i:i+m]+=x[:m]*g*(1-max(pan,0)*.6);b[1,i:i+m]+=x[:m]*g*(1+min(pan,0)*.6)
f=lambda m:440*2**((m-69)/12)
def piano(m,d=2.2,h=1):
    t=T(d);q=f(m);x=sum(a*np.sin(2*np.pi*q*k*(1+.0004*k*k)*t)*np.exp(-t*(1.3+k*.9)) for k,a in((1,1),(2,.42*h),(3,.16*h),(4,.07*h)));return x*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.1)
def pad(m,d):
    t=T(d);q=f(m);return sum(np.sin(2*np.pi*q*c*t+i) for i,c in enumerate((.998,1,1.003)))/3*np.minimum(1,t/.7)*np.minimum(1,(d-t)/.7)
def strg(m,d):
    t=T(d);q=f(m);vb=1+.003*np.sin(2*np.pi*5.2*t)*np.minimum(1,t);ph=2*np.pi*np.cumsum(q*vb)/SR;return sum(np.sin(ph*k)/k**1.5 for k in range(1,7))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.4)
def pluck(m,d=.5):
    t=T(d);return np.sin(2*np.pi*f(m)*t+1.5*np.sin(2*np.pi*f(m)*2*t)*np.exp(-t*18))*np.exp(-t*7)



TL=json.load(open('tl.json'));C=lambda i,k=0:[x for x in TL if x['id']==i][k]['s']
def brass(m_,d=.35):
    t=T(d);p_=2*np.pi*f(m_)*t;br=np.minimum(1,t/.05);return sum(np.sin(p_*k)*np.exp(-k*(.55-.25*br)) for k in range(1,9))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.08)
def kick():
    t=T(.2);return np.sin(2*np.pi*(52*t+4*(1-np.exp(-t*32))))*np.exp(-t*14)
def hat(d=.08):
    t=T(d);return np.diff(rng.standard_normal(len(t)),prepend=0)*np.exp(-t*50)
def clap():
    t=T(.16);return rng.standard_normal(len(t))*np.exp(-t*28)
def bass(m_,d=.3):
    t=T(d);p_=2*np.pi*f(m_)*t;return (np.sin(p_)+.35*np.sin(2*p_)+.15*np.sin(3*p_))*np.exp(-t*5)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.04)
CH=[(41,60,65,69),(38,57,62,65),(46,58,62,65),(48,58,64,67)]      # playful, F major
BL=[(38,57,62,65),(46,58,62,65),(43,58,62,67),(45,57,61,64)]      # ballad, D minor
def play(t0,t1,bpm,fn):
    bt=60/bpm;t=t0;i=0
    while t<t1-.05:
        fn(t,bt,i,t1);t+=4*bt;i+=1
def jaunty(t,bt,i,t1):
    c=CH[i%4]
    for k in range(4):
        if t+k*bt<t1:add(mus,t+k*bt,piano(c[0]+(0 if k%2==0 else 7),.5),.17,-.15)
        if t+(k+.5)*bt<t1:
            for m_ in c[1:]:add(mus,t+(k+.5)*bt,piano(m_,.28),.07,.15)
    for k,j in((0,3),(1.5,2),(2.5,3),(3.5,1)):
        if t+k*bt<t1:add(mus,t+k*bt,pluck(c[j]+12,.5),.07,.3)
def ballad(big):
    def g(t,bt,i,t1):
        c=BL[i%4]
        add(mus,t,piano(c[0],3),.2,-.15);add(mus,t,piano(c[0]-12,3),.1)
        for k,j in enumerate((1,2,3,2,1,2,3,2)):
            if t+k*bt/2<t1:add(mus,t+k*bt/2,piano(c[j]+(12 if k in(2,6) else 0),1.9),.1,.2)
        if big:
            for m_ in c[1:]:add(mus,t,strg(m_,4*bt+.3),.035,-.3);add(mus,t,strg(m_+12,4*bt+.3),.016,.4)
            add(mus,t,strg(c[0],4*bt+.3),.05)
            for k in(0,2):add(mus,t+k*bt,kick(),.2)
    return g
def fast(t,bt,i,t1):
    c=CH[i%4]
    for k in range(4):
        add(mus,t+k*bt,kick(),.22);add(mus,t+(k+.5)*bt,hat(),.06);add(mus,t+k*bt,bass(c[0],.3),.18);add(mus,t+(k+.5)*bt,piano(c[2]+12,.25),.08)
        if k%2:add(mus,t+k*bt,clap(),.06)
    for k,z in((0,0),(.75,0),(1.5,5),(2.5,3),(3,0)):
        for j in(1,2,3):add(mus,t+k*bt,brass(c[j]+12-(z>4)*2,.22),.045,(j-2)*.4)
def soul(t,bt,i,t1):
    c=BL[i%4]
    for k in range(4):
        add(mus,t+k*bt,kick() if k%2==0 else clap(),.2 if k%2==0 else .05);add(mus,t+k*bt,bass(c[0],.45),.18)
        for m_ in c[1:]:add(mus,t+k*bt+.02,pluck(m_+12,.8),.045)
def funk(t,bt,i,t1):
    c=BL[i%4]
    for k in range(4):
        add(mus,t+k*bt,kick(),.25);add(mus,t+k*bt,bass(c[0],.2),.2);add(mus,t+(k+.5)*bt,bass(c[0]+12,.18),.18);add(mus,t+(k+.5)*bt,hat(.14),.08)
        if k%2:add(mus,t+k*bt,clap(),.08)
        for z in(.25,.75):
            for m_ in c[1:]:add(mus,t+(k+z)*bt,pluck(m_+12,.14),.05,.3)
tm=C('title')
play(0.05,C('hook',1),100,jaunty);play(C('hate')+.9,C('no')+.1,108,jaunty);play(C('email'),C('watch')-.1,116,jaunty);play(C('watch'),C('learn')+.9,84,ballad(0))
play(C('good')+.1,C('fast')-.1,84,ballad(0));play(C('fast'),C('soul')-.02,138,fast);play(C('soul'),C('soul',1)-.02,92,soul);play(C('soul',1),C('ver')-.05,120,funk)
play(C('ver'),C('no1')-.1,116,jaunty);play(C('mad'),C('play')+.3,76,ballad(0));play(C('big'),C('last')-.1,80,ballad(1));play(C('last'),C('last',1)+1.9,104,jaunty)
mus=mus[:,:n]
cuts=[(C('hook',1),C('hate')+.9),(C('no')+.1,C('email')),(C('wrong')-.05,C('good')+.1),(C('soul')-.03,C('soul')),(C('no1')-.05,C('mad')),(C('play')+.35,C('big')),(C('last',1)+1.95,D+1)]
for a_,b_ in cuts:
    A,B=int(a_*SR),int(b_*SR);k=int(.1*SR);k=min(k,max(1,B-A));mus[:,A:A+k]*=np.linspace(1,0,k);mus[:,A+k:B]=0
for a_,b_,g_ in((C('fast'),C('ver')-.05,.8),(C('big'),C('last')-.1,.85)):mus[:,int(a_*SR):int(b_*SR)]*=g_
def whoosh(d=.3):
    t=T(d);z=rng.standard_normal(len(t));z=np.convolve(z,np.ones(14)/14,'same');return z*np.sin(np.pi*t/d)**2
def pop(q=500):
    t=T(.12);return np.sin(2*np.pi*(q*t+900*t*t*2))*np.exp(-t*35)
def thud():
    t=T(.35);return np.sin(2*np.pi*(50*t+9*(1-np.exp(-t*25))))*np.exp(-t*12)
def bell(m=84,d=1.3):
    t=T(d);return (np.sin(2*np.pi*f(m)*t)+.5*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*5))*np.exp(-t*4)
def buzz():
    t=T(.25);return np.sign(np.sin(2*np.pi*130*t))*np.exp(-t*8)*.5
def scrib(d=.8):
    t=T(d);z=np.diff(rng.standard_normal(len(t)),prepend=0);return z*(.3+.7*np.abs(np.sin(2*np.pi*5.5*t)))
def sizz(d=1.6):
    t=T(d);return np.diff(rng.standard_normal(len(t)),prepend=0)*(.5+.5*rng.random(len(t)))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.8)



for x in TL[1:]:add(fx,x['s']-.1,whoosh(.24),.045)
def crowdn(d):
    t=T(d);z=rng.standard_normal(len(t));z=np.convolve(z,np.ones(9)/9,'same');return z*(.7+.3*np.sin(2*np.pi*3*t))*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.5)
def clonk(t,ms,g=.2):
    for m_ in ms:add(fx,t,piano(m_,1.1,1.5),g/len(ms)**.5)
clonk(C('hook',1)+.02,(53,54,60,66),.3);clonk(C('hook',1)+.5,(57,58,63),.25);clonk(C('hook',1)+.95,(50,51,56,61),.3)
add(fx,C('hate')+.1,thud(),.4)
add(fx,C('no')+.18,thud(),.9);add(fx,C('no')+.2,buzz(),.09)
for k in range(9):add(fx,C('email')+.1+k*.13,pop(1300),.05);
for k in range(5):add(fx,C('email')+.15+k*.25,whoosh(.2),.1)
for k in range(14):add(fx,C('email',1)+k*.09,pop(420+k*22),.09,(k%5-2)/3)
add(fx,C('email',2),whoosh(1.0),.18);add(fx,C('fine')+.1,bell(86,1.3),.14);add(fx,C('fine')+.1,crowdn(1.1),.12)
def ring():
    t=T(.5);return (np.sin(2*np.pi*1400*t)+np.sin(2*np.pi*1750*t))*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*np.minimum(1,(.5-t)/.1)
add(fx,C('leave')+.4,bell(91,.7),.08);add(fx,C('leave',1),ring(),.06);add(fx,C('leave',1)+.62,ring(),.05)
w=C('wrong')
for k,ms in((0,(53,54,61)),(.32,(50,57,63,66)),(.62,(55,56)),(.85,(48,51,54,59))):clonk(w+k,ms,.24)
clonk(w+1.3,(50,57,60,65),.2)
add(fx,C('good')+1.05,bell(86,1.5),.1);add(fx,C('half'),scrib(1.0),.03);add(fx,C('half',1)+.1,bell(81,1),.07)
for k in range(24):add(fx,C('ver')+.1+k*.085,pop(420+k*30),.07)
add(fx,C('ver',1),thud(),.6);add(fx,C('no1')+.05,thud(),.5);add(fx,C('no2')+.05,thud(),.8)
def steam(d=.9):
    t=T(d);return np.diff(rng.standard_normal(len(t)),prepend=0)*np.sin(np.pi*t/d)
add(fx,C('mad')+.15,steam(),.035);add(fx,C('mad',1),steam(1.1),.04)
add(fx,C('play')+.25,pop(700),.2)
def tick():
    t=T(.03);return np.sin(2*np.pi*2100*t)*np.exp(-t*180)
q=C('quiet')+.35
while q<C('big')-.3:add(fx,q,tick(),.14);q+=.5
add(fx,C('big')+.3,whoosh(.4),.14);add(fx,C('big')+.62,thud(),.9);add(fx,C('big')+.65,bell(86,1.8),.14);add(fx,C('big',1),crowdn(2),.17)
for k in range(28):add(fx,C('big',2)+k*.045,pop(500+k*32),.07,(k%5-2)/3)
add(fx,C('give',1)+.3,whoosh(.35),.1);add(fx,C('give',1)+.72,thud(),.5)
z=C('last',1)+2.05;clonk(z,(53,54,60,66),.34)
# light room reverb on music
ir=rng.standard_normal((2,int(1.2*SR)))*np.exp(-np.arange(int(1.2*SR))/SR*5);N=1<<int(np.ceil(np.log2(n+ir.shape[1])));
def rev(b,g):
    w=np.fft.irfft(np.fft.rfft(b,N)*np.fft.rfft(ir,N),N)[:,:n];return b+w/np.sqrt((ir**2).sum(1,keepdims=True))*g
mus=rev(mus,.35);fx=rev(fx,.15)
env=np.sqrt(np.convolve(v**2,np.ones(SR//10)/(SR//10),'same'));env=np.convolve(np.minimum(1,env/.05),np.ones(SR//5)/(SR//5),'same');rms=lambda x:np.sqrt((x**2).mean())
V=v/rms(v[np.abs(v)>.01])*.16;mus*=.05/rms(mus);mus*=(1-.52*env);x=V+mus+fx*.8;e=int(D*SR);x=x[:,:e];k=int(1.1*SR);x[:,-k:]*=np.linspace(1,0,k)**1.3;x=np.tanh(x*1.25)/1.25
with wave.open('pre.wav','wb') as w:w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes())
subprocess.run('ffmpeg -v error -y -i pre.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 mix.wav'.split());print('music under voice dB',20*np.log10(rms(mus[0][:e][env[:e]>.8])/rms(V[:e][env[:e]>.8])))
