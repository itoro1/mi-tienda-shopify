/* Pillatumovil: anadir al carrito sin salir de la pagina.

   Los formularios con data-ps-anadir (portada, colecciones, sugerencias
   del carrito) se envian por AJAX como lo hace la ficha de Dawn
   (assets/product-form.js) y abren el carrito lateral con lo que devuelve
   Shopify. Si no hay carrito lateral, fetch falla o Shopify responde con un
   error, el formulario se envia normal y lleva a la pagina del carrito.

   Ficha de un pack con «2 packs» o «3 packs» (sections/ps-ficha.liquid):
   - data-ps-items en el formulario («id:cantidad,id:cantidad»): lo que hay
     que añadir si mezcla USB-C y Lightning o elige el pack del otro
     conector, en una sola peticion. La cantidad del formulario multiplica el
     pack del otro conector; los mezclados van de uno en uno (sus descuentos
     valen una vez por pedido; la ficha deja la cantidad en 1).
   - [data-ps-atributo] marcado (el cable de regalo): se guarda como
     atributo del carrito con /cart/update.js justo despues de añadir.
   En esos dos casos, sin carrito lateral, añade igual y lleva al carrito.

   Cable de regalo en el carrito (snippets/ps-regalo.liquid, modo carrito):
   al cambiarlo se guarda el atributo, y si el carrito baja de 2 packs se
   borra. */
(function () {
  var ATRIBUTO = 'Cable de regalo';
  // La casilla del cargador solo se enseña si este script funciona.
  document.querySelectorAll('[data-ps-extra-caja]').forEach(function (c) { c.hidden = false; });
  var guardar = function (atributos, secciones) {
    var cuerpo = { attributes: atributos };
    if (secciones && secciones.length) { cuerpo.sections = secciones; cuerpo.sections_url = window.location.pathname; }
    return fetch(window.routes.cart_update_url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(cuerpo)
    }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
  };
  var aviso = function (donde, texto) {
    var p = document.createElement('p');
    p.className = 'ps-tar__error';
    p.setAttribute('role', 'alert');
    p.textContent = texto;
    donde.appendChild(p);
  };
  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!form.matches || !form.matches('form[data-ps-anadir]')) return;
    // Ya se esta añadiendo: un 2.º toque (p. ej. en «Añadir» de la barra fija,
    // que esta fuera del formulario y no se desactiva) no añade otra vez.
    if (form.hasAttribute('data-ps-ocupado')) { e.preventDefault(); return; }
    var cart = document.querySelector('cart-drawer');
    if (cart && typeof cart.renderContents !== 'function') cart = null;
    var lote = form.getAttribute('data-ps-items') || '';
    var atributos = null;
    form.querySelectorAll('[data-ps-atributo]:checked:not(:disabled)').forEach(function (x) {
      (atributos = atributos || {})[x.getAttribute('data-ps-atributo')] = x.value;
    });
    if (!window.fetch || !window.routes || (!cart && !lote && !atributos)) return;
    e.preventDefault();
    form.setAttribute('data-ps-ocupado', '');

    var btn = form.querySelector('[type="submit"]');
    if (btn) { btn.disabled = true; btn.setAttribute('aria-busy', 'true'); }
    var viejo = form.querySelector('.ps-tar__error');
    if (viejo) viejo.remove();

    var datos = new FormData(form);
    datos.delete('return_to');
    // Casilla «Añadir el cargador» (ficha de iPhone): manda los dos juntos.
    var extra = form.querySelector('[data-ps-extra]:checked');
    if (lote && datos.get('id')) {
      var pares = lote.split(',');
      var veces = pares.length > 1 ? 1 : parseInt(datos.get('quantity'), 10) || 1;
      pares.forEach(function (par, i) {
        par = par.split(':');
        datos.append('items[' + i + '][id]', par[0]);
        datos.append('items[' + i + '][quantity]', String((parseInt(par[1], 10) || 1) * veces));
      });
      datos.delete('id'); datos.delete('quantity');
    } else if (extra && datos.get('id')) {
      datos.append('items[0][id]', datos.get('id'));
      datos.append('items[0][quantity]', datos.get('quantity') || '1');
      datos.append('items[1][id]', extra.getAttribute('data-ps-extra'));
      datos.append('items[1][quantity]', '1');
      datos.delete('id'); datos.delete('quantity');
    }
    var secciones = cart ? cart.getSectionsToRender().map(function (s) { return s.id; }) : [];
    if (cart) {
      datos.append('sections', secciones);
      datos.append('sections_url', window.location.pathname);
    }

    fetch(window.routes.cart_add_url, {
      method: 'POST',
      headers: { 'X-Requested-With': 'XMLHttpRequest', Accept: 'application/javascript' },
      body: datos
    })
      .then(function (r) { return r.json(); })
      .then(function (res) {
        if (res.status) {
          aviso(form, res.description || res.message || 'No se ha podido añadir.');
          return null;
        }
        if (!atributos) return res;
        // Con el atributo guardado, se pinta el carrito que devuelve /cart/update.js.
        return guardar(atributos, secciones).then(function (res2) { return res2 && res2.sections ? res2 : res; }, function () { return res; });
      })
      .then(function (res) {
        if (!res) return;
        if (!cart) { window.location.href = window.routes.cart_url; return; }
        if (cart.classList.contains('is-empty')) cart.classList.remove('is-empty');
        cart.renderContents(res);
        // PUB_SUB_EVENTS es un const global de Dawn (constants.js), no cuelga de window.
        if (typeof publish === 'function' && typeof PUB_SUB_EVENTS !== 'undefined') publish(PUB_SUB_EVENTS.cartUpdate, { source: 'ps-carrito', cartData: res });
      })
      .catch(function () {
        // Con packs mezclados, el envio normal añadiria otra cosa: mejor avisar.
        if (lote) aviso(form, 'No se ha podido añadir. Inténtelo de nuevo.');
        else form.submit();
      })
      .finally(function () {
        form.removeAttribute('data-ps-ocupado');
        if (btn) { btn.disabled = false; btn.removeAttribute('aria-busy'); }
      });
  });

  // Cable de regalo elegido en el carrito. En captura y sin propagar: si
  // llegara al carrito de Dawn (cart.js), lo tomaria por un cambio de cantidad.
  document.addEventListener('change', function (e) {
    var r = e.target;
    if (!r.matches || !r.matches('[data-ps-regalo-cable]')) return;
    e.stopPropagation();
    if (!window.fetch || !window.routes) return;
    var caja = r.closest('fieldset') || r.parentNode, viejo = caja.querySelector('.ps-tar__error');
    if (viejo) viejo.remove();
    var a = {}; a[r.getAttribute('data-ps-regalo-cable')] = r.value;
    guardar(a).catch(function () { aviso(caja, 'No se ha podido guardar. Inténtelo de nuevo.'); });
  }, true);

  // Si el carrito baja de 2 packs, se borra el cable de regalo elegido.
  if (typeof subscribe === 'function' && typeof PUB_SUB_EVENTS !== 'undefined') {
    subscribe(PUB_SUB_EVENTS.cartUpdate, function (ev) {
      var c = ev && ev.cartData;
      if (!c || !c.items || !c.attributes || !c.attributes[ATRIBUTO] || !window.fetch || !window.routes) return;
      var packs = 0;
      c.items.forEach(function (it) {
        if (/PACK-/i.test(it.sku || '')) packs += it.quantity * (parseInt(it.variant_title, 10) || 1);
      });
      if (packs < 2) { var a = {}; a[ATRIBUTO] = ''; guardar(a).catch(function () {}); }
    });
  }
})();
