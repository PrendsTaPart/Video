import * as THREE from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
export {THREE};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lin=(t,a,b)=>cl((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k,
 io=k=>k*k*(3-2*k),out=k=>1-(1-k)**3,back=k=>k<=0?0:k>=1?1:1+2.7*(k-1)**3+1.7*(k-1)**2,pop=(t,a,d=.45)=>back(lin(t,a,a+d));
export const alea=g=>()=>{g|=0;g=g+0x6D2B79F5|0;let t=Math.imul(g^g>>>15,1|g);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const L=new GLTFLoader(),cache={};
export async function perso(nom,h=1){const g=await(cache[nom]??=L.loadAsync(`/3d/${nom}.glb`));const o=g.scene.clone(true),B=new THREE.Box3().setFromObject(o),s=new THREE.Vector3();B.getSize(s);
 const k=h/s.y;o.scale.multiplyScalar(k);o.position.set(-(B.min.x+B.max.x)/2*k,-B.min.y*k,-(B.min.z+B.max.z)/2*k);const G=new THREE.Group();G.add(o);
 G.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true}});const mx=new THREE.AnimationMixer(o);let a=null;
 G.anim=(n,t,boucle=true)=>{const c=g.animations.find(x=>x.name==n);if(!c)return;if(a?.n!=n){mx.stopAllAction();a={n,x:mx.clipAction(c)};a.x.reset().play()}a.x.time=boucle?((t%c.duration)+c.duration)%c.duration:cl(t,0,c.duration-.001);mx.update(0)};
 G.n=n=>o.getObjectByName(n);G.haut=h;return G}
export const gris=(G,c=0xaeb4c0)=>{const m=new THREE.MeshStandardMaterial({color:c,roughness:1});G.traverse(o=>{if(o.isMesh)o.material=m});return G};
export function texte(lignes,{w=512,h=256,fond='#fff',c='#14172b',taille=80,r=0}={}){const k=document.createElement('canvas');k.width=w;k.height=h;const x=k.getContext('2d');if(fond){x.fillStyle=fond;x.beginPath();x.roundRect(0,0,w,h,r);x.fill()}
 x.fillStyle=c;x.textAlign='center';x.textBaseline='middle';const l=[].concat(lignes);l.forEach((s,i)=>{let z=taille;do{x.font=`800 ${z}px B`;z-=2}while(x.measureText(s).width>w*.9);x.fillText(s,w/2,h/2+(i-(l.length-1)/2)*taille*1.05+taille*.06)});
 const t=new THREE.CanvasTexture(k);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
export function bruit(x,y){const f=(a,b)=>{const s=Math.sin(a*127.1+b*311.7)*43758.5453;return s-Math.floor(s)},i=Math.floor(x),j=Math.floor(y),u=io(x-i),v=io(y-j);return mix(mix(f(i,j),f(i+1,j),u),mix(f(i,j+1),f(i+1,j+1),u),v)}
export const fbm=(x,y,n=4)=>{let s=0,a=.5;for(let i=0;i<n;i++){s+=a*bruit(x,y);x=x*2.03+17;y=y*2.03+9;a*=.5}return s};
export const mat=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.75,...o});
export const mesh=(g,m,x=0,y=0,z=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
