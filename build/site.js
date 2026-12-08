(function () {
  var VIEWS = ['inicio', 'islas', 'trabajo', 'proyectos', 'estudio', 'quien', 'contacto'];
  // Links viejos del portfolio de una sola página
  var ALIASES = { casos: 'proyectos', ia: 'trabajo', experiencia: 'trabajo', stack: 'trabajo', main: 'islas', mundos: 'islas', 'quien-soy': 'quien' };
  var TABS = ['tallertrack', 'racha', 'planner', 'otros'];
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
  function track(view) {
    if (!window.va || view === 'inicio') return;
    var prefix = location.pathname.indexOf('/en') === 0 ? '/en' : '';
    window.va('pageview', { route: prefix + '/isla/[id]', path: prefix + '/isla/' + view });
  }

  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  window.addEventListener('hashchange', function () { var s = parse(); show(s); track(s.view); });
  var start = parse();
  show(start);
  if (location.hash) track(start.view);

})();
