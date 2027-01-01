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
P1=pop_(1);P0=pop_(0)
play(.05,C('hook2')+.15,104,P1);play(C('day'),C('fr')-.05,76,sadp);play(C('fr'),C('walk')-.1,104,P0);play(C('walk'),C('aft')-.1,96,P0);play(C('aft'),C('snd',1)-.03,108,P1)
play(C('snd',1),C('gulp')-.05,168,waltz,3);play(C('keys')+.1,C('yep')-.05,92,lambda t,bt,i,t1:[add(mus,t+k*bt,piano(CH[i%4][j]+12,1.4),.16,.2) for k,j in((0,1),(.5,2),(1,3),(2,2),(3,1)) if t+k*bt<t1])
play(C('prob'),C('prob')+.55,108,P1);play(C('prob',1),C('pct')-.05,104,sneak);play(C('big'),C('cred',1)-.05,104,P1);play(C('cred',1),C('tat')-.1,160,waltz,3);play(C('tat'),C('ex')+.95,104,P0);play(C('last',1)+.35,D-.2,104,P1)
mus=mus[:,:n]
cuts=[(C('hook2')+.15,C('day')),(C('gulp')-.05,C('keys')),(C('yep')-.05,C('prob')),(C('prob')+.55,C('prob',1)),(C('pct')-.05,C('big')),(C('ex')+.98,C('last',1)+.34)]
for a_,b_ in cuts:
    A,B=int(a_*SR),int(b_*SR);k=int(.08*SR);k=min(k,max(1,B-A));mus[:,A:A+k]*=np.linspace(1,0,k);mus[:,A+k:B]=0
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
ching(C('hook')+.25,.09)
add(fx,C('hook2')+.15,scratch(),.13);add(fx,C('hook2')+.3,whoosh(1.0),.2);add(fx,C('hook2',1)+.1,pop(420),.2)
add(fx,C('day'),rainn(C('fr')-C('day')),.022);z=rng.standard_normal(int(1.3*SR));z=np.convolve(z,np.ones(220)/220,'same')*np.exp(-T(1.3)*2.6);add(fx,C('day')+.15,z,1.1)
add(fx,C('fr'),crowdn(1),.1);add(fx,C('fr',1)+.1,bell(91,1),.1);add(fx,C('fr',1)+.2,bell(86,1),.1)
for k,m_ in enumerate((100,103,98)):add(fx,C('ch')+.34+k*.02,bell(m_,1),.09)
for k in range(5):add(fx,C('ch',1)+.1+k*.13,cork(),.16,(k-2)/3)
for k in range(7):add(fx,C('buy',1)+.1+k*.1,bell((84,86,88,91,93,96,98)[k],.9),.08,(k-3)/4)
add(fx,C('walk',1)+.95,bell(88,1),.08);add(fx,C('aft'),scrib(.9),.03);add(fx,C('aft',1),crowdn(1.2),.13)
for k,q in enumerate((0,.45,.9,1.35)):add(fx,C('list')+q,pop(620+k*110),.16)
q=C('gulp')+.1
while q<C('keys')-.2:
    t_=T(.03);add(fx,q,np.sin(2*np.pi*2100*t_)*np.exp(-t_*180),.12);q+=.4
def gulp():
    t=T(.22);return np.sin(2*np.pi*np.cumsum(300-170*np.sin(np.pi*t/.22)+220*(t/.22)**3)/SR)*np.sin(np.pi*t/.22)
add(fx,C('gulp',1)+.28,gulp(),.45)
add(fx,C('yep')+.72,bell(91,1.3),.14);add(fx,C('prob')+.55,scratch(),.16);add(fx,C('prob',1)+.1,thud(),.4)
add(fx,C('pct')+.16,thud(),.9);z=line_=L['nine'];add(fx,C('nine')+L['nine']['d']*.5,thud(),1.1);add(fx,C('nine')+L['nine']['d']*.5+.02,buzz(),.07)
add(fx,C('ok')+.1,pop(380),.18);add(fx,C('big')+.25,whoosh(.3),.12);add(fx,C('big')+.45,thud(),.7);add(fx,C('big')+.45,crowdn(1.8),.17);ching(C('big')+.5)
for k in range(6):ching(C('cred')+.15+k*.28,.04)
add(fx,C('cred',1),thud(),.4);add(fx,C('cred',2)+.55,meow(),.1)
def tatt(d):
    t=T(d);return np.sign(np.sin(2*np.pi*118*t))*(.8+.2*np.sin(2*np.pi*9*t))*np.minimum(1,t/.06)*np.minimum(1,(d-t)/.1)
add(fx,C('tat')+.2,tatt(1.5),.018);add(fx,C('tat',1),tatt(1.3),.028)
add(fx,C('ex')+1.0,scratch(),.13)
add(fx,C('last')+.5,whoosh(.25),.14);add(fx,C('last')+.62,thud(),.8);add(fx,C('last')+.7,sizz(D-C('last')-.9),.035);add(fx,C('last',1)+.9,bell(88,1.4),.12)
# light room reverb on music
ir=rng.standard_normal((2,int(1.2*SR)))*np.exp(-np.arange(int(1.2*SR))/SR*5);N=1<<int(np.ceil(np.log2(n+ir.shape[1])));
def rev(b,g):
    w=np.fft.irfft(np.fft.rfft(b,N)*np.fft.rfft(ir,N),N)[:,:n];return b+w/np.sqrt((ir**2).sum(1,keepdims=True))*g
mus=rev(mus,.35);fx=rev(fx,.15)
env=np.sqrt(np.convolve(v**2,np.ones(SR//10)/(SR//10),'same'));env=np.convolve(np.minimum(1,env/.05),np.ones(SR//5)/(SR//5),'same');rms=lambda x:np.sqrt((x**2).mean())
V=v/rms(v[np.abs(v)>.01])*.16;mus*=.05/rms(mus);mus*=(1-.52*env);x=V+mus+fx*.8;e=int(D*SR);x=x[:,:e];k=int(1.1*SR);x[:,-k:]*=np.linspace(1,0,k)**1.3;x=np.tanh(x*1.25)/1.25
with wave.open('pre.wav','wb') as w:w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes())
subprocess.run('ffmpeg -v error -y -i pre.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 mix.wav'.split());print('music under voice dB',20*np.log10(rms(mus[0][:e][env[:e]>.8])/rms(V[:e][env[:e]>.8])))
