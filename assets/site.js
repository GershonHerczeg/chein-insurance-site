// Mobile menu
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  if (!btn || !nav) return;
  btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  });
})();

// Forms: validate, then show confirmation (preview build is not connected to email yet)
document.querySelectorAll('[data-form]').forEach(function (form) {
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var firstBad = null;
    form.querySelectorAll('input, select, textarea').forEach(function (el) {
      if (el.closest('.hp')) return;
      var bad = !el.checkValidity();
      el.classList.toggle('invalid', bad);
      el.setAttribute('aria-invalid', bad ? 'true' : 'false');
      if (bad && !firstBad) firstBad = el;
    });
    if (firstBad) { firstBad.focus(); return; }
    if (form.querySelector('.hp input').value) return; // spam trap
    var done = form.querySelector('.form-done');
    done.hidden = false;
    form.querySelector('button[type=submit]').disabled = true;
    done.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  });
  form.addEventListener('input', function (e) {
    if (e.target.classList.contains('invalid') && e.target.checkValidity()) {
      e.target.classList.remove('invalid');
      e.target.setAttribute('aria-invalid', 'false');
    }
  });
});

// Glossary search
(function () {
  var input = document.getElementById('glossary-search');
  if (!input) return;
  var terms = document.querySelectorAll('.term');
  var groups = document.querySelectorAll('.letter-group');
  var empty = document.getElementById('glossary-empty');
  input.addEventListener('input', function () {
    var q = input.value.trim().toLowerCase();
    var shown = 0;
    terms.forEach(function (t) {
      var hit = !q || t.getAttribute('data-term').indexOf(q) !== -1;
      t.hidden = !hit;
      if (hit) shown++;
    });
    groups.forEach(function (g) { g.hidden = !g.querySelector('.term:not([hidden])'); });
    empty.hidden = shown !== 0;
  });
})();

// Logo option: ?logo=teal shows the recolored logo, ?logo=original goes back. Remembered per browser.
(function () {
  var choice = null;
  var m = location.search.match(/[?&]logo=(teal|original)/);
  try {
    if (m) localStorage.setItem('chein-logo', m[1]);
    choice = m ? m[1] : localStorage.getItem('chein-logo');
  } catch (e) { choice = m ? m[1] : null; }
  if (choice !== 'teal') return;
  document.querySelectorAll('img[src$="assets/img/logo.png"]').forEach(function (img) {
    img.src = 'assets/img/logo-teal.png';
  });
  var fav = document.querySelector('link[rel="icon"]');
  if (fav) fav.href = 'assets/img/favicon-teal.png';
})();
