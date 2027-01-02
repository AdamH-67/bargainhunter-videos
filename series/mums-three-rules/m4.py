drone(.05,C('driv'),(33,39,46),.06,.35);heart(.1,C('driv'),.8,.45);box(.15,C('hook',1),.44,.07);cric(.1,C('driv'),.02);[add(fx,C('hook',1)+.3+k*1.1,thud(),.6) for k in range(2)]
play(C('driv'),C('wait')-.05,132,drive);engine(C('driv'),C('wait'),.075,62,82);add(fx,C('driv')+.05,whoosh(.7),.18);siren(W('driv',6),C('wait')+.3,.018)
play(C('wait'),C('clim'),70,soft(0));cric(C('wait'),C('came'),.022);play(C('clim'),C('came')-.05,108,sneak);scrape(C('clim')+.3,C('came')-.3,.018)
lite(C('came')+.1,.12,.4);play(C('came'),C('crea')-.05,72,soft(1))
d_=C('crea',1)-C('crea')
for k in range(4):creak(C('crea')+k*d_/4+.03,.34,.06,120+k*12);knock(C('crea')+k*d_/4+.2,.5)
drone(C('crea'),C('so'),(33,39,45),.065,.45);heart(C('crea',1),C('thre'),.6,.55);creak(C('thre')-.05,.6,.06,110);box(C('thre')+.3,C('thre',1)+.4,.46,.07);riser(E('thre')-1.2,E('thre'),.09)
bolt(W('clik',0)-.02,1.1);bolt(W('clik',1)-.02,.9);hit(W('clik',1)+.1,.9)
play(C('so'),C('r1')-.05,92,tense);riser(C('so')+1.2,C('r1'),.1);hit(C('r1')+.02,1.0)
play(C('r1'),C('r3')-.05,128,drive);add(fx,W('r1',3)-.02,whoosh(.45),.3);lite(W('r1',3)+.1,.1,.2);hit(C('r2')+.02,1.0);ring(C('r2')+.02,W('r2',3),.1);add(fx,W('r2',3),thud(),.5)
hit(C('r3')+.02,1.0);drone(C('r3'),C('wher'),(33,40,45),.05,.2);heart(C('r3'),S('wher'),.8,.5);box(C('r3')+.4,C('tedd'),.46,.05)
riser(E('wher')-.1,W('door',3),.14);[knock(E('wher')+.15+k*.35,1.3) for k in range(int((W('door',3)-E('wher')-.2)/.35))]
boom(W('door',3)+.02,1.5);play(C('here'),C('keys')-.1,72,soft(1));lite(C('here')+.1,.16,.42,(76,79,84,88));[add(mus,W('door',3)+.5,strg(m_,C('keys')-W('door',3)-.5),.032) for m_ in(60,64,67,72,76)]
play(C('keys'),C('mann'),120,tense);[add(fx,C('keys')+.3+k*.3,bell(96,.2),.03) for k in range(5)];siren(C('keys')+.5,C('beds')-.2,.03);yip(C('mann')+.05,.13);[add(fx,C('mann')+.15+k*.22,bell(98+k%3*2,.5),.07) for k in range(6)];add(fx,C('mann'),pop(500),.25);hit(C('mann',1)+.03,.8);play(C('mann'),C('beds')-.05,112,sneak)
box(C('beds')+.1,C('open')-.1,.5,.1,1);play(C('beds'),C('open')-.1,70,soft(1));[paper(C('open')+.15*k,.07) for k in range(8)];add(fx,C('open')+.05,crowdn(1.6),.1);[add(fx,C('open')+.2+k*.27,pop(500+k*70),.13) for k in range(6)]
play(C('open'),C('keep')-.05,112,pick(1));lite(C('new')+.3,.1,.3);[add(fx,C('talk')+k*(C('keep')-C('talk'))/5.6,pop(700+(k%3)*160),.17) for k in range(5)]
box(C('keep')+.05,TE-.3,.36,.12,1);play(C('keep'),TE-.1,84,sunny);surf(C('keep')-.2,TE,.04);gull(C('keep')+.8,.03);yip(E('keep')+.3,.13);yip(E('keep')+.5,.11);lite(E('keep')+1.1,.16,.4,(79,84,88,91));add(fx,E('keep')+1.15,crowdn(1.8),.1)
