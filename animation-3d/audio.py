import json,sys,wave,numpy as np
n=sys.argv[1];J=json.load(open(n+'.json'));SR=44100;N=int(J['dur']*SR)+SR;M=np.zeros(N);X=np.zeros(N);rng=np.random.default_rng(7)
def add(B,t,s,g=1):
    i=int(t*SR);s=s[:max(0,N-i)];B[i:i+len(s)]+=s*g
tt=lambda d:np.arange(int(d*SR))/SR
def env(t,a,k):return np.minimum(1,t/a)*np.exp(-t*k)
def sweep(f0,f1,d):
    t=tt(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)
def lp(x,w):return np.convolve(x,np.ones(w)/w,'same')
def nz(d):return rng.uniform(-1,1,int(d*SR))
def box(f,d=1.1):t=tt(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*3*f*t)*np.exp(-t*9)+.15*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*20))*env(t,.003,5)
def plk(f,d=.4):t=tt(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t))*env(t,.004,9)
def fx(k,a):
    if k=='pop':return sweep(300,900,.09)*env(tt(.09),.004,20)*.6
    if k in('knock','bang'):
        big=k=='bang';d=.5;t=tt(d);s=sweep(150 if not big else 95,60 if not big else 38,d)*env(t,.002,16 if not big else 8);s+=lp(nz(d),30)*env(t,.001,40)*2;return s*(1. if not big else 1.25)
    if k=='whoosh':t=tt(.35);return lp(nz(.35),14)*np.sin(np.pi*t/.35)**2*1.3
    if k=='boing':t=tt(.45);return np.sin(2*np.pi*(260*t+18*np.sin(2*np.pi*9*t)*np.exp(-t*5)))*env(t,.004,7)*.6
    if k=='ding':return (box(1568)+box(2093))*.35
    if k in('tick','tap'):t=tt(.06);return (np.sin(2*np.pi*(1900 if k=='tick' else 700)*t)+nz(.06)*.4)*env(t,.001,80)*.7
    if k=='step':t=tt(.12);return np.sin(2*np.pi*110*t)*env(t,.003,40)*.7
    if k=='flip':t=tt(.4);return lp(nz(.4),4)*np.sin(np.pi*t/.4)**2*(.6+.4*np.sin(2*np.pi*22*t))*.6
    if k=='sting':
        t=tt(1.6);return sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*5.5*t)*.15) for f in(110,116.5,220,311))*env(t,.01,2.4)*.24
    if k in('growl','grow'):
        if k=='grow':return sweep(90,260,.45)*np.sin(np.pi*tt(.45)/.45)*.7
        t=tt(1.3);s=np.sign(np.sin(2*np.pi*(58*t+.6*np.sin(2*np.pi*3*t))))*(.6+.4*np.sin(2*np.pi*27*t));return lp(s,45)*np.sin(np.pi*t/1.3)*.75
    if k=='scream':d=.8;t=tt(d);return np.sin(2*np.pi*np.cumsum(820+90*np.sin(2*np.pi*13*t)-250*t)/SR)*np.sin(np.pi*t/d)**.5*.32
    if k=='poof':t=tt(.7);return lp(nz(.7),24)*env(t,.01,6)*2+sweep(500,90,.7)*env(t,.01,6)*.4
    if k=='squeak':return np.concatenate([sweep(900,600,.12)*.25,np.zeros(4000),sweep(700,420,.22)*.25])
    if k=='sparkle':
        o=np.zeros(int(1.6*SR))
        for i,f in enumerate((1047,1319,1568,2093,2637)):add2=box(f)*.25;j=int(i*.09*SR);o[j:j+len(add2)]+=add2
        return o
    if k=='creak':t=tt(.6);return np.sign(np.sin(2*np.pi*np.cumsum(38+60*t)/SR))*np.sin(2*np.pi*(420+260*t)*t)*np.sin(np.pi*t/.6)*.16
    if k=='blip':
        d,p=a;o=np.zeros(int((d+.2)*SR));q=0
        while q<d:
            f=230*p*rng.choice([1,1.12,1.26,.9]);t=tt(.07);s=(np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.35*np.sin(6*np.pi*f*t))*np.sin(np.pi*t/.07)*.3;j=int(q*SR);o[j:j+len(s)]+=s;q+=.085
        return o
    if k=='rattle':t=tt(.9);return lp(nz(.9),3)*(.5+.5*np.sign(np.sin(2*np.pi*19*t)))*.45*np.sin(np.pi*t/.9)**.4
    if k=='rumble':t=tt(1.8);return lp(nz(1.8),160)*np.sin(np.pi*t/1.8)*7
    if k=='crack':t=tt(.22);return nz(.22)*env(t,.001,28)*np.where(rng.random(len(t))>.6,1,.15)*.8
    if k=='gulp':return np.concatenate([sweep(420,120,.16)*.7,np.zeros(1500),sweep(160,340,.1)*.6])
    if k=='burp':t=tt(.7);return lp(np.sign(np.sin(2*np.pi*np.cumsum(95-35*t/.7+12*np.sin(2*np.pi*11*t))/SR)),25)*np.sin(np.pi*t/.7)**.5*.6
    if k=='suck':t=tt(2.4);return lp(nz(2.4),18)*(t/2.4)**1.2*2.2+sweep(120,700,2.4)*(t/2.4)*.15
    if k=='tada':return sum(np.pad(plk(f,1.3)*np.exp(tt(1.3)*5),(int(d*SR),int((.4-d)*SR)))for f,d in((523,0),(659,.0),(784,.0),(1047,.2),(1319,.2)))*.13
    if k=='choir':
        t=tt(1.7);return sum(np.sin(2*np.pi*f*t+.4*np.sin(2*np.pi*5*t)*(f/500))+.4*np.sin(4*np.pi*f*t) for f in(262,330,392,523))*np.sin(np.pi*t/1.7)*.14
    raise KeyError(k)
for t,k,*a in J['ev']:add(X,t,fx(k,a))
m=lambda n:440*2**((n-69)/12)
H=[([48,55],[72,76,79,76,84,79,76,79]),([53,57],[72,77,81,77,84,81,77,81]),([55,59],[74,79,83,79,86,83,79,74]),([48,55],[72,76,79,84,79,76,72,76])]
K=[([45,52],[69,0,72,0,76,75,76,0]),([41,48],[69,0,72,0,77,76,72,0]),([44,52],[68,0,71,0,76,75,71,0]),([45,51],[69,0,75,0,72,0,69,0])]
q=.25;i=0
while i*q<J['dur']-.2:
    t=i*q;md=next((z for a,b,z in J['mu'] if a<=t<b),'none');bar=(i//8)%4;s=i%8
    if md in('happy','sneak'):
        A=(H if md=='happy' else K)[bar]
        if A[1][s]:add(M,t,box(m(A[1][s])),.13)
        if s%2==0:add(M,t,plk(m(A[0][(s//2)%2])),.24)
        if md=='happy' and s%2:add(M,t,lp(nz(.05),2)*env(tt(.05),.001,70),.12)
    elif md=='chase':
        n0=[45,45,48,43][bar];add(M,t,plk(m(n0+(12 if s%2 else 0)),.2),.34);add(M,t+q/2,plk(m(n0+7),.15),.18)
        if s%4==0:add(M,t,sweep(130,45,.18)*env(tt(.18),.002,14),.7)
        if s%4==2:add(M,t,lp(nz(.12),2)*env(tt(.12),.001,30),.4)
        add(M,t,box(m([69,72,76,72,81,76,72,76][s]+[0,0,3,-2][bar])),.09)
    elif md=='tense':
        add(M,t,plk(m([33,33,34,33][bar] if s%4<3 else 36),.3),.36)
        if s%4==0:add(M,t,box(m([81,82,81,80][bar])),.08)
    i+=1
mix=M+X*.75;mix=mix[:int(J['dur']*SR)];mix[-3000:]*=np.linspace(1,0,3000);mix=np.tanh(mix*1.25);mix*=.89/np.abs(mix).max()
w=wave.open(n+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes())
