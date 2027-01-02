play(0,C('hook',1)-.05,72,sadp);steps(.2,C('hook',1)-.2,.56,.16);add(fx,0.05,crowdn(C('hook',1)),.03);drone(C('hook',1),C('ebay')-.05,(45,52,57,60),.05,.2);beep(C('hook',1)+.2,C('ebay')-.1,.95,.035)
play(C('ebay'),C('ebay',1)-.05,96,sneak);engine(C('ebay'),C('ebay',1),.02,44);add(fx,W('ebay',6)+.45,thud(),.3);play(C('ebay',1),C('away')-.05,70,organ);lite(C('ebay',1)+.2,.12,.4)
surf(C('away'),C('away',1),.04);gull(C('away')+.5,.012);play(C('away'),C('mitch')-.05,92,pick(0));cric(C('away',1),C('mitch')-.2,.01)
play(C('mitch'),C('mitch',1)-.05,92,sneak);add(fx,C('mitch',1)-.05,whoosh(.3),.16);play(C('mitch',1),C('mitch',2)-.03,120,sunny)
t_=C('mitch',1)
while t_<C('mitch',2)-.3:add(fx,t_,whoosh(.35),.07);t_+=.91
hit(C('mitch',2)+.03,.6);play(C('mitch',2),C('piano')-.05,104,ctry(1))
play(C('piano'),C('birth')-.1,66,soft(0));add(fx,C('piano',1)+.05,pop(880),.18);beep(C('piano',1)+.35,C('birth')-.4,1.2,.018)
play(C('birth'),C('birth',1)-.05,70,soft(0));beep(C('birth'),C('five')-.1,.9,.03);hit(C('birth',1)+.03,.55);drone(C('birth',1),C('five')-.1,(33,40,45,48),.055,.3);heart(C('birth',1),C('five')-.1,.85,.35);[add(mus,C('birth',2),strg(x_,C('five')-C('birth',2)-.1),.03) for x_ in(57,60,64)]
k_=C('five')
while k_<C('five',1)-.05:add(fx,k_,pop(1500),.14);k_+=.5
drone(C('five'),C('five',1),(33,45),.04,.2);play(C('five',1),C('five',2)-.03,60,sadp);riser(C('five',1)+.3,C('five',2),.07);lite(C('five',2)+.03,.16,.35,(72,76,79,84));play(C('five',2),C('three')-.1,64,soft(1));[add(mus,C('five',2),strg(x_,C('three')-C('five',2)-.1),.04) for x_ in(60,64,67,72,76)]
play(C('three'),C('long')-.05,124,drive);k_=C('three')
while k_<C('long')-.1:add(fx,k_,pop(1700),.07);k_+=.16
play(C('long'),C('sky')-.05,100,lofi);[add(fx,C('long')+.05+k*.12,pop(420+k*90),.2) for k in range(4)];add(fx,C('long')+.5,whoosh(.5),.12);hit(W('long',-1)+.02,.5)
play(C('sky'),C('sky',1)-.05,92,sneak);add(fx,W('sky',6)+.3,buzz(),.06)
def chop(t0,t1,g):
    t=T(t1-t0);x=nz(t1-t0,60,900)[:len(t)];t=t[:len(x)];add(fx,t0,fade(x*(.5+.5*np.sign(np.sin(2*np.pi*11*t)))*(.6+.4*np.sin(2*np.pi*11*t)),.3,.3),g)
chop(C('sky',1),C('one')-.05,.028);wind(C('sky',1),C('one')-.05,.035);riser(C('sky',1),C('skye'),.06);play(C('skye'),C('one')-.05,128,drive)
hit(C('one')+.03,.7);play(C('one'),C('end')-.05,112,sunny);add(fx,C('one')+.1,crowdn(C('end')-C('one')-.1),.1);lite(W('one',-3)+.25,.15,.3)
play(C('end'),C('end',1)-.05,80,sadp);wind(C('end',1),TE-.2,.03);riser(C('end'),C('end',1),.05);play(C('end',1),TE-.1,76,soft(1));[add(mus,C('end',1),strg(x_,TE-C('end',1)-.2),.045) for x_ in(60,64,67,72,79)];lite(E('end')+.25,.17,.4)
