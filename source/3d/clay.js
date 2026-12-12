/* Clay: a tiny, dependency-free WebGL renderer for soft "clay" 3D scenes.
   Each scene is a signed-distance function (SDF) written in GLSL and drawn by ray marching,
   so it stays sharp at any screen size and weighs a few KB. */
(function(){
const HEAD=`#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
uniform vec2 uRes;uniform float uT;uniform vec3 uCam;uniform vec3 uTa;uniform float uFl;
float sdSphere(vec3 p,float r){return length(p)-r;}
float sdRBox(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float sdCapsule(vec3 p,vec3 a,vec3 b,float r){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-r;}
float sdCylZ(vec3 p,float r,float h,float rr){vec2 d=vec2(length(p.xy)-r+rr,abs(p.z)-h+rr);return min(max(d.x,d.y),0.)+length(max(d,0.))-rr;}
float sdCylY(vec3 p,float r,float h,float rr){vec2 d=vec2(length(p.xz)-r+rr,abs(p.y)-h+rr);return min(max(d.x,d.y),0.)+length(max(d,0.))-rr;}
float sdTorus(vec3 p,vec2 t){vec2 q=vec2(length(p.xz)-t.x,p.y);return length(q)-t.y;}
float smin(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
vec2 U(vec2 a,vec2 b){return a.x<b.x?a:b;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
vec3 srgb(vec3 c){return pow(c,vec3(2.2));}
`;
const TAIL=`
vec2 world(vec3 p){vec2 r=map(p);if(p.y<r.x)r=vec2(p.y,0.);return r;}
vec2 march(vec3 ro,vec3 rd){float t=.05;float m=-1.;for(int i=0;i<96;i++){vec2 h=world(ro+rd*t);if(h.x<.0012*t){m=h.y;break;}t+=h.x;if(t>40.)break;}return vec2(t,m);}
vec3 nrm(vec3 p){vec2 e=vec2(1.,-1.)*.0015;return normalize(e.xyy*world(p+e.xyy).x+e.yyx*world(p+e.yyx).x+e.yxy*world(p+e.yxy).x+e.xxx*world(p+e.xxx).x);}
float shadow(vec3 ro,vec3 rd){float r=1.,t=.03;for(int i=0;i<36;i++){float h=map(ro+rd*t).x;r=min(r,9.*h/t);t+=clamp(h,.02,.35);if(r<.002||t>9.)break;}return clamp(r,0.,1.);}
float ao(vec3 p,vec3 n){float o=0.,s=1.;for(int i=1;i<=5;i++){float h=.05*float(i)+.02;o+=(h-world(p+n*h).x)*s;s*=.72;}return clamp(1.-1.5*o,0.,1.);}
void main(){
 vec2 q=(gl_FragCoord.xy*2.-uRes)/uRes.y;
 vec3 ww=normalize(uTa-uCam),uu=normalize(cross(ww,vec3(0,1,0))),vv=cross(uu,ww);
 vec3 rd=normalize(q.x*uu+q.y*vv+uFl*ww);
 vec2 h=march(uCam,rd);vec3 col=vec3(1.);
 if(h.y>=0.){
  vec3 p=uCam+rd*h.x;vec3 n=nrm(p);vec3 L=normalize(vec3(-.55,1.,.45));
  float sh=shadow(p+n*.004,L);float oc=ao(p,n);
  if(h.y<.5){
   float lit=min(sh,1.)*oc;
   col=mix(srgb(vec3(.80,.83,.93)),vec3(1.),lit*.92+.08*smoothstep(0.,1.,lit));
   col=mix(col,vec3(1.),smoothstep(9.,22.,h.x));
  }else{
   vec3 base=srgb(matCol(h.y,p));
   float dif=clamp((dot(n,L)+.25)/1.25,0.,1.);
   float amb=.55+.45*n.y;
   float bou=clamp(-n.y,0.,1.)*.35+clamp(1.-p.y*1.4,0.,1.)*.06;
   float fre=pow(1.-max(dot(n,-rd),0.),3.);
   vec3 H=normalize(L-rd);float sp=pow(max(dot(n,H),0.),24.)*.10*sh;
   vec3 lin=vec3(1.03,1.,.96)*dif*(.25+.75*sh)*1.05+vec3(.86,.9,1.)*amb*.42*oc+vec3(1.)*bou*oc;
   col=base*lin+sp+fre*.18*oc*vec3(.9,.93,1.);
   if(h.y>19.5)col=base*(.82+.3*dif)+fre*.25*vec3(1.,.9,.6);
  }
 }
 col=pow(clamp(col,0.,1.),vec3(1./2.2));
 gl_FragColor=vec4(col,1.);
}`;
const VS='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';

function Clay(canvas,o){
 const gl=canvas.getContext('webgl',{antialias:false,alpha:false,preserveDrawingBuffer:false,powerPreference:'low-power'});
 if(!gl) throw new Error('nogl');
 let decl='';for(const k in o.uniforms){const v=o.uniforms[k];const n=Array.isArray(v)?v.length:1;decl+='uniform '+(n===1?'float':'vec'+n)+' '+k+';\n';}
 const src=HEAD+decl+o.glsl+TAIL;
 function sh(t,s){const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(x));return x;}
 let loc={};
 /* setup(): compile the shaders and upload the one big triangle. Runs at start, and again if the GPU context is restored. */
 function setup(){
  const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,src));gl.linkProgram(pr);
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(pr));
  gl.useProgram(pr);
  const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  const al=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(al);gl.vertexAttribPointer(al,2,gl.FLOAT,false,0,0);
  loc={};['uRes','uT','uCam','uTa','uFl',...Object.keys(o.uniforms)].forEach(k=>loc[k]=gl.getUniformLocation(pr,k));
 }
 setup();
 const S={u:Object.assign({},o.uniforms),cam:o.cam.pos.slice(),ta:o.cam.target.slice(),fl:o.cam.fl,t:0,scale:1,W:0,H:0,dead:false,lost:false};
 function fitCam(){const asp=S.W/Math.max(S.H,1),k=Math.max(.62,Math.min(1,asp/(o.cam.aspect||1.6)));S.flNow=S.fl*k;S.lift=(o.cam.lift||0)*(1-k)/.38;}
 function resize(){const r=canvas.getBoundingClientRect();if(!r.width)return;S.W=r.width;S.H=r.height;const d=Math.min(Math.max(window.devicePixelRatio||1,1.5),2)*S.scale;canvas.width=Math.round(r.width*d);canvas.height=Math.round(r.height*d);fitCam();draw();}
 function setU(k,v){const l=loc[k];if(!l)return;if(Array.isArray(v)){if(v.length===2)gl.uniform2fv(l,v);else if(v.length===3)gl.uniform3fv(l,v);else gl.uniform4fv(l,v);}else gl.uniform1f(l,v);}
 function draw(){if(S.dead||S.lost||!canvas.width)return;gl.viewport(0,0,canvas.width,canvas.height);gl.uniform2f(loc.uRes,canvas.width,canvas.height);gl.uniform1f(loc.uT,S.t);gl.uniform3fv(loc.uCam,S.cam);gl.uniform3fv(loc.uTa,[S.ta[0],S.ta[1]+(S.lift||0),S.ta[2]]);gl.uniform1f(loc.uFl,S.flNow||S.fl);for(const k in S.u)setU(k,S.u[k]);gl.drawArrays(gl.TRIANGLES,0,3);}
 let raf=0,last=0,slow=0,tick=null,failT=0;
 function loop(now){raf=0;if(S.dead||S.lost)return;const dt=last?Math.min((now-last)/1000,.05):.016;last=now;S.t+=dt;const more=tick?tick(S.t,dt):false;draw();
  if(dt>.045)slow++;else slow=Math.max(0,slow-1);if(slow>8&&S.scale>.55){S.scale-=.15;slow=0;resize();}
  if(more)raf=requestAnimationFrame(loop);else last=0;}
 /* If the browser takes the GPU context away (low memory, sleep, driver reset), ask for it back.
    If it is not back within 1.5 s, fire 'clayfail' so the page can restart the scene or fall back. */
 function fail(){canvas.dispatchEvent(new CustomEvent('clayfail',{bubbles:true}));}
 canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();S.lost=true;if(raf){cancelAnimationFrame(raf);raf=0;}last=0;
  if(!S.dead){clearTimeout(failT);failT=setTimeout(()=>{if(S.lost&&!S.dead)fail();},1500);}},false);
 canvas.addEventListener('webglcontextrestored',()=>{if(S.dead)return;clearTimeout(failT);S.lost=false;try{setup();resize();draw();if(tick&&!raf)raf=requestAnimationFrame(loop);}catch(e){fail();}},false);
 const api={
  set(k,v){S.u[k]=v;},get(k){return S.u[k];},
  camera(pos,ta,fl){S.cam=pos.slice();S.ta=ta.slice();if(fl)S.fl=fl;fitCam();},
  draw,resize,
  run(fn){tick=fn;if(!raf&&!S.lost&&!S.dead)raf=requestAnimationFrame(loop);},
  project(P){const c=S.cam,t=[S.ta[0],S.ta[1]+(S.lift||0),S.ta[2]];let w=[t[0]-c[0],t[1]-c[1],t[2]-c[2]];let l=Math.hypot(...w);w=w.map(x=>x/l);let u=[-w[2],0,w[0]];l=Math.hypot(...u);u=u.map(x=>x/l);
   const v=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];const d=[P[0]-c[0],P[1]-c[1],P[2]-c[2]];
   const x=d[0]*u[0]+d[1]*u[1]+d[2]*u[2],y=d[0]*v[0]+d[1]*v[1]+d[2]*v[2],z=d[0]*w[0]+d[1]*w[1]+d[2]*w[2];const f=S.flNow||S.fl;
   return {x:S.W/2+x/z*f*S.H/2,y:S.H/2-y/z*f*S.H/2};},
  get W(){return S.W},get H(){return S.H},get lost(){return S.lost},
  destroy(){S.dead=true;clearTimeout(failT);if(raf)cancelAnimationFrame(raf);ro.disconnect();const e=gl.getExtension('WEBGL_lose_context');if(e)e.loseContext();}
 };
 const ro=new ResizeObserver(resize);ro.observe(canvas);resize();
 return api;
}
window.Clay=Clay;
window.Clay.reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
window.Clay.ease=(a,b,k)=>a+(b-a)*k;
})();
