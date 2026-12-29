(function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return [].slice.call(document.querySelectorAll(s)); };
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WHATSAPP = '8801713003141';

  /* Menu */
  var nav = $('#nav'), menu = $('#menu');
  function setMenu(open) {
    nav.classList.toggle('is-open', open);
    menu.setAttribute('aria-expanded', open);
    menu.textContent = open ? 'Close' : 'Menu';
  }
  menu.addEventListener('click', function () { setMenu(!nav.classList.contains('is-open')); });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('click', function (e) { if (nav.classList.contains('is-open') && !e.target.closest('header')) setMenu(false); });
  addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { setMenu(false); menu.focus(); } });

  /* PPDT: look for 30 seconds, write for four minutes */
  (function () {
    var box = $('#ppdt'), left = $('#left'), dial = $('#dial'), story = $('#story'), say = $('#say'), timer;
    function count(total, then) {
      clearInterval(timer);
      var end = Date.now() + total * 1000;
      function tick() {
        var s = Math.max(0, Math.ceil((end - Date.now()) / 1000));
        left.textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
        dial.style.strokeDashoffset = 100 - s / total * 100;
        if (!s) { clearInterval(timer); then(); }
      }
      tick(); timer = setInterval(tick, 250);
    }
    function go(state) {
      clearInterval(timer);
      box.dataset.state = state;
      if (state === 'look') { say.textContent = 'You have 30 seconds to look at the picture.'; count(30, function () { go('write'); }); }
      if (state === 'write') { story.value = ''; say.textContent = 'The picture is gone. You have four minutes to write.'; count(240, function () { go('done'); }); story.focus({ preventScroll: true }); }
      if (state === 'done') {
        var text = story.value.trim(), n = text ? text.split(/\s+/).length : 0;
        $('#mine').textContent = text;
        $('#result').textContent = n ? 'You wrote ' + n + (n === 1 ? ' word' : ' words') + '. Check it against the photo: did you get the number of people right, and did your story have a beginning, an action and an end?' : 'You did not write anything this time. Start again and get one sentence down for each question.';
        say.textContent = 'Finished.';
      }
      var b = box.getBoundingClientRect();
      if (state !== 'idle' && (b.top < 0 || b.bottom > innerHeight)) box.scrollIntoView({ block: 'start' });
    }
    box.addEventListener('click', function (e) { var b = e.target.closest('[data-go]'); if (b) go(b.dataset.go); });
  })();

  /* The day: the clock and the light follow the scroll */
  (function () {
    var day = $('#day'), parts = $$('#day article'), clocks = $$('.js-clock'), ampms = $$('.js-ampm'), queued = false;
    var sky = [[420, [214, 221, 226]], [540, [236, 240, 238]], [900, [246, 243, 228]], [1080, [244, 222, 178]], [1200, [203, 206, 214]]];
    function draw() {
      queued = false;
      var r = day.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      var y = innerHeight * .55, t = 420;
      parts.forEach(function (p) {
        var b = p.getBoundingClientRect(), k = Math.max(0, Math.min(1, (y - b.top) / b.height));
        if (k > 0) t = +p.dataset.from + k * (p.dataset.to - p.dataset.from);
      });
      var m = Math.round(t / 5) * 5, h = Math.floor(m / 60);
      var time = ((h + 11) % 12 + 1) + ':' + String(m % 60).padStart(2, '0');
      clocks.forEach(function (c) { c.textContent = time; });
      ampms.forEach(function (c) { c.textContent = h < 12 ? 'AM' : 'PM'; });
      for (var i = 1; i < sky.length - 1 && t > sky[i][0]; i++);
      var a = sky[i - 1], c = sky[i], q = (t - a[0]) / (c[0] - a[0]);
      day.style.setProperty('--sky', 'rgb(' + a[1].map(function (v, j) { return Math.round(v + (c[1][j] - v) * q); }) + ')');
    }
    function ask() { if (!queued) { queued = true; requestAnimationFrame(draw); } }
    addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); draw();
  })();

  /* Selected: names turn the pages of a flipbook */
  (function () {
    var picks = $$('.pick'), shots = $$('#flip img'), now = 0, flipping;
    function show(i) { shots[now].classList.remove('is-on'); shots[i].classList.add('is-on'); now = i; }
    function choose(i) {
      clearInterval(flipping);
      show(i);
      picks.forEach(function (p, j) { p.setAttribute('aria-pressed', i === j); });
      $('#who').textContent = picks[i].textContent + '.';
      $('#who').style.borderColor = picks[i].style.getPropertyValue('--force');
      $('#at').textContent = i + 1;
      $('#line').textContent = picks[i].dataset.line;
      $('#college').textContent = picks[i].dataset.college + '.';
    }
    var mouse = matchMedia('(hover:hover) and (min-width:40rem)');
    picks.forEach(function (p, i) {
      p.addEventListener('click', function () { choose(i); });
      p.addEventListener('mouseenter', function () { if (mouse.matches) choose(i); });
      p.addEventListener('focus', function () { if (p.matches(':focus-visible')) choose(i); });
    });
    // On a phone: buttons, or swipe the photo
    function turn(by) { choose((now + by + picks.length) % picks.length); }
    $$('[data-turn]').forEach(function (b) { b.addEventListener('click', function () { turn(+b.dataset.turn); }); });
    var from = null, flip = $('#flip');
    flip.addEventListener('touchstart', function (e) { from = e.touches.length === 1 ? e.touches[0] : null; }, { passive: true });
    flip.addEventListener('touchend', function (e) {
      if (!from) return;
      var dx = e.changedTouches[0].clientX - from.clientX, dy = e.changedTouches[0].clientY - from.clientY;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.5) turn(dx < 0 ? 1 : -1);
      from = null;
    }, { passive: true });
    // Fetch the photos early so the pages turn without gaps
    new IntersectionObserver(function (es, o) {
      if (!es[0].isIntersecting) return;
      o.disconnect(); shots.forEach(function (s) { s.loading = 'eager'; });
    }, { rootMargin: '1200px 0px' }).observe($('#flip'));
    // One run through the book the first time it is seen
    if (!calm) new IntersectionObserver(function (es, o) {
      if (!es[0].isIntersecting) return;
      o.disconnect();
      Promise.all(shots.map(function (s) { return s.decode().catch(function () {}); })).then(function () {
        if (now) return;
        var i = 0; clearInterval(flipping);
        flipping = setInterval(function () { i++; show(i % shots.length); if (i === shots.length) clearInterval(flipping); }, 150);
      });
    }, { threshold: .5 }).observe($('#flip'));
  })();

  /* Timetable */
  (function () {
    var form = $('#form'), week = $('#week'), days = ['Sat', 'Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri'];
    var start = { '8:30 to 11:00 AM': 1.5, '11:00 AM to 1:30 PM': 4, '1:30 to 4:00 PM': 6.5, '4:00 to 6:30 PM': 9 };
    var full = { Sat: 'Saturday', Sun: 'Sunday', Mon: 'Monday', Tue: 'Tuesday', Wed: 'Wednesday', Thu: 'Thursday', Fri: 'Friday' };
    var cols = days.map(function () {
      var c = document.createElement('div');
      c.className = 'relative border-l border-white/15';
      c.innerHTML = '<span class="slot bg-moss" style="--a:0;--n:1.5"></span>';
      week.appendChild(c); return c;
    });
    function val(n) { return form.elements[n].value; }
    function list(a) { return a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }
    function chosen() { return val('exam') === 'ISSB' ? val('days').split(', ') : ['Fri', 'Sat', 'Sun']; }
    function draw(e) {
      if (e && e.target.name === 'name') return;
      var issb = val('exam') === 'ISSB', on = chosen(), n = 0;
      $('#issb-only').hidden = !issb; $('#prelim-only').hidden = issb; $('#key-special').hidden = !issb;
      cols.forEach(function (c, i) {
        c.querySelectorAll('.is-new').forEach(function (x) { x.remove(); });
        var s = document.createElement('span');
        if (on.indexOf(days[i]) > -1) {
          s.className = 'slot is-new bg-trophy text-ink';
          s.style.cssText = issb ? '--a:' + start[val('time')] + ';--n:2.5;--i:' + n++ : '--a:1.5;--n:10;--i:' + n++;
          s.innerHTML = '<span class="max-sm:hidden">' + (issb ? 'ISSB' : 'Preliminary') + '</span>';
        } else if (issb && days[i] === 'Fri') {
          s.className = 'slot is-new border-2 border-dashed border-plaster/70';
          s.style.cssText = '--a:1.5;--n:10;--i:3';
          s.innerHTML = '<span class="max-sm:hidden">Special class</span>';
        } else return;
        c.appendChild(s);
      });
      var names = list(on.map(function (d) { return full[d]; }));
      $('#summary').textContent = issb ? 'ISSB class for the ' + val('force') + ' on ' + names + ', ' + val('time') + '.' : 'Preliminary written and viva class for the ' + val('force') + ' on ' + names + '.';
    }
    form.addEventListener('change', draw);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = val('name').trim();
      var msg = 'Assalamu alaikum. I would like to join Siraj Academy.\n' + (name ? 'Name: ' + name + '\n' : '') + $('#summary').textContent + '\nPlease tell me the current fee and start date.';
      open('https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(msg), '_blank', 'noopener');
    });
    draw();
  })();
})();
