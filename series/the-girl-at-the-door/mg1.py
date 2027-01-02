R0=C('hurt')
rainy(0,C('shad',1),.05);rainy(C('shad',1),C('wren'),.025,1);rainy(C('wren'),C('how'),.05);rainy(C('how'),C('told'),.025,1);rainy(C('told'),C('toas'),.05);rainy(C('toas'),C('nine'),.018,1)
drone(.05,C('shad',1),(33,40,45),.05,.2);[knock(.55+k*.52,1.1) for k in range(4)];lite(.15,.1,.5,(69,72,76,74));riser(C('hook',1),C('hook',1)+1.4,.1);hit(C('hook',1)+1.5,1.0);heart(C('hook',1)+1.5,C('shad',1),.85,.5);hit(C('shad',1)+.02,.7)
play(C('name'),C('toas')-.05,72,soft(0));lite(C('told',1)+.05,.16,.42)
play(C('toas'),C('hurt')-.05,96,lofi);[munch(C('toas',1)+k*.42,2,.16) for k in range(int((C('hurt')-C('toas',1))/.42))];[add(fx,C('toas',1)+k*(C('hurt')-C('toas',1)-.6)/6,pop(480+k*70),.2) for k in range(6)]
play(C('hurt'),C('mine')-.05,66,soft(0));drone(C('mine'),C('nine'),(33,39,45),.05,.3);heart(C('mums'),C('nine'),.95,.5);riser(C('mine')+.6,C('mums'),.07);hit(C('mums')+.02,1.1)
for k in range(int((C('nine')-C('quie'))/.5)):add(fx,C('quie')+.1+k*.5,bell(108 if k%2 else 103,.08),.06)
play(C('nine'),C('toni')-.05,70,sadp);add(fx,C('cook'),fade(nz(C('sick')-C('cook'),900,5000),.2,.2),.022);[knock(C('cook')+.5+k*.6,.2) for k in range(4)];add(fx,C('sick')+.1,pop(700),.2);[add(fx,C('sick')+.5+k*.12,bell(90,.1),.04) for k in range(3)]
t_=C('brea')
while t_<C('both')-1.6:
    add(fx,t_+.1,fade(nz(1.1,250,1500),.5,.5),.022);add(fx,t_+1.5,fade(nz(1.2,180,900),.4,.7),.018);t_+=3.1
rainy(C('toni'),C('toni',1),.05);rainy(C('toni',1),C('wher'),.022,1);drone(C('toni'),C('wher'),(33,40,45),.05,.15);play(C('toni'),C('wher')-.1,64,sadp)
for k in range(int((C('wher')-C('toni',1))/.5)):add(fx,C('toni',1)+k*.5,bell(103 if k%2 else 108,.08),.05)
rainy(C('wher'),TE,.016,1);play(C('wher'),C('badg',1)-.05,92,tense);knock(C('badg',1)+.5,1.2);add(fx,C('badg',1)+.5,bell(86,.5),.1);hit(C('badg',1)+.52,.6)
drone(C('pict'),C('save',1),(33,39,45),.05,.4);heart(C('pict'),C('save',1),.72,.55);riser(C('what'),C('save',1),.13);add(fx,C('save',1),whoosh(.45),.3);hit(C('save',1)+.05,1.2)
play(C('save',1)+.1,TE-.2,76,soft(1));lite(E('save')+.3,.2,.45,(69,72,76,80));hit(E('save')+1.6,1.0);heart(E('save')+.6,TE-.5,1.0,.4)
