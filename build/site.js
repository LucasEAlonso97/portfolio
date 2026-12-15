(function () {
  var VIEWS = ['inicio', 'islas', 'trabajo', 'proyectos', 'estudio', 'quien', 'contacto'];
  // Links viejos del portfolio de una sola página
  var ALIASES = { casos: 'proyectos', ia: 'trabajo', experiencia: 'trabajo', stack: 'trabajo', main: 'islas', mundos: 'islas', 'quien-soy': 'quien' };
  // Las pestañas de proyectos salen del HTML, así sumar un proyecto no requiere tocar este archivo
  var TABS = Array.prototype.map.call(document.querySelectorAll('.tabs [role="tab"]'), function (t) { return t.id.replace('tab-', ''); });
  var body = document.body;
  var first = true;

  function parse() {
    var raw = decodeURIComponent((location.hash || '').replace(/^#\/?/, ''));
    var parts = raw.split('/');
    var view = ALIASES[parts[0]] || parts[0];
    if (VIEWS.indexOf(view) === -1) view = 'inicio';
    return { view: view, tab: parts[1] };
  }

  function show(state) {
    var view = state.view;
    VIEWS.forEach(function (v) {
      var el = document.getElementById('v-' + v);
      if (el) el.classList.toggle('on', v === view);
    });
    body.setAttribute('data-view', view);
    document.querySelectorAll('[data-nav]').forEach(function (a) {
      var on = a.getAttribute('data-nav') === view;
      a.classList.toggle('on', on);
      if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    if (window.VIEW_TITLES && VIEW_TITLES[view]) document.title = VIEW_TITLES[view];
    // El selector de idioma mantiene el mundo actual
    document.querySelectorAll('.lang-link').forEach(function (a) {
      a.setAttribute('href', a.getAttribute('href').split('#')[0] + (view === 'inicio' ? '' : '#' + view));
    });
    if (view === 'proyectos' && state.tab) selectTab(state.tab, false);
    window.scrollTo(0, 0);
    if (!first) {
      var h = document.querySelector('#v-' + view + ' [tabindex="-1"]');
      if (h) h.focus({ preventScroll: true });
    }
    first = false;
  }

  function selectTab(id, focus) {
    if (TABS.indexOf(id) === -1) return;
    TABS.forEach(function (t) {
      var tab = document.getElementById('tab-' + t);
      var panel = document.getElementById('panel-' + t);
      if (!tab || !panel) return;
      var on = t === id;
      tab.setAttribute('aria-selected', on ? 'true' : 'false');
      tab.tabIndex = on ? 0 : -1;
      panel.hidden = !on;
      if (on && focus) tab.focus();
    });
  }

  document.querySelectorAll('.tabs [role="tab"]').forEach(function (tab, i, all) {
    tab.addEventListener('click', function () { selectTab(tab.id.replace('tab-', ''), false); });
    tab.addEventListener('keydown', function (ev) {
      var dir = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0;
      if (!dir) return;
      ev.preventDefault();
      var next = all[(i + dir + all.length) % all.length];
      selectTab(next.id.replace('tab-', ''), true);
    });
  });

  // Links que abren un proyecto puntual (por ejemplo, desde Estudio)
  document.querySelectorAll('[data-tab]').forEach(function (a) {
    a.addEventListener('click', function () { selectTab(a.getAttribute('data-tab'), false); });
  });

  // Transición de la portada: las islas se abren
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.view-intro [data-go]').forEach(function (a) {
    a.addEventListener('click', function (ev) {
      if (reduce) return;
      ev.preventDefault();
      var intro = document.getElementById('v-inicio');
      if (a.classList.contains('blob')) a.classList.add('go');
      intro.classList.add('leaving');
      setTimeout(function () {
        location.hash = a.getAttribute('href');
        intro.classList.remove('leaving');
        document.querySelectorAll('.blob.go').forEach(function (b) { b.classList.remove('go'); });
      }, 480);
    });
  });

  // Estadísticas: cada isla cuenta como una página (/isla/trabajo, /en/isla/trabajo)
  // Links personalizados: ?ref=empresa. La visita aparece como /ref/empresa
  // y cada isla como /ref/empresa/isla/<id>. Se recuerda mientras dure la visita.
  var prefix = location.pathname.indexOf('/en') === 0 ? '/en' : '';
  var ref = null;
  try {
    var q = new URLSearchParams(location.search).get('ref');
    if (q) {
      ref = q.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9_-]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || null;
      if (ref) sessionStorage.setItem('ref', ref);
    } else {
      ref = sessionStorage.getItem('ref');
    }
  } catch (err) { /* sin sessionStorage: seguimos sin ref */ }
  if (ref && window.va && new URLSearchParams(location.search).get('ref')) {
    window.va('pageview', { route: prefix + '/ref/[empresa]', path: prefix + '/ref/' + ref });
  }

  function track(view) {
    if (!window.va || view === 'inicio') return;
    var base = ref ? prefix + '/ref/' + ref : prefix;
    var page = view === 'islas' ? '/mapa' : view === 'contacto' ? '/contacto' : '/isla/' + view;
    var route = view === 'islas' || view === 'contacto' ? page : '/isla/[id]';
    window.va('pageview', { route: (ref ? prefix + '/ref/[empresa]' : prefix) + route, path: base + page });
  }

  // Burbuja tipo logo de DVD: rebota en los bordes y en cada rebote cambia de isla
  (function () {
    var dvd = document.querySelector('.dvd');
    var area = document.getElementById('v-inicio');
    if (!dvd || !area) return;
    var islands = JSON.parse(dvd.getAttribute('data-islands'));
    var i = 0, x = 0, y = 0, vx = 0, vy = 0, last = 0, paused = false, placed = false;
    var label = dvd.querySelector('.blob-t'), ic = dvd.querySelector('.blob-ic');

    function apply(n) {
      var d = islands[n];
      dvd.style.setProperty('--w', d.c); dvd.style.setProperty('--w-soft', d.soft); dvd.style.setProperty('--w-ink', d.ink);
      dvd.setAttribute('href', '#' + d.id); dvd.setAttribute('data-go', d.id);
      label.textContent = d.title; ic.innerHTML = d.icon;
    }
    var lastCorner = 0, colors = islands.map(function (d) { return d.c; });
    function party() {
      var s = dvd.offsetWidth, cx = x + s / 2, cy = y + s / 2, W = area.clientWidth, H = area.clientHeight;
      // hacia el centro, para que el festejo no quede afuera de la pantalla
      var ux = cx < W / 2 ? 1 : -1, uy = cy < H / 2 ? 1 : -1;
      var toast = document.createElement('div');
      toast.className = 'corner-toast'; toast.setAttribute('aria-hidden', 'true');
      toast.textContent = dvd.getAttribute('data-corner');
      toast.style.left = Math.min(Math.max(cx + ux * (s * 0.55 + 70), 120), W - 120) + 'px';
      toast.style.top = (cy + uy * (s * 0.55 + 24)) + 'px';
      area.appendChild(toast);
      setTimeout(function () { toast.remove(); }, 2500);
      if (reduce) return;
      dvd.classList.remove('spin'); void dvd.offsetWidth; dvd.classList.add('spin');
      setTimeout(function () { dvd.classList.remove('spin'); }, 1850);
      for (var k = 0; k < 28; k++) {
        var c = document.createElement('i');
        var ang = Math.atan2(uy, ux) + (Math.random() - 0.5) * 1.9, dist = 90 + Math.random() * 170;
        c.className = 'confetti';
        c.style.left = cx + 'px'; c.style.top = cy + 'px';
        c.style.background = colors[k % colors.length];
        c.style.setProperty('--dx', Math.cos(ang) * dist + 'px');
        c.style.setProperty('--dy', Math.sin(ang) * dist + 'px');
        c.style.setProperty('--r', (Math.random() * 720 - 360) + 'deg');
        c.style.animationDelay = Math.random() * 0.12 + 's';
        area.appendChild(c);
        setTimeout(function (el) { el.remove(); }.bind(null, c), 1700);
      }
    }
    function next(corner) {
      i = (i + 1) % islands.length; apply(i);
      var cls = corner ? 'corner' : 'bump';
      dvd.classList.remove('bump', 'corner'); void dvd.offsetWidth; dvd.classList.add(cls);
      if (corner) { lastCorner = performance.now(); party(); }
    }
    // Cada tanto apunta a una esquina, para que se vea el festejo (más o menos una vez por minuto)
    function aim() {
      if (performance.now() - lastCorner < 50000 || Math.random() > 0.5) return;
      var s = dvd.offsetWidth, W = area.clientWidth, H = area.clientHeight;
      var tx = (vx > 0 ? W - s - x : x) / Math.abs(vx), dy = vy > 0 ? H - s - y : y;
      var need = dy / tx, base = Math.abs(vx) * 0.8;
      if (need > base * 0.6 && need < base * 1.5) vy = (vy > 0 ? 1 : -1) * need;
    }
    function place() {
      var s = dvd.offsetWidth, W = area.clientWidth, H = area.clientHeight;
      if (!W || !H) return false;
      // Con 'reducir movimiento' se mueve igual, pero más lento y sin saltos
      var speed = reduce ? (W < 600 ? 32 : 48) : (W < 600 ? 70 : 120);
      x = Math.random() * Math.max(1, W - s); y = Math.random() * Math.max(1, H - s);
      vx = speed * (Math.random() < .5 ? -1 : 1); vy = speed * 0.8 * (Math.random() < .5 ? -1 : 1);
      return true;
    }
    function frame(t) {
      var dt = last ? Math.min((t - last) / 1000, 0.05) : 0; last = t;
      if (area.classList.contains('on') && !area.classList.contains('leaving')) {
        if (!placed) placed = place();
        if (placed && !paused) {
          var s = dvd.offsetWidth, W = area.clientWidth, H = area.clientHeight, hx = false, hy = false;
          x += vx * dt; y += vy * dt;
          if (x <= 0) { x = 0; vx = Math.abs(vx); hx = true; }
          if (x + s >= W) { x = W - s; vx = -Math.abs(vx); hx = true; }
          if (y <= 0) { y = 0; vy = Math.abs(vy); hy = true; }
          if (y + s >= H) { y = H - s; vy = -Math.abs(vy); hy = true; }
          // casi en la esquina también cuenta (12 px de tolerancia)
          var tol = 12, corner = (hx && (y <= tol || y + s >= H - tol)) || (hy && (x <= tol || x + s >= W - tol));
          if (corner) { x = x < W / 2 ? 0 : W - s; y = y < H / 2 ? 0 : H - s; vx = x === 0 ? Math.abs(vx) : -Math.abs(vx); vy = y === 0 ? Math.abs(vy) : -Math.abs(vy); }
          if (hx || hy) { next(corner); if (!corner) aim(); }
        }
        dvd.style.left = x + 'px'; dvd.style.top = y + 'px';
      }
      requestAnimationFrame(frame);
    }
    dvd.addEventListener('mouseenter', function () { paused = true; });
    dvd.addEventListener('mouseleave', function () { paused = false; });
    // En el celu la barra del navegador aparece y desaparece al scrollear y dispara 'resize':
    // en vez de reubicar la burbuja al azar, la mantenemos donde está y solo la acomodamos al nuevo tamaño
    window.addEventListener('resize', function () {
      if (!placed) return;
      var s = dvd.offsetWidth, W = area.clientWidth, H = area.clientHeight;
      x = Math.min(Math.max(0, x), Math.max(0, W - s));
      y = Math.min(Math.max(0, y), Math.max(0, H - s));
    });
    apply(0);
    requestAnimationFrame(frame);
  })();

  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  window.addEventListener('hashchange', function () { var s = parse(); show(s); track(s.view); });
  var start = parse();
  show(start);
  if (location.hash) track(start.view);

})();
