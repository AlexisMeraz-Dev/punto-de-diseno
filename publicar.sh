#!/bin/sh
# Arma "dist", la carpeta que publica Cloudflare (Workers o Pages), con la dirección correcta para la vista previa de WhatsApp.
# La dirección sale de SITIO_URL (dominio propio) o de CF_PAGES_URL, que solo pone Pages.
# Si no hay ninguna, publica con la dirección que ya trae index.html.
set -eu
cd "$(dirname "$0")"
URL="${SITIO_URL:-}"
if [ -z "$URL" ]; then
  URL="${CF_PAGES_URL:-}"
  # En main se quita el código de cada publicación: queda https://proyecto.pages.dev
  if [ "${CF_PAGES_BRANCH:-}" = "main" ]; then
    URL=$(printf '%s' "$URL" | sed -E 's#^https://[0-9a-f]{8}\.([^./]+\.pages\.dev)#https://\1#')
  fi
fi
URL="${URL%/}"
ACTUAL="https://alexismeraz-dev.github.io/punto-de-diseno"
if [ -z "$URL" ]; then
  URL="$ACTUAL"
  echo "Aviso: sin SITIO_URL, la imagen de WhatsApp se queda en $URL"
fi
case "$URL" in
  https://*) ;;
  *) echo "SITIO_URL debe empezar con https://" >&2; exit 1 ;;
esac
rm -rf dist; mkdir dist
cp *.jpg *.ttf *.js letras.json _headers dist/
sed "s#$ACTUAL#$URL#g" index.html > dist/index.html
grep -q "content=\"$URL/compartir.jpg\"" dist/index.html || { echo "No se pudo poner la dirección en og:image" >&2; exit 1; }
echo "Listo: dist/ para $URL"
