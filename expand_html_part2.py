# -*- coding: utf-8 -*-
# Expanded content for HTML lessons 9-16 (applied by array order)
UPDATES = [
{
  "explanation": {
    "ar": "HTML الدلالية (semantic) تعني استخدام وسوم تصف دور المحتوى لا شكله فقط. بدل صفحة كلها <div> بلا معنى، نستخدم <header> لرأس الصفحة، و<nav> لقوائم التنقل، و<main> للمحتوى الرئيسي الفريد، و<section> لأقسامه، و<article> لمحتوى مستقل بذاته كتدوينة أو خبر، و<aside> لمحتوى جانبي مساند، و<footer> للذيل. الفائدة ثلاثية: قارئات الشاشة تنقل المستخدم بين أجزاء الصفحة مباشرة، ومحركات البحث تفهم بنيتك فترتبك أفضل، وكودك يقرأ نفسه فيسهل تطويره وصيانته. <div> و<span> لهما مكانهما للتجميع الشكلي فقط عندما لا يوجد وسم دلالي مناسب، لكنهما الخيار الأخير لا الأول.",
    "en": "Semantic HTML means using tags that describe the content's role, not just its look. Instead of a page of meaningless <div> tags, we use <header> for the page head, <nav> for navigation menus, <main> for the unique main content, <section> for its sections, <article> for self-contained content like a blog post or news item, <aside> for supporting side content, and <footer> for the tail. The benefit is threefold: screen readers jump users between page regions directly, search engines understand your structure and rank you better, and your code reads itself, easing development and maintenance. <div> and <span> have their place for purely visual grouping when no semantic tag fits, but they are the last choice, not the first."
  },
  "code": """<body>
  <header>
    <h1>مدونة ملك</h1>
    <nav>
      <a href="#articles">المقالات</a>
      <a href="#about">عني</a>
    </nav>
  </header>

  <main>
    <section id="articles">
      <h2>أحدث المقالات</h2>
      <article>
        <h3>كيف بدأت أتعلم البرمجة</h3>
        <p>قصتي مع أول سطر كود...</p>
      </article>
      <article>
        <h3>خمس نصائح للمبتدئين</h3>
        <p>أهم ما تعلمته في رحلتي...</p>
      </article>
    </section>

    <aside>
      <h3>مواضيع رائجة</h3>
      <p>HTML وCSS وJavaScript</p>
    </aside>
  </main>

  <footer>
    <p>تواصل: hello@example.com</p>
  </footer>
</body>""",
  "codeExplanation": {
    "ar": [
      "<header> لمقدمة الصفحة أو مقدمة أي قسم، وليست مقصورة على أعلى الصفحة.",
      "<nav> حصرًا لقوائم التنقل الرئيسية، لا لأي مجموعة روابط عادية.",
      "<main> واحدة فقط للصفحة وتحمل المحتوى الفريد الذي لا يتكرر في صفحات أخرى.",
      "<article> لمحتوى لو نقلته لموقع آخر لظل مفهومًا بذاته: تدوينة، خبر، بطاقة منتج.",
      "<section> تجميع موضوعي له عنوان غالبًا، أما التجميع بلا معنى فلـ <div>.",
      "<aside> للمحتوى المساند: شريط جانبي، إعلانات، روابط ذات صلة.",
      "<footer> لذيل الصفحة أو القسم: حقوق، تواصل، روابط ختامية."
    ],
    "en": [
      "<header> is for the page's intro or any section's intro, not only the page top.",
      "<nav> is strictly for main navigation menus, not any ordinary group of links.",
      "<main> appears only once per page, holding the unique content not repeated across pages.",
      "<article> is for content that stays meaningful if moved elsewhere: a post, news, a product card.",
      "<section> is thematic grouping that usually has a heading; meaningless grouping belongs to <div>.",
      "<aside> is for supporting content: sidebars, ads, related links.",
      "<footer> is for the page or section tail: rights, contact, closing links."
    ]
  },
  "commonMistakes": {
    "ar": [
      "بناء الصفحة كلها بـ <div> فتفقد كل فوائد الدلالية.",
      "أكثر من <main> في الصفحة؛ هي واحدة فقط.",
      "وضع <nav> داخل <main> بينما التنقل الرئيسي مكانه <header> عادة.",
      "استخدام <section> لمجرد التجميع الشكلي؛ <div> أولى بذلك.",
      "الخلط بين <article> و<section>: اسأل \"هل هذا المحتوى مستقل بذاته؟\""
    ],
    "en": [
      "Building the whole page with <div>, losing every semantic benefit.",
      "More than one <main> per page; there is only one.",
      "Placing <nav> inside <main> when main navigation usually belongs in <header>.",
      "Using <section> for purely visual grouping; <div> suits that better.",
      "Mixing up <article> and <section>: ask \"is this content self-contained?\""
    ]
  },
  "exercise": {
    "ar": "أعد بناء صفحتك الشخصية بالوسوم الدلالية: header باسمك وnav بثلاثة روابط، وmain فيه section لمهاراتك وarticle لتدوينة قصيرة، وaside بحقائق سريعة عنك، وfooter بمعلومات التواصل. قارن الكود الجديد بالقديم ولاحظ كيف صار يقرأ نفسه.",
    "en": "Rebuild your personal page with semantic tags: a header with your name and a nav with three links, a main holding a section for your skills and an article with a short post, an aside with quick facts about you, and a footer with contact info. Compare the new code with the old and notice how it now reads itself."
  },
  "summary": {
    "ar": "الوسوم الدلالية header وnav وmain وsection وarticle وaside وfooter تعطي الصفحة بنية مفهومة للبشر والآلات معًا. div وspan للتجميع الشكلي فقط عندما لا يوجد بديل دلالي.",
    "en": "The semantic tags header, nav, main, section, article, aside, and footer give a page structure that humans and machines both understand. div and span are for visual grouping only when no semantic alternative exists."
  }
},
{
  "explanation": {
    "ar": "الوسائط تجعل الصفحة حية، وHTML5 توفر وسمين مدمجين بلا إضافات خارجية. <audio> لتشغيل الصوت و<video> للفيديو، وكلاهما يحتاج خاصية controls ليظهر شريط التحكم (تشغيل وإيقاف وصوت) وإلا لن يرى المستخدم شيئًا يتفاعل معه. المصدر يحدد بـ src مباشرة أو بعناصر <source> متعددة بصيغ مختلفة فيختار المتصفح أول ما يدعمه. خصائص مفيدة: autoplay للتشغيل التلقائي (يحتاج muted معه في معظم المتصفحات)، وloop للتكرار، وposter لصورة غلاف الفيديو قبل التشغيل. ولتضمين محتوى من مواقع مثل YouTube نستخدم <iframe> برابط التضمين الذي توفره المنصة، لا رابط الفيديو العادي.",
    "en": "Media makes pages come alive, and HTML5 provides two built-in tags with no external plugins. <audio> plays sound and <video> plays video, and both need the controls attribute to show the control bar (play, pause, volume), otherwise the user sees nothing to interact with. The source is set directly with src or through multiple <source> elements in different formats so the browser picks the first it supports. Useful attributes: autoplay for automatic playing (needs muted with it in most browsers), loop for repeating, and poster for a video cover image before playing. To embed content from sites like YouTube we use <iframe> with the embed link the platform provides, not the regular video link."
  },
  "code": """<!-- صوت بسيط -->
<audio controls src="audio/episode1.mp3"></audio>

<!-- صوت بصيغ بديلة -->
<audio controls>
  <source src="podcast.mp3" type="audio/mpeg">
  <source src="podcast.ogg" type="audio/ogg">
  متصفحك لا يدعم تشغيل الصوت.
</audio>

<!-- فيديو -->
<video controls width="480" poster="images/cover.jpg">
  <source src="videos/intro.mp4" type="video/mp4">
  متصفحك لا يدعم تشغيل الفيديو.
</video>

<!-- موسيقى خلفية تلقائية -->
<audio autoplay muted loop src="audio/bg.mp3"></audio>

<!-- تضمين يوتيوب -->
<iframe width="480" height="270"
  src="https://www.youtube.com/embed/VIDEO_ID"
  title="فيديو تعليمي"></iframe>""",
  "codeExplanation": {
    "ar": [
      "controls خاصية منطقية: وجودها يظهر التحكم وغيابها يخفيه، ولا تأخذ قيمة.",
      "عناصر <source> المتعددة خطة بديلة: أول صيغة يدعمها المتصفح تعمل.",
      "النص بين وسمي الفتح والغلق يظهر فقط إذا كان المتصفح قديمًا جدًا لا يدعم الوسم.",
      "poster تعرض صورة الغلاف حتى يضغط المستخدم تشغيل.",
      "autoplay مرفوض في معظم المتصفحات بصوت؛ يعمل فقط مع muted.",
      "<iframe> تضمّن صفحة داخل صفحتك، ورابط يوتيوب الصحيح يحمل /embed/ في مساره.",
      "title في iframe ضرورية لقارئات الشاشة لتصف المحتوى المضمّن."
    ],
    "en": [
      "controls is a Boolean attribute: its presence shows the controls and its absence hides them; it takes no value.",
      "Multiple <source> elements are a fallback plan: the first format the browser supports plays.",
      "Text between the opening and closing tags shows only on browsers too old to support the tag.",
      "poster shows the cover image until the user presses play.",
      "autoplay with sound is refused by most browsers; it works only with muted.",
      "<iframe> embeds a page inside yours, and the correct YouTube link carries /embed/ in its path.",
      "title on an iframe is required so screen readers can describe the embedded content."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان controls فيختفي الفيديو أو الصوت عمليًا عن المستخدم.",
      "استخدام رابط يوتيوب العادي watch?v= في iframe بدل رابط embed.",
      "توقع أن autoplay بصوت سيعمل؛ المتصفحات الحديثة تمنعه حمايةً للمستخدم.",
      "ملفات وسائط ضخمة تبطئ الصفحة؛ اضغطها واستخدم صيغًا حديثة.",
      "نسيان إغلاق وسم <video> أو <audio> فهي ليست وسومًا مفردة."
    ],
    "en": [
      "Forgetting controls, practically hiding the video or audio from the user.",
      "Using a regular YouTube watch?v= link in an iframe instead of the embed link.",
      "Expecting autoplay with sound to work; modern browsers block it to protect users.",
      "Huge media files slowing the page; compress them and use modern formats.",
      "Forgetting to close <video> or <audio>; they are not single tags."
    ]
  },
  "exercise": {
    "ar": "أضف لصفحتك قسم \"وسائط\": مقطع صوتي بـ audio مع صيغتين بديلتين ونص احتياطي، وفيديو بغلاف poster وعرض 480، وفيديو YouTube مضمّن بـ iframe لدرس أعجبك. جرّب حذف controls ولاحظ الفرق.",
    "en": "Add a \"Media\" section to your page: an audio clip with two fallback formats and fallback text, a video with a poster cover at width 480, and an embedded YouTube video via iframe of a lesson you liked. Try removing controls and notice the difference."
  },
  "summary": {
    "ar": "<audio> و<video> يشغلان الوسائط مباشرة بشرط controls، و<source> المتعددة تغطي اختلاف المتصفحات. autoplay يحتاج muted، و<iframe> برابط embed يضمّن محتوى المواقع الأخرى.",
    "en": "<audio> and <video> play media directly provided controls is present, and multiple <source> tags cover browser differences. autoplay needs muted, and <iframe> with an embed link embeds other sites' content."
  }
},
{
  "explanation": {
    "ar": "<div> و<span> هما أكثر وسوم HTML استخدامًا وأقلها معنى: حاويتان عامتان بلا أي دلالة، نستخدمهما للتجميع والتنسيق عندما لا يوجد وسم دلالي مناسب. الفرق الجوهري بينهما في التدفق: <div> عنصر كتلي (block) يحتل سطرًا كاملًا ويدفع ما بعده لسطر جديد، فيصلح لتقسيم الصفحة لأقسام كبيرة وبطاقات. أما <span> فعنصر سطري (inline) يعيش داخل النص دون كسره، فيصلح لتلوين كلمة داخل جملة أو تمييز جزء منها. بمفردهما لا يفعلان شيئًا مرئيًا؛ قوتهما تظهر مع CSS عبر class أو id. القاعدة: جرّب الوسوم الدلالية أولًا، فإن لم تجد ما يصف محتواك فهذه أدواتك.",
    "en": "<div> and <span> are HTML's most used and least meaningful tags: two generic containers with no semantics, used for grouping and styling when no semantic tag fits. The core difference is flow: <div> is a block element occupying a full line and pushing what follows to a new one, suiting big page sections and cards. <span> is an inline element living inside text without breaking it, suiting coloring one word in a sentence or marking part of it. Alone they do nothing visible; their power shows with CSS through class or id. The rule: try semantic tags first, and when nothing describes your content, these are your tools."
  },
  "code": """<!-- div: أقسام وبطاقات -->
<div class="card">
  <h3>بطاقة عضوية</h3>
  <p>عضو منذ 2026</p>
</div>

<div class="card">
  <h3>بطاقة أخرى</h3>
  <p>كل div في سطر جديد</p>
</div>

<!-- span: داخل النص -->
<p>
  تعلمت اليوم درس
  <span class="highlight">القوائم في Python</span>
  وكان <span class="score">رائعًا</span>!
</p>

<!-- تركيب شائع -->
<div class="price-box">
  السعر: <span class="price">250</span> جنيه
</div>""",
  "codeExplanation": {
    "ar": [
      "<div> كتلة: كل واحد يبدأ سطرًا جديدًا ويتسع لعرض أبيه كاملًا افتراضيًا.",
      "<span> سطري: يتدفق داخل الجملة ولا يكسرها ولا يأخذ إلا عرض محتواه.",
      "class هي الجسر لـ CSS: نفس الاسم على عناصر كثيرة يمنحها تنسيقًا موحدًا.",
      "id للعنصر الفريد في الصفحة، وclass للأنماط المتكررة.",
      "البطاقتان في المثال ستظهران بنفس الشكل لأنهما بنفس class.",
      "وضع <div> داخل <span> غير صالح: السطري لا يحتضن الكتلي."
    ],
    "en": [
      "<div> is block: each one starts a new line and stretches to its parent's full width by default.",
      "<span> is inline: it flows inside the sentence without breaking it and takes only its content's width.",
      "class is the bridge to CSS: the same name on many elements gives them unified styling.",
      "id is for the unique element on the page, class for repeated patterns.",
      "Both cards in the example will look alike because they share one class.",
      "Placing <div> inside <span> is invalid: inline cannot host block."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام <span> لتقسيم الصفحة لأقسام؛ هو سطري لا يصلح للتخطيط.",
      "استخدام <div> لتلوين كلمة داخل جملة فيكسر السطر.",
      "إدمان div لكل شيء حتى عندما يوجد وسم دلالي أوضح مثل section أو p.",
      "تكرار نفس id على أكثر من عنصر؛ id فريد في الصفحة كلها.",
      "توقع تأثير مرئي من div وحده؛ بلا CSS هو شفاف تمامًا."
    ],
    "en": [
      "Using <span> to split the page into sections; it is inline and unfit for layout.",
      "Using <div> to color one word inside a sentence, breaking the line.",
      "Div addiction for everything even when a clearer semantic tag like section or p exists.",
      "Repeating the same id on multiple elements; an id is unique across the whole page.",
      "Expecting a visual effect from div alone; without CSS it is fully transparent."
    ]
  },
  "exercise": {
    "ar": "أنشئ ثلاث بطاقات <div> بنفس class=\"skill-card\" كل واحدة تعرض مهارة تعلمتها. ثم اكتب فقرة تستخدم <span> ثلاث مرات بأصناف مختلفة (highlight وcode-word وdate) لتمييز أجزاء من النص. جرّب تبديل div بـ span ولاحظ كسر الأسطر.",
    "en": "Create three <div> cards sharing class=\"skill-card\", each showing a skill you learned. Then write a paragraph using <span> three times with different classes (highlight, code-word, date) to mark parts of the text. Try swapping div for span and notice the line breaks."
  },
  "summary": {
    "ar": "<div> حاوية كتلية للأقسام والبطاقات، و<span> حاوية سطرية داخل النصوص، وكلاهما أداة تجميع لـ CSS عبر class. الوسوم الدلالية أولًا، وهذان للحالات التي لا بديل فيها.",
    "en": "<div> is a block container for sections and cards, and <span> is an inline container inside text; both are grouping tools for CSS through class. Semantic tags come first; these two are for cases with no alternative."
  }
},
{
  "explanation": {
    "ar": "الخصائص (attributes) معلومات إضافية تُكتب داخل وسم الفتح وتضبط سلوكه: src وhref وalt وid وclass كلها خصائص قابلتها. القاعدة: اسم الخاصية ثم = ثم القيمة بين علامتي اقتباس، وتفصل المسافات بين الخصائص. بعض الخصائص عامة تعمل على أي وسم: id للهوية الفريدة، وclass للتصنيف، وtitle لتلميح يظهر عند الوقوف بالفأرة، وstyle لتنسيق مباشر (استخدمه نادرًا)، وlang للغة، وhidden لإخفاء العنصر. وخصائص البيانات data-* تخزن معلوماتك الخاصة على العنصر يقرؤها JavaScript. أما التعليقات <!-- --> فملاحظاتك الحرة داخل الكود لا يراها الزائر: تشرح قرارًا أو تعطّل جزءًا مؤقتًا أثناء التجربة، لكن تذكر أنها مرئية في \"عرض المصدر\" فلا تضع فيها أسرارًا أبدًا.",
    "en": "Attributes are extra information written inside the opening tag that tune its behavior: src, href, alt, id, and class are all attributes you have met. The rule: attribute name, then =, then the value in quotes, with spaces separating attributes. Some attributes are global, working on any tag: id for unique identity, class for classification, title for a tooltip on hover, style for direct styling (use rarely), lang for language, and hidden to hide an element. data-* attributes store your own information on an element for JavaScript to read. Comments <!-- --> are your free notes inside the code that visitors never see: they explain a decision or temporarily disable a part while experimenting, but remember they are visible in \"view source\", so never put secrets in them."
  },
  "code": """<!-- خصائص عامة -->
<p id="intro" class="lead text-bold" title="فقرة الترحيب">
  أهلًا بك في موقعي
</p>

<!-- إخفاء عنصر -->
<p hidden>هذا النص لن يظهر الآن</p>

<!-- خصائص بيانات مخصصة -->
<button class="buy-btn" data-product-id="42" data-price="250">
  اشترِ الآن
</button>

<!-- تنسيق مباشر (للتجربة فقط) -->
<p style="color: gray;">نص رمادي</p>

<!-- تعطيل جزء مؤقتًا أثناء التجربة
<img src="test.png" alt="تجربة">
-->""",
  "codeExplanation": {
    "ar": [
      "id فريد للصفحة كلها وclass يمكن تكرارهما على عناصر كثيرة.",
      "title يظهر كتلميح صغير عند الوقوف بالفأرة فوق العنصر.",
      "hidden خاصية منطقية تخفي العنصر تمامًا كأنه غير موجود.",
      "data-product-id=\"42\" خاصية مخصصة يقرؤها JavaScript بـ dataset.productId.",
      "style المباشر سريع للتجربة لكن ملفات CSS أفضل للمشاريع الحقيقية.",
      "التعليق يعطّل كودًا دون حذفه: أحطه بـ <!-- و--> ويختفي من العرض.",
      "قيمة class يمكن أن تحمل عدة أصناف مفصولة بمسافات."
    ],
    "en": [
      "id is unique across the whole page, while class can repeat on many elements.",
      "title shows as a small tooltip when the mouse rests on the element.",
      "hidden is a Boolean attribute hiding the element completely as if absent.",
      "data-product-id=\"42\" is a custom attribute JavaScript reads as dataset.productId.",
      "Inline style is quick for experiments, but CSS files are better for real projects.",
      "A comment disables code without deleting it: wrap it in <!-- and --> and it disappears from view.",
      "A class value can hold several classes separated by spaces."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان علامتي الاقتباس حول قيمة الخاصية فيتكسر التفسير عند أول مسافة.",
      "كتابة < / -- أو نسيان --> فيبتلع التعليق باقي الصفحة.",
      "وضع كلمات سر أو ملاحظات خاصة في التعليقات؛ المصدر متاح للجميع.",
      "الإفراط في style المباشر حتى يستحيل تحديث التنسيق من مكان واحد.",
      "استخدام id لعناصر متكررة؛ المكرر مكانه class."
    ],
    "en": [
      "Forgetting the quotes around an attribute value, breaking parsing at the first space.",
      "Writing < / -- or forgetting -->, so the comment swallows the rest of the page.",
      "Putting passwords or private notes in comments; the source is available to everyone.",
      "Overusing inline style until updating styling from one place becomes impossible.",
      "Using id for repeated elements; repetition belongs to class."
    ]
  },
  "exercise": {
    "ar": "أضف لصفحتك: فقرة ترحيب بـ id وclass وtitle، وزر شراء يحمل data-product-id وdata-price، وعنصر مخفي بـ hidden. اكتب ثلاثة تعليقات: واحد يشرح قسمًا، وواحد يعطّل صورة مؤقتًا، وواحد يذكّرك بمهمة قادمة.",
    "en": "Add to your page: a welcome paragraph with id, class, and title, a buy button carrying data-product-id and data-price, and an element hidden with hidden. Write three comments: one explaining a section, one temporarily disabling an image, and one reminding you of a future task."
  },
  "summary": {
    "ar": "الخصائص تضبط الوسوم: العامة (id وclass وtitle وhidden وdata-*) تعمل في كل مكان، والخاصة لوسوم بعينها. التعليقات <!-- --> تشرح الكود وتعطله مؤقتًا لكنها ليست مكانًا للأسرار.",
    "en": "Attributes tune tags: global ones (id, class, title, hidden, data-*) work everywhere, while specific ones belong to certain tags. Comments <!-- --> explain code and disable it temporarily but are no place for secrets."
  }
},
{
  "explanation": {
    "ar": "تعلمنا الروابط الأساسية، والآن نتعمق في أنواعها وسلوكها. الرابط الداخلي ينقل بين صفحات موقعك بمسارات نسبية: page.html لنفس المجلد، وpages/about.html لمجلد داخلي، و../index.html للرجوع مجلدًا للأعلى، و/ للجذر. الرابط الخارجي يحتاج العنوان الكامل بالبروتوكول. وروابط الأقسام #id تنقل داخل الصفحة وتتكامل مع scroll-behavior: smooth في CSS لتمرير ناعم. ويمكن للرابط تحميل ملف مباشرة بخاصية download. وللروابط الخارجية غير الموثوقة خاصية rel بقيم مثل noopener وnoreferrer وnofollow تحمي موقعك وتخبر محركات البحث بطبيعة العلاقة. تنظيم الروابط النسبية من البداية يجعل نقل موقعك لأي خادم سلسًا بلا روابط مكسورة.",
    "en": "We learned basic links; now we go deeper into their types and behavior. An internal link moves between your site's pages with relative paths: page.html for the same folder, pages/about.html for a subfolder, ../index.html to go up a level, and / for the root. An external link needs the full address with the protocol. Section links #id move within the page and pair with scroll-behavior: smooth in CSS for smooth scrolling. A link can also download a file directly with the download attribute. For untrusted external links, the rel attribute with values like noopener, noreferrer, and nofollow protects your site and tells search engines about the relationship. Organizing relative links from the start makes moving your site to any server smooth, with no broken links."
  },
  "code": """<!-- مسارات نسبية -->
<a href="contact.html">نفس المجلد</a>
<a href="blog/post1.html">مجلد داخلي</a>
<a href="../index.html">مجلد للأعلى</a>
<a href="/">الصفحة الرئيسية للموقع</a>

<!-- تحميل ملف -->
<a href="files/cv.pdf" download>حمّل سيرتي الذاتية</a>

<!-- تمرير لقسم -->
<nav>
  <a href="#sec1">القسم الأول</a>
  <a href="#sec2">القسم الثاني</a>
</nav>
<section id="sec1"><h2>القسم الأول</h2></section>
<section id="sec2"><h2>القسم الثاني</h2></section>

<!-- خارجي آمن -->
<a href="https://example.com" target="_blank"
   rel="noopener noreferrer nofollow">موقع خارجي</a>""",
  "codeExplanation": {
    "ar": [
      "المسار النسبي يُحسب من مكان الصفحة الحالية، فيعمل موقعك محليًا وعلى أي خادم.",
      "../ تصعد مجلدًا واحدًا للأعلى، وتتكرر ../.. لمستويين.",
      "الشرطة / في البداية تعني جذر الموقع مهما كان عمق الصفحة الحالية.",
      "download تجبر المتصفح على تحميل الملف بدل فتحه.",
      "href=\"#sec1\" يبحث عن id=\"sec1\" في الصفحة وينتقل إليه.",
      "rel=\"nofollow\" تخبر محركات البحث ألا تتبع الرابط، مناسبة للروابط الإعلانية أو غير الموثوقة.",
      "الرابط الفارغ href=\"#\" يصعد لأعلى الصفحة، وهو سلوك قد لا تريده لأزرار التجربة."
    ],
    "en": [
      "A relative path is computed from the current page's location, so your site works locally and on any server.",
      "../ climbs one folder up, and ../../ repeats it for two levels.",
      "A leading / means the site root, whatever the current page's depth.",
      "download forces the browser to download the file instead of opening it.",
      "href=\"#sec1\" looks for id=\"sec1\" on the page and jumps to it.",
      "rel=\"nofollow\" tells search engines not to follow the link, suiting ads or untrusted links.",
      "An empty href=\"#\" scrolls to the page top, behavior you may not want for test buttons."
    ]
  },
  "commonMistakes": {
    "ar": [
      "مسارات مطلقة بـ file:///C:/ تعمل على جهازك فقط وتنكسر على الخادم.",
      "نسيان أن المسار النسبي يتغير معنى بتغير مكان الصفحة نفسها.",
      "رابط # لقسم بلا id مطابق فيبقى بلا حراك.",
      "نسيان nofollow وnoopener للروابط الخارجية غير الموثوقة.",
      "حروف كبيرة في أسماء الملفات تختلف عن الروابط؛ على كثير من الخوادم هي حساسة للحالة."
    ],
    "en": [
      "Absolute paths with file:///C:/ work only on your machine and break on the server.",
      "Forgetting a relative path's meaning changes with the page's own location.",
      "A # link to a section with no matching id goes nowhere.",
      "Skipping nofollow and noopener on untrusted external links.",
      "Uppercase file names differing from the links; on many servers these are case-sensitive."
    ]
  },
  "exercise": {
    "ar": "نظّم موقعك: انقل صفحة عنك لمجلد pages واربطها من الرئيسية بمسار نسبي، وارجع منها للرئيسية بـ ../. أضف رابط تحميل لملف PDF، وقائمة تنقل علوية بروابط # تنزل لثلاثة أقسام، ورابطًا خارجيًا واحدًا بكل حماية rel المناسبة.",
    "en": "Organize your site: move your about page into a pages folder and link it from the home page with a relative path, returning home with ../. Add a download link for a PDF file, a top navigation with # links scrolling to three sections, and one external link with all the right rel protection."
  },
  "summary": {
    "ar": "المسارات النسبية تنظم الروابط الداخلية بمرونة، و#id تنقل داخل الصفحة، وdownload تحمّل الملفات. rel بقيمها تحمي موقعك وتحسن ثقة محركات البحث بروابطك الخارجية.",
    "en": "Relative paths organize internal links flexibly, #id moves within the page, and download fetches files. rel values protect your site and improve search engines' trust in your external links."
  }
},
{
  "explanation": {
    "ar": "مسار الملف يخبر المتصفح أين يجد الصورة أو الصفحة أو الملف، وفهمه يوفر عليك ساعات من \"لماذا لا تظهر الصورة؟\". النوع المطلق يبدأ من الجذر أو برتوكول كامل، والنسبي يبدأ من مكان الملف الحالي وهو الأنسب لمشاريعك. رموزه الأساسية: images/photo.jpg ينزل لمجلد فرعي، وphoto.jpg لنفس المجلد، و../ للصعود مستوى، و/ للجذر. تنظيم مجلداتك من اليوم الأول عادة ذهبية: index.html في الجذر، ومجلد css للتنسيقات، وjs للسكريبتات، وimages للصور. وانتبه للفروق القاتلة: الخوادم الحقيقية حساسة لحالة الأحرف عكس ويندوز غالبًا، فـ Photo.jpg وphoto.jpg ملفان مختلفان هناك. القاعدة: أسماء ملفات بأحرف صغيرة وشرطات بدل المسافات دائمًا.",
    "en": "A file path tells the browser where to find the image, page, or file, and understanding it saves you hours of \"why won't the image show?\". The absolute type starts from the root or a full protocol, while the relative type starts from the current file's location and suits your projects best. Its basic symbols: images/photo.jpg goes down into a subfolder, photo.jpg means the same folder, ../ climbs one level, and / means the root. Organizing your folders from day one is a golden habit: index.html at the root, a css folder for styles, js for scripts, and images for pictures. Watch the killer differences: real servers are case-sensitive, unlike Windows usually, so Photo.jpg and photo.jpg are two different files there. The rule: lowercase file names with dashes instead of spaces, always."
  },
  "code": """<!--
بنية المشروع:
my-site/
├── index.html
├── about.html
├── images/
│   ├── logo.png
│   └── me.jpg
├── css/
│   └── style.css
└── pages/
    └── blog.html
-->

<!-- داخل index.html -->
<img src="images/logo.png" alt="الشعار">
<a href="about.html">من أنا</a>
<a href="pages/blog.html">المدونة</a>

<!-- داخل pages/blog.html -->
<img src="../images/me.jpg" alt="صورتي">
<a href="../index.html">الرئيسية</a>

<!-- أسماء ملفات صحيحة -->
<img src="images/my-photo-2026.jpg" alt="صورة حديثة">""",
  "codeExplanation": {
    "ar": [
      "الشجرة في التعليق هي الشكل المعياري لتنظيم مشروع ويب صغير.",
      "src=\"images/logo.png\" من الجذر: انزل لمجلد images وخذ الملف.",
      "من داخل pages/blog.html نحتاج ../ للصعود للجذر قبل دخول images.",
      "النسبي يتحرك مع الملفات: انقل المشروع كله لخادم وستعمل الروابط كما هي.",
      "my-photo-2026.jpg اسم مثالي: صغير وبشرطات وواضح.",
      "المساحات في أسماء الملفات تتحول لـ %20 في العناوين وتسبب إرباكًا فتجنبها."
    ],
    "en": [
      "The tree in the comment is the standard shape for organizing a small web project.",
      "src=\"images/logo.png\" from the root: go down into the images folder and take the file.",
      "From inside pages/blog.html we need ../ to climb to the root before entering images.",
      "Relative paths travel with the files: move the whole project to a server and the links still work.",
      "my-photo-2026.jpg is an ideal name: lowercase, dashed, and clear.",
      "Spaces in file names turn into %20 in addresses and cause confusion, so avoid them."
    ]
  },
  "commonMistakes": {
    "ar": [
      "مسار C:\\Users\\... يعمل محليًا فقط وينكسر على أي خادم.",
      "حالة الأحرف: Photo.jpg تختلف عن photo.jpg على خوادم لينكس.",
      "نسيان ../ عند الرجوع من صفحة داخل مجلد فرعي.",
      "مسافات وأحرف عربية في أسماء الملفات تسبب مشاكل ترميز.",
      "نقل ملف لمكان آخر ونسيان تحديث كل المسارات المؤدية إليه."
    ],
    "en": [
      "A C:\\Users\\... path works only locally and breaks on any server.",
      "Letter case: Photo.jpg differs from photo.jpg on Linux servers.",
      "Forgetting ../ when returning from a page inside a subfolder.",
      "Spaces and Arabic letters in file names causing encoding problems.",
      "Moving a file and forgetting to update every path leading to it."
    ]
  },
  "exercise": {
    "ar": "نظّم مشروعك الحالي بالبنية المعيارية: أنشئ مجلدات images وcss وpages، وانقل الملفات لأماكنها، وحدّث كل src وhref في كل صفحة لتطابق أماكنها الجديدة. افتح كل صفحة وتأكد أن الصور تظهر والروابط تعمل.",
    "en": "Organize your current project with the standard structure: create images, css, and pages folders, move files to their places, and update every src and href in every page to match the new locations. Open each page and confirm images show and links work."
  },
  "summary": {
    "ar": "المسارات النسبية تربط ملفات مشروعك بمرونة: مجلد/ملف للنزول، ../ للصعود، / للجذر. بنية مجلدات منظمة وأسماء ملفات صغيرة بشرطات تحميك من أشهر أعطال المبتدئين.",
    "en": "Relative paths link your project files flexibly: folder/file to descend, ../ to climb, / for the root. An organized folder structure and lowercase dashed file names protect you from the most common beginner failures."
  }
},
{
  "explanation": {
    "ar": "بعد إتقان الجداول الأساسية نتقدم لميزات الاحتراف. خاصية scope على <th> تعلن اتجاه العنوان: scope=\"col\" لعنوان عمود وscope=\"row\" لعنوان صف، وهي ذهبية لقارئات الشاشة. و<caption> تعطي الجدول عنوانًا وصفيًا يظهر فوقه. وخاصية headers تربط الخلية بعناوينها بالمعرفات للجداول المعقدة جدًا. وللتنسيق نستخدم CSS: border-collapse: collapse لدمج الحدود المزدوجة في خطوط أنيقة، وتنسيق الصفوف بالتبادل (zebra striping) لقراءة أسهل. وفي الجداول الواسعة على الموبايل، غلّفها بـ div بخاصية overflow-x: auto لتصبح قابلة للتمرير الأفقي دون كسر الصفحة. الجدول الجيد يقرأ نفسه: عناوين واضحة، وخلايا مرتبة، وإجماليات في مكانها.",
    "en": "After mastering basic tables, we move to professional features. The scope attribute on <th> declares the heading's direction: scope=\"col\" for a column heading and scope=\"row\" for a row heading, golden for screen readers. <caption> gives the table a descriptive title shown above it. The headers attribute links a cell to its headings by ids for very complex tables. For styling we use CSS: border-collapse: collapse to merge double borders into elegant lines, and alternating row styling (zebra striping) for easier reading. On wide tables on mobile, wrap them in a div with overflow-x: auto so they scroll horizontally without breaking the page. A good table reads itself: clear headings, tidy cells, and totals in place."
  },
  "code": """<style>
  table { border-collapse: collapse; width: 100%; }
  th, td { border: 1px solid #ccc; padding: 8px; }
  thead { background: #4f46e5; color: white; }
  tbody tr:nth-child(even) { background: #f3f4f6; }
  caption { font-weight: bold; padding: 8px; }
</style>

<div style="overflow-x:auto">
<table>
  <caption>درجات الطلاب - الفصل الأول</caption>
  <thead>
    <tr>
      <th scope="col">الاسم</th>
      <th scope="col">رياضيات</th>
      <th scope="col">علوم</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">ملك</th>
      <td>95</td>
      <td>92</td>
    </tr>
    <tr>
      <th scope="row">عمر</th>
      <td>88</td>
      <td>90</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <th scope="row">المتوسط</th>
      <td>91.5</td>
      <td>91</td>
    </tr>
  </tfoot>
</table>
</div>""",
  "codeExplanation": {
    "ar": [
      "<caption> أول عنصر داخل table ويظهر كعنوان ملتصق بالجدول.",
      "scope=\"col\" يخبر القارئ الصوتي أن هذا عنوان لكل ما تحته في العمود.",
      "scope=\"row\" لعناوين الصفوف كأسماء الطلاب في أول عمود.",
      "border-collapse: collapse تحول الحدود المزدوجة القبيحة لخطوط مفردة أنيقة.",
      "nth-child(even) تستهدف الصفوف الزوجية لصنع تبادل ألوان مريح للعين.",
      "غلاف overflow-x:auto يجعل الجدول العريض قابلًا للتمرير على الموبايل دون كسر التصميم.",
      "وسم <style> في head يضيف CSS داخليًا، وسنتعمق فيه في مسار CSS."
    ],
    "en": [
      "<caption> is the first element inside table, showing as a title attached to it.",
      "scope=\"col\" tells the screen reader this heads everything below it in the column.",
      "scope=\"row\" marks row headings, like student names in the first column.",
      "border-collapse: collapse turns ugly double borders into elegant single lines.",
      "nth-child(even) targets even rows, making an eye-friendly color alternation.",
      "The overflow-x: auto wrapper makes a wide table scrollable on mobile without breaking the design.",
      "The <style> tag in head adds CSS internally, and we go deeper in the CSS track."
    ]
  },
  "commonMistakes": {
    "ar": [
      "جدول عريض بلا غلاف تمرير فيكسر تصميم الموبايل كله.",
      "نسيان scope فيسمع مستخدم قارئ الشاشة أرقامًا بلا سياق.",
      "استخدام <b> داخل <td> للعناوين بدل <th> الصحيحة دلاليًا.",
      "حدود مزدوجة قبيحة لعدم استخدام border-collapse.",
      "وضع <caption> في غير أول الجدول فيتجاهلها بعض المتصفحات."
    ],
    "en": [
      "A wide table with no scroll wrapper, breaking the whole mobile design.",
      "Skipping scope, so a screen-reader user hears numbers with no context.",
      "Using <b> inside <td> for headings instead of the semantically right <th>.",
      "Ugly double borders from missing border-collapse.",
      "Placing <caption> anywhere but first in the table, which some browsers ignore."
    ]
  },
  "exercise": {
    "ar": "حسّن جدولك الدراسي السابق: أضف caption وصفيًا، وscope مناسبة لكل th، وصف إجماليات بـ tfoot، ونسّقه بـ CSS (border-collapse وخلفية للرأس وتبادل ألوان الصفوف)، وغلّفه بغلاف التمرير الأفقي ثم جرّبه على عرض موبايل من أدوات المطور.",
    "en": "Improve your previous study table: add a descriptive caption, the right scope for each th, a totals row in tfoot, style it with CSS (border-collapse, a header background, alternating row colors), and wrap it in the horizontal-scroll wrapper, then test it at mobile width in developer tools."
  },
  "summary": {
    "ar": "caption وscope يجعلان الجداول مفهومة ومتاحة، وCSS يحولها لتحفة بصرية بـ border-collapse والتبادل اللوني. غلاف overflow-x هو الحل القياسي للجداول العريضة على الموبايل.",
    "en": "caption and scope make tables understandable and accessible, and CSS turns them into visual gems with border-collapse and row alternation. An overflow-x wrapper is the standard answer for wide tables on mobile."
  }
},
{
  "explanation": {
    "ar": "إمكانية الوصول (accessibility أو a11y) تعني أن موقعك يعمل للجميع: المكفوف الذي يستخدم قارئ شاشة، ومن يتنقل بلوحة المفاتيح وحدها، ومن يعاني ضعف تمييز الألوان. ليست رفاهية: جزء كبير من المستخدمين يحتاجها، وكثير منها تحسينات مجانية تكتبها مرة واحدة. الأساسيات التي تعلمناها بالفعل: alt للصور، وlabel المرتبطة للحقول، والوسوم الدلالية، وترتيب العناوين الصحيح. نضيف اليوم: التباين اللوني الكافي بين النص والخلفية، وإمكانية الوصول لكل شيء بلوحة المفاتيح عبر Tab (لا تجعل شيئًا مهمًا يعمل بالفأرة فقط)، وخاصية lang للغة الصفحة، وتوفير بدائل نصية للوسائط. القاعدة الذهبية: اسأل نفسك \"هل يمكن استخدام صفحتي وأنا مغمض العينين وبيدي على لوحة المفاتيح فقط؟\".",
    "en": "Accessibility (a11y) means your site works for everyone: the blind person using a screen reader, someone navigating by keyboard alone, and those with weak color perception. It is not a luxury: a large share of users need it, and much of it is free improvements you write once. The basics we already learned: alt for images, linked labels for fields, semantic tags, and correct heading order. Today we add: sufficient color contrast between text and background, reaching everything by keyboard via Tab (never make something important mouse-only), the lang attribute for the page language, and text alternatives for media. The golden rule: ask yourself \"can my page be used with my eyes closed and hands on the keyboard only?\""
  },
  "code": """<!-- لغة الصفحة -->
<html lang="ar" dir="rtl">

<!-- صورة بنص بديل حقيقي -->
<img src="chart.png"
     alt="رسم بياني: ارتفاع المبيعات من 40 في يناير إلى 85 في مارس">

<!-- زر حقيقي بدل div -->
<button type="button">أرسل</button>
<!-- سيئ: <div onclick="...">أرسل</div> -->

<!-- تخطي للمحتوى -->
<a href="#main" class="skip-link">تخطَّ إلى المحتوى</a>

<!-- رسالة خطأ مرتبطة بالحقل -->
<label for="email">البريد:</label>
<input type="email" id="email" aria-describedby="email-err">
<small id="email-err">أدخل بريدًا صحيحًا مثل name@mail.com</small>

<!-- تباين كافٍ -->
<p style="color:#1a1a2e; background:#ffffff;">
  نص داكن على خلفية فاتحة
</p>""",
  "codeExplanation": {
    "ar": [
      "lang=\"ar\" تجعل قارئ الشاشة ينطق العربية بنبرة صحيحة بدل تخمين خاطئ.",
      "alt الجيد يصف المعلومة لا الشكل: الأرقام والاتجاه في الرسم البياني.",
      "الوسم الصحيح نصف الوصولية: <button> يعمل بلوحة المفاتيح تلقائيًا، و<div> المزيف لا.",
      "رابط \"تخطَّ إلى المحتوى\" يوفر على مستخدمي لوحة المفاتيح المرور بكل قائمة التنقل في كل صفحة.",
      "aria-describedby تربط الحقل برسالة مساعدة يقرؤها قارئ الشاشة معه.",
      "التباين الجيد: نص داكن على فاتح أو العكس، وأدوات فحص مجانية تقيسه بدقة.",
      "التنقل بـ Tab بين العناصر التفاعلية يجب أن يكون بترتيب منطقي ومؤشر واضح."
    ],
    "en": [
      "lang=\"ar\" makes the screen reader pronounce Arabic with the right tone instead of wrong guesses.",
      "Good alt describes the information, not the look: the numbers and trend in the chart.",
      "The right tag is half of accessibility: <button> works with keyboards automatically, a fake <div> does not.",
      "A \"skip to content\" link saves keyboard users from crossing the whole navigation on every page.",
      "aria-describedby links the field to a helper message the screen reader announces with it.",
      "Good contrast: dark text on light or vice versa, with free tools measuring it precisely.",
      "Tab navigation between interactive elements must follow a logical order with a visible focus indicator."
    ]
  },
  "commonMistakes": {
    "ar": [
      "alt فارغ أو مكرر كـ \"صورة\" لكل الصور المهمة.",
      "بناء أزرار وقوائم بـ div لا تصل إليها لوحة المفاتيح.",
      "الاعتماد على اللون وحده لنقل معلومة (أحمر = خطأ) دون نص مرافق.",
      "إزالة إطار التركيز (outline) بـ CSS دون بديل فيضيع مستخدم لوحة المفاتيح.",
      "تباين ضعيف: نص رمادي فاتح على خلفية بيضاء يجهد حتى البصر السليم."
    ],
    "en": [
      "Empty or repeated alt like \"image\" on every important image.",
      "Building buttons and menus with div elements that keyboards cannot reach.",
      "Relying on color alone to convey information (red = error) with no accompanying text.",
      "Removing the focus outline with CSS and no replacement, stranding keyboard users.",
      "Weak contrast: light gray text on a white background tires even healthy eyes."
    ]
  },
  "exercise": {
    "ar": "راجع صفحتك بعيون الوصولية: تأكد أن كل صورة لها alt وصفي، وكل حقل له label، وجرّب استخدامها كاملة بمفتاح Tab فقط. أضف رابط تخطٍّ للمحتوى، وافحص تباين نصوصك بأداة فحص تباين أونلاين وعدّل أي لون يفشل.",
    "en": "Review your page with accessibility eyes: make sure every image has descriptive alt, every field has a label, and try using it completely with the Tab key only. Add a skip-to-content link, check your text contrast with an online contrast checker, and fix any failing color."
  },
  "summary": {
    "ar": "الوصولية تفتح موقعك للجميع: alt وlabel والوسوم الدلالية أساسها، والتنقل بلوحة المفاتيح والتباين الكافي وlang يكملونها. اختبر بـ Tab وبقارئ شاشة وسترى صفحتك بعيون جديدة.",
    "en": "Accessibility opens your site to everyone: alt, labels, and semantic tags are its base, and keyboard navigation, sufficient contrast, and lang complete it. Test with Tab and a screen reader and you will see your page with new eyes."
  }
}
]
