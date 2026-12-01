# -*- coding: utf-8 -*-
# Expanded content for CSS lessons 1-4
UPDATES = [
{
  "explanation": {
    "ar": "CSS هي لغة التنسيق التي تحول HTML الأعزل إلى تصميم جميل: ألوان وخطوط ومسافات وتخطيطات. القاعدة فيها هي: محدد (selector) يختار العناصر، ثم كتلة خصائص بين قوسين معقوصين كل منها \"خاصية: قيمة;\". المحددات الأساسية: اسم الوسم يستهدف كل العناصر من نوعه (p لكل الفقرات)، و.class بقطة تستهدف كل من يحمل ذلك الصنف، و#id تستهدف عنصرًا فريدًا واحدًا. ثم محددات التركيب: المسافة (div p) للأحفاد، و> للأبناء المباشرين فقط، و, لتجميع عدة محددات بنفس القواعد. وعند تعارض القواعد يحسمها الترتيب: المحدد الأكثر تحديدًا يفوز (id أقوى من class أقوى من وسم)، وعند تساوي القوة يفوز الأخير في الكود. توجد ثلاث طرق لإضافة CSS: ملف خارجي بـ <link> (الأفضل دائمًا)، و<style> داخل الصفحة، وstyle على العنصر نفسه (للتجربة فقط).",
    "en": "CSS is the styling language turning bare HTML into beautiful design: colors, fonts, spacing, and layouts. Its rule is: a selector picks elements, then a block of properties in braces, each \"property: value;\". The basic selectors: a tag name targets every element of its kind (p for all paragraphs), .class with a dot targets everyone carrying that class, and #id targets one unique element. Then combination selectors: a space (div p) for descendants, > for direct children only, and , to group several selectors under the same rules. When rules conflict, specificity settles it: the more specific selector wins (id beats class beats tag), and on equal strength the later rule in the code wins. CSS is added three ways: an external file via <link> (always best), <style> inside the page, and style on the element itself (experiments only)."
  },
  "code": """/* ملف style.css مربوط بـ: */
/* <link rel=\"stylesheet\" href=\"css/style.css\"> */

/* محدد وسم */
p {
  color: #333333;
  line-height: 1.6;
}

/* محدد صنف */
.card {
  background: white;
  border-radius: 12px;
}

/* محدد معرف */
#main-title {
  font-size: 32px;
  text-align: center;
}

/* أحفاد وأبناء مباشرون */
.card p { margin: 0; }          /* كل p داخل .card */
.menu > li { display: inline; } /* li أبناء مباشرون فقط */

/* تجميع */
h1, h2, h3 {
  font-family: Tahoma, sans-serif;
}

/* أولوية: id يتفوق */
p.notice { color: gray; }       /* وسم + صنف أقوى من وسم */""",
  "codeExplanation": {
    "ar": [
      "كل قاعدة: محدد ثم { خاصية: قيمة; } والفاصلة المنقوطة تفصل الخصائص.",
      ".card بنقطة للأصناف، و#main-title بشباك للمعرف الفريد.",
      "المسافة في .card p تعني \"في أي عمق داخل\"، و> تعني \"ابن مباشر فقط\".",
      "التجميع h1, h2, h3 يكتب القاعدة مرة لثلاثة محددات.",
      "p.notice (وسم وصنف معًا) أقوى من p وحده في نظام الأسبقية.",
      "font-family تقبل قائمة خطوط احتياطية: إن غاب الأول جرّب التالي.",
      "التعليق في CSS بـ /* */ وليس بـ //."
    ],
    "en": [
      "Every rule: a selector, then { property: value; }, with semicolons separating properties.",
      ".card with a dot for classes, and #main-title with a hash for the unique id.",
      "The space in .card p means \"at any depth inside\", while > means \"direct child only\".",
      "Grouping h1, h2, h3 writes the rule once for three selectors.",
      "p.notice (tag plus class together) outranks bare p in the specificity system.",
      "font-family accepts a fallback list: if the first is missing, try the next.",
      "CSS comments use /* */, not //."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان النقطة قبل اسم الصنف أو الشباك قبل المعرف فيتحول المحدد لوسم.",
      "نسيان الفاصلة المنقوطة بين الخصائص فتتعطل القاعدة كلها أو جزء منها.",
      "الاعتماد على style المباشر فيصبح التنسيق مبعثرًا مستحيل الصيانة.",
      "محددات شديدة العمق (div .a .b .c p) هشة تكسرها أي إعادة هيكلة.",
      "استخدام !important لحل كل تعارض فيفسد نظام الأسبقية الطبيعي."
    ],
    "en": [
      "Forgetting the dot before a class name or hash before an id, turning the selector into a tag.",
      "A missing semicolon between properties, breaking all or part of the rule.",
      "Relying on inline style, scattering styling into unmaintainable pieces.",
      "Overly deep selectors (div .a .b .c p), fragile against any restructuring.",
      "Using !important for every conflict, wrecking the natural specificity system."
    ]
  },
  "exercise": {
    "ar": "أنشئ ملف style.css واربطه بصفحتك. اكتب قواعد: كل الفقرات بلون رمادي داكن وتباعد أسطر 1.6، وصنف .highlight بخلفية صفراء، ومعرف #page-title بخط 32px متوسط، وقاعدة تجمع كل العناوين بخط Tahoma. جرّب تعارض قاعدتين على نفس العنصر ولاحظ أيهما يفوز ولماذا.",
    "en": "Create a style.css file and link it to your page. Write rules: all paragraphs in dark gray with 1.6 line-height, a .highlight class with yellow background, a #page-title id at 32px centered, and one rule grouping all headings in Tahoma. Try two conflicting rules on the same element and notice which wins and why."
  },
  "summary": {
    "ar": "CSS تنتقي بالمحددات: وسم و.class و#id ثم التركيب بالمسافة و> والتجميع بفاصلة. الأكثر تحديدًا يفوز عند التعارض، وملف CSS خارجي مربوط بـ link هو الطريق الاحترافي.",
    "en": "CSS selects via selectors: tag, .class, #id, then combining with space and > and grouping with commas. The most specific wins conflicts, and an external CSS file linked with link is the professional way."
  }
},
{
  "explanation": {
    "ar": "الألوان والنصوص أول ما تلمسه العين في أي صفحة. الألوان تُكتب بصيغ عديدة: بالاسم (red)، وبالست عشري (#4f46e5 الأشهر)، وrgb(79, 70, 229)، وrgba بقناة شفافية رابعة من 0 إلى 1. الخاصية color للنص وbackground-color للخلفية. للنصوص عائلة كاملة: font-family لنوع الخط (مع بدائل احتياطية وخطوط عامة مثل sans-serif)، وfont-size للحجم بوحدات px الثابتة أو rem المرنة (نسبة من حجم جذر الصفحة، والأفضل للوصولية)، وfont-weight للسماكة (normal وbold أو أرقام 100-900)، وfont-style للميل. وللتنسيق: text-align للمحاذاة، وline-height لتباعد الأسطر (رقم بلا وحدة نسبة من حجم الخط)، وletter-spacing لتباعد الأحرف، وtext-decoration للزخرفة (none يزيل خط الروابط)، وtext-transform لتحويل حالة الأحرف.",
    "en": "Colors and text are the first things the eye touches on any page. Colors come in many notations: by name (red), hex (#4f46e5, the most common), rgb(79, 70, 229), and rgba with a fourth transparency channel from 0 to 1. The color property is for text and background-color for backgrounds. Text has a full family: font-family for the typeface (with fallbacks and generic families like sans-serif), font-size in fixed px or flexible rem units (relative to the page root size, better for accessibility), font-weight for thickness (normal, bold, or numbers 100-900), and font-style for slant. For formatting: text-align for alignment, line-height for line spacing (a unitless number relative to font size), letter-spacing for character spacing, text-decoration for ornamentation (none removes link underlines), and text-transform for letter case."
  },
  "code": """body {
  font-family: \"Segoe UI\", Tahoma, sans-serif;
  font-size: 16px;
  color: #1f2937;
  background-color: #f9fafb;
}

.hero {
  background-color: rgba(79, 70, 229, 0.1);
  color: rgb(30, 27, 75);
}

h1 {
  font-size: 2rem;          /* ضعف حجم الجذر */
  font-weight: 700;
  letter-spacing: -0.5px;
}

.intro {
  font-size: 1.1rem;
  line-height: 1.8;
  text-align: right;
}

a {
  color: #4f46e5;
  text-decoration: none;
}

.tag {
  font-size: 0.85rem;
  font-weight: bold;
  text-transform: uppercase;
}""",
  "codeExplanation": {
    "ar": [
      "rgba بقيمة شفافية 0.1 تعطي خلفية ملونة خفيفة لا تطغى على النص.",
      "2rem تعني ضعف حجم خط الجذر: تكبر وتصغر مع تفضيلات المستخدم.",
      "font-weight: 700 تعادل bold رقميًا؛ المقياس من 100 للأرفع إلى 900 للأثقل.",
      "line-height: 1.8 بلا وحدة: نسبة من حجم الخط فتظل متناسقة مع أي حجم.",
      "text-decoration: none تنظف الروابط من الخط السفلي الافتراضي.",
      "قائمة الخطوط: المفضل أولًا ثم بدائل، وتنتهي دائمًا بعائلة عامة.",
      "text-transform: uppercase تعرض النص بأحرف كبيرة دون تغيير المحتوى الأصلي."
    ],
    "en": [
      "rgba with 0.1 transparency gives a light colored background that never overpowers text.",
      "2rem means twice the root font size: it scales with the user's preferences.",
      "font-weight: 700 numerically equals bold; the scale runs 100 (thinnest) to 900 (thickest).",
      "line-height: 1.8 is unitless: a ratio of font size, staying consistent at any size.",
      "text-decoration: none cleans links of their default underline.",
      "The font list: favorite first, then fallbacks, always ending with a generic family.",
      "text-transform: uppercase displays text in capitals without changing the original content."
    ]
  },
  "commonMistakes": {
    "ar": [
      "أحجام px ثابتة في كل مكان فتتجاهل الصفحة تفضيلات حجم خط المستخدم.",
      "line-height بوحدة px قد تتكسر عند تغيير حجم الخط؛ النسبة أسلم.",
      "لون نص قريب من لون الخلفية فيضيع التباين وتتعب العين.",
      "اسم لون بدل كود دقيق فتتفاوت الدرجات بين الشاشات والمتصفحات.",
      "نسيان الخط الاحتياطي العام فيسقط التصميم لخط افتراضي قبيح عند غياب المفضل."
    ],
    "en": [
      "Fixed px sizes everywhere, so the page ignores the user's font-size preferences.",
      "line-height in px can break when font size changes; the ratio is safer.",
      "Text color too close to the background, killing contrast and tiring the eye.",
      "A color name instead of a precise code, so shades vary across screens and browsers.",
      "Forgetting the generic fallback font, collapsing the design to an ugly default when the favorite is missing."
    ]
  },
  "exercise": {
    "ar": "نسّق صفحتك الشخصية: اختر خطين (واحد للعناوين وواحد للنصوص) ببدائل احتياطية، ولوحة من ثلاثة ألوان (رئيسي ومحايد وخلفية) بأكواد ست عشرية، وحوّل أحجام النصوص كلها إلى rem. اضبط line-height للفقرات عند 1.8 وجرّب تغييره ولاحظ تأثيره على راحة القراءة.",
    "en": "Style your personal page: pick two fonts (one for headings, one for body) with fallbacks, a palette of three colors (primary, neutral, background) in hex codes, and convert all text sizes to rem. Set paragraph line-height to 1.8, then experiment with it and notice its effect on reading comfort."
  },
  "summary": {
    "ar": "الألوان بأسماء أو hex أو rgb وrgba للشفافية، والنصوص بعائلة font الكاملة وخصائص text للتنسيق. وحدة rem تحترم تفضيلات المستخدم، وقائمة الخطوط تنتهي دومًا ببديل عام.",
    "en": "Colors come by name, hex, or rgb with rgba for transparency; text uses the full font family plus text formatting properties. The rem unit respects user preferences, and a font list always ends with a generic fallback."
  }
},
{
  "explanation": {
    "ar": "نموذج الصندوق (Box Model) هو أهم مفهوم في CSS: كل عنصر على الصفحة صندوق من أربع طبقات متحدة المركز. المحتوى (content) في القلب: النص والصور. حوله padding: حشو داخلي يفسح مسافة بين المحتوى والإطار، وهو جزء من لون خلفية العنصر. ثم border: الإطار نفسه بسماكة ونمط ولون. وأخيرًا margin: هامش خارجي شفاف يدفع العناصر المجاورة بعيدًا. كتابة القيم بأربع صيغ: قيمة واحدة للجهات الأربع، أو قيمتان (عمودي ثم أفقي)، أو أربع قيم بترتيب عقارب الساعة (أعلى، يمين، أسفل، يسار)، أو خاصية لكل جهة مثل margin-top. والنقطة القاتلة: العرض الافتراضي النهائي = width + padding + border، فيفاجأ المبتدئ بصندوق أعرض مما طلب؛ الحل box-sizing: border-box على كل العناصر فتشمل width كل شيء وتصبح الحسابات بديهية.",
    "en": "The Box Model is CSS's most important concept: every element on a page is a box of four concentric layers. Content at the heart: text and images. Around it padding: inner cushioning spacing content from the frame, part of the element's background color. Then border: the frame itself with thickness, style, and color. Finally margin: a transparent outer margin pushing neighboring elements away. Values are written four ways: one value for all four sides, two values (vertical then horizontal), four values clockwise (top, right, bottom, left), or a property per side like margin-top. The killer detail: the default final width = width + padding + border, surprising beginners with a box wider than requested; the fix is box-sizing: border-box on all elements so width includes everything and calculations become intuitive."
  },
  "code": """/* اجعل الحساب بديهيًا للجميع */
*, *::before, *::after {
  box-sizing: border-box;
}

.card {
  width: 300px;             /* مع border-box يشمل كل شيء */
  padding: 20px;            /* حشو داخلي من كل الجهات */
  border: 2px solid #e5e7eb;
  margin: 16px auto;        /* عمودي 16، وأفقي auto = توسيط */
  background: white;
}

.badge {
  padding: 4px 12px;        /* عمودي 4، أفقي 12 */
  border: 1px solid #4f46e5;
  border-radius: 999px;     /* حواف دائرية كاملة */
}

.section {
  margin: 40px 0;           /* فاصل عمودي بين الأقسام */
  padding: 24px;
  border-top: 4px solid #4f46e5;
  border-radius: 8px;
}""",
  "codeExplanation": {
    "ar": [
      "* تستهدف كل العناصر: قاعدة border-box الشهيرة تضبط السلوك مرة واحدة.",
      "مع border-box يبقى الصندوق 300px كما طلبت مهما زاد padding أو border.",
      "margin: 16px auto: القيمة الأولى عمودية والثانية أفقية، وauto يوزع الفراغ فيوسط العنصر.",
      "padding: 4px 12px الأنسب للأزرار والشارات: ضيق عموديًا وأوسع أفقيًا.",
      "border تحتاج ثلاث قيم: سماكة ونمط (solid وdashed وغيرها) ولون.",
      "border-radius يقوس الزوايا، وقيمة كبيرة جدًا تصنع شكل الكبسولة.",
      "الهوامش العمودية المتجاورة تندمج (collapse) فيأخذ الأكبر منهما لا مجموعهما."
    ],
    "en": [
      "* targets every element: the famous border-box rule sets behavior once.",
      "With border-box the box stays 300px as requested however padding or border grow.",
      "margin: 16px auto: the first value is vertical, the second horizontal, and auto distributes space, centering the element.",
      "padding: 4px 12px suits buttons and badges: tight vertically, roomier horizontally.",
      "border needs three values: thickness, style (solid, dashed, and others), and color.",
      "border-radius curves corners, and a very large value makes a capsule shape.",
      "Adjacent vertical margins collapse, taking the larger of the two rather than their sum."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان border-box فتصبح كل حسابات العرض ألغازًا.",
      "توقع أن margin الشفاف يحمل لون الخلفية؛ اللون يتوقف عند حد border.",
      "توسيط عنصر بلوك بـ text-align: center بدل margin: auto.",
      "الخلط بين padding (داخلي يمد الخلفية) وmargin (خارجي شفاف).",
      "حيرة من اندماج الهوامش: هامشان 40px متتاليان لا يعطيان 80px بل 40px."
    ],
    "en": [
      "Forgetting border-box, turning every width calculation into a puzzle.",
      "Expecting transparent margin to carry the background color; the color stops at the border.",
      "Centering a block element with text-align: center instead of margin: auto.",
      "Mixing up padding (inner, extends the background) with margin (outer, transparent).",
      "Confusion at margin collapse: two consecutive 40px margins give 40px, not 80px."
    ]
  },
  "exercise": {
    "ar": "ابنِ ثلاث بطاقات بنفس class: عرض 300px، وحشو 20px، وإطار رمادي رفيع، وزوايا مقوسة، وموسطة أفقيًا بـ margin auto. اجعل إحداها مميزة بإطار علوي سميك بلونك الرئيسي. افتح أدوات المطور وافحص طبقات الصندوق الأربع بالألوان ولاحظ الفرق بينها.",
    "en": "Build three cards sharing one class: 300px width, 20px padding, a thin gray border, rounded corners, and horizontal centering via margin auto. Make one stand out with a thick top border in your primary color. Open developer tools, inspect the box's four colored layers, and notice the difference between them."
  },
  "summary": {
    "ar": "كل عنصر صندوق: محتوى ثم padding داخلي ثم border ثم margin خارجي. القيم تكتب بواحدة أو اثنتين أو أربع باتجاه عقارب الساعة، وbox-sizing: border-box تجعل width تشمل الكل.",
    "en": "Every element is a box: content, then inner padding, then border, then outer margin. Values are written as one, two, or four clockwise, and box-sizing: border-box makes width include everything."
  }
},
{
  "explanation": {
    "ar": "display يحدد كيف يتدفق العنصر: block يحتل السطر كاملًا ويقبل الأبعاد (كالفقرات والأقسام)، وinline يعيش داخل السطر بلا أبعاد فعالة (كالروابط وspan)، وinline-block يجمع المزيتين: يتدفق سطريًا ويقبل العرض والارتفاع والحشو، وnone يخفي العنصر تمامًا ويزيله من التخطيط. أما position فيحدد كيف يُوضع: static الافتراضي بالتدفق الطبيعي، وrelative يزيح العنصر من مكانه الأصلي مع بقاء مكانه محجوزًا، وabsolute يخرجه من التدفق ويثبته بالنسبة لأقرب جد مُموضع (relative غالبًا)، وfixed يثبته بالنسبة لنافذة المتصفح فيبقى مع التمرير (شريط علوي ثابت)، وsticky هجين: يتصرف طبيعيًا حتى يبلغ حدًا فيلتصق. أدوات التموضع top وright وbottom وleft لا تعمل إلا مع position غير static.",
    "en": "display sets how an element flows: block occupies the full line and accepts dimensions (like paragraphs and sections), inline lives inside the line with no effective dimensions (like links and span), inline-block combines both virtues: flowing inline while accepting width, height, and padding, and none hides the element completely, removing it from layout. position sets how an element is placed: static, the default natural flow; relative shifts the element from its original spot while keeping its space reserved; absolute removes it from flow, pinning it to the nearest positioned ancestor (usually relative); fixed pins it to the browser window so it stays during scrolling (a sticky header); sticky is a hybrid: normal until a threshold, then it sticks. The placement tools top, right, bottom, and left work only with non-static position."
  },
  "code": """/* أنواع display */
.nav-item {
  display: inline-block;   /* عناصر القائمة جنبًا إلى جنب بأبعاد */
  padding: 8px 16px;
}
.popup-hidden {
  display: none;           /* مخفي تمامًا */
}

/* التموضع */
.parent {
  position: relative;      /* مرجع لأبنائه المطلقين */
  height: 200px;
}
.corner-badge {
  position: absolute;
  top: 10px;
  left: 10px;              /* يلتصق بزاوية الأب */
}
.header {
  position: fixed;         /* ثابت مع التمرير */
  top: 0;
  right: 0;
  left: 0;
  z-index: 100;            /* فوق باقي العناصر */
}
.toc {
  position: sticky;        /* يلتصق عند بلوغ الحد */
  top: 70px;
}""",
  "codeExplanation": {
    "ar": [
      "inline-block حل وسط: صف واحد من العناصر لكن كل منها صندوق محترم الأبعاد.",
      "display: none يزيل العنصر من التخطيط كليًا، بعكس visibility: hidden الذي يحجز مكانه فارغًا.",
      "absolute يبحث عن أقرب جد بـ position غير static، فإن لم يجد تموضع بالنسبة للصفحة كلها.",
      "fixed يثبت العنصر للشاشة: مثالي لشريط تنقل علوي لا يغيب مع التمرير.",
      "z-index يحكم ترتيب الطبقات: الأعلى رقمًا يظهر فوق.",
      "sticky يلتصق بعد حد معين: مثالي لعناوين الأقسام الطويلة.",
      "fixed يخرج العنصر من التدفق فقد تحتاج padding تعويضي للمحتوى أسفله."
    ],
    "en": [
      "inline-block is a compromise: one row of elements, each a dimension-respecting box.",
      "display: none removes the element from layout entirely, unlike visibility: hidden which reserves its empty space.",
      "absolute seeks the nearest non-static positioned ancestor, falling back to the whole page.",
      "fixed pins the element to the screen: ideal for a header that never disappears while scrolling.",
      "z-index governs layer order: the higher number appears on top.",
      "sticky sticks after a threshold: ideal for long section headings.",
      "fixed removes the element from flow, so the content below may need compensating padding."
    ]
  },
  "commonMistakes": {
    "ar": [
      "top وleft على عنصر static فلا يحدث شيء؛ position أولًا.",
      "absolute يتموضع بالنسبة للصفحة كلها لنسيان relative على الأب.",
      "استخدام fixed لكل شيء فتتكسر الصفحة على الشاشات الصغيرة.",
      "محاولة ضبط عرض عنصر inline؛ لا يستجيب حتى يتغير display.",
      "z-index بلا position فلا أثر له."
    ],
    "en": [
      "top and left on a static element do nothing; position comes first.",
      "absolute positioning against the whole page from a forgotten relative on the parent.",
      "Using fixed for everything, breaking the page on small screens.",
      "Trying to set an inline element's width; it ignores dimensions until display changes.",
      "z-index without position has no effect."
    ]
  },
  "exercise": {
    "ar": "حوّل قائمة تنقلك لعناصر inline-block متجاورة. أضف شارة \"جديد\" بـ absolute في زاوية بطاقة (لا تنس relative على البطاقة). اجعل شريط التنقل fixed أعلى الصفحة مع تعويض المحتوى بـ padding-top، وقسمًا جانبيًا sticky. جرّب التمرير ولاحظ سلوك كل منها.",
    "en": "Turn your navigation list into adjacent inline-block items. Add a \"new\" badge with absolute in a card's corner (don't forget relative on the card). Make the navigation bar fixed at the page top with padding-top compensation for the content, plus a sticky side section. Scroll and notice each one's behavior."
  },
  "summary": {
    "ar": "display يتحكم بالتدفق (block وinline وinline-block وnone)، وposition بالتموضع (relative مرجع وإزاحة، absolute للزوايا، fixed للثبات مع التمرير، sticky للالتصاق). أدوات الاتجاهات تعمل فقط بلا static.",
    "en": "display controls flow (block, inline, inline-block, none), and position controls placement (relative as reference and shift, absolute for corners, fixed for scroll-proof pinning, sticky for sticking). Direction tools work only without static."
  }
}
]
