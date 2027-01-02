play(0,C('hook',1)-.05,96,lofi);n_=13;a_=.3;b_=C('hook',1)-C('hook')-.4
for k in range(n_):paper(a_+b_*(k+1)/14,.07)
play(C('hook',1),C('bus')-.05,92,sneak);add(fx,W('hook',-2)+.25,buzz(),.05)
engine(C('bus'),C('ny')-.05,.03,40,44);play(C('bus'),C('bus',1)-.05,76,soft(0));drone(C('bus',1),C('ny')-.05,(45,48,52),.05,.15);k_=C('bus',1)+.6
while k_<C('ny')-.5:add(fx,k_,pop(300+rng.random()*80),.16);k_+=.52
play(C('ny'),C('ny',1)-.05,112,drive);engine(C('ny'),C('ny',1)-.1,.018,60);play(C('ny',1),W('ny',-4)-.1,128,drive);add(fx,C('ny',1)+.05,crowdn(max(.6,W('ny',-4)-C('ny',1))),.06);hit(W('ny',-4)-.1,.6);add(fx,W('ny',-4)-.1,scratch(),.14);drone(W('ny',-4),C('surg')-.05,(36,43),.05,.3)
beep(C('surg'),C('surg',1)-.1,.95,.03);drone(C('surg'),C('surg',1)-.05,(45,52,57),.035);play(C('surg',1),C('high')-.05,60,sadp)
play(C('high'),C('high',1)-.03,88,lofi);riser(C('high'),W('high',5),.04);lite(W('high',6)+.3,.11,.3);play(C('high',1),C('out')-.05,84,rnb(1));lite(C('high',1)+.3,.08,.5)
play(C('out'),C('out',1)-.05,84,rnb(1));add(fx,C('out',1)+.08,whoosh(.35),.12);add(fx,W('out',-7)-.15,scratch(),.13);drone(C('out',1),C('that')-.05,(43,50),.04);add(fx,W('out',-6)+.45,thud(),.35)
wind(C('that')-.1,C('other')-.1,.05);cric(C('that'),C('other')-.2,.025)
play(C('other'),C('other',1)-.05,88,lofi);play(C('other',1),C('tik')-.05,116,sunny);[add(fx,W('other',k)-.1,pop(520+i*120),.26) for i,k in enumerate((-5,-4,-2))];add(fx,C('other',1)+.1,crowdn(C('tik')-C('other',1)-.1),.045)
x_=W('tik',-4)-.1;drone(C('tik'),x_,(36,43,48),.05,.2);riser(C('tik'),x_,.08);hit(x_,.7);play(x_,C('plat')-.05,100,rnb(1));add(fx,x_+.1,bell(88,1.4),.12)
lite(W('lot',-8)+.35,.12,.3);play(C('plat'),C('same')-.1,116,drive);riser(C('plat'),C('plat',1),.07);hit(W('plat',-1)+.02,.6);lite(W('plat',-1)+.45,.16,.3);add(fx,C('plat',1)+.2,crowdn(1.8),.08)
play(C('same'),C('end')-.1,84,lofi);engine(C('end'),TE-.5,.022,40,44);play(C('end'),C('end',1)-.03,66,sadp);play(C('end',1),TE-.1,96,rnb(1));lite(E('end')+.25,.15,.4)
