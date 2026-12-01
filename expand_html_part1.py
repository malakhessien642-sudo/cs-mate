# -*- coding: utf-8 -*-
# Expanded content for HTML lessons 1-8 (applied by array order)
UPDATES = [
{
  "explanation": {
    "ar": "HTML (HyperText Markup Language) هي لغة بناء صفحات الويب: كل صفحة على الإنترنت مهما تعقدت تبدأ هيكلها بها. ليست لغة برمجة بل لغة توصيف: نستخدم الوسوم (tags) لنخبر المتصفح ما هو كل جزء: هذا عنوان، وهذه فقرة، وهذا رابط. الوسم يُكتب بين علامتي < > ومعظم الوسوم تأتي أزواجًا: وسم فتح مثل <p> ووسم غلق بشرطة مائلة </p> وبينهما المحتوى. بنية أي صفحة ثابتة: <!DOCTYPE html> للإعلان عن النوع، ثم <html> الجذر، وبداخله <head> للمعلومات غير الظاهرة مثل العنوان والترميز، و<body> لكل ما يراه الزائر. أنشئ ملفًا بامتداد .html وافتحه بأي متصفح وسترى نتيجتك فورًا دون أي تثبيت.",
    "en": "HTML (HyperText Markup Language) is the language for building web pages: every page on the internet, however complex, starts its structure with it. It is not a programming language but a markup language: we use tags to tell the browser what each part is: this is a heading, this a paragraph, this a link. A tag is written between < >, and most tags come in pairs: an opening tag like <p>, a closing one with a slash </p>, and the content between them. Every page's structure is fixed: <!DOCTYPE html> declares the type, then the <html> root, holding <head> for invisible information like the title and encoding, and <body> for everything the visitor sees. Create a file with the .html extension and open it in any browser to see your result instantly, with nothing to install."
  },
  "code": """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <title>صفحتي الأولى</title>
</head>
<body>
  <h1>أهلًا بالعالم!</h1>
  <p>هذه أول صفحة HTML أبنيها بنفسي.</p>
</body>
</html>""",
  "codeExplanation": {
    "ar": [
      "<!DOCTYPE html> سطر إلزامي في البداية يخبر المتصفح أن هذه صفحة HTML5 حديثة.",
      "lang=\"ar\" dir=\"rtl\" يجعلان الصفحة عربية الاتجاه من اليمين لليسار.",
      "<head> يحمل بيانات عن الصفحة لا تظهر فيها: الترميز والعنوان والروابط الخارجية.",
      "<meta charset=\"UTF-8\"> ضروري لعرض الحروف العربية بشكل صحيح بلا رموز مشوهة.",
      "<title> يظهر في تبويب المتصفح ونتائج البحث، وليس داخل الصفحة نفسها.",
      "<body> يحوي كل المحتوى المرئي: العناوين والفقرات والصور والروابط.",
      "وسم <h1> لأكبر عنوان في الصفحة، و<p> لفقرة نصية عادية.",
      "احفظ الملف باسم index.html وافتحه بالمتصفح لترى النتيجة، وكل تعديل يحتاج تحديث الصفحة (F5)."
    ],
    "en": [
      "<!DOCTYPE html> is a mandatory first line telling the browser this is a modern HTML5 page.",
      "lang=\"ar\" dir=\"rtl\" makes the page Arabic with right-to-left direction.",
      "<head> carries data about the page that does not appear in it: encoding, title, and external links.",
      "<meta charset=\"UTF-8\"> is essential for displaying Arabic letters correctly without garbled symbols.",
      "<title> shows in the browser tab and search results, not inside the page itself.",
      "<body> holds all visible content: headings, paragraphs, images, and links.",
      "The <h1> tag is the page's biggest heading, and <p> is a regular text paragraph.",
      "Save the file as index.html and open it in the browser to see the result; every edit needs a page refresh (F5)."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان وسم الغلق </p> فيعرض المتصفح المحتوى بشكل غير متوقع.",
      "كتابة المحتوى المرئي داخل <head> بدل <body> فلا يظهر.",
      "نسيان charset=\"UTF-8\" فتظهر الحروف العربية رموزًا غريبة.",
      "حفظ الملف بامتداد .txt بدل .html فيفتحه المتصفح كنص خام.",
      "الخلط بين <title> في الرأس و<h1> في الجسم؛ الأول للتبويب والثاني للصفحة."
    ],
    "en": [
      "Forgetting the closing tag </p>, so the browser renders the content unexpectedly.",
      "Writing visible content inside <head> instead of <body>, so it never shows.",
      "Forgetting charset=\"UTF-8\", so Arabic letters appear as strange symbols.",
      "Saving the file with a .txt extension instead of .html, so the browser opens it as raw text.",
      "Mixing up <title> in the head with <h1> in the body; the first is for the tab, the second for the page."
    ]
  },
  "exercise": {
    "ar": "أنشئ ملف index.html بالبنية الكاملة، واكتب فيه عنوانًا رئيسيًا باسمك وفقرتين: الأولى عنك والثانية عن هدفك من تعلم تطوير الويب. افتحه بالمتصفح وتأكد أن عنوان التبويب يظهر كما كتبته في <title>.",
    "en": "Create an index.html file with the full structure, writing a main heading with your name and two paragraphs: one about you and one about your goal for learning web development. Open it in the browser and make sure the tab title shows what you wrote in <title>."
  },
  "summary": {
    "ar": "HTML لغة توصيف تبني هيكل الصفحة بوسوم متزاوجة، وبنيتها الثابتة: DOCTYPE ثم html وبداخله head للمعلومات وbody للمحتوى. ملف .html ومتصفح هما كل ما تحتاجه للبدء.",
    "en": "HTML is a markup language that builds the page structure with paired tags, and its fixed structure is DOCTYPE, then html holding head for information and body for content. A .html file and a browser are all you need to start."
  }
},
{
  "explanation": {
    "ar": "العناوين والفقرات أساس أي محتوى نصي. للعناوين ستة مستويات من <h1> الأكبر والأهم إلى <h6> الأصغر، ولها معنى هرمي: <h1> واحد رئيسي للصفحة، وتحته <h2> للأقسام، وتحته <h3> للأقسام الفرعية، وهكذا. هذا الترتيب ليس شكليًا: محركات البحث وقارئات الشاشة تعتمد عليه لفهم بنية صفحتك، فلا تختر مستوى العنوان لحجمه بل لموقعه في الهرم (الحجم يتغير بـ CSS لاحقًا). الفقرات <p> تحمل النصوص العادية ويضيف المتصفح مسافة فوق وتحت كل منها تلقائيًا. وللفصل البصري بين أقسام المحتوى يوجد <hr> لخط أفقي، و<br> لكسر السطر داخل الفقرة الواحدة.",
    "en": "Headings and paragraphs are the foundation of any text content. Headings have six levels from the biggest and most important <h1> to the smallest <h6>, and they carry a hierarchical meaning: one main <h1> for the page, <h2> for sections under it, <h3> for subsections, and so on. This order is not cosmetic: search engines and screen readers rely on it to understand your page's structure, so do not pick a heading level for its size but for its place in the hierarchy (size changes with CSS later). Paragraphs <p> hold regular text, and the browser adds space above and below each automatically. For visual separation between content sections there is <hr> for a horizontal line, and <br> for a line break inside one paragraph."
  },
  "code": """<h1>مدونتي عن البرمجة</h1>

<h2>لماذا أتعلم البرمجة؟</h2>
<p>البرمجة مهارة المستقبل، وتفتح أبوابًا
كثيرة في سوق العمل.</p>

<h2>ماذا أتعلم الآن؟</h2>
<h3>أساسيات HTML</h3>
<p>كل صفحة ويب تبدأ بـ HTML.</p>
<h3>تنسيق CSS</h3>
<p>CSS تجعل الصفحة جميلة.</p>

<hr>

<p>كتبت هذه المدونة بحب<br>في عام 2026</p>""",
  "codeExplanation": {
    "ar": [
      "<h1> مرة واحدة للصفحة غالبًا: عنوانها الرئيسي الذي يصف محتواها كله.",
      "<h2> لأقسام الصفحة الكبرى، وكل قسم يمكن أن يحوي <h3> لأجزائه.",
      "تخطي المستويات (من h1 لـ h4 مباشرة) يربك قارئات الشاشة فتجنبه.",
      "الأسطر الجديدة في الملف لا تظهر في المتصفح: المتصفح يدمجها كمسافات.",
      "<br> وسماً مفردًا بلا غلق يكسر السطر داخل الفقرة نفسها.",
      "<hr> أيضًا وسم مفرد يرسم خطًا أفقيًا فاصلًا بين الأقسام.",
      "المسافة حول الفقرات افتراضية من المتصفح ويمكن تعديلها لاحقًا بـ CSS."
    ],
    "en": [
      "<h1> usually appears once per page: its main heading describing all its content.",
      "<h2> marks the page's big sections, and each section can hold <h3> for its parts.",
      "Skipping levels (h1 straight to h4) confuses screen readers, so avoid it.",
      "New lines in the file do not show in the browser: it merges them as spaces.",
      "<br> is a single tag with no closing that breaks the line inside the same paragraph.",
      "<hr> is also a single tag drawing a horizontal divider between sections.",
      "The space around paragraphs is the browser's default and can be changed later with CSS."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام أكثر من <h1> للصفحة الواحدة أو اختيار المستوى لحجم الخط لا للبنية.",
      "كتابة أسطر جديدة في الملف وتوقع ظهورها؛ استخدم <br> أو فقرات متعددة.",
      "نسيان شرطة الغلق فيكتب <h1> و</h1> خطأ كـ <h1> و<h1>.",
      "استخدام <br> المتكررة لصنع مسافات بين الأقسام؛ هذا عمل CSS.",
      "تداخل الوسوم بترتيب خاطئ مثل <h2><p></h2></p>."
    ],
    "en": [
      "Using more than one <h1> per page, or picking the level for font size instead of structure.",
      "Writing new lines in the file and expecting them to show; use <br> or multiple paragraphs.",
      "Forgetting the closing slash, writing <h1> and ending with <h1> instead of </h1>.",
      "Using repeated <br> tags to space sections apart; that is CSS's job.",
      "Nesting tags in the wrong order like <h2><p></h2></p>."
    ]
  },
  "exercise": {
    "ar": "ابنِ صفحة \"يومياتي\" بهيكل صحيح: <h1> بعنوان الصفحة، وثلاثة أقسام <h2> (صباحي، ظهري، مسائي) وتحت كل قسم <h3> أو اثنين وفقرة قصيرة. افصل بين الأقسام بـ <hr> واختم بفقرة توقيع فيها <br> بين اسمك والتاريخ.",
    "en": "Build a \"My Diary\" page with proper structure: an <h1> page title, three <h2> sections (morning, afternoon, evening) each with one or two <h3> and a short paragraph. Separate the sections with <hr> and close with a signature paragraph using <br> between your name and the date."
  },
  "summary": {
    "ar": "العناوين h1 إلى h6 هرم معنوي تفهمه محركات البحث، والفقرات p للنصوص، و<br> يكسر السطر و<hr> يفصل الأقسام. اختر مستوى العنوان لموقعه في البنية لا لحجمه.",
    "en": "Headings h1 to h6 are a semantic hierarchy that search engines understand, paragraphs p hold text, <br> breaks a line, and <hr> separates sections. Pick a heading level for its structural place, not its size."
  }
},
{
  "explanation": {
    "ar": "الروابط هي روح الويب: بها تتصل الصفحات بعضها ببعض. وسم الرابط هو <a> وخاصيته الأهم href التي تحمل وجهة الرابط: صفحة أخرى من موقعك مثل about.html، أو موقع خارجي بعنوانه الكامل مثل https://example.com. النص الذي بين الفتح والغلق هو ما يراه المستخدم وينقره، فاجعله وصفيًا (\"اقرأ دليل البداية\" أفضل من \"اضغط هنا\"). ولتفتح الرابط في تبويب جديد أضف target=\"_blank\" مع rel=\"noopener\" للأمان. والروابط لا تنقل للصفحات فقط: mailto: يفتح برنامج البريد، وtel: يبدأ مكالمة على الموبايل، والرابط لمعرف داخل الصفحة #section ينزل الزائر لقسم معين.",
    "en": "Links are the soul of the web: they connect pages to each other. The link tag is <a>, and its key attribute is href, holding the link's destination: another page of your site like about.html, or an external site with its full address like https://example.com. The text between the opening and closing tags is what the user sees and clicks, so make it descriptive (\"Read the starter guide\" beats \"click here\"). To open the link in a new tab add target=\"_blank\" with rel=\"noopener\" for security. Links do more than reach pages: mailto: opens the mail app, tel: starts a call on phones, and a link to an in-page id like #section scrolls the visitor to a specific section."
  },
  "code": """<!-- رابط لموقع خارجي -->
<a href="https://developer.mozilla.org">توثيق MDN</a>

<!-- رابط لصفحة أخرى في موقعك -->
<a href="about.html">من أنا</a>

<!-- تبويب جديد -->
<a href="https://github.com" target="_blank" rel="noopener">حسابي على GitHub</a>

<!-- بريد وهاتف -->
<a href="mailto:hello@example.com">راسلني</a>
<a href="tel:+201000000000">اتصل بي</a>

<!-- رابط لقسم داخل الصفحة -->
<a href="#skills">مهاراتي</a>
<!-- ... ثم في مكان آخر: -->
<h2 id="skills">مهاراتي</h2>""",
  "codeExplanation": {
    "ar": [
      "<!-- ... --> تعليق HTML لا يظهر في الصفحة، نستخدمه لشرح الكود.",
      "href تحمل الوجهة، وهي اختصار hypertext reference.",
      "الروابط الخارجية تحتاج العنوان الكامل بـ https:// وإلا فسّرها المتصفح كصفحة داخلية.",
      "target=\"_blank\" يفتح التبويب الجديد، وrel=\"noopener\" يمنع الصفحة الجديدة من التحكم في صفحتك.",
      "mailto: تفتح برنامج البريد مع عنوان جاهز، وtel: تبدأ اتصالًا على الهواتف.",
      "href=\"#skills\" تنزل لأي عنصر يحمل id=\"skills\" في نفس الصفحة.",
      "نص الرابط الوصفي يفيد الزائر ومحركات البحث وقارئات الشاشة معًا."
    ],
    "en": [
      "<!-- ... --> is an HTML comment that does not appear on the page; we use it to explain code.",
      "href holds the destination, short for hypertext reference.",
      "External links need the full address with https://, otherwise the browser treats them as internal pages.",
      "target=\"_blank\" opens the new tab, and rel=\"noopener\" stops the new page from controlling yours.",
      "mailto: opens the mail app with a ready address, and tel: starts a call on phones.",
      "href=\"#skills\" scrolls to any element carrying id=\"skills\" on the same page.",
      "Descriptive link text helps visitors, search engines, and screen readers alike."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان https:// في الروابط الخارجية فيبحث المتصفح عن صفحة داخلية غير موجودة.",
      "استخدام \"اضغط هنا\" كنص رابط؛ اجعل النص يصف الوجهة.",
      "نسيان إغلاق وسم <a> فيتحول كل ما بعده لرابط.",
      "target=\"_blank\" بلا rel=\"noopener\" وهي ثغرة أمنية معروفة.",
      "كتابة مسار صفحة داخلية بحرف كبير مختلف عن اسم الملف الفعلي؛ كثير من الخوادم حساسة لحالة الأحرف."
    ],
    "en": [
      "Forgetting https:// in external links, so the browser looks for a missing internal page.",
      "Using \"click here\" as link text; make the text describe the destination.",
      "Forgetting to close the <a> tag, turning everything after it into a link.",
      "target=\"_blank\" without rel=\"noopener\", a known security hole.",
      "Writing an internal page path with different capitalization than the actual file; many servers are case-sensitive."
    ]
  },
  "exercise": {
    "ar": "أضف لصفحتك الشخصية قسم \"تواصل معي\" فيه: رابط لحسابك على GitHub يفتح في تبويب جديد، ورابط بريد إلكتروني، ورابط هاتف. ثم أضف في أعلى الصفحة قائمة تنقل بثلاثة روابط داخلية تنزل لثلاثة أقسام لكل منها id.",
    "en": "Add a \"Contact me\" section to your personal page with: a GitHub link opening in a new tab, an email link, and a phone link. Then add a navigation list at the top with three internal links scrolling to three sections, each with an id."
  },
  "summary": {
    "ar": "وسم <a> مع href يصنع الروابط للصفحات الداخلية والخارجية، ونص الرابط يجب أن يصف وجهته. target=\"_blank\" للتبويب الجديد مع rel=\"noopener\"، وmailto: وtel: والروابط الداخلية #id توسع استخدامات الروابط.",
    "en": "The <a> tag with href makes links to internal and external pages, and link text should describe its destination. target=\"_blank\" with rel=\"noopener\" opens new tabs safely, while mailto:, tel:, and internal #id links widen what links can do."
  }
},
{
  "explanation": {
    "ar": "الصور تضاف بوسم <img> وهو وسم مفرد بلا غلق، وأهم خاصيتين فيه: src لمسار الصورة وalt لنص بديل يصفها. src تقبل صورة من موقعك مثل images/photo.jpg أو رابطًا خارجيًا كاملًا. أما alt فليست اختيارية أخلاقيًا: قارئات الشاشة تقرأها للمكفوفين، وتظهر عند فشل تحميل الصورة، وتساعد محركات البحث على فهم المحتوى. اكتب وصفًا حقيقيًا (\"طالبة تكتب كودًا على لابتوب\") وليس اسم الملف. ويمكن التحكم في الأبعاد بخاصيتي width وheight بالبكسل، لكن الأفضل ترك أحدهما ليحافظ على النسبة. وللصور القابلة للنقر ضع <img> داخل وسم <a>.",
    "en": "Images are added with the <img> tag, a single tag with no closing, and its two most important attributes are src for the image path and alt for alternative text describing it. src accepts an image from your site like images/photo.jpg or a full external link. alt is not morally optional: screen readers read it aloud to blind users, it shows when the image fails to load, and it helps search engines understand the content. Write a real description (\"a student writing code on a laptop\"), not the file name. You can control dimensions with the width and height attributes in pixels, but it is better to set only one so the ratio is preserved. For a clickable image, place <img> inside an <a> tag."
  },
  "code": """<!-- صورة من مجلد داخل موقعك -->
<img src="images/profile.jpg" alt="صورة شخصية لملك">

<!-- صورة خارجية مع أبعاد -->
<img src="https://picsum.photos/400/200"
     alt="منظر طبيعي عشوائي"
     width="400">

<!-- صورة قابلة للنقر -->
<a href="https://github.com" target="_blank" rel="noopener">
  <img src="images/github-logo.png" alt="شعار GitHub">
</a>

<!-- صورة بنص بديل سيئ (تجنب هذا) -->
<img src="photo.png" alt="photo.png">""",
  "codeExplanation": {
    "ar": [
      "<img> وسم مفرد: لا يوجد </img>، وكل شيء في الخصائص.",
      "src=\"images/profile.jpg\" مسار نسبي: يبدأ من مكان ملف الصفحة نفسه.",
      "alt يُقرأ بصوت عالٍ لمن لا يرى الصورة، ويظهر مكانها إن فشل تحميلها.",
      "كتابة width فقط تجعل المتصفح يحسب height تلقائيًا محافظًا على النسبة الأصلية.",
      "وضع <img> داخل <a> يجعل الصورة كلها رابطًا قابلًا للنقر.",
      "المثال الأخير alt سيئ: اسم الملف لا يصف شيئًا لمن لا يرى الصورة.",
      "الصور الكبيرة تبطئ الصفحة؛ اضغطها قبل الرفع وأبعادها الحقيقية قريبة من المعروضة."
    ],
    "en": [
      "<img> is a single tag: there is no </img>; everything lives in attributes.",
      "src=\"images/profile.jpg\" is a relative path: it starts from the page file's own location.",
      "alt is read aloud for those who cannot see the image, and shows in its place if loading fails.",
      "Setting width alone makes the browser compute height automatically, preserving the original ratio.",
      "Placing <img> inside <a> makes the whole image a clickable link.",
      "The last example has bad alt: a file name describes nothing to someone who cannot see the image.",
      "Large images slow the page; compress them before uploading and keep their real size close to the displayed one."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان alt تمامًا فتفقد الصفحة وصوليتها ويظهر مربع مكسور بلا معنى.",
      "كتابة مسار خاطئ لمجلد الصور فيظهر أيقونة صورة مكسورة.",
      "تحديد width وheight معًا بنسب مختلفة فتتشوه الصورة.",
      "استخدام صور ضخمة الحجم فيبطئ تحميل الصفحة خاصة على بيانات الهاتف.",
      "نهاية الوسم بـ </img> وهي غير موجودة في HTML."
    ],
    "en": [
      "Skipping alt entirely, losing accessibility and showing a meaningless broken box.",
      "Writing a wrong image folder path, showing a broken image icon.",
      "Setting width and height together with mismatched ratios, distorting the image.",
      "Using huge image files that slow page loading, especially on mobile data.",
      "Ending the tag with </img>, which does not exist in HTML."
    ]
  },
  "exercise": {
    "ar": "أضف لصفحتك ثلاث صور: صورة شخصية من مجلد images بنص بديل وصفي، وصورة خارجية من picsum.photos بعرض 300 فقط، وصورة شعار تنقل لموقع خارجي عند النقر عليها. جرّب حذف src مؤقتًا ولاحظ ظهور نص alt.",
    "en": "Add three images to your page: a personal photo from an images folder with descriptive alt text, an external image from picsum.photos with only width 300 set, and a logo image that takes visitors to an external site when clicked. Temporarily delete src and notice the alt text appearing."
  },
  "summary": {
    "ar": "<img> وسم مفرد يعرض الصور بـ src للمسار وalt للوصف البديل الضروري للوصولية. حدد بُعدًا واحدًا للحفاظ على النسبة، وضع الصورة داخل <a> لتصبح رابطًا.",
    "en": "<img> is a single tag displaying images with src for the path and alt for the essential alternative description. Set one dimension to preserve the ratio, and wrap the image in <a> to make it a link."
  }
},
{
  "explanation": {
    "ar": "القوائم تنظم المحتوى المتشابه: خطوات، عناصر، نقاط. نوعان أساسيان: <ul> (unordered) قائمة نقطية لا يهم ترتيبها مثل قائمة تسوق، و<ol> (ordered) قائمة مرقمة يهمها الترتيب مثل خطوات وصفة. وداخل كليهما كل عنصر يلف بوسم <li> (list item). يمكن تداخل القوائم: قائمة داخل عنصر من قائمة أخرى لصنع مستويات فرعية. ولقائمة <ol> خصائص مفيدة: type تغير نمط الترقيم (a أو i أو 1)، وstart تبدأ العد من رقم معين، وreversed تعكسه. ويوجد نوع ثالث أقل شهرة: <dl> قوائم الوصف التي تربط مصطلحًا <dt> بتعريفه <dd>، مثالية للقواميس والأسئلة الشائعة.",
    "en": "Lists organize similar content: steps, items, points. Two basic types: <ul> (unordered), a bulleted list whose order does not matter, like a shopping list, and <ol> (ordered), a numbered list whose order matters, like recipe steps. Inside both, every item is wrapped in an <li> (list item) tag. Lists can nest: a list inside another list's item makes sub-levels. <ol> has useful attributes: type changes the numbering style (a, i, or 1), start begins counting from a given number, and reversed flips it. There is a third lesser-known type: <dl> description lists pairing a term <dt> with its definition <dd>, perfect for glossaries and FAQs."
  },
  "code": """<!-- قائمة نقطية -->
<h2>مشتريات الأسبوع</h2>
<ul>
  <li>خبز</li>
  <li>جبنة</li>
  <li>فاكهة</li>
</ul>

<!-- قائمة مرقمة -->
<h2>خطوات إنشاء صفحة</h2>
<ol>
  <li>أنشئ ملف index.html</li>
  <li>اكتب البنية الأساسية
    <ul>
      <li>وسم head</li>
      <li>وسم body</li>
    </ul>
  </li>
  <li>افتح الملف بالمتصفح</li>
</ol>

<!-- ترقيم بحروف يبدأ من 3 -->
<ol type="a" start="3">
  <li>العنصر c</li>
  <li>العنصر d</li>
</ol>

<!-- قائمة وصف -->
<dl>
  <dt>HTML</dt>
  <dd>لغة هيكلة صفحات الويب</dd>
  <dt>CSS</dt>
  <dd>لغة تنسيق صفحات الويب</dd>
</dl>""",
  "codeExplanation": {
    "ar": [
      "<ul> و<ol> غلافان، والمحتوى الفعلي كله داخل عناصر <li>.",
      "المتصفح يرسم النقاط للأولى والأرقام للثانية تلقائيًا.",
      "القائمة المتداخلة توضع كاملة داخل <li> الأب قبل غلقه.",
      "type=\"a\" يرقم بأحرف إنجليزية وtype=\"i\" بأرقام رومانية صغيرة.",
      "start=\"3\" يبدأ العد من العنصر الثالث فيظهر c ثم d مع type=\"a\".",
      "<dl> بلا نقاط ولا أرقام: مصطلح <dt> متبوع بتعريفه <dd> بإزاحة بصرية.",
      "القوائم النقطية هي الأساس المعتاد لقوائم التنقل في المواقع مع CSS لاحقًا."
    ],
    "en": [
      "<ul> and <ol> are wrappers; all actual content lives inside <li> items.",
      "The browser draws bullets for the first and numbers for the second automatically.",
      "A nested list goes entirely inside the parent <li> before it closes.",
      "type=\"a\" numbers with English letters and type=\"i\" with small Roman numerals.",
      "start=\"3\" begins counting at the third item, showing c then d with type=\"a\".",
      "<dl> has neither bullets nor numbers: a term <dt> followed by its definition <dd> with a visual offset.",
      "Bulleted lists are the usual foundation of site navigation menus with CSS later."
    ]
  },
  "commonMistakes": {
    "ar": [
      "وضع نص مباشرة داخل <ul> دون <li>؛ كل عنصر يجب أن يكون <li>.",
      "نسيان غلق <li> فيمتد العنصر ويبتلع ما بعده.",
      "وضع القائمة المتداخلة خارج <li> الأب فيصبح الهيكل غير صالح.",
      "استخدام <ol> لمحتوى لا يهم ترتيبه فقط لأنك تريد أرقامًا؛ المعنى أهم من الشكل.",
      "الخلط بين <dt> و<dd> في قوائم الوصف."
    ],
    "en": [
      "Placing text directly inside <ul> without <li>; every item must be an <li>.",
      "Forgetting to close <li>, so the item stretches and swallows what follows.",
      "Placing the nested list outside the parent <li>, making the structure invalid.",
      "Using <ol> for content whose order does not matter just for the numbers; meaning beats appearance.",
      "Mixing up <dt> and <dd> in description lists."
    ]
  },
  "exercise": {
    "ar": "أنشئ قسمين في صفحتك: الأول \"أهدافي هذا العام\" كقائمة نقطية بخمسة أهداف، والثاني \"خطتي الأسبوعية\" كقائمة مرقمة بخطوات مرتبة. أضف داخل أحد الأهداف قائمة فرعية من نقطتين، واختم بقائمة وصف <dl> تعرّف فيها ثلاثة مصطلحات برمجية تعلمتها.",
    "en": "Create two sections on your page: \"My goals this year\" as a bulleted list of five goals, and \"My weekly plan\" as a numbered list of ordered steps. Add a two-point sub-list inside one goal, and close with a <dl> description list defining three programming terms you have learned."
  },
  "summary": {
    "ar": "<ul> للقوائم النقطية و<ol> للمرقمة و<li> لكل عنصر، مع تداخل ممكن داخل العناصر. خصائص type وstart تتحكم في الترقيم، و<dl> تربط المصطلحات بتعريفاتها.",
    "en": "<ul> makes bulleted lists, <ol> numbered ones, and <li> each item, with nesting allowed inside items. The type and start attributes control numbering, and <dl> pairs terms with definitions."
  }
},
{
  "explanation": {
    "ar": "الجداول تعرض البيانات المترابطة في صفوف وأعمدة: درجات طلاب، أسعار منتجات، مواعيد. البنية تبدأ بوسم <table>، وبداخله كل صف <tr> (table row)، وداخل الصف خلايا <td> (table data). ولخلايا العناوين في الصف الأول نستخدم <th> (table header) فتظهر عريضة وتفهمها قارئات الشاشة كعناوين. ولتنظيم أفضل نقسم الجدول لـ <thead> لرأسه و<tbody> لجسمه و<tfoot> لذيله كصفوف الإجمالي. ولدمج الخلايا: colspan تمدد الخلية أفقيًا على أعمدة، وrowspan رأسيًا على صفوف. الجداول للبيانات الجدولية فقط: استخدامها القديم لتخطيط الصفحات انتهى وحل محله CSS.",
    "en": "Tables display related data in rows and columns: student grades, product prices, schedules. The structure starts with a <table> tag holding one <tr> (table row) per row, and inside each row <td> (table data) cells. For header cells in the first row we use <th> (table header), which renders bold and tells screen readers these are headings. For better organization we split the table into <thead> for its head, <tbody> for its body, and <tfoot> for its tail like total rows. To merge cells: colspan stretches a cell horizontally across columns, and rowspan vertically across rows. Tables are for tabular data only: their old use for page layout is over, replaced by CSS."
  },
  "code": """<table border="1">
  <thead>
    <tr>
      <th>الاسم</th>
      <th>المادة</th>
      <th>الدرجة</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>ملك</td>
      <td>برمجة</td>
      <td>95</td>
    </tr>
    <tr>
      <td>عمر</td>
      <td>برمجة</td>
      <td>88</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <td colspan="2">المتوسط</td>
      <td>91.5</td>
    </tr>
  </tfoot>
</table>

<!-- خلية تمتد على صفين -->
<table border="1">
  <tr>
    <th>اليوم</th><th>الحصة</th>
  </tr>
  <tr>
    <td rowspan="2">الأحد</td><td>رياضيات</td>
  </tr>
  <tr>
    <td>علوم</td>
  </tr>
</table>""",
  "codeExplanation": {
    "ar": [
      "<table> الغلاف، ولا محتوى يظهر إلا داخل خلايا <td> أو <th>.",
      "كل <tr> صف أفقي جديد، وعدد خلاياه يجب أن يطابق باقي الصفوف.",
      "<th> تظهر عريضة ومتوسطة تلقائيًا وتحمل معنى \"عنوان عمود أو صف\".",
      "border=\"1\" يرسم إطارًا للتجربة فقط؛ التنسيق الحقيقي يكون بـ CSS.",
      "colspan=\"2\" تجعل خلية المتوسط تمتد على عمودين فيتساوى عدد الخلايا.",
      "rowspan=\"2\" تجعل خلية الأحد تمتد رأسيًا فلا نكررها في الصف الثاني.",
      "تقسيم thead وtbody وtfoot يسهل التنسيق والقراءة الآلية للجدول."
    ],
    "en": [
      "<table> is the wrapper, and no content shows except inside <td> or <th> cells.",
      "Each <tr> is a new horizontal row, and its cell count must match the other rows.",
      "<th> renders bold and centered by default and carries the meaning \"column or row heading\".",
      "border=\"1\" draws a frame for experimenting only; real styling happens with CSS.",
      "colspan=\"2\" makes the average cell stretch across two columns, keeping cell counts equal.",
      "rowspan=\"2\" makes the Sunday cell stretch vertically, so it is not repeated in the second row.",
      "Splitting thead, tbody, and tfoot eases styling and machine reading of the table."
    ]
  },
  "commonMistakes": {
    "ar": [
      "اختلاف عدد الخلايا بين الصفوف فيتكسر شكل الجدول.",
      "نسيان حساب colspan عند الدمج فتزيد خلية عن الحد.",
      "وضع نص مباشرة داخل <table> أو <tr> دون خلية.",
      "استخدام الجداول لتخطيط الصفحة كله؛ هذا أسلوب قديم مرفوض.",
      "نسيان <th> للعناوين فتفقد الجدول معناه لقارئات الشاشة."
    ],
    "en": [
      "Different cell counts between rows, breaking the table's shape.",
      "Forgetting to count colspan when merging, adding an extra cell beyond the limit.",
      "Placing text directly inside <table> or <tr> without a cell.",
      "Using tables to lay out the whole page; that is an outdated, rejected approach.",
      "Forgetting <th> for headings, stripping the table of meaning for screen readers."
    ]
  },
  "exercise": {
    "ar": "ابنِ جدول \"جدولي الدراسي\" بخمسة أيام وثلاث مواد لكل يوم، مع صف عناوين <th> وذيل <tfoot> يعرض عدد الحصص الأسبوعية مدمجًا على عمودين بـ colspan. ثم اجعل يوم السبت خلية rowspan على صفين لحصتين متتاليتين.",
    "en": "Build a \"My Study Schedule\" table with five days and three subjects per day, with a <th> header row and a <tfoot> showing the weekly session count merged across two columns with colspan. Then make Saturday a rowspan cell over two rows for two consecutive sessions."
  },
  "summary": {
    "ar": "الجداول تُبنى بـ table وصفوف tr وخلايا td وعناوين th، وتنظَّم بـ thead وtbody وtfoot. colspan وrowspan يدمجان الخلايا، والجداول للبيانات فقط لا للتخطيط.",
    "en": "Tables are built with table, tr rows, td cells, and th headings, organized by thead, tbody, and tfoot. colspan and rowspan merge cells, and tables are for data, not layout."
  }
},
{
  "explanation": {
    "ar": "النماذج (forms) هي طريقة صفحتك لاستقبال بيانات الزائر: تسجيل دخول، بحث، رسالة تواصل. الغلاف <form> يجمع الحقول، وأهم وسومها: <input> وسم مفرد يتغير شكله بخاصية type: نص عادي text، وبريد email يتحقق تلقائيًا من الصيغة، وكلمة سر password تخفي الكتابة، ورقم number، وتاريخ date، وخيار واحد radio، واختيارات متعددة checkbox، وإرسال submit. ولكل حقل <label> مرتبطة به تصفه: ربطها بـ for يطابق id الحقل يجعل النقر على النص يفعل الحقل ويسهل الوصولية. والخاصية placeholder لتلميح داخلي، وrequired لمنع الإرسال فارغًا. وللنصوص الطويلة <textarea>، وللقوائم المنسدلة <select> مع خيارات <option>.",
    "en": "Forms are your page's way of receiving visitor data: sign-in, search, contact messages. The <form> wrapper gathers the fields, and its key tags: <input>, a single tag whose shape changes with the type attribute: plain text, email which validates the format automatically, password which hides typing, number, date, radio for one choice, checkbox for multiple choices, and submit for sending. Every field gets a <label> describing it: linking with for matching the field's id makes clicking the text activate the field and eases accessibility. The placeholder attribute gives an inner hint, and required blocks empty submission. For long texts there is <textarea>, and for dropdowns <select> with <option> choices."
  },
  "code": """<form>
  <label for="name">الاسم:</label>
  <input type="text" id="name" name="name"
         placeholder="اكتب اسمك" required>

  <label for="email">البريد:</label>
  <input type="email" id="email" name="email" required>

  <label for="pass">كلمة السر:</label>
  <input type="password" id="pass" name="password">

  <label for="birth">تاريخ الميلاد:</label>
  <input type="date" id="birth" name="birthdate">

  <p>الجنس:</p>
  <input type="radio" id="m" name="gender" value="male">
  <label for="m">ذكر</label>
  <input type="radio" id="f" name="gender" value="female">
  <label for="f">أنثى</label>

  <label for="country">الدولة:</label>
  <select id="country" name="country">
    <option value="eg">مصر</option>
    <option value="sa">السعودية</option>
  </select>

  <label for="msg">رسالتك:</label>
  <textarea id="msg" name="message" rows="3"></textarea>

  <input type="submit" value="إرسال">
</form>""",
  "codeExplanation": {
    "ar": [
      "type يحدد شكل الحقل وسلوكه ولوحة مفاتيح الموبايل المناسبة له.",
      "name هو اسم البيانات عند الإرسال للخادم، وid للربط بـ label.",
      "for في label يطابق id الحقل فيصبح النقر على النص كالنقر على الحقل.",
      "required يمنع الإرسال حتى يُملأ الحقل، وemail يتحقق من الصيغة تلقائيًا.",
      "radio بنفس name يشكلون مجموعة: اختيار واحد يلغي الآخر.",
      "value في radio وoption هي القيمة المُرسلة فعليًا وليست النص الظاهر.",
      "<textarea> تحتاج وسم غلق، وrows تحدد ارتفاعها الظاهر.",
      "placeholder تلميح مؤقت يختفي عند الكتابة ولا يغني عن label الحقيقية."
    ],
    "en": [
      "type sets the field's shape, behavior, and the right mobile keyboard for it.",
      "name is the data's name when sent to the server, and id links to the label.",
      "for in the label matching the field's id makes clicking the text like clicking the field.",
      "required blocks submission until the field is filled, and email validates the format automatically.",
      "radio buttons sharing one name form a group: picking one cancels the other.",
      "value in radio and option is the actually sent value, not the shown text.",
      "<textarea> needs a closing tag, and rows sets its visible height.",
      "placeholder is a temporary hint that disappears on typing and never replaces a real label."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان name للحقول فلا تصل بياناتها للخادم عند الإرسال.",
      "استخدام placeholder بدل label فيضيع الوصف أثناء الكتابة وتضعف الوصولية.",
      "أسماء name مختلفة لمجموعة radio واحدة فيمكن اختيار الجميع معًا.",
      "نسيان إغلاق <textarea> فيبتلع باقي الصفحة.",
      "type=\"text\" لحقل بريد فيفقد التحقق التلقائي ولوحة المفاتيح المناسبة."
    ],
    "en": [
      "Forgetting name on fields, so their data never reaches the server on submission.",
      "Using placeholder instead of a label, losing the description while typing and weakening accessibility.",
      "Different name values for one radio group, letting all be picked together.",
      "Forgetting to close <textarea>, so it swallows the rest of the page.",
      "type=\"text\" for an email field, losing automatic validation and the right keyboard."
    ]
  },
  "exercise": {
    "ar": "ابنِ نموذج \"انضم لمجتمعنا\": اسم وبرإد (مطلوبان)، وكلمة سر، وعمر بنوع number، واختيار المسار (ويب/ذكاء اصطناعي/قواعد بيانات) بـ select، وموافقة على الشروط بـ checkbox، وزر إرسال. كل حقل بـ label مرتبطة بـ for وid.",
    "en": "Build a \"Join our community\" form: name and email (both required), password, age as a number, track choice (web/AI/databases) with select, a terms-agreement checkbox, and a submit button. Every field gets a label linked with for and id."
  },
  "summary": {
    "ar": "<form> تجمع حقول الإدخال، و<input> يتشكل بـ type لكل غرض، و<label> المرتبطة أساس الوصولية. name للإرسال، وrequired للإلزام، وradio وcheckbox وselect وtextarea يغطون أنواع الاختيارات كلها.",
    "en": "<form> gathers input fields, <input> reshapes with type for each purpose, and linked <label> elements are the foundation of accessibility. name is for submission, required for obligation, and radio, checkbox, select, and textarea cover every kind of choice."
  }
},
{
  "explanation": {
    "ar": "تنسيق النصوص في HTML يعطي الكلمات معنى ووزنًا. مجموعتان يجب تمييزهما: <b> و<i> تنسيق بصري فقط (عريض ومائل) بلا معنى إضافي، بينما <strong> و<em> تحملان أهمية وتوكيدًا حقيقيين تفهمهما قارئات الشاشة فتغير نبرتها. والقاعدة: استخدم الدلالية منهما عندما تقصد المعنى. وسوم أخرى مفيدة: <mark> لتمييز نص بخلفية صفراء كالتظليل، و<small> لنص ثانوي صغير كإخلاء المسؤولية، و<del> لنص محذوف يظهر مشطوبًا و<ins> للمضاف تحته خط، مفيدان لعرض التعديلات. و<code> لعرض مقاطع برمجية بخط ثابت العرض، و<kbd> لأزرار لوحة المفاتيح، و<sup> و<sub> للأرقام العلوية والسفلية كالأسس والرموز الكيميائية.",
    "en": "Text formatting in HTML gives words meaning and weight. Two pairs must be told apart: <b> and <i> are purely visual (bold and italic) with no extra meaning, while <strong> and <em> carry real importance and emphasis that screen readers understand and change their tone for. The rule: use the semantic pair when you mean it. Other useful tags: <mark> highlights text with a yellow background like a highlighter, <small> for small secondary text like disclaimers, <del> for deleted text shown struck through and <ins> for added text shown underlined, useful for showing edits. And <code> displays code snippets in monospace, <kbd> for keyboard keys, and <sup> and <sub> for superscripts and subscripts like exponents and chemical symbols."
  },
  "code": """<p>هذا النص فيه <strong>معلومة مهمة جدًا</strong>
وفيه <em>توكيد خفيف</em> على كلمة.</p>

<p>نتيجة البحث: تعلم <mark>HTML</mark> أولًا.</p>

<p>السعر القديم <del>100 جنيه</del>
والجديد <ins>75 جنيهًا</ins> فقط!</p>

<p>استخدم دالة <code>print()</code> للطباعة،
واضغط <kbd>Ctrl</kbd> + <kbd>S</kbd> للحفظ.</p>

<p>المعادلة: E = mc<sup>2</sup>
والماء: H<sub>2</sub>O</p>

<p><small>جميع الحقوق محفوظة 2026</small></p>""",
  "codeExplanation": {
    "ar": [
      "<strong> و<em> هما الاختيار الصحيح عندما تقصد أهمية أو توكيدًا حقيقيًا.",
      "<b> و<i> للحالات الشكلية البحتة كتمييز اسم منتج دون أهمية خاصة.",
      "<mark> يظلل النص كقلم تحديد، شائع في نتائج البحث.",
      "<del> و<ins> يوثقان التغيير: المحذوف مشطوب والمضاف تحته خط.",
      "<code> تعرض الكود بخط ثابت العرض مميز عن النص العادي.",
      "<kbd> تظهر أسماء الأزرار بشكل مميز في التعليمات.",
      "<sup> للأعلى كالأسس و<sup>2</sup>، و<sub> للأسفل كالرموز الكيميائية."
    ],
    "en": [
      "<strong> and <em> are the right choice when you mean real importance or emphasis.",
      "<b> and <i> are for purely visual cases, like marking a product name with no special importance.",
      "<mark> highlights text like a highlighter pen, common in search results.",
      "<del> and <ins> document change: the deleted is struck through and the added is underlined.",
      "<code> shows code in a monospace font distinct from regular text.",
      "<kbd> renders key names distinctly in instructions.",
      "<sup> raises text like exponents <sup>2</sup>, and <sub> lowers it like chemical symbols."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام <b> و<i> دائمًا بينما المقصود أهمية حقيقية مكانها <strong> و<em>.",
      "نسيان أن التنسيق الحقيقي (ألوان وخطوط وأحجام) مكانه CSS وليس وسوم HTML.",
      "تداخل الوسوم بترتيب خاطئ مثل <strong><em></strong></em>.",
      "استخدام <mark> لكل النص فيفقد التمييز معناه.",
      "كتابة كود طويل متعدد الأسطر داخل <code>؛ للمقاطع الطويلة استخدم <pre><code>."
    ],
    "en": [
      "Always using <b> and <i> when real importance belongs to <strong> and <em>.",
      "Forgetting that real styling (colors, fonts, sizes) belongs to CSS, not HTML tags.",
      "Nesting tags in the wrong order like <strong><em></strong></em>.",
      "Using <mark> all over the text, draining the highlight of meaning.",
      "Writing long multi-line code inside <code>; for long blocks use <pre><code>."
    ]
  },
  "exercise": {
    "ar": "اكتب فقرة عن درس تعلمته اليوم تستخدم فيها: <strong> لأهم نقطة، و<mark> لمصطلح جديد، و<code> لاسم دالة، و<del> و<ins> لعرض معلومة صححتها. ثم معادلة بسيطة بـ <sup> وصيغة كيميائية بـ <sub>.",
    "en": "Write a paragraph about a lesson you learned today using: <strong> for the most important point, <mark> for a new term, <code> for a function name, and <del> with <ins> to show information you corrected. Then a simple equation with <sup> and a chemical formula with <sub>."
  },
  "summary": {
    "ar": "وسوم التنسيق الدلالية <strong> و<em> تحمل معنى تفهمه الأجهزة، بعكس <b> و<i> الشكلية. <mark> و<del> و<ins> و<code> و<sup> و<sub> أدوات دقيقة لمواقف محددة.",
    "en": "The semantic formatting tags <strong> and <em> carry meaning devices understand, unlike the visual <b> and <i>. <mark>, <del>, <ins>, <code>, <sup>, and <sub> are precise tools for specific situations."
  }
}
]
