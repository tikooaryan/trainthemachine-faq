/* ---------- shared: segmented buttons ---------- */
function seg(parent,opts,cur,on){const g=el('div','segm');g.setAttribute('role','group');opts.forEach(([k,label])=>{const b=el('button','',label);b.type='button';b.setAttribute('aria-pressed',k===cur);b.onclick=()=>{g.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));on(k);};g.appendChild(b);});parent.appendChild(g);return g;}
function hold(c,frames){c.run(()=>--frames>0);}

/* ---------- Q2: dinner-table cards that flip ---------- */
SCN.talk=function(fig){
 const {cv,lb}=stage(fig);const ui=fig.querySelector('.sc-ui');const T=window.TALK;
 const COL={'Curiosity':[.80,.87,1],'Trust':[.80,.95,.86],'How it works':[.90,.84,.99],'Fairness':[1,.86,.85],'Boundaries':[1,.94,.74],'Future':[.85,.88,1],'Feelings':[1,.86,.93],'You first':[.83,.95,.90]};
 const c=Clay(cv,{cam:{pos:[0,1.9,6.3],target:[0,1.38,0],fl:2.85,aspect:1.6,lift:.1},uniforms:{uRot:0,uHue:[.8,.87,1],uLift:0},glsl:`
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 vec3 q=p-vec3(0.,1.42+uLift,0.);q.xz=rot(uRot)*q.xz;q.yz=rot(-.08)*q.yz;
 r=U(r,vec2(sdRBox(q,vec3(1.8,1.08,.06),.06),1.));
 for(int i=0;i<3;i++){float fi=float(i);vec3 d=p-vec3(2.05-fi*.05,.05+fi*.1,-1.1);d.xz=rot(.35+fi*.12)*d.xz;r=U(r,vec2(sdRBox(d,vec3(.75,.04,.48),.04),2.+fi));}
 return r;}
vec3 matCol(float id,vec3 p){if(id<1.5)return uHue;if(id<2.5)return vec3(1.,.94,.74);if(id<3.5)return vec3(.80,.95,.86);return vec3(.90,.84,.99);}`});
 const hd=head(lb,'Dinner-table questions','Tap the card for a new one. Ask it tonight, and let your child answer first.');
 const card=el('button','tcard','<span class="ttag"></span><span class="tq"></span>');card.type='button';card.setAttribute('aria-label','Show another question');lb.appendChild(card);
 ui.innerHTML='<div class="row"><button class="sbtn pri" type="button">Another question →</button><span class="note cnt" aria-live="polite"></span></div>';
 const cnt=ui.querySelector('.cnt');let i=0,rot=0,busy=false,hue=COL[T[0][0]].slice(),lift=0;
 function fill(){card.querySelector('.ttag').textContent=T[i][0];card.querySelector('.tq').textContent=T[i][1];cnt.textContent='Question '+(i+1)+' of '+T.length;}
 function place(){const a=c.project([-1.8,1.42+lift,0]),b=c.project([1.8,1.42+lift,0]),t=c.project([0,2.5+lift,0]),d=c.project([0,.34+lift,0]);const w=b.x-a.x,h=d.y-t.y;
  card.style.left=(a.x+b.x)/2+'px';card.style.top=(t.y+d.y)/2+'px';card.style.width=w*.86+'px';card.style.height=h*.84+'px';card.style.fontSize=Math.max(13,w*.052)+'px';
  const k=Math.cos(rot);card.style.transform='translate(-50%,-50%) scaleX('+Math.max(.02,Math.abs(k))+')';card.style.opacity=Math.abs(k)<.08?0:1;}
 function flip(){if(busy)return;busy=true;let sw=false;const t0=performance.now();
  c.run(()=>{const s=Math.min(1,(performance.now()-t0)/(Clay.reduced?1:720));const e=s<.5?2*s*s:1-Math.pow(-2*s+2,2)/2;rot=e*Math.PI;lift=Math.sin(s*Math.PI)*.18;
   if(!sw&&s>=.5){sw=true;i=(i+1)%T.length;fill();hue=COL[T[i][0]]||hue;}
   const cur=c.get('uHue');c.set('uHue',cur.map((v,j)=>E(v,hue[j],.18)));
   if(s>=1){rot=0;busy=false;}c.set('uRot',rot);c.set('uLift',lift);place();return s<1;});}
 card.onclick=flip;ui.querySelector('.sbtn').onclick=flip;
 fill();c.set('uHue',hue);place();hold(c,2);new ResizeObserver(place).observe(cv);
 return {destroy(){c.destroy();}};
};

/* ---------- Q4: the lesson kit ---------- */
SCN.kit=function(fig){
 const {cv,lb}=stage(fig);const ui=fig.querySelector('.sc-ui');
 const IT=[['Objectives','What students will be able to do by the end, clear before you begin.'],['Short video','A few minutes that set up the idea for the whole class.'],['Hands-on activity','Students train and test a real model in the browser.'],['Quiz','A quick check of what stuck.'],['Slides','Ready to project, so you can lead from the front.'],['Teacher’s Corner','Notes and discussion prompts that only you can see.']];
 const SX=[-2.55,-1.55,-.52,.52,1.55,2.55],SY=[1.55,2.15,2.5,2.5,2.15,1.55],SH=['Goals','Video','Activity','Quiz','Slides','Teacher notes'];
 const c=Clay(cv,{cam:{pos:[0,3.3,7.2],target:[0,1.25,0],fl:2.45,aspect:1.6,lift:1.0},uniforms:{uA:[0,0,0,0],uB:[0,0,0,0],uSel:-1,uBob:0},glsl:`
vec3 slot(int i){if(i==0)return vec3(-2.55,1.55,-.2);if(i==1)return vec3(-1.55,2.15,-.2);if(i==2)return vec3(-.52,2.5,-.2);if(i==3)return vec3(.52,2.5,-.2);if(i==4)return vec3(1.55,2.15,-.2);return vec3(2.55,1.55,-.2);}
float popv(int i){if(i==0)return uA.x;if(i==1)return uA.y;if(i==2)return uA.z;if(i==3)return uA.w;if(i==4)return uB.x;return uB.y;}
float item(int i,vec3 q){
 if(i==0){vec3 a=vec3(q.x,q.z,q.y);return min(min(sdTorus(a,vec2(.34,.07)),sdTorus(a,vec2(.17,.06))),sdSphere(q,.07));}
 if(i==1){return sdRBox(q,vec3(.46,.31,.07),.07);}
 if(i==2){q.xz=rot(.6)*q.xz;q.xy=rot(.3)*q.xy;return sdRBox(q,vec3(.28),.09);}
 if(i==3){return sdSphere(q,.34);}
 if(i==4){float d=1e5;for(int k=0;k<3;k++){float fk=float(k);d=min(d,sdRBox(q-vec3(fk*.07-.07,fk*.13-.13,-fk*.05),vec3(.42,.05,.3),.04));}return d;}
 return sdRBox(q,vec3(.36,.27,.12),.06);}
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 float ob=sdRBox(p-vec3(0.,.42,0.),vec3(1.15,.42,.8),.12),ib=sdRBox(p-vec3(0.,.62,0.),vec3(.98,.5,.64),.08);
 r=U(r,vec2(max(ob,-ib),1.));
 for(int i=0;i<6;i++){float pv=popv(i);if(pv<.01)continue;vec3 s=slot(i);
  float b=abs(float(i)-uSel)<.5?uBob:0.;vec3 c=mix(vec3(0.,.55,0.),s,pv)+vec3(0.,b*.25,0.);float sc=.25+.75*pv;
  vec3 q=(p-c)/sc;r=U(r,vec2(item(i,q)*sc,2.+float(i)));
  if(i==1)r=U(r,vec2(sdSphere(q-vec3(0.,0.,.07),.09)*sc,8.));}
 return r;}
vec3 matCol(float id,vec3 p){if(id<1.5)return vec3(.87,.89,.98);if(id<2.5)return vec3(1.,.82,.16);if(id<3.5)return vec3(.98,.40,.38);if(id<4.5)return vec3(.16,.76,.42);if(id<5.5)return vec3(.63,.33,.80);if(id<6.5)return vec3(.30,.53,.96);if(id<7.5)return vec3(.18,.2,.27);return vec3(1.);}`});
 head(lb,'Every lesson comes ready to run','Tap anything in the kit to see what it does.');
 ui.innerHTML='<p class="note kitnote" aria-live="polite">Six things, ready before you walk into class.</p>';
 const note=ui.querySelector('.kitnote');let pop=[0,0,0,0,0,0],sel=-1,bob=0;
 const pins=IT.map((it,i)=>{const b=el('button','pin tap',it[0]);b.type='button';b.onclick=()=>{sel=i;bob=1;pins.forEach((x,j)=>x.classList.toggle('on',j===i));note.innerHTML='<b>'+it[0]+'.</b> '+it[1];go();};lb.appendChild(b);return b;});
 function place(){pins.forEach((b,i)=>{const sm=c.W<520,below=sm?(i!==2&&i!==3):(i===0||i===5);b.textContent=sm?SH[i]:IT[i][0];const p=c.project([SX[i],SY[i]+(below?-.5:.55)*Math.max(pop[i],.01),-.2]);b.style.left=p.x+'px';b.style.top=(p.y+(below?(sm?26:34):0))+'px';b.style.opacity=pop[i]>.6?1:0;});}
 const t0=performance.now();
 function go(){c.run(()=>{const el2=(performance.now()-t0)/1000;let more=false;for(let i=0;i<6;i++){const tg=Clay.reduced?1:Math.min(1,Math.max(0,(el2-.3-i*.16)/.55));const v=1-Math.pow(1-tg,3);pop[i]=v;if(tg<1)more=true;}
  bob=Math.max(0,bob-.035);if(bob>0)more=true;c.set('uA',pop.slice(0,4));c.set('uB',[pop[4],pop[5],0,0]);c.set('uSel',sel);c.set('uBob',Math.sin(bob*Math.PI));place();return more;});}
 go();new ResizeObserver(place).observe(cv);
 return {destroy(){c.destroy();}};
};

/* ---------- Q6: courses that sit inside the school year ---------- */
SCN.year=function(fig){
 const {cv,lb}=stage(fig);const ui=fig.querySelector('.sc-ui');
 const B={cbse:{on:[1,1,0],col:[.30,.53,.96],name:'CBSE',note:'CBSE Grades 6 and 7. From the 2026–27 session, CBSE adds Computational Thinking and AI for Classes 3 to 8, with about 100 hours suggested for Classes 6 to 8.'},
  icse:{on:[1,1,1],col:[.16,.76,.42],name:'ICSE',note:'ICSE Grades 6, 7 and 8, each course written for its own class.'},
  beg:{on:[1,0,0],col:[.63,.33,.80],name:'Beginner',note:'A beginner course for anyone aged 11 and up, whatever the board.'}};
 const XS=[-2.3,0,2.3],HS=[.3,.6,.9];
 const c=Clay(cv,{cam:{pos:[0,3.9,7.2],target:[0,.62,0],fl:2.75,aspect:1.6,lift:.3},uniforms:{uD:[0,0,0],uCol:[.3,.53,.96]},glsl:`
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 for(int i=0;i<3;i++){float fi=float(i);float x=-2.3+fi*2.3;float h=.3+fi*.3;
  r=U(r,vec2(sdRBox(p-vec3(x,h*.5,0.),vec3(1.0,h*.5,.75),.1),1.));
  float d=uD[i];if(d>.01){vec3 q=p-vec3(x,h+.17+(1.-d)*2.2,0.);q.xz=rot((1.-d)*1.2)*q.xz;r=U(r,vec2(sdRBox(q,vec3(.72,.16,.5)*(.4+.6*d),.1),2.));}}
 return r;}
vec3 matCol(float id,vec3 p){if(id<1.5)return vec3(.90,.91,.97);return uCol;}`});
 const hd=head(lb,'Courses that sit inside the school year','Pick a board. Each course lands on the class it’s written for.');
 const steps=[0,1,2].map(i=>{const p=pin(lb,'step');p.textContent='Class '+(6+i);return p;});
 const tiles=[0,1,2].map(()=>pin(lb,'tile'));
 ui.innerHTML='<p class="note ynote" aria-live="polite"></p>';const note=ui.querySelector('.ynote');
 let cur='cbse',d=[0,0,0],col=B.cbse.col.slice();
 seg(ui,[['cbse','CBSE'],['icse','ICSE'],['beg','Beginner, 11+']],cur,k=>{cur=k;d=[0,0,0];txt();go();});ui.appendChild(note);
 function txt(){const b=B[cur];note.textContent=b.note;tiles.forEach((t,i)=>t.textContent=cur==='beg'?'Beginner':b.name+' · Grade '+(6+i));}
 function place(){steps.forEach((s,i)=>{const p=c.project([XS[i],0,.95]);s.style.left=p.x+'px';s.style.top=(p.y+22)+'px';});
  tiles.forEach((t,i)=>{const p=c.project([XS[i],HS[i]+.6+(1-d[i])*2.2,0]);t.style.left=p.x+'px';t.style.top=p.y+'px';t.style.opacity=d[i]>.85?1:0;});}
 let t0=0;
 function go(){t0=performance.now();c.run(()=>{const s=(performance.now()-t0)/1000;let more=false;const on=B[cur].on;
   for(let i=0;i<3;i++){const tg=on[i]?Math.min(1,Math.max(0,(s-i*.18)/.6)):0;const e=tg<1?1-Math.pow(1-tg,3)*Math.cos(tg*7)*.9:1;d[i]=Clay.reduced?on[i]:(on[i]?Math.max(0,e):0);if(on[i]&&tg<1)more=true;}
   const tc=B[cur].col;const cc=c.get('uCol');c.set('uCol',cc.map((v,j)=>E(v,tc[j],.2)));c.set('uD',d.slice());place();return more||s<.6;});}
 txt();go();new ResizeObserver(place).observe(cv);
 return {destroy(){c.destroy();}};
};

/* ---------- Q8: an agent learning to cross the river ---------- */
SCN.river=function(fig){
 const {cv,lb}=stage(fig);const ui=fig.querySelector('.sc-ui');
 const ST=[-2.2,-1.1,0,1.1,2.2];
 const c=Clay(cv,{cam:{pos:[0,4.6,7.4],target:[0,.5,0],fl:2.75,aspect:1.6,lift:.3},uniforms:{uAg:[-3.5,.45,0],uSq:0,uSp:[0,0],uWin:0},glsl:`
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 r=U(r,vec2(sdRBox(p-vec3(0.,.05,0.),vec3(2.85,.05,1.2),.05),1.));
 vec3 b=p;b.x=abs(b.x)-3.6;r=U(r,vec2(sdRBox(b-vec3(0.,.2,0.),vec3(.8,.2,1.2),.14),2.));
 for(int i=0;i<5;i++){float x=-2.2+float(i)*1.1;r=U(r,vec2(sdCylY(p-vec3(x,.16,0.),.36,.12,.08),3.));}
 vec3 a=p-uAg;a.y/=1.-uSq*.3;a.x/=1.+uSq*.15;
 float body=smin(sdSphere(a,.33),sdSphere(a-vec3(0.,.38,0.),.24),.12);r=U(r,vec2(body,4.));
 vec3 e=a-vec3(0.,.42,.2);e.x=abs(e.x)-.09;r=U(r,vec2(sdSphere(e,.045),5.));
 r=U(r,vec2(sdCylY(p-vec3(3.9,.85,-.5),.04,.48,.02),5.));
 r=U(r,vec2(sdRBox(p-vec3(4.15,1.15,-.5),vec3(.25,.15,.03),.03),6.));
 if(uSp.y>.01){vec3 s=p-vec3(uSp.x,.1,0.);r=U(r,vec2(sdTorus(s,vec2(.25+uSp.y*.75,.05*(1.-uSp.y)+.005)),7.));}
 return r;}
vec3 matCol(float id,vec3 p){if(id<1.5)return vec3(.55,.74,.98);if(id<2.5)return vec3(.62,.86,.62);if(id<3.5)return vec3(.80,.81,.86);if(id<4.5)return mix(vec3(.52,.58,.95),vec3(.16,.76,.42),uWin);if(id<5.5)return vec3(.13,.14,.18);if(id<6.5)return vec3(1.,.82,.16);return vec3(.85,.93,1.);}`});
 head(lb,'An AI agent learning to cross the river','It learns by trying. More training, fewer splashes.');
 const pS=pin(lb,'step'),pG=pin(lb,'step'),pA=pin(lb);pS.textContent='Start';pG.textContent='Goal';pA.textContent='Agent';
 ui.innerHTML='<div class="row"><label class="time">Training <b class="rv">10 rounds</b><input type="range" min="0" max="100" step="10" value="10" aria-label="Training rounds"></label><button class="sbtn pri go" type="button">Watch it try</button></div><p class="note rnote" aria-live="polite">Set how much it has trained, then watch it try.</p>';
 const rng=ui.querySelector('input'),rv=ui.querySelector('.rv'),note=ui.querySelector('.rnote'),btn=ui.querySelector('.go');
 let ag=[-3.5,.45,0],sq=0,sp=[0,0],win=0,busy=false,tries=0;
 rng.oninput=()=>{rv.textContent=rng.value+' rounds';};
 function place(){const s=c.project([-3.6,.45,.9]),g=c.project([3.9,1.6,-.5]),a=c.project([ag[0],ag[1]+.95,0]);pS.style.left=s.x+'px';pS.style.top=(s.y+26)+'px';pG.style.left=g.x+'px';pG.style.top=g.y+'px';pA.style.left=a.x+'px';pA.style.top=a.y+'px';pA.style.opacity=ag[1]>0&&win<.5?1:0;}
 function attempt(){if(busy)return;busy=true;btn.disabled=true;tries++;const R=+rng.value;
  const reach=R>=90?5:Math.max(0,Math.min(4,Math.floor(R/20+Math.random()*1.3)));
  const path=[-3.5,...ST,3.55];const last=reach>=5?6:reach+1;const seq=[];for(let i=0;i<last;i++)seq.push([path[i],path[i+1]]);
  ag=[-3.5,.45,0];win=0;let k=0,s=0,phase='hop',fallT=0;const HOP=Clay.reduced?.05:.42;
  note.textContent='Try '+tries+' · '+R+' rounds of training…';
  c.run((t,dt)=>{if(phase==='hop'){s+=dt/HOP;const [a,b]=seq[k];const e=Math.min(s,1);
     const ya=a<-3?.45:.45,yb=(k===seq.length-1&&reach>=5)?.45:.45;ag[0]=a+(b-a)*e;ag[1]=ya+(yb-ya)*e+Math.sin(e*Math.PI)*.75;sq=e>.92?(e-.92)*6:0;
     if(s>=1){s=0;k++;sq=.45;if(k>=seq.length){if(reach>=5){phase='win';}else{phase='fall';sp=[ag[0],0];}}}}
    else if(phase==='fall'){fallT+=dt;ag[1]=.45-Math.min(1,fallT*1.6)*.9;ag[0]+=dt*.35;sp[1]=Math.min(1,fallT*.9);sq=0;
     if(fallT>1.3){phase='end';sp=[0,0];note.textContent='Splash. With '+R+' rounds of training it slipped after stone '+reach+'. It remembers what went wrong. Train it more and try again.';}}
    else if(phase==='win'){fallT+=dt;win=Math.min(1,fallT*2);ag[1]=.45+Math.abs(Math.sin(fallT*7))*.35*(1-fallT/1.6);
     if(fallT>1.6){phase='end';ag[1]=.45;note.textContent='Crossed! After '+R+' rounds it has learned which moves work, by trial and error, not by being told.';}}
    else{busy=false;btn.disabled=false;btn.textContent='Try again';sq=0;}
    sq=Math.max(0,sq-dt*3);c.set('uAg',ag.slice());c.set('uSq',sq);c.set('uSp',sp.slice());c.set('uWin',win);place();return phase!=='end'||busy;});}
 btn.onclick=attempt;c.set('uAg',ag);place();hold(c,2);new ResizeObserver(place).observe(cv);
 return {destroy(){c.destroy();}};
};

/* ---------- Q9: endless feed vs a lesson ---------- */
SCN.screens=function(fig){
 const {cv,lb}=stage(fig);const ui=fig.querySelector('.sc-ui');
 const MK=[[-3,'Start'],[-1,'Pause and reflect'],[1,'Try it'],[3,'Finish']];
 const c=Clay(cv,{cam:{pos:[0,3.4,7.6],target:[0,.95,0],fl:2.6,aspect:1.6,lift:.3},uniforms:{uScroll:0,uMix:0,uWalk:-3.6},glsl:`
float flag(vec3 q){return min(sdCylY(q-vec3(0.,.55,0.),.035,.55,.02),sdRBox(q-vec3(.24,.92,0.),vec3(.22,.14,.025),.025));}
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 float fy=-uMix*2.6,ly=-(1.-uMix)*2.6;
 vec3 f=p-vec3(0.,fy,0.);
 r=U(r,vec2(sdRBox(f-vec3(0.,.14,0.),vec3(4.2,.12,.55),.12),1.));
 vec3 q=f-vec3(0.,.62,0.);float cx=q.x-uScroll;q.x=mod(cx+.6,1.2)-.6;
 float e=smoothstep(4.15,3.45,abs(f.x));r=U(r,vec2(sdRBox(q,vec3(.38,.36,.05)*max(e,.001),.07*e),2.));
 vec3 l=p-vec3(0.,ly,0.);
 r=U(r,vec2(sdRBox(l-vec3(0.,.05,0.),vec3(3.9,.05,.5),.05),3.));
 r=U(r,vec2(flag(l-vec3(-3.,0.,-.15)),4.));
 vec3 ps=l-vec3(-1.,.42,-.1);ps.x=abs(ps.x)-.12;r=U(r,vec2(sdRBox(ps,vec3(.07,.3,.07),.06),5.));
 r=U(r,vec2(sdRBox(l-vec3(1.,.36,-.1),vec3(.26),.08),6.));
 r=U(r,vec2(flag(l-vec3(3.,0.,-.15)),7.));
 vec3 w=l-vec3(uWalk,.38,.25);r=U(r,vec2(smin(sdSphere(w,.2),sdSphere(w-vec3(0.,.26,0.),.14),.08),8.));
 return r;}
vec3 matCol(float id,vec3 p){if(id<1.5)return vec3(.24,.26,.33);
 if(id<2.5){float k=mod(floor((p.x-uScroll+.6)/1.2),5.);return k<1.?vec3(.98,.4,.38):k<2.?vec3(.30,.53,.96):k<3.?vec3(1.,.82,.16):k<4.?vec3(.63,.33,.8):vec3(.16,.76,.42);}
 if(id<3.5)return vec3(.92,.93,.98);if(id<4.5)return vec3(.16,.76,.42);if(id<5.5)return vec3(1.,.78,.12);if(id<6.5)return vec3(.30,.53,.96);if(id<7.5)return vec3(.98,.4,.38);return vec3(.52,.58,.95);}`});
 const hd=head(lb,'','');
 const pins=MK.map(m=>{const p=pin(lb);p.textContent=m[1];return p;});
 ui.innerHTML='<p class="note snote" aria-live="polite"></p>';const note=ui.querySelector('.snote');
 let mode='feed',mix=0,scroll=0,walk=-3.6,wt=0;
 seg(ui,[['feed','An app feed'],['lesson','A lesson']],mode,k=>{mode=k;wt=0;walk=-3.6;txt();go();});ui.appendChild(note);
 function txt(){if(mode==='feed'){hd('An app feed: built never to end','There’s always one more. Nothing ever tells you to stop.');note.textContent='Most apps are designed to keep children scrolling. The feed simply never runs out.';}
  else{hd('A lesson: built to end','It begins, it stops you to think, and then it finishes.');note.textContent='A Train the Machine lesson has a beginning, Pause and Reflect moments, and an end. Then the thinking moves off the screen.';}}
 function place(){pins.forEach((p,i)=>{const q=c.project([MK[i][0],1.45,-.15]);p.style.left=q.x+'px';p.style.top=q.y+'px';p.style.opacity=mix>.9?1:0;});}
 function go(){c.run((t,dt)=>{mix=E(mix,mode==='lesson'?1:0,Clay.reduced?1:1-Math.pow(.004,dt));
   if(mode==='feed'&&!Clay.reduced){scroll+=dt*1.1;}
   else{wt+=dt;const stops=[-3,-1,1,3];let x=-3.6,tt=wt;const seg2=[[-3.6,-3],[-3,-1],[-1,1],[1,3]];for(let i=0;i<4;i++){const [a,b]=seg2[i];const dur=Math.abs(b-a)/1.6;if(tt<dur){x=a+(b-a)*(tt/dur);break;}tt-=dur;x=b;if(tt<.7)break;tt-=.7;}walk=x;}
   c.set('uScroll',scroll);c.set('uMix',mix);c.set('uWalk',walk);place();
   return mode==='feed'?(!Clay.reduced||Math.abs(mix)>.002):(Math.abs(mix-1)>.002||walk<3-.001);});}
 txt();go();new ResizeObserver(place).observe(cv);
 return {destroy(){c.destroy();}};
};

/* ---------- Q10: the spark grows with every surprise ---------- */
SCN.spark=function(fig){
 const {cv,lb}=stage(fig);const ui=fig.querySelector('.sc-ui');
 const SU=[['A model fails','It got it wrong. Why?'],['A model suddenly works','Now it works. What changed?'],['The agent crosses the river','It made it. How did it learn that?']];
 const c=Clay(cv,{cam:{pos:[0,2.6,6.6],target:[0,1.38,0],fl:2.45,aspect:1.6,lift:.2},uniforms:{uSz:.75,uN:0},glsl:`
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 r=U(r,vec2(sdCylY(p-vec3(0.,.14,0.),.9,.14,.1),1.));
 float s=uSz;float w=sin(uT*3.1)*.06*s,w2=sin(uT*4.3+1.)*.08*s,w3=sin(uT*5.7+2.)*.1*s;
 vec3 q=p-vec3(0.,.28,0.);
 float f=sdSphere(q-vec3(0.,.5*s,0.),.5*s);
 f=smin(f,sdCapsule(q,vec3(0.,.7*s,0.),vec3(w,1.25*s,0.),.34*s),.2*s);
 f=smin(f,sdCapsule(q,vec3(w,1.2*s,0.),vec3(w2,1.7*s,0.),.18*s),.18*s);
 f=smin(f,sdCapsule(q,vec3(w2,1.6*s,0.),vec3(w3,2.05*s,0.),.06*s),.14*s);
 r=U(r,vec2(f,20.));
 for(int i=0;i<3;i++){float fi=float(i);if(uN>fi+.01){float a=uT*.9+fi*2.094;float k=min(uN-fi,1.);vec3 c=vec3(cos(a)*1.55,1.3+sin(uT*1.7+fi)*.25,sin(a)*1.0);r=U(r,vec2(sdSphere(p-c,.17*k),3.+fi));}}
 return r;}
vec3 matCol(float id,vec3 p){if(id<1.5)return vec3(.90,.91,.97);
 if(id>19.5){float h=clamp((p.y-.28)/(2.05*uSz),0.,1.);return mix(mix(vec3(1.,.92,.45),vec3(1.,.62,.16),smoothstep(.15,.55,h)),vec3(.98,.36,.3),smoothstep(.6,1.,h));}
 if(id<3.5)return vec3(.30,.53,.96);if(id<4.5)return vec3(.16,.76,.42);return vec3(.63,.33,.80);}`});
 const hd=head(lb,'Curiosity grows with every surprise','Tap each surprise and watch the spark grow.');
 ui.innerHTML='<div class="row spk"></div><p class="note knote" aria-live="polite">Every child already carries the spark. Each surprise gives it somewhere to go.</p>';
 const row=ui.querySelector('.spk'),note=ui.querySelector('.knote');let n=0,nT=0,sz=.75,idle=0;
 const btns=SU.map((s,i)=>{const b=el('button','sbtn',s[0]);b.type='button';b.onclick=()=>{b.disabled=true;nT++;note.textContent=s[1]+' The question is the spark.';if(nT===3){hd('That’s the spark: discovery, not novelty','Three surprises, three questions. That’s what keeps a child coming back.');rs.hidden=false;}go();};row.appendChild(b);return b;});
 const rs=el('button','sbtn','Start over');rs.type='button';rs.hidden=true;rs.onclick=()=>{nT=0;btns.forEach(b=>b.disabled=false);rs.hidden=true;hd('Curiosity grows with every surprise','Tap each surprise and watch the spark grow.');note.textContent='Every child already carries the spark. Each surprise gives it somewhere to go.';go();};row.appendChild(rs);
 function go(){idle=0;c.run((t,dt)=>{n=E(n,nT,Clay.reduced?1:1-Math.pow(.02,dt));sz=E(sz,.75+nT*.14,Clay.reduced?1:1-Math.pow(.05,dt));idle+=dt;c.set('uN',n);c.set('uSz',sz);return Clay.reduced?false:idle<14;});}
 go();
 return {destroy(){c.destroy();}};
};

/* ---------- Q11: one island vs a journey ---------- */
SCN.islands=function(fig){
 const {cv,lb}=stage(fig);const ui=fig.querySelector('.sc-ui');
 const IX=[-3.1,-1.05,1.05,3.1],IZ=[.25,-.25,.25,-.25],NM=['Numbers','Images','Sound','Teacher-guided'];
 const c=Clay(cv,{cam:{pos:[0,4.3,7.6],target:[0,.6,0],fl:2.7,aspect:1.6,lift:.3},uniforms:{uR:[1,0,0,0],uX0:0,uBr:0,uJ:0},glsl:`
vec3 ipos(int i){if(i==0)return vec3(uX0,0.,mix(0.,.25,uJ));if(i==1)return vec3(-1.05,0.,-.25);if(i==2)return vec3(1.05,0.,.25);return vec3(3.1,0.,-.25);}
float rise(int i){if(i==0)return uR.x;if(i==1)return uR.y;if(i==2)return uR.z;return uR.w;}
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 for(int i=0;i<4;i++){float rs=rise(i);if(rs<.01)continue;vec3 c=ipos(i);c.y=(rs-1.)*1.2;vec3 q=p-c;
  r=U(r,vec2(sdCylY(q-vec3(0.,.12,0.),.82,.12,.08),1.));r=U(r,vec2(sdCylY(q-vec3(0.,.3,0.),.74,.07,.06),2.));
  vec3 o=q-vec3(0.,.37,0.);float d;
  if(i==0){vec3 a=o;d=min(sdRBox(a-vec3(-.17,.17,0.),vec3(.16),.05),min(sdRBox(a-vec3(.17,.17,0.),vec3(.16),.05),sdRBox(a-vec3(0.,.5,0.),vec3(.16),.05)));r=U(r,vec2(d,uJ>.5?3.:7.));}
  else if(i==1){d=sdRBox(o-vec3(0.,.38,0.),vec3(.4,.32,.05),.06);r=U(r,vec2(d,4.));r=U(r,vec2(sdSphere(o-vec3(.12,.45,.06),.08),8.));}
  else if(i==2){d=sdSphere(o-vec3(0.,.25,0.),.22);vec3 t=o-vec3(0.,.25,0.);t=vec3(t.x,t.z,t.y);d=min(d,sdTorus(t,vec2(.42,.04)));r=U(r,vec2(d,5.));}
  else{vec3 a=o;d=smin(sdCapsule(a,vec3(0.,.1,0.),vec3(0.,.42,0.),.17),sdSphere(a-vec3(0.,.72,0.),.17),.06);r=U(r,vec2(d,6.));}}
 if(uBr>.01){for(int i=0;i<3;i++){vec3 a=ipos(i),b=ipos(i+1);vec3 m=(a+b)*.5;vec3 q=p-vec3(m.x,.28,m.z);float ang=atan(b.z-a.z,b.x-a.x);q.xz=rot(ang)*q.xz;r=U(r,vec2(sdRBox(q,vec3(.42*uBr,.04,.14),.03),2.5));}}
 return r;}
vec3 matCol(float id,vec3 p){if(id<1.5)return vec3(.96,.88,.70);if(id<2.2)return vec3(.55,.83,.55);if(id<2.7)return vec3(.85,.74,.58);if(id<3.5)return vec3(.30,.53,.96);if(id<4.5)return vec3(.63,.33,.80);if(id<5.5)return vec3(.16,.76,.42);if(id<6.5)return vec3(.52,.58,.95);if(id<7.5)return vec3(1.,.82,.16);return vec3(1.,.82,.16);}`});
 const hd=head(lb,'','');
 const pins=NM.map(n=>{const p=pin(lb);p.textContent=n;return p;});
 ui.innerHTML='<p class="note inote" aria-live="polite"></p>';const note=ui.querySelector('.inote');
 let mode='one',R=[1,0,0,0],x0=0,br=0,j=0;
 seg(ui,[['one','A free tool'],['trip','Train the Machine']],mode,k=>{mode=k;txt();go();});ui.appendChild(note);
 function txt(){if(mode==='one'){hd('A free tool: one great activity','Wonderful for an afternoon. Then what?');note.textContent='Free tools are excellent for a single activity. What schools told us they lacked was a path.';}
  else{hd('Train the Machine: a journey','Numbers, then images, then sound, with a teacher guiding the way.');note.textContent='Each lesson builds on the last and sits inside the school year. Not a collection of lessons. A journey.';}}
 function place(){pins.forEach((p,i)=>{const P=i===0?[x0,1.75,IZ[0]*j]:[IX[i],1.75,IZ[i]];const q=c.project(P);p.style.left=q.x+'px';p.style.top=q.y+'px';p.style.opacity=(i===0?1:R[i])>.9?1:0;});pins[0].textContent=j>.5?'Numbers':'One activity';}
 function go(){const t0=performance.now();c.run((t,dt)=>{const k=Clay.reduced?1:1-Math.pow(.01,dt);const s=(performance.now()-t0)/1000;const J=mode==='trip';
   j=E(j,J?1:0,k);x0=E(x0,J?-3.1:0,k);for(let i=1;i<4;i++)R[i]=E(R[i],J&&s>.25+i*.2?1:0,k);br=E(br,J&&s>1.1?1:0,k);
   c.set('uR',R.slice());c.set('uX0',x0);c.set('uBr',br);c.set('uJ',j);place();
   return Math.abs(j-(J?1:0))>.002||R.some((v,i)=>i&&Math.abs(v-(J?1:0))>.002)||Math.abs(br-(J?1:0))>.002||s<1.5;});}
 txt();go();new ResizeObserver(place).observe(cv);
 return {destroy(){c.destroy();}};
};

/* ---------- Hero: clay test face + clay network ---------- */
SCN.heroFace=function(box){
 const cv=el('canvas');cv.setAttribute('aria-hidden','true');box.innerHTML='';box.appendChild(cv);
 const c=Clay(cv,{cam:{pos:[0,1.5,4.6],target:[0,1.0,0],fl:2.75,aspect:1},uniforms:{uCol:[.3,.53,.96],uM:1,uYaw:0,uNod:0,uV:0,uRing:0},glsl:`
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 vec3 q=p-vec3(0.,1.05,0.);q.xz=rot(uYaw)*q.xz;q.yz=rot(uNod)*q.yz;
 r=U(r,vec2(sdSphere(q,.9),1.));
 vec3 e=q-vec3(0.,.22,.8);e.x=abs(e.x)-.28;r=U(r,vec2(sdSphere(e,.1),2.));
 vec3 m=q-vec3(0.,uM>0.?.02:-.5,.84);vec3 t=vec3(m.x,m.z,m.y);float d=sdTorus(t,vec2(.3,.055));d=max(d,uM*m.y+.06);r=U(r,vec2(d,2.));
 if(uRing>.01)r=U(r,vec2(sdTorus(p-vec3(0.,.02,0.),vec2(.75+uRing*.35,.06*uRing)),3.));
 return r;}
vec3 matCol(float id,vec3 p){if(id<1.5)return uCol;if(id<2.5)return vec3(.12,.13,.17);return uV>0.?vec3(.16,.76,.42):vec3(.98,.36,.34);}`});
 let col=[.3,.53,.96],target=col.slice(),yaw=0,nod=0,anim=null,ring=0,v=0;
 function set(cBlue,smile,verdict){target=cBlue?[.30,.53,.96]:[1,.82,.12];c.set('uM',smile?1:-1);v=verdict||0;c.set('uV',v);const t0=performance.now();
  c.run(()=>{const s=(performance.now()-t0)/1000;col=col.map((x,i)=>E(x,target[i],.2));c.set('uCol',col);
   if(v>0){nod=Math.sin(s*12)*.18*Math.max(0,1-s/1.1);yaw=0;}else if(v<0){yaw=Math.sin(s*13)*.3*Math.max(0,1-s/1.1);nod=0;}else{yaw=Math.sin(s*9)*.08*Math.max(0,1-s/.6);nod=0;}
   ring=v?Math.min(1,s*3):Math.max(0,ring-.1);c.set('uYaw',Clay.reduced?0:yaw);c.set('uNod',Clay.reduced?0:nod);c.set('uRing',ring);return s<1.2;});}
 return {set,destroy(){c.destroy();}};
};
SCN.heroNet=function(box){
 const cv=el('canvas');cv.setAttribute('aria-hidden','true');box.prepend(cv);
 const c=Clay(cv,{cam:{pos:[0,1.6,6.2],target:[0,1.3,0],fl:2.75,aspect:1.2},uniforms:{uBusy:0},glsl:`
vec3 nd(int i){float b=uBusy*.18;if(i==0)return vec3(-.9,2.25+sin(uT*9.)*b,0.);if(i==1)return vec3(.9,1.8+sin(uT*9.+1.)*b,0.);if(i==2)return vec3(-.9,1.35+sin(uT*9.+2.)*b,0.);if(i==3)return vec3(.9,.9+sin(uT*9.+3.)*b,0.);return vec3(-.9,.45+sin(uT*9.+4.)*b,0.);}
vec2 map(vec3 p){vec2 r=vec2(1e5,-1.);
 for(int i=0;i<4;i++)r=U(r,vec2(sdCapsule(p,nd(i),nd(i+1),.05+uBusy*.02),6.));
 for(int i=0;i<5;i++)r=U(r,vec2(sdSphere(p-nd(i),.3+uBusy*.04*sin(uT*12.+float(i))),1.+float(i)));
 return r;}
vec3 matCol(float id,vec3 p){if(id<1.5)return vec3(.30,.53,.96);if(id<2.5)return vec3(.16,.76,.42);if(id<3.5)return vec3(1.,.86,.15);if(id<4.5)return vec3(.98,.36,.34);if(id<5.5)return vec3(.63,.33,.80);return vec3(.48,.55,.93);}`});
 let busy=0,want=0;
 function setBusy(b){want=b?1:0;c.run(()=>{busy=E(busy,want,.12);c.set('uBusy',busy);return want===1||busy>.01;});}
 hold(c,2);
 return {busy:setBusy,destroy(){c.destroy();}};
};
