exec(open('pd/arma.py').read())
s=open('pd/sitio/index.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- portada
R('<img id="po" src="portada.jpg" width="2000" height="1125" alt=','<div id="po"><img src="apagado.jpg" width="2000" height="1125" alt=""><img id="lu" src="portada.jpg" width="2000" height="1125" alt=')
R('rollos de tira LED">\n','rollos de tira LED"><button type="button" id="sw" aria-pressed="true">Apagar la luz</button></div>\n')
R('<p>Escribe el nombre de tu negocio, elige letra, color e icono, y míralo encendido antes de pedirlo.</p><div class="bs"><a class="b" href="#disena">Diseña el tuyo</a><a class="b s" href="#ejemplos">Ver ejemplos</a></div>','<form id="hf"><label for="ht">Escribe el nombre de tu negocio y míralo encendido</label><div><input id="ht" maxlength="40" autocomplete="off" placeholder="Café Luz"><button>Encender</button></div></form>')
R('<a class="n" href="#ejemplos">','<a class="n" href="#ideas">Ideas</a><a class="n" href="#ejemplos">')
R('<p>Todo cambia al momento y se ve a escala en la pared.</p>','<p>Pruébalo en una foto de tu propia pared, gíralo en 3D y mándalo a quien quieras.</p>')
# ---------- barra de acciones, foto y compartir
R('<button type="button" id="on" aria-pressed="true">Apagar</button>','<div class="ac"><button type="button" id="b3" aria-pressed="false">Ver en 3D</button><button type="button" id="es">Reescribir</button><button type="button" id="on" aria-pressed="true">Apagar</button></div>')
R('role="img" aria-label="Vista previa del letrero"></canvas>','role="img" aria-label="Vista previa del letrero"></canvas><div id="v3" hidden></div>')
R('<fieldset><legend>Véelo en</legend>','''<fieldset><legend>Véelo en</legend><label class="b s fo" for="foto">Subir foto de mi pared</label><input type="file" id="foto" accept="image/*">
<div id="fx" hidden><label class="t" for="pm">Ancho de pared que se ve en tu foto: <span id="pv"></span></label><input type="range" id="pm" min="1" max="6" step="0.1" value="2.5"><small>Arrastra el letrero para acomodarlo. Tu foto no se sube a internet.</small></div>''')
R('<button type="button" id="k">','<button type="button" id="cp">Crear imagen para compartir</button>\n<button type="button" id="k">')
# ---------- ideas por giro
R('<section id="ejemplos">','''<section id="ideas"><div class="in"><div class="ti"><h2>¿No sabes qué poner?</h2><p>Elige tu giro y toca una frase para verla en la pared. Luego la cambias a tu gusto.</p></div>
<div id="gi" role="group" aria-label="Giros"></div><div id="fr"></div><button type="button" class="b" id="az">Sorpréndeme</button></div></section>
<section id="ejemplos">''')
R('<footer>','''<dialog id="dg" aria-labelledby="dt"><h3 id="dt">Tu letrero, listo para compartir</h3><img id="di" alt="Imagen de tu letrero para compartir"><p id="dm"></p><div class="bs"><button type="button" id="ds" hidden>Compartir</button><a class="b" id="dd" download="mi-neon.jpg" hidden>Descargar</a><button type="button" id="dl" hidden>Copiar enlace</button><button type="button" id="dc">Cerrar</button></div></dialog>
<footer>''')
# ---------- estilos
R("#po{display:block;width:100%;height:min(64vh,56.25vw);min-height:400px;object-fit:cover;object-position:47% 28%}","""#po{position:relative;height:min(62vh,56.25vw);min-height:400px}#po img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:47% 28%}
#lu{animation:luz 1.7s .5s both}#lu.no{animation:none;opacity:0}@keyframes luz{0%,8%,14%,30%,36%{opacity:0}4%,11%,20%,28%,33%{opacity:.85}38%{opacity:.4}46%,100%{opacity:1}}
#sw{position:absolute;right:max(24px,calc(50vw - 596px));bottom:18px;min-height:44px;background:#0b1539d9;color:var(--ink);border:1px solid #6d82d6}
#hf{padding:0;background:none;display:block}#hf label{display:block;font-size:19px;margin-bottom:12px}#hf div{display:flex;gap:10px}#ht{flex:1;min-height:54px;border-radius:8px;border:2px solid #7f94e6;background:var(--no);color:var(--ink);font:600 19px Figtree,sans-serif;padding:8px 16px}#ht::placeholder{color:#8f9ccb}#ht:focus-visible{outline:3px solid #fff}#hf button{min-height:54px}
.ac{display:flex;gap:8px;margin-left:auto;flex-wrap:wrap}.ac button,#dc,#dl{background:none;color:var(--ink);border:1px solid var(--ln);min-height:44px;padding:8px 14px}.ac button[aria-pressed=true]#b3{background:var(--ink);color:var(--no)}
#v3{width:100%;aspect-ratio:4/3;cursor:grab;touch-action:pan-y}#v3 canvas{width:100%;height:100%}#v3[hidden],#c[hidden]{display:none}#c.fo{touch-action:none;cursor:move}
#foto{position:absolute;width:1px;height:1px;opacity:0}.fo.b{width:100%;cursor:pointer;margin-bottom:10px;border-color:var(--hot)}#foto:focus-visible+div,.fo.b:has(+#foto:focus-visible){outline:3px solid #fff}#fx{margin-bottom:12px}#pm{width:100%;accent-color:var(--hot);height:44px;margin:0}
#k{background:none;color:var(--ink);border:2px solid currentColor}
#ideas{background:#060b20;padding-bottom:76px}#gi{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px}#gi button{background:none;color:var(--ink);border:1px solid var(--ln);min-height:44px;padding:8px 16px}#gi button[aria-pressed=true]{background:var(--ink);color:var(--no)}
.r label[hidden]{display:none}#fr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-bottom:22px}#fr button{background:radial-gradient(#1b3189,#0d1a50);padding:0;border-radius:6px;overflow:hidden}#fr button:hover{filter:brightness(1.25)}
dialog{border:0;border-radius:10px;background:var(--p);color:var(--ink);width:min(440px,calc(100vw - 24px));max-height:94vh;padding:20px}dialog::backdrop{background:#030716d9}dialog img{display:block;width:100%;max-height:58vh;object-fit:contain;margin-top:14px}dialog p{margin:12px 0 0;color:var(--dim);font-size:15px}""")
R("#on{margin-left:auto}\n","")
R("#on{background:none;color:var(--ink);border:1px solid var(--ln);min-height:44px}\n","")
R("#po{min-height:0;height:92vw;object-position:46% 40%}","#po{min-height:0;height:88vw}#po img{object-position:46% 40%}#sw{right:16px;bottom:12px}#fr{grid-template-columns:minmax(0,1fr)}.ac{margin:4px 0 0;width:100%}.ac button{flex:1;padding:8px 6px;font-size:14px}")
R("html{scroll-behavior:auto}}","html{scroll-behavior:auto}#lu{animation:none}}")
# ---------- motor
R("PM=W/2.127;","PM0=W/2.127;\nlet PM=PM0,EST=null,OX=0,OY=0,FAST=false,turno=0;")
R('["rosa","Muro rosa"]]','["rosa","Muro rosa"],["foto","Tu pared"]]')
R("let L=null,on=true","let L=null,ON=true")
R('<img src="${p[0]}.jpg" alt=""><span>','${p[0]=="foto"?\'<canvas id="mf" width="200" height="150"></canvas>\':`<img src="${p[0]}.jpg" alt="">`}<span>')
R("O2.fillStyle=O1.strokeStyle='#fff'","ORILLA=r;O2.fillStyle=O1.strokeStyle='#fff'")
R("let G0;","let G0,ORILLA,PTS;")
R("const l=L[0]?.[1]||[],r=new Path2D;","const l=L[0]?.[1]||[],r=new Path2D;PTS=l;")
R("function pinta(){if(!L)return;const g=$('c').getContext('2d'),","function pinta(dest,on=ON){if(!L)return;const fo=P[val('p')][0]=='foto';PM=fo?W/+$('pm').value:PM0;const g=dest||$('c').getContext('2d'),")
R("if(pi&&pi.complete&&pi.naturalWidth)","if(pi&&(pi.getContext||pi.complete&&pi.naturalWidth))")
R("const S=k*PM,cx=W/2,cy=Math.max(h*PM/2+16,H/2-.24*PM),","const S=k*PM,cx=W/2+(fo?OX:0),cy=fo?H*.42+OY:Math.max(h*PM/2+16,H/2-.24*PM),")
R("if(on){g.fillStyle='rgba(0,0,0,.16)'","if(on){g.fillStyle=`rgba(4,6,16,${fo?.42:.16})`")
R("of[[190,.62,5],[90,.55,3],[36,.55,1.6]])","of FAST?[[36,.8,2]]:[[190,.62,5],[90,.55,3],[36,.55,1.6]])")
R("  // cuerpo de la tira","  EST={T,S,k,cx,cy,rect,partes,w,h,mar};\n  // cuerpo de la tira")
R(",filas=$('t').value.split","\n   ,filas=$('t').value.split")
R("  if(T.bad.size)aviso","  EST.min=min;\n  if(T.bad.size)aviso")
R("$('on').onclick=()=>{on=!on;$('on').textContent=on?'Apagar':'Encender';$('on').setAttribute('aria-pressed',on);todo()};","$('on').onclick=()=>{ON=!ON;$('on').textContent=ON?'Apagar':'Encender';$('on').setAttribute('aria-pressed',ON);todo()};")
R("$('F').innerHTML=['Corrida'","const minisYa=()=>{minis();frases()};\n$('F').innerHTML=['Corrida'")
R("q=requestAnimationFrame(()=>{q=0;pinta();minis()})","{turno++;q=requestAnimationFrame(()=>{q=0;pinta();minis();if(D3)arma3()})}")
R("P.forEach(p=>{const i=new Image","P.forEach(p=>{if(p[0]=='foto')return;const i=new Image")
R("{L=d;todo()}","{L=d;abre();todo();frases()}")
R("let q=0;const todo=",r'''
// ---- el neón se escribe solo: descubre la versión encendida siguiendo la tira
const quieto=matchMedia('(prefers-reduced-motion:reduce)').matches,lienzos=[];
function escribe(){if(!L||!EST||D3)return;if(quieto||!ON){pinta();return}
  if(!lienzos.length){for(let i=0;i<3;i++)lienzos.push(lay());const c=document.createElement('canvas');c.width=W/4;c.height=H/4;lienzos.push(c.getContext('2d'))}
  const yo=++turno,[A,E,X,M]=lienzos;pinta(A,false);pinta(E,true);const{T,S,cx,cy}=EST,g=$('c').getContext('2d'),mx=(T.a+T.b)/2,my=(T.c+T.d)/2,seg=[];let tot=0;
  for(const s of T.out){const p=s.z?[...s.p,s.p[0]]:s.p;for(let i=1;i<p.length;i++){const a=p[i-1],b=p[i],n=Math.hypot(b[0]-a[0],b[1]-a[1]);tot+=n;seg.push([(cx+(a[0]-mx)*S)/4,(cy-(a[1]-my)*S)/4,(cx+(b[0]-mx)*S)/4,(cy-(b[1]-my)*S)/4,tot])}}
  M.clearRect(0,0,W/4,H/4);M.lineCap='round';M.strokeStyle='#fff';M.shadowColor='#fff';M.shadowBlur=10;M.lineWidth=.022*PM/4+5;
  const dur=Math.min(2600,1100+tot*.16);let t0,i=0;
  const paso=t=>{if(yo!=turno)return;t0??=t;const f=(t-t0)/dur;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowColor='transparent';
    if(f<1){M.beginPath();while(i<seg.length&&seg[i][4]<=tot*f){M.moveTo(seg[i][0],seg[i][1]);M.lineTo(seg[i][2],seg[i][3]);i++}M.stroke();
      X.globalCompositeOperation='copy';X.drawImage(E.canvas,0,0);X.globalCompositeOperation='destination-in';X.drawImage(M.canvas,0,0,W,H);g.drawImage(A.canvas,0,0);g.drawImage(X.canvas,0,0);requestAnimationFrame(paso)}
    else{const z=(t-t0-dur)/70|0;g.drawImage([1,0,1,1,0,1][z]===0?A.canvas:E.canvas,0,0);if(z<6)requestAnimationFrame(paso)}};
  requestAnimationFrame(paso)}
// ---- aplica un diseño completo y lo enciende
const pon=(id,v)=>{const e=$(id);if(!e)return;if(e.type=='radio')e.checked=true;else e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))};
function aplica(o,ir=true){const d={w:100,...o};if(d.t!=null)pon('t',d.t);for(const n of'fcidozbp')if(d[n]!=null)pon(n+d[n]);pon('w',d.w);if(D3)sal3();
  if(!ON)$('on').click();pinta();if(EST&&EST.min>d.w&&!EST.T.bad.size)pon('w',Math.min(150,EST.min));
  if(ir)document.querySelector('main').scrollIntoView({behavior:quieto?'auto':'smooth'});
  cancelAnimationFrame(q);q=0;minis();setTimeout(escribe,ir?450:0)}
$('es').onclick=()=>{if(D3)sal3();if(!ON)$('on').click();cancelAnimationFrame(q);q=0;escribe()};
$('hf').onsubmit=e=>{e.preventDefault();const t=$('ht').value.trim()||$('ht').placeholder,w=t.split(/\s+/);let r=t;
  if(t.length>14&&w.length>1){let best=99;for(let i=1;i<w.length;i++){const a=w.slice(0,i).join(' '),b=w.slice(i).join(' '),m=Math.max(a.length,b.length);if(m<best){best=m;r=a+'\n'+b}}}
  $('ht').blur();aplica({t:r,f:0,c:1,i:0,p:0,b:0})};
$('sw').onclick=()=>{const no=$('lu').classList.toggle('no');$('sw').textContent=no?'Encender la luz':'Apagar la luz';$('sw').setAttribute('aria-pressed',!no)};
// ---- ideas por giro: [texto, letra, color, icono, lugar, color del icono, pared]
const GI=[['Cafetería','cafeterias',[['Primero café',2,1,10,0,0,3],['Un cafecito\ny ya',0,1,0,0,0,3],['Hecho\ncon amor',1,0,1,1,5,3]]],
['Taquería','taquerias',[['¡Pásele!',0,4,13,0,3,0],['Con todo',4,3,13,1,0,0],['Otra orden',1,4,0,0,0,0]]],
['Barbería','barberias',[['Bien fresco',1,0,14,0,5,2],['Corte fino',2,1,3,3,3,2],['Hoy sí te ves',3,8,0,0,0,2]]],
['Uñas y belleza','belleza',[['Hola, guapa',2,5,0,0,0,5],['Uñas de diosa',1,0,6,0,6,5],['Ponte bella',0,5,1,1,0,5]]],
['Gimnasio','gimnasios',[['Una más',4,9,15,3,0,2],['¡Dale duro!',3,4,4,0,3,2],['Sin excusas',1,8,0,0,0,2]]],
['Bar','bares',[['Salud',0,3,11,2,0,1],['La última\ny nos vamos',1,5,12,0,8,1],['Noche larga',2,6,5,0,2,1]]],
['Fiestas y bodas','fiestas',[['Feliz\nCumple',1,0,8,2,6,4],['Nos casamos',2,1,1,3,0,4],['Mis XV',0,5,3,3,3,4]]],
['Mascotas','mascotas',[['Amor\nde 4 patas',1,1,17,1,0,2],['Buen chico',4,8,17,0,0,2],['Aquí mandan\nellos',3,9,0,0,0,2]]]];
let gn=0;$('gi').innerHTML=GI.map((x,i)=>`<button type="button" data-i="${i}">${x[0]}</button>`).join('');
$('fr').innerHTML=[0,1,2].map(i=>`<button type="button" data-i="${i}"><canvas width="640" height="400"></canvas></button>`).join('');
const plan=x=>({t:x[0],f:x[1],c:x[2],i:x[3],o:x[4],d:x[5],p:x[6],z:1,b:0});
function frases(){if(!L)return;[...$('gi').children].forEach((b,i)=>b.setAttribute('aria-pressed',i==gn));
  [...$('fr').children].forEach((b,i)=>{const x=GI[gn][2][i],c=b.firstChild,g=c.getContext('2d'),T=trazos(L[x[1]],x[0],x[3]?{n:x[3]-1,o:x[4],s:1.3}:null),k=Math.min(500/(T.b-T.a),250/(T.d-T.c));
    b.setAttribute('aria-label',`Ver en la pared: ${x[0].replace('\n',' ')}`);g.setTransform(1,0,0,1,0,0);g.shadowBlur=0;g.clearRect(0,0,640,400);g.lineCap=g.lineJoin='round';
    for(const[q,ci]of[[0,x[2]],[1,x[5]?x[5]-1:x[2]]]){const r=C[ci][1];ruta(g,T,k,320,200,q);g.strokeStyle=g.shadowColor=`rgb(${r})`;for(const[bl,w]of[[60,9],[22,9]]){g.shadowBlur=bl;g.lineWidth=w;g.stroke()}g.shadowBlur=0;g.strokeStyle='rgba(255,255,255,.82)';g.lineWidth=4.5;g.stroke()}})}
$('gi').onclick=e=>{const b=e.target.closest('button');if(b){gn=+b.dataset.i;frases()}};
$('fr').onclick=e=>{const b=e.target.closest('button');if(b)aplica(plan(GI[gn][2][+b.dataset.i]))};
$('az').onclick=()=>{let o;do{const i=Math.random()*GI.length|0;o=plan(GI[i][2][Math.random()*3|0]);if(o.t!=$('t').value)gn=i}while(o.t==$('t').value);frases();aplica(o)};
// ---- foto de la pared: se queda en el aparato
$('p6').closest('label').hidden=true;const verFoto=()=>{const f=P[val('p')][0]=='foto';$('fx').hidden=!f;$('c').classList.toggle('fo',f);$('pv').textContent=(+$('pm').value).toFixed(1)+' m'};
$('foto').onchange=e=>{const f=e.target.files[0];if(!f)return;const i=new Image,u=URL.createObjectURL(f);
  i.onload=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),r=Math.max(W/i.naturalWidth,H/i.naturalHeight),w=i.naturalWidth*r,h=i.naturalHeight*r;g.drawImage(i,(W-w)/2,(H-h)/2,w,h);URL.revokeObjectURL(u);im.foto=c;OX=OY=0;$('mf').getContext('2d').drawImage(c,0,0,200,150);$('p6').closest('label').hidden=false;if(D3)sal3();pon('p6');verFoto();
    document.querySelector('main').scrollIntoView({behavior:quieto?'auto':'smooth'});cancelAnimationFrame(q);q=0;pinta();setTimeout(escribe,450)};
  i.onerror=()=>{URL.revokeObjectURL(u);aviso('No pudimos abrir esa foto. Prueba con una JPG o PNG.')};i.src=u;e.target.value=''};
$('f').addEventListener('input',verFoto);
{let a=null;const c=$('c'),lim=()=>{OX=Math.max(-W*.48,Math.min(W*.48,OX));OY=Math.max(-H*.4,Math.min(H*.55,OY))};
 c.onpointerdown=e=>{if(!c.classList.contains('fo'))return;a=[e.clientX,e.clientY,OX,OY,W/c.clientWidth];c.setPointerCapture(e.pointerId)};
 c.onpointermove=e=>{if(!a)return;OX=a[2]+(e.clientX-a[0])*a[4];OY=a[3]+(e.clientY-a[1])*a[4];lim();FAST=true;turno++;if(!q)q=requestAnimationFrame(()=>{q=0;pinta()})};
 c.onpointerup=c.onpointercancel=()=>{if(a){a=null;FAST=false;todo()}};
 c.tabIndex=0;c.onkeydown=e=>{const d={ArrowLeft:[-20,0],ArrowRight:[20,0],ArrowUp:[0,-20],ArrowDown:[0,20]}[e.key];if(d&&c.classList.contains('fo')){e.preventDefault();OX+=d[0];OY+=d[1];lim();todo()}}}
// ---- vista 3D
let D3=null,cargando;
const trae3=()=>cargando??=new Promise((r,x)=>{if(self.THREE)return r();const s=document.createElement('script');s.src='three.min.js';s.onload=r;s.onerror=()=>{cargando=null;x()};document.head.append(s)});
function sal3(){if(!D3)return;cancelAnimationFrame(D3.raf);D3.ren.dispose();D3.ren.domElement.remove();D3=null;$('v3').hidden=true;$('c').hidden=false;$('b3').textContent='Ver en 3D';$('b3').setAttribute('aria-pressed',false)}
$('b3').onclick=async()=>{if(D3){sal3();todo();return}const b=$('b3');if(!EST||!$('t').value.trim()&&!val('i'))return;b.textContent='Cargando…';
  try{await trae3();const T=THREE,ren=new T.WebGLRenderer({antialias:true});turno++;ren.setPixelRatio(Math.min(devicePixelRatio,2));ren.outputEncoding=T.sRGBEncoding;$('c').hidden=true;$('v3').hidden=false;$('v3').append(ren.domElement);
    D3={ren,cam:new T.PerspectiveCamera(32,4/3,.01,20),a:-.5,e:.12,libre:!quieto,t:0};const v=$('v3');ren.setSize(v.clientWidth,v.clientHeight,false);arma3();b.textContent='Salir de 3D';b.setAttribute('aria-pressed',true);
    let p=null;v.onpointerdown=e=>{p=[e.clientX,e.clientY,D3.a,D3.e];D3.libre=false;v.setPointerCapture(e.pointerId)};v.onpointermove=e=>{if(p&&D3){D3.a=Math.max(-1.15,Math.min(1.15,p[2]-(e.clientX-p[0])*.006));D3.e=Math.max(-.5,Math.min(.75,p[3]+(e.clientY-p[1])*.005))}};v.onpointerup=v.onpointercancel=()=>p=null;
    v.tabIndex=0;v.setAttribute('role','img');v.setAttribute('aria-label','Letrero en 3D. Usa las flechas para girarlo.');v.onkeydown=e=>{const d={ArrowLeft:-.1,ArrowRight:.1}[e.key];if(d&&D3){D3.libre=false;D3.a=Math.max(-1.15,Math.min(1.15,D3.a+d))}};
    const vuelta=()=>{if(!D3)return;if(D3.libre){D3.t+=.012;D3.a=Math.sin(D3.t-.9)*.62}const w=v.clientWidth,h=v.clientHeight,z=ren.getSize(new T.Vector2);if(w&&(z.x!=w||z.y!=h))ren.setSize(w,h,false);
      const c=D3.cam,r=D3.r;c.position.set(Math.sin(D3.a)*Math.cos(D3.e)*r,Math.sin(D3.e)*r,Math.cos(D3.a)*Math.cos(D3.e)*r);c.lookAt(0,0,.02);ren.render(D3.esc,c);D3.raf=requestAnimationFrame(vuelta)};vuelta()}
  catch(x){sal3();$('c').hidden=false;$('v3').hidden=true;b.textContent='Ver en 3D';aviso('Este aparato no pudo abrir la vista 3D.')}};
function arma3(){const T=THREE,{T:tz,S,k,cx,cy,rect,partes,w,h,mar}=EST,esc=new T.Scene,mx=(tz.a+tz.b)/2,my=(tz.c+tz.d)/2;if(!tz.out.length)return;
  const hx=h=>new T.Color(h).convertSRGBToLinear();esc.background=hx(0x0c1a52);D3.r=Math.max(w*1.32,h*1.95)+.35;
  esc.add(new T.AmbientLight(0xffffff,ON?.42:.9));const sol=new T.DirectionalLight(0xfff2dd,ON?.22:.75);sol.position.set(-2,2,3);esc.add(sol);
  const muro=new T.Mesh(new T.PlaneGeometry(14,10),new T.MeshStandardMaterial({color:hx(0x223f9e),roughness:.95}));esc.add(muro);
  // resplandor sobre el muro
  if(ON){const tw=w+1.1,th=h+1.1,c=document.createElement('canvas'),e=1024/Math.max(tw,th);c.width=tw*e;c.height=th*e;const g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,c.width,c.height);g.lineCap=g.lineJoin='round';g.globalCompositeOperation='lighter';
    for(const[q,rgb]of partes){ruta(g,tz,k*e,c.width/2-5000,c.height/2,q);g.strokeStyle='#fff';g.shadowOffsetX=5000;for(const[b,a,l]of[[.26,.6,.03],[.09,.5,.016],[.03,.55,.010]]){g.shadowBlur=b*e;g.shadowColor=`rgba(${rgb},${a})`;g.lineWidth=l*e;g.stroke()}}
    const tx=new T.CanvasTexture(c);tx.encoding=T.sRGBEncoding;for(const[z,o]of[[.002,.85],[.046,.38]]){const m=new T.Mesh(new T.PlaneGeometry(tw,th),new T.MeshBasicMaterial({map:tx,transparent:true,opacity:o,blending:T.AdditiveBlending,depthWrite:false}));m.position.z=z;m.renderOrder=z>.01?3:1;esc.add(m)}}
  // acrílico
  const pts=rect?(()=>{const W2=w/2,H2=h/2,r=.02,o=[];for(const[sx,sy,a]of[[1,1,0],[-1,1,1],[-1,-1,2],[1,-1,3]])for(let i=0;i<=8;i++){const t=(a+i/8)*Math.PI/2;o.push(new T.Vector2(sx*(W2-r)+r*Math.cos(t),sy*(H2-r)+r*Math.sin(t)))}return o})():PTS.map(p=>new T.Vector2((p[0]-cx)/PM,-(p[1]-cy)/PM));
  const geo=new T.ExtrudeGeometry(new T.Shape(pts),{depth:.005,bevelEnabled:false}),ac=new T.Mesh(geo,new T.MeshPhysicalMaterial({color:0xffffff,transparent:true,opacity:.10,roughness:.06,clearcoat:1,depthWrite:false}));ac.position.z=.030;ac.renderOrder=2;esc.add(ac);
  for(const z of[.030,.035]){const l=new T.LineLoop(new T.BufferGeometry().setFromPoints(pts.map(p=>new T.Vector3(p.x,p.y,z))),new T.LineBasicMaterial({color:0xffffff,transparent:true,opacity:z>.03?.75:.35}));l.renderOrder=2;esc.add(l)}
  const met=new T.MeshStandardMaterial({color:hx(0xc9ccd4),metalness:.2,roughness:.35});for(const a of[35,145,215,325]){const d=[Math.cos(a*Math.PI/180),Math.sin(a*Math.PI/180)],p=pts.reduce((m,q)=>q.x*d[0]+q.y*d[1]>m.x*d[0]+m.y*d[1]?q:m),n=1-.016/p.length();for(const[r,l,z]of[[.006,.030,.015],[.009,.006,.038]]){const c=new T.Mesh(new T.CylinderGeometry(r,r,l,24),met);c.rotation.x=Math.PI/2;c.position.set(p.x*n,p.y*n,z);esc.add(c)}}
  // tira
  for(const s of tz.out){const rgb=(partes.length>1?partes[s.i||0]:partes[0])[1].split(',').map(v=>v/255),ps=s.p.map(p=>new T.Vector3((p[0]-mx)*k,(p[1]-my)*k,0));if(ps.length<2)continue;
    const cv=new T.CatmullRomCurve3(ps,!!s.z,'centripetal'),n=Math.min(260,Math.max(8,Math.round(cv.getLength()/.005))),f=ON?.70:.0,col=new T.Color(...rgb.map(v=>v+(1-v)*f)).convertSRGBToLinear();
    const g=new T.TubeGeometry(cv,n,.0042,10,!!s.z),m=new T.Mesh(g,ON?new T.MeshBasicMaterial({color:col}):new T.MeshStandardMaterial({color:hx(0xe2dfd8),roughness:.5}));m.scale.z=1.5;m.position.z=.0412;esc.add(m);
    if(ON){const d=new T.Mesh(g,new T.MeshBasicMaterial({color:new T.Color(...rgb).convertSRGBToLinear()}));d.scale.z=1.1;d.position.z=.0385;esc.add(d)}}
  D3.esc=esc}
// ---- imagen para compartir y enlace del diseño
const dentro=!!self.claude||/claude/.test(location.hostname),datos=()=>({t:$('t').value,w:+$('w').value,...Object.fromEntries([...'fcidozbp'].map(n=>[n,val(n)]))});
const enlace=()=>location.origin+location.pathname+'#d='+btoa(String.fromCharCode(...new TextEncoder().encode(JSON.stringify(datos())))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
function abre(){const h=location.hash;if(h.startsWith('#d='))try{const d=JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(h.slice(3).replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0))));if(d.p==6)d.p=0;d.t=String(d.t).slice(0,60);setTimeout(()=>aplica(d),300)}catch{}
  const i=GI.findIndex(x=>'#'+x[1]==h);if(i>=0){gn=i;setTimeout(()=>$('ideas').scrollIntoView(),200)}}
addEventListener('hashchange',abre);
$('cp').onclick=async()=>{if(!spec)return;await document.fonts.ready;if(D3)sal3();cancelAnimationFrame(q);q=0;turno++;pinta();const c=document.createElement('canvas');c.width=1080;c.height=1350;const g=c.getContext('2d');g.drawImage($('c'),0,0,W,980,0,0,1400*1080/1400,980*1080/1400);
  const y=756;g.drawImage($('c'),70,0,1260,980,0,0,1080,840);g.fillStyle='#16296f';g.fillRect(0,840,1080,510);g.fillStyle='#fff6e6';g.font='800 72px Figtree';g.fillText('Así se vería',72,960);g.fillText('mi letrero de neón',72,1040);g.font='500 38px Figtree';g.fillStyle='#c9d2f3';g.fillText(`${$('m').textContent}. Diseña el tuyo gratis.`,72,1112);
  g.strokeStyle='#ff6a3d';g.lineWidth=9;for(const r of[30,11]){g.beginPath();g.arc(104,1236,r,0,7);g.stroke()}g.fillStyle='#fff6e6';g.font='800 46px Figtree';g.fillText('Punto de Diseño',158,1252);
  const u=c.toDataURL('image/jpeg',.9);$('di').src=u;const f=await new Promise(r=>c.toBlob(b=>r(new File([b],'mi-neon.jpg',{type:'image/jpeg'})),'image/jpeg',.9)),sh=!dentro&&navigator.canShare?.({files:[f]});
  $('ds').hidden=!sh;$('ds').onclick=()=>navigator.share({files:[f],text:'Mira cómo se vería mi letrero de neón: '+enlace()}).catch(()=>{});$('dd').hidden=$('dl').hidden=dentro;$('dd').href=u;$('dl').onclick=async()=>{try{await navigator.clipboard.writeText(enlace());$('dl').textContent='Enlace copiado'}catch{$('dm').textContent=enlace()}};
  $('dl').textContent='Copiar enlace';$('dm').textContent=dentro?'Mantén presionada la imagen (o clic derecho) para guardarla y mandarla.':'Mándala por WhatsApp o súbela a tus historias.';$('dg').showModal()};
$('dc').onclick=()=>$('dg').close();
let q=0;const todo=''')
R("const minisYa=()=>{minis();frases()};\n","")
R("g.drawImage($('c'),0,0,W,980,0,0,1400*1080/1400,980*1080/1400);\n  const y=756;","")
R('<h2>Ideas para tu negocio</h2>','<h2>Así se pueden ver terminados</h2>')
# ---------- buscadores
R('<meta name="viewport"','''<meta name="description" content="Diseña tu letrero de neón LED: escribe tu texto, elige letra, color e icono, pruébalo en una foto de tu pared y gíralo en 3D antes de pedirlo.">
<meta property="og:type" content="website"><meta property="og:title" content="Mira tu nombre en neón | Punto de Diseño"><meta property="og:description" content="Escribe tu texto y pruébalo en tu propia pared."><meta property="og:image" content="portada.jpg"><meta name="theme-color" content="#0b1539">
<meta name="viewport"''')
R("<title>Punto de Diseño</title>","<title>Letreros de neón LED a tu medida | Punto de Diseño</title>")
R("un diseñador donde el cliente escribe texto y elige letra, color, icono, base y pared, ejemplos","un diseñador donde el cliente escribe texto, lo ve trazarse, lo prueba en una foto de su pared, lo gira en 3D y crea una imagen para compartir, ideas por giro, ejemplos")
# ---------- datos públicos del taller
R("const WHATSAPP='';","const WHATSAPP='526683680894';")
R('<div id="nt"><dt>WhatsApp</dt><dd>Por agregar</dd></div><div><dt>Dirección</dt><dd>Por agregar</dd></div><div><dt>Horario</dt><dd>Por agregar</dd></div><div><dt>Redes</dt><dd>Por agregar</dd></div>',
'<div><dt>WhatsApp (solo texto)</dt><dd>668 368 0894</dd></div><div><dt>Teléfono</dt><dd><a href="tel:+526682393308">668 239 3308</a></dd></div><div><dt>Correo</dt><dd><a href="mailto:info@puntodediseno.com">info@puntodediseno.com</a></dd></div><div><dt>Dirección</dt><dd>Blvd. Río Fuerte 768, 81240, Los Mochis, Sinaloa</dd></div><div><dt>Horario</dt><dd>9:00 a 19:00, días por confirmar</dd></div><div><dt>Facebook</dt><dd><a href="https://www.facebook.com/puntodediseno01/">puntodediseno01</a></dd></div>')
R(";$('nt').hidden=true","")
R('<section id="pasos">','<section id="mas"><div class="in"><h2>También diseñamos e imprimimos</h2><ul><li>Diseño gráfico</li><li>Impresión digital</li><li>Papel tapiz</li><li>Cuadros decorativos</li><li>Material promocional</li></ul></div></section>\n<section id="pasos">')
R("#ideas{background","#mas{background:var(--cr);color:var(--tx);padding-bottom:76px}#mas .in{display:grid;grid-template-columns:1fr 1fr;gap:24px 56px}#mas ul{list-style:none;margin:0;padding:0}#mas li{font-size:24px;font-weight:700;padding:12px 0;border-bottom:1px solid #cbbd9c}\n#ideas{background")
R("#contacto .in{grid-template-columns:minmax(0,1fr)}","#contacto .in,#mas .in{grid-template-columns:minmax(0,1fr)}")
R("contacto por completar","contacto")
R("Escribe tu texto y pruébalo en tu propia pared.","Letreros de neón LED en Los Mochis. Escribe tu texto y pruébalo en tu propia pared.")
open('pd/sitio/index.html','w').write(s)
