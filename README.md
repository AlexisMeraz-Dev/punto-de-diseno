# Punto de Diseño

Demostración de página web. Abre `index.html` desde un servidor web; no necesita instalación.

Los productos son ilustraciones y los ejemplos usan negocios inventados. La página pide a los buscadores que no la muestren mientras sea una propuesta.

Letra: Figtree (SIL Open Font License). Vista 3D: three.js (MIT).

## Publicar en Cloudflare

Conectado a este repositorio: rama `main`, comando `sh publicar.sh`. En Workers, `wrangler.jsonc` indica que se publica `dist` y `servidor.js` pone la dirección en la imagen de WhatsApp; en Pages se pone `dist` como carpeta de salida. Lo que llega a `main` se publica solo.
