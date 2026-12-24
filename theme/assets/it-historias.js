/* ITORO - Portada en historias (sections/it-historias.liquid).

   - Pasan solas cuando se ven en pantalla; se paran al salir de pantalla, al
     cambiar de pestana y mientras se mantiene el dedo encima.
   - Toque a la izquierda: anterior. A la derecha: siguiente. Tambien se
     desliza con el dedo y con las flechas del teclado.
   - Boton de pausa siempre visible. Con "reducir movimiento" activado en el
     movil, empiezan en pausa y sin zoom.
   - El video solo se descarga cuando le toca. Si el movil no deja
     reproducirlo (modo ahorro), se queda la portada y la historia pasa igual.
   - Las listas (opiniones, como comprar) solo ensenan lo que cabe entero
     encima del boton: en moviles pequenos sale una opinion menos. */
(function () {
  'use strict';
  if (window.__itrHs) return;
  window.__itrHs = true;

  var RM = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  var ICON_PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>';
  var ICON_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>';
  var each = function (list, fn) { Array.prototype.forEach.call(list, fn); };

  function fit(box) {
    var items = box.querySelectorAll('.itr-hs__fi');
    var h = box.clientHeight;
    var cut = false;
    each(items, function (it) { it.hidden = false; });
    if (!h) return;
    each(items, function (it, k) {
      if (k > 0 && (cut || it.offsetTop + it.offsetHeight > h)) { it.hidden = true; cut = true; }
    });
  }

  function Stories(root) {
    var sl = Array.prototype.slice.call(root.querySelectorAll('.itr-hs__sl'));
    if (!sl.length) return;
    var bars = Array.prototype.slice.call(root.querySelectorAll('.itr-hs__bars b'));
    var pz = root.querySelector('.itr-hs__pz');
    var DUR = (parseFloat(root.getAttribute('data-dur')) || 6) * 1000;
    var i = 0, el = 0, last = 0, raf = 0;
    var seen = false, hold = false, user = RM, downAt = 0, downX = 0, downY = 0;

    function vid(s) { return s.querySelector('video'); }
    function play(v) {
      v.muted = true;
      var p = v.play();
      if (p && p.catch) p.catch(function () {});
    }
    function bar(k, f) { if (bars[k]) bars[k].style.transform = 'scaleX(' + f + ')'; }
    function running() { return seen && !user && !document.hidden; }

    function show(n) {
      i = (n + sl.length) % sl.length;
      each(sl, function (s, k) {
        var on = k === i;
        s.classList.toggle('is-on', on);
        if (on) { s.removeAttribute('inert'); s.removeAttribute('aria-hidden'); }
        else { s.setAttribute('inert', ''); s.setAttribute('aria-hidden', 'true'); }
      });
      each(bars, function (b, k) { bar(k, k < i ? 1 : 0); });
      each(root.querySelectorAll('video'), function (x) { x.pause(); });
      el = 0;
      var v = vid(sl[i]);
      if (v) {
        v.preload = 'auto';
        try { v.currentTime = 0; } catch (e) {}
        if (running() && !hold) play(v);
      }
      /* La siguiente historia ya se va cargando. */
      each(sl[(i + 1) % sl.length].querySelectorAll('img[loading="lazy"]'), function (im) { im.loading = 'eager'; });
      each(sl[i].querySelectorAll('.itr-hs__fit'), fit);
      loop();
    }

    function tick(t) {
      raf = 0;
      var dt = last ? Math.min(t - last, 100) : 0;
      last = t;
      if (!running()) { last = 0; return; }
      /* Con el dedo encima no avanza nada (ni la barra). */
      if (hold) { raf = requestAnimationFrame(tick); return; }
      var v = vid(sl[i]);
      var p;
      if (v && !v.paused && v.duration && isFinite(v.duration)) {
        var max = (parseFloat(sl[i].getAttribute('data-max')) || 7) * 1000;
        p = v.currentTime * 1000 / Math.min(v.duration * 1000, max);
        if (v.ended) p = 1;
      } else {
        el += dt;
        p = el / (v ? 5000 : DUR);
      }
      if (p >= 1) { show(i + 1); return; }
      bar(i, p);
      raf = requestAnimationFrame(tick);
    }
    function loop() { if (!raf && running()) { last = 0; raf = requestAnimationFrame(tick); } }

    function setPause(p) {
      user = p;
      if (pz) {
        pz.innerHTML = p ? ICON_PLAY : ICON_PAUSE;
        pz.setAttribute('aria-label', p ? 'Reproducir historias' : 'Pausar historias');
      }
      var v = vid(sl[i]);
      if (v) { if (p) v.pause(); else if (seen) play(v); }
      loop();
    }
    if (pz) pz.addEventListener('click', function (e) { e.stopPropagation(); setPause(!user); });

    function resume() {
      var v = vid(sl[i]);
      if (v && running()) play(v);
      loop();
    }
    each(root.querySelectorAll('.itr-hs__tap'), function (t) {
      var dir = t.classList.contains('itr-hs__tap--l') ? -1 : 1;
      t.addEventListener('pointerdown', function (e) {
        downAt = performance.now(); downX = e.clientX; downY = e.clientY; hold = true;
        var v = vid(sl[i]); if (v) v.pause();
      });
      t.addEventListener('pointerup', function (e) {
        if (!hold) return;
        hold = false;
        var dx = e.clientX - downX, dy = e.clientY - downY;
        if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) show(i + (dx < 0 ? 1 : -1));
        else if (performance.now() - downAt < 300 && Math.abs(dx) < 12 && Math.abs(dy) < 12) show(i + dir);
        else resume();
      });
      t.addEventListener('pointercancel', function () { if (hold) { hold = false; resume(); } });
      t.addEventListener('pointerleave', function () { if (hold) { hold = false; resume(); } });
      /* Enter o Espacio con el teclado: el clic llega sin puntero. */
      t.addEventListener('click', function (e) { if (e.detail === 0) show(i + dir); });
    });
    root.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); show(i + 1); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); show(i - 1); }
    });
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) each(root.querySelectorAll('video'), function (x) { x.pause(); });
      else resume();
    });

    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          seen = e.isIntersecting;
          if (seen) resume();
          else each(root.querySelectorAll('video'), function (x) { x.pause(); });
        });
      }, { threshold: 0.35 }).observe(root);
    } else { seen = true; }

    if ('ResizeObserver' in window) {
      var ro = new ResizeObserver(function () { each(sl[i].querySelectorAll('.itr-hs__fit'), fit); });
      each(root.querySelectorAll('.itr-hs__fit'), function (b) { ro.observe(b); });
    }
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { each(sl[i].querySelectorAll('.itr-hs__fit'), fit); });

    /* Editor de temas: al elegir un bloque se ensena esa historia, quieta. */
    document.addEventListener('shopify:block:select', function (e) {
      var s = e.target && e.target.closest ? e.target.closest('.itr-hs__sl') : null;
      var k = sl.indexOf(s);
      if (k > -1) { setPause(true); show(k); }
    });

    if (RM && pz) { pz.innerHTML = ICON_PLAY; pz.setAttribute('aria-label', 'Reproducir historias'); }
    show(0);
  }

  function boot(scope) {
    each((scope || document).querySelectorAll('[data-itr-hs]'), function (root) {
      if (root.__itrHs) return;
      root.__itrHs = true;
      Stories(root);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { boot(); });
  else boot();
  document.addEventListener('shopify:section:load', function (e) { boot(e.target); });
})();
