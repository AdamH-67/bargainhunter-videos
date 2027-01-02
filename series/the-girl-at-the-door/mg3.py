rainy(0,C('ligh'),.026);rainy(C('ligh'),C('ligh',1),.05);rainy(C('ligh',1),C('no'),.03,1);rainy(C('no'),C('told',1),.05);rainy(C('keys'),C('supp'),.05);rainy(C('supp'),C('coin'),.03,1);rainy(C('coin'),C('coin',1),.03)
m_=C('hook',1)/2;riser(.05,m_,.055);scr_=T(.9);add(fx,m_-.75,fade(.4*np.sin(2*np.pi*np.cumsum(2100-500*scr_/.9+60*np.sin(50*scr_))/SR)*.6+nz(.9,1500,6000)[:len(scr_)]*.12,.05,.2),.045);hit(m_,.7);engine(m_,C('ligh'),.03,46,46);engine(C('ligh'),W('keys',-1)+.15,.055,46,46);heart(m_,C('no'),.66,.4);drone(m_,C('no'),(33,39,45),.035,.4)
hit(C('no')+.05,.9);play(C('told'),C('keys')-.05,64,soft(0));beep(C('told',1),C('keys'),1.0,.03);add(fx,W('keys',-1)+.1,thud(),.8);add(fx,W('keys',-1)+.15,fade(nz(.8,100,700),.02,.6),.06)
play(C('supp'),C('coin')-.05,60,sadp);play(C('coin'),C('mum')-.1,66,soft(1));lite(C('coin')+.4,.14,.35);add(fx,C('coin',1)+1.0,bell(96,1.2),.12);lite(C('lend',1)+.1,.1,.4)
creak(C('mum')-.25,.5,.04);play(C('mum'),C('walk')-.05,68,soft(1));steps(C('hug'),C('hug')+.7,.13,.25);[add(mus,C('hug')+.7,strg(x_,C('walk')-C('hug')-.7),.03) for x_ in(60,64,67,72)]
play(C('walk'),C('nine')-.05,88,pick(1));step(C('walk'),C('nine'),.34,.16);gull(C('walk')+.5,.012)
drone(C('nine'),C('lett'),(33,39,45),.055,.35);heart(C('nine'),C('lett'),.8,.5);beep(C('nine'),C('lett'),.9,.03);hit(C('nine')+.03,.8)
play(C('lett'),C('ten')-.05,70,soft(0));[paper(C('lett')+.15+k*.27,.06) for k in range(int((C('on')-C('lett'))/.27))];lite(C('on')+.15,.16,.42);riser(C('ten'),W('ten',-2),.1);hit(W('ten',-2)+.02,1.0);lite(W('ten',-2)+.1,.18,.25,(72,76,79,84));play(W('ten',-2),C('slee')-.05,98,sunny);add(fx,W('year',-3)+.02,crowdn(1.8),.08);add(fx,W('year',-3),bell(96,1.2),.1)
box(C('slee')+.05,C('stre')-.1,.5,.09,1);play(C('slee'),C('stre')-.1,60,soft(0));cric(C('stre'),C('leav'),.018);cric(C('alwa',1),TE-.5,.016);play(C('stre'),C('leav')-.05,66,soft(1))
a_=W('ever',4)
for k in range(4):add(fx,a_+.35+k*.38,pop(560+k*90),.28);lite(a_+.38+k*.38,.11,.1,(72+k*3,76+k*3,79+k*3,84+k*3))
play(C('leav'),C('alwa',1)-.05,62,soft(0));lite(C('alwa',1)+.05,.2,.42,(76,79,84,88));play(C('alwa',1),TE-.1,66,soft(1));[add(mus,C('alwa',1),strg(x_,TE-C('alwa',1)-.2),.03) for x_ in(60,64,67,72,76)]
