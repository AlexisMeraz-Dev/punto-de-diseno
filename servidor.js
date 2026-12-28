// Solo Workers: pone en la vista previa de WhatsApp la dirección desde la que se abre la página.
const GITHUB = 'https://alexismeraz-dev.github.io/punto-de-diseno';
export default {
  async fetch(pedido, env) {
    const r = await env.ASSETS.fetch(pedido);
    if (r.status !== 200 || !/^text\/html/.test(r.headers.get('content-type') || '')) return r;
    const { origin } = new URL(pedido.url);
    const pone = { element(e) { e.setAttribute('content', e.getAttribute('content').replace(GITHUB, origin)); } };
    return new HTMLRewriter().on('meta[property="og:image"]', pone).on('meta[property="og:url"]', pone).transform(r);
  }
};
