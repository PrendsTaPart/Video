import {THREE,cl,lin,mix,io,out,back,pop,alea} from './outils.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
import bouge from './scenes/bouge.js';import ville from './scenes/ville.js';import style from './scenes/style.js';import chef from './scenes/chef.js';import equipe from './scenes/equipe.js';import monde from './scenes/monde.js';import libre from './scenes/libre.js';
const S={bouge,ville,style,chef,equipe,monde,libre},$=s=>document.querySelector(s),W=1080,H=1920;let D,X,sc,comp,bloom,r2;
const net=s=>s.toLowerCase().replace(/[.,!?:…]/g,'').trim();
window.init=async d=>{D=d;sc=S[d.slug];await document.fonts.load('800 40px B');await document.fonts.load('600 40px B');
 const renderer=new THREE.WebGLRenderer({canvas:$('#c'),antialias:true,preserveDrawingBuffer:true,alpha:true});renderer.setPixelRatio(1);renderer.setSize(W,H,false);renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;renderer.toneMapping=THREE.ACESFilmicToneMapping;
 const scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(38,W/H,.1,300);const env=new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(),.04).texture;scene.environment=env;scene.environmentIntensity=.45;
 const m=d.mots.map(x=>net(x[0]));const at=(p,k=0)=>{const q=p.split(' ').map(net);for(let i=0;i<m.length;i++)if(q.every((w,j)=>m[i+j]==w)&&k--==0)return d.mots[i][1];throw Error('introuvable : '+p)};
 X={THREE,renderer,scene,cam,env,at,fin:d.finVoix,duree:d.duree,W,H,deco:$('#deco'),fond:$('#fond'),
  rendre:(halo=0,seuil=.8,rayon=.5)=>{if(!halo){renderer.render(scene,cam);return}
   if(!comp){comp=new EffectComposer(renderer,new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4}));comp.addPass(new RenderPass(scene,cam));bloom=new UnrealBloomPass(new THREE.Vector2(W/3,H/3),1,.5,.8);comp.addPass(bloom);comp.addPass(new OutputPass())}
   bloom.strength=halo;bloom.threshold=seuil;bloom.radius=rayon;comp.render()},
  pos:v=>{const p=v.clone().project(cam);return[(p.x+1)*540,(1-p.y)*960]}};
 document.body.style.setProperty('--a',sc.accent);document.body.style.setProperty('--b',sc.accent2);$('#leg').style.top=(sc.capY||235)+'px';
 await sc.init(X);sc.tE=(sc.etapes||[]).map(e=>({...e,t:at(e.de,e.k||0)}));sc.tC=at('Commente');
 let tP=d.finVoix;for(let i=m.indexOf('commente');i<m.length;i++)if(/[.]$/.test(d.mots[i][0])&&!d.mots[i][0].endsWith('...')){tP=d.mots[i+1]?.[1]??d.finVoix;break}X.tP=sc.tP=tP;X.tC=sc.tC;
 $('#fin').innerHTML=`<div class=v></div><canvas id=conf width=1080 height=1920 style="position:absolute;inset:0"></canvas><div class=l><img src="/moteur/logo-braindcode.png"><u></u></div><div class=g>${[...'GAME'].map(x=>`<b>${x}</b>`).join('')}</div><div class=h>Des jeux 3D, faits avec Claude</div>`;await $('#fin img').decode();
 $('#cta').innerHTML=`<div class=c><div class=m>Ton commentaire</div><div class=k></div><div class=e>Envoyer</div></div><div class=r>${sc.cadeau}</div>`};
const g2=()=>r2??=$('#avant').getContext('2d');
window.render=t=>{
 const c=sc.compo?sc.compo(t,X):{b:0,f:1},av=$('#avant'),ba=$('#barre');
 if(c.f<1&&c.a!=null){sc.dessine(c.a,t,X);g2().clearRect(0,0,W,H);g2().drawImage($('#c'),0,0);av.style.display='block';const x=c.f*W;av.style.clipPath=c.bas?`inset(${c.f*H}px 0 0 0)`:`inset(0 0 0 ${x}px)`;if(c.gauche)av.style.clipPath=`inset(0 ${W-x}px 0 0)`;ba.style.display='block';Object.assign(ba.style,c.bas?{left:0,top:c.f*H-4+'px',width:'1080px',height:'8px'}:{left:x-4+'px',top:0,width:'8px',height:'1920px'})}
 else{av.style.display=ba.style.display='none'}
 sc.dessine(c.b,t,X);if(sc.filtre){$('#c').style.filter=sc.filtre(c.b,t);av.style.filter=c.a!=null?sc.filtre(c.a,t):''}sc.dom&&sc.dom(t,X);
 // légendes
 const G=D.groupes.find((g,i)=>t>=g[0][1]-.04&&t<Math.min(g.at(-1)[2]+.35,(D.groupes[i+1]?.[0][1]??1e9)-.04)),L=$('#leg'),enF=t>D.finVoix+.15;
 L.innerHTML=G&&!enF?G.map(w=>{const k=out(lin(t,w[1]-.04,w[1]+.13)),A=(sc.forts||[]).includes(net(w[0]));return`<span style="opacity:${k};transform:translateY(${(1-k)*18}px) scale(${.9+.1*k});filter:blur(${(1-k)*9}px);${A?'color:var(--a)':''}">${w[0]} </span>`}).join(''):'';
 // étape
 const E=[...sc.tE].reverse().find(e=>t>=e.t-.05),e=$('#etape'),iE=sc.tE.indexOf(E),fE=E?Math.min(sc.tE[iE+1]?.t??1e9,sc.finE?X.at(...[].concat(sc.finE)):sc.tC)-.05:0;
 if(E&&t<fE){const k=pop(t,E.t-.05,.4),o=lin(t,fE-.15,fE);e.style.display='block';e.style.transform=`translateY(${(1-k)*90}px) scale(${.9+.1*k})`;e.style.opacity=Math.min(1,k*1.5)*(iE==sc.tE.length-1?1-o:1);const n=sc.tE.length;
  e.innerHTML=`<div class=n>${iE+1} / ${n}<div class=p>${sc.tE.map((_,i)=>`<i class="${i<=iE?'o':''}"></i>`).join('')}</div></div><div class=t>${E.titre}</div><div class=s>${E.sous}</div>`}else e.style.display='none';
 // commentaire
 const q=$('#cta'),k=pop(t,sc.tC-.05,.45),o=lin(t,sc.tP-.25,sc.tP);q.style.display=t>sc.tC-.05&&o<1?'block':'none';if(q.style.display=='block'){q.style.opacity=1-o;q.children[0].style.transform=`scale(${k}) translateY(${-o*60}px)`;const n=Math.ceil(lin(t,sc.tC+.3,sc.tC+.75)*sc.mot.length);q.querySelector('.k').textContent=sc.mot.slice(0,n)+(t%.5<.25&&n<sc.mot.length?'|':'');const p=t-(sc.tC+.95);q.querySelector('.e').style.transform=`scale(${1-.12*Math.max(0,1-Math.abs(p)*9)})`;q.children[1].style.transform=`scale(${pop(t,sc.tC+1.15,.4)})`;q.children[1].style.transformOrigin='0 100%'}
 // fin : logo original + GAME
 const F=$('#fin'),u=t-(D.finVoix+.12);F.style.display=u>0?'block':'none';if(u>0){F.querySelector('.v').style.opacity=.86*lin(u,0,.3);const l=F.querySelector('.l'),b=back(lin(u,.05,.55));l.style.transform=`translateY(${(1-b)*-900}px) rotate(${(1-b)*-7}deg) scale(${1+.05*Math.max(0,1-Math.abs(u-1.55)*6)})`;l.querySelector('u').style.left=mix(-240,960,lin(u,1.6,2.2))+'px';
  [...F.querySelectorAll('.g b')].forEach((x,i)=>{const a=.6+i*.13,z=back(lin(u,a,a+.4)),s=Math.max(0,1-Math.abs(u-a-.42)*7)*.12;x.style.transform=`translateY(${(1-z)*420}px) rotate(${(1-z)*(i%2?25:-25)}deg) scale(${1+s},${1-s})`;x.style.opacity=lin(u,a,a+.12)});F.querySelector('.h').style.opacity=lin(u,1.4,1.7);F.querySelector('.h').style.transform=`translateY(${(1-out(lin(u,1.4,1.8)))*30}px)`;
  const x=$('#conf').getContext('2d');x.clearRect(0,0,W,H);const R=alea(5),v=u-1.12;if(v>0)for(let i=0;i<110;i++){const an=R()*6.283,vv=500+R()*1150,ro=R()*9,co=['#ffd23f','#ff6b35','#2ec4b6','#fff','#4d8dff'][i%5],s=12+R()*18,z=1-Math.exp(-v*2.2);const px=540+Math.cos(an)*vv*z,py=1010+Math.sin(an)*vv*z*.9+v*v*260;x.save();x.translate(px,py);x.rotate(ro+v*(R()*8-4));x.fillStyle=co;x.globalAlpha=1-lin(v,1.7,2.4);x.fillRect(-s/2,-s/3,s,s*.66*Math.abs(Math.cos(v*6+ro)));x.restore()}}
};
window.mini=(t,html)=>{render(t);for(const i of['leg','etape','cta','fin'])$('#'+i).style.display='none';const d=document.createElement('div');d.style.cssText='position:absolute;left:50px;right:50px;top:250px;text-align:center;font-size:138px;line-height:.98;-webkit-text-stroke:18px #14172b;paint-order:stroke fill';d.innerHTML=html;document.body.append(d);const l=document.createElement('div');l.style.cssText='position:absolute;left:310px;width:460px;top:1560px;background:#fff;border-radius:40px;padding:34px 40px';l.innerHTML='<img src="/moteur/logo-braindcode.png" style="width:100%;display:block">';document.body.append(l)};
