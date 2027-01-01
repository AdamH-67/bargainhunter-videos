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
bt=60/92;bar=4*bt
warm=[(48,64,67,71),(45,64,67,72),(41,64,69,72),(43,62,67,71)];sad=[(45,60,64,71),(41,60,64,69),(48,60,64,67),(43,59,62,69)]
t=0;i=0
stops=[(L['eggs']['t']-.5,L['eggs']['t']+.1),(L['yest']['t']-.45,L['yest']['t']+.1),(L['emb']['t']+.9,L['wish']['t']+.2)]
while t<D:
    S=t>L['lost']['t']-.6;sneak=L['month']['t']-.3<t<L['words']['t']-.5;film=L['break']['t']-.3<t<L['portugal']['t']-.4;big=L['studio']['t']-1<t<L['mum']['t']-.4
    c=(sad if S else warm)[i%4];g=.5 if S else .6
    add(mus,t,piano(c[0],3,.7),.24*g,-.2)
    if S:
        for k,j in enumerate((1,2,3,2)):add(mus,t+k*bt,piano(c[j]+(12 if k==2 else 0),2.6,.5),.15,.2)
        for m in c[1:]:add(mus,t,pad(m,bar+.6),.035)
        add(mus,t,strg(c[1]+12 if i%2 else c[2],bar+.3),.018,.3)
    else:
        for k,j in enumerate((1,2,3,2,1,3,2,3)):add(mus,t+k*bt/2,piano(c[j]+(12 if k==5 else 0),1.3,.6),.1,.25)
        for m in c[1:]:add(mus,t,pad(m,bar+.5),.02)
    if sneak or film:
        for k in range(8):add(mus,t+k*bt/2,pluck(c[1+k%3]+12,.3),.06,-.3)
    if film or big or sneak:
        for k in range(4):
            x=T(.12);add(mus,t+k*bt,np.sin(2*np.pi*(55+70*np.exp(-x*50))*x)*np.exp(-x*28),.3 if k%2==0 else 0);z=rng.standard_normal(len(T(.05)))*np.exp(-T(.05)*80);add(mus,t+(k+.5)*bt,np.diff(z,prepend=0),.035,.2)
    if big:
        for m in(c[1],c[2],c[3]):add(mus,t,strg(m,bar+.2),.03,(m%3-1)*.5)
    t+=bar;i+=1
mus=mus[:,:n]
for a,b in stops:
    A,B=int(a*SR),int(b*SR);k=int(.12*SR);mus[:,A:A+k]*=np.linspace(1,0,k);mus[:,A+k:B]=0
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
TL=json.load(open('tl.json'));C=lambda i,k=0:[x for x in TL if x['id']==i][k]['s']
for x in TL[1:]:add(fx,x['s']-.1,whoosh(.24),.05)
add(fx,.0,bell(79),.1);add(fx,.25,bell(86),.07);add(fx,C('wake')+.35,pop(420),.25);add(fx,C('wake',1)+.1,bell(88),.14)
for k in range(8):add(fx,C('run')+k*.18,thud(),.28)
for k in('no1','no2'):add(fx,C(k)+.05,buzz(),.09)
for k in('heard','heard2'):add(fx,C(k),pop(600),.16)
add(fx,C('police')+.75,thud(),.4);add(fx,C('police')+.85,bell(91,.8),.12)
for k in range(9):add(fx,C('claim')+k*.24,pop(1300),.06)
for k,m in enumerate((72,76,79,84)):add(fx,C('none')+.1+k*.09,bell(m,.9),.09)
add(fx,C('eggs')+.02,thud(),.55);add(fx,C('eggs')+.05,sizz(),.05);add(fx,C('snap'),thud(),.6);add(fx,C('snap',1)+.1,whoosh(1.5),.09);add(fx,C('george',1)+.72,pop(300),.4);add(fx,C('george',1)+.75,bell(67),.12)
z=rng.standard_normal(int(5.5*SR));z=np.convolve(z,np.ones(60)/60,'same');t=T(5.5);add(fx,C('portugal'),z*(.5+.5*np.sin(2*np.pi*.3*t))*np.minimum(1,t)*np.minimum(1,5.5-t),.22)
add(fx,C('come',0)+.45,bell(88),.18);add(fx,C('word'),scrib(1.2),.035);add(fx,C('yest'),scrib(.85),.06);add(fx,C('yest')+.95,bell(79,2),.12)
add(fx,C('one')+.15,bell(84,1.6),.16);add(fx,C('one')+.2,thud(),.5)
for k in range(23):add(fx,C('one',1)+k*.045,pop(500+k*35),.07,(k%5-2)/3)
add(fx,C('wish')+.5,bell(91,2),.07);add(fx,C('wish')+.75,bell(86,2),.05);add(fx,C('line')+.9,bell(83,1.6),.06)
for k,m in enumerate((76,79,83,88)):add(fx,C('maybe')+.5+k*.3,bell(m,2),.045)
# light room reverb on music
ir=rng.standard_normal((2,int(1.2*SR)))*np.exp(-np.arange(int(1.2*SR))/SR*5);N=1<<int(np.ceil(np.log2(n+ir.shape[1])));
def rev(b,g):
    w=np.fft.irfft(np.fft.rfft(b,N)*np.fft.rfft(ir,N),N)[:,:n];return b+w/np.sqrt((ir**2).sum(1,keepdims=True))*g
mus=rev(mus,.35);fx=rev(fx,.15)
env=np.sqrt(np.convolve(v**2,np.ones(SR//10)/(SR//10),'same'));env=np.convolve(np.minimum(1,env/.05),np.ones(SR//5)/(SR//5),'same');rms=lambda x:np.sqrt((x**2).mean())
V=v/rms(v[np.abs(v)>.01])*.16;mus*=.05/rms(mus);mus*=(1-.52*env);x=V+mus+fx*.8;e=int(D*SR);x=x[:,:e];k=int(1.1*SR);x[:,-k:]*=np.linspace(1,0,k)**1.3;x=np.tanh(x*1.25)/1.25
with wave.open('pre.wav','wb') as w:w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes())
subprocess.run('ffmpeg -v error -y -i pre.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 mix.wav'.split());print('music under voice dB',20*np.log10(rms(mus[0][:e][env[:e]>.8])/rms(V[:e][env[:e]>.8])))
