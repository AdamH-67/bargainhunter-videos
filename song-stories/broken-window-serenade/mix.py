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


bt=60/96;bar=4*bt;TL=json.load(open('tl.json'));C=lambda i,k=0:[x for x in TL if x['id']==i][k]['s']
G_=[(38,57,62,66),(43,55,62,71),(47,59,62,66),(45,57,61,64)];S_=[(47,59,62,66),(43,55,59,62),(40,55,59,64),(45,57,61,64)]
def string(m_,d=1.4,b=.5):
    q=f(m_);N=int(SR/q);x=np.zeros(int(d*SR));ex=rng.uniform(-1,1,N);ex=np.convolve(ex,np.ones(3)/3,'same');buf=ex.copy();L_=[]
    k=0
    while k<len(x):
        x[k:k+N]=buf[:max(0,min(N,len(x)-k))];buf=.996*(b*buf+(1-b)*np.roll(buf,1));k+=N
    t=T(d)[:len(x)];return x*np.minimum(1,(d-t)/.05)
SC={}
def gs(m_,d=1.4):
    if (m_,d) not in SC:SC[m_,d]=string(m_,d)*1.5
    return SC[m_,d]
def slide(m_,d):
    t=T(d);q=f(m_)*2**((-2*np.exp(-t*6))/12)*(1+.006*np.sin(2*np.pi*5*t)*np.minimum(1,t));p_=2*np.pi*np.cumsum(q)/SR;return sum(np.sin(p_*k)/k**1.8 for k in range(1,6))*np.minimum(1,t/.12)*np.minimum(1,(d-t)/.4)
def kick():
    t=T(.2);return np.sin(2*np.pi*(52*t+4*(1-np.exp(-t*32))))*np.exp(-t*14)
def brush():
    t=T(.14);return np.diff(rng.standard_normal(len(t)),prepend=0)*np.exp(-t*26)
stops=[(C('cant')+.85,C('inn')),(C('guy',1)-.02,C('roost')),(C('none')+.55,C('van')),(C('still')+.5,C('tok')),(C('more')-.1,C('more')+.15),(L['last']['t']-.3,C('last')+1.0)]
t=0;i=0
while t<D:
    sad=C('sad')-.6<=t<C('out')-.6 or C('tok')-.3<=t<C('mill')-.6;full=C('mill')-.6<=t<C('same')-.4 or t>C('last')-.4 or C('van')-.5<=t<C('yell')-.3
    c=(S_ if sad else G_)[i%4]
    if sad:
        add(mus,t,gs(c[0],2.4),.2,-.1)
        for k,j in enumerate((1,2,3,2,1,2,3,2)):add(mus,t+k*bt/2,gs(c[j]+(12 if k==6 else 0),1.6),.11,.2)
        for m_ in c[1:]:add(mus,t,pad(m_,bar+.6),.03)
        add(mus,t,slide(c[3],bar*.95),.022,.3)
    else:
        for k in range(4):add(mus,t+k*bt,gs(c[0]+(0 if k%2==0 else 7),.8),.2,-.1)
        for k in range(8):
            if k%2 or full:
                for z,j in enumerate((1,2,3)):add(mus,t+k*bt/2+z*.012,gs(c[j]+(12 if j==1 else 0),.55),.075 if k%2 else .035,.25)
        for k in range(4):add(mus,t+k*bt,kick() if k%2==0 else brush(),(.24 if k%2==0 else .07)*(1.3 if full else .8))
        if full:
            for k in range(8):add(mus,t+(k+.5)*bt/2,brush(),.03,.3)
            add(mus,t,slide(c[2]+12,bar*.48),.03,-.4);add(mus,t+2*bt,slide(c[3]+12,bar*.48),.03,-.4)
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


for x in TL[1:]:add(fx,x['s']-.1,whoosh(.24),.045)
def crowdn(d):
    t=T(d);z=rng.standard_normal(len(t));z=np.convolve(z,np.ones(9)/9,'same');return z*(.7+.3*np.sin(2*np.pi*3*t))*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.5)

def crow(s=1.0):
    seg=[(0,.13,520,640),(.17,.3,640,700),(.34,.5,700,820),(.53,1.25,900,560)];d=1.35;t=T(d);fr=np.zeros(len(t));am=np.zeros(len(t))
    for a_,b_,q0,q1 in seg:
        k=(t>=a_)&(t<b_);u=(t[k]-a_)/(b_-a_);fr[k]=q0+(q1-q0)*u**(1 if b_<1 else 1.6);am[k]=np.minimum(1,u*8)*np.minimum(1,(1-u)*4)
    fr*=1+.02*np.sin(2*np.pi*31*t);p_=2*np.pi*np.cumsum(fr)/SR;x=sum(np.sin(p_*k)*w for k,w in((1,.5),(2,1),(3,.8),(4,.5),(5,.3),(6,.15)));x=x*am+.12*rng.standard_normal(len(t))*am;return np.tanh(x*.9)*s
def cluck(q=420):
    t=T(.09);p_=2*np.pi*np.cumsum(q*(1+1.2*np.exp(-t*50)))/SR;return (np.sin(p_)+.6*np.sin(2*p_)+.3*np.sin(3*p_))*np.exp(-t*38)*np.minimum(1,t/.004)
for k in range(15):add(fx,C('hook',1)+1.15*(k/15)**.8,pop(900+k*40),.07)
add(fx,C('hook',1)+1.15,bell(83,1.3),.13)
for k,v_ in((.1,420),(.3,390),(.44,480)):add(fx,C('chick')+k,cluck(v_),.16)
add(fx,C('chick')+1.55,crow(),.085)
add(fx,C('cant')+.2,gs(33,1.2)*1.0,.25);add(fx,C('cant')+.6,gs(34,.9),.25);add(fx,C('cant')+.9,gs(39,.7),.28);add(fx,C('cant')+1.15,buzz(),.07)
add(fx,C('inn'),crowdn(1.6),.2);add(fx,C('inn'),bell(86,1.2),.12);add(fx,C('name',1),thud(),.5);add(fx,C('guy',1)+.05,buzz(),.07)
add(fx,C('roost'),thud(),.7);add(fx,C('roost')+1.0,cluck(430),.24);add(fx,C('roost')+1.2,cluck(380),.24);add(fx,C('roost')+1.34,cluck(500),.24)
add(fx,C('sad',1),scrib(1.0),.03)
z=np.diff(rng.standard_normal(int(.5*SR)),prepend=0)*np.exp(-T(.5)*14);add(fx,C('love',1)+.55,z,.16)
for k,m_ in enumerate((98,103,95,101,106)):add(fx,C('love',1)+.56+k*.035,bell(m_,.5),.05)
add(fx,C('title')+.1,bell(78,2.4),.07);add(fx,C('out'),crowdn(1.4),.13);add(fx,C('out',1),buzz(),.07)
for k in range(3):add(fx,C('none')+.95+k*.16,cluck(400-k*25),.15)
def eng(d):
    t=T(d);z=rng.standard_normal(len(t));z=np.convolve(z,np.ones(90)/90,'same');return (z*2+.35*np.sign(np.sin(2*np.pi*46*t))*(.8+.2*np.sin(2*np.pi*11*t)))*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.25)
add(fx,C('van'),eng(1.3),.09);add(fx,C('van',2),eng(1.4),.09)
for k in range(5):add(fx,C('van',2)+k/4.6+.02,pop(1100),.08)
add(fx,C('yell'),whoosh(.4),.1)
def snore():
    t=T(.55);return np.convolve(rng.standard_normal(len(t)),np.ones(40)/40,'same')*(1+np.sign(np.sin(2*np.pi*38*t)))*np.sin(np.pi*t/.55)
add(fx,C('still')+.85,snore(),.22);add(fx,C('last')+.3,snore(),.16)
add(fx,C('tok')+.2,bell(91,.7),.1);add(fx,C('tok',1)+.5,bell(74,1.5),.07)
for k in range(3):add(fx,C('more')+.3+k*.12,pop(700+k*120),.16)
for k in range(8):add(fx,C('more',1)+.05+k*.08,pop(700+k*70),.12,(k%5-2)/3)
for k in range(34):add(fx,C('mill')+k*.045,pop(500+k*32),.08,(k%5-2)/3)
add(fx,C('top')+.35,whoosh(.4),.14);add(fx,C('top')+.72,thud(),.9);add(fx,C('top')+.75,bell(86,1.8),.16);add(fx,C('top')+.75,crowdn(2.2),.2)
add(fx,C('stars'),crowdn(1.8),.16)
for k,v_ in((.5,420),(.95,460),(1.1,390)):add(fx,C('stars',1)+k,cluck(v_),.13)
add(fx,C('last')+1.05,whoosh(1.0),.05);add(fx,C('last')+2.35,crow(),.2)
# light room reverb on music
ir=rng.standard_normal((2,int(1.2*SR)))*np.exp(-np.arange(int(1.2*SR))/SR*5);N=1<<int(np.ceil(np.log2(n+ir.shape[1])));
def rev(b,g):
    w=np.fft.irfft(np.fft.rfft(b,N)*np.fft.rfft(ir,N),N)[:,:n];return b+w/np.sqrt((ir**2).sum(1,keepdims=True))*g
mus=rev(mus,.35);fx=rev(fx,.15)
env=np.sqrt(np.convolve(v**2,np.ones(SR//10)/(SR//10),'same'));env=np.convolve(np.minimum(1,env/.05),np.ones(SR//5)/(SR//5),'same');rms=lambda x:np.sqrt((x**2).mean())
V=v/rms(v[np.abs(v)>.01])*.16;mus*=.05/rms(mus);mus*=(1-.52*env);x=V+mus+fx*.8;e=int(D*SR);x=x[:,:e];k=int(1.1*SR);x[:,-k:]*=np.linspace(1,0,k)**1.3;x=np.tanh(x*1.25)/1.25
with wave.open('pre.wav','wb') as w:w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes())
subprocess.run('ffmpeg -v error -y -i pre.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 mix.wav'.split());print('music under voice dB',20*np.log10(rms(mus[0][:e][env[:e]>.8])/rms(V[:e][env[:e]>.8])))
