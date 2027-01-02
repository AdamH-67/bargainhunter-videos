play(0,C('hook',1)-.05,62,sadp);play(C('hook',1),C('navy')-.05,84,pick(0));add(fx,W('hook',-2)-.05,thud(),.3)
surf(C('navy'),C('album')-.1,.032);gull(C('navy')+.7,.012);play(C('navy'),C('navy',1)-.05,84,pick(0));drone(C('navy',1),C('album')-.1,(45,52,57),.035);play(C('navy',1),C('album')-.05,58,sadp)
play(C('album'),C('post')-.05,76,pick(1));lite(C('album')+.4,.09,.35)
play(C('post'),C('kids')-.1,92,lofi);add(fx,C('post')+.1,whoosh(.35),.13);[add(fx,C('post',1)+.25+k*.45,pop(620+k*110),.26) for k in range(3)]
play(C('kids'),C('viral')-.1,66,soft(0));steps(C('kids')+.1,C('kids',1)-.1,.29,.18);k_=C('kids',1)+.1
while k_<C('kids',2)-.3:add(fx,k_,fade(nz(.34,1500,6000),.12,.15),.045);k_+=.52
[add(mus,C('kids',3),strg(x_,C('viral')-C('kids',3)-.15),.03) for x_ in(57,60,64,69)];lite(C('kids',3)+.3,.08,.5)
play(C('viral'),C('viral',1)-.05,96,lofi);[add(fx,C('viral')+.3+k*.14,pop(560+k*80),.2) for k in range(4)];play(C('viral',1),C('truth')-.1,60,organ)
add(fx,C('truth')-.05,whoosh(.3),.16);hit(C('truth')+.03,.5);drone(C('truth'),C('quote')-.05,(38,45,50),.045,.2)
play(C('quote'),C('whose')-.1,72,pick(0));cric(C('quote'),C('whose')-.2,.01);add(fx,W('quote',-3)-.05,thud(),.3)
drone(C('whose'),C('fam')-.1,(40,47,52),.05,.2);add(mus,C('whose')+.05,bell(64,3),.1);lite(W('whose',-1)+.1,.1,.4)
play(C('fam'),C('six')-.05,84,pick(1));cric(C('fam'),C('six')-.2,.008);[add(mus,C('fam',1),strg(x_,C('six')-C('fam',1)-.15),.03) for x_ in(60,64,67,72)]
hit(W('six',3)+.02,.5);play(C('six'),C('end')-.05,108,sunny);add(fx,W('six',3)+.2,crowdn(1.6),.06);surf(C('six',1),C('end')-.1,.035);gull(C('six',1)+.6,.014)
play(C('end'),C('end',1)-.02,76,pick(1));add(fx,C('end')+.1,crowdn(C('end',1)-C('end')),.03);play(C('end',1),TE-.1,66,soft(1));[add(mus,C('end',1),strg(x_,TE-C('end',1)-.2),.04) for x_ in(60,64,67,72,76)];lite(E('end')+.3,.16,.42)
