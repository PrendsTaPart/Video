// Scènes « Si j'avais un restaurant » : construit SPEC sur le moteur ../../_moteur/kit.js
const A='../assets/';
const ICON=k=>A+'icons/'+k+'.png';
const SHOT=f=>A+'shots/'+f+'.jpg';
const NAME={'caisse-mobile':'Caisse mobile','menu-digital':'Menu digital',kds:'KDS Cuisine',haccp:'HACCP',reservations:'Réservations',livraison:'Livraison',fidelite:'Fidélité',marketing:'Marketing',sms:'FoodEatUp SMS',pointage:'Pointage',depense:'Dépense',production:'Production',recettes:'Recettes',game:'Game',cocuisinage:'Cocuisinage','live-clients':'Live Clients','live-borne':'Live Borne',prospection:'Prospection'};
const ALL8=['caisse-mobile','menu-digital','kds','haccp','reservations','livraison','fidelite','marketing'];
function T(x,b){if(x==null)return b;if(typeof x==='number')return b+x;if(Array.isArray(x))return M(x[0])+x[1];return M(x);}
function person(o={}){const sk=o.skin||'#f2c7a5',sh=o.shirt||'#007BFF',hr=o.hair||'#3b2a20';
 const hat=o.hat?`<path d="M95 70 q-30-40 10-55 q20-35 55-10 q35-25 55 10 q40 15 10 55 z" fill="#fff"/><rect x="100" y="62" width="100" height="26" rx="6" fill="#fff"/>`:`<path d="M88 112 q0-70 62-70 q62 0 62 70 q-20-30-62-28 q-42-2-62 28z" fill="${hr}"/>`;
 return `<svg viewBox="0 0 300 400" width="100%"><rect x="40" y="230" width="220" height="200" rx="90" fill="${sh}"/><rect x="118" y="196" width="64" height="50" rx="20" fill="${sk}"/><circle cx="150" cy="140" r="78" fill="${sk}"/>${hat}<circle cx="122" cy="146" r="9" fill="#1d1d1d"/><circle cx="178" cy="146" r="9" fill="#1d1d1d"/><circle cx="104" cy="170" r="11" fill="#ff8a8a" opacity=".45"/><circle cx="196" cy="170" r="11" fill="#ff8a8a" opacity=".45"/><path d="M128 178 q22 20 44 0" stroke="#1d1d1d" stroke-width="7" fill="none" stroke-linecap="round"/>${o.badge?`<rect x="190" y="280" width="46" height="30" rx="6" fill="#fff" opacity=".9"/>`:''}</svg>`;}
function storeSVG(sign){let aw='';for(let i=0;i<10;i++)aw+=`<path d="M${60+i*68} 300 h68 v70 q-34 36-68 0z" fill="${i%2?'#fff':'#007BFF'}"/>`;
 return `<svg viewBox="0 0 800 820"><defs><radialGradient id="w" cx=".5" cy=".4"><stop offset="0" stop-color="#ffd98a"/><stop offset="1" stop-color="#e59a2f"/></radialGradient></defs>
 <rect x="80" y="140" width="640" height="660" rx="18" fill="#1d2b37"/><rect x="80" y="140" width="640" height="30" fill="#24384a"/>
 <rect x="190" y="170" width="420" height="110" rx="20" fill="#0F1A23" stroke="#FFA500" stroke-width="8"/><text x="400" y="248" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="70" fill="#FFA500">${sign}</text>
 ${aw}<rect x="60" y="292" width="680" height="16" rx="8" fill="#0058b8"/>
 <rect x="120" y="430" width="260" height="250" rx="14" fill="url(#w)"/><rect x="420" y="430" width="260" height="250" rx="14" fill="url(#w)"/>
 <g fill="#8a4b10" opacity=".55"><rect x="150" y="600" width="80" height="12" rx="6"/><rect x="270" y="600" width="80" height="12" rx="6"/><rect x="450" y="600" width="80" height="12" rx="6"/><rect x="570" y="600" width="80" height="12" rx="6"/><circle cx="190" cy="575" r="22"/><circle cx="310" cy="572" r="22"/><circle cx="490" cy="575" r="22"/><circle cx="610" cy="572" r="22"/></g>
 <rect x="340" y="700" width="120" height="100" fill="#0F1A23"/><rect x="40" y="790" width="720" height="22" rx="11" fill="#2a3d4f"/></svg>`;}
function qrSVG(){let r='';let s=7;for(let y=0;y<21;y++)for(let x=0;x<21;x++){s=(s*9301+49297)%233280;const f=(x<7&&y<7)||(x>13&&y<7)||(x<7&&y>13);if(f){const e=(x%14==0||x%14==6||y%14==0||y%14==6)||(x%14>=2&&x%14<=4&&y%14>=2&&y%14<=4);if(e)r+=`<rect x="${x}" y="${y}" width="1" height="1"/>`}else if(s/233280>.55)r+=`<rect x="${x}" y="${y}" width="1" height="1"/>`;}
 return `<div style="background:#fff;border-radius:40px;padding:40px;box-shadow:0 30px 70px rgba(0,0,0,.5)"><svg viewBox="0 0 21 21" width="420" fill="#0F1A23" shape-rendering="crispEdges">${r}</svg><div style="font-family:Fredoka;font-weight:600;font-size:42px;text-align:center;color:#0F1A23;margin-top:16px">Table 12 · Scannez-moi</div></div>`;}
const K={
 phone:o=>`<div class="phone"><img src="${SHOT(o.shot)}"></div>`,
 tab:o=>`<div class="tab"><img src="${SHOT(o.shot)}"></div>`,
 chip:o=>`<div class="chip"><img src="${ICON(o.key)}">${o.text||NAME[o.key]}</div>`,
 card:o=>`<div class="card">${o.h?`<div class="h">${o.key?`<img src="${ICON(o.key)}">`:''}${o.h}</div>`:''}<div class="t"><span>${o.t}</span>${o.tag?`<span class="tag ${o.tc||''}">${o.tag}</span>`:''}</div>${o.s?`<div class="s">${o.s}</div>`:''}</div>`,
 badge:o=>`<div class="badge ${o.c||''}">${o.text}</div>`,
 big:o=>`<div class="big ${o.c||''} ${o.strike?'strike':''}" style="font-size:${o.size||150}px">${o.text}</div>`,
 icon:o=>`<div class="ico"><img src="${ICON(o.key)}"></div>`,
 lbl:o=>`<div class="lbl">${o.text}</div>`,
 person:o=>person(o),
 qr:o=>qrSVG(),
 store:o=>`<div class="store">${storeSVG(o.sign||'MON RESTO')}</div>`,
 logo:o=>`<div class="logo"><img src="${A}brand/logo-toque.png"></div>`,
 url:o=>`<div class="url">${o.text||'store.foodeatup.fr'}</div>`,
 step:o=>`<div class="step"><img src="${ICON(o.key)}"><div><b>${o.b}</b><span>${o.s||NAME[o.key]}</span></div></div>`,
 tile:o=>`<div class="tile"><i></i>${o.text}<em>${o.n||((o.text.length*7)%9+1)}</em></div>`,
 ill:o=>`<div class="ill${o.frame?' fr':''}"><img src="${A}illus/${o.src}.jpg"></div>`,
 ring:o=>`<div class="ring"></div>`,dot:o=>`<div class="dot"></div>`,
 center:o=>o.text?`<div class="center t">${o.text}</div>`:`<div class="center"><img src="${A}brand/chef.png"></div>`,
};
const DEF={ill:{w:820,fx:'pop'},phone:{w:500,fx:'up'},tab:{w:900,fx:'up'},chip:{fx:'drop'},card:{fx:'right'},badge:{fx:'slam'},big:{fx:'slam'},icon:{w:150,fx:'pop'},person:{w:300,fx:'up'},store:{fx:'drop'},logo:{w:760,fx:'pop'},url:{fx:'up'},step:{fx:'left'},tile:{fx:'pop'},qr:{fx:'pop'},lbl:{fx:'pop'}};
function put(s,b,o){const d=Object.assign({},DEF[o.k]||{},o);const p={x:d.x??540,y:d.y??800,fx:d.fx||'pop',at:T(d.at,b),dur:d.dur||.45,z:d.z};
 if(d.w)p.w=d.w;if(d.anim)p.anim=d.anim;if(d.rot)p.rot=d.rot;if(d.out!=null)p.out=T(d.out,b);if(d.sc)p.sc=d.sc;
 const it=s.el(K[d.k](d),p);
 if(d.strike){const st=T(d.strike,b);s.fn(t=>{it.d.firstChild.style.setProperty('--s',cl((t-st)/.35))});}
 if(d.on){const on=T(d.on,b);s.fn(t=>{const st=it.d.querySelector('.step');if(st)st.classList.toggle('on',t>=on&&(d.off==null||t<T(d.off,b)))});}
 return it;}
const MAC={
 hook:(sc,b)=>[{k:'store',x:540,y:820,w:820,at:0,sign:sc.sign||'MON RESTO'},{k:'person',x:300,y:1230,w:230,at:.5,hat:true,shirt:'#0F1A23',anim:'bob'},{k:'person',x:780,y:1240,w:230,at:.7,shirt:'#FFA500',hair:'#5a3a22',anim:'bob'}],
 grid:(sc,b)=>{const out=[];sc.tiles.forEach((tl,i)=>{const [txt,at]=tl;out.push({k:'tile',text:txt,x:200+(i%4)*228,y:520+Math.floor(i/4)*262,at:at??i*.2,anim:sc.shake?'shiver':null})});if(sc.stamp)out.push({k:'big',text:sc.stamp.text,c:'',size:sc.stamp.size||92,x:540,y:sc.stamp.y||1150,at:sc.stamp.at,rot:-6,z:5,strike:sc.stamp.strike});return out;},
 loop:(sc,b)=>{const keys=sc.keys||ALL8,n=keys.length,R=sc.r||340,cx=sc.cx||540,cy=sc.cy||800,out=[{k:'ring',x:cx,y:cy,w:R*2,fx:'fade',at:0},{k:'center',x:cx,y:cy,at:.2,text:sc.text,fx:'pop'}];
  keys.forEach((k,i)=>{const a=-Math.PI/2+i*2*Math.PI/n;out.push({k:'icon',key:k,w:sc.iw||150,x:cx+R*Math.cos(a),y:cy+R*Math.sin(a),at:(sc.at0||.3)+i*.15})});
  out.push({k:'dot',x:cx,y:cy-R,at:.4,fx:'fade',id:'dot',loop:{cx,cy,R,speed:sc.speed||1.6}});return out;},
 chain:(sc,b)=>{const st=sc.steps,y0=sc.y0||(860-(st.length-1)*105);return st.map((x,i)=>({k:'step',key:x.key,b:x.b,s:x.s,x:540,y:y0+i*210,at:x.at??i*.6,on:x.at??i*.6,off:i+1<st.length?(st[i+1].at??(i+1)*.6):null}));},
 versus:(sc,b)=>[{k:'big',text:sc.a,size:sc.size||140,y:620,at:0,strike:sc.strikeAt||sc.bAt},{k:'big',text:sc.b,c:sc.c||'b',size:sc.size||140,y:980,at:sc.bAt}],
 logoscene:(sc,b)=>[{k:'logo',x:540,y:780,w:820,at:0},{k:'center',x:540,y:1150,at:.4,fx:'pop'}].slice(0,1),
 cta:(sc,b)=>{const ks=['caisse-mobile','menu-digital','kds','haccp','reservations','livraison','fidelite','marketing'];const out=[{k:'logo',x:540,y:480,w:760,at:0},{k:'url',x:540,y:740,at:.5}];
  ks.forEach((k,i)=>out.push({k:'icon',key:k,w:170,x:195+(i%4)*230,y:990+Math.floor(i/4)*230,at:.8+i*.1}));return out;},
};
function build(){
 CAP.top=1470;CAP.group=4;CAP.kw=new Set(KW);
 const hud=document.getElementById('hud');hud.innerHTML=`<span>Si j'avais un restaurant · ${EP}/${typeof TOT!=='undefined'?TOT:15}</span>`;
 SPEC.forEach((sc,i)=>{const b=T(sc.at,0),e=i+1<SPEC.length?T(SPEC[i+1].at,0):CFG.dur;const s=scene(b,e,{tr:'fade'});
  const items=(MAC[sc.type]?MAC[sc.type](sc,b):[]).concat(sc.items||[]);
  items.forEach(o=>{const it=put(s,b,o);if(o.loop){const L=o.loop,st=T(o.at,b);s.fn(t=>{const a=-Math.PI/2+(t-st)*L.speed;it.d.style.left=(L.cx+L.R*Math.cos(a))+'px';it.d.style.top=(L.cy+L.R*Math.sin(a))+'px'})}});
  if(sc.type==='hook'){s.fn(t=>{const sg=s.node.querySelector('.store text');if(sg)sg.style.opacity=(t-b)<1.2?((Math.floor((t-b)*12)%3)?1:.3):1;});}
 });
 thumbAt(.8,`<i class="k">SI J'AVAIS</i> <i>UN</i> <i class="k">RESTAURANT…</i>`);
}
build();
