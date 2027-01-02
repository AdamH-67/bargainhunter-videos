import sys;P_=sys.argv[1]
exec(open('mixhead.py').read())
TE=J['dur'];W=lambda i,k:L[i]['w'][k][1]+.02;E=lambda i:L[i]['t']+L[i]['d'];S=lambda i:L[i]['t']
def nz(d,lo,hi):
    N_=max(8,int(d*SR));x=rng.standard_normal(N_);F=np.fft.rfft(x);h=np.fft.rfftfreq(N_,1/SR);F*=(h/(h+lo))**2/(1+(h/hi)**4);x=np.fft.irfft(F,N_);return x/x.std()
def fade(x,a=.1,b=.1):
    k=np.arange(len(x))/SR;return x*np.minimum(1,k/a)*np.minimum(1,(len(x)/SR-k)/b)
def box(t0,t1,bt=.46,g=.1,major=0,o=0):   # Mum's music-box lullaby
    a=(76,72,74,71,72,69,71,68,69,72,76,81,80,76,71,68) if not major else (76,72,79,76,77,74,72,71,72,76,79,84,83,79,76,72)
    b=(57,52,53,52) if not major else (60,53,55,60);i=0
    while t0+i*bt<t1-.1:
        add(mus,t0+i*bt,bell(a[i%16]+12+o,1.7),g,.25);
        if i%4==0:add(mus,t0+i*bt,piano(b[(i//4)%4],2.4),g*1.1,-.2)
        i+=1
def cric(t0,t1,g=.02):
    t=t0
    while t<t1-.3:
        for k in range(3):
            d=.05;x=T(d);add(fx,t+k*.075,np.sin(2*np.pi*4300*x)*np.sin(np.pi*x/d),g,.5)
        t+=.62+rng.random()*.35
def wind(t0,t1,g=.03):
    d=t1-t0;x=nz(d,200,700);k=np.arange(len(x))/SR;add(fx,t0,fade(x*(.6+.4*np.sin(k*1.3)),.4,.4),g)
def surf(t0,t1,g=.05):
    d=t1-t0;x=nz(d,250,2600);k=np.arange(len(x))/SR;add(fx,t0,fade(x*(.3+.7*(.5+.5*np.sin(k*1.5))**2),.3,.4),g)
def gull(t0,g=.04):
    for k in range(3):
        t=T(.28);q=1500-500*t/.28+120*np.sin(2*np.pi*9*t);p=2*np.pi*np.cumsum(q)/SR;add(fx,t0+k*.33,(np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*t/.28),g*(1-.2*k),.4)
def owl(t0,g=.06):
    for o,d in((0,.25),(.4,.16),(.62,.5)):
        t=T(d);add(fx,t0+o,np.sin(2*np.pi*370*t)*np.sin(np.pi*t/d),g,-.5)
def ring(t0,t1,g=.09):
    while t0<t1-.05:
        for o in(0,.55):
            d=min(.42,t1-t0-o)
            if d>.03:
                t=T(d);a=(np.sin(2*np.pi*25*t)>0)*.6+.4;add(fx,t0+o,fade((np.sin(2*np.pi*1180*t)+.7*np.sin(2*np.pi*1470*t)+.3*np.sin(2*np.pi*2950*t))*a,.004,.03),g)
        t0+=1.6
def knock(t0,g=1.):
    t=T(.16);add(fx,t0,(np.sin(2*np.pi*150*t)+.6*np.sin(2*np.pi*95*t)+.25*rng.standard_normal(len(t))*np.exp(-t*60))*np.exp(-t*32),g)
def creak(t0,d=.7,g=.05,f0=190):
    t=T(d);q=f0*(1+.5*np.sin(np.pi*t/d)+.05*np.sin(40*t));p=np.cumsum(q)/SR;x=((p%1)<.12)*1.-.12;add(fx,t0,fade(np.convolve(x,np.hanning(14)/7,'same'),.05,.1),g)
def bolt(t0,g=.5):
    add(fx,t0,fade(nz(.12,900,5000),.01,.03),g*.18);t=T(.3)
    add(fx,t0+.12,(np.sin(2*np.pi*640*t)+.7*np.sin(2*np.pi*1710*t)+.4*rng.standard_normal(len(t))*np.exp(-t*90))*np.exp(-t*24),g*.55);add(fx,t0+.12,thud(),g)
def engine(t0,t1,g=.06,f0=48,f1=None):
    t=T(t1-t0);q=np.linspace(f0,f1 or f0,len(t))*(1+.02*np.sin(2*np.pi*3*t));p=2*np.pi*np.cumsum(q)/SR;add(fx,t0,fade(sum(np.sin(p*k+k)/k for k in range(1,7))+.15*nz(t1-t0,80,500)[:len(t)],.3,.3),g)
def siren(t0,t1,g=.05):
    t=T(t1-t0);q=820+230*np.sin(2*np.pi*.75*t);p=2*np.pi*np.cumsum(q)/SR;add(fx,t0,fade(np.sin(p)+.25*np.sin(3*p),.4,.5),g)
def munch(t0,n_=4,g=.14):
    for k in range(n_):add(fx,t0+k*.17,fade(nz(.07,1200,6500),.005,.05),g*(.7+.3*rng.random()))
def yip(t0,g=.1):
    t=T(.13);q=900+700*np.sin(np.pi*t/.13);p=2*np.pi*np.cumsum(q)/SR;add(fx,t0,(np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*t/.13),g)
def scrape(t0,t1,g=.05):
    while t0<t1:add(fx,t0,fade(nz(.13,2200,7000),.04,.06),g,-.3);t0+=.21
def boom(t0,g=1.2):
    hit(t0,g);add(fx,t0,nz(.9,60,2500)*np.exp(-T(.9)*6)[:int(.9*SR)],g*.32)
    for k in range(9):add(fx,t0+.15+k*.07+rng.random()*.05,pop(150+rng.random()*300),.28*(1-k/10),rng.random()-.5)
def paper(t0,g=.08):add(fx,t0,fade(nz(.16,1500,8000),.02,.1),g)
def step(t0,t1,dt,g=.26):steps(t0,t1,dt,g)
exec(open(f'm{P_}.py').read())
exec(open('mixtail.py').read())
