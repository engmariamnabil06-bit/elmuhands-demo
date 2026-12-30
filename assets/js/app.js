/* المهندس للفيزياء — interactions */
(function () {
  // reveal on scroll
  var AUTO = '.sec-head, .ccard, .plan, .kpi, .panel, .fact, .unit, .exam-card, .about-photo, .about > div, .steps .step, .wcard';
  [].slice.call(document.querySelectorAll(AUTO)).forEach(function(el){ if(!el.classList.contains('rv')) el.classList.add('rv'); });
  var rvs = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && rvs.length) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rvs.forEach(function (el) {
      var sibs = [].slice.call(el.parentNode.children).filter(function (c) { return c.classList.contains('rv'); });
      el.style.transitionDelay = (Math.min(sibs.indexOf(el), 6) * 70) + 'ms';
      io.observe(el);
    });
  } else { rvs.forEach(function (el) { el.classList.add('in'); }); }
  // safety: never leave content hidden if the observer does not fire
  setTimeout(function () { rvs.forEach(function (el) { el.classList.add('in'); }); }, 1200);

  // ---------- lesson page ----------
  var ltitle = document.getElementById('ltitle');
  if (ltitle && window.LESSONS) {
    var id = new URLSearchParams(location.search).get('id');
    var L = window.LESSONS.filter(function (x) { return x.yt === id; })[0] || window.LESSONS[0];
    document.title = L.title + ' · المهندس للفيزياء';
    ltitle.textContent = L.title;
    var note = document.getElementById('lnote');
    if (note) note.textContent = (L.note || '') + ' · ' + L.dur;
    var crumbs = document.getElementById('crumbs');
    if (crumbs) {
      var courseHref = L.course === 'g3' ? 'course-g3.html' : (L.course === 'g2' ? 'course-g2.html' : 'workshops.html');
      crumbs.innerHTML = '<a href="index.html">الرئيسية</a><span>/</span><a href="' + courseHref + '">' + L.course_title + '</a><span>/</span><span>' + L.unit + '</span>';
    }
    var player = document.getElementById('player');
    if (player) player.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + L.yt + '?rel=0" title="' + L.title + '" allow="accelerometer;autoplay;clipboard-write;encrypted-media;gyroscope;picture-in-picture" allowfullscreen loading="lazy"></iframe>';

    // side list: same unit
    var side = document.getElementById('side');
    if (side) {
      var same = window.LESSONS.filter(function (x) { return x.unit === L.unit; });
      if (same.length < 2) same = window.LESSONS.filter(function (x) { return x.course === L.course; }).slice(0, 8);
      side.innerHTML = same.map(function (x) {
        return '<a class="side-row' + (x.yt === L.yt ? ' now' : '') + '" href="lesson.html?id=' + x.yt + '"><span>' + x.title + '</span></a>';
      }).join('');
    }

    // practice question
    var BANK = [
      { k: ['مقذوف', 'حركة', 'عزم', 'اتزان', 'قدرة', 'تحرك', 'دفع', 'دائر', 'توافق', 'بندول'],
        q: 'جسم بيتحرك بسرعة ثابتة 4 م/ث لمدة 3 ثواني. المسافة اللي قطعها؟',
        o: ['12 متر', '7 متر', '1.33 متر', '0.75 متر'], c: 0,
        e: 'المسافة = السرعة × الزمن = 4 × 3 = 12 متر. السرعة ثابتة يعني مفيش عجلة.' },
      { k: ['تيار', 'أوم', 'مقاوم', 'كيرشوف', 'دائرة', 'جهد', 'فاراداي', 'سريان', 'لزوجة'],
        q: 'مقاومتان 3 أوم و6 أوم متوصلين على التوازي. المقاومة المكافئة؟',
        o: ['2 أوم', '9 أوم', '4.5 أوم', '18 أوم'], c: 0,
        e: 'في التوازي: 1/R = 1/3 + 1/6 = 1/2 ⟹ R = 2 أوم. المقاومة المكافئة دايمًا أصغر من أصغر مقاومة.' },
      { k: [], q: 'الوحدة الدولية لكمية التحرك هي؟', o: ['كجم·م/ث', 'نيوتن·ثانية', 'جول', 'كجم/ث²'], c: 0,
        e: 'كمية التحرك p = m·v، فوحدتها كجم × م/ث. (نيوتن·ثانية هي نفس البُعد لكن الوحدة الأساسية كجم·م/ث).' }
    ];
    var txt = (L.title + ' ' + L.unit).toLowerCase();
    var pick = BANK.filter(function (b) { return b.k.some(function (k) { return txt.indexOf(k) >= 0; }); })[0] || BANK[2];
    var pq = document.getElementById('pq'), pquiz = document.getElementById('pquiz'), pexp = document.getElementById('pexp');
    if (pq) pq.textContent = pick.q;
    if (pquiz) {
      pquiz.innerHTML = pick.o.map(function (t, i) { return '<label class="opt" data-i="' + i + '"><input type="radio" name="pq"> ' + t + '</label>'; }).join('');
      pquiz.addEventListener('click', function (ev) {
        var lab = ev.target.closest('.opt'); if (!lab) return;
        var i = +lab.getAttribute('data-i');
        pquiz.querySelectorAll('.opt').forEach(function (o, j) { o.classList.remove('ok', 'no'); if (j === pick.c) o.classList.add('ok'); });
        if (i !== pick.c) lab.classList.add('no');
        pexp.innerHTML = '<strong>الإجابة:</strong> ' + pick.o[pick.c] + ' — ' + pick.e;
        pexp.classList.add('show');
      });
    }
  }

  // ---------- exam page ----------
  var gradeBtn = document.getElementById('grade');
  if (gradeBtn) {
    var qs = Array.prototype.slice.call(document.querySelectorAll('.q[data-correct]'));
    gradeBtn.addEventListener('click', function () {
      var score = 0;
      qs.forEach(function (q) {
        var correct = +q.getAttribute('data-correct');
        var chosen = q.querySelector('input:checked');
        var opts = q.querySelectorAll('.opt');
        opts.forEach(function (o, j) { o.classList.remove('ok', 'no'); if (j === correct) o.classList.add('ok'); });
        if (chosen) {
          var ci = +chosen.closest('.opt').getAttribute('data-i');
          if (ci === correct) score++; else chosen.closest('.opt').classList.add('no');
        }
        q.querySelector('.exp').classList.add('show');
      });
      document.getElementById('score').textContent = score;
      gradeBtn.textContent = 'صحّح تاني';
    });
    var clock = document.getElementById('clock');
    var left = 600;
    setInterval(function () {
      if (left <= 0) return;
      left--;
      var m = Math.floor(left / 60), s = left % 60;
      clock.textContent = (m < 10 ? '0' : '') + m + ':' + (s < 10 ? '0' : '') + s;
    }, 1000);
  }


  // ---------- hero: live projectile (x, y, v, g, readouts) ----------
  (function () {
    var ball = document.getElementById('pjBall');
    if (!ball) return;
    var U = 20, TH = 60 * Math.PI / 180, G = 9.8;
    var VX = U * Math.cos(TH), VY = U * Math.sin(TH);
    var TF = 2 * VY / G;                       // 3.53 s
    var X0 = 60, Y0 = 300, SC = 12, VS = 3.0;  // 12 px per metre, 3 px per m/s
    function px(x) { return X0 + x * SC; }
    function py(y) { return Y0 - y * SC; }
    var trail = document.getElementById('pjTrail');
    var vln = document.getElementById('pjV'), gln = document.getElementById('pjG');
    var vlab = document.getElementById('pjVlab'), glab = document.getElementById('pjGlab');
    var rT = document.getElementById('pjT'), rX = document.getElementById('pjX'),
        rY = document.getElementById('pjY'), rV = document.getElementById('pjVr'), rA = document.getElementById('pjA');
    function set(t) {
      var x = VX * t, y = VY * t - 0.5 * G * t * t, vy = VY - G * t;
      var sp = Math.sqrt(VX * VX + vy * vy);
      ball.setAttribute('cx', px(x).toFixed(1));
      ball.setAttribute('cy', py(y).toFixed(1));
      var pts = [], n = 54;
      for (var i = 0; i <= n; i++) {
        var tt = t * i / n;
        pts.push(px(VX * tt).toFixed(1) + ',' + py(VY * tt - 0.5 * G * tt * tt).toFixed(1));
      }
      trail.setAttribute('points', pts.join(' '));
      var x1 = px(x), y1 = py(y), x2 = x1 + VX * VS, y2 = y1 - vy * VS;
      vln.setAttribute('x1', x1.toFixed(1)); vln.setAttribute('y1', y1.toFixed(1));
      vln.setAttribute('x2', x2.toFixed(1)); vln.setAttribute('y2', y2.toFixed(1));
      vlab.setAttribute('x', (x2 + 4).toFixed(1)); vlab.setAttribute('y', (y2 - 2).toFixed(1));
      var gx = x1, gy = y1 + G * VS;
      gln.setAttribute('x1', x1.toFixed(1)); gln.setAttribute('y1', y1.toFixed(1));
      gln.setAttribute('x2', gx.toFixed(1)); gln.setAttribute('y2', gy.toFixed(1));
      glab.setAttribute('x', (gx + 6).toFixed(1)); glab.setAttribute('y', (gy + 4).toFixed(1));
      rT.textContent = t.toFixed(2); rX.textContent = x.toFixed(1);
      rY.textContent = y.toFixed(1); rV.textContent = sp.toFixed(1);
      rA.textContent = (Math.atan2(vy, VX) * 180 / Math.PI).toFixed(0);
    }
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce) { set(TF * 0.5); return; }
    var t0 = null, DUR = 4200, HOLD = 1400;
    function loop(ts) {
      if (t0 === null) t0 = ts;
      var el = ts - t0, t;
      if (el < DUR) { t = TF * el / DUR; }
      else if (el < DUR + HOLD) { t = TF; }
      else { t0 = ts; t = 0; }
      set(t);
      requestAnimationFrame(loop);
    }
    requestAnimationFrame(loop);
  })();

  // ---------- bench: circuit with a switch that really opens ----------
  (function () {
    var btn = document.getElementById('switchBtn');
    if (!btn) return;
    var closed = true, V = 12, R = 4;
    var lever = document.getElementById('swLever'), flow = document.getElementById('circFlow'),
        needle = document.getElementById('meterNeedle'), read = document.getElementById('circRead');
    function paint() {
      var I = closed ? V / R : 0;
      lever.setAttribute('x2', closed ? 210 : 206);
      lever.setAttribute('y2', closed ? 58 : 30);
      flow.style.opacity = closed ? 1 : 0;
      needle.setAttribute('transform', 'rotate(' + (-50 + Math.min(I, 6) / 6 * 100) + ' 442 132)');
      read.innerHTML = closed
        ? 'I = V / R = 12 V &divide; 4 &Omega; = 3.0 A'
        : 'I = 0.0 A &mdash; الدائرة مفتوحة، مفيش تيار';
      btn.textContent = closed ? 'افتح المفتاح' : 'اقفل المفتاح';
    }
    btn.addEventListener('click', function () { closed = !closed; paint(); });
    paint();
  })();

  var mk=document.getElementById('mkexam');
  if(mk){
    mk.addEventListener('click',function(){
      var o=document.getElementById('mkout');
      if(o){o.innerHTML='الامتحان اتجهز: 6 أسئلة على «الكهربية» — <a href="exam.html" style="color:inherit;text-decoration:underline">شوف الامتحان</a>';}
      mk.textContent='اتجهز ✓';
    });
  }
})();
