const L=require('./lib.js'),{c,cv}=L,Pp=require('./parts.js'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),{createCanvas}=require('@napi-rs/canvas');
const [,,name,mode]=process.argv,sc=Pp[name],F=30;
function draw(s,t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.save();s.draw(t,s.d);c.restore();c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;if(s.cap)L.caption(s.cap,t,s);if(s.tag)L.G(150,145,1,-.05,()=>{L.R(-85,-34,170,68,20,'#ffe95c',8);L.T('PART '+s.tag,0,2,36,L.O)})}
if(mode=='sheet'){const fr=[];sc.forEach(s=>{for(const p of[.25,.62,.93])fr.push([s,s.d*p])});const cols=11,w=216,h=384,o=createCanvas(cols*w,Math.ceil(fr.length/cols)*h),x=o.getContext('2d');fr.forEach(([s,t],i)=>{draw(s,t);x.drawImage(cv,(i%cols)*w,Math.floor(i/cols)*h,w,h)});fs.writeFileSync(name+'.png',o.toBuffer('image/png'));process.exit()}
(async()=>{let T0=0;const ev=[],mu=[];for(const s of sc){for(const[a,...r]of s.fx||[])ev.push([T0+a,...r]);mu.push([T0,T0+s.d,s.mu]);T0+=s.d}
fs.writeFileSync(name+'.json',JSON.stringify({dur:T0,ev,mu}));execFileSync('python3',['audio.py',name]);
const p=spawn('ffmpeg',['-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r',''+F,'-i','-','-i',name+'.wav','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',name+'.mp4'],{stdio:['pipe','inherit','inherit']});
let k=0,st=0;for(const s of sc){for(;k/F<st+s.d-1e-6;k++){draw(s,k/F-st);if(!p.stdin.write(Buffer.from(cv.data())))await new Promise(r=>p.stdin.once('drain',r))}st+=s.d}
p.stdin.end();p.on('close',x=>console.log(name,'exit',x,T0.toFixed(1)+'s'))})();
