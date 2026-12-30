# -*- coding: utf-8 -*-
"""Builds the ELMuhands physics platform demo (static, GitHub Pages)."""
import json, os, html, pathlib

OUT = pathlib.Path('/tmp/site')

TEACHER = {
    'name': 'محمد مصطفى',
    'brand': 'المهندس',
    'brand_sub': 'للفيزياء',
    'tagline': 'فيزياء الثانية والثالثة الثانوي — عام وأزهر',
    'channel': 'https://www.youtube.com/@el_muhands',
    'facebook': 'https://www.facebook.com/elmuhands1',
    'subs': '14.9K',
}

def d(sec):
    m = max(1, round(sec/60))
    return f'{m} دقيقة'


# (yt id, title, seconds, note)
G2 = [
 ('الوحدة الأولى · الفيزياء والقياس', [
   ('IisjHBp-ee0', 'الفيزياء والقياس — واجب الحصة الأولى (الجزء الأول)', 3675, 'الكميات الفيزيائية، وحدات القياس، وأخطاء القياس.'),
   ('2pWz6rPFm1c', 'الفيزياء والقياس — واجب الحصة الأولى (الجزء الثاني)', 3530, 'تكملة حل الواجب على القياس والأبعاد.'),
 ]),
 ('الوحدة الثانية · الحركة في بُعدين', [
   ('bvCb5sQl9ws', 'المحاضرة الأولى — حل واجب الدرس الأول', 8075, 'أساسيات الحركة والكميات المتجهة.'),
   ('N2W7aiGBL3M', 'المحاضرة الثانية — المقذوفات الأفقية', 5435, 'معادلات الحركة الأفقية والزمن والسقوط.'),
   ('P6dJxjW1btQ', 'المحاضرة الثالثة — المقذوفات بزاوية', 6543, 'المركبتان، أقصى ارتفاع، والمدى.'),
 ]),
 ('الوحدة الثالثة · العزم واتزان القوى', [
   ('5TcDKSaJc0g', 'المحاضرة الرابعة — عزم القوى', 4498, 'العزم، ذراع القوة، واتجاه الدوران.'),
   ('5xCUio_lZe0', 'المحاضرة الخامسة — اتزان القوى', 6680, 'شروط الاتزان وحل مسائل الأجسام المتزنة.'),
 ]),
 ('الوحدة الرابعة · القدرة وكمية التحرك', [
   ('Fii9PXO6Dbs', 'المحاضرة السادسة — القدرة والكفاءة', 4396, 'الشغل والقدرة والكفاءة في المسائل.'),
   ('M-n7Po5Fu9Q', 'المحاضرة السابعة — كمية التحرك والدفع', 4863, 'كمية التحرك، الدفع، وقانون حفظ كمية التحرك.'),
 ]),
 ('الوحدة الخامسة · الموجات', [
   ('wpOe8D2lrS4', 'البندول البسيط والموجات الجيبية', 7624, 'الحركة التوافقية والموجات الجيبية من البندول.'),
   ('IQYZWu1vEH0', 'انكسار الموجات', 3735, 'قوانين الانكسار ومعامل الانكسار.'),
 ]),
]

G3 = [
 ('الباب الأول · الكهربية', [
   ('hwrIM479tT0', 'المحاضرة الأولى — التيار الكهربي وفرق الجهد', 5445, 'شدة التيار، فرق الجهد، والقوة الدافعة.'),
   ('VHbFiQ-F7Ug', 'المحاضرة الثانية — قانون أوم', 8677, 'قانون أوم وحل مسائله بالتفصيل.'),
   ('ttMf2JcG9kI', 'العوامل المؤثرة على المقاومة — الجزء الأول', 7088, 'المقاومة النوعية وطول السلك ومساحة المقطع.'),
   ('sYP0PPlgHMk', 'العوامل المؤثرة على المقاومة — الجزء الثاني', 3375, 'تأثير الحرارة ونوع المادة على المقاومة.'),
   ('tudhLY4ZVNg', 'حل الدرس الأول وتوصيل المقاومات', 10238, 'توصيل المقاومات على التوالي والتوازي.'),
   ('C_-DAnKgJHM', 'إجابة الدرس الثاني — توصيل المقاومات', 8661, 'مسائل على المقاومة المكافئة.'),
   ('No-2SWRzphM', 'توصيل المقاومات — الجزء الثاني', 2597, 'حالات مركّبة من التوالي والتوازي.'),
   ('QqbJoHiYPfk', 'المحاضرة السادسة — توزيع التيار وفرق الجهد', 7530, 'توزيع التيار والجهد في الدوائر.'),
   ('jRGjO6frotE', 'حل واجب قانونا كيرشوف', 7012, 'كيرشوف للتيار والجهد في الدوائر المغلقة.'),
   ('53fSrfAu2Yc', 'قانون أوم للدائرة المغلقة', 10907, 'المقاومة الداخلية والجهد الطرفي.'),
 ]),
 ('الباب الثاني · الفيزياء الحديثة والسريان', [
   ('1KDqIKiQHzs', 'قانون فاراداي وقاعدة لنز', 13754, 'الحث الكهرومغناطيسي واتجاه التيار المستحث.'),
   ('5GzFehdow64', 'السريان واللزوجة', 5338, 'حركة السوائل واللزوجة ومعاملها.'),
 ]),
 ('المراجعة النهائية', [
   ('XVIdXomWs9Y', 'مراجعة الفصل الأول', 15819, 'مراجعة شاملة على الفصل الأول بالمسائل.'),
   ('Zeu4BVgOSW0', 'فيزياء البشمهندس — مراجعة الفصل الأول', 15819, 'نسخة المراجعة الكاملة مع حل الأسئلة.'),
   ('S8pI799akCk', 'حل مذكرة كنز الوزارة', 5270, 'أسئلة وزارة محلولة على منهج الثالث الثانوي.'),
 ]),
]

WORKSHOPS = [
 ('kxEtVu4-tQ4', 'الورشة الأولى · كمية التحرك والدفع', 8385),
 ('TGFMRCS1PEg', 'الورشة الثانية · القدرة والكفاءة', 6951),
 ('zVwBd4iQCUE', 'الورشة الثالثة · حفظ كمية التحرك والطاقة الميكانيكية', 23408),
 ('frbFQu2HAfY', 'الورشة الرابعة · الحركة الدائرية المنتظمة والقوة المركزية', 8037),
 ('VK5tUVc7aF8', 'الورشة الخامسة · الحركة الدائرية الرأسية والأفقية', 6066),
 ('vcLfSGZh9Ek', 'الورشة السادسة · الحركة التوافقية البسيطة', 9788),
 ('IWVKBrZ9Stw', 'الورشة السابعة · البندول الزنبركي', 12810),
]

PROMO = ('YE69ytNt4zE', 'ابدأ رحلتك نحو الدرجة النهائية مع منصة المهندس للفيزياء', 26)

def units_json(units):
    out = []
    for i,(name, lessons) in enumerate(units, 1):
        out.append({'n': i, 'name': name, 'lessons': [
            {'yt': y, 'title': t, 'sec': s, 'dur': d(s), 'note': n} for (y,t,s,n) in lessons]})
    return out

DATA = {
 'g2': {'id':'g2','title':'الصف الثاني الثانوي','sub':'بكالوريا 2027','desc':'الميكانيكا والموجات: من الفيزياء والقياس لحد البندول والموجات الجيبية، بترتيب المنهج.',
        'units': units_json(G2)},
 'g3': {'id':'g3','title':'الصف الثالث الثانوي','sub':'ثانوية عامة وأزهر 2027','desc':'الكهربية من التيار لحد الدائرة المغلقة، وبعدها فاراداي والسريان، ومراجعة الفصل الأول.',
        'units': units_json(G3)},
}

def all_lessons():
    idx = []
    for cid in ('g2','g3'):
        c = DATA[cid]
        for u in c['units']:
            for l in u['lessons']:
                idx.append({'yt': l['yt'], 'title': l['title'], 'dur': l['dur'], 'sec': l['sec'],
                            'course': cid, 'course_title': c['title'], 'unit': u['name'], 'note': l['note']})
    for i,(y,t,s) in enumerate(WORKSHOPS, 1):
        idx.append({'yt': y, 'title': t, 'dur': d(s), 'sec': s, 'course': 'ws',
                    'course_title': 'الورش', 'unit': f'الورشة {i}', 'note': 'ورشة حل مسائل على الدرس.'})
    return idx

LESSONS = all_lessons()

def head(title, desc, extra=''):
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow,noarchive,nosnippet">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0E151D">
<link rel="icon" href="assets/img/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/mark-180.png">
<link rel="stylesheet" href="assets/css/style.css?v=3">
{extra}</head>
<body>
<div class="ribbon" aria-hidden="true"></div>
'''

def brand():
    return '''<a class="brand" href="index.html">
  <img class="brand-mark" src="assets/img/mark.svg" alt="">
  <span class="brand-txt"><b>المهندس</b><i>للفيزياء</i></span>
</a>'''

def nav(active=''):
    items = [('index.html','الرئيسية'),('course-g2.html','تانية ثانوي'),('course-g3.html','تالتة ثانوي'),
             ('workshops.html','الورش'),('exam.html','امتحان تجريبي'),('plans.html','الباقات')]
    links = ''.join(f'<a href="{h}">{t}</a>' for h,t in items)
    mlinks = ''.join(f'<a href="{h}">{t}</a>' for h,t in items)
    return f'''<header class="nav">
  <div class="wrap nav-in">
    {brand()}
    <nav class="navlinks">{links}</nav>
    <div class="nav-cta">
      <a class="btn ghost sm" href="login.html">دخول الطلبة</a>
      <a class="btn sm" href="plans.html">اشترك</a>
    </div>
    <button class="burger" aria-label="القائمة" onclick="document.querySelector('.mnav').classList.toggle('open')">☰</button>
  </div>
  <div class="mnav">{mlinks}<div class="mnav-cta"><a class="btn ghost sm" href="login.html">دخول الطلبة</a><a class="btn sm" href="plans.html">اشترك</a></div></div>
</header>
'''

def footer():
    return f'''<footer class="ft">
  <div class="ft-glow"></div>
  <div class="wrap">
    <div class="ft-in">
      <div class="ft-brandcol">
        <div class="ft-id">
          <img class="ft-face" src="assets/img/portrait.jpg" alt="" width="64" height="64" loading="lazy">
          <b class="ft-wordmark">Mohamed Mostafa</b>
        </div>
        <p class="ft-tag">المهندس للفيزياء · الثانية والثالثة الثانوي · عام وأزهر</p>
        <div class="ft-credit">
          <a class="ft-name" href="https://mariamnabilawad.vercel.app/" target="_blank" rel="noopener">Built by Mariam Nabil Awad <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
        </div>
        <div class="ft-h">تابع البشمهندس</div>
        <ul class="ft-rows">
          <li><div class="ft-row"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="3"/><path d="m10 9 5 3-5 3z" fill="currentColor" stroke="none"/></svg><div><span class="lbl">يوتيوب</span><span class="val"><a href="{TEACHER['channel']}" target="_blank" rel="noopener">قناة المهندس</a></span></div></div></li>
          <li><div class="ft-row"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 9h3V6h-3c-2.2 0-4 1.8-4 4v2H7v3h3v6h3v-6h3l1-3h-4v-2c0-.6.4-1 1-1Z"/></svg><div><span class="lbl">فيسبوك</span><span class="val"><a href="{TEACHER['facebook']}" target="_blank" rel="noopener">صفحة البشمهندس</a></span></div></div></li>
          <li><div class="ft-row"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11Z"/><circle cx="12" cy="10" r="2.5"/></svg><div><span class="lbl">المكان</span><span class="val"><span>أسيوط</span></span></div></div></li>
        </ul>
      </div>
      <div class="ft-cols">
        <div class="ft-col"><div class="ft-h2">المنصة</div><ul class="ft-links">
          <li><a href="course-g2.html">الصف الثاني الثانوي <span>›</span></a></li>
          <li><a href="course-g3.html">الصف الثالث الثانوي <span>›</span></a></li>
          <li><a href="workshops.html">الورش <span>›</span></a></li>
          <li><a href="exam.html">امتحان تجريبي <span>›</span></a></li>
        </ul></div>
        <div class="ft-col"><div class="ft-h2">الطلاب</div><ul class="ft-links">
          <li><a href="plans.html">الباقات <span>›</span></a></li>
          <li><a href="login.html">دخول الطلبة <span>›</span></a></li>
          <li><a href="dashboard.html">لوحة الطالب <span>›</span></a></li>
          <li><a href="teacher.html">لوحة المدرس <span>›</span></a></li>
        </ul></div>
      </div>
    </div>
    <div class="ft-word" aria-hidden="true">المهندس</div>
    <div class="ft-bot"><span>© 2026 المهندس للفيزياء · أستاذ {TEACHER['name']}</span><span>كل الحقوق محفوظة</span></div>
  </div>
</footer>
<script src="assets/js/app.js?v=3"></script>
</body>
</html>
'''

HERO_SVG = '''<svg class="scope" viewBox="0 0 520 300" role="img" aria-label="مسار مقذوف وموجة">
  <defs>
    <linearGradient id="arcg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#C0632F"/><stop offset=".55" stop-color="#E3A343"/><stop offset="1" stop-color="#F7F1E3"/>
    </linearGradient>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="#E3A343"/>
    </marker>
  </defs>
  <line x1="20" y1="238" x2="500" y2="238" stroke="rgba(247,241,227,.28)" stroke-width="1"/>
  <path class="trace" d="M40 238 Q 260 -6 480 238" fill="none" stroke="url(#arcg)" stroke-width="2.6"/>
  <path d="M40 238 l 46 -24" stroke="#E3A343" stroke-width="2" marker-end="url(#arrow)"/>
  <path d="M120 146 l 30 30" stroke="#E3A343" stroke-width="2" marker-end="url(#arrow)"/>
  <path d="M260 116 l 0 40" stroke="#C0632F" stroke-width="2" marker-end="url(#arrow)"/>
  <circle cx="40" cy="238" r="4.5" fill="#F7F1E3"/>
  <circle cx="260" cy="116" r="4.5" fill="#E3A343" class="pulse"/>
  <circle cx="480" cy="238" r="4.5" fill="#F7F1E3"/>
  <path class="trace-2" d="M40 286 q 30 -26 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0" fill="none" stroke="rgba(227,163,67,.55)" stroke-width="1.8"/>
  <text x="252" y="100" fill="#8FA0AD" font-size="11" font-family="IBM Plex Mono, monospace">H</text>
  <text x="46" y="228" fill="#8FA0AD" font-size="11" font-family="IBM Plex Mono, monospace">v₀</text>
  <text x="466" y="228" fill="#8FA0AD" font-size="11" font-family="IBM Plex Mono, monospace">R</text>
</svg>'''

def page_index():
    g2n = sum(len(u['lessons']) for u in DATA['g2']['units'])
    g3n = sum(len(u['lessons']) for u in DATA['g3']['units'])
    total = len(LESSONS)
    body = f'''{nav()}
<main>
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">فيزياء · الثانية والثالثة الثانوي · عام وأزهر</span>
      <h1>الفيزياء اللي <em>بتتحل</em>،<br>مش اللي بتتحفظ.</h1>
      <p class="typed" aria-label="بنتعلم المقذوفات والعزم والاتزان وكمية التحرك والموجات"><span class="tw">المقذوفات</span><span class="caret" aria-hidden="true"></span></p>
      <p class="lede">منصة البشمهندس {TEACHER['name']} — حصص مسجّلة بنفس ترتيب المنهج، ورش حل مسائل، امتحانات بتتصحح في ثانية مع سبب كل إجابة، ومتابعة لكل طالب لوحده.</p>
      <div class="hero-actions">
        <a class="btn" href="course-g2.html">ابدأ من الصف الثاني</a>
        <a class="btn ghost" href="exam.html">جرّب امتحان مجاني</a>
      </div>
      <dl class="hero-stats">
        <div><dt data-count="14.9" data-dec="1" data-suffix="K">14.9K</dt><dd>مشترك على يوتيوب</dd></div>
        <div><dt data-count="{total}">{total}</dt><dd>حصة وورشة مسجّلة</dd></div>
        <div><dt data-count="2">2</dt><dd>صفوف دراسية</dd></div>
        <div><dt>أسيوط</dt><dd>كلية الهندسة</dd></div>
      </dl>
    </div>
    <div class="stage">
      <div class="stage-card">
        <div class="stage-head"><span class="dot">physics · live board</span><span>y(x)</span></div>
        {HERO_SVG}
        <div class="stage-foot"><span>المقذوفات · الحركة في بُعدين</span><span>g = 9.8 m/s²</span></div>
        <span class="chip c1">v² = u² + 2as</span>
        <span class="chip c2">T = 2π√(L/g)</span>
      </div>
      <img class="portrait" src="assets/img/portrait.jpg" alt="البشمهندس {TEACHER['name']}">
    </div>
  </div>
</section>

<div class="band">
  <div class="band-track">
    <span>v = u + at</span><span>F = ma</span><span>I = V/R</span><span>T = 2π√(L/g)</span><span>λ = v/f</span><span>P = VI</span><span>p = mv</span><span>E = ½mv²</span>
    <span>v = u + at</span><span>F = ma</span><span>I = V/R</span><span>T = 2π√(L/g)</span><span>λ = v/f</span><span>P = VI</span><span>p = mv</span><span>E = ½mv²</span>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div>
        <span class="eyebrow">الكورسات</span>
        <h2>المنهج زي ما هو في الحصة</h2>
      </div>
      <p>كل كورس مبني على حصص القناة بنفس ترتيب المنهج: وحدة ورا وحدة، ودرس ورا درس، مع الواجبات والورش اللي بتحل معاه.</p>
    </div>
    <div class="courses">
      <article class="ccard rv">
        <span class="tag">بكالوريا 2027</span>
        <h3>الصف الثاني الثانوي</h3>
        <p class="lede" style="font-size:.95rem">{DATA['g2']['desc']}</p>
        <ul>{''.join(f'<li>{u["name"]}</li>' for u in DATA['g2']['units'])}</ul>
        <div class="foot"><span>{g2n} حصة</span><a class="btn sm" href="course-g2.html">افتح الكورس</a></div>
      </article>
      <article class="ccard rv">
        <span class="tag">عام وأزهر 2027</span>
        <h3>الصف الثالث الثانوي</h3>
        <p class="lede" style="font-size:.95rem">{DATA['g3']['desc']}</p>
        <ul>{''.join(f'<li>{u["name"]}</li>' for u in DATA['g3']['units'])}</ul>
        <div class="foot"><span>{g3n} حصة</span><a class="btn sm" href="course-g3.html">افتح الكورس</a></div>
      </article>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">الورش</span><h2>سبع ورش حل مسائل</h2></div>
      <p>الورش مش شرح تاني للدرس — دي مسائل بتتحل من أولها لآخرها، على نفس نمط الامتحان.</p>
    </div>
    <div class="ladder">
      {''.join(f'<a class="wcard rv" href="lesson.html?id={y}"><span class="n">ورشة {i:02d}</span><h4>{t.split("· ")[1]}</h4><span class="d">{d(s)}</span></a>' for i,(y,t,s) in enumerate(WORKSHOPS,1))}
    </div>
    <div style="margin-top:1.6rem"><a class="btn ghost" href="workshops.html">كل الورش</a></div>
  </div>
</section>

<section class="sec">
  <div class="wrap grid-2" style="align-items:center;gap:2.4rem">
    <div class="rv">
      <span class="eyebrow">امتحانات</span>
      <h2 style="margin:.7rem 0 .9rem">امتحان بيتصحح في ثانية</h2>
      <p class="lede">كل سؤال بيتصحح لوحده، ولو غلط بيقولك السبب والمكان الغلط فين — مش درجة وخلاص. الامتحان المجاني ده من غير تسجيل، عشان تشوف الفرق.</p>
      <div class="hero-actions"><a class="btn" href="exam.html">ابدأ الامتحان</a><a class="btn ghost" href="login.html">دخول الطلبة</a></div>
    </div>
    <div class="exam-card rv">
      <div style="display:flex;justify-content:space-between;font-family:var(--mono);font-size:.72rem;color:var(--ink-3)"><span>سؤال 3 من 6</span><span>08:42</span></div>
      <div class="q" style="border:0;padding-bottom:.4rem"><h4>جسم كتلته 2 كجم يتحرك بسرعة 3 م/ث. كمية تحركه = ؟</h4></div>
      <div class="opts">
        <label class="opt ok"><input type="radio" name="demo" checked disabled> 6 كجم·م/ث</label>
        <label class="opt"><input type="radio" name="demo" disabled> 1.5 كجم·م/ث</label>
        <label class="opt"><input type="radio" name="demo" disabled> 9 كجم·م/ث</label>
      </div>
      <div class="exp show">p = m × v = 2 × 3 = 6 كجم·م/ث. الوحدة كجم·م/ث لأنها كتلة × سرعة.</div>
    </div>
  </div>
</section>

<section class="sec tight paper">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">الطريق</span><h2>إزاي المنصة بتشتغل</h2></div></div>
    <div class="steps">
      <div class="step rv"><span class="n">01</span><h4>اختار صفك</h4><p>تانية ثانوي بكالوريا أو تالتة عام وأزهر. كل صف مقسّم وحدات بنفس ترتيب المنهج.</p></div>
      <div class="step rv"><span class="n">02</span><h4>شوف الحصة وامتحن</h4><p>الحصة مسجّلة بتتفرج عليها وقت ما تحب، وبعدها امتحان قصير يقولك إنت فهمت فين وغلطت فين.</p></div>
      <div class="step rv"><span class="n">03</span><h4>اتابع مع البشمهندس</h4><p>لوحتك بتوريك وقفت فين، ودرجة كل امتحان، واللي بعده — والبشمهندس شايف نفس الحاجة.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">الباقات</span><h2>اشتراك واحد يفتح كل حاجة</h2></div><p>شهري أو ترم أو سنة — أو كورس لوحده، أو ورشة لوحدها.</p></div>
    <div class="plans">
      <div class="plan rv"><h4>الورشة</h4><div class="price">75 <small>ج</small></div><ul><li>ورشة واحدة كاملة</li><li>ملزمة المسائل</li></ul><a class="btn ghost sm" href="plans.html">التفاصيل</a></div>
      <div class="plan pick rv"><span class="pick-tag">الأكثر اختيارًا</span><h4>باقة الترم</h4><div class="price">400 <small>ج / ترم</small></div><ul><li>كل حصص الصف</li><li>كل الامتحانات</li><li>الورش السبعة</li></ul><a class="btn sm" href="plans.html">اشترك</a></div>
      <div class="plan rv"><h4>باقة السنة</h4><div class="price">700 <small>ج / سنة</small></div><ul><li>كل حاجة طول السنة</li><li>مراجعة الفصل الأول</li><li>مذكرة كنز الوزارة</li></ul><a class="btn ghost sm" href="plans.html">التفاصيل</a></div>
      <div class="plan rv"><h4>كورس منفرد</h4><div class="price">200 <small>ج</small></div><ul><li>كورس واحد بكل حصصه</li><li>امتحاناته</li></ul><a class="btn ghost sm" href="plans.html">التفاصيل</a></div>
    </div>
    <p class="note">الأسعار مبدئية وبتتظبط من لوحة المدرس.</p>
  </div>
</section>

<section class="sec paper">
  <div class="wrap about">
    <div class="about-photo rv">
      <img src="assets/img/bust.jpg" alt="البشمهندس {TEACHER['name']}">
      <div class="badge"><b>14.9K</b> مشترك</div>
    </div>
    <div class="rv">
      <span class="eyebrow">عن البشمهندس</span>
      <h2 style="margin:.7rem 0 1rem">محمد مصطفى — فيزياء</h2>
      <p class="lede">خريج كلية الهندسة جامعة أسيوط، والأول في محافظة أسيوط والصعيد. بيشرح الفيزياء للثانية والثالثة الثانوي — عام وأزهر — على قناته «المهندس» من 2020، وبينزل حصة كل أسبوع تقريبًا على مدار السنة.</p>
      <dl class="facts">
        <div class="fact"><dt>المادة</dt><dd>فيزياء</dd></div>
        <div class="fact"><dt>الصفوف</dt><dd>تانية وتالتة ثانوي</dd></div>
        <div class="fact"><dt>المنهج</dt><dd>عام + أزهر</dd></div>
        <div class="fact"><dt>المكان</dt><dd>أسيوط</dd></div>
      </dl>
    </div>
  </div>
</section>

<section class="sec dark center">
  <div class="wrap">
    <h2 class="rv">ابدأ من أول درس، والباقي بيتبني عليه.</h2>
    <p class="lede rv" style="max-width:38rem;margin-top:.9rem">افتح كورس صفك، شوف الحصة الأولى، وامتحن عليها. لو عايز تجرب الأول، الامتحان المجاني مفتوح من غير تسجيل.</p>
    <div class="hero-actions rv" style="justify-content:center;margin-top:1.6rem"><a class="btn" href="course-g3.html">كورس الثالث الثانوي</a><a class="btn ghost" href="exam.html">امتحان مجاني</a></div>
  </div>
</section>
</main>
{footer()}'''
    (OUT/'index.html').write_text(head(f"{TEACHER['brand']} للفيزياء · البشمهندس {TEACHER['name']}", 'منصة فيزياء للصفين الثاني والثالث الثانوي — عام وأزهر: حصص مسجلة، ورش حل مسائل، امتحانات بتتصحح فورًا ومتابعة لكل طالب.') + body, encoding='utf-8')

def uicon(name):
    n = name
    if any(k in n for k in ('موج',)):      # waves
        path = '<path d="M2 12 q3 -7 6 0 t6 0 t6 0"/>'
    elif any(k in n for k in ('كهرب','كيرشوف','دائر','أوم','فاراداي','سريان')):
        path = '<path d="M2 12h4l2-5 3 10 2-5h5"/><circle cx="8" cy="12" r="0"/>'
    elif any(k in n for k in ('حرك','مقذوف','تحرك','دفع')):
        path = '<path d="M2 19 Q11 -3 22 19"/><path d="M17 19h5"/>'
    elif any(k in n for k in ('عزم','اتزان','قوى')):
        path = '<path d="M12 3v18M4 21h16"/><path d="M4 8h16"/><path d="M4 8l-2 5h4z"/>'
    elif any(k in n for k in ('قدرة','كفاءة')):
        path = '<path d="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18"/><path d="M12 12l5-5"/>'
    elif any(k in n for k in ('قياس',)):
        path = '<path d="M3 16h18"/><path d="M6 16V9M10 16V6M14 16v-4M18 16V8"/>'
    else:
        path = '<path d="M4 12h16M12 4v16"/><circle cx="12" cy="12" r="8"/>'
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'

FORMULAS = {
 'g2': [
   ('v = u + at', 'السرعة بعد زمن'),
   ('s = ut + ½at²', 'الإزاحة'),
   ('v² = u² + 2as', 'السرعة والمكان'),
   ('y = x tanθ − gx²/2u²cos²θ', 'مسار المقذوف'),
   ('p = mv', 'كمية التحرك'),
   ('F·t = Δp', 'الدفع'),
   ('P = W/t', 'القدرة'),
   ('T = 2π√(L/g)', 'البندول البسيط'),
   ('λ = v/f', 'الموجات'),
 ],
 'g3': [
   ('V = IR', 'قانون أوم'),
   ('R = ρL/A', 'المقاومة النوعية'),
   ('R = R₁ + R₂', 'التوالي'),
   ('1/R = 1/R₁ + 1/R₂', 'التوازي'),
   ('ΣI(in) = ΣI(out)', 'كيرشوف للتيار'),
   ('ΣV = 0', 'كيرشوف للجهد'),
   ('V = ε − Ir', 'الدائرة المغلقة'),
   ('P = VI = I²R', 'القدرة الكهربية'),
   ('e = −dΦ/dt', 'فاراداي'),
 ],
}

def formula_panel(cid):
    cells = ''.join(f'<div class="fcell"><span class="fx">{f}</span><span class="fl">{lbl}</span></div>' for f,lbl in FORMULAS[cid])
    return f'''<div class="fpanel rv">
  <div class="fpanel-h"><span class="eyebrow">قوانين الكورس</span><span class="fpanel-n">مرجع سريع · {len(FORMULAS[cid])} قانون</span></div>
  <div class="fgrid">{cells}</div>
</div>'''

def rows_for(units):
    out = []
    for u in units:
        out.append(f'''<div class="unit rv">
  <div class="unit-head"><span class="u-num">{u['n']:02d}</span><span class="u-ico">{uicon(u['name'])}</span><h3>{u['name']}</h3><span class="u-meta">{len(u['lessons'])} حصة</span></div>
  <div class="rows">''')
        for l in u['lessons']:
            out.append(f'''    <a class="row" href="lesson.html?id={l['yt']}">
      <img class="thumb" src="assets/lessons/{l['yt']}.webp" alt="" loading="lazy">
      <div><span class="t-title">{l['title']}</span><span class="t-sub">{u['name']}</span></div>
      <span class="t-dur">{l['dur']}</span>
      <span class="t-go">شوف الحصة ←</span>
    </a>''')
        out.append('  </div>\n</div>')
    return '\n'.join(out)

def page_course(cid):
    c = DATA[cid]
    n = sum(len(u['lessons']) for u in c['units'])
    body = f'''{nav()}
<main>
<section class="phead">
  <span class="ghost">F = ma</span>
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>/</span><span>{c['title']}</span></div>
    <h1>{c['title']} — فيزياء</h1>
    <p>{c['desc']} <span class="pill" style="margin-inline-start:.6rem"><b>{n}</b> حصة مسجلة</span></p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    {formula_panel(cid)}
    {rows_for(c['units'])}
    <div class="ccard rv" style="margin-top:2rem;flex-direction:row;align-items:center;justify-content:space-between;gap:1rem;flex-wrap:wrap">
      <div><h3 style="margin-bottom:.3rem">الكورس كامل بالامتحانات والورش</h3><p class="lede" style="font-size:.92rem">باقة الترم بتفتح كل حصص الصف وكل امتحاناته والورش السبعة.</p></div>
      <a class="btn" href="plans.html">شوف الباقات</a>
    </div>
  </div>
</section>
</main>
{footer()}'''
    (OUT/f'course-{cid}.html').write_text(head(f"{c['title']} · {TEACHER['brand']} للفيزياء", c['desc']) + body, encoding='utf-8')

def page_workshops():
    cards = ''.join(f'''<a class="wcard rv" href="lesson.html?id={y}"><span class="n">ورشة {i:02d}</span><h4>{t.split("· ")[1]}</h4><span class="d">{d(s)}</span></a>''' for i,(y,t,s) in enumerate(WORKSHOPS,1))
    body = f'''{nav()}
<main>
<section class="phead">
  <span class="ghost">ΣF = 0</span>
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>/</span><span>الورش</span></div>
    <h1>الورش — سبع ورش حل مسائل</h1>
    <p>كل ورشة بتاخد درس واحد أو أكتر وتتحل مسائله من الأول للآخر: نفس خطوات الحل اللي بتتحاسب عليها في الامتحان.</p>
  </div>
</section>
<section class="sec dark" style="border-bottom:none">
  <div class="wrap">
    <div class="ladder">{cards}</div>
  </div>
</section>
<section class="sec">
  <div class="wrap grid-2" style="align-items:center">
    <div><span class="eyebrow">ليه ورش؟</span><h2 style="margin:.7rem 0 .9rem">الدرس بيتفهم مرة، والمسألة بتتحل عشر مرات</h2>
    <p class="lede">الورش معمولة عشان الطالب اللي فاهم الشرح وواقف في المسألة. كل ورشة معاها ملزمة المسائل وامتحان قصير في آخرها.</p></div>
    <div class="panel"><h3>الورشة فيها إيه</h3>
      <div class="side-row">فيديو الورشة كامل</div>
      <div class="side-row">ملزمة المسائل PDF</div>
      <div class="side-row">امتحان قصير في آخر الورشة</div>
      <div class="side-row">إجابة كل مسألة بخطواتها</div>
    </div>
  </div>
</section>
</main>
{footer()}'''
    (OUT/'workshops.html').write_text(head(f"الورش · {TEACHER['brand']} للفيزياء", 'سبع ورش حل مسائل فيزياء للصف الثاني الثانوي بكالوريا 2027.') + body, encoding='utf-8')

def page_lesson():
    body = f'''{nav()}
<main>
<section class="phead">
  <span class="ghost">T = 2π√(L/g)</span>
  <div class="wrap">
    <div class="crumbs" id="crumbs"><a href="index.html">الرئيسية</a></div>
    <h1 id="ltitle">الحصة</h1>
    <p id="lnote"></p>
  </div>
</section>
<section class="sec tight">
  <div class="wrap lesson-grid">
    <div>
      <div class="player" id="player"></div>
      <div class="practice">
        <h3 style="margin-bottom:.6rem">تمرين على الحصة</h3>
        <p id="pq" style="font-size:.95rem;color:var(--ink-2)">—</p>
        <div class="opts" id="pquiz" style="margin-top:.8rem"></div>
        <div class="exp" id="pexp"></div>
      </div>
      <div class="notes-box">
        <strong style="font-size:.92rem">مذكرة الحصة</strong>
        <p style="font-size:.88rem;color:var(--ink-2);margin-top:.3rem">ملزمة الحصة والأسئلة المحلولة بتنزل مع الحصة في لوحة الطالب، وبتفضل معاك طول الاشتراك.</p>
      </div>
    </div>
    <aside class="lesson-side">
      <h4>حصص الوحدة</h4>
      <div id="side"></div>
      <a class="btn sm" href="plans.html" style="width:100%;margin-top:1rem">افتح كل الحصص</a>
    </aside>
  </div>
</section>
</main>
<script src="assets/js/lessons.js"></script>
{footer()}'''
    (OUT/'lesson.html').write_text(head(f"حصة · {TEACHER['brand']} للفيزياء", 'حصة فيزياء مسجلة مع تمرين وامتحان قصير.') + body, encoding='utf-8')

QUESTIONS = [
 ("سيارة بتبدأ من السكون وبتتحرك بعجلة ثابتة 2 م/ث² لمدة 5 ثواني. سرعتها النهائية كام؟",
  ["10 م/ث","5 م/ث","7 م/ث","2.5 م/ث"], 0,
  "v = u + at = 0 + 2×5 = 10 م/ث. العجلة × الزمن بس، لأن السرعة الابتدائية صفر."),
 ("جسم بيتقذف أفقيًا من ارتفاع 45 متر (g = 10 م/ث²). الزمن اللي بياخده لحد ما يوصل الأرض؟",
  ["3 ثواني","4.5 ثانية","2 ثانية","9 ثواني"], 0,
  "الزمن بيعتمد على الارتفاع بس: h = ½gt² ⟹ 45 = 5t² ⟹ t² = 9 ⟹ t = 3 ث. السرعة الأفقية مش بتأثر في زمن السقوط."),
 ("جسم كتلته 2 كجم بيتحرك بسرعة 3 م/ث. كمية تحركه كام؟",
  ["6 كجم·م/ث","1.5 كجم·م/ث","9 كجم·م/ث","0.67 كجم·م/ث"], 0,
  "p = m × v = 2 × 3 = 6 كجم·م/ث."),
 ("مقاومتان 4 أوم و6 أوم متوصلين على التوالي. المقاومة المكافئة كام؟",
  ["10 أوم","2.4 أوم","5 أوم","24 أوم"], 0,
  "في التوالي المقاومات بتتجمع: R = 4 + 6 = 10 أوم. لو كانوا على التوازي كانت هتبقى 2.4 أوم."),
 ("في دائرة شدة التيار فيها 2 أمبير والمقاومة 5 أوم. فرق الجهد على المقاومة؟",
  ["10 فولت","2.5 فولت","7 فولت","0.4 فولت"], 0,
  "من قانون أوم: V = I × R = 2 × 5 = 10 فولت."),
 ("في الحركة التوافقية البسيطة، عند أقصى إزاحة للجسم:",
  ["السرعة صفر والعجلة أقصى ما يمكن","السرعة أقصى ما يمكن والعجلة صفر","السرعة والعجلة صفر","السرعة والعجلة أقصى ما يمكن"], 0,
  "عند أقصى إزاحة الجسم بيلحظة يقف قبل ما يرجع، فالسرعة = صفر، والعجلة = -ω²x بتكون أقصى قيمة ليها عند أقصى إزاحة."),
]

def page_exam():
    qs = []
    for i,(q,opts,correct,exp) in enumerate(QUESTIONS, 1):
        o = ''.join(f'<label class="opt" data-i="{j}"><input type="radio" name="q{i}" value="{j}"> {t}</label>' for j,t in enumerate(opts))
        qs.append(f'''<div class="q" data-q="{i}" data-correct="{correct}">
  <h4>{i}. {q}</h4>
  <div class="opts">{o}</div>
  <div class="exp"><strong>الإجابة:</strong> {opts[correct]} — {exp}</div>
</div>''')
    body = f'''{nav()}
<main>
<section class="phead">
  <span class="ghost">v = u + at</span>
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>/</span><span>امتحان تجريبي</span></div>
    <h1>امتحان تجريبي — 6 أسئلة في 10 دقايق</h1>
    <p>من غير تسجيل. كل سؤال بيتصحح لوحده، ولو غلط بيقولك السبب. ده نفس شكل امتحانات المنصة، بس الامتحانات اللي في الكورس بتتسجل في لوحتك.</p>
  </div>
</section>
<section class="sec tight">
  <div class="wrap" style="max-width:840px">
    <div class="exam-card">
      <div style="display:flex;justify-content:space-between;align-items:center;font-family:var(--mono);font-size:.78rem;color:var(--ink-3);margin-bottom:.4rem">
        <span>فيزياء · تانية وتالتة ثانوي</span>
        <span id="clock">10:00</span>
      </div>
      {''.join(qs)}
      <div class="score">
        <div><div style="font-size:.78rem;color:#93A1AE">نتيجتك</div><div><b id="score">—</b> <span style="font-size:.8rem;color:#93A1AE">من 6</span></div></div>
        <button class="btn" id="grade">صحّح الامتحان</button>
      </div>
      <p class="note">ده امتحان تجريبي على المنصة — الدرجة مش بتتحفظ.</p>
    </div>
  </div>
</section>
</main>
{footer()}'''
    (OUT/'exam.html').write_text(head(f"امتحان تجريبي · {TEACHER['brand']} للفيزياء", 'امتحان فيزياء تجريبي بيتصحح فورًا مع سبب كل إجابة.') + body, encoding='utf-8')

def page_plans():
    body = f'''{nav()}
<main>
<section class="phead">
  <span class="ghost">P = VI</span>
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>/</span><span>الباقات</span></div>
    <h1>الباقات والأسعار</h1>
    <p>اشتراك واحد بيفتح كل حصص الصف وامتحاناته، أو كورس لوحده، أو ورشة لوحدها.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="plans">
      <div class="plan rv"><h4>الورشة</h4><div class="price">75 <small>ج</small></div><ul><li>ورشة واحدة كاملة</li><li>ملزمة المسائل</li><li>امتحان آخر الورشة</li></ul><a class="btn ghost sm" href="https://www.facebook.com/elmuhands1" target="_blank" rel="noopener">اشترك</a></div>
      <div class="plan rv"><h4>الشهر</h4><div class="price">150 <small>ج / شهر</small></div><ul><li>كل حصص الصف</li><li>كل الامتحانات</li><li>متابعة في لوحة الطالب</li></ul><a class="btn ghost sm" href="https://www.facebook.com/elmuhands1" target="_blank" rel="noopener">اشترك</a></div>
      <div class="plan pick rv"><span class="pick-tag">الأكثر اختيارًا</span><h4>الترم</h4><div class="price">400 <small>ج / ترم</small></div><ul><li>كل حصص الصف</li><li>كل الامتحانات</li><li>الورش السبعة</li><li>مراجعة آخر الترم</li></ul><a class="btn sm" href="https://www.facebook.com/elmuhands1" target="_blank" rel="noopener">اشترك</a></div>
      <div class="plan rv"><h4>السنة</h4><div class="price">700 <small>ج / سنة</small></div><ul><li>كل حاجة طول السنة</li><li>مراجعة الفصل الأول</li><li>مذكرة كنز الوزارة</li></ul><a class="btn ghost sm" href="https://www.facebook.com/elmuhands1" target="_blank" rel="noopener">اشترك</a></div>
    </div>
    <div class="grid-2" style="margin-top:2.4rem">
      <div class="panel"><h3>الكورس المنفرد</h3><p style="font-size:.92rem;color:var(--ink-2)">مش محتاج السنة كلها؟ كورس واحد بكل حصصه وامتحاناته بـ 200 ج.</p><a class="btn ghost sm" style="margin-top:.9rem" href="course-g3.html">اختار كورس</a></div>
      <div class="panel"><h3>الدفع</h3><p style="font-size:.92rem;color:var(--ink-2)">فودافون كاش أو إنستاباي على رقم المنصة، والاشتراك بيتفتح بعد التأكيد. ولو حصلت مشكلة في الدفع، كلّم البشمهندس على فيسبوك.</p></div>
    </div>
    <p class="note">الأسعار مبدئية وبتتظبط من لوحة المدرس. الدفع الأونلاين مش مفعّل في الديمو — زرار «اشترك» بيفتح صفحة البشمهندس على فيسبوك.</p>
  </div>
</section>
</main>
{footer()}'''
    (OUT/'plans.html').write_text(head(f"الباقات · {TEACHER['brand']} للفيزياء", 'باقات فيزياء المهندس: شهري، ترم، سنة، كورس منفرد، وورشة.') + body, encoding='utf-8')

def page_login():
    body = f'''{nav()}
<main>
<div class="auth">
  <form class="auth-card" onsubmit="event.preventDefault();location.href='dashboard.html'">
    <h1>دخول الطلبة</h1>
    <p>ادخل على لوحتك: الحصص، الامتحانات، ووقفت فين.</p>
    <p class="note" style="text-align:center">الدخول هنا تجريبي للعرض — مفيش حسابات حقيقية متصلة، وأي بيانات بتفتح لوحة الطالب كنموذج.</p>
    <div class="field"><label for="e">الإيميل أو رقم الموبايل</label><input id="e" type="text" placeholder="name@example.com" autocomplete="username"></div>
    <div class="field"><label for="p">كلمة السر</label><input id="p" type="password" placeholder="••••••••" autocomplete="current-password"></div>
    <button class="btn" style="width:100%" type="submit">دخول</button>
    <p class="note" style="text-align:center">لسه معندكش حساب؟ <a href="plans.html" style="color:var(--terra);font-weight:600">اشترك الأول</a></p>
  </form>
</div>
</main>
{footer()}'''
    (OUT/'login.html').write_text(head(f"دخول الطلبة · {TEACHER['brand']} للفيزياء", 'دخول لوحة الطالب.') + body, encoding='utf-8')

def page_dashboard():
    body = f'''{nav()}
<main>
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>/</span><span>لوحة الطالب</span></div>
    <h1>لوحة الطالب</h1>
    <p>وقفت فين، واللي بعده، ودرجة آخر امتحان — كله في مكان واحد.</p>
    <p class="note" style="margin-top:.4rem">الأرقام دي بيانات تجريبية للعرض، مش حساب طالب حقيقي.</p>
  </div>
</section>
<section class="sec tight">
  <div class="wrap">
    <dl class="kpis">
      <div class="kpi"><dt>آخر امتحان</dt><dd>4 / 6</dd></div>
      <div class="kpi"><dt>حصص خلصتها</dt><dd>11</dd></div>
      <div class="kpi"><dt>الستريك</dt><dd>6 أيام</dd></div>
      <div class="kpi"><dt>مستواك</dt><dd>LV 3</dd></div>
    </dl>
    <div class="grid-2">
      <div class="panel">
        <h3>كمّل من هنا</h3>
        <p style="font-size:.9rem;color:var(--ink-2);margin-bottom:.8rem">المحاضرة الخامسة — اتزان القوى · الصف الثاني الثانوي</p>
        <a class="btn sm" href="lesson.html?id=5xCUio_lZe0">افتح الحصة</a>
        <h3 style="margin-top:1.4rem">تقدمك في المنهج</h3>
        <div style="font-size:.85rem;color:var(--ink-2)">الكهربية — الباب الأول<div class="bar"><span style="width:62%"></span></div></div>
        <div style="font-size:.85rem;color:var(--ink-2);margin-top:.8rem">الورش<div class="bar"><span style="width:28%"></span></div></div>
      </div>
      <div class="panel">
        <h3>آخر الامتحانات</h3>
        <table class="tbl"><thead><tr><th>الامتحان</th><th>الدرجة</th><th>الحالة</th></tr></thead><tbody>
          <tr><td>قانون أوم</td><td>5 / 6</td><td><span class="tagx">ناجح</span></td></tr>
          <tr><td>توصيل المقاومات</td><td>4 / 6</td><td><span class="tagx">ناجح</span></td></tr>
          <tr><td>المقذوفات بزاوية</td><td>3 / 6</td><td><span class="tagx warn">محتاج مراجعة</span></td></tr>
        </tbody></table>
        <a class="btn ghost sm" style="margin-top:1rem" href="exam.html">امتحان تجريبي</a>
      </div>
    </div>
  </div>
</section>
</main>
{footer()}'''
    (OUT/'dashboard.html').write_text(head(f"لوحة الطالب · {TEACHER['brand']} للفيزياء", 'لوحة الطالب: التقدم والامتحانات.') + body, encoding='utf-8')

def page_teacher():
    body = f'''{nav()}
<main>
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>/</span><span>لوحة المدرس</span></div>
    <h1>لوحة المدرس</h1>
    <p>الطلاب، الامتحانات، والحصص — من غير ما تفتح حاجة تانية.</p>
  </div>
</section>
<section class="sec tight">
  <div class="wrap">
    <dl class="kpis">
      <div class="kpi"><dt>طلاب مشتركين</dt><dd>128</dd></div>
      <div class="kpi"><dt>حصص منشورة</dt><dd>{len(LESSONS)}</dd></div>
      <div class="kpi"><dt>امتحانات</dt><dd>14</dd></div>
      <div class="kpi"><dt>متوسط الدرجات</dt><dd>72%</dd></div>
    </dl>
    <div class="grid-2">
      <div class="panel">
        <h3>آخر الطلاب</h3>
        <table class="tbl"><thead><tr><th>الطالب</th><th>الصف</th><th>آخر امتحان</th></tr></thead><tbody>
          <tr><td>أحمد سيد</td><td>تالتة</td><td>5 / 6</td></tr>
          <tr><td>مريم عادل</td><td>تانية</td><td>6 / 6</td></tr>
          <tr><td>يوسف حسن</td><td>تالتة</td><td>2 / 6</td></tr>
          <tr><td>نور محمود</td><td>تانية</td><td>4 / 6</td></tr>
        </tbody></table>
      </div>
      <div class="panel">
        <h3>اعمل امتحان في دقيقة</h3>
        <p style="font-size:.9rem;color:var(--ink-2)">اختار الوحدة، حدد عدد الأسئلة والوقت، والمنصة تجهز الأسئلة وتصحح لوحدها.</p>
        <div class="field" style="margin-top:.8rem"><label>الوحدة</label><input value="الباب الأول — الكهربية" readonly></div>
        <div class="field"><label>عدد الأسئلة</label><input value="6" readonly></div>
        <button class="btn sm" type="button" id="mkexam">تجهيز الامتحان</button>
        <p class="note" id="mkout">في الديمو الأزرار بتعمل الشكل بس — دي معاينة لوحة المدرس.</p>
      </div>
    </div>
  </div>
</section>
</main>
{footer()}'''
    (OUT/'teacher.html').write_text(head(f"لوحة المدرس · {TEACHER['brand']} للفيزياء", 'لوحة المدرس: الطلاب والامتحانات.') + body, encoding='utf-8')

def write_all():
    page_index(); page_course('g2'); page_course('g3'); page_workshops(); page_lesson()
    page_exam(); page_plans(); page_login(); page_dashboard(); page_teacher()
    (OUT/'assets/js/lessons.js').write_text('window.LESSONS=' + json.dumps(LESSONS, ensure_ascii=False) + ';\n', encoding='utf-8')
    (OUT/'robots.txt').write_text('User-agent: *\nDisallow: /\n', encoding='utf-8')
    (OUT/'.nojekyll').write_text('', encoding='utf-8')
    (OUT/'README.md').write_text(f'''# {TEACHER['brand']} للفيزياء — منصة تعليمية

موقع تعريفي/معاينة لمنصة فيزياء البشمهندس {TEACHER['name']} (قناة المهندس على يوتيوب): الصف الثاني الثانوي بكالوريا 2027 والصف الثالث الثانوي عام وأزهر 2027.

## المعاينة
https://engmariamnabil06-bit.github.io/elmuhands-demo/

## اللي موجود
- حصص حقيقية من قناته ({len(LESSONS)} حصة وورشة) بأسمائها ومددها، مقسّمة وحدات بنفس ترتيب المنهج.
- صفحة حصة فيها الفيديو والمذكرة وتمرين عليها.
- امتحان بيتصحح فورًا مع سبب كل إجابة.
- الباقات: شهري، ترم، سنة، كورس منفرد، ورشة.
- لوحة طالب، لوحة مدرس، وصفحة دخول (ديمو).
- تصميم مبني على هويته: كحلي غامق، كريمي، تراكوتا، وذهبي — مع شبكة ورقة رسم ومسار مقذوف وموجة.

## التقنيات
HTML, CSS, JavaScript — موقع ثابت، من غير build step، والنشر على GitHub Pages.

تصميم وتطوير: مريم نبيل عوض — https://mariamnabilawad.vercel.app/
''', encoding='utf-8')

if __name__ == '__main__':
    write_all()
    print('pages:', sorted(p.name for p in OUT.glob('*.html')))
