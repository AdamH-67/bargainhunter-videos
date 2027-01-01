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
GL=[(45,60,64,71),(41,57,64,67),(48,59,64,67),(43,59,62,69)]      # hazy minor sevenths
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
def brush():
    t=T(.14);return np.diff(rng.standard_normal(len(t)),prepend=0)*np.exp(-t*26)
def syn(n,d):
    t=T(d);return sum(np.sin(2*np.pi*f(n)*(1+e_)*t)+.35*np.sin(2*np.pi*2*f(n)*(1+e_)*t)+.12*np.sin(2*np.pi*3*f(n)*t) for e_ in(-.003,.003))*.5*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.08)*np.exp(-t*.8)
def chordhit(t,i,d,g=.13):
    c=GL[i%4];add(mus,t,syn(c[0],d),g*1.2)
    for k,m_ in enumerate(c[1:]):add(mus,t,syn(m_,d),g,(k-1)*.5)
def rnb(full):
    def g(t,bt,i,t1):
        ok=lambda k:t+k*bt<t1
        for k,d in((0,1.3),(1.5,.45),(2.5,1.3)):
            if ok(k):chordhit(t+k*bt,i,min(d*bt,t1-t-k*bt+.05),.045)
        for k in(0,1.75,2.5):
            if full and ok(k):add(mus,t+k*bt,kick(),.26);add(mus,t+k*bt,bass(GL[i%4][0]-12 if GL[i%4][0]>45 else GL[i%4][0],.5),.2)
        for k in(1,3):
            if ok(k):add(mus,t+k*bt,clap(),.08)
        for k in range(8):
            if ok(k/2):add(mus,t+k*bt/2,hat(),.035 if k%2==0 else .055)
    return g
def lofi(t,bt,i,t1):
    c=GL[i%4];ok=lambda k:t+k*bt<t1;add(mus,t,piano(c[0],3),.18)
    for k,j in((0,2),(1,3),(2,1),(2.5,2),(3.5,3)):
        if ok(k):add(mus,t+k*bt,piano(c[j],1.8),.1,.25);add(mus,t+k*bt,pluck(c[j]+12,.5),.035,-.3)
    for k in(0,2):
        if ok(k):add(mus,t+k*bt,kick(),.16)
    for k in(1,3):
        if ok(k):add(mus,t+k*bt,clap(),.04)
GC=[(43,55,59,62,67),(48,55,60,64,67),(40,55,59,64,67),(38,57,62,66,69)]   # G C Em D
def strum(t,c,g,up=0,d=.9):
    q=c[1:] if not up else c[:1:-1]
    for z,m_ in enumerate(q):add(mus,t+z*.013,gs(m_,d),g,(z-2)*.18)
def ctry(full):
    def g(t,bt,i,t1):
        c=GC[i%4];ok=lambda k:t+k*bt<t1
        for k in range(4):
            if ok(k):add(mus,t+k*bt,gs(c[0]+(0 if k%2==0 else 7)-(12 if c[0]>45 else 0),.9),.22,-.1)
        for k,u in((.5,0),(1,0),(1.5,1),(2.5,0),(3,0),(3.5,1)):
            if ok(k):strum(t+k*bt,c,.065 if k%1 else .05,u)
        if full:
            for k in range(4):
                if ok(k):add(mus,t+k*bt,kick() if k%2==0 else brush(),.3 if k%2==0 else .1)
                if ok(k+.5):add(mus,t+(k+.5)*bt,brush(),.035,.3)
            if ok(0):add(mus,t,slide(c[3]+12,min(2.2*bt,t1-t+.1)),.026,-.4)
            if ok(2):add(mus,t+2*bt,slide(c[2]+12,min(2*bt,max(.5,t1-t-2*bt+.1))),.026,.4)
    return g
def pick(st):
    def g(t,bt,i,t1):
        c=GC[(i+2)%4];ok=lambda k:t+k*bt<t1
        add(mus,t,gs(c[0],2.4),.22,-.1)
        for k,j in enumerate((1,3,2,4,1,3,2,4)):
            if ok(k/2):add(mus,t+k*bt/2,gs(c[j],1.7),.12,.2)
        if st:
            for m_ in c[1:4]:add(mus,t,strg(m_,4*bt+.3),.028,-.3)
            add(mus,t,slide(c[4],4*bt*.95),.018,.3)
    return g
def march(t,bt,i,t1):
    c=GC[(0,3,0,3)[i%4]];ok=lambda k:t+k*bt<t1
    for k in range(4):
        if ok(k):add(mus,t+k*bt,kick(),.22);add(mus,t+k*bt,brush(),.07);add(mus,t+k*bt,brass(c[1 if k%2 else 0]+(0 if k%2 else 0),.2),.09)
        if ok(k+.5):add(mus,t+(k+.5)*bt,brush(),.05);add(mus,t+(k+.75)*bt,brush(),.05);add(mus,t+(k+.5)*bt,brass(c[2+k%2]+12,.13),.05)
BC=[(43,55,59,62,65),(40,55,58,62,64),(48,55,58,64,67),(38,54,57,60,66)]   # bluesy sevenths
def orgn(t,ns,d,g):
    q=T(d)
    for m_ in ns:add(mus,t,sum(np.sin(2*np.pi*f(m_+o)*q+.25*np.sin(2*np.pi*5.5*q))*w_ for o,w_ in((0,1),(12,.5),(19,.3)))*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.12),g,.3)
def blues(full):
    def g(t,bt,i,t1):           # slow 12/8
        c=BC[i%4];tr=bt/3;ok=lambda k:t+k*tr<t1
        for k in range(12):
            if ok(k):
                add(mus,t+k*tr,gs(c[(1,3,2,4,3,2,1,3,4,2,3,2)[k]],1.3),.085,.25)
                if full:add(mus,t+k*tr,brush(),.05 if k%3==0 else .03,.3)
        for k,v in((0,0),(5,0),(6,7),(11,2)):
            if ok(k):add(mus,t+k*tr,gs(c[0]-(12 if c[0]>45 else 0)+v,1.3),.24)
        if full:
            for k in(0,5,6):
                if ok(k):add(mus,t+k*tr,kick(),.3)
            for k in(3,9):
                if ok(k):add(mus,t+k*tr,clap(),.11)
            orgn(t,c[1:4],max(.3,min(4*bt,t1-t+.05)),.022)
            if ok(7):add(mus,t+7*tr,slide(c[4]+12,min(4.5*tr,max(.5,t1-t-7*tr+.1))),.028,-.3)
    return g

def whoosh(d=.3):
    t=T(d);z=rng.standard_normal(len(t));z=np.convolve(z,np.ones(14)/14,'same');return z*np.sin(np.pi*t/d)**2
def pop(q=500):
    t=T(.12);return np.sin(2*np.pi*(q*t+900*t*t*2))*np.exp(-t*35)
def thud():
    t=T(.35);return np.sin(2*np.pi*(50*t+9*(1-np.exp(-t*25))))*np.exp(-t*12)
def buzz():
    t=T(.25);return np.sign(np.sin(2*np.pi*130*t))*np.exp(-t*8)*.5
def crowdn(d):
    t=T(d);z=rng.standard_normal(len(t));z=np.convolve(z,np.ones(9)/9,'same');return z*(.7+.3*np.sin(2*np.pi*3*t))*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.5)
def scratch():
    t=T(.35);q=300+900*np.abs(np.sin(2*np.pi*3.2*t));p_=2*np.pi*np.cumsum(q)/SR;return (np.sign(np.sin(p_))*.3+rng.standard_normal(len(t))*.5)*np.exp(-t*6)
def crack():
    t=T(.25);return rng.standard_normal(len(t))*np.exp(-t*45)+np.sin(2*np.pi*(180*t-200*t*t))*np.exp(-t*16)*.6
def scrib(d=.8):
    t=T(d);z=np.diff(rng.standard_normal(len(t)),prepend=0);return z*(.3+.7*np.abs(np.sin(2*np.pi*5.5*t)))

W=lambda i,k:L[i]['w'][k][1]
def heart(t0,t1,bt=1.0,g=.5):
    while t0<t1-.1:
        for o,a in((0,1),(.24,.65)):
            t=T(.28);add(fx,t0+o,np.sin(2*np.pi*(46*t+3*(1-np.exp(-t*30))))*np.exp(-t*13),g*a)
        t0+=bt
def drone(t0,t1,ns=(33,45,52),g=.05,tr=0):
    d=t1-t0;t=T(d)
    for k,m_ in enumerate(ns):
        x=sum(np.sin(2*np.pi*f(m_)*h*t*(1+.0015*(h-2)))/h**1.4 for h in(1,2,3,4))*np.minimum(1,t/min(1.2,d/2))*np.minimum(1,(d-t)/min(.5,d/3));add(mus,t0,x*(1+tr*np.sin(2*np.pi*6*t)*.5),g,(k-1)*.5)
def riser(t0,t1,g=.1):
    d=t1-t0;t=T(d);x=rng.standard_normal(len(t));x=np.diff(x,prepend=0)*.6+np.sin(2*np.pi*np.cumsum(110*2**(2*t/d))/SR)*.5;add(fx,t0,x*(t/d)**2.4,g)
def hit(t0,g=.9):
    t=T(2.2);add(fx,t0,np.sin(2*np.pi*(38*t+5*(1-np.exp(-t*22))))*np.exp(-t*2.6)+.12*rng.standard_normal(len(t))*np.exp(-t*12),g)
def lite(t0,g=.12,st=.42,ns=(76,79,84,83)):
    for k,m_ in enumerate(ns):add(mus,t0+k*st,bell(m_,2.2),g,(k-1.5)*.3);add(mus,t0+k*st,piano(m_-12,2.6),g*.9)
def rainy(t0,t1,g=.05,muf=0):
    N_=int((t1-t0)*SR);x=rng.standard_normal(N_);F=np.fft.rfft(x);h=np.fft.rfftfreq(N_,1/SR);F*=(h/(h+400))/(1+(h/(900 if muf else 5200))**2);x=np.fft.irfft(F,N_);x/=x.std();e_=np.minimum(1,np.arange(N_)/SR/.08)*np.minimum(1,(N_-np.arange(N_))/SR/.08);add(fx,t0,x*e_,g,-.25);add(fx,t0,np.roll(x,9000)*e_,g,.25)
def vib(t0,t1,g=.1):
    while t0<t1-.1:
        d=min(.62,t1-t0);t=T(d);add(fx,t0,np.sign(np.sin(2*np.pi*150*t))*(.6+.4*np.sin(2*np.pi*23*t))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.02),g*.45)
        for k,n_ in enumerate((79,84,88,84)):
            if t0+k*.13<t1-.1:add(fx,t0+k*.13,bell(n_,.3),g*.7)
        t0+=1.15
def steps(t0,t1,dt,g=.3):
    while t0<t1:
        t=T(.09);add(fx,t0,(np.sin(2*np.pi*88*t)+.4*rng.standard_normal(len(t)))*np.exp(-t*50),g);t0+=dt
def beep(t0,t1,dt=1.0,g=.05):
    while t0<t1-.05:
        t=T(.11);add(fx,t0,np.sin(2*np.pi*988*t)*np.minimum(1,t/.005)*np.minimum(1,(.11-t)/.01),g,.4);t0+=dt
def tense(t,bt,i,t1):
    r=(33,33,36,35)[i%4]
    for k in range(8):
        if t+k*bt/2<t1:add(mus,t+k*bt/2,bass(r+12+(12 if k in(3,6) else 0),.28),.13);add(mus,t+(k+.5)*bt/2,hat(.04),.02,.3)
    d=min(4*bt,t1-t)
    if d>.5:
        for m_ in((57,60,64),(57,60,65),(55,60,64),(56,59,64))[i%4]:add(mus,t,strg(m_,d),.02)
def drive(t,bt,i,t1):
    c=SD[i%4];u=min(1,(i+1)/5)
    for k in range(8):
        if t+k*bt/2<t1:add(mus,t+k*bt/2,piano(c[1+(k*2)%3]+12,1.2),.09,.2);add(mus,t+k*bt/2,bass(c[0]-(12 if c[0]>44 else 0)+12,.26),.11)
    for k in range(4):
        if t+k*bt<t1:add(mus,t+k*bt,kick(),.14+.2*u)
    d=min(4*bt+.2,t1-t+.1)
    if d>.5:
        for m_ in c[1:]:add(mus,t,strg(m_+12,d),.016+.024*u,-.2)
TE=J['dur']
# the call
vib(.05,C('ring',1)+.1,.12);heart(.3,C('days')+2.2,1.0,.55);drone(.1,C('chip')-.08,(33,40,45),.05)
add(fx,C('nur1')-.05,pop(700),.12);riser(C('days')+2.3,C('chip'),.05);add(fx,C('chip'),whoosh(.35),.14)
# falling in love
play(C('chip'),C('dark')-.15,104,pick(1));add(fx,C('chip')+1.05,pop(420),.16);add(fx,C('chip')+1.55,pop(620),.1);add(fx,C('wed'),crowdn(1.4),.16);add(fx,C('wed')+.02,bell(88,1.6),.1);add(fx,C('wed')+.2,bell(91,1.5),.08)
drone(C('dark'),C('dark',1)+.7,(45,52,57),.03);add(fx,C('dark',1)+.62,buzz(),.05);add(fx,C('dark',1)+.76,pop(300),.25);add(fx,C('dark',1)+.76,bell(84,1.8),.12)
lite(C('dark',1)+.95,.13,.4);play(C('prom'),C('back')-.1,76,soft(1))
# the shadow arrives
play(C('back'),C('back')+.24,80,soft(0));add(fx,C('back')+.28,crack(),.5);add(fx,C('back')+.3,thud(),.9);drone(C('back')+.35,C('pain')-.05,(33,39,45),.055);riser(C('back',1)+.3,C('pain')-.02,.06)
play(C('pain'),C('pain',1)-.02,120,sunny);hit(C('pain',1)+.02,.9);drone(C('pain',1),C('lie')-.02,(33,39,46),.07,.5)
play(C('lie'),C('pawn')-.1,92,tense);add(fx,C('tired')+1.0,whoosh(.9),.06)
for k in range(9):add(fx,C('gone')+.15+k*.11,bell(96-k,.18),.05)
add(fx,C('gone',1)+.35,whoosh(.35),.13);add(fx,C('gone',1)+.8,thud(),.7);add(fx,C('gone',1)+.84,whoosh(.4),.1)
# trying
play(C('pawn'),C('tried')-.1,68,sadp);add(fx,C('pawn')+.35,bell(93,1.6),.1)
play(C('tried'),C('help')-.5,112,drive);rainy(C('tried'),C('tried',1),.05);rainy(C('tried',1),C('nine')-.02,.055,1)
steps(C('tried')+.1,C('tried',1)-.05,.29,.14)
for k in range(6):add(fx,C('tried',1)+.1+k*.75,whoosh(.3),.05)
dd=(C('nine',1)-C('nine'));
for k in range(9):add(fx,C('nine')+k*(dd*.86/9)*1.0,pop(420+k*70),.12)
hit(C('nine',1)+.42,.9);add(fx,C('nine',1)+.42,scratch(),.1);riser(C('table')+.3,C('help')-.55,.09)
# the fight
drone(C('help')-.2,C('left')-.1,(45,52),.022);add(mus,C('help'),piano(45,3),.16);add(mus,C('help')+1.3,piano(52,3),.1);add(mus,C('cant')+.05,piano(41,3.2),.18);hit(C('cant')+.85,.5)
# waiting
play(C('left'),C('off')-.1,72,soft(1));rainy(C('left'),C('wait'),.05);rainy(W('wait',2)-.05,W('wait',3),.05);steps(C('left')+.05,C('left',1)-.02,.285,.15)
for k in(0,2,3):add(fx,max(C('wait'),W('wait',k)-.04),thud(),.55)
lite(C('off')+.15,.1,.36,(76,79,84));
add(fx,C('off')+1.6,pop(180),.5);add(fx,C('off')+1.6,thud(),.5);rainy(C('off',1),C('three')-.02,.06)
# the hospital
vib(C('three'),C('three',1)-.05,.12);riser(C('three')+.2,C('three',1),.08);steps(C('three',1)+.03,C('bloods')-.05,.18,.34);play(C('three',1),C('bloods')-.02,150,tense)
beep(C('bloods')+.1,C('clean',1)-.1,.95,.05);beep(C('why')+.1,C('house',1)-.1,.75,.05);drone(C('bloods'),C('clean',1)-.02,(33,45,52),.04);hit(C('clean',1)+.02,.9);drone(C('clean',1),C('house',1)-.05,(34,41,46),.05,.4);heart(C('why'),C('house',1)-.1,.8,.45);riser(C('house')+.5,C('house',1),.09)
hit(C('house',1)+.02,1.1);rainy(C('house',1),TE-.1,.055)
t_=T(TE-C('house',1)-.1);add(fx,C('house',1),np.sin(2*np.pi*np.cumsum(620+140*np.sign(np.sin(2*np.pi*.9*t_)))/SR)*np.minimum(1,t_/.5),.012,.4)
lite(C('house',1)+1.9,.15,.5,(76,79,84,80));hit(C('house',1)+2.3,1.0)
mus=mus[:,:n]
# light room reverb on music
ir=rng.standard_normal((2,int(1.2*SR)))*np.exp(-np.arange(int(1.2*SR))/SR*5);N=1<<int(np.ceil(np.log2(n+ir.shape[1])));
def rev(b,g):
    w=np.fft.irfft(np.fft.rfft(b,N)*np.fft.rfft(ir,N),N)[:,:n];return b+w/np.sqrt((ir**2).sum(1,keepdims=True))*g
mus=rev(mus,.35);fx=rev(fx,.15)
env=np.sqrt(np.convolve(v**2,np.ones(SR//10)/(SR//10),'same'));env=np.convolve(np.minimum(1,env/.05),np.ones(SR//5)/(SR//5),'same');rms=lambda x:np.sqrt((x**2).mean())
V=v/rms(v[np.abs(v)>.01])*.16;mus*=.05/rms(mus);mus*=(1-.52*env);x=V+mus+fx*.8;e=int(D*SR);x=x[:,:e];k=int(1.1*SR);x[:,-k:]*=np.linspace(1,0,k)**1.3;x=np.tanh(x*1.25)/1.25
with wave.open('pre.wav','wb') as w:w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes())
subprocess.run('ffmpeg -v error -y -i pre.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 mix.wav'.split());print('music under voice dB',20*np.log10(rms(mus[0][:e][env[:e]>.8])/rms(V[:e][env[:e]>.8])))
