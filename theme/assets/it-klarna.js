/* Comision por metodo de pago en el carrito (Klarna y PayPal).

   Klarna y PayPal le cobran a la tienda bastante mas que la tarjeta. Shopify
   no deja sumar un recargo segun el metodo de pago, asi que se hace asi:
   - En el carrito (cajon y pagina /cart) hay un selector "¿Como vas a pagar?":
       Tarjeta / Apple Pay / Bizum / transferencia -> sin comision
       Klarna a plazos -> producto oculto "Comision de Klarna (4 %)"
       PayPal          -> producto oculto "Comision de PayPal (4 %)"
     Cada producto vale 1 EUR y se anade tantas veces como euros sea el % del
     pedido (redondeando hacia arriba).
   - Los porcentajes cubren solo lo que cobran, calculado sobre el total con
     la propia comision dentro:
       Klarna: 4,99 % + 0,35 EUR             -> coste real ~5,3 %
       PayPal: 2,9 % + 0,35 EUR + 2 % Shopify -> coste real ~5,2 %
     Se cobra un 4 % (decision de Fernando, dic. 2026): por debajo del coste
     real, que es lo que permite la ley, y algo mejor que la tarjeta
     (2,1 % + 0,30 EUR), cuya comision no se puede repercutir.
     La ley no deja cobrar mas que el coste real.
   - Bizum o transferencia -> codigo BIZUM15: -15 EUR por iPhone de 700 EUR
     o mas (el codigo solo vale para esas variantes).
   - Si el cliente cambia el carrito, la comision se recalcula sola, y se
     vuelve a comprobar justo antes de ir a pagar.
   - Que Klarna o PayPal solo se puedan elegir con su comision en el carrito
     lo hace la app HidePay en la pantalla de pago (no se puede desde el tema).
   La ley obliga a avisar del recargo antes de pagar: este aviso lo cumple. */
(function () {
  if (window.__itKlarna) return; window.__itKlarna = true;

  var METODOS = [
    { key: 'klarna', vid: 60486072992069, handle: 'gastos-gestion-klarna', rate: 0.04, pct: '4 %',
      nombre: 'Klarna a plazos', badge: 'Klarna', bg: '#ffb3c7', fg: '#17120f' },
    { key: 'paypal', vid: 60654734639429, handle: 'gastos-gestion-paypal', rate: 0.04, pct: '4 %',
      nombre: 'PayPal', badge: 'PayPal', bg: '#ffc439', fg: '#003087' }
  ];

  /* Bizum o transferencia: -15 EUR por iPhone de 700 EUR o mas con el codigo
     BIZUM15 (el mismo descuento que antes se pedia por WhatsApp). Shopify no
     puede descontar segun el metodo de pago: el codigo se aplica al elegirlo
     aqui, y HidePay esconde tarjeta, PayPal y Klarna si el codigo esta puesto. */
  var BZ = { code: 'BIZUM15', off: 1500, min: 70000 };

  var css = '' +
    '.it-pm{margin:0 0 12px;padding:12px 14px 10px;border:1px solid rgba(128,128,128,.28);border-radius:12px;font-size:13px;line-height:1.35;text-align:left}' +
    '.it-pm__h{font-weight:700;font-size:12px;letter-spacing:.04em;margin:0 0 8px}' +
    '.it-pm label{display:flex;gap:10px;align-items:center;cursor:pointer;margin:0;padding:6px 0;border-top:1px solid rgba(128,128,128,.14)}' +
    '.it-pm label:first-of-type{border-top:0}' +
    '.it-pm input{flex:none;width:17px;height:17px;margin:0;accent-color:#c9a227;cursor:pointer}' +
    '.it-pm__n{flex:1;font-weight:600}' +
    '.it-pm__b{display:inline-block;font-weight:800;font-size:10.5px;border-radius:6px;padding:2px 6px;margin-right:6px;vertical-align:1px}' +
    '.it-pm__x{font-size:12px;opacity:.75;white-space:nowrap}' +
    '.it-pm__x.ok{color:#16a34a;opacity:1;font-weight:600}' +
    'html[data-theme="dark"] .it-pm__x.ok{color:#4ade80}' +
    '.it-pm__d{margin:6px 0 0;font-size:12px;opacity:.8}' +
    '.it-pm.is-busy{opacity:.55;pointer-events:none}' +
    '.it-kl-line .cart-item__quantity,.it-kl-line quantity-popover,.it-kl-line .cart-item__quantity-wrapper,.it-kl-line cart-remove-button,.it-kl-line .cart-item__media a{pointer-events:none}' +
    '.it-kl-line .cart-item__quantity-wrapper,.it-kl-line quantity-popover,.it-kl-line cart-remove-button,.it-kl-line .cart-item__details .product-option{display:none!important}' +
    /* En el cajon el selector ocupa sitio y la lista de productos se quedaba en
       nada. Se desplaza el cajon entero y la lista se ve completa. La linea de
       la comision no se pinta en el cajon: ya la explica el selector. */
    '#CartDrawer .drawer__inner{overflow-y:auto!important;-webkit-overflow-scrolling:touch}' +
    '#CartDrawer cart-drawer-items{flex:0 0 auto!important;overflow:visible!important;max-height:none!important}' +
    '#CartDrawer .it-kl-line{display:none!important}' +
    'html[data-theme="dark"] .cart-item__name,html[data-theme="dark"] .cart-item .price,html[data-theme="dark"] .cart-item__totals,html[data-theme="dark"] .tax-note a{color:#f3f1eb!important}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var cart = null, busy = false;

  function euros(c) { return (c / 100).toLocaleString('es-ES', { minimumFractionDigits: 0, maximumFractionDigits: 2 }) + ' €'; }
  function linea(c, m) { for (var i = 0; i < c.items.length; i++) if (c.items[i].variant_id === m.vid) return c.items[i]; return null; }
  function activo(c) { for (var i = 0; i < METODOS.length; i++) if (linea(c, METODOS[i])) return METODOS[i]; return null; }
  function bzUnits(c) { var n = 0; c.items.forEach(function (i) { if (i.product_type === 'Smartphone' && i.price >= BZ.min) n += i.quantity; }); return n; }
  function codes(c) { return (c.discount_codes || []).map(function (d) { return d.code; }).filter(Boolean); }
  function bzOn(c) { return codes(c).some(function (x) { return x.toUpperCase() === BZ.code; }); }
  function elegido(c) { var a = activo(c); return a ? a.key : (bzOn(c) && bzUnits(c) ? 'bizum' : ''); }
  function base(c) {
    var t = c.total_price;
    METODOS.forEach(function (m) { var l = linea(c, m); if (l) t -= l.final_line_price; });
    if (bzOn(c)) t += bzUnits(c) * BZ.off;
    return t;
  }
  function feeFor(c, m) { var b = base(c); return b > 0 ? Math.ceil(b * m.rate / 100) : 0; }   /* en euros */

  function getCart() {
    return fetch('/cart.js', { credentials: 'same-origin', headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (c) { cart = c; return c; });
  }

  /* Deja en el carrito solo la comision del metodo elegido (o ninguna). */
  function elegir(key) {
    if (!cart) return Promise.resolve();
    busy = true; paint();
    var onPage = !!document.getElementById('main-cart-items');
    var body = { updates: {} };
    METODOS.forEach(function (m) { body.updates[m.vid] = m.key === key ? feeFor(cart, m) : 0; });
    var quiere = key === 'bizum';
    if (quiere !== bzOn(cart)) {
      var otros = codes(cart).filter(function (x) { return x.toUpperCase() !== BZ.code; });
      if (quiere) otros.push(BZ.code);
      body.discount = otros.join(',');
    }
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

  /* Si el carrito cambio y la comision ya no cuadra (o hay dos), la corrige. */
  function sync() {
    if (busy) return Promise.resolve();
    return getCart().then(function (c) {
      var a = activo(c);
      if (!a) { paint(); return; }
      if (bzOn(c)) return elegir(a.key);
      var mal = METODOS.some(function (m) {
        var l = linea(c, m);
        return m === a ? (!l || l.quantity !== feeFor(c, m)) : !!l;
      });
      if (mal) return elegir(a.key);
      paint();
    });
  }

  function box(where) {
    var el = where.parentNode.querySelector(':scope > .it-pm');
    if (!el) {
      el = document.createElement('div');
      el.className = 'it-pm';
      var name = 'itpm' + Math.random().toString(36).slice(2, 7);
      el.innerHTML = '<p class="it-pm__h">¿Cómo vas a pagar?</p>' +
        '<label><input type="radio" name="' + name + '" value=""><span class="it-pm__n" data-n="card"></span><span class="it-pm__x ok">Sin comisión</span></label>' +
        '<label data-row="bizum"><input type="radio" name="' + name + '" value="bizum"><span class="it-pm__n"><span class="it-pm__b" style="background:#05c3dd;color:#fff">Bizum</span>Bizum o transferencia</span><span class="it-pm__x ok" data-k="bizum"></span></label>' +
        METODOS.map(function (m) {
          return '<label><input type="radio" name="' + name + '" value="' + m.key + '"><span class="it-pm__n"><span class="it-pm__b" style="background:' + m.bg + ';color:' + m.fg + '">' + m.badge + '</span>' + m.nombre + '</span><span class="it-pm__x" data-k="' + m.key + '"></span></label>';
        }).join('') +
        '<p class="it-pm__d"></p>';
      where.parentNode.insertBefore(el, where);
      el.addEventListener('change', function (e) {
        if (e.target && e.target.type === 'radio') elegir(e.target.value);
      });
    }
    return el;
  }

  function paint() {
    var c = cart;
    document.querySelectorAll('.cart__ctas').forEach(function (ctas) {
      if (!c) return;
      var el = box(ctas);
      var a = activo(c), b = base(c), sel = elegido(c), u = bzUnits(c);
      el.style.display = b > 0 ? '' : 'none';
      el.classList.toggle('is-busy', busy);
      el.querySelectorAll('input[type=radio]').forEach(function (r) { r.checked = r.value === sel; });
      el.querySelector('[data-n="card"]').textContent = u ? 'Tarjeta o Apple Pay' : 'Tarjeta, Apple Pay, Bizum o transferencia';
      el.querySelector('[data-row="bizum"]').style.display = u ? '' : 'none';
      el.querySelector('[data-k="bizum"]').textContent = '−15 € por iPhone (−' + euros(u * BZ.off) + ')';
      METODOS.forEach(function (m) {
        var x = el.querySelector('.it-pm__x[data-k="' + m.key + '"]');
        if (x) x.textContent = '+' + m.pct + ' (' + euros(feeFor(c, m) * 100) + ')';
      });
      var d = el.querySelector('.it-pm__d');
      if (sel === 'bizum') {
        /* El metodo manual "Bizum" de Shopify no ensena el numero en la
           pantalla de pago (y no se puede editar desde el tema ni la API):
           por eso el numero va aqui, a la vista antes de pagar. */
        d.textContent = 'Descuento aplicado: −' + euros(u * BZ.off) + '. Al pagar elige «Bizum» y haz el Bizum al 688 809 683 por el total, con tu nombre en el concepto. Si prefieres transferencia, elige «Depósito bancario» y te llegan los datos. Enviamos el pedido en cuanto recibimos el pago. El descuento es solo para Bizum o transferencia.';
      } else if (a) {
        var l = linea(c, a);
        d.textContent = a.badge + ' nos cobra comisión: se han añadido ' + euros(l ? l.final_line_price : feeFor(c, a) * 100) + ' de gastos de gestión. Elige ' + a.badge + ' en la pantalla de pago.';
      } else {
        d.textContent = u ? 'Con Bizum o transferencia te descontamos 15 € por iPhone. Klarna y PayPal nos cobran comisión, por eso llevan gastos de gestión.' : 'Klarna y PayPal nos cobran comisión, por eso llevan gastos de gestión. Con el resto de métodos no pagas nada de más.';
      }
    });
    /* El globo del carrito cuenta unidades: sin esto, 1 iPhone + 61 EUR de
       comision saldria como "62". Se cuentan solo los productos de verdad. */
    if (c) {
      var extra = 0;
      METODOS.forEach(function (m) { var l = linea(c, m); if (l) extra += l.quantity; });
      if (extra) document.querySelectorAll('.cart-count-bubble span[aria-hidden="true"]').forEach(function (s) {
        s.textContent = String(c.item_count - extra);
      });
    }
    /* Las lineas de comision no se pueden tocar a mano: se cambian con el selector. */
    METODOS.forEach(function (m) {
      document.querySelectorAll('a[href*="/products/' + m.handle + '"]').forEach(function (a) {
        var row = a.closest('.cart-item, tr');
        if (row) row.classList.add('it-kl-line');
      });
    });
  }

  /* Justo antes de pagar, se asegura de que la comision cuadra. */
  document.addEventListener('click', function (e) {
    var btn = e.target.closest && e.target.closest('[name="checkout"]');
    if (!btn || !cart || !activo(cart)) return;
    e.preventDefault(); e.stopPropagation();
    sync().then(function () { location.href = '/checkout'; }, function () { location.href = '/checkout'; });
  }, true);

  var t = null;
  function later() { clearTimeout(t); t = setTimeout(sync, 250); }

  function boot() {
    sync();
    try { if (typeof subscribe === 'function' && typeof PUB_SUB_EVENTS !== 'undefined') subscribe(PUB_SUB_EVENTS.cartUpdate, later); } catch (e) {}
    /* El cajon se repinta entero al cambiar el carrito: vuelve a poner el selector. */
    var mo = new MutationObserver(function () {
      var need = false;
      document.querySelectorAll('.cart__ctas').forEach(function (c) { if (!c.parentNode.querySelector(':scope > .it-pm')) need = true; });
      if (need && !busy) later();
    });
    mo.observe(document.body, { childList: true, subtree: true });
    document.addEventListener('visibilitychange', function () { if (!document.hidden) later(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
