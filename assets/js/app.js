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

  var mk=document.getElementById('mkexam');
  if(mk){
    mk.addEventListener('click',function(){
      var o=document.getElementById('mkout');
      if(o){o.innerHTML='الامتحان اتجهز: 6 أسئلة على «الكهربية» — <a href="exam.html" style="color:inherit;text-decoration:underline">شوف الامتحان</a>';}
      mk.textContent='اتجهز ✓';
    });
  }
})();
