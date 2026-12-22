/* ===== ABOUT ===== */
(function(A){
const T={
 ar:{tag:'من نحن',title:['قصة ','NE for All'],sub:'مبادرة سعودية هدفها أن تجعل العلوم النووية مفهومة ومتاحة للجميع.',
  me:'عبدالمجيد عبدالله',role:'مؤسس المنصة · طالب هندسة نووية في جامعة الملك عبدالعزيز',
  bio:['أنا عبدالمجيد، طالب هندسة نووية في جامعة الملك عبدالعزيز. لاحظت أن المحتوى النووي بالعربية قليل ومتفرق، فأنشأت NE for All: منصة تشرح العلوم النووية بلغة بسيطة مع محاكيات تفاعلية، وتجمع الوظائف والأخبار النووية في مكان واحد، بالعربية والإنجليزية.'],
  vTitle:'🎯 رؤيتنا',vision:'أن نبني مجتمعًا نوويًا سعوديًا وعالميًا، يجمع المهتمين والطلاب والمختصين، ويكون مرجعًا موثوقًا لكل من يريد أن يفهم العلوم النووية.',
  rev:'تمت مراجعة المحتوى العلمي في المنصة من قبل أعضاء هيئة تدريس في جامعة الملك عبدالعزيز.',mTitle:'رسالتنا',mission:'أن نجعل العلوم النووية مفهومة للجميع بالعربية والإنجليزية، بمحتوى دقيق وتجارب تفاعلية تربط المعرفة بالواقع، وأن نكون مرجعًا موثوقًا يجمع الطلاب والمهتمين والمختصين، ويعرّف الشباب بتخصصات الهندسة النووية ووظائفها وفرصها في المملكة والعالم.',
  valTitle:'💎 قيمنا',vals:[['🔬','الدقة','محتوى علمي مبني على مصادر موثوقة ومذكورة.'],['🧩','التبسيط','نشرح لغير المتخصص دون أن نخلّ بالمعنى العلمي.'],['🤝','الانفتاح','منصة مجانية للجميع، بالعربية والإنجليزية.'],['⚖️','الحياد','نعرض المزايا والتحديات بأمانة، دون تهويل أو تهوين.']],
  offTitle:'ماذا نقدّم؟',offer:[['☢️','محاكيات ثلاثية الأبعاد','للمفاعلات والإشعاع والطوارئ الإشعاعية، مع رحلات إلى داخل مكونات المحطة.'],['📚','محتوى متدرّج','من الذرة إلى الطاقة والسلامة والقصص والتخصصات والمراجع.'],['💬','مساعد ذكي متخصص','يجيب عن أسئلتك النووية في أي وقت.'],['🎓','دليل للطلاب','حاسبات بخطوات الحل، وتعريف بالتخصصات وأماكن التوظيف.']],
  gTitle:'🌱 إلى أين نتجه؟',goals:['بناء مجتمع من الطلاب والمهتمين بالعلوم النووية في المملكة والعالم العربي والعالم.','إضافة محتوى جديد باستمرار: أخبار نووية، ومسارات تعليمية، وشهادات إتمام.','التعاون مع الجامعات والجهات المختصة لدعم الوعي النووي وتأهيل الكوادر.'],
  note:'NE for All مبادرة تعليمية مستقلة، ولا تمثل أي جهة رسمية. المعلومات الرسمية عن البرامج النووية تؤخذ من الجهات المختصة المذكورة في قسم المراجع. جميع الصور والحقوق محفوظة لأصحابها.',
  join:'شارك معنا',joinT:'إذا كنت طالبًا أو مختصًا أو مهتمًا وتريد المساهمة في المحتوى أو المراجعة أو التطوير، فنحن نرحب بك.',cT:'تواصل معنا',cP:'للتواصل والملاحظات والاقتراحات:',cB:'راسلنا بالبريد'},
 en:{tag:'About us',title:['The story of ','NE for All'],sub:'A Saudi initiative making nuclear science understandable and accessible to everyone.',
  me:'Abdulmajeed Abdullah',role:'Founder · Nuclear Engineering student at King Abdulaziz University',
  bio:['I’m Abdulmajeed, a Nuclear Engineering student at King Abdulaziz University. I noticed that nuclear content in Arabic is scarce and scattered, so I built NE for All: a platform that explains nuclear science in simple language with interactive simulators, and brings nuclear jobs and news together in one place, in Arabic and English.'],
  vTitle:'🎯 Our vision',vision:'To build a Saudi and global nuclear community that brings together learners, students and professionals, and to become a trusted reference for anyone who wants to understand nuclear science.',
  rev:'The scientific content of the platform has been reviewed by faculty members at King Abdulaziz University.',mTitle:'Our mission',mission:'To make nuclear science understandable for everyone in Arabic and English, through accurate content and interactive experiences that connect knowledge to reality; to be a trusted reference that brings students, learners and professionals together; and to introduce young people to nuclear engineering, its jobs and its opportunities in Saudi Arabia and worldwide.',
  valTitle:'💎 Our values',vals:[['🔬','Accuracy','Scientific content built on trusted, cited sources.'],['🧩','Simplicity','Explaining for non-specialists without losing scientific meaning.'],['🤝','Openness','A free platform for everyone, in Arabic and English.'],['⚖️','Balance','Presenting benefits and challenges honestly, without exaggeration.']],
  offTitle:'What we offer',offer:[['☢️','3D simulators','Reactors, radiation and radiological emergencies, with trips inside plant components.'],['📚','Structured content','From the atom to energy, safety, stories, careers and references.'],['💬','Specialized AI assistant','Answers your nuclear questions any time.'],['🎓','A guide for students','Step-by-step calculators, specialties and where to work.']],
  gTitle:'🌱 Where we are heading',goals:['Building a community of students and enthusiasts in Saudi Arabia, the Arab world and beyond.','Adding new content continuously: nuclear news, learning paths and completion certificates.','Partnering with universities and relevant bodies to support nuclear awareness and talent development.'],
  note:'NE for All is an independent educational initiative and does not represent any official body. Official information about nuclear programs comes from the authorities listed in the References section. All images and rights belong to their respective owners.',
  join:'Get involved',joinT:'If you are a student, professional or enthusiast and want to contribute content, reviews or development, you are welcome.',cT:'Contact us',cP:'For contact, feedback and suggestions:',cB:'Email us'}};
A.V.about={html(C){const t=T[A.LANG];
 return `<section><div class="wrap">${A.sh(t.tag,t.title,t.sub)}
 <div class="panel about-hero about-noav"><div><h3 style="font-size:1.45rem">${t.me}</h3><p style="color:var(--txt);font-weight:700;margin-bottom:10px">${t.role}</p>${t.bio.map(p=>`<p style="color:var(--mut);margin-bottom:8px">${p}</p>`).join('')}</div></div>
 <div class="card" style="margin-top:18px"><h3>${t.mTitle}</h3><p>${t.mission}</p></div>
 <p class="about-rev">✓ ${t.rev}</p>
 ${A.sh('',t.offTitle,'','margin-top:46px')}<div class="grid">${t.offer.map(v=>A.card('',v[1],'',v[2])).join('')}</div>
 <div class="card contact" id="contact" style="margin-top:18px;text-align:center"><h3>${t.cT}</h3><p>${t.cP}</p><p class="mail" dir="ltr">ne4all.sa@gmail.com</p><a class="btn pri" href="mailto:ne4all.sa@gmail.com?subject=NE%20for%20All">${t.cB}</a></div>
 <p class="note">${t.note}</p></div></section>`;}};
})(APP);
