// Runs in <head> so the page never flashes the wrong theme
(function () {
  var root = document.documentElement;
  var system = window.matchMedia('(prefers-color-scheme: dark)');
  function saved() { try { return localStorage.getItem('theme'); } catch (e) { return null; } }
  root.dataset.theme = saved() || (system.matches ? 'dark' : 'light');
  document.addEventListener('DOMContentLoaded', function () {
    var button = document.getElementById('theme');
    if (!button) return;
    button.hidden = false;
    // Pages without i18n.js carry their own button labels
    function label() {
      if (!button.dataset.toDark) return;
      button.querySelector('.label').textContent = button.dataset[root.dataset.theme === 'dark' ? 'toLight' : 'toDark'];
    }
    label();
    document.addEventListener('themechange', label);
    // Opened from disk, a folder link needs the file name
    if (location.protocol === 'file:' && button.dataset.toDark) {
      document.querySelectorAll('a[href]').forEach(function (a) {
        a.setAttribute('href', a.getAttribute('href').replace(/^(\.[^:#]*\/)(#.*)?$/, '$1index.html$2'));
      });
    }
    button.addEventListener('click', function () {
      var next = root.dataset.theme === 'dark' ? 'light' : 'dark';
      function change() {
        root.dataset.theme = next;
        document.dispatchEvent(new Event('themechange'));
      }
      try { localStorage.setItem('theme', next); } catch (e) {}
      if (document.startViewTransition) document.startViewTransition(change); else change();
    });
  });
})();
