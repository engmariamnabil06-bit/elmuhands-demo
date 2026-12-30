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
<meta name="theme-color" content="#0B1A26">
<link rel="icon" href="assets/img/photo-16.png?v=4" sizes="16x16" type="image/png">
<link rel="icon" href="assets/img/photo-32.png?v=4" sizes="32x32" type="image/png">
<link rel="icon" href="assets/img/photo-192.png?v=4" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="assets/img/photo-180.png?v=4">
<link rel="stylesheet" href="assets/css/style.css?v=8">
{extra}</head>
<body>
<div class="ribbon" aria-hidden="true"></div>
'''

def brand():
    return '''<a class="brand" href="index.html">
  <img class="brand-mark" src="assets/img/photo-96.png?v=4" alt="" width="38" height="38">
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
          <img class="ft-face" src="assets/img/photo-96.png?v=4" alt="" width="38" height="38" loading="lazy">
          <b class="ft-wordmark">Mohamed Mostafa</b>
        </div>
        <p class="ft-tag">المهندس للفيزياء · الثانية والثالثة الثانوي · عام وأزهر</p>
        <div class="ft-credit">
          <a class="ft-name" href="https://mariamnabilawad.vercel.app/" target="_blank" rel="noopener">Built by Mariam Nabil Awad <img class="ft-arw" src="assets/img/icon-arrow.svg" alt="" width="13" height="13"></a>
        </div>
        <div class="ft-h">تابع البشمهندس</div>
        <ul class="ft-rows">
          <li><div class="ft-row"><img class="ft-ico" src="assets/img/brand-youtube.svg" alt="يوتيوب" width="16" height="16"><div><span class="lbl">يوتيوب</span><span class="val"><a href="{TEACHER['channel']}" target="_blank" rel="noopener">قناة المهندس</a></span></div></div></li>
          <li><div class="ft-row"><img class="ft-ico" src="assets/img/brand-facebook.svg" alt="فيسبوك" width="16" height="16"><div><span class="lbl">فيسبوك</span><span class="val"><a href="{TEACHER['facebook']}" target="_blank" rel="noopener">صفحة البشمهندس</a></span></div></div></li>
          <li><div class="ft-row"><img class="ft-ico" src="assets/img/icon-place.svg" alt="المكان" width="16" height="16"><div><span class="lbl">المكان</span><span class="val"><span>أسيوط</span></span></div></div></li>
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
<script src="assets/js/app.js?v=6"></script>
</body>
</html>
'''

MOTIFS_SVG = '''<div class="motifs{v}" aria-hidden="true">
<svg viewBox="0 0 1200 760" preserveAspectRatio="xMidYMid slice">
  <defs>
    <marker id="mfArrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="#142A28" fill-opacity=".30"/>
    </marker>
  </defs>
  <g class="m-formulas" font-family="IBM Plex Mono, monospace" fill="#142A28" fill-opacity=".085" font-size="22" direction="ltr">
    <text x="150" y="128">F = m a</text>
    <text x="880" y="352">&#955; = v / f</text>
    <text x="470" y="712">E = &#189; m v&#178;</text>
    <text x="1000" y="612">V = I R</text>
    <text x="258" y="404">T = 2&#960; &#8730;(L/g)</text>
    <text x="700" y="452">p = m v</text>
    <text x="1020" y="118">y = u sin&#952;&#183;t &#8722; &#189; g t&#178;</text>
  </g>

  <g transform="translate(985,70)">
    <g class="m-pend" fill="none" stroke="#0E5B54" stroke-opacity=".30" stroke-width="1.6" stroke-linecap="round">
      <path d="M-56 128 A 64 64 0 0 1 56 128" stroke-dasharray="4 7" stroke-opacity=".22"/>
      <line x1="0" y1="0" x2="0" y2="152"/>
      <circle cx="0" cy="152" r="12" fill="#0E5B54" fill-opacity=".20"/>
      <circle cx="0" cy="0" r="3.5" fill="#142A28" fill-opacity=".25" stroke="none"/>
    </g>
  </g>

  <g transform="translate(196,238)">
    <g fill="none" stroke="#0E5B54" stroke-opacity=".20" stroke-width="1.4">
      <ellipse rx="78" ry="27"/>
      <g transform="rotate(60)"><ellipse rx="78" ry="27"/></g>
      <g transform="rotate(120)"><ellipse rx="78" ry="27"/></g>
    </g>
    <circle r="7" fill="#0E5B54" fill-opacity=".28"/>
    <g class="m-e1"><circle cx="78" cy="0" r="4.6" fill="#0E5B54" fill-opacity=".45"/></g>
    <g transform="rotate(60)"><g class="m-e2"><circle cx="78" cy="0" r="4.6" fill="#0E5B54" fill-opacity=".45"/></g></g>
    <g transform="rotate(120)"><g class="m-e3"><circle cx="78" cy="0" r="4.6" fill="#0E5B54" fill-opacity=".45"/></g></g>
  </g>

  <g class="m-lens" transform="translate(660,150)" fill="none" stroke="#142A28" stroke-opacity=".22" stroke-width="1.4">
    <line x1="-118" y1="0" x2="150" y2="0"/>
    <ellipse rx="9" ry="62" stroke-opacity=".30"/>
    <line x1="-96" y1="-42" x2="0" y2="-42"/>
    <line x1="0" y1="-42" x2="118" y2="0"/>
    <line x1="-96" y1="-42" x2="118" y2="46"/>
    <line x1="118" y1="0" x2="118" y2="46" stroke-dasharray="3 5" stroke-opacity=".16"/>
    <circle cx="118" cy="0" r="3.5" fill="#142A28" fill-opacity=".30" stroke="none"/>
    <circle cx="-118" cy="0" r="3.5" fill="#142A28" fill-opacity=".22" stroke="none"/>
  </g>

  <g transform="translate(190,516)" fill="none" stroke="#142A28" stroke-opacity=".26" stroke-width="1.6">
    <g class="m-fbd">
      <rect x="-26" y="-26" width="52" height="52" rx="4" fill="#142A28" fill-opacity=".05"/>
      <line x1="0" y1="-26" x2="0" y2="-84" marker-end="url(#mfArrow)"/>
      <line x1="0" y1="26" x2="0" y2="84" marker-end="url(#mfArrow)"/>
      <line x1="26" y1="0" x2="84" y2="0" marker-end="url(#mfArrow)"/>
    </g>
  </g>
  <g class="m-fbd-lab" transform="translate(190,516)" font-family="IBM Plex Mono, monospace" font-size="15" fill="#142A28" fill-opacity=".26" direction="ltr">
    <text x="-6" y="-98" text-anchor="middle">N</text>
    <text x="-6" y="108" text-anchor="middle">mg</text>
    <text x="96" y="-6">F</text>
  </g>

  <g transform="translate(96,626)" fill="none" stroke="#0E5B54" stroke-opacity=".26" stroke-width="1.6">
    <g class="m-wave">
      <path d="M0 0 q 42 -34 84 0 t 84 0 t 84 0 t 84 0 t 84 0 t 84 0"/>
    </g>
  </g>

  <g class="m-circuit" transform="translate(846,566)" fill="none" stroke="#142A28" stroke-opacity=".22" stroke-width="1.5">
    <path d="M0 0 H172 V86 H0 Z"/>
    <line x1="-9" y1="0" x2="9" y2="0" stroke-opacity=".34"/>
    <line x1="0" y1="-9" x2="0" y2="9" stroke-opacity=".34"/>
    <path d="M60 0 l9 -10 l18 20 l18 -20 l18 20 l18 -20 l9 10"/>
    <circle cx="172" cy="43" r="12"/>
    <path d="M166 43 h12 M172 37 v12" stroke-opacity=".3"/>
    <path class="m-flow" d="M0 0 H172 V86 H0 Z" stroke="#0E5B54" stroke-opacity=".40" stroke-width="2"/>
  </g>
</svg></div>'''

def motifs(v=''):
    return MOTIFS_SVG.replace('{v}', (' ' + v if v else ''))

MOTIFS_LITE = motifs('lite')

LAB_SVG = '''<svg class="labplot" viewBox="0 0 560 344" role="img" aria-label="منحنى السرعة مع الزمن لجسم يتحرك بعجلة ثابتة: الخط مستقيم والمساحة تحته هي المسافة المقطوعة">
  <defs>
    <marker id="axHead" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="rgba(211,232,226,.45)"/>
    </marker>
    <linearGradient id="areaFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#5AC7BD" stop-opacity=".38"/>
      <stop offset="1" stop-color="#1B7A6E" stop-opacity=".13"/>
    </linearGradient>
  </defs>
  <g stroke="rgba(211,232,226,.09)" stroke-width="1">
    <line x1="60" y1="264" x2="540" y2="264"/><line x1="60" y1="228" x2="540" y2="228"/>
    <line x1="60" y1="192" x2="540" y2="192"/><line x1="60" y1="156" x2="540" y2="156"/>
    <line x1="60" y1="120" x2="540" y2="120"/><line x1="60" y1="84" x2="540" y2="84"/>
    <line x1="180" y1="48" x2="180" y2="300"/><line x1="300" y1="48" x2="300" y2="300"/>
    <line x1="420" y1="48" x2="420" y2="300"/><line x1="540" y1="48" x2="540" y2="300"/>
  </g>
  <g stroke="rgba(211,232,226,.42)" stroke-width="1.2">
    <line x1="60" y1="300" x2="552" y2="300" marker-end="url(#axHead)"/>
    <line x1="60" y1="300" x2="60" y2="46" marker-end="url(#axHead)"/>
  </g>
  <g font-family="IBM Plex Mono, monospace" font-size="11" fill="#7F909D" direction="ltr" text-anchor="middle">
    <text x="60" y="318">0</text><text x="180" y="318">1</text><text x="300" y="318">2</text>
    <text x="420" y="318">3</text><text x="540" y="318">4</text>
    <text x="552" y="334" text-anchor="end">t / s</text>
  </g>
  <g font-family="IBM Plex Mono, monospace" font-size="11" fill="#7F909D" direction="ltr" text-anchor="end">
    <text x="50" y="304">0</text><text x="50" y="268">2</text><text x="50" y="232">4</text>
    <text x="50" y="196">6</text><text x="50" y="160">8</text><text x="50" y="124">10</text>
    <text x="50" y="88">12</text>
    <text x="66" y="38" text-anchor="start">v / (m/s)</text>
  </g>
  <polygon id="vtArea" points="60,300 60,228 60,228 60,300" fill="url(#areaFill)"/>
  <line x1="60" y1="228" x2="540" y2="84" stroke="rgba(90,199,189,.30)" stroke-width="1.6" stroke-dasharray="5 6"/>
  <polyline id="vtLine" points="60,228" fill="none" stroke="#1B7A6E" stroke-width="2.6" stroke-linecap="round"/>
  <line id="vtVg" x1="60" y1="228" x2="60" y2="228" stroke="rgba(211,232,226,.30)" stroke-width="1" stroke-dasharray="4 5"/>
  <line id="vtTg" x1="60" y1="228" x2="60" y2="300" stroke="rgba(211,232,226,.26)" stroke-width="1" stroke-dasharray="4 5"/>
  <circle id="vtDot" cx="60" cy="228" r="6.5" fill="#F3F8FD" stroke="#1B7A6E" stroke-width="2.4"/>
  <text id="vtVlab" x="68" y="222" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#F3F8FD" direction="ltr">4.0 m/s</text>
  <text id="vtSlab" x="90" y="264" font-family="IBM Plex Mono, monospace" font-size="11" fill="#5AC7BD" direction="ltr" opacity="0">s = 0.0 m</text>
</svg>'''

LAB_READ = '''<div class="lab-read" dir="ltr">
  <div><span>t</span><b id="vtT">0.00</b><i>s</i></div>
  <div><span>v</span><b id="vtV">4.0</b><i>m/s</i></div>
  <div><span>s</span><b id="vtS">0.0</b><i>m</i></div>
  <div><span>a</span><b id="vtA">2.0</b><i>m/s&#178;</i></div>
</div>'''


def page_index():
    g2n = sum(len(u['lessons']) for u in DATA['g2']['units'])
    g3n = sum(len(u['lessons']) for u in DATA['g3']['units'])
    total = len(LESSONS)
    body = f'''{nav()}
<main>
<section class="hero">
  {motifs('hero')}
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">فيزياء · الثانية والثالثة الثانوي · عام وأزهر</span>
      <h1>الفيزياء اللي <em>بتتحل</em>،<br>مش اللي بتتحفظ.</h1>
      <p class="typed" aria-label="بنتعلم الحركة في خط مستقيم وقوانين نيوتن والشغل والطاقة والدوائر الكهربية والموجات والصوت"><span class="tw">الحركة في خط مستقيم</span><span class="caret" aria-hidden="true"></span></p>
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
        <div class="stage-head"><span class="dot">physics · live</span><span class="who"><img src="assets/img/photo-96.png?v=4" alt="البشمهندس {TEACHER['name']}"><b>محمد مصطفى</b></span></div>
        {LAB_SVG}
        {LAB_READ}
        <p class="lab-note"><span>ميل الخط = العجلة <em>a = 2 m/s&#178;</em></span><span>والمساحة اللي تحته = المسافة المقطوعة <em>s = 32 m</em></span></p>
        <div class="stage-foot"><span>u = 4 m/s · a = 2 m/s&#178; · t = 4 s</span><span>s = u t + &#189; a t&#178;</span></div>
      </div>
    </div>
    </div>
  </div>
</section>

<div class="band">
  <div class="band-track">
    <span>v = u + at</span><span>F = ma</span><span>I = V/R</span><span>T = 2π√(L/g)</span><span>λ = v/f</span><span>P = VI</span><span>p = mv</span><span>E = ½mv²</span>
    <span>v = u + at</span><span>F = ma</span><span>I = V/R</span><span>T = 2π√(L/g)</span><span>λ = v/f</span><span>P = VI</span><span>p = mv</span><span>E = ½mv²</span>
  </div>
</div>

<section class="sec bench">
  {MOTIFS_LITE}
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">على السبورة</span><h2>الشكل والقانون</h2></div>
      <p>الدائرة متوصلة سلك بسلك، والمفتاح بيقفل ويفتح فعلاً — والأرقام كلها طالعة من قانون أوم نفسه، مش صورة مرسومة.</p>
    </div>
    <div class="bench-grid">
      <div class="bench-card rv">
        <div class="stage-head"><span class="dot">circuit · live</span><span>V = I R</span></div>
        <svg class="circuit" viewBox="0 0 520 260" role="img" aria-label="دائرة كهربية مقفولة: بطارية 12 فولت، مقاومة 4 أوم، أميتر، ومفتاح">
          <g fill="none" stroke="#142A28" stroke-opacity=".55" stroke-width="2" stroke-linecap="round">
            <path d="M78 58 V118"/>
            <path d="M78 130 V206"/>
            <path d="M78 206 H442 V160"/>
            <path d="M442 104 V58 H370"/>
            <path d="M270 58 H210"/>
            <path d="M150 58 H78"/>
            <path d="M270 58 l10 -11 l20 22 l20 -22 l20 22 l20 -22 l10 11"/>
          </g>
          <line x1="96" y1="118" x2="60" y2="118" stroke="#142A28" stroke-opacity=".55" stroke-width="2.6"/>
          <line x1="90" y1="130" x2="66" y2="130" stroke="#142A28" stroke-opacity=".55" stroke-width="2.6"/>
          <circle cx="150" cy="58" r="3.6" fill="#142A28" fill-opacity=".55"/>
          <circle cx="210" cy="58" r="3.6" fill="#142A28" fill-opacity=".55"/>
          <line id="swLever" x1="150" y1="58" x2="210" y2="58" stroke="#0E5B54" stroke-width="3" stroke-linecap="round"/>
          <path id="circFlow" d="M78 118 V58 H442 V206 H78 V130" fill="none" stroke="#0E8C84" stroke-opacity=".85" stroke-width="2.6" stroke-dasharray="7 11" stroke-linecap="round"/>
          <circle cx="442" cy="132" r="28" fill="#F1F8F5" stroke="#142A28" stroke-opacity=".55" stroke-width="2"/>
          <path d="M424 120 A 24 24 0 0 1 460 120" fill="none" stroke="#142A28" stroke-opacity=".22" stroke-width="2"/>
          <text x="424" y="112" font-family="IBM Plex Mono, monospace" font-size="8.5" fill="#9AA6B1" text-anchor="middle" direction="ltr">0</text>
          <text x="460" y="112" font-family="IBM Plex Mono, monospace" font-size="8.5" fill="#9AA6B1" text-anchor="middle" direction="ltr">6</text>
          <line id="meterNeedle" x1="442" y1="132" x2="442" y2="112" stroke="#0E5B54" stroke-width="2.2" stroke-linecap="round"/>
          <circle cx="442" cy="132" r="2.4" fill="#0E5B54"/>
          <text x="442" y="150" font-family="IBM Plex Mono, monospace" font-size="12" fill="#7C8894" text-anchor="middle" direction="ltr">A</text>
          <g font-family="IBM Plex Mono, monospace" font-size="11.5" fill="#4C5C6B" direction="ltr">
            <text x="112" y="132">12 V</text>
            <text x="52" y="116" font-size="13" text-anchor="end">+</text>
            <text x="52" y="142" font-size="13" text-anchor="end">&#8722;</text>
            <text x="320" y="86" text-anchor="middle">R = 4 &#937;</text>
          </g>
        </svg>
        <div class="circuit-foot">
          <button class="btn ghost sm" id="switchBtn" type="button">افتح المفتاح</button>
          <span class="circ-read" id="circRead" dir="ltr">I = V / R = 12 V &#247; 4 &#937; = 3.0 A</span>
        </div>
      </div>
      <div class="bench-formulas rv">
        <div class="frow"><span class="fname">قانون أوم</span><span class="fmath">I = V / R</span><span class="funit">A</span></div>
        <div class="frow"><span class="fname">القدرة الكهربية</span><span class="fmath">P = V I</span><span class="funit">W</span></div>
        <div class="frow"><span class="fname">السرعة بعد زمن</span><span class="fmath">v = u + a t</span><span class="funit">m/s</span></div>
        <div class="frow"><span class="fname">الإزاحة</span><span class="fmath">s = u t + &#189; a t&#178;</span><span class="funit">m</span></div>
        <div class="frow"><span class="fname">الموجات</span><span class="fmath">v = f &#955;</span><span class="funit">m/s</span></div>
        <div class="frow"><span class="fname">كمية التحرك</span><span class="fmath">p = m v</span><span class="funit">kg&#183;m/s</span></div>
      </div>
    </div>
  </div>
</section>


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
      <div style="display:flex;justify-content:space-between;font-family:var(--mono);font-size:.72rem;color:var(--ink-3)"><span>سؤال 3 من 6</span><span class="timer">08:42</span></div>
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
    return path


def uicon_img(name, idx, cid=''):
    path = uicon(name)
    fn = 'unit-%s%02d.svg' % (cid or 'x', idx)
    svg = ('<svg viewBox="0 0 24 24" fill="none" stroke="#0E5B54" stroke-width="1.7" '
           'stroke-linecap="round" stroke-linejoin="round" xmlns="http://www.w3.org/2000/svg">'
           + path + '</svg>')
    (OUT / 'assets/img' / fn).write_text(svg, encoding='utf-8')
    return '<img class="u-ico-img" src="assets/img/%s" alt="" width="26" height="26">' % fn

FORMULAS = {
 'g2': [
   ('v = u + at', 'السرعة بعد زمن'),
   ('s = ut + ½at²', 'الإزاحة'),
   ('v² = u² + 2as', 'السرعة والمكان'),
   ('F = ma', 'قانون نيوتن الثاني'),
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

def rows_for(units, cid=''):
    out = []
    for u in units:
        out.append(f'''<div class="unit rv">
  <div class="unit-head"><span class="u-num">{u['n']:02d}</span><span class="u-ico">{uicon_img(u['name'], u['n'], cid)}</span><h3>{u['name']}</h3><span class="u-meta">{len(u['lessons'])} حصة</span></div>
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
<section class="phead">{MOTIFS_LITE}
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
    {rows_for(c['units'], cid)}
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
<section class="phead">{MOTIFS_LITE}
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
<section class="phead">{MOTIFS_LITE}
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
 ("جسم بيتقذف أفقيًا من ارتفاع 45 متر، وعجلة الجذب 10 م/ث². الزمن اللي بياخده لحد ما يوصل الأرض؟",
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
<section class="phead">{MOTIFS_LITE}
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
        <span id="clock" class="timer">10:00</span>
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
<section class="phead">{MOTIFS_LITE}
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
<section class="phead">{MOTIFS_LITE}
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
<section class="phead">{MOTIFS_LITE}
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
- تصميم مبني على هويته: كحلي غامق، كريمي، أزرق أكاديمي (Academic blue)، وأخضر مزرق (Deep teal) — مع شبكة ورقة رسم ومنحنى سرعة–زمن وموجة.

## التقنيات
HTML, CSS, JavaScript — موقع ثابت، من غير build step، والنشر على GitHub Pages.

تصميم وتطوير: مريم نبيل عوض — https://mariamnabilawad.vercel.app/
''', encoding='utf-8')

if __name__ == '__main__':
    write_all()
    print('pages:', sorted(p.name for p in OUT.glob('*.html')))
