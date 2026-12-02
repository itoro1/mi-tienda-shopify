/* Klarna con comision en el carrito.

   Klarna le cobra a la tienda cerca de un 5 % por cada venta. Shopify no deja
   sumar un recargo segun el metodo de pago, asi que se hace asi:
   - En el carrito (cajon y pagina /cart) hay una casilla "Voy a pagar a plazos
     con Klarna". Al marcarla se anade el producto oculto "Comision de Klarna"
     (1 EUR la unidad) tantas veces como euros sea el 5,3 % del pedido.
   - Si el cliente cambia el carrito, la comision se recalcula sola, y se
     vuelve a comprobar justo antes de ir a pagar.
   - Que Klarna solo se pueda elegir con la comision en el carrito lo hace la
     app HidePay en la pantalla de pago (eso no se puede hacer desde el tema).
   La ley obliga a avisar del recargo antes de pagar: este aviso lo cumple. */
(function () {
  if (window.__itKlarna) return; window.__itKlarna = true;

  var VID = 60486072992069;          /* variante "Comision de Klarna", 1 EUR */
  var HANDLE = 'gastos-gestion-klarna';
  var RATE = 0.053;

  var css = '' +
    '.it-klc{margin:0 0 12px;padding:12px 14px;border:1px solid rgba(128,128,128,.28);border-radius:12px;font-size:13px;line-height:1.4;text-align:left}' +
    '.it-klc label{display:flex;gap:10px;align-items:flex-start;cursor:pointer;margin:0}' +
    '.it-klc input{flex:none;width:18px;height:18px;margin:1px 0 0;accent-color:#17120f;cursor:pointer}' +
    '.it-klc__b{display:inline-block;font-weight:800;font-size:11px;color:#17120f;background:#ffb3c7;border-radius:6px;padding:2px 6px;margin-right:4px;vertical-align:1px}' +
    '.it-klc__t{font-weight:700}' +
    '.it-klc__d{display:block;margin-top:3px;opacity:.75}' +
    '.it-klc.is-on{border-color:#ffb3c7;background:rgba(255,179,199,.12)}' +
    '.it-klc.is-busy{opacity:.55;pointer-events:none}' +
    '.it-kl-line .cart-item__quantity,.it-kl-line quantity-popover,.it-kl-line .cart-item__quantity-wrapper,.it-kl-line cart-remove-button,.it-kl-line .cart-item__media a{pointer-events:none}' +
    '.it-kl-line .cart-item__quantity-wrapper,.it-kl-line quantity-popover,.it-kl-line cart-remove-button,.it-kl-line .cart-item__details .product-option{display:none!important}' +
    /* En el cajon la casilla ocupa sitio y la lista de productos se quedaba en
       nada (el iPhone no se veia). Ahora se desplaza el cajon entero y la lista
       se ve completa. La linea de la comision no se pinta en el cajon: ya la
       explica la casilla y va sumada en el total. */
    '#CartDrawer .drawer__inner{overflow-y:auto!important;-webkit-overflow-scrolling:touch}' +
    '#CartDrawer cart-drawer-items{flex:0 0 auto!important;overflow:visible!important;max-height:none!important}' +
    '#CartDrawer .it-kl-line{display:none!important}' +
    /* Modo oscuro: el nombre y el precio del producto salian negro sobre negro. */
    'html[data-theme="dark"] .cart-item__name,html[data-theme="dark"] .cart-item .price,html[data-theme="dark"] .cart-item__totals,html[data-theme="dark"] .tax-note a{color:#f3f1eb!important}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var cart = null, busy = false;

  function euros(c) { return (c / 100).toLocaleString('es-ES', { minimumFractionDigits: 0, maximumFractionDigits: 2 }) + ' €'; }
  function feeLine(c) { for (var i = 0; i < c.items.length; i++) if (c.items[i].variant_id === VID) return c.items[i]; return null; }
  function base(c) { var f = feeLine(c); return c.total_price - (f ? f.final_line_price : 0); }
  function feeFor(c) { var b = base(c); return b > 0 ? Math.ceil(b * RATE / 100) : 0; }   /* en euros */

  function getCart() {
    return fetch('/cart.js', { credentials: 'same-origin', headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (c) { cart = c; return c; });
  }

  /* Cambia la cantidad de la comision y repinta el carrito. */
  function setFee(q) {
    busy = true; paint();
    var onPage = !!document.getElementById('main-cart-items');
    var body = { updates: {} }; body.updates[VID] = q;
    if (!onPage) body.sections = ['cart-drawer', 'cart-icon-bubble'];
    return fetch('/cart/update.js', {
      method: 'POST', credentials: 'same-origin',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(body)
    }).then(function (r) { return r.json(); }).then(function (c) {
      if (onPage) { location.reload(); return c; }
      cart = c; busy = false;
      try {
        var s = c.sections || {};
        var dp = s['cart-drawer'] && new DOMParser().parseFromString(s['cart-drawer'], 'text/html');
        var di = document.querySelector('#CartDrawer .drawer__inner');
        var ni = dp && dp.querySelector('.drawer__inner');
        if (di && ni) di.innerHTML = ni.innerHTML;
        var bp = s['cart-icon-bubble'] && new DOMParser().parseFromString(s['cart-icon-bubble'], 'text/html');
        var bb = document.getElementById('cart-icon-bubble');
        var nb = bp && bp.querySelector('.shopify-section');
        if (bb && nb) bb.innerHTML = nb.innerHTML;
      } catch (e) { location.reload(); }
      paint();
      return c;
    }).catch(function () { busy = false; paint(); });
  }

  /* Si el carrito cambio y la comision ya no cuadra, la corrige. */
  function sync() {
    if (busy) return Promise.resolve();
    return getCart().then(function (c) {
      var f = feeLine(c);
      if (!f) { paint(); return; }
      var want = feeFor(c);
      if (f.quantity !== want) return setFee(want);
      paint();
    });
  }

  function box(where) {
    var el = where.parentNode.querySelector(':scope > .it-klc');
    if (!el) {
      el = document.createElement('div');
      el.className = 'it-klc';
      el.innerHTML = '<label><input type="checkbox"><span><span class="it-klc__b">Klarna</span>' +
        '<span class="it-klc__t">Voy a pagar a plazos con Klarna</span>' +
        '<span class="it-klc__d"></span></span></label>';
      where.parentNode.insertBefore(el, where);
      el.querySelector('input').addEventListener('change', function (e) {
        if (!cart) return;
        setFee(e.target.checked ? feeFor(cart) : 0);
      });
    }
    return el;
  }

  function paint() {
    var c = cart;
    document.querySelectorAll('.cart__ctas').forEach(function (ctas) {
      if (!c) return;
      var el = box(ctas);
      var f = feeLine(c), b = base(c), fee = feeFor(c);
      el.style.display = b > 0 ? '' : 'none';
      el.classList.toggle('is-on', !!f);
      el.classList.toggle('is-busy', busy);
      el.querySelector('input').checked = !!f;
      el.querySelector('.it-klc__d').textContent = f
        ? 'Klarna nos cobra comisión: se han añadido ' + euros(f.final_line_price) + ' de gastos de gestión (5,3 %). Elige Klarna en la pantalla de pago.'
        : 'Klarna nos cobra comisión, por eso tiene unos gastos de gestión del 5,3 % (' + euros(fee * 100) + '). Con tarjeta, Apple Pay, Bizum o transferencia no pagas nada de más.';
    });
    /* El globo del carrito cuenta unidades: sin esto, 1 iPhone + 61 EUR de
       comision saldria como "62". Se cuentan solo los productos de verdad. */
    var fl = c && feeLine(c);
    if (fl) document.querySelectorAll('.cart-count-bubble span[aria-hidden="true"]').forEach(function (s) {
      s.textContent = String(c.item_count - fl.quantity);
    });
    /* La linea de la comision no se puede tocar a mano: se quita con la casilla. */
    document.querySelectorAll('a[href*="/products/' + HANDLE + '"]').forEach(function (a) {
      var row = a.closest('.cart-item, tr');
      if (row) row.classList.add('it-kl-line');
    });
  }

  /* Justo antes de pagar, se asegura de que la comision cuadra. */
  document.addEventListener('click', function (e) {
    var btn = e.target.closest && e.target.closest('[name="checkout"]');
    if (!btn || !cart || !feeLine(cart)) return;
    e.preventDefault(); e.stopPropagation();
    sync().then(function () { location.href = '/checkout'; }, function () { location.href = '/checkout'; });
  }, true);

  var t = null;
  function later() { clearTimeout(t); t = setTimeout(sync, 250); }

  function boot() {
    sync();
    try { if (typeof subscribe === 'function' && typeof PUB_SUB_EVENTS !== 'undefined') subscribe(PUB_SUB_EVENTS.cartUpdate, later); } catch (e) {}
    /* El cajon se repinta entero al cambiar el carrito: vuelve a poner la casilla. */
    var mo = new MutationObserver(function () {
      var need = false;
      document.querySelectorAll('.cart__ctas').forEach(function (c) { if (!c.parentNode.querySelector(':scope > .it-klc')) need = true; });
      if (need && !busy) later();
    });
    mo.observe(document.body, { childList: true, subtree: true });
    document.addEventListener('visibilitychange', function () { if (!document.hidden) later(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
