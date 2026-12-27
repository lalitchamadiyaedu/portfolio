const $=s=>document.querySelector(s),pages=[...document.querySelectorAll('section')],cv=$('canvas'),g=cv.getContext('2d'),reduced=matchMedia('(prefers-reduced-motion: reduce)'),PI=Math.PI;
let k=0,pending=false;

function go(n){scrollTo({top:(document.documentElement.scrollHeight-innerHeight)*n/end,behavior:reduced.matches?'instant':'smooth'})}
document.querySelectorAll('a[href^="#"]').forEach(a=>a.onclick=e=>{e.preventDefault();go(pages.indexOf($(a.hash)))})
$('#next').onclick=()=>go((k+1)%pages.length);$('#bio').onclick=()=>$('#toolkit').showModal();
let prev=-1,output=false
const samples=JSON.parse($('#examples').textContent)
function renderCode(){
if(!samples[k])return
let [file,code,result]=samples[k],pre=$('pre')
$('.bar strong').textContent=output?'Sample output':file
$('#toggle').textContent=output?'View code':'View output'
$('#status').textContent=output?'Preview':'Example snippet'
pre.replaceChildren()
$('#toggle').hidden=!result
;(output?result:code).split('\n').forEach((line,i)=>{
let num=document.createElement('span');num.textContent=i+1;pre.append(num)
for(let token of line.split(/("[^"]*"|\b(?:def|class|from|import|return|SELECT|FROM|WHERE|ORDER BY|LIMIT|TRUE|main|h1|nav|a)\b|\b\w+(?=\())/g)){
if(!token)continue
if(output||!/^("|\w+$)/.test(token))pre.append(token)
else{let word=document.createElement(token.startsWith('"')?'u':line.includes(token+'(')?'i':'b');word.textContent=token;pre.append(word)}
}pre.append('\n')})
}
$('#toggle').onclick=()=>{output=!output;renderCode()}
const end=pages.length-1, count=end-2
$('#track').style.height=pages.length*100+'vh'
let names=['Home','Projects','Projects','Projects','About','Contact'],mapping=[0,1,2,3,end-1,end]
const titles=['Hello, world!',...pages.slice(1,-2).map(p=>p.dataset.key),'About me','Say hello!']
function syncBank(){
  const base=k===0?0:Math.min(Math.floor((k-1)/3)*3,Math.max(0,Math.floor((count-1)/3)*3))
  for(let i=1;i<=3;i++){
    const idx=base+i
    mapping[i]=idx<=count?idx:-1
    names[i]=idx<=count?titles[idx]:'All'
    keys[i].title=idx<=count?pages[idx].querySelector('h2').textContent:'All projects'
    keys[i].setAttribute('aria-label',keys[i].title+' key, '+i)
  }
}
document.querySelectorAll('[data-open]').forEach(b=>b.onclick=()=>document.getElementById(b.dataset.open).showModal())
document.querySelectorAll('[data-page]').forEach(b=>b.onclick=()=>{$('#directory').close();go(+b.dataset.page)})
$('#enquiry form').onsubmit=async e=>{
  e.preventDefault()
  const form=e.target, button=form.querySelector('button'),status=$('#enquiry [role=status]')
  button.disabled=true
  try{
    const response=await fetch(form.action,{method:'POST',body:new FormData(form)})
    const data=await response.json()
    if(data.ok){form.reset();status.textContent='Thanks! Your message was received.'}
    else status.textContent=data.error
  }catch{status.textContent='Unable to send. Please retry or use email.'}
  finally{button.disabled=false}
}
const icons=['M3 10L12 3L21 10V21H15V14H9V21H3Z','M2 20V5M2 16H22V20M2 12H9V16M10 16V9H19Q22 9 22 12V16M7 9A1.6 1.6 0 1 1 3.8 9A1.6 1.6 0 1 1 7 9','M2 4Q8 3 12 6Q16 3 22 4V20Q16 19 12 22Q8 19 2 20ZM12 6V22','M1 9L12 4L23 9L12 14ZM5 11V17Q12 22 19 17V11M23 9V16','M16.5 7A4.5 4.5 0 1 1 7.5 7A4.5 4.5 0 1 1 16.5 7M4 21Q4 14 12 14Q20 14 20 21','M2 5H22V19H2ZM2 5L12 13L22 5'].map(v=>new Path2D(v))
let hover=-1,pressed=-1,enabled=false,audio
function sound(i){if(!enabled)return;const o=audio.createOscillator(),v=audio.createGain();o.type='triangle';o.frequency.value=[330,392,440,494,554,659][i];v.gain.setValueAtTime(.12,audio.currentTime);v.gain.exponentialRampToValueAtTime(.001,audio.currentTime+.16);o.connect(v).connect(audio.destination);o.start();o.stop(audio.currentTime+.18)}
function toggleSound(){audio??=new AudioContext();audio.resume();enabled=!enabled;$('#sound').setAttribute('aria-pressed',enabled);$('#sound span').textContent=enabled?'Sound on':'Sound off';keys[6].setAttribute('aria-pressed',enabled);sound(mapping.indexOf(k));queue()}
$('#sound').onclick=toggleSound
function hit(i){if(i===6)return toggleSound();if(mapping[i]<0)return $('#directory').showModal();pressed=i;queue();go(mapping[i]);setTimeout(()=>{pressed=-1;queue()},155)}
const keys=[...names,'Toggle sound'].map((name,i)=>{
let el=document.createElement('button');el.setAttribute('aria-label',i<6?name+' key, '+(i+1):name);el.title=name;el.onclick=()=>hit(i)
el.onpointerenter=e=>{if(e.pointerType==='mouse'){hover=i;queue()}}
el.onpointerleave=()=>{hover=-1;queue()};$('#pad').append(el);return el})
addEventListener('keydown',e=>{if(!e.repeat&&!e.ctrlKey&&!e.altKey&&!e.metaKey&&!document.querySelector('dialog[open]')&&/^[1-6]$/.test(e.key))hit(+e.key-1)})
document.querySelectorAll('.code').forEach(b=>b.onclick=()=>{output=false;renderCode();$('#preview').showModal()})
function box(x,y,w,h,r,color){g.fillStyle=color;g.beginPath();g.roundRect(x-w/2,y-h/2,w,h,r);g.fill()}
function grad(x,y,X,Y,...colors){let gr=g.createLinearGradient(x,y,X,Y);colors.forEach((c,i)=>gr.addColorStop(i/(colors.length-1),c));return gr}
function text(s,x,y,size,col,font='monospace',weight=600){g.fillStyle=col;g.font=weight+' '+size+'px '+font;g.textAlign='center';g.textBaseline='middle';g.fillText(s,x,y)}
function draw(){
pending=false
const W=innerWidth,H=innerHeight,d=Math.min(devicePixelRatio,2),m=W<=800&&H>=W,t=Math.max(0,Math.min(end,end*scrollY/(document.documentElement.scrollHeight-H)))
k=Math.round(t)
const f=t%1,u=reduced.matches?Math.round(f):f*f*(3-2*f),sweep=reduced.matches?0:Math.sin(f*PI)**2
const ix=n=>n===0?0:n>=end-1?5-end+n:1+(n-1)%3;let mix=a=>a[ix(Math.floor(t))]*(1-u)+a[ix(Math.ceil(t))]*u
pages.forEach((p,i)=>{let active=i===k;p.inert=!active;p.classList.toggle('active',active);p.style.opacity=reduced.matches?+active:Math.max(0,Math.min(1,(.5-Math.abs(t-i))*5));p.style.translate='0 '+(reduced.matches?0:(i-t)*H*.135)+'px'})
document.querySelectorAll('nav a').forEach((a,i)=>{if(k===end-1)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')})
$('#hint').textContent=k===end?'Back to top':k?'Continue':'Scroll to explore'
if(prev!==k){syncBank();if(prev!==-1)sound(mapping.indexOf(k));prev=k}
if(cv.width!==Math.round(W*d)||cv.height!==Math.round(H*d)){cv.width=Math.round(W*d);cv.height=Math.round(H*d)}
g.resetTransform();g.clearRect(0,0,cv.width,cv.height)
let sc=(m?Math.min(W/550,H/1270):Math.min(W/1120,H/730))*(1+sweep*.075)
let x=W*(m?.504:.745),y=H*(m?(H<710?.715:.696):.51)
let rot=mix([-.26,.19,-.13,.22,-.26,.10]),c=Math.cos(rot),s=Math.sin(rot),a=mix([.81,.86,.84,.77,.86,.83])-.19*sweep,b=Math.sqrt(1-a*a)
$('#tip').style.left=x+'px';$('#tip').style.top=(y+sc*(m?235:231))+'px'
function plane(z){g.setTransform(sc*c*d,sc*s*a*d,-sc*s*d,sc*c*a*d,d*x,d*(y-sc*z*b))}
function target(i,X,Y,Z,w,h){let el=keys[i],xx=X-w/2,yy=Y-h/2;el.style.width=w+'px';el.style.height=h+'px';el.style.transform='matrix('+[sc*c,sc*s*a,-sc*s,sc*c*a,x+sc*(c*xx-s*yy),y+sc*(a*(s*xx+c*yy)-b*Z)].join(',')+')'}
function slab(X,Y,z,h,w,l,r,edge,top,shrink=0){for(let j=0;j<h;j+=.94){plane(z+j);box(X,Y,w-shrink*j/h,l-shrink*j/h,r,edge)}plane(z+h);box(X,Y,w-shrink,l-shrink,r,top)}
function shadow(X,Y,w,h,blur,alpha){g.save();g.filter='blur('+Math.round(sc*d*blur)+'px)';box(X,Y,w,h,34,'rgba(20,15,40,'+alpha+')');g.restore()}
plane(-45);shadow(-7,25,402,352,24,.24);shadow(-2,7,392,347,8,.33)
if(!m){
plane(-11)
const xx=c*75+s*205,yy=(s*75-c*205)*a+11*b
g.setTransform(d*sc,0,0,d*sc,d*x,d*y)
for(let j of [0,1,2,3]){g.save();g.beginPath();g.moveTo(xx,yy);g.bezierCurveTo(xx+35*s,yy-74,185,-181,186,-240);g.bezierCurveTo(186,-295,91,-284,122,-224);g.bezierCurveTo(156,-158,325,-233,680,-260);g.strokeStyle=['#22183542','#1c1926','#3e394b','#635d71'][j];g.lineWidth=[18,14,11,2][j];if(!j){g.translate(0,11);g.filter='blur(6px)'}if(j===3)g.setLineDash([1,3]);g.stroke();g.restore()}
plane(-11);box(75,-187,30,50,7,grad(60,0,90,0,'#171523','#5d566a','#1e192b'));for(let j=0;j<5;j++)box(75,-191-j*4,30,2,1,'#171420')}
let black=grad(-205,0,205,0,'#100e19','#423c51','#24212e','#171423','#363143','#110f1c')
slab(0,0,-40,12,403,348,30,black,'#201c2d')
slab(0,0,-28,5,406,351,34,'#9480ff','#bcafff')
slab(0,0,-23,38,408,352,33,black,'#777387')
plane(16);box(0,0,404,348,31,grad(-180,-160,180,140,'#504b5e','#373342','#282532'))
for(let X of [-184,184])for(let Y of [-156,156]){box(X,Y,9,9,5,'#15141b');box(X,Y,6,6,3,'#8f8b98');box(X,Y,4,1.6,1,'#201d24')}
box(-47,-112,260,77,13,'#686471');box(-47,-113,260,76,13,'#14111e');box(-47,-113,247,62,8,'#141e22')
let glow='#9affd5'
g.save();g.shadowColor='#58ffaf88';g.shadowBlur=7
let face=['0011111100','0100000010','1001001001','1001001001','1000000001','1010000101','1001111001','0100000010','0011111100']
face.forEach((row,j)=>[...row].forEach((v,i)=>{if(v==='1')box(-150+i*3.6,-128+j*3.6,3.6,3.6,0,glow)}))
text(hover>=0&&hover<6?names[hover]:titles[k],-28,-114,19,glow)
g.restore()
for(let j=0;j<20;j++)box(-47,-142+j*3,242,1,0,'#03040930')
for(let j=0;j<6;j++)box(98,-135+j*9,5,5,3,mapping[j]===k?glow:'#22202b')
target(6,143,-113,44,69,69)
box(143,-112,74,74,37,'#14111e')
slab(143,-113,17,26,65,65,33,grad(111,0,176,0,'#191522','#716b7c','#373141','#13101c'),'#898393')
for(let j=0;j<40;j++){let q=2*PI*j/40;box(143+31*Math.cos(q),-113+31*Math.sin(q),2,2,1,'#1a1623')}
box(143,-113,59,59,30,grad(113,-143,170,-84,'#5e576e','#2a2635'))
g.save();g.translate(143,-113);g.rotate(enabled?.9:-.7);box(0,-20,4,12,2,enabled?glow:'#ede6ff');g.restore()
const mint=['#218c70','#66dfb6','#359f83','#207c6a','#a0ffda','#66ecc0'],purple=['#7061ab','#b1a4f6','#9180d2','#7163b2','#ddd6ff','#b6a2fc'],cream=['#a5a3ad','#efedf1','#c4c1c9','#a4a1ac','#ffffff','#e8e6eb']
plane(17);box(0,44,366,222,17,'#14131a')
for(let row=0;row<2;row++)for(let col=0;col<3;col++){
let i=row*3+col,X=(col-1)*120,Y=-10+row*108,active=mapping[i]===k,Z=20+sweep*(18+14*((i+1)%3)),height=pressed===i?13:active?23:hover===i?40:37
let palette=active?mint:[1,3,5].includes(i)?purple:cream
plane(18);box(X,Y,117,105,12,'#090812')
slab(X,Y,Z,height,115,102,13,grad(X-58,0,X+58,0,...palette.slice(0,4)),palette[4],18)
box(X,Y,94,81,12,grad(X-30,Y-46,X+24,Y+40,palette[4],palette[5]))
box(X,Y,87,74,10,grad(X-30,Y-40,X+30,Y+38,palette[5],palette[4]))
g.save();g.translate(X-16,Y-27);g.scale(1.34,1.34);g.lineWidth=2.15;g.strokeStyle='#24212e';g.lineJoin='round';g.lineCap='round';g.stroke(icons[i]);g.restore()
text(names[i],X,Y+19,15,'#24212e','Space, sans-serif',700);text(i+1,X-32,Y-26,11,'#514d61')
target(i,X,Y,Z+height,110,99);keys[i].setAttribute('aria-pressed',active)
}
}
function queue(){if(!pending){pending=true;requestAnimationFrame(draw)}}
addEventListener('scroll',queue);addEventListener('resize',queue);document.fonts.ready.then(queue);draw()
