import re
s=open('gen/sitio/index.html').read()
css=re.search(r'<style>(.*?)</style>',s,re.S)[1];main=re.search(r'<main>(.*?)</main>',s,re.S)[1];js=re.search(r'<script>\{(.*)\}</script>',s,re.S)[1]
def R(t,a,b):
    assert t.count(a)==1,(t.count(a),a);return t.replace(a,b)
# --- diseñador con la marca del taller
main=R(main,'<h1>Diseña tu neón</h1>','')
main=R(main,'<button type="button" id="k">Copiar mi pedido</button>','<button type="button" id="k">Copiar mi pedido</button>\n<p id="wa" hidden><a class="b" id="wl" target="_blank" rel="noopener">Pedir por WhatsApp</a></p>')
js=R(js,'const P=[["bar"','const P=[["bar"') if 'const P=[["bar"' in js else R(js,'P=[["bar","Follaje"],','P=[["taller","El taller"],["bar","Follaje"],')
js=R(js,',["oscuro","Muro oscuro"]','')
js=R(js,'dy=-k*980','dy=-k*(font.n=="Corrida"?1330:1020)')
js=R(js,"$('t').value.trim()||'Mi Negocio'","$('t').value.trim()||'Tu Negocio'")
js=R(js,"spec=`Hola, quiero cotizar este neón:","spec=`Hola, Punto de Diseño. Quiero cotizar este neón:")
js=R(js,"  $('c').setAttribute('aria-label'","  if(WHATSAPP){$('wa').hidden=false;$('wl').href=`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(spec)}`}\n  $('c').setAttribute('aria-label'")
js="\n// Número de WhatsApp con lada de país y sin espacios, por ejemplo 52 + 10 dígitos. Vacío: solo se copia el pedido.\nconst WHATSAPP='';"+js
js=js.rstrip()+'''
if(WHATSAPP){$('ct').hidden=false;$('ct').href='https://wa.me/'+WHATSAPP;$('nt').hidden=true}
'''
main=R(main,'Mi Negocio</textarea>','Tu Negocio</textarea>')
css=css[:css.index(':root{')].replace('@font-face{font-family:"Playwrite MX";src:url(playwrite.ttf);font-weight:100 400}','')+''':root{color-scheme:dark;--az:#16296f;--no:#0b1539;--bg:#0a1230;--p:#14235c;--ink:#fff6e6;--dim:#bcc5e6;--hot:#ff6a3d;--ln:#3a4d96;--cr:#fff1d8;--tx:#141d47}
html{scroll-behavior:smooth}*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--no);color:var(--ink);font:17px/1.55 Figtree,system-ui,sans-serif;overflow-x:clip}
img{max-width:100%}a{color:inherit}
.in{max-width:1240px;margin:auto;padding-inline:24px}
h1,h2,h3{line-height:1.05;margin:0;font-weight:800;text-wrap:balance}h1{font-size:clamp(36px,5.2vw,64px)}h2{font-size:clamp(32px,4vw,48px)}h3{font-size:21px;line-height:1.2}
header{background:var(--no)}
header .in{display:flex;align-items:center;gap:4px clamp(12px,4vw,26px);padding-block:14px}
header a{text-decoration:none;font-weight:600;min-height:44px;display:flex;align-items:center}header a:hover{text-decoration:underline}
.lo{gap:10px;font-size:20px;font-weight:800;margin-right:auto}.lo svg{width:28px;height:28px;fill:none;stroke:var(--hot);stroke-width:4}
#po{display:block;width:100%;height:min(64vh,56.25vw);min-height:400px;object-fit:cover;object-position:47% 28%}
.az{background:var(--az);padding-block:44px 52px}.az .in{display:grid;grid-template-columns:1.25fr 1fr;gap:24px 56px;align-items:end}.az p{margin:0;font-size:19px;max-width:46ch}
.bs{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.b{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:10px 24px;border-radius:8px;background:var(--hot);color:#240a02;font-weight:700;text-decoration:none}.b[hidden]{display:none}.b.s{background:none;color:var(--ink);border:2px solid currentColor}
.ti{padding-block:72px 30px;display:grid;gap:12px}.ti p{margin:0;color:var(--dim);max-width:60ch}
#ejemplos{background:var(--cr);color:var(--tx);padding-bottom:76px}#ejemplos .ti p{color:#4a5380}
.g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px 20px}figure{margin:0}figure img{display:block;width:100%;height:auto;aspect-ratio:5/4;object-fit:cover;border-radius:6px}figcaption{padding-top:10px}figcaption b{display:block;font-size:19px}
#pasos{background:var(--hot);color:#240a02;padding-bottom:76px}ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px}ol li{border-top:3px solid;padding-top:16px}ol p{margin:8px 0 0}
#contacto{background:var(--az);padding-block:76px}#contacto .in{display:grid;grid-template-columns:1fr 1fr;gap:32px 56px}#contacto p{margin:14px 0 0;max-width:46ch}
dl{margin:0}dl div{display:flex;gap:16px;justify-content:space-between;border-bottom:1px solid #5167bd;padding:13px 0}dt{font-weight:700}dd{margin:0;text-align:right;color:var(--dim)}
footer{padding:26px 0 34px;color:var(--dim);font-size:15px}
#wa{margin:0}#wa a{width:100%}
main{display:grid;grid-template-columns:minmax(0,1fr) 400px}
'''+css[css.index('#v{'):]
css=R(css,'background:#060a07','background:#060b20')
css=css.replace('h1{font:300 32px/1.45 "Playwrite MX",cursive;margin:0}\n','').replace('color:#1b060d','color:#240a02')
css=css.replace('border:0;background:var(--hot)','border:0;background:var(--hot)')
css+='''@media(max-width:900px){.az .in,#contacto .in{grid-template-columns:minmax(0,1fr)}.g,ol{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.in{padding-inline:16px}header .n{display:none}#po{min-height:0;height:92vw;object-position:46% 40%}.az{padding-block:30px 36px}.ti{padding-top:52px}.g{grid-template-columns:minmax(0,1fr)}ol{grid-template-columns:minmax(0,1fr);gap:22px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''
E=[('cafe-nube','Café Nube','Cafetería. Neón sobre madera y acrílico, 121 × 92 cm'),('el-comal','El Comal','Taquería. Acrílico al contorno, 107 × 75 cm'),('coral','Coral','Salón de uñas. Acrílico al contorno, 114 × 65 cm'),('navaja','Navaja','Barbería. Acrílico rectangular, 132 × 68 cm'),('titan','Titán','Gimnasio. Acrílico rectangular, 131 × 71 cm'),('medianoche','Medianoche','Bar. Acrílico rectangular, 148 × 58 cm')]
gal=''.join(f'<figure><img src="{f}.jpg" width="1100" height="880" loading="lazy" alt="Letrero de neón {n}"><figcaption><b>{n}</b>{d}</figcaption></figure>\n' for f,n,d in E)
html=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>Punto de Diseño</title>
@@META@@
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>{css}</style></head><body>
<header><div class="in"><a class="lo" href="#inicio"><svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="13"/><circle cx="16" cy="16" r="5"/></svg>Punto de Diseño</a><a class="n" href="#disena">Diseña el tuyo</a><a class="n" href="#ejemplos">Ejemplos</a><a class="n" href="#pasos">Cómo funciona</a><a href="#contacto">Contacto</a></div></header>
<section id="inicio"><img id="po" src="portada.jpg" width="2000" height="1125" alt="Letrero de neón con el nombre Punto de Diseño sobre una mesa de taller con acrílicos, madera y rollos de tira LED">
<div class="az"><div class="in"><h1>Letreros de neón LED hechos a tu medida</h1><div><p>Escribe el nombre de tu negocio, elige letra, color e icono, y míralo encendido antes de pedirlo.</p><div class="bs"><a class="b" href="#disena">Diseña el tuyo</a><a class="b s" href="#ejemplos">Ver ejemplos</a></div></div></div></div></section>
<section id="disena"><div class="in ti"><h2>Diseña tu letrero</h2><p>Todo cambia al momento y se ve a escala en la pared.</p></div><main>{main}</main></section>
<section id="ejemplos"><div class="in"><div class="ti"><h2>Ideas para tu negocio</h2><p>Imágenes en 3D de muestra, con negocios inventados.</p></div><div class="g">
{gal}</div></div></section>
<section id="pasos"><div class="in"><div class="ti" style="color:inherit"><h2>Así se hace tu letrero</h2></div><ol>
<li><h3>Lo diseñas</h3><p>Usas el diseñador de esta página o nos mandas tu idea o tu logo.</p></li>
<li><h3>Lo cotizamos</h3><p>Revisamos que se pueda fabricar y te damos medida y precio finales.</p></li>
<li><h3>Lo apruebas</h3><p>Ves el diseño definitivo antes de que cortemos el material.</p></li>
<li><h3>Lo fabricamos</h3><p>Cortamos la base, armamos la tira y probamos que encienda bien.</p></li></ol></div></section>
<section id="contacto"><div class="in"><div><h2>¿Ya tienes una idea?</h2><p>Diséñala arriba, copia tu pedido y mándanoslo. Si todavía no sabes qué quieres, cuéntanos de tu negocio.</p><div class="bs"><a class="b" href="#disena">Diseñar mi letrero</a><a class="b s" id="ct" target="_blank" rel="noopener" hidden>Escribir por WhatsApp</a></div></div>
<dl><div id="nt"><dt>WhatsApp</dt><dd>Por agregar</dd></div><div><dt>Dirección</dt><dd>Por agregar</dd></div><div><dt>Horario</dt><dd>Por agregar</dd></div><div><dt>Redes</dt><dd>Por agregar</dd></div></dl></div></section>
<footer><div class="in">Punto de Diseño. Propuesta de página, con datos por confirmar.</div></footer>
<script>{{{js}}}</script>
@@HOT@@</body></html>'''
hot=re.search(r'<script type="module">const h=self.*?</script>',open('gen/pub/index.html').read(),re.S)[0]
m='<meta name="claude:search" content="Propuesta de sitio web para Punto de Diseño, un taller de letreros de neón LED. Portada con el nombre en neón, un diseñador donde el cliente escribe texto y elige letra, color, icono, base y pared, ejemplos en 3D, pasos y contacto por completar. Azul cobalto, crema y naranja. Sitio de negocio con configurador de letreros.">'
open('pd/sitio/index.html','w').write(html.replace('@@META@@',m).replace('@@HOT@@',hot))
