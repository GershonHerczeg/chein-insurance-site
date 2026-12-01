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

// Scroll reveal
(function () {
  var els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) { els.forEach(function (el) { el.classList.add('in'); }); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  els.forEach(function (el) { io.observe(el); });
})();

// Count-up numbers
(function () {
  var nums = document.querySelectorAll('[data-count]');
  if (!nums.length || !('IntersectionObserver' in window)) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      io.unobserve(en.target);
      var el = en.target, end = +el.getAttribute('data-count'), suf = el.getAttribute('data-suffix') || '';
      var start = null, dur = 1400;
      function tick(t) {
        if (!start) start = t;
        var p = Math.min((t - start) / dur, 1), eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(end * eased) + suf;
        if (p < 1) requestAnimationFrame(tick);
      }
      el.textContent = '0' + suf;
      requestAnimationFrame(tick);
    });
  }, { threshold: 0.5 });
  nums.forEach(function (n) { io.observe(n); });
})();

// Quote wizard
(function () {
  var form = document.querySelector('[data-wizard]');
  if (!form) return;
  var steps = form.querySelectorAll('.step');
  var bar = form.querySelector('.progress span');
  var count = form.querySelector('.step-count b');
  var back = form.querySelector('[data-back]');
  var next = form.querySelector('[data-next]');
  var submit = form.querySelector('[data-submit]');
  var current = 0;

  function selectedType() {
    var r = form.querySelector('input[name="type"]:checked');
    return r ? r.value : '';
  }
  function syncConditional() {
    var t = selectedType();
    form.querySelectorAll('.cond').forEach(function (c) { c.classList.toggle('show', c.getAttribute('data-for') === t); });
  }
  function show(i) {
    current = i;
    steps.forEach(function (s, k) { s.classList.toggle('active', k === i); });
    bar.style.width = ((i + 1) / steps.length * 100) + '%';
    count.textContent = i + 1;
    back.hidden = i === 0;
    next.hidden = i === steps.length - 1;
    submit.hidden = i !== steps.length - 1;
    syncConditional();
  }
  function stepValid(i) {
    var ok = true, first = null;
    steps[i].querySelectorAll('input, select, textarea').forEach(function (el) {
      var bad = !el.checkValidity();
      if (el.type !== 'radio') { el.classList.toggle('invalid', bad); }
      if (bad) { ok = false; if (!first) first = el; }
    });
    var picks = steps[i].querySelector('.picks');
    if (picks) picks.classList.toggle('invalid', !selectedType());
    if (first) first.focus();
    return ok;
  }

  next.addEventListener('click', function () { if (stepValid(current)) show(current + 1); });
  back.addEventListener('click', function () { show(current - 1); });
  form.querySelectorAll('input[name="type"]').forEach(function (r) {
    r.addEventListener('change', function () {
      form.querySelector('.picks').classList.remove('invalid');
      syncConditional();
      setTimeout(function () { if (current === 0) show(1); }, 250);
    });
  });
  form.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && e.target.tagName !== 'TEXTAREA' && current < steps.length - 1) {
      e.preventDefault(); next.click();
    }
  });
  form.addEventListener('submit', function () {
    if (!form.querySelector('.form-done').hidden) form.querySelector('.wizard-nav').hidden = true;
  });

  var m = location.search.match(/[?&]type=([^&]+)/);
  if (m) {
    var want = decodeURIComponent(m[1].replace(/\+/g, ' '));
    var radio = Array.prototype.find.call(form.querySelectorAll('input[name="type"]'), function (r) { return r.value === want; });
    if (radio) { radio.checked = true; show(1); return; }
  }
  show(0);
})();

// Tabs (home page quote tabs)
document.querySelectorAll('[data-tabs]').forEach(function (box) {
  var tabs = Array.prototype.slice.call(box.querySelectorAll('[role="tab"]'));
  function select(tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
    if (focus) tab.focus();
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { select(t); });
    t.addEventListener('keydown', function (e) {
      var k = e.key, n = null;
      if (k === 'ArrowRight' || k === 'ArrowDown') n = tabs[(i + 1) % tabs.length];
      if (k === 'ArrowLeft' || k === 'ArrowUp') n = tabs[(i - 1 + tabs.length) % tabs.length];
      if (k === 'Home') n = tabs[0];
      if (k === 'End') n = tabs[tabs.length - 1];
      if (n) { e.preventDefault(); select(n, true); }
    });
  });
});
