import {THREE,cl,lin,mix,io,out,pop,perso,gris,mat,mesh,texte} from '../outils.js';
const P=1.2;let X,lap,rob,gr,sol,spot,key,amb,onde,car,A={};
// saut dirigé : phase 0-1 -> hauteur, écrasement, avance
function saut(f){let y=0,e=1,av=0;if(f<.24){e=1-.30*Math.sin(Math.PI*.5*lin(f,0,.2));}else if(f<.70){const k=(f-.24)/.46;y=4*k*(1-k)*1.55;e=1+.22*Math.sin(Math.PI*k)*(k<.5?1:.5);av=k}else{av=1;const k=(f-.70)/.30;e=1-.32*Math.exp(-k*6)*Math.cos(k*15)}
 if(f<.05)e=mix(1,e,f/.05);return{y,e,av}}
const tri=f=>f<.5?f*2:2-f*2;
function pose(G,t,vie){const n=Math.floor(t/P),f=t/P-n;const s=n%2?-1:1;if(vie){const q=saut(f);G.position.set(mix(-.95*s,.95*s,q.av),.12+q.y,0);const l=1/Math.sqrt(q.e);G.scale.set(l,q.e,l);G.rotation.set(0,s*.55*(1-.3*q.av),0);
  const d=saut(cl(f-.09)),dy=(q.y-d.y);for(const[o,z]of[['OreilleG',1],['OreilleD',-1]]){const e=G.n(o);if(e){e.rotation.x=cl(-dy*1.9,-1.1,.9);e.rotation.z=z*cl(dy*.5,-.3,.3)}}for(const b of['BrasG','BrasD']){const e=G.n(b);if(e)e.rotation.x=-1.9*lin(q.y,0,1.1)}}
 else{G.position.set(mix(-.95*s,.95*s,f),.12+tri(f)*1.3,0);G.scale.set(1,1,1);G.rotation.set(0,s*.55,0)}return{n,f,s}}
export default{accent:'#ffd23f',accent2:'#e8542f',mot:'BOUGE',cadeau:'La fiche « mouvement, lumière, caméra, son » arrive en message privé.',forts:['robot','mouvement','lumière','caméra','son','crois','bouge','carotte','vie'],finE:'Même lapin',
etapes:[{de:'Un, le mouvement',titre:'Le mouvement',sous:'Se tasser, filer, rebondir. Les oreilles suivent.'},{de:'Deux, la lumière',titre:'La lumière',sous:'Un seul point brillant, le reste dans l’ombre.'},{de:'Trois, la caméra',titre:'La caméra',sous:'Elle suit, avec un léger retard.'},{de:'Quatre, le son',titre:'Le son',sous:'Souffle, impact, silence.'}],
async init(x){X=x;const{scene,at}=X;A={ecrit:at('Tu écris'),monte:at('Ça monte'),zero:at('Zéro vie'),dir:at('Dirige plutôt'),m:at('Un, le mouvement'),l:at('Deux, la lumière'),c:at('Trois, la caméra'),s:at('Quatre, le son'),sil:at('puis le silence'),meme:at('Même lapin'),la:at('Mais là'),com:at('Commente'),car:at('donne-lui')};
 lap=await perso('animaux/lapin',1.55);gr=gris(await perso('animaux/lapin',1.55));rob=await perso('objets-anim/robot',1.25);scene.add(lap,gr,rob);
 sol=mesh(new THREE.CylinderGeometry(2.35,2.5,.12,72),mat(0x2b3358,{roughness:.55}),0,.06,0);scene.add(sol);const g=mesh(new THREE.CircleGeometry(40,48).rotateX(-Math.PI/2),mat(0x141a33,{roughness:.8}),0,0,0);scene.add(g);A.g=g;
 A.an=mesh(new THREE.TorusGeometry(2.42,.045,10,90).rotateX(Math.PI/2),new THREE.MeshStandardMaterial({color:0xffd23f,emissive:0xffb020,emissiveIntensity:1.1}),0,.13,0);scene.add(A.an);
 amb=new THREE.HemisphereLight(0xffffff,0x8f98c0,1.6);key=new THREE.DirectionalLight(0xffffff,1.4);key.position.set(0,6,8);spot=new THREE.SpotLight(0xffe2a8,0,30,.34,.55,1);spot.position.set(1.5,9,4);spot.castShadow=true;spot.shadow.mapSize.set(1024,1024);spot.shadow.bias=-.0004;spot.shadow.normalBias=.03;scene.add(amb,key,spot,spot.target);A.rim=new THREE.SpotLight(0x5b8cff,0,30,.6,.8,1);A.rim.position.set(-4,4,-6);scene.add(A.rim,A.rim.target);
 onde=[0,1].map(()=>{const o=new THREE.Mesh(new THREE.RingGeometry(.9,1,64).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0xffe08a,transparent:true,depthWrite:false}));scene.add(o);return o});
 car=await perso('objets-anim/carotte',1.15);scene.add(car);
 X.fond.style.background='#0a0e1f';
 X.deco.innerHTML=`<div id=pr style="position:absolute;left:110px;right:110px;top:560px;background:#fff;color:#14172b;border-radius:38px;padding:34px 44px;font-size:56px;box-shadow:0 26px 60px #000a"></div>
 <svg id=cb viewBox="0 0 940 300" style="position:absolute;left:70px;top:1320px;width:940px;height:300px"><rect width="940" height="300" rx="34" fill="#0c0f1ce6"/><path d="M60 40V250H890" stroke="#ffffff55" stroke-width="5" fill="none"/><path id=cp fill="none" stroke="#ff6b5b" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/><circle id=cc r="19" fill="#fff"/><text id=ct x="880" y="78" text-anchor="end" fill="#fff" font-size="42" font-family="B"></text></svg>
 <div id=pi style="position:absolute;left:70px;top:1560px;width:940px;display:flex;flex-direction:column;gap:9px"></div><div id=ga class=et style="top:1400px;left:290px">1 phrase</div><div id=dr class=et style="top:1400px;left:790px;background:#ffd23f">dirigé</div>`},
compo(t){return{b:0,f:1}},
dessine(k,t){const{scene,cam}=X,duo=t>=A.meme&&t<A.com,vie=t>=A.m;lap.visible=vie;gr.visible=!vie||duo;const vl=t>=A.l;const L=lin(t,A.l,A.l+.6);
 const S=pose(vie?lap:gr,t,vie);if(vie)lap.anim('Repos',0);if(!vie)gr.anim('Repos',0);
 rob.visible=t<A.ecrit;if(rob.visible){const o=pose(rob,t,false);rob.position.x*=.45;rob.position.x+=.92;rob.position.z=-.5;gr.position.x=gr.position.x*.45-.72;rob.anim('Repos',0);const u=lin(t,A.ecrit-.35,A.ecrit);rob.position.y-=u*4}
 if(duo){pose(gr,t,false);gr.position.x=gr.position.x*.2-.82;lap.position.x=lap.position.x*.2+.82;gr.scale.multiplyScalar(.82);lap.scale.multiplyScalar(.82)}
 // après l'appel : carotte puis bravo
 const fin=t>=X.tP;if(t>=A.com){const u=t-A.com;if(fin){lap.position.set(0,.12,0);lap.scale.set(1,1,1);lap.rotation.set(0,.1,0);if(t>=A.car+.35){lap.anim('Bravo',t-A.car-.35)}else{const q=saut(((t-X.tP)/P)%1);lap.position.y=.12+(t<A.car-.2?tri(((t-X.tP)/.8)%1)*.7:0)}}}
 car.visible=t>=A.car-.1;if(car.visible){const u=lin(t,A.car-.1,A.car+.42);car.position.set(1.05,mix(5,.12,u*u)+Math.abs(Math.sin(lin(t,A.car+.42,A.car+.9)*Math.PI))*.35,.5);car.anim('Coucou',t);car.rotation.y=-.4}
 // lumière
 const b=1-L;amb.intensity=mix(.28,1.7,b);key.intensity=mix(.12,1.5,b);spot.intensity=mix(0,46,L)*(duo?1.2:1);A.rim.intensity=26*L;scene.environmentIntensity=mix(.13,.5,b);const cx=vie?lap.position.x:0;const s=duo?0:mix(0,cx,L);spot.target.position.set(s,.6,0);spot.angle=duo?.42:.3;A.rim.target.position.set(0,1,0);
 sol.material.color.set(vie?0x39426e:0x8b93a8);A.g.material.color.set(vie?0x141a33:0x5d6580);A.an.visible=vie;scene.background=new THREE.Color(vie?0x0a0e1f:0x737c96).lerp(new THREE.Color(0x05070f),L);scene.fog=new THREE.Fog(scene.background,12,26);
 // caméra : fixe puis suiveuse avec retard
 const C=lin(t,A.c,A.c+.8)*(1-lin(t,A.meme-.1,A.meme+.3));let sx=0;if(C>0){for(let i=0;i<14;i++){const T=t-.05-i*.045,n=Math.floor(T/P),q=saut(T/P-n),z=n%2?-1:1;sx+=mix(-.95*z,.95*z,q.av)*Math.exp(-i*.16)}sx/=[...Array(14)].reduce((a,_,i)=>a+Math.exp(-i*.16),0)}
 const zo=mix(8.6,6.6,C),yb=t<A.com?1.02:1.75;cam.position.set(sx*C*.95+Math.sin(t*.25)*.12,1.9+.25*C,zo+(duo?.3:0)+(t>=A.com&&!fin?2.2:0));cam.lookAt(sx*C*.8,yb-(t>=A.com&&!fin?1.7:0),0);
 // ondes d'impact
 onde.forEach((o,i)=>{const u=(S.f-.70)*P-i*.07;o.visible=vie&&t>=A.s&&u>0&&u<.45&&!duo&&t<A.com;if(o.visible){o.position.set(lap.position.x,.14,0);o.scale.setScalar(.35+u*4);o.material.opacity=.8*(1-u/.45)}});
 X.rendre(vl?.22:0,1,.45)},
dom(t){const $=s=>document.querySelector(s),pr=$('#pr'),cb=$('#cb');const k=pop(t,A.ecrit,.35),o=lin(t,A.monte-.25,A.monte);pr.style.display=t>=A.ecrit&&o<1?'block':'none';pr.style.transform=`scale(${k})`;pr.style.opacity=1-o;const m='Fais sauter mon lapin.',n=Math.ceil(lin(t,A.ecrit+.45,A.ecrit+1.7)*m.length);pr.textContent=m.slice(0,n)+(t%.5<.25?'|':' ');
 // courbe : raide puis souple
 const r=t>=A.monte&&t<A.dir-.1,v=t>=A.m&&t<A.l;cb.style.display=r?'block':'none';if(r||v){let d='';const N=60,fn=r?tri:(f=>saut(f).y/1.55);const f=(t/P)%1;for(let i=0;i<=N*f;i++){const x=60+i/N*830,y=250-fn(i/N)*165;d+=(i?'L':'M')+x+' '+y}$('#cp').setAttribute('d',d||'M60 250');$('#cc').setAttribute('cx',60+f*830);$('#cc').setAttribute('cy',250-fn(f)*165);$('#ct').textContent='vitesse fixe'}
 // quatre pistes
 const p=$('#pi'),on=t>=A.dir&&t<A.meme;p.style.display=on?'flex':'none';if(on){const T=[A.m,A.l,A.c,A.s];p.innerHTML=['mouvement','lumière','caméra','son'].map((x,i)=>`<div style="display:flex;align-items:center;gap:20px;font-size:32px;opacity:${t>=T[i]?1:.45};transform:translateX(${(1-out(lin(t,A.dir+i*.12,A.dir+.3+i*.12)))*-900}px)"><span style="width:190px;text-shadow:0 3px 8px #000">${x}</span><div style="flex:1;height:20px;border-radius:9px;background:#ffffff2e;overflow:hidden"><div style="height:100%;border-radius:9px;width:${out(lin(t,T[i],T[i]+1))*100}%;background:${['#ff6b5b','#ffd23f','#4d8dff','#2ec4b6'][i]}"></div></div></div>`).join('')}
 for(const[i,a]of[['ga',A.meme],['dr',A.la]]){const e=$('#'+i);e.style.display=t>=a&&t<A.com-.05?'block':'none';e.style.transform=`translate(-50%,-50%) scale(${pop(t,a,.35)})`}}}
