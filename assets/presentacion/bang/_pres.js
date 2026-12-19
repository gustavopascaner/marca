// ===== presentación de marca: la escena del estilo corre con su propio reloj (τ) y encima van los datos de la marca (T) =====
const b_=i=>B('b0'+i).s,PT=PRES.textos,PC=PRES.colores;
document.body.style.setProperty('--pr',Math.round(PRES.radio*.9));
// reloj de la escena: el saludo, una pausa viva detrás de la placa, el riego y la flor (la parte en que se seca no va)
const TAU=[[0,0],[2.6,2.3],[b_(2)-.1,2.7],[b_(2)+.55,2.74],[b_(2)+.6,6.52],[b_(5)-.2,6.62],[W('resaltados'),7.0],[W('subtítulos'),7.6],[b_(6)+.1,8.2],[b_(7),9.4],[TOTAL,10.75]];
const tau=T=>{for(let i=1;i<TAU.length;i++)if(T<=TAU[i][0]){const[a,x]=TAU[i-1],[c,y]=TAU[i];return lerp(x,y,(T-a)/(c-a||1));}return 10.75;};
const mk=(h,id,par)=>{const e=document.createElement('div');if(id)e.id=id;e.innerHTML=h;par.appendChild(e);return e;},esc=s=>String(s??'').replace(/</g,'&lt;');
const ink=h=>{const[r,g,b]=hex(h);return .3*r+.59*g+.11*b>128?PC.dark:PC.light;},up=s=>UPPER?String(s).toUpperCase():s;
const ROL=[['accent','Principal','principal'],['accent2','Acento','acento'],['light','Fondo claro','claro'],['dark','Fondo oscuro','oscuro']];
const pz=mk(`<section class="fr">${PT.frase.map(x=>`<div><span>${esc(up(x))}</span></div>`).join('')}</section>
<section class="co">${ROL.map(([k,n])=>`<div style="background:${PC[k]};color:${ink(PC[k])}"><span>${up(n)}</span><b>${PC[k].toUpperCase()}</b></div>`).join('')}</section>
<section class="ti"><small>Títulos: ${esc(PRES.fuentes.display)}</small><div class="aa">Aa</div><div class="tt">${esc(up(PT.titulo))}</div><hr><small>Lectura: ${esc(PRES.fuentes.body)}</small><p>${esc(PT.cuerpo)}</p></section>`,'pz',$('#stage'));
const op=mk(['¿Qué te gusta?','¿Qué cambiarías?','¿Te representa?'].map(x=>`<div>${x}</div>`).join(''),'op',$('#stage'));[...op.children].forEach((e,i)=>e.style.color=ink([PC.accent,PC.accent2,PC.dark][i]));
// la palabra que suena va en el color de acento: si casi no se ve sobre el principal, se aclara
const lum=h=>{const v=hex(h).map(x=>(x/=255)<=.03928?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2];};
{const a=lum(PC.accent2),b=lum(PC.accent);if((Math.max(a,b)+.05)/(Math.min(a,b)+.05)<3){const A=hex(PC.accent2),L=hex(PC.light);COL.accent2='#'+A.map((v,i)=>Math.round(lerp(v,L[i],.6)).toString(16).padStart(2,'0')).join('');}}
const SUELTOS=[...document.querySelectorAll('.nb,.nt,.tg')];
const [s1,s2,s3]=pz.children,QT=['gusta','cambiarías','representa'].map(x=>W(x)),AT=ROL.map((r,i)=>W(i?r[2]:'colores')),ROT={bloques:-2.2,collage:-1.4,vector:-1.2,escenario:0}[PRES.estilo]||0;
function encima(T){const q=EZ.p4o(cl((T-b_(2)+.1)/.6))-EZ.p2i(cl((T-b_(5)+.15)/.45));pz.style.visibility=q>.001?'visible':'hidden';pz.style.transform=`translateY(${(1-q)*1900}px) rotate(${ROT+(1-q)*4+.25*Math.sin(T*.9)}deg)`;
 SUELTOS.forEach(e=>e.style.visibility=q>.5||T>QT[0]-.2?'hidden':'visible');   // las notas de la escena no asoman detrás de la placa
 const on=(e,a,z)=>{e.style.opacity=ramp(T,a,a+.3)*(1-ramp(T,z-.25,z));};on(s1,b_(2)+.1,b_(3));on(s2,b_(3)-.05,b_(4));on(s3,b_(4)-.05,b_(5)+1);
 [...s1.children].forEach((e,i)=>{const p=EZ.p4o(cl((T-b_(2)-.3-i*.9)/.6));e.style.opacity=p;e.style.translate=`0 ${(1-p)*50}px`;});
 [...s2.children].forEach((e,i)=>{const p=EZ.p4o(cl((T-AT[i]+.12)/.5));e.style.opacity=cl(p*2);e.style.transform=`scaleX(${.6+.4*p})`;});
 const a=EZ.p4o(cl((T-W('títulos')+.2)/.6)),l=EZ.p4o(cl((T-W('leer')+.7)/.6)),c=s3.children;const g=EZ.p4o(cl((T-b_(4)-.15)/.6));[0,1,2].forEach(i=>{const k=i<2?g:a;c[i].style.opacity=k;c[i].style.transform=`translateY(${(1-k)*50}px)`;});c[3].style.transform=`scaleX(${l})`;[4,5].forEach(i=>{c[i].style.opacity=l;c[i].style.transform=`translateY(${(1-l)*40}px)`;});
 [...op.children].forEach((e,i)=>{const p=EZ.bo(cl((T-QT[i]+.15)/.45));e.style.opacity=cl(p*2);e.style.transform=`translateY(${(1-p)*60}px) scale(${.8+.2*p})`;});}
// los textos del cliente entran en el ancho: se achican, nunca se cortan
function ajustar(e,max){const r=document.createRange();r.selectNodeContents(e);const w=r.getBoundingClientRect().width/($('#stage').getBoundingClientRect().width/VW);if(w>max)e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*max/w+'px';}
function acomodar(){pz.style.transform='none';s1.querySelectorAll('div').forEach(e=>{e.style.fontSize='108px';ajustar(e,820);});
 document.querySelectorAll('#hud .h').forEach(e=>{const n=(e.dataset.t||'').split('|');const c=document.createElement('canvas').getContext('2d'),s=getComputedStyle(e);c.font=`${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;const w=Math.max(...n.map(x=>c.measureText(s.textTransform==='uppercase'?x.toUpperCase():x).width)),k=parseFloat(s.left)>55&&PRES.estilo==='accion'?560:930;if(w>k)e.style.fontSize=parseFloat(s.fontSize)*k/w+'px';});
 document.querySelectorAll('.big,.k,.q,.nt,.ti,.tg').forEach(e=>{if(e.closest('#pz'))return;const t=e.style.transform;e.style.transform='none';ajustar(e,{nt:560,tg:640}[e.className]||880);e.style.transform=t;});}
const O_=window.OPENER;let listo=false;
O_.seek=T=>{if(!listo){acomodar();listo=true;}const t=tau(T);tl.pause(t,false);applyCam(t);for(const f of RENDERS)f(t);encima(T);TP=T;if(CX)captions(T);grain(T);};O_.render=O_.seek;let TP=0;
O_.tl={time:()=>TP,duration:()=>TOTAL};
// bajo los subtítulos manda el fondo de la escena, también con la placa puesta (no llega hasta ahí)
function TONE(T){return TONE0(tau(T));}
