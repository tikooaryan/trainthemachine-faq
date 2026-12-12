/* Scenes: one function per FAQ. Each builds its controls, starts a Clay renderer and returns {destroy}. */
(function(){
const SCN=window.SCN={};
const E=Clay.ease;
function el(tag,cls,html){const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e;}
function head(lb,title,sub){const h=el('div','hd','<b></b><span></span>');lb.appendChild(h);const set=(a,b)=>{h.querySelector('b').textContent=a;h.querySelector('span').textContent=b;};set(title,sub);return set;}
function pin(lb,cls){const p=el('div','pin'+(cls?' '+cls:''));lb.appendChild(p);return p;}
function stage(fig){const st=fig.querySelector('.stage');const cv=st.querySelector('canvas');const lb=st.querySelector('.labels');return {st,cv,lb};}

/* ---------- Q7: how ChatGPT picks the next word ---------- */
SCN.words=function(fig){
 const {cv,lb}=stage(fig);
 const ui=fig.querySelector('.sc-ui');
 const DATA={start:[['mat',.62],['sofa',.21],['floor',.12],['moon',.05]],
  mat:[['and',.34],['.',.31],['all',.2],['quietly',.15]],sofa:[['and',.36],['.',.33],['again',.19],['happily',.12]],
  floor:[['.',.38],['and',.3],['again',.2],['quietly',.12]],moon:[['?',.41],['!',.27],['somehow',.2],['and',.12]]};
 const X=[-2.4,-.8,.8,2.4];
 const c=Clay(cv,{cam:{pos:[0,4.1,7.3],target:[0,1.32,0],fl:2.95,aspect:1.6,lift:.25},uniforms:{uH:[0,0,0,0],uSel:-1,uPop:0},glsl:`
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 for(int i=0;i<4;i++){float fi=float(i);float x=-2.4+fi*1.6;float h=max(uH[i],.002);
  float s=abs(fi-uSel)<.5?1.+uPop*.1:1.;vec3 q=p-vec3(x,h*.5+(s-1.)*1.5,0.);
  r=U(r,vec2(sdRBox(q,vec3(.5*s,h*.5,.5*s),min(.22,h*.5)),1.+fi));}
 return r;}
vec3 matCol(float id,vec3 p){vec3 c=vec3(.93,.94,1.);
 if(id<1.5)c=vec3(.30,.53,.96);else if(id<2.5)c=vec3(.16,.76,.42);else if(id<3.5)c=vec3(.63,.33,.80);else if(id<4.5)c=vec3(.98,.40,.38);
 if(uSel>-.5&&id<4.5&&abs(id-1.-uSel)>.5)c=mix(c,vec3(.9,.91,.95),.62);return c;}`});
 ui.innerHTML='<div class="sent" aria-live="polite"><span class="ctx">The cat sat on the</span><span class="add"></span><span class="blank">___</span></div><div class="row"><button class="sbtn pri" data-a="auto">Let the AI choose</button><button class="sbtn" data-a="reset">Start over</button><span class="note">Tap a tower to pick the next word. Illustrative numbers.</span></div>';
 const add=ui.querySelector('.add'),blank=ui.querySelector('.blank'),note=ui.querySelector('.note');
 let cand=DATA.start,target=[0,0,0,0],step=0,busy=false,pop=0,sel=-1;
 const hd=head(lb,'Step 1 · The AI predicts the next word','Each tower is a word it could say next. Taller = more likely.');
 const tags=X.map((x,i)=>{const b=el('button','tower');b.innerHTML='<b></b><span></span>';b.onclick=()=>pick(i);lb.appendChild(b);return b;});
 function setCand(cs){cand=cs;target=cs.map(x=>x[1]*3.4);tags.forEach((t,i)=>{t.querySelector('b').textContent=Math.round(cs[i][1]*100)+'%';t.querySelector('span').textContent=cs[i][0];t.disabled=false;t.classList.remove('dim','on');});}
 function place(){const h=c.get('uH');tags.forEach((t,i)=>{const top=c.project([X[i],h[i]+.15,0]);const bot=c.project([X[i],0,.95]);t.style.left=bot.x+'px';t.style.top=bot.y+'px';t.querySelector('b').style.transform='translateY('+(top.y-bot.y)+'px)';t.style.opacity=h[i]>.05?1:0;});}
 function pick(i){if(busy||step>1)return;busy=true;sel=i;pop=1;c.set('uSel',i);tags.forEach((t,j)=>{t.classList.toggle('dim',j!==i);t.classList.toggle('on',j===i);});
  const w=cand[i][0];add.textContent+=(/^[.?!]$/.test(w)?'':' ')+w;
  setTimeout(()=>{target=[0,0,0,0];},650);
  setTimeout(()=>{step++;sel=-1;c.set('uSel',-1);
   if(step===1){setCand(DATA[w]||DATA.mat);busy=false;hd('Step 2 · It predicts again','Same idea, one word at a time. Pick the next one.');note.textContent=w==='moon'?'The AI rarely picks “moon”. Rare, not impossible. Pick again.':'Every word is a fresh prediction. Pick again.';}
   else{blank.textContent='';hd('Done · A sentence built from predictions','No looking up. Just one guess after another.');note.textContent='That’s all a language model does: score every possible next word, pick one, repeat. ChatGPT does it with far bigger towers, thousands of times a second.';busy=false;}
  },1250);go();}
 function auto(){if(busy||step>1)return;let r=Math.random(),a=0;for(let i=0;i<4;i++){a+=cand[i][1];if(r<=a)return pick(i);}pick(0);}
 function reset(){hd('Step 1 · The AI predicts the next word','Each tower is a word it could say next. Taller = more likely.');add.textContent='';blank.textContent='___';step=0;busy=false;sel=-1;c.set('uSel',-1);target=[0,0,0,0];setTimeout(()=>{setCand(DATA.start);note.textContent='Tap a tower to pick the next word. Illustrative numbers.';go();},450);go();}
 ui.querySelector('[data-a=auto]').onclick=auto;ui.querySelector('[data-a=reset]').onclick=reset;
 function go(){c.run((t,dt)=>{const h=c.get('uH').slice();let moving=false;const k=1-Math.pow(.0008,dt);
   for(let i=0;i<4;i++){h[i]=E(h[i],target[i],Clay.reduced?1:k);if(Math.abs(h[i]-target[i])>.002)moving=true;}
   c.set('uH',h);pop=Math.max(0,pop-dt*1.6);c.set('uPop',Math.sin(pop*Math.PI)*(pop>0?1:0));if(pop>0)moving=true;place();return moving;});}
 setCand(DATA.start);go();
 new ResizeObserver(place).observe(cv);
 return {destroy(){c.destroy();}};
};

/* ---------- Q5: the taxi-fare model, no code ---------- */
SCN.taxi=function(fig){
 const {cv,lb}=stage(fig);const ui=fig.querySelector('.sc-ui');
 const g=(h,m,s)=>Math.exp(-((h-m)**2)/(2*s*s));
 const fare=h=>Math.round(180+125*g(h,9,1.3)+145*g(h,18.5,1.5)+(h>=22?60:0));
 const AVG=255;
 const c=Clay(cv,{cam:{pos:[.1,4.3,8.2],target:[.1,1.25,0],fl:2.75,aspect:1.6,lift:.75},uniforms:{uX:-2,uBob:0,uSun:[-3,1,-3],uSunC:0,uBar:[2,2]},glsl:`
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 r=U(r,vec2(sdRBox(p-vec3(-1.,.07,0.),vec3(2.7,.07,1.05),.07),6.));
 vec3 q=p-vec3(0.,.145,0.);q.x=mod(q.x+.4,.8)-.4;r=U(r,vec2(max(sdRBox(q,vec3(.2,.012,.05),.012),abs(p.x+1.)-2.5),7.));
 vec3 t=p-vec3(uX,uBob+.1,0.);
 float body=sdRBox(t-vec3(0.,.55,0.),vec3(1.05,.27,.52),.22);float cab=sdRBox(t-vec3(-.12,.92,0.),vec3(.6,.24,.46),.2);
 r=U(r,vec2(smin(body,cab,.08),8.));
 r=U(r,vec2(sdRBox(t-vec3(-.12,.95,0.),vec3(.63,.13,.475),.1),9.));
 r=U(r,vec2(sdRBox(t-vec3(-.12,1.22,0.),vec3(.2,.07,.12),.05),10.));
 vec3 w=t-vec3(0.,.28,0.);w.x=abs(w.x)-.62;w.z=abs(w.z)-.46;r=U(r,vec2(sdCylZ(w,.27,.11,.05),11.));
 vec3 hl=t-vec3(1.06,.58,0.);hl.z=abs(hl.z)-.3;r=U(r,vec2(sdSphere(hl,.09),12.));
 r=U(r,vec2(sdSphere(p-uSun,.42),13.));
 float ha=max(uBar.x,.002),hp=max(uBar.y,.002);
 r=U(r,vec2(sdRBox(p-vec3(2.6,ha*.5,0.),vec3(.34,ha*.5,.34),min(.17,ha*.5)),14.));
 r=U(r,vec2(sdRBox(p-vec3(3.85,hp*.5,0.),vec3(.34,hp*.5,.34),min(.17,hp*.5)),15.));
 return r;}
vec3 matCol(float id,vec3 p){
 if(id<6.5)return vec3(.90,.91,.96);if(id<7.5)return vec3(1.);if(id<8.5)return vec3(1.,.80,.12);if(id<9.5)return vec3(.20,.26,.45);
 if(id<10.5)return vec3(.13,.14,.18);if(id<11.5)return vec3(.16,.17,.21);if(id<12.5)return vec3(1.,.97,.85);
 if(id<13.5)return mix(vec3(1.,.82,.15),vec3(.55,.58,.93),uSunC);if(id<14.5)return vec3(.84,.86,.92);return vec3(.16,.76,.42);}`});
 ui.innerHTML='<div class="legend"><span><i style="background:#c9ccd8"></i>Real fare <b class="ra"></b></span><span><i style="background:#22b05a"></i>AI’s guess <b class="rp"></b></span></div><div class="row"><label class="time">Time <b>9:00 am</b><input type="range" min="6" max="23.5" step=".5" value="9" aria-label="Time of day"></label><label class="sw"><input type="checkbox"><span></span>Teach it the time of day</label></div><p class="note" aria-live="polite"></p>';
 const rng=ui.querySelector('input[type=range]'),tb=ui.querySelector('.time b'),sw=ui.querySelector('.sw input'),note=ui.querySelector('.note');
 const ra=ui.querySelector('.ra'),rp=ui.querySelector('.rp');
 const hd=head(lb,'An AI guessing a taxi fare','It learns from past rides. Grey = the real fare. Green = the AI’s guess.');
 const pTaxi=pin(lb),pSun=pin(lb,'sun'),pA=pin(lb),pP=pin(lb,'grn'),knows=el('div','knows');lb.appendChild(knows);
 let H=9,on=false,x=-2,bob=0,bar=[0,0],sun=[-3,1,-3],sunc=0;
 function fmt(h){const hh=Math.floor(h)%24,m=h%1?'30':'00';return ((hh+11)%12+1)+':'+m+(hh<12?' am':' pm');}
 function tgt(){const a=fare(H),p=on?a+(H%2?4:-3):AVG;return {a,p};}
 function txt(){const {a,p}=tgt();tb.textContent=fmt(H);ra.textContent='₹'+a;rp.textContent='₹'+p;pTaxi.textContent='Ride at '+fmt(H);pSun.textContent=H>=19||H<6.5?'Night':'Time of day';pA.textContent='Real ₹'+a;pP.textContent='AI ₹'+p;knows.innerHTML=on?'<i class="y"></i>The AI knows the time of day':'<i></i>The AI doesn’t know the time';
  const off=Math.abs(a-p);note.textContent=on?(off<10?'Spot on. It learned that 9 am and 6:30 pm cost more, just from examples.':'Off by ₹'+off+'.'):'Off by ₹'+off+'. Without the time of day, it can only guess one average fare.';}
 function place(){const a=c.project([x,1.75,0]);pTaxi.style.left=a.x+'px';pTaxi.style.top=a.y+'px';const s=c.project([sun[0],sun[1]+.62,sun[2]]);pSun.style.left=s.x+'px';pSun.style.top=s.y+'px';
  const b1=c.project([2.6,bar[0]+.25,0]),b2=c.project([3.85,bar[1]+.25,0]);pA.style.left=b1.x+'px';pA.style.top=b1.y+'px';pP.style.left=b2.x+'px';pP.style.top=b2.y+'px';}
 function go(){bob=1;c.run((t,dt)=>{const k=1-Math.pow(.002,dt);const {a,p}=tgt();const tx=-3.1+(H-6)/17.5*4.3;
   x=E(x,tx,Clay.reduced?1:k);bar[0]=E(bar[0],a/105,Clay.reduced?1:k);bar[1]=E(bar[1],p/105,Clay.reduced?1:k);
   const ang=(H-6)/17.5*Math.PI;const ts=[-Math.cos(ang)*3.2-.6,1.+Math.sin(ang)*1.7,-2.6];for(let i=0;i<3;i++)sun[i]=E(sun[i],ts[i],Clay.reduced?1:k);
   sunc=E(sunc,H>=19||H<6.5?1:0,k);bob=Math.max(0,bob-dt*2);
   c.set('uX',x);c.set('uBob',Math.abs(Math.sin(t*14))*.045*bob);c.set('uBar',bar.slice());c.set('uSun',sun.slice());c.set('uSunC',sunc);place();
   return Math.abs(x-tx)>.003||Math.abs(bar[0]-a/105)>.003||Math.abs(bar[1]-p/105)>.003||bob>0;});}
 rng.oninput=()=>{H=+rng.value;txt();go();};sw.onchange=()=>{on=sw.checked;txt();go();};
 txt();go();new ResizeObserver(place).observe(cv);
 return {destroy(){c.destroy();}};
};
})();
