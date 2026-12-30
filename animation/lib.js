const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');
GlobalFonts.registerFromPath(__dirname+'/marker.ttf','Marker');GlobalFonts.registerFromPath(__dirname+'/pop.ttf','Pop');
const W=1080,H=1920,cv=createCanvas(W,H),c=cv.getContext('2d'),O='#2a1a33',PI=Math.PI;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,p)=>a+(b-a)*p;
const ease=p=>{p=cl(p);return p*p*(3-2*p)},back=p=>{p=cl(p);const k=1.9;return 1+(k+1)*(p-1)**3+k*(p-1)**2};
const sin=Math.sin,at=(t,a,d=.3)=>cl((t-a)/d);
const P=(fill,fn,lw=10,st=O)=>{c.beginPath();fn();if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=st;c.lineJoin=c.lineCap='round';c.stroke()}};
const R=(x,y,w,h,r,f,lw,st)=>P(f,()=>c.roundRect(x,y,w,h,r),lw,st);
const E=(x,y,a,b,f,lw,st)=>P(f,()=>c.ellipse(x,y,Math.max(a,.1),Math.max(b,.1),0,0,2*PI),lw,st);
const G=(x,y,s,r,fn,sy)=>{c.save();c.translate(x,y);c.rotate(r||0);c.scale(s,sy===undefined?s:sy);fn();c.restore()};
const T=(s,x,y,z,f,o={})=>{c.font=`${z}px ${o.font||'Pop'}`;c.textAlign=o.al||'center';c.textBaseline='middle';if(o.st){c.lineJoin='round';c.lineWidth=o.lw||z*.28;c.strokeStyle=o.st;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)};
const glow=(x,y,r,col,a=1)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');c.save();c.globalAlpha=a;c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
const bg=(a,b)=>{const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(-300,-300,W+600,H+600)};
const vig=(a=.6)=>{const g=c.createRadialGradient(540,1000,350,540,1000,1250);g.addColorStop(0,'rgba(10,4,30,0)');g.addColorStop(1,`rgba(10,4,30,${a})`);c.fillStyle=g;c.fillRect(-300,-300,W+600,H+600)};
function wrap(s,z,mw,font='Pop'){c.font=`${z}px ${font}`;const out=[];for(const q of s.split('\n')){let l='';for(const w of q.split(' ')){const n=l?l+' '+w:w;if(c.measureText(n).width>mw&&l){out.push(l);l=w}else l=n}out.push(l)}return out}
// words pop in one after another
function caption(s,t,o={}){const z=o.z||74,ls=wrap(s,z,880),lh=z*1.18;let i=0,y=(o.y||300)-lh*(ls.length-1)/2;for(const l of ls){c.font=`${z}px Pop`;const sp=c.measureText(' ').width;let x=540-c.measureText(l).width/2;for(const w of l.split(' ')){c.font=`${z}px Pop`;const ww=c.measureText(w).width,k=at(t,i*(o.sp??.09)-(o.now?1:0),.16);if(k>0)G(x+ww/2,y,.6+.4*back(k),0,()=>{c.globalAlpha=k;T(w,0,0,z,o.f||'#fff',{st:O})});x+=ww+sp;i++}y+=lh}}
function bubble(s,t,x,y,tx,ty,o={}){const k=at(t,0,.22);if(k<=0)return;const z=o.z||56,ls=wrap(s,z,o.w||620);c.font=`${z}px Pop`;const bw=Math.max(...ls.map(l=>c.measureText(l).width))+90,bh=ls.length*z*1.18+64;let n=Math.floor(t*(o.cps||26));
 G(x,y,back(k),0,()=>{const f=o.f||'#fff',dx=tx-x,dy=ty-y,m=Math.sign(dy)*(bh/2-8),bx=cl(dx*.4,-bw/2+80,bw/2-80);
 P(f,()=>{c.moveTo(bx-34,m);c.lineTo(dx,dy);c.lineTo(bx+34,m)});R(-bw/2,-bh/2,bw,bh,46,f);c.fillStyle=f;c.beginPath();c.moveTo(bx-29,m-Math.sign(dy)*8);c.lineTo(bx+29,m-Math.sign(dy)*8);c.lineTo(bx+25,m+Math.sign(dy)*17);c.lineTo(bx-23,m+Math.sign(dy)*17);c.fill();
 ls.forEach((l,i)=>{const q=l.slice(0,Math.max(0,n));n-=l.length+1;c.font=`${z}px Pop`;T(q,-c.measureText(l).width/2,(i-(ls.length-1)/2)*z*1.18+3,z,o.tc||O,{al:'left'})})})}
function eye(x,y,r,lx,ly,lid,pr=.5,white='#fff'){E(x,y,r,r*1.12,white,8);if(lid<1){const q=r*pr,px=x+lx*(r-q-3),py=y+ly*(r-q);E(px,py,q,q,O,0);E(px-q*.32,py-q*.36,q*.32,q*.32,'#fff',0)}
 if(lid>0){c.save();c.beginPath();c.ellipse(x,y,r+1,r*1.12+1,0,0,2*PI);c.clip();c.fillStyle=eye.skin;c.fillRect(x-r-6,y-r*1.2-4,2*r+12,2.4*r*lid);c.restore();P(null,()=>{const yy=y-r*1.12+2.24*r*Math.min(lid,.72);c.moveTo(x-r*.95,yy);c.quadraticCurveTo(x,yy+12*lid,x+r*.95,yy)},8);E(x,y,r,r*1.12,null,8)}}
function mouth(m,y,t){if(m=='smile')P(null,()=>{c.moveTo(-34,y-6);c.quadraticCurveTo(0,y+30,34,y-6)},9);
 else if(m=='grin')P('#7b2140',()=>{c.moveTo(-46,y-12);c.lineTo(46,y-12);c.quadraticCurveTo(38,y+38,0,y+38);c.quadraticCurveTo(-38,y+38,-46,y-12);c.closePath()},8);
 else if(m=='flat')P(null,()=>{c.moveTo(-28,y+4);c.lineTo(28,y+4)},9);
 else if(m=='sad')P(null,()=>{c.moveTo(-30,y+16);c.quadraticCurveTo(0,y-14,30,y+16)},9);
 else if(m=='o')E(0,y+6,17,21,'#7b2140',8);
 else if(m=='scream'){E(0,y+8,44,36+sin(t*40)*4,'#7b2140',9);E(0,y+26,22,12,'#ff7d8f',0)}
 else if(m=='wob')P(null,()=>{for(let i=0;i<=20;i++){const x=-44+i*4.4,yy=y+4+sin(i*1.05+t*22)*8;i?c.lineTo(x,yy):c.moveTo(x,yy)}},9);
 else if(m=='talk')E(0,y+6,26,6+18*Math.abs(sin(t*17)),'#7b2140',8)}
// wallet hero: feet at x,y
function wallet(x,y,s,t,o={}){const old=o.old,body=old?'#a58a76':'#c9713a',dark=old?'#836a5a':'#a2532a',sk=(o.shake||0)*sin(t*75)*6,br=1+sin(t*3.2)*.012,sq=o.sq||0,st=o.walk?sin(t*13):0;
 c.save();c.translate(x+sk,y+(o.walk?-Math.abs(st)*14:0));c.scale(s*(o.face||1)*(1+sq),s*(1-sq));c.rotate(o.rot||0);
 if(!o.noShadow)E(0,4,150,20,'rgba(20,8,40,.28)',0);
 if(!o.noLegs)for(const d of[-1,1]){const u=st*d*26;P(null,()=>{c.moveTo(60*d,-100);c.lineTo(60*d+u,-18)},16);E(60*d+u+10,-12,36,19,old?'#6a5560':'#e8434f',8)}
 c.save();c.translate(0,-95);c.scale(2-br,br);c.translate(0,95);
 if(o.cash)for(const[i,q]of[[-1,-.12],[0,.03],[1,.14]])G(i*62,-318,1,q,()=>{R(-50,-56,100,100,10,'#7ccf8d',8);T('£',0,-22,44,'#2f7a4a')});
 R(-158,-315,316,225,44,body);
 P(dark,()=>{c.moveTo(-158,-262);c.quadraticCurveTo(-158,-315,-112,-315);c.lineTo(112,-315);c.quadraticCurveTo(158,-315,158,-262);c.quadraticCurveTo(0,-225,-158,-262)});
 c.save();c.setLineDash([15,15]);R(-140,-298,280,190,32,null,5,old?'#d5c3ae':'#f2b27c');c.restore();
 R(104,-178,78,54,22,dark,9);E(134,-151,13,13,'#ffd257',6);
 if(old){G(-104,-128,1,-.2,()=>{R(-32,-24,64,48,6,'#7f9ec0',6);P(null,()=>{c.moveTo(-20,-24);c.lineTo(-20,-36);c.moveTo(18,24);c.lineTo(18,36)},5)});G(70,-306,1,.4,()=>{R(-44,-13,88,26,12,'#f4d3b0',6)})}
 eye.skin=dark;const b=o.lid??((t+(old?1.3:0))%3.1<.13?1:0),lx=o.lx||0,ly=o.ly||0,er=o.wide?54:46;
 if(old){E(-58,-218,48,44,O,6);P(null,()=>{c.moveTo(-100,-240);c.lineTo(-150,-285);c.moveTo(-20,-245);c.lineTo(60,-312)},7);eye(56,-218,er,lx,ly,Math.max(b,.28),.42)}
 else{eye(-56,-218,er,lx,ly,b,o.wide?.3:.5);eye(56,-218,er,lx,ly,b,o.wide?.3:.5)}
 const bw=o.brow||0;if(o.brow!==undefined)for(const d of[-1,1])P(null,()=>{c.moveTo(d*92,-290-bw*-14);c.lineTo(d*28,-290+bw*-14)},11);
 if(old){for(const d of[-1,1])P('#eee6dd',()=>{c.moveTo(0,-160);c.quadraticCurveTo(d*46,-184,d*84,-138);c.quadraticCurveTo(d*40,-140,0,-144);c.closePath()},7)}
 mouth(o.m||'smile',old?-126:-142,t);if(o.sweat){for(const i of[0,1]){const q=(t*1.3+i*.5)%1;E(-140+i*290,-300+q*70,9,14,`rgba(140,210,255,${1-q})`,0)}}
 c.restore();
 for(const[d,h]of[[-1,o.lh],[1,o.rh]]){const q=h||[d*205,-120+sin(t*3.2)*4];P(null,()=>{c.moveTo(d*152,-185);c.quadraticCurveTo((d*152+q[0])/2+d*32,(-185+q[1])/2+20,q[0],q[1])},16);E(q[0],q[1],21,21,body,8)}
 if(o.held)o.held();
 c.restore()}
function note(x,y,s,r,txt,sx=1){c.save();c.translate(x,y);c.rotate(r||0);c.scale(s*sx,s);R(-215,-110,430,220,18,'#8fdca0');R(-190,-86,380,172,10,null,5,'#4b9c66');if(txt){const ls=txt.split('\n');ls.forEach((l,i)=>{c.font='64px Marker';T(l,0,(i-(ls.length-1)/2)*66,Math.min(64,64*345/c.measureText(l).width),'#c21f3a',{font:'Marker'})})}else{E(0,0,62,62,'#c9f2d0',5,'#4b9c66');T('£20',0,3,50,'#2f7a4a');T('20',-145,-52,36,'#2f7a4a');T('20',145,55,36,'#2f7a4a')}c.restore()}
// the creature: evil 0..1, feet at x,y, unit radius ~150
function beast(x,y,s,t,e=0,o={}){const mix=(a,b)=>a.map((v,i)=>Math.round(lerp(v,b[i],e))),col=`rgb(${mix([255,143,190],[112,38,110])})`,n=26,br=1+sin(t*(4-e*2))*.03;
 c.save();c.translate(x+(o.shake||0)*sin(t*60)*7,y);c.scale(s*(o.face||1),s);E(0,4,150,22,'rgba(20,8,40,.3)',0);
 if(e>.4)for(const d of[-1,1])P('#ffe3b0',()=>{c.moveTo(d*60,-265);c.quadraticCurveTo(d*150,-300,d*128,-390);c.quadraticCurveTo(d*70,-370,d*22,-290)},9/Math.max(1,s*.7));
 const LW=10/Math.max(1,s*.62);
 for(const d of[-1,1]){const h=o.arms?[d*235,-250+sin(t*5+d)*25]:[d*178,-90+sin(t*4)*6];P(null,()=>{c.moveTo(d*120,-140);c.quadraticCurveTo(d*200,-130,h[0],h[1])},LW*2.6);E(h[0],h[1],26,26,col,LW);if(e>.4)for(const k of[-1,0,1])P('#ffe3b0',()=>{const a=-PI/2+k*.6;c.moveTo(h[0]+Math.cos(a-.25)*24,h[1]+sin(a-.25)*24);c.lineTo(h[0]+Math.cos(a)*50,h[1]+sin(a)*50);c.lineTo(h[0]+Math.cos(a+.25)*24,h[1]+sin(a+.25)*24)},LW*.7);E(d*62,-6,40,20,col,LW)}
 P(col,()=>{for(let i=0;i<=n*2;i++){const a=i/(n*2)*2*PI,rr=(i%2?150:126-e*14)*(1+.025*sin(t*7+i*2)),px=Math.cos(a)*rr,py=-148+sin(a)*rr*br;i?c.lineTo(px,py):c.moveTo(px,py)}c.closePath()},LW);
 eye.skin=col;const w=e>.4?'#ffe95c':'#fff',er=lerp(42,38,e);for(const d of[-1,1]){eye(d*50,-185,er,o.lx||0,o.ly||0,o.lid??((t%2.7)<.12?1:0),lerp(.68,.26,e),w);if(e>.4)P(null,()=>{c.moveTo(d*100,-246);c.lineTo(d*14,-206)},LW*1.7)}
 if(e<.4){E(-86,-134,18,11,'#ff6f9f',0);E(86,-134,18,11,'#ff6f9f',0);if(o.sad)P(null,()=>{c.moveTo(-18,-112);c.quadraticCurveTo(0,-132,18,-112)},8);else P('#7b2140',()=>{c.moveTo(-24,-132);c.lineTo(24,-132);c.quadraticCurveTo(0,-84-(o.talk?14*sin(t*18):0),-24,-132)},7);
  if(!o.noTag)G(0,-52,1,-.06,()=>{R(-58,-24,116,48,10,'#ffe95c',7);T('FREE',0,2,33,O)});for(const d of[-1,1])P('#8d6bff',()=>{c.moveTo(0,-288);c.lineTo(d*52,-318);c.lineTo(d*52,-262);c.closePath()},8);E(0,-289,12,12,'#8d6bff',7)}
 else{const op=o.talk?16+22*Math.abs(sin(t*13)):14;P('#3a0b2b',()=>{c.moveTo(-98,-130);c.quadraticCurveTo(0,-108,98,-130);c.quadraticCurveTo(84,-52+op*.6,0,-46+op*.6);c.quadraticCurveTo(-84,-52+op*.6,-98,-130)},LW);for(let i=-3;i<4;i++)P('#fff',()=>{const x=i*25,y=-120+5*(1-Math.abs(i)/3)*1.5;c.moveTo(x-12,y);c.lineTo(x,y+30);c.lineTo(x+12,y)},LW*.5)}
 c.restore()}
function room(day,o={}){day?bg('#ffd9a8','#ffb98a'):bg('#2f2560','#4a3479');
 const w=day?'rgba(255,255,255,.18)':'rgba(255,255,255,.035)';for(let i=-2;i<10;i++){c.fillStyle=w;c.fillRect(i*140,-300,70,1600)}
 c.fillStyle=day?'#c97e55':'#32205a';c.fillRect(-300,1230,1700,1000);c.fillStyle=O;c.fillRect(-300,1224,1700,10);
 if(!o.noWin){c.save();c.translate(0,120);R(745,560,250,300,20,day?'#9fe0ff':'#141238',12);if(day){glow(870,700,190,'rgba(255,245,170,.95)');E(870,700,48,48,'#fff3a0',0)}else{glow(880,660,170,'rgba(255,250,210,.5)');E(880,660,46,46,'#fff6cf',0);for(const[a,b]of[[785,610],[800,790],[945,800],[950,600]])E(a,b,4,4,'#fff',0)}P(null,()=>{c.moveTo(870,560);c.lineTo(870,860);c.moveTo(745,710);c.lineTo(995,710)},9);c.restore()}}
function bed(t,hero,o={}){R(165,790,750,560,60,'#8a5a9e');R(300,900,480,190,60,'#f6efff');hero();R(135,1130,810,250,50,'#5b8def');R(135,1130,810,66,40,'#bcd4ff');for(let i=0;i<5;i++)E(230+i*155,1285,20,20,'#7ba6f5',0);if(o.gap)c.fillStyle='#0d0820',c.fillRect(170,1380,740,o.gap);for(const x of[165,875])R(x,1375,40,o.gap?o.gap+30:60,10,'#6b437d',9)}
function door(t,o={}){const k=(o.bang||0)*sin(t*70)*9;G(540+k,0,1,0,()=>{R(-255,520,510,725,16,'#1c1238',12);if(o.open){c.fillStyle='#0f0a26';c.fillRect(-240,535,480,700);glow(0,900,330,'rgba(130,120,255,.35)');P('#8e5638',()=>{c.moveTo(-240,535);c.lineTo(-385,600);c.lineTo(-385,1290);c.lineTo(-240,1240);c.closePath()})}else{R(-228,545,456,698,8,'#a4633f');R(-170,600,340,230,16,'#8e5232',8);R(-170,935,340,240,16,'#8e5232',8);E(0,882,20,20,'#ffd257',8);E(0,882,8,8,O,0);E(180,890,25,25,'#ffd257',8)}})}
const cam=(z,x=540,y=960,sx=0,sy=0)=>{c.translate(540+sx,960+sy);c.scale(z,z);c.translate(-x,-y)};
module.exports={cv,c,W,H,O,PI,cl,lerp,ease,back,sin,at,P,R,E,G,T,glow,bg,vig,caption,bubble,eye,wallet,note,beast,room,bed,door,cam};
