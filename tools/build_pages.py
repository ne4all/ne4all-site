# Builds one real, indexable page per topic (e.g. /jobs/) from index.html.
# Each page boots the same app straight into its section and carries its own
# title, description, canonical URL and a short visible intro for search engines.
# Run from the repo root:  python3 tools/build_pages.py
import re, html, os, datetime

BASE = 'https://ne4all.pages.dev'
P = [
 # slug, view, ar title, ar description, ar intro (h2, paragraphs), en title, en description, en paragraph
 ('jobs','radar',
  'وظائف نووية في السعودية | وظائف الهندسة النووية والوقاية الإشعاعية',
  'وظائف نووية في السعودية والخليج تتحدث يوميًا: مهندس نووي، مسؤول وقاية إشعاعية، فيزياء طبية، طب نووي، تدريب تعاوني ومنح، مع رابط التقديم لكل فرصة.',
  'وظائف نووية في السعودية',
  ['هنا نجمع الوظائف والفرص المرتبطة بالمجال النووي في السعودية أولًا ثم الخليج: وظائف المهندسين النوويين، ومسؤولي الوقاية الإشعاعية (RSO)، والفيزياء الطبية، والطب النووي، والفحص الإشعاعي الصناعي، إضافة إلى التدريب التعاوني والمنح والبرامج الدولية.',
   'نحدّث القائمة يوميًا من مواقع الجهات ومنصات التوظيف، ولكل فرصة رابط التقديم الأصلي وتاريخ آخر تحقق، ونغلق الفرص المنتهية أولًا بأول.'],
  'Nuclear jobs in Saudi Arabia | Nuclear engineering and radiation protection jobs',
  'Nuclear jobs in Saudi Arabia and the Gulf, updated daily: nuclear engineer, radiation safety officer, medical physics, nuclear medicine, COOP training and scholarships.',
  'Nuclear and radiation jobs in Saudi Arabia first, then the Gulf, plus internships, COOP training and scholarships. Updated daily, each with its original application link.'),
 ('news','news',
  'أخبار نووية اليوم | أخبار الطاقة النووية في السعودية والعالم',
  'آخر الأخبار النووية يوميًا: الطاقة النووية في السعودية والمنطقة، المفاعلات الجديدة والمفاعلات الصغيرة، الوكالة الدولية للطاقة الذرية، والسياسات النووية، مع رابط المصدر.',
  'أخبار نووية يومية',
  ['أخبار الطاقة النووية بالعربي والإنجليزي: مشروع المحطة النووية السعودية، ومحطة براكة، والضبعة، والمفاعلات المعيارية الصغيرة، والاندماج النووي، وأخبار الوكالة الدولية للطاقة الذرية.',
   'نحدّث الصفحة يوميًا، ونكتب ملخص كل خبر بأسلوبنا مع رابط المصدر الأصلي.'],
  'Nuclear news today | Nuclear energy news from Saudi Arabia and the world',
  'Daily nuclear news in Arabic and English: Saudi and regional nuclear energy, new reactors and SMRs, the IAEA and nuclear policy, each with a source link.',
  'Daily nuclear energy news in Arabic and English, Saudi and regional first, with our own short summaries and a link to the original source.'),
 ('nuclear-engineering','careers',
  'تخصص الهندسة النووية | ماذا يدرس المهندس النووي وأين يعمل؟',
  'كل ما تحتاج معرفته عن تخصص الهندسة النووية: ماذا يدرس الطالب، مجالات العمل في الطاقة والطب والصناعة، والمهارات المطلوبة، ووين يتوظف المهندس النووي في السعودية.',
  'تخصص الهندسة النووية',
  ['الهندسة النووية تخصص يطبّق علوم النواة والإشعاع في إنتاج الكهرباء، وعلاج الأمراض، والصناعة، والوقاية الإشعاعية. في هذه الصفحة نشرح ماذا يدرس طالب الهندسة النووية، والمسارات المهنية بعد التخرج، والجهات التي توظف المهندسين النوويين.',
   'إذا كنت تفكر في التخصص أو تدرسه الآن، ستجد هنا صورة واضحة عن المواد والمهارات وفرص العمل.'],
  'Nuclear engineering major | What nuclear engineers study and where they work',
  'What nuclear engineering students study, career paths in energy, medicine and industry, and where nuclear engineers work in Saudi Arabia.',
  'A plain guide to the nuclear engineering major: courses, skills, career paths and employers.'),
 ('reactors','reactors',
  'المفاعل النووي: كيف يعمل؟ | محاكي مفاعل نووي ثلاثي الأبعاد',
  'شرح مبسط لطريقة عمل المفاعل النووي مع محاكي ثلاثي الأبعاد تشغّله بنفسك: مفاعل الماء المضغوط PWR والماء المغلي BWR ومفاعل كاندو CANDU.',
  'كيف يعمل المفاعل النووي؟',
  ['المفاعل النووي يسخّن الماء بحرارة الانشطار، فيتحول البخار إلى كهرباء عبر التوربين والمولّد. نشرح أشهر ثلاثة أنواع من المفاعلات: PWR وBWR وCANDU.',
   'وفيه محاكي ثلاثي الأبعاد تتحكم فيه بقضبان التحكم والمضخات وتشوف أثر كل قرار على القدرة ودرجة الحرارة.'],
  'How does a nuclear reactor work? | 3D nuclear reactor simulator',
  'A simple explanation of how nuclear reactors work, with a 3D simulator of PWR, BWR and CANDU reactors you can run yourself.',
  'How PWR, BWR and CANDU reactors turn fission heat into electricity, with a 3D simulator you control.'),
 ('radiation','radiation',
  'الإشعاع النووي: أنواعه وأضراره والوقاية منه | محاكي التعرض للإشعاع',
  'شرح الإشعاع النووي بأنواعه ألفا وبيتا وجاما والنيوترونات، وأضراره، والجرعة الإشعاعية، وطرق الوقاية بالزمن والمسافة والحاجز، مع محاكي للدروع.',
  'الإشعاع والوقاية منه',
  ['ما هو الإشعاع؟ وما الفرق بين ألفا وبيتا وجاما والنيوترونات؟ وكم جرعة نتعرض لها في حياتنا اليومية؟ هنا الإجابة بشكل مبسط.',
   'جرّب في المحاكي مواد مختلفة وسماكات مختلفة للحاجز، وشاهد كيف يقل الإشعاع ويتشتت.'],
  'Nuclear radiation: types, effects and protection | Radiation shielding simulator',
  'Alpha, beta, gamma and neutron radiation, dose, health effects and protection by time, distance and shielding, with a shielding simulator.',
  'Radiation types, dose and protection explained simply, with a shielding simulator.'),
 ('saudi','saudi',
  'الطاقة النووية في السعودية | البرنامج الوطني للطاقة الذرية',
  'الطاقة النووية في السعودية: البرنامج الوطني للطاقة الذرية، المحطة النووية المخطط لها، الجهات المسؤولة مثل هيئة الرقابة النووية والإشعاعية وK.A.CARE، والاستخدامات الطبية والبحثية.',
  'الطاقة النووية في السعودية',
  ['تعرّف على البرنامج الوطني السعودي للطاقة الذرية، والمحطة النووية المخطط لها، والجهات المسؤولة عن الطاقة الذرية والرقابة عليها، واستخدامات العلوم النووية في الطب والبحث داخل المملكة.'],
  'Nuclear energy in Saudi Arabia | The national atomic energy project',
  'Saudi Arabia’s national atomic energy project, the planned nuclear plant, the NRRC and K.A.CARE, and medical and research uses.',
  'Saudi Arabia’s nuclear programme, its institutions and the planned nuclear power plant.'),
 ('nuclear-energy','energy',
  'الطاقة النووية: كيف تنتج الكهرباء؟ مزاياها وعيوبها',
  'الطاقة النووية من منجم اليورانيوم إلى الكهرباء: دورة الوقود، النفايات النووية، ومقارنة صريحة مع مصادر الطاقة الأخرى من حيث الانبعاثات والتكلفة.',
  'الطاقة النووية',
  ['كيف تتحول نواة اليورانيوم إلى كهرباء؟ وما حقيقة النفايات النووية؟ نعرض الصورة كاملة مع مقارنة بمصادر الطاقة الأخرى.'],
  'Nuclear energy: how it makes electricity, pros and cons',
  'From uranium mining to electricity: the fuel cycle, nuclear waste and a fair comparison with other energy sources.',
  'The nuclear fuel cycle, waste and how nuclear compares with other energy sources.'),
 ('calculators','tools',
  'حاسبات نووية: عمر النصف والجرعة الإشعاعية والتحلل الإشعاعي',
  'حاسبات نووية مجانية بالعربي: حاسبة عمر النصف، والتحلل الإشعاعي، والجرعة الإشعاعية، والطاقة الناتجة، وكل حاسبة تعرض المعادلة وخطوات الحل.',
  'حاسبات نووية',
  ['احسب عمر النصف والنشاط الإشعاعي المتبقي والجرعة الإشعاعية وطاقة الانشطار. كل حاسبة تعرض المعادلة والقيم وخطوات الحل كاملة، فتفيد الطلاب في المذاكرة وحل الواجبات.'],
  'Nuclear calculators: half-life, radioactive decay and radiation dose',
  'Free nuclear calculators: half-life, decay, radiation dose and fission energy, each showing the formula and full working.',
  'Half-life, decay, dose and energy calculators with full step-by-step working.'),
 ('reactor-design','design',
  'صمّم مفاعلك النووي | محاكي تصميم مفاعل نووي',
  'محاكي تفاعلي لتصميم مفاعل نووي: اختر الوقود والمهدئ والمبرد وحجم القلب، وشاهد هل يصل المفاعل إلى الحرجية وكيف يتصرف.',
  'صمّم مفاعلك',
  ['اختر نوع الوقود ونسبة التخصيب والمهدئ والمبرد وأبعاد القلب، وشاهد في المحاكي هل يصل تصميمك إلى الحرجية وكيف تتغير القدرة.'],
  'Design your own nuclear reactor | Reactor design simulator',
  'Pick fuel, enrichment, moderator, coolant and core size, and see whether your reactor reaches criticality.',
  'An interactive reactor design simulator.'),
 ('emergency','emergency',
  'محاكي الطوارئ الإشعاعية على خريطة حقيقية',
  'محاكي تعليمي للطوارئ الإشعاعية على خريطة حقيقية: انتشار المادة المشعة مع الرياح، ومناطق الإخلاء والإيواء، وقرارات الحماية.',
  'محاكي الطوارئ الإشعاعية',
  ['محاكي تعليمي يوضح كيف تنتشر المادة المشعة مع الرياح في حادث إشعاعي، وكيف تُحدد مناطق الإيواء والإخلاء وقرارات حماية السكان.'],
  'Radiological emergency simulator on a real map',
  'An educational radiological emergency simulator on a real map: plume spread, shelter and evacuation zones, protective actions.',
  'An educational radiological emergency simulator.'),
 ('nuclear-safety','safety',
  'السلامة والأمن النووي | كيف تُحمى المحطات النووية؟',
  'السلامة النووية والأمن النووي بشكل مبسط: طبقات الحماية في المحطات، والدروس المستفادة من الحوادث، ودور الوكالة الدولية للطاقة الذرية والجهات الرقابية.',
  'السلامة والأمن النووي',
  ['كيف تُصمم المحطات النووية لتكون آمنة؟ وما الدروس المستفادة من تشيرنوبل وفوكوشيما؟ ودور الجهات الرقابية والوكالة الدولية للطاقة الذرية.'],
  'Nuclear safety and security | How nuclear plants are protected',
  'Defence in depth, lessons from past accidents, and the role of regulators and the IAEA, explained simply.',
  'Nuclear safety and security explained simply.'),
 ('atoms','atoms',
  'الذرة والنواة والنشاط الإشعاعي | شرح مبسط',
  'من الذرة إلى النواة: البروتونات والنيوترونات، النظائر، النشاط الإشعاعي وأنواع التحلل ألفا وبيتا وجاما، والانشطار والتفاعل المتسلسل.',
  'من الذرة إلى النواة',
  ['ابدأ من الأساس: مما تتكون الذرة، وما هي النواة والنظائر، ولماذا تتحلل بعض الأنوية وتطلق إشعاعًا، وكيف يحدث الانشطار والتفاعل المتسلسل.'],
  'Atoms, nuclei and radioactivity | A simple explanation',
  'Protons and neutrons, isotopes, alpha, beta and gamma decay, fission and the chain reaction, explained simply.',
  'The basics of atoms, nuclei, radioactivity and fission.'),
 ('glossary','glossary',
  'المرجع النووي: المصطلحات والمعادلات والكتب',
  'المرجع النووي: مصطلحات الهندسة النووية والإشعاع بالعربي والإنجليزي، مع الثوابت والمعادلات والوحدات والجداول، وأهم الكتب والمصادر الموثوقة في مكان واحد.',
  'قاموس المصطلحات النووية',
  ['مرجع سريع لمصطلحات الهندسة النووية والإشعاع بالعربي والإنجليزي، مع الثوابت الفيزيائية والمعادلات والوحدات، وأهم الكتب الدراسية والمصادر الموثوقة في المجال.'],
  'Nuclear reference: terms, equations and textbooks',
  'Nuclear engineering and radiation terms in Arabic and English, with constants, equations, units and tables.',
  'An Arabic–English reference of nuclear terms, constants and equations.'),
 ('quiz','quiz',
  'اختبار في العلوم النووية مع شهادة',
  'اختبر معلوماتك في العلوم النووية بأسئلة سريعة مع شرح بعد كل إجابة، واحصل على شهادة باسمك عند النجاح.',
  'اختبار العلوم النووية',
  ['أسئلة سريعة في العلوم النووية مع شرح مختصر بعد كل إجابة، وشهادة باسمك عند النجاح.'],
  'Nuclear science quiz with certificate',
  'Quick nuclear science questions with an explanation after each answer, and a certificate when you pass.',
  'A short nuclear science quiz with a certificate.'),
]

src = open('index.html', encoding='utf-8').read()
e = lambda s: html.escape(s, quote=True)

def links(cur):
    out = []
    for p in P:
        if p[0] != cur:
            out.append(f'<a href="/{p[0]}/">{e(p[4])}</a>')
    return ' · '.join(out)

def page(p):
    slug, view, tar, dar, h2, paras, ten, den, pen = p
    url = f'{BASE}/{slug}/'
    s = src
    s = s.replace('<head>', '<head>\n<base href="/">', 1)
    s = re.sub(r'<title>[^<]*</title>', f'<title>{e(tar)} | النووية للجميع</title>', s, 1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(dar)}">', s, 1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(tar)}">', s, 1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(dar)}">', s, 1)
    s = s.replace(f'<meta property="og:url" content="{BASE}/">', f'<meta property="og:url" content="{url}">')
    s = s.replace(f'<link rel="canonical" href="{BASE}/">', f'<link rel="canonical" href="{url}">')
    s = s.replace(f'hreflang="ar" href="{BASE}/"', f'hreflang="ar" href="{url}"').replace(f'hreflang="en" href="{BASE}/"', f'hreflang="en" href="{url}"')
    s = re.sub(r'<script type="application/ld\+json">.*?</script>',
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":%s,"url":"%s","inLanguage":["ar","en"],"description":%s,"isPartOf":{"@type":"WebSite","name":"NE for All | النووية للجميع","url":"%s/"}}</script>'
        % (json(tar), url, json(dar), BASE), s, 1, flags=re.S)
    s = s.replace('</head>', f'<script>window.NE_VIEW={json(view)};</script>\n</head>', 1)
    body = ''.join(f'<p>{e(x)}</p>' for x in paras)
    s = re.sub(r'<main id="app"><noscript>.*?</noscript></main>',
        f'<main id="app"><noscript><h1>{e(tar)}</h1>{body}<p lang="en" dir="ltr">{e(pen)}</p></noscript></main>', s, 1, flags=re.S)
    intro = (f'<section class="seo-intro" aria-label="{e(h2)}"><div class="wrap">'
             f'<h2>{e(h2)}</h2>{body}<p lang="en" dir="ltr">{e(pen)}</p>'
             f'<p class="seo-links">{links(slug)}</p></div></section>\n')
    s = s.replace('<footer id="footer">', intro + '<footer id="footer">', 1)
    return s

import json as _j
json = lambda x: _j.dumps(x, ensure_ascii=False)

for p in P:
    os.makedirs(p[0], exist_ok=True)
    open(f'{p[0]}/index.html', 'w', encoding='utf-8').write(page(p))

today = datetime.date.today().isoformat()
urls = [f'{BASE}/'] + [f'{BASE}/{p[0]}/' for p in P]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    daily = u.endswith('/jobs/') or u.endswith('/news/')
    sm.append(f'<url><loc>{u}</loc><lastmod>{today}</lastmod><changefreq>{"daily" if daily else "weekly"}</changefreq><priority>{"1.0" if u == BASE + "/" else ("0.9" if daily else "0.8")}</priority></url>')
sm.append('</urlset>')
open('sitemap.xml', 'w', encoding='utf-8').write('\n'.join(sm) + '\n')
print('built', len(P), 'pages')
