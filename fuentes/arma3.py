import json,io,re,segno
exec(open('pd/arma2.py').read())
LG=json.load(open('pd/logo.json'));vb=LG['vb']
LOGO=lambda c,h:f'<svg class="{c}" viewBox="0 0 {vb[0]} {vb[1]}" role="img" aria-label="Punto de Diseño"><path fill-rule="evenodd" d="{LG["d"]}"/></svg>'
# ---------- logo real
i=s.index('<a class="lo"');j=s.index('</a>',i)
s=s[:i]+'<a class="lo" href="#inicio">'+LOGO('lg',0)+s[j:]
R(".lo svg{width:28px;height:28px;fill:none;stroke:var(--hot);stroke-width:4}",".lo svg{height:46px;width:auto;fill:var(--ink);display:block}")
R("g.strokeStyle='#ff6a3d';g.lineWidth=9;for(const r of[30,11]){g.beginPath();g.arc(104,1236,r,0,7);g.stroke()}g.fillStyle='#fff6e6';g.font='800 46px Figtree';g.fillText('Punto de Diseño',158,1252);",
"g.save();g.translate(72,1176);g.scale(110/%d,110/%d);g.fillStyle='#faf7f1';g.fill(new Path2D(document.querySelector('.lg path').getAttribute('d')),'evenodd');g.restore();"%(vb[1],vb[1]))
R('alt="Letrero de neón con el nombre Punto de Diseño sobre una mesa de taller con acrílicos, madera y rollos de tira LED"','alt="Logotipo de Punto de Diseño en acrílico blanco con luz cálida detrás, sobre una mesa de taller"')
R("object-position:47% 28%}","object-position:50% 0}");R("#po img{object-position:46% 40%}","#po img{object-position:50% 0}")
# ---------- contacto confirmado
R('<dt>WhatsApp (solo texto)</dt><dd>668 368 0894</dd>','<dt>WhatsApp</dt><dd>668 368 0894</dd>')
R('<a href="mailto:info@puntodediseno.com">info@puntodediseno.com</a>','<a href="mailto:puntodediseno01@gmail.com">puntodediseno01@gmail.com</a>')
R('<div><dt>Horario</dt><dd>9:00 a 19:00, días por confirmar</dd></div>','<div><dt>Horario</dt><dd>Por confirmar</dd></div>')
R('>puntodediseno01</a></dd></div>','>Punto de Diseño</a></dd></div><div><dt>Instagram y TikTok</dt><dd>Punto de Diseño</dd></div>')
# ---------- catálogo con el nombre del cliente
b=io.BytesIO();segno.make('https://www.facebook.com/puntodediseno01/',error='m').save(b,kind='svg',xmldecl=False,svgns=True,border=2,dark='#101010',light='#ffffff',omitsize=True)
QR=b.getvalue().decode().replace('<svg ','<svg role="img" aria-label="Código QR que abre el Facebook de Punto de Diseño" ',1)
PR=[('neon','Neón LED','Para negocios, eventos o el nombre de tu habitación.'),('halo','Acrílico con luz trasera','Letras con halo de luz sobre la pared.'),('l3d','Letras 3D','Letras individuales de acrílico con corte CNC.'),('caja','Caja de luz','Se ve de día y de noche.'),('prem','Acrílico Premium','Para recepciones y oficinas.'),('delu','Acrílico Deluxe','Doble capa con relieve.'),('tran','Acrílico transparente','Con vinil y efecto flotante.'),('juni','Acrílico Junior','La opción económica.'),('canv','Canvas','Fotos, arte o tu marca en gran formato.'),('qr','Letrero QR','Para menú, Wi-Fi, Instagram, pagos o reseñas.')]
card=''.join(f'<li class="{c}"><div class="mu">'+('<canvas id="pn" width="640" height="400" role="img" aria-label="Tu nombre en neón"></canvas>' if c=='neon' else f'<div class="pz">{QR}<span>Escanéame</span></div>' if c=='qr' else '<div class="pz"><span class="nm"></span></div>')+f'</div><h3>{n}</h3><p>{d}</p><a data-p="{n}" target="_blank" rel="noopener">Cotizar {n[0].lower()+n[1:]}</a></li>\n' for c,n,d in PR)
i=s.index('<section id="mas">');j=s.index('</section>\n',i)+11;s=s[:i]+s[j:]
i=s.index('#mas{background');j=s.index('\n#ideas{background',i)+1;s=s[:i]+s[j:];R(',#mas .in{grid-template','{grid-template') if False else R('#contacto .in,#mas .in{','#contacto .in{')
R('<section id="ideas">',f'''<section id="productos"><div class="in"><div class="ti"><h2>Tu nombre en todo lo que hacemos</h2><p>Escríbelo una vez y compáralo en los diez productos. Son ilustraciones, no fotos.</p></div>
<div id="pf"><label for="pt">Tu nombre o el de tu negocio</label><input id="pt" maxlength="22" autocomplete="off" value="Tu Negocio"></div><ul id="pl">{card}</ul><p id="tm">También hacemos diseño gráfico, impresión digital, stickers y vinil.</p></div></section>
<section id="ideas">''')
R('<a class="n" href="#ideas">Ideas</a>','<a class="n" href="#productos">Productos</a><a class="n" href="#ideas">Ideas</a>')
R('<h1>Letreros de neón LED hechos a tu medida</h1>','<h1>Letreros de neón, acrílico y luz para tu negocio</h1>')
R('<title>Letreros de neón LED a tu medida | Punto de Diseño</title>','<title>Letreros en Los Mochis: neón, acrílico y cajas de luz | Punto de Diseño</title>')
R('content="Diseña tu letrero de neón LED: escribe','content="Letreros de neón LED, acrílico, letras 3D, cajas de luz y canvas en Los Mochis, Sinaloa. Escribe')
R('Letreros de neón LED en Los Mochis. Escribe','Letreros en Los Mochis. Escribe')
R('un taller de letreros de neón LED.','un estudio de letreros de neón, acrílico y luz en Los Mochis.')
R('Azul cobalto, crema y naranja.','Negro, blanco y luz cálida, con su logotipo.')
R('ideas por giro, ejemplos','un catálogo de diez productos con el nombre del cliente en cada uno, ideas por giro, ejemplos')
R('<h2>Diseña tu letrero</h2>','<h2>Diseña tu neón</h2>')
R('<li><h3>Lo diseñas</h3><p>Usas el diseñador de esta página o nos mandas tu idea o tu logo.</p>','<li><h3>Lo eliges</h3><p>Diseñas tu neón aquí, escoges un producto o nos mandas tu logo.</p>')
R('<p>Cortamos la base, armamos la tira y probamos que encienda bien.</p>','<p>Cortamos, armamos y revisamos cada pieza antes de entregarla.</p>')
R('Imágenes en 3D de muestra, con negocios inventados.','Neones de muestra hechos en 3D, con negocios inventados.')
R("#ideas{background",""".lo{flex:none}#productos{background:var(--cr);color:var(--tx);padding-bottom:76px}#productos .ti p,#tm{color:#5c564e}#tm{margin:36px 0 0;font-size:18px}#pf{margin:0 0 30px;max-width:460px}#pf label{display:block;font-weight:700;margin-bottom:8px}#pt{width:100%;min-height:54px;font:600 20px Figtree,sans-serif;padding:8px 16px;border:2px solid var(--tx);border-radius:8px;background:#fff;color:var(--tx)}#pt:focus-visible{outline:3px solid #b36b00}
#pl{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:34px 20px}#pl li{grid-column:span 3}#pl li:nth-child(-n+2){grid-column:span 6}#pl h3{margin-top:14px}#pl p{margin:4px 0 0;font-size:16px;color:#5c564e}#pl a{display:inline-flex;align-items:center;min-height:44px;font-weight:700;color:var(--tx)}
.mu{height:230px;border-radius:6px;overflow:hidden;display:grid;place-items:center;background:linear-gradient(160deg,#d9d3c9,#b8b0a3)}#pl li:nth-child(-n+2) .mu{height:340px}.mu canvas{width:100%;height:100%;object-fit:contain}
.pz{position:relative;width:78%;height:58%;display:grid;place-items:center;border-radius:6px}.nm{font-weight:800;line-height:1.02;letter-spacing:-.01em;white-space:pre;text-align:center;font-size:30px}
.neon .mu{background:radial-gradient(#37302a,#0e0c0b)}.halo .mu{background:radial-gradient(ellipse at 50% 50%,#6a5c4c,#1d1916 75%)}.halo .pz,.l3d .pz{width:88%;height:80%}.halo .nm{color:#171310;text-shadow:0 0 .06em #fff,0 0 .2em #fff0d2,0 0 .45em #ffd28a,0 0 1em #ffab45}
.l3d .mu{background:linear-gradient(150deg,#e9e4da,#c5bcab)}.l3d .nm{color:#1d1b19;text-shadow:.012em .012em #a89f93,.024em .024em #a0978b,.036em .036em #978e82,.048em .048em #8d8479,.06em .06em #837a6f,.16em .2em .16em #0007}
.caja .mu{background:linear-gradient(#3a3531,#161311)}.caja .pz{background:radial-gradient(#fff,#fff3d6);border:7px solid #0c0b0a;color:#161412;box-shadow:0 0 50px #ffeab299,0 12px 20px #0008}
.prem .pz{background:linear-gradient(125deg,#141312 40%,#3b3835 50%,#141312 60%);color:#fff;box-shadow:8px 12px 18px #0006}.prem .nm{text-shadow:1px 2px 2px #0009}.prem .pz::before,.tran .pz::before{content:"";position:absolute;inset:7px;background:radial-gradient(circle at 5px 5px,#f2f2f2 3px,#777 4px,#0000 5px) 0 0/calc(100% - 10px) calc(100% - 10px)}
.delu .pz{background:#5b2333;box-shadow:8px 12px 18px #0006}.delu .pz::before{content:"";position:absolute;inset:11px;border-radius:4px;background:linear-gradient(125deg,#fffaf0,#efe6d3);box-shadow:3px 5px 7px #0008}.delu .nm{position:relative;color:#5b2333;text-shadow:.03em .05em .06em #0006}
.tran .pz{background:linear-gradient(125deg,#ffffff70,#ffffff26 45%,#ffffff80 52%,#ffffff26 62%);border:1.5px solid #ffffffd0;box-shadow:16px 20px 22px #0003}.tran .nm{color:#1b1b1f;text-shadow:12px 14px 7px #0003}
.juni .pz{background:#fff;color:#161412;box-shadow:2px 3px 5px #0004}
.canv .pz{border-radius:1px;color:#fff6e6;background:repeating-linear-gradient(0deg,#ffffff12 0 1px,#0000 1px 3px),repeating-linear-gradient(90deg,#00000012 0 1px,#0000 1px 3px),linear-gradient(160deg,#e8a35c,#a8543f 48%,#3b2430);box-shadow:5px 5px #26161e,14px 18px 20px #0006}
.qr .pz{width:auto;height:86%;aspect-ratio:.8;background:#fff;color:#101010;padding:9px;grid-template-rows:minmax(0,1fr) auto;box-shadow:6px 9px 15px #0005}.qr svg{height:100%;max-width:100%;min-height:0}.qr .pz span{font-weight:800;font-size:16px}
#ideas{background""")
R(".g,ol{grid-template-columns:repeat(2,minmax(0,1fr))}}",".g,ol{grid-template-columns:repeat(2,minmax(0,1fr))}#pl li:nth-child(n){grid-column:span 6}}")
R(".g{grid-template-columns:minmax(0,1fr)}ol{",".lo svg{height:40px}.g{grid-template-columns:minmax(0,1fr)}#pl{gap:26px 12px}#pl li:nth-child(-n+2){grid-column:1/-1}#pl li:nth-child(-n+2) .mu{height:230px}.mu{height:150px}#pl h3{font-size:18px}#pl p{font-size:15px}ol{")
R("$('dc').onclick=","""// ---- el mismo nombre en cada producto
const parte=t=>{const w=t.split(/\\s+/);let r=t,m=99;if(t.length>9)for(let i=1;i<w.length;i++){const a=w.slice(0,i).join(' '),b=w.slice(i).join(' '),n=Math.max(a.length,b.length);if(n<m){m=n;r=a+'\\n'+b}}return r};
const nombra=()=>{const t=$('pt').value.trim()||'Tu Negocio',t2=parte(t);document.querySelectorAll('.nm').forEach(e=>{e.textContent=t2;e.style.fontSize='100px';const p=e.parentElement,z=Math.min(p.clientWidth*.84/e.offsetWidth,p.clientHeight*.7/e.offsetHeight)*100;e.style.fontSize=Math.max(9,Math.min(78,z))+'px'});
  document.querySelectorAll('[data-p]').forEach(e=>e.href=`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(`Hola, Punto de Diseño. Quiero cotizar: ${e.dataset.p}. Nombre o texto: ${t}`)}`);
  if(!L)return;const g=$('pn').getContext('2d'),T=trazos(L[1],t2),r=C[1][1];g.setTransform(1,0,0,1,0,0);g.shadowBlur=0;g.clearRect(0,0,640,400);if(!T.out.length)return;const k=Math.min(540/(T.b-T.a),290/(T.d-T.c));g.lineCap=g.lineJoin='round';ruta(g,T,k,320,200);g.strokeStyle=g.shadowColor=`rgb(${r})`;for(const b of[70,26]){g.shadowBlur=b;g.lineWidth=9;g.stroke()}g.shadowBlur=0;g.strokeStyle='#ffffffd9';g.lineWidth=4.5;g.stroke()};
$('pt').addEventListener('input',nombra);addEventListener('resize',nombra);document.fonts.ready.then(nombra);
$('hf').addEventListener('submit',()=>{$('pt').value=($('ht').value.trim()||$('ht').placeholder).slice(0,22);nombra()});
$('dc').onclick=""")
R("abre();todo();frases()}","abre();todo();frases();nombra()}")
# ---------- paleta de la marca: negro, blanco y luz cálida
for a,b_ in {'#16296f':'#1b1816','#0b1539':'#0d0c0b','#0a1230':'#0a0908','#14235c':'#1b1816','#fff6e6':'#faf7f1','#bcc5e6':'#c4beb5','#ff6a3d':'#ffc56b','#3a4d96':'#5a534b','#fff1d8':'#f5f3ef','#141d47':'#161412','#6d82d6':'#8a8278','#7f94e6':'#8a8278','#8f9ccb':'#a39c92','#060b20':'#060505','#1b3189':'#332d28','#0d1a50':'#141210','#030716':'#000000','#5167bd':'#4a453f','#240a02':'#1a1206','#4a5380':'#5c564e','#c9d2f3':'#d0c9bf','0x0c1a52':'0x14110f','0x223f9e':'0x55504a'}.items():
    s=s.replace(a,b_)
print('azules restantes',set(re.findall(r'#[0-3][0-9a-f][0-9a-f]{2}[5-9a-f][0-9a-f]\b',s)))
s=s.replace('</style>','@media(max-width:389px){header .in{padding-inline:16px}header .lo svg{width:calc(100vw - 122px);height:auto}}\n</style>',1)
open('pd/sitio/index.html','w').write(s)
