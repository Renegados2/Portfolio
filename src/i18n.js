// Translations. The HTML of each language page holds the same text for search engines:
// when you change a sentence here, change it in that page too.
(function () {
  var STRINGS = __STRINGS__;
  var SITE = 'https://joanvila.dev';
  var PATHS = { en: '/', ca: '/ca/', es: '/es/' };
  var root = document.documentElement;
  var button = document.getElementById('theme');
  var lang = root.lang;
  // Changing the address is only safe on the real site (or a local server)
  var canRoute = /^(www\.)?joanvila\.dev$|^localhost$|^127\./.test(location.hostname);

  // Make every relative URL absolute, so it still works after the address changes
  document.querySelectorAll('[src], link[href], a[href]:not([href^="#"])').forEach(function (el) {
    var name = el.hasAttribute('src') ? 'src' : 'href';
    if (el.getAttribute(name) !== el[name]) el.setAttribute(name, el[name]);
  });

  function set(selector, attribute, value) {
    var el = document.querySelector(selector);
    if (el) el.setAttribute(attribute, value);
  }
  function themeLabel() {
    var dark = root.dataset.theme === 'dark';
    button.querySelector('.label').textContent = STRINGS[lang][dark ? 'toLight' : 'toDark'];
  }
  function apply(next) {
    var t = STRINGS[next];
    lang = root.lang = next;
    document.querySelectorAll('[data-i18n]').forEach(function (el) { el.textContent = t[el.dataset.i18n]; });
    document.querySelectorAll('[data-i18n-label]').forEach(function (el) { el.setAttribute('aria-label', t[el.dataset.i18nLabel]); });
    document.querySelectorAll('.langs a').forEach(function (a) {
      if (a.lang === next) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    // The logo leads to the current language; a file:// folder link needs the file name
    var current = document.querySelector('.langs a[lang="' + next + '"]');
    set('.home', 'href', current.href + (location.protocol === 'file:' && /\/$/.test(current.href) ? 'index.html' : ''));
    // Project pages exist in each language
    document.querySelectorAll('a[data-case]').forEach(function (a) {
      a.href = current.href + a.dataset.case + (location.protocol === 'file:' ? 'index.html' : '');
    });
    document.title = t.title;
    set('meta[name="description"]', 'content', t.desc);
    set('meta[property="og:title"]', 'content', t.title);
    set('meta[property="og:description"]', 'content', t.desc);
    set('meta[property="og:url"]', 'content', SITE + PATHS[next]);
    set('meta[property="og:locale"]', 'content', t.loc);
    var others = Object.keys(STRINGS).filter(function (code) { return code !== next; });
    document.querySelectorAll('meta[property="og:locale:alternate"]').forEach(function (el, i) { el.setAttribute('content', STRINGS[others[i]].loc); });
    set('meta[property="og:image:alt"]', 'content', t.ogalt);
    set('link[rel="canonical"]', 'href', SITE + PATHS[next]);
    var data = document.querySelector('script[type="application/ld+json"]');
    var page = JSON.parse(data.textContent);
    page.url = SITE + PATHS[next];
    page.inLanguage = next;
    page.mainEntity.jobTitle = t.job;
    page.mainEntity.description = t.desc;
    data.textContent = JSON.stringify(page);
    themeLabel();
  }

  document.querySelectorAll('.langs a').forEach(function (a) {
    a.addEventListener('click', function (event) {
      if (event.ctrlKey || event.metaKey || event.shiftKey) return; // open in new tab
      event.preventDefault();
      var next = a.lang;
      if (document.startViewTransition) document.startViewTransition(function () { apply(next); });
      else apply(next);
      if (canRoute) history.pushState({ lang: a.lang }, '', PATHS[a.lang] + location.hash);
    });
  });
  window.addEventListener('popstate', function () {
    if (!canRoute) return; // the address never changed, so keep the chosen language
    var match = location.pathname.match(/^\/(ca|es)\//);
    apply(match ? match[1] : 'en');
  });
  document.addEventListener('themechange', themeLabel);
  apply(lang);
})();
