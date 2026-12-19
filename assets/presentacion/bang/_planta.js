// planta común de las muestras bang: SVG calculado por cuadro (crece, se seca, florece)
const TA=[[[0,0],[-10,-145],[5,-305],[0,-445]],[[-12,0],[-50,-105],[-120,-205],[-200,-285]],[[12,0],[50,-105],[120,-205],[200,-295]]];
const SE=[[[0,0],[-14,-150],[60,-260],[135,-170]],[[-12,0],[-70,-130],[-190,-150],[-235,-5]],[[12,0],[70,-110],[190,-120],[232,40]]];
const HJ=[[0,.36,-2.65,150],[0,.52,-.45,150],[0,.74,-2.6,130],[0,.88,-.6,120],[0,1,-1.57,125],[1,.42,-2.95,130],[1,.66,-1.7,130],[1,1,-2.5,130],[2,.42,-.2,130],[2,.66,-1.45,130],[2,1,-.65,130]];
const FL=[[0,0,-525,92],[0,-270,-365,76],[0,270,-368,76],[0,-128,-415,56],[0,130,-430,56]];
const bz=(P,u)=>{const v=1-u,a=v*v*v,b=3*v*v*u,c=3*v*u*u,d=u*u*u;return[0,1].map(i=>a*P[0][i]+b*P[1][i]+c*P[2][i]+d*P[3][i]);};
const leafD=(L,w=.48)=>`M0 0C${L*.25} ${-L*w} ${L*.75} ${-L*w*.8} ${L} 0C${L*.75} ${L*w*.8} ${L*.25} ${L*w} 0 0Z`;
const EST=t=>({g:prog(t,.55,1.3,EZ.p3o),w:ramp(t,4.55,5.5)-ramp(t,7.25,8.1),b:t});
function planta(par,{x,y,s=1,c,st=null,sw=0,vein=null,pot=true,potD=null,sticker=0,hatch=null}){
  const G=svg('g',{},par),lay=[];const mk=(into,o)=>{
    const A={g:svg('g',{},into)};const ol=o?{stroke:o.c,'stroke-width':o.w,'stroke-linejoin':'round'}:(st?{stroke:st,'stroke-width':sw,'stroke-linejoin':'round'}:{});
    const F=k=>o?o.c:c[k];A.fg=svg('g',{},A.g);
    A.fs=FL.slice(3).map(()=>svg('path',{fill:'none',stroke:F('stem'),'stroke-width':9+(o?o.w:0),'stroke-linecap':'round'},A.fg));
    A.so=st&&!o?TA.map(()=>svg('path',{fill:'none',stroke:st,'stroke-width':14+sw*2,'stroke-linecap':'round'},A.g)):[];
    A.s=TA.map(()=>svg('path',{fill:'none',stroke:F('stem'),'stroke-width':14+(o?o.w:0),'stroke-linecap':'round'},A.g));
    A.l=HJ.map((h,i)=>{const g=svg('g',{},A.g);const p=svg('path',{d:leafD(h[3]),fill:F(i%2?'leaf':'leaf2'),...ol},g);if(!o&&hatch)hatch(g,h[3]);if(!o&&vein)svg('path',{d:`M${h[3]*.1} 0L${h[3]*.82} 0`,stroke:vein,'stroke-width':4,'stroke-linecap':'round'},g);return{g,p,i};});
    if(pot){const D=potD||['M-140 60L140 60L100 325L-100 325Z','M-165 -5h330v72h-330z'];A.p0=svg('path',{d:D[0],fill:F('pot'),...ol},A.g);A.p1=svg('path',{d:D[1],fill:F('rim'),...ol},A.g);if(!o&&c.potS){svg('path',{d:'M40 67L138 67L100 325L40 325Z',fill:c.potS,opacity:.35},A.g);}}
    A.f=FL.map((f,k)=>{const g=svg('g',{},A.g);for(let i=0;i<6;i++)svg('path',{d:leafD(f[3],.42),fill:F(k%2?'petal2':'petal'),...ol,transform:`rotate(${i*60+k*14})`},g);if(!o)svg('circle',{r:f[3]*.3,fill:c.center,...ol},g);return g;});return A;};
  if(sticker){lay.push(mk(G,{c:'rgba(60,40,30,.20)',w:sticker*2,sh:1}));lay[0].g.setAttribute('transform','translate(10 16)');lay.push(mk(G,{c:'#fffdf8',w:sticker*2}));}lay.push(mk(G,null));
  return {G,upd(t,e=EST(t),o={}){const sx=o.x??x,sy=o.y??y,ss=o.s??s,sway=Math.sin(t*1.9)*(1-e.w*.7)*1.1;G.setAttribute('transform',`translate(${sx} ${sy}) scale(${ss})`);
    const Pn=TA.map((P,k)=>P.map((p,i)=>{const q=mix2(p,SE[k][i],e.w);const r=sway*i*i*1.6;return[q[0]*e.g+r,q[1]*e.g];}));
    for(const A of lay){Pn.forEach((P,k)=>{const d=`M${P[0]}C${P[1]} ${P[2]} ${P[3]}`;A.s[k].setAttribute('d',d);if(A.so[k])A.so[k].setAttribute('d',d);if(A===lay[lay.length-1])A.s[k].setAttribute('stroke',hexMix(c.stem,c.dryS||c.dry,e.w));});
      HJ.forEach((h,i)=>{const L=A.l[i],p=bz(Pn[h[0]],h[1]),k=cl(e.g*2.2-h[1]*1.2),an=lerp(h[2],Math.cos(h[2])<0?1.9+.2*(i%3):1.25+.2*(i%3),e.w);
        L.g.setAttribute('transform',`translate(${p[0].toFixed(1)} ${p[1].toFixed(1)}) rotate(${(an*57.3+sway*2).toFixed(2)}) scale(${(k*lerp(1,.8,e.w)).toFixed(3)} ${(k*lerp(1,.5,e.w)).toFixed(3)})`);
        if(A===lay[lay.length-1])L.p.setAttribute('fill',hexMix(i%2?c.leaf:c.leaf2,i%2?c.dry:(c.dry2||c.dry),e.w));});
      FL.forEach((f,k)=>{const q=EZ.bo(cl((e.b-(8.15+k*.11))/.5)),r=sway*9;A.f[k].setAttribute('transform',`translate(${f[1]+r} ${f[2]}) rotate(${(1-q)*-60+sway*2}) scale(${Math.max(.001,q).toFixed(3)})`);A.f[k].setAttribute('opacity',e.b>8.1?1:0);
        if(k>2){const z=A.fs[k-3],u=cl((e.b-8)/.4);z.setAttribute('d',`M0 ${-210}Q${f[1]*.5} ${-300} ${f[1]+r} ${f[2]}`);z.setAttribute('opacity',u);}});}}};}
// regadera: pico en (0,0), cuerpo a la derecha
function regadera(par,c,st,sw){const g=svg('g',{},par),o=st?{stroke:st,'stroke-width':sw,'stroke-linejoin':'round'}:{};
  svg('path',{d:'M215 -50C215 -190 345 -190 345 -50',fill:'none',stroke:st||c.b,'stroke-width':st?22+sw*2:22},g);if(st)svg('path',{d:'M215 -50C215 -190 345 -190 345 -50',fill:'none',stroke:c.b,'stroke-width':20},g);
  svg('path',{d:'M165 95L60 10L10 -6L-6 28L50 52L165 140Z',fill:c.b,...o},g);svg('path',{d:'M160 -50h235l14 195h-262z',fill:c.a,...o},g);return g;}
function gotas(par,fill,n=5){const A=Array.from({length:n},()=>svg('path',{d:'M0 -32C6 -16 16 -6 16 6A16 16 0 1 1 -16 6C-16 -6 -6 -16 0 -32Z',fill},par));
  return (t,a,b,[x0,y0],h=340,dx=-60)=>A.forEach((e,i)=>{const T=.75,u=((t-a)/T+i/n)%1,born=t-u*T;const on=t>=a&&born>=a&&born<=b;e.setAttribute('opacity',on?1:0);if(on)e.setAttribute('transform',`translate(${x0+dx*u+((i*37)%40-20)} ${y0+h*u*u+40*u})`);});}
