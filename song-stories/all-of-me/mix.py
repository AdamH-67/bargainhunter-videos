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

CH=[(45,60,64,69),(41,60,65,69),(48,60,64,67),(43,59,62,67)]   # bright pop, A minor
SD=[(45,57,60,64),(41,57,60,65),(38,57,62,65),(40,56,59,64)]
WZ=[(48,60,64,67),(43,59,62,65),(45,60,64,69),(43,59,62,67)]
def play(t0,t1,bpm,fn,beats=4):
    bt=60/bpm;t=t0;i=0
    while t<t1-.05:
        fn(t,bt,i,t1);t+=beats*bt;i+=1
def sub(m_,d=.5):
    t=T(d);return np.sin(2*np.pi*f(m_)*t)*np.exp(-t*3.2)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.05)
def pop_(full):
    def g(t,bt,i,t1):
        c=CH[i%4];ok=lambda k:t+k*bt<t1
        for k,j,o in((0,3,12),(.5,2,12),(1,1,24),(1.75,3,12),(2.5,2,12),(3,1,24),(3.5,3,12)):
            if ok(k):add(mus,t+k*bt,pluck(c[j]+o,.5),.1,(j-2)*.4)
        for k in(0,1.5,2.75):
            if ok(k):add(mus,t+k*bt,sub(c[0]-(0 if c[0]<44 else 0),.55),.26)
        for k in(0,1.5,2.75):
            if ok(k):add(mus,t+k*bt,kick(),.26)
        for k in(1,3):
            if ok(k):add(mus,t+k*bt,clap(),.085)
        for k in range(8):
            if ok(k/2):add(mus,t+k*bt/2,hat(),.05,.2)
        if full:
            for k in range(6):
                if ok(3+k/6):add(mus,t+(3+k/6)*bt,hat(.05),.045,-.3)
            for m_ in c[1:]:add(mus,t,pad(m_+12,4*bt+.3),.028)
    return g
def sadp(t,bt,i,t1):
    c=SD[i%4];add(mus,t,piano(c[0]-12,3),.16);add(mus,t,piano(c[0],3),.16,-.2)
    for k,j in enumerate((1,2,3,2)):
        if t+k*bt<t1:add(mus,t+k*bt,piano(c[j]+12,2),.1,.2)
def waltz(t,bt,i,t1):
    c=WZ[i%4];add(mus,t,bass(c[0],.4),.22)
    for k in(1,2):
        for m_ in c[1:]:add(mus,t+k*bt,strg(m_,.3),.03,.2)
    for k,j in((0,3),(1,1),(2,2)):add(mus,t+k*bt,pluck(c[j]+24,.5),.07,-.3)
    add(mus,t,strg(c[3]+12,3*bt),.035,-.2)
def sneak(t,bt,i,t1):
    c=SD[i%4]
    for k in range(4):
        if t+k*bt<t1:add(mus,t+k*bt,pluck(c[0]+(0 if k%2==0 else 7),.3),.15);add(mus,t+(k+.5)*bt,hat(.05),.03)
    for k,j in((1.5,1),(2.5,3)):
        if t+k*bt<t1:add(mus,t+k*bt,pluck(c[j]+12,.25),.08,.3)

def bell(m=84,d=1.3):
    t=T(d);return (np.sin(2*np.pi*f(m)*t)+.5*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*5))*np.exp(-t*4)
GL=[(43,59,62,67),(40,59,64,67),(48,60,64,67),(38,57,62,66)]      # warm piano, G major
def soft(big):
    def g(t,bt,i,t1):
        c=GL[i%4];ok=lambda k:t+k*bt<t1
        add(mus,t,piano(c[0],3),.2,-.15);add(mus,t,piano(c[0]-12,3),.1)
        for k,j in enumerate((1,3,2,3,1,3,2,3)):
            if ok(k/2):add(mus,t+k*bt/2,piano(c[j]+(12 if k in(3,7) else 0),1.9),.1,.2)
        if big:
            for m_ in c[1:]:add(mus,t,strg(m_,4*bt+.3),.032,-.3);add(mus,t,strg(m_+12,4*bt+.3),.014,.4)
            add(mus,t,strg(c[0],4*bt+.3),.045)
            for k in(0,2):
                if ok(k):add(mus,t+k*bt,kick(),.2)
    return g
def groove(t,bt,i,t1):
    c=GL[i%4];ok=lambda k:t+k*bt<t1
    for k in range(4):
        if ok(k):add(mus,t+k*bt,kick() if k%2==0 else clap(),.22 if k%2==0 else .06);add(mus,t+k*bt,bass(c[0],.4),.17)
        if ok(k+.5):
            add(mus,t+(k+.5)*bt,hat(),.05)
            for m_ in c[1:]:add(mus,t+(k+.5)*bt,piano(m_+12,.3),.05,.2)
    for k,j in((0,3),(1.5,2),(2.5,1),(3.5,3)):
        if ok(k):add(mus,t+k*bt,pluck(c[j]+12,.5),.07,-.3)
def sunny(t,bt,i,t1):
    c=CH[(i+1)%4];ok=lambda k:t+k*bt<t1
    for k in range(4):
        if ok(k):add(mus,t+k*bt,kick(),.2);add(mus,t+k*bt,bass(c[0],.25),.18)
        if ok(k+.5):
            add(mus,t+(k+.5)*bt,clap(),.07)
            for m_ in c[1:]:add(mus,t+(k+.5)*bt,brass(m_+12,.14),.05)
def organ(t,bt,i,t1):
    c=GL[i%4]
    for m_ in c[1:]:
        q=T(4*bt);add(mus,t,sum(np.sin(2*np.pi*f(m_+o)*q)*w_ for o,w_ in((0,1),(12,.5),(19,.25)))*np.minimum(1,q/.04)*np.minimum(1,(4*bt-q)/.1),.045)
    for k,j in((0,3),(1,2),(2,3),(3,1)):
        if t+k*bt<t1:add(mus,t+k*bt,bell(c[j]+12,1.2),.06,.3)
play(.05,C('hook2')+.2,92,organ);play(C('meet'),C('real',1)-.02,100,groove);play(C('real',1),C('tour')-.05,84,soft(0));play(C('tour'),C('dump')+1.0,76,sadp)
play(C('back',1),C('mail')-.1,84,soft(0));play(C('mail'),C('seat')-.1,92,groove);play(C('seat'),C('done')+1.5,104,groove);play(C('cry'),C('ital')-.1,72,soft(0));play(C('ital'),C('happy')-.1,84,soft(1))
play(C('happy'),C('happy',2)-.02,76,sadp);play(C('happy',2),C('one')-.1,160,sunny);play(C('one')+.55,C('last')-.1,92,soft(1));play(C('last',1)+1.5,D-.1,84,soft(1))
mus=mus[:,:n]
cuts=[(C('hook2')+.2,C('meet')),(C('dump')+1.0,C('back',1)),(C('happy',2)-.03,C('happy',2)),(C('one')-.08,C('one')+.55),(C('last')-.08,C('last',1)+1.5)]
for a_,b_ in cuts:
    A,B=int(a_*SR),int(b_*SR);k=int(.08*SR);k=min(k,max(1,B-A));mus[:,A:A+k]*=np.linspace(1,0,k);mus[:,A+k:B]=0
def whoosh(d=.3):
    t=T(d);z=rng.standard_normal(len(t));z=np.convolve(z,np.ones(14)/14,'same');return z*np.sin(np.pi*t/d)**2
def pop(q=500):
    t=T(.12);return np.sin(2*np.pi*(q*t+900*t*t*2))*np.exp(-t*35)
def thud():
    t=T(.35);return np.sin(2*np.pi*(50*t+9*(1-np.exp(-t*25))))*np.exp(-t*12)
def buzz():
    t=T(.25);return np.sign(np.sin(2*np.pi*130*t))*np.exp(-t*8)*.5
def scrib(d=.8):
    t=T(d);z=np.diff(rng.standard_normal(len(t)),prepend=0);return z*(.3+.7*np.abs(np.sin(2*np.pi*5.5*t)))
def sizz(d=1.6):
    t=T(d);return np.diff(rng.standard_normal(len(t)),prepend=0)*(.5+.5*rng.random(len(t)))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.8)



for x in TL[1:]:add(fx,x['s']-.1,whoosh(.24),.045)
def crowdn(d):
    t=T(d);z=rng.standard_normal(len(t));z=np.convolve(z,np.ones(9)/9,'same');return z*(.7+.3*np.sin(2*np.pi*3*t))*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.5)

def scratch():
    t=T(.35);q=300+900*np.abs(np.sin(2*np.pi*3.2*t));p_=2*np.pi*np.cumsum(q)/SR;return (np.sign(np.sin(p_))*.3+rng.standard_normal(len(t))*.5)*np.exp(-t*6)
def rainn(d):
    t=T(d);z=np.diff(rng.standard_normal(len(t)),prepend=0);return z*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.3)
def meow():
    t=T(.55);u=t/.55;q=520+380*np.sin(np.pi*u**.8);p_=2*np.pi*np.cumsum(q*(1+.01*np.sin(2*np.pi*7*t)))/SR;return sum(np.sin(p_*k)*w_ for k,w_ in((1,1),(2,.6),(3,.35),(4,.15)))*np.sin(np.pi*u)**.7
def ching(t,g=.14):
    add(fx,t,bell(96,.9),g);add(fx,t+.07,bell(100,1.1),g)
def cork():
    t=T(.14);return np.sin(2*np.pi*(260*t+1400*t*t))*np.exp(-t*30)+rng.standard_normal(len(t))*np.exp(-t*60)*.4

def crack():
    t=T(.25);return rng.standard_normal(len(t))*np.exp(-t*45)+np.sin(2*np.pi*(180*t-200*t*t))*np.exp(-t*16)*.6
ching(C('hook')+.2,.08);add(fx,C('hook'),crowdn(1.6),.1);add(fx,C('hook2')+.2,scratch(),.13);add(fx,C('hook2',1)+.15,pop(380),.2)
add(fx,C('meet')+.36,thud(),.5);add(fx,C('meet')+.36,clap(),.35);add(fx,C('meet',1)+.5,pop(420),.16);add(fx,C('cast',1)+.5,bell(91,1.2),.12);add(fx,C('real',1)+.1,bell(86,1.3),.1)
z=rng.standard_normal(int(1.5*SR));z=np.convolve(z,np.ones(90)/90,'same')*np.sin(np.pi*T(1.5)/1.5);add(fx,C('tour'),z,.35)
def sniff():
    t=T(.25);return np.diff(rng.standard_normal(len(t)),prepend=0)*np.sin(np.pi*t/.25)**2
for k in(.5,.8):add(fx,C('tour',1)+k,sniff(),.07)
add(fx,C('dump')+1.0,crack(),.4);add(fx,C('no')+.62,thud(),1.0);add(fx,C('no')+.64,buzz(),.07)
q=C('back')+.1
while q<C('back',1)-.1:
    t_=T(.03);add(fx,q,np.sin(2*np.pi*2100*t_)*np.exp(-t_*180),.12);q+=.4
for k in range(8):add(fx,C('back',1)+.05+k*.13,pop(900+k*50),.05)
for k in range(12):add(fx,C('mail')+.1+k*.13,pop(1300+(k%3)*90),.045)
add(fx,C('mail',1)+.05,bell(88,.8),.13);add(fx,C('mail',1)+.15,bell(93,.9),.1)
for k in range(3):add(fx,C('idea',1)+k*.32,scrib(.25),.05);add(fx,C('idea',1)+k*.32,pop(520+k*120),.1)
for k in range(5):add(fx,C('seat',1)+k/1.7,whoosh(.28),.13)
add(fx,C('done')+.1,bell(86,1.4),.14);add(fx,C('done'),crowdn(1.1),.12)
for k in(.3,.75):add(fx,C('cry',1)+k,sniff(),.06)
add(fx,C('wed')+.75,bell(91,1.5),.1)
for k,m_ in enumerate((79,76,79,72)):add(fx,C('ital')+.05+k*.32,bell(m_,2),.07)
add(fx,C('ital'),crowdn(1.6),.14)
for k in range(10):add(fx,C('ital',1)+.1+k*.11,pop(1500),.03)
add(fx,C('happy')+.1,whoosh(.25),.1);add(fx,C('happy')+.3,thud(),.5)
for k in range(6):add(fx,C('happy',1)+k*.2,pop(520-k*40),.16)
for k in range(9):add(fx,C('one')+.05+k*.055,kick(),.12+.02*k)
add(fx,C('one')+.62,thud(),.9);add(fx,C('one')+.62,bell(86,1.8),.15);add(fx,C('one')+.62,crowdn(1.8),.19)
for k in range(30):add(fx,C('big')+k*.055,pop(500+k*32),.06,(k%5-2)/3)
add(fx,C('last',1)+1.5,bell(91,1.6),.11)
# light room reverb on music
ir=rng.standard_normal((2,int(1.2*SR)))*np.exp(-np.arange(int(1.2*SR))/SR*5);N=1<<int(np.ceil(np.log2(n+ir.shape[1])));
def rev(b,g):
    w=np.fft.irfft(np.fft.rfft(b,N)*np.fft.rfft(ir,N),N)[:,:n];return b+w/np.sqrt((ir**2).sum(1,keepdims=True))*g
mus=rev(mus,.35);fx=rev(fx,.15)
env=np.sqrt(np.convolve(v**2,np.ones(SR//10)/(SR//10),'same'));env=np.convolve(np.minimum(1,env/.05),np.ones(SR//5)/(SR//5),'same');rms=lambda x:np.sqrt((x**2).mean())
V=v/rms(v[np.abs(v)>.01])*.16;mus*=.05/rms(mus);mus*=(1-.52*env);x=V+mus+fx*.8;e=int(D*SR);x=x[:,:e];k=int(1.1*SR);x[:,-k:]*=np.linspace(1,0,k)**1.3;x=np.tanh(x*1.25)/1.25
with wave.open('pre.wav','wb') as w:w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes())
subprocess.run('ffmpeg -v error -y -i pre.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 mix.wav'.split());print('music under voice dB',20*np.log10(rms(mus[0][:e][env[:e]>.8])/rms(V[:e][env[:e]>.8])))
