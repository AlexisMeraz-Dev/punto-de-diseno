"""Vuelve a armar index.html. Uso: pip install segno; python fuentes/construir.py
arma.py crea la base, arma2.py agrega las funciones y arma3.py pone marca y productos. Se editan esos, no index.html."""
import os,pathlib,re,shutil,subprocess,sys,tempfile
F=pathlib.Path(__file__).resolve().parent
URL='https://alexismeraz-dev.github.io/punto-de-diseno/'
with tempfile.TemporaryDirectory() as t:
    t=pathlib.Path(t)
    for d in('gen/sitio','gen/pub','pd/sitio'):(t/d).mkdir(parents=True)
    shutil.copy(F/'base-disenador.html',t/'gen/sitio/index.html')
    # arma.py busca aquí un script que solo sirve dentro de Claude; en el sitio no va
    (t/'gen/pub/index.html').write_text('<script type="module">const h=self</script>')
    for f in('arma.py','arma2.py','arma3.py','logo.json'):shutil.copy(F/f,t/'pd'/f)
    subprocess.run([sys.executable,'pd/arma3.py'],cwd=t,check=True)
    s=(t/'pd/sitio/index.html').read_text()
s,a=re.subn(r'<meta name="claude:search"[^>]*>\n?','<meta name="robots" content="noindex">\n',s)
s,b=re.subn(r'<script type="module">const h=self.*?</script>\n?','',s,flags=re.S)
assert a==b==1
s=s.replace('content="portada.jpg"',f'content="{URL}compartir.jpg"><meta property="og:url" content="{URL}"><meta name="twitter:card" content="summary_large_image"',1)
(F.parent/'index.html').write_text(s);print('index.html listo')
