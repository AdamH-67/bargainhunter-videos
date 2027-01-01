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

bt=60/112;bar=4*bt;TL=json.load(open('tl.json'));C=lambda i,k=0:[x for x in TL if x['id']==i][k]['s']
A_=[(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62)];B_=[(41,57,60,65),(43,59,62,67),(45,60,64,69),(48,60,64,67)]
def syn(m,d,b=6):
    t=T(d);q=f(m);return sum(np.sin(2*np.pi*q*k*t)/k*np.exp(-t*k*b/6) for k in range(1,8))*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def snare():
    t=T(.26);z=rng.standard_normal(len(t));return (z*.6+np.sin(2*np.pi*190*t)*np.exp(-t*22))*np.where(t<.19,np.exp(-t*3.5),np.exp(-.67)*np.exp(-(t-.19)*90))
def kick():
    t=T(.2);return np.sin(2*np.pi*(50*t+5*(1-np.exp(-t*32))))*np.exp(-t*13)
def hat():
    t=T(.05);return np.diff(rng.standard_normal(len(t)),prepend=0)*np.exp(-t*85)
t=0;i=0
inn=lambda a,b:a-.15<=t+.3<b-.15
stops=[(C('snap')-.5,C('snap')),(C('quote',2)-.02,C('hotel')+.1),(C('mix2'),C('video')-.05),(C('right',1)+.1,C('need')-.1),(L['last']['t']-.35,C('last')+.8)]
while t<D:
    quiet=inn(C('hotel'),C('morning',1)+.6);party=inn(0,C('album')) and t>2.6 or inn(C('party'),C('mix')) or inn(C('video'),C('told')) or inn(C('grammy'),C('world',1)+.9) or t>C('last');mid=not quiet and not party
    c=(A_ if quiet or mid else B_)[i%4]
    if quiet:
        add(mus,t,piano(c[0],3,.5),.22,-.1)
        for k,j in enumerate((1,2,3,2)):add(mus,t+k*bt,piano(c[j]+(12 if k==2 else 0),2.2,.5),.12,.2)
        for m_ in c[1:]:add(mus,t,pad(m_,bar+.6),.045)
    else:
        for k in range(8):add(mus,t+k*bt/2,syn(c[0]-12+(12 if k%4==3 else 0),bt/2*.9,9),.13 if party else .09)
        for m_ in c[1:]:add(mus,t,pad(m_+12,bar+.3),.035 if party else .018,(m_%3-1)*.5)
        for k in range(4):
            add(mus,t+k*bt,kick(),.34 if party else .2*(k%2==0));add(mus,t+(k+.5)*bt,hat(),.05,.3)
            if k%2 and party:add(mus,t+k*bt,snare(),.13)
        for k,j in enumerate((3,1,2,1,3,2,1,2) if party else (1,0,2,0,3,0,2,0)):
            if j:add(mus,t+k*bt/2,pluck(c[j]+12,.35),.07,-.3)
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

for x in TL[1:]:add(fx,x['s']-.1,whoosh(.24),.05)
def crowdn(d):
    t=T(d);z=rng.standard_normal(len(t));z=np.convolve(z,np.ones(9)/9,'same');return z*(.7+.3*np.sin(2*np.pi*3*t))*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.5)
add(fx,0,thud(),.5);add(fx,C('hook',1),buzz(),.07);add(fx,C('big'),crowdn(2.2),.22);add(fx,C('big'),bell(84),.1)
add(fx,C('album',1)+.3,bell(88,.9),.12)
for k in range(24):add(fx,C('seventy')+k*.065,pop(450+k*30),.07,(k%5-2)/3)
add(fx,C('mgr')+.1,pop(700),.15);add(fx,C('one')+.05,bell(67,1.2),.12);add(fx,C('snap'),thud(),.7);add(fx,C('snap'),whoosh(1),.14);add(fx,C('quote',2)+.38,thud(),.6)
for k in range(6):add(fx,C('hotel')+k*.18,thud(),.25)
add(fx,C('hotel')+1.35,thud(),1.0);add(fx,C('hotel')+1.35,np.diff(rng.standard_normal(4000),prepend=0)*np.exp(-np.arange(4000)/500),.18)
add(fx,C('tired')+.42,thud(),.45);add(fx,C('about'),scrib(.5),.04);add(fx,C('about')+.45,bell(88),.16);add(fx,C('man',2)+.2,whoosh(.5),.12);add(fx,C('man',2)+.9,pop(260),.15)
for k in range(7):add(fx,C('morning')+k*.1,pop(1300),.06)
add(fx,C('morning')+.75,bell(84,1.5),.14);add(fx,C('morning',1)+.55,thud(),.5)
for k in range(20):add(fx,C('mix')+1.6*(k/20)**1.4,pop(1100),.05)
add(fx,C('video',1),crowdn(3.2),.2);add(fx,C('fan')+.75,pop(300),.3);add(fx,C('fan',1),bell(86,1.4),.14);add(fx,C('told')+.55,bell(64,.9),.14)
add(fx,C('two')+.45,thud(),.55);add(fx,C('two')+1.0,buzz(),.08)
for k in range(8):add(fx,C('stuck')+k*.22,pop(1300),.06)
add(fx,C('stuck',1),bell(79),.1);add(fx,C('stuck',2)+.1,bell(91,1.4),.14);add(fx,C('stuck',2)+.1,thud(),.4)
add(fx,C('grammy')+.3,bell(84,1.6),.16);add(fx,C('grammy')+.3,crowdn(1.8),.2);add(fx,C('world'),crowdn(1.8),.12);add(fx,C('right'),bell(81,1),.1);add(fx,C('last')+.35,whoosh(.5),.12);add(fx,C('last')+.85,thud(),1.0)
for k,m_ in enumerate((72,76,79,84,88)):add(fx,C('last')+.88+k*.07,bell(m_,1.8),.09)
# light room reverb on music
ir=rng.standard_normal((2,int(1.2*SR)))*np.exp(-np.arange(int(1.2*SR))/SR*5);N=1<<int(np.ceil(np.log2(n+ir.shape[1])));
def rev(b,g):
    w=np.fft.irfft(np.fft.rfft(b,N)*np.fft.rfft(ir,N),N)[:,:n];return b+w/np.sqrt((ir**2).sum(1,keepdims=True))*g
mus=rev(mus,.35);fx=rev(fx,.15)
env=np.sqrt(np.convolve(v**2,np.ones(SR//10)/(SR//10),'same'));env=np.convolve(np.minimum(1,env/.05),np.ones(SR//5)/(SR//5),'same');rms=lambda x:np.sqrt((x**2).mean())
V=v/rms(v[np.abs(v)>.01])*.16;mus*=.05/rms(mus);mus*=(1-.52*env);x=V+mus+fx*.8;e=int(D*SR);x=x[:,:e];k=int(1.1*SR);x[:,-k:]*=np.linspace(1,0,k)**1.3;x=np.tanh(x*1.25)/1.25
with wave.open('pre.wav','wb') as w:w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes())
subprocess.run('ffmpeg -v error -y -i pre.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 mix.wav'.split());print('music under voice dB',20*np.log10(rms(mus[0][:e][env[:e]>.8])/rms(V[:e][env[:e]>.8])))
