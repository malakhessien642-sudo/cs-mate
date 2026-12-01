# -*- coding: utf-8 -*-
# Expanded content for CSS lessons 5-8
UPDATES = [
{
  "explanation": {
    "ar": "Flexbox أسهل طريقة لترتيب عناصر في صف أو عمود واحد بمرونة كاملة. بجملة واحدة display: flex على الحاوية يتحول أبناؤها لعناصر مرنة تصطف أفقيًا افتراضيًا، وتتحكم فيهم بخصائص قليلة قوية. flex-direction يقلب الاتجاه (row أفقي، column عمودي). justify-content يوزع العناصر على المحور الرئيسي: center للتوسيط، وspace-between لفراغات متساوية بينها بلا أطراف، وspace-around لفراغات حول كل عنصر. align-items يضبط المحور العمودي: center لتوسيط عمودي حقيقي كان حلمًا مستحيلًا قبل Flexbox. gap يصنع مسافات ثابتة بين العناصر بلا هوامش. flex-wrap يسمح بالالتفاف لسطر جديد عند الضيق. وعلى الأبناء أنفسهم: flex: 1 تجعل العنصر يتمدد ليملأ الفراغ المتاح. القاعدة: Flexbox لبُعد واحد (صف أو عمود)، وللبُعدين معًا نستخدم Grid.",
    "en": "Flexbox is the easiest way to arrange elements in a single row or column with full flexibility. With one declaration, display: flex on the container, its children become flexible items lining up horizontally by default, controlled by a few powerful properties. flex-direction flips the direction (row horizontal, column vertical). justify-content distributes items along the main axis: center for centering, space-between for equal gaps between items with no edges, space-around for gaps around each item. align-items sets the cross axis: center for true vertical centering that was an impossible dream before Flexbox. gap makes fixed spacing between items with no margins. flex-wrap allows wrapping to a new line when tight. On the children themselves: flex: 1 makes an item stretch to fill available space. The rule: Flexbox for one dimension (row or column); for both dimensions together we use Grid."
  },
  "code": """/* شريط تنقل */
.navbar {
  display: flex;
  justify-content: space-between;  /* الشعار يمين والروابط يسار */
  align-items: center;             /* توسيط عمودي */
  gap: 12px;
  padding: 12px 24px;
}

/* بطاقات متجاورة ملفوفة */
.cards {
  display: flex;
  flex-wrap: wrap;      /* التفاف عند ضيق المساحة */
  gap: 16px;
}
.card {
  flex: 1;              /* كل بطاقة تتمدد بالتساوي */
  min-width: 220px;     /* حد أدنى قبل الالتفاف */
}

/* توسيط تام: أسطورة سهلة الآن */
.hero {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  min-height: 60vh;
  text-align: center;
}""",
  "codeExplanation": {
    "ar": [
      "display: flex على الحاوية فقط؛ الأبناء يصبحون مرنين تلقائيًا.",
      "space-between تلصق أول عنصر بالبداية وآخرهم بالنهاية وتوزع الباقي بينهما.",
      "align-items: center توسّط عموديًا: المشكلة التاريخية التي حلها Flexbox.",
      "flex-wrap: wrap مع min-width يصنعان شبكة بطاقات متجاوبة بلا media queries.",
      "flex: 1 اختصار يعني \"خذ حصتك من الفراغ المتاح\"، وبتساوي القيم تتساوى الأحجام.",
      "flex-direction: column تجعل المحور الرئيسي عموديًا فتنقلب دلالات justify وalign.",
      "gap أحدث وأنظف من الهوامش للمسافات بين العناصر المرنة."
    ],
    "en": [
      "display: flex goes on the container only; children become flexible automatically.",
      "space-between glues the first item to the start and the last to the end, distributing the rest between.",
      "align-items: center centers vertically: the historic problem Flexbox solved.",
      "flex-wrap: wrap with min-width makes a responsive card grid with no media queries.",
      "flex: 1 is shorthand for \"take your share of available space\", and equal values mean equal sizes.",
      "flex-direction: column makes the main axis vertical, flipping justify and align meanings.",
      "gap is newer and cleaner than margins for spacing between flex items."
    ]
  },
  "commonMistakes": {
    "ar": [
      "وضع خصائص الحاوية (justify-content) على الأبناء فلا يحدث شيء.",
      "نسيان أن column تقلب المحورين فيعمل justify-content عموديًا فجأة.",
      "هوامش وgap معًا فتتضاعف المسافات؛ اختر واحدًا.",
      "توقع التفاف تلقائي؛ بلا flex-wrap تنكمش العناصر أو تفيض.",
      "استخدام Flexbox لشبكة كاملة ببعدين بينما Grid مصممة لذلك."
    ],
    "en": [
      "Putting container properties (justify-content) on the children, so nothing happens.",
      "Forgetting column flips the axes, so justify-content suddenly works vertically.",
      "Margins plus gap together doubling the spacing; pick one.",
      "Expecting automatic wrapping; without flex-wrap items shrink or overflow.",
      "Using Flexbox for a full two-dimensional grid when Grid is built for that."
    ]
  },
  "exercise": {
    "ar": "أعد بناء شريط تنقلك بـ Flexbox: الشعار طرف والروابط طرف آخر وكلها متوسطة عموديًا. ثم اجعل قسم مهاراتك بطاقات flex-wrap تلتف تلقائيًا، كل بطاقة flex: 1 بحد أدنى 200px. أخيرًا وسّط قسم الترحيب تامًا (عمودي وأفقي) بثلاث خصائص فقط.",
    "en": "Rebuild your navigation bar with Flexbox: logo at one end, links at the other, all vertically centered. Then make your skills section flex-wrap cards that wrap automatically, each flex: 1 with a 200px minimum. Finally, fully center your hero section (vertically and horizontally) with just three properties."
  },
  "summary": {
    "ar": "display: flex يحول الحاوية لنظام مرن: justify-content للمحور الرئيسي، align-items للعمودي، gap للمسافات، flex-wrap للالتفاف، وflex: 1 للتمدد. بعد واحد = Flexbox، بعدان = Grid.",
    "en": "display: flex turns a container into a flexible system: justify-content for the main axis, align-items for the cross, gap for spacing, flex-wrap for wrapping, and flex: 1 for stretching. One dimension means Flexbox; two dimensions mean Grid."
  }
},
{
  "explanation": {
    "ar": "CSS Grid نظام التخطيط الشبكي الكامل: صفوف وأعمدة معًا بتحكم دقيق. تبدأ بـ display: grid على الحاوية ثم ترسم الشبكة: grid-template-columns: 1fr 1fr 1fr تصنع ثلاثة أعمدة متساوية (وحدة fr تعني \"جزء من الفراغ المتاح\"، فـ 2fr 1fr تعطي الأول ضعف الثاني)، وrepeat(3, 1fr) اختصار للتكرار، وgap للمسافات. ويمكن تسمية المناطق بـ grid-template-areas فيصبح التخطيط رسمًا واضحًا داخل الكود نفسه: تكتب \"header header\" ثم \"sidebar main\" وترى الشكل حرفيًا، ثم تسند كل عنصر لمنطقته بـ grid-area. والعناصر تتمدد عبر الخلايا بـ grid-column: span 2. وللتجاوب السحري: repeat(auto-fit, minmax(250px, 1fr)) تصنع أعمدة تتكاثر وتتناقص تلقائيًا حسب عرض الشاشة بلا media query واحدة. Grid للتخطيطات الكبيرة للصفحة، وFlexbox داخل مكوناتها الصغيرة، وهما شريكان لا منافسان.",
    "en": "CSS Grid is the complete grid layout system: rows and columns together with precise control. Start with display: grid on the container, then draw the grid: grid-template-columns: 1fr 1fr 1fr makes three equal columns (the fr unit means \"a share of available space\", so 2fr 1fr gives the first twice the second), repeat(3, 1fr) is a repetition shortcut, and gap sets spacing. Areas can be named with grid-template-areas, turning the layout into a visible drawing inside the code itself: write \"header header\" then \"sidebar main\" and literally see the shape, then assign each element to its area with grid-area. Items stretch across cells with grid-column: span 2. For magical responsiveness: repeat(auto-fit, minmax(250px, 1fr)) makes columns multiply and shrink automatically with screen width, without a single media query. Grid is for big page layouts, Flexbox inside their small components; they are partners, not rivals."
  },
  "code": """/* تخطيط صفحة كامل بالمناطق */
.page {
  display: grid;
  grid-template-areas:
    \"header header\"
    \"sidebar main\"
    \"footer footer\";
  grid-template-columns: 250px 1fr;
  grid-template-rows: auto 1fr auto;
  min-height: 100vh;
  gap: 16px;
}
.header  { grid-area: header; }
.sidebar { grid-area: sidebar; }
.main    { grid-area: main; }
.footer  { grid-area: footer; }

/* معرض صور متجاوب تلقائيًا */
.gallery {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 12px;
}

/* عنصر مميز يمتد */
.featured {
  grid-column: span 2;   /* عرض عمودين */
}""",
  "codeExplanation": {
    "ar": [
      "grid-template-areas ترسم التخطيط نصيًا: كل سطر صف وكل كلمة خلية.",
      "تكرار اسم المنطقة في الخليتين يجعل العنصر يمتد عبرهما.",
      "1fr وحدة مرنة تأخذ حصة من الفراغ بعد خصم الثابت (250px).",
      "grid-template-rows: auto 1fr auto: رأس وذيل بحجم محتواهما والوسط يملأ الباقي.",
      "auto-fit مع minmax: عدد الأعمدة يتغير تلقائيًا حسب العرض المتاح.",
      "span 2 يمدد العنصر عبر خليتين متجاورتين.",
      "min-height: 100vh تجعل التخطيط بطول الشاشة على الأقل."
    ],
    "en": [
      "grid-template-areas draws the layout textually: each line a row, each word a cell.",
      "Repeating an area name across two cells stretches the element over them.",
      "1fr is a flexible unit taking a share of space after fixed sizes (250px) are deducted.",
      "grid-template-rows: auto 1fr auto: header and footer at content height, the middle filling the rest.",
      "auto-fit with minmax: the column count changes automatically with available width.",
      "span 2 stretches the element across two adjacent cells.",
      "min-height: 100vh makes the layout at least screen-height."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان تعريف grid-area لكل عنصر فتتكدس تلقائيًا بعيدًا عن رسمك.",
      "اسم منطقة في areas لا يطابق أي grid-area فيظهر فراغ غامض.",
      "استخدام Grid لصف أزرار واحد؛ Flexbox أبسط للبعد الواحد.",
      "أعمدة بأحجام px ثابتة فقط فتكسر التجاوب؛ امزج الثابت مع fr.",
      "توقع أن auto-fit يحتفظ بأعمدة فارغة؛ هو يطويها بعكس auto-fill."
    ],
    "en": [
      "Forgetting grid-area for each element, so they stack automatically away from your drawing.",
      "An area name in areas matching no grid-area, producing a mysterious gap.",
      "Using Grid for a single row of buttons; Flexbox is simpler for one dimension.",
      "Columns in fixed px only, breaking responsiveness; mix fixed with fr.",
      "Expecting auto-fit to keep empty columns; it collapses them, unlike auto-fill."
    ]
  },
  "exercise": {
    "ar": "أعد بناء تخطيط صفحتك كاملة بـ Grid والمناطق المسماة: header وsidebar وmain وfooter. اجمع الشريط الجانبي 250px والمحتوى 1fr. ثم حوّل قسم مشاريعك لمعرض repeat(auto-fit, minmax(220px, 1fr)) مع بطاقة أولى مميزة بـ span 2. صغّر النافذة ولاحظ الأعمدة تتكيف.",
    "en": "Rebuild your whole page layout with Grid and named areas: header, sidebar, main, footer. Set the sidebar to 250px and content to 1fr. Then turn your projects section into a repeat(auto-fit, minmax(220px, 1fr)) gallery with a featured first card at span 2. Shrink the window and watch the columns adapt."
  },
  "summary": {
    "ar": "Grid ترسم صفوفًا وأعمدة: template-columns بوحدة fr، وareas ترسم التخطيط نصيًا، وspan للامتداد، وauto-fit مع minmax للتجاوب الذاتي. Grid للهيكل الكبير وFlexbox للمكونات الداخلية.",
    "en": "Grid draws rows and columns: template-columns with the fr unit, areas drawing the layout textually, span for stretching, and auto-fit with minmax for self-responsiveness. Grid is for the big skeleton, Flexbox for inner components."
  }
},
{
  "explanation": {
    "ar": "التصميم المتجاوب (Responsive) يعني موقعًا واحدًا يتأقلم مع كل شاشة: موبايل وتابلت وكمبيوتر. أداته المركزية media queries: قواعد CSS تُطبق فقط عند تحقق شرط كعرض الشاشة. الفلسفة الصحيحة هي Mobile First: اكتب التنسيق الأساسي للموبايل أولًا (عمود واحد، أحجام مريحة)، ثم أضف @media (min-width: 768px) لتوسيعه للشاشات الأكبر تدريجيًا. نقاط الكسر الشائعة: 768px للتابلت و1024px للكمبيوتر. ومعها ممارسات أساسية: وحدات مرنة (% وrem وfr بدل px الثابتة)، وصور بـ max-width: 100% فلا تفيض أبدًا، وmeta viewport في head إلزامية وإلا تجاهل الموبايل كل media queries. ولا تنس اختبار التجاوب: وضع الجهاز في أدوات المطور يحاكي أي شاشة في ثانية.",
    "en": "Responsive design means one site adapting to every screen: mobile, tablet, and desktop. Its central tool is media queries: CSS rules applied only when a condition like screen width holds. The right philosophy is Mobile First: write the base styling for mobile first (one column, comfortable sizes), then add @media (min-width: 768px) to widen it gradually for bigger screens. Common breakpoints: 768px for tablets and 1024px for desktops. Alongside come core practices: flexible units (%, rem, fr instead of fixed px), images with max-width: 100% so they never overflow, and the meta viewport tag in head, mandatory or mobile ignores all media queries. Don't forget responsive testing: device mode in developer tools simulates any screen in a second."
  },
  "code": """/* في head بـ HTML - إلزامية */
<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">

/* الأساس: موبايل أولًا */
.container {
  padding: 16px;
}
.cards {
  display: grid;
  grid-template-columns: 1fr;    /* عمود واحد */
  gap: 12px;
}
h1 { font-size: 1.5rem; }
img { max-width: 100%; height: auto; }

/* تابلت: 768px فأكثر */
@media (min-width: 768px) {
  .container { padding: 24px; }
  .cards { grid-template-columns: 1fr 1fr; }
  h1 { font-size: 2rem; }
}

/* كمبيوتر: 1024px فأكثر */
@media (min-width: 1024px) {
  .container {
    max-width: 1100px;
    margin: 0 auto;              /* توسيط في الشاشات العريضة */
  }
  .cards { grid-template-columns: repeat(3, 1fr); }
  h1 { font-size: 2.5rem; }
}""",
  "codeExplanation": {
    "ar": [
      "meta viewport تخبر الموبايل أن يعرض بعرض الجهاز الحقيقي لا بعرض افتراضي مكبّر.",
      "القواعد خارج media queries هي تنسيق الموبايل: الأبسط والأساس.",
      "min-width تعني \"هذا العرض فأكثر\" فتتراكم التحسينات مع كبر الشاشة.",
      "كل نقطة كسر تضيف تعديلات فوق السابق دون إعادة كتابة كل شيء.",
      "max-width: 100% على الصور تمنعها من تجاوز حاويتها مهما صغرت الشاشة.",
      "max-width مع margin: auto نمط الحاوية الذهبي: محتوى موسّط لا يتمدد بلا حد.",
      "ترتيب القواعد مهم: الشاشات الأكبر بعد الأصغر لأن الأخيرة تفوز عند التساوي."
    ],
    "en": [
      "meta viewport tells mobile to render at the device's real width, not a zoomed-out virtual one.",
      "Rules outside media queries are the mobile styling: the simplest foundation.",
      "min-width means \"this width or more\", so improvements stack as screens grow.",
      "Each breakpoint adds adjustments on top without rewriting everything.",
      "max-width: 100% on images stops them from exceeding their container however small the screen.",
      "max-width with margin: auto is the golden container pattern: centered content that never stretches endlessly.",
      "Rule order matters: bigger screens after smaller ones, since later rules win ties."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان meta viewport فيبدو الموقع مصغرًا بعيدًا على الموبايل.",
      "التصميم للكمبيوتر أولًا ثم محاولة عصره في الموبايل لاحقًا؛ ابدأ صغيرًا.",
      "max-width بدل min-width فتنعكس الفلسفة وتتشابك القواعد.",
      "أحجام px جامدة للحاويات فتفيض عن شاشة الموبايل.",
      "عناصر كثيرة بأحجام ثابتة بلا اختبار حقيقي على عرض 375px."
    ],
    "en": [
      "Forgetting meta viewport, so the site looks tiny and distant on mobile.",
      "Designing for desktop first then squeezing into mobile later; start small.",
      "max-width instead of min-width, inverting the philosophy and tangling the rules.",
      "Rigid px sizes for containers, overflowing the mobile screen.",
      "Many fixed-size elements with no real testing at 375px width."
    ]
  },
  "exercise": {
    "ar": "حوّل صفحتك للفلسفة الصحيحة: تأكد من meta viewport، واجعل التنسيق الأساسي بعمود واحد، ثم أضف نقطتي كسر: عمودين عند 768px وثلاثة عند 1024px مع حاوية موسطة بعرض أقصى 1100px. اختبر بوضع الجهاز في أدوات المطور عبر ثلاثة أحجام: 375 و768 و1440.",
    "en": "Convert your page to the right philosophy: confirm meta viewport, make the base styling one column, then add two breakpoints: two columns at 768px and three at 1024px with a centered container at max 1100px. Test with device mode in developer tools at three sizes: 375, 768, and 1440."
  },
  "summary": {
    "ar": "التجاوب يبدأ بالموبايل أولًا ثم @media (min-width) للتوسع التدريجي، مع وحدات مرنة وصور max-width: 100% وmeta viewport إلزامية. اختبر دائمًا بأدوات المطور على أحجام متعددة.",
    "en": "Responsiveness starts mobile-first, then @media (min-width) for gradual expansion, with flexible units, max-width: 100% images, and mandatory meta viewport. Always test with developer tools at multiple sizes."
  }
},
{
  "explanation": {
    "ar": "اللمسات الأخيرة التي تحول الصفحة من ثابتة إلى حية. transitions تجعل تغيّر أي خاصية انسيابيًا بدل القفز الفجائي: transition: all 0.3s ease تنعّم كل شيء خلال 0.3 ثانية بمنحنى سرعة طبيعي، والأفضل تحديد الخصائص بالاسم (background-color 0.3s) لأداء أسرع. المحدد hover يطبق قواعد عند مرور الفأرة فوق العنصر: غيّر لون الزر أو ارفعه قليلًا بـ transform: translateY(-2px). ومتغيرات CSS (--main-color: #4f46e5) تعرّف قيمة مرة في :root وتستعملها في كل مكان بـ var(--main-color): غيّر لون الموقع كله بسطر واحد. الثلاثة معًا يصنعون واجهة احترافية: ألوان متسقة بالمتغيرات، وتفاعل بـ hover، ونعومة بـ transitions. اجعل التحولات قصيرة (0.2-0.3 ثانية): الأبطأ يثقل والأسرع يفقد أثره.",
    "en": "The finishing touches turning a page from static to alive. transitions make any property change smoothly instead of jumping: transition: all 0.3s ease smooths everything over 0.3 seconds with a natural speed curve, and naming the properties (background-color 0.3s) is better for performance. The hover selector applies rules when the mouse passes over an element: change the button's color or lift it slightly with transform: translateY(-2px). And CSS variables (--main-color: #4f46e5) define a value once in :root and use it everywhere with var(--main-color): change the whole site's color with one line. Together the three make a professional interface: consistent colors via variables, interaction via hover, and smoothness via transitions. Keep transitions short (0.2-0.3 seconds): slower feels heavy, faster loses its effect."
  },
  "code": """:root {
  --main-color: #4f46e5;
  --main-dark: #3730a3;
  --text-color: #1f2937;
  --radius: 12px;
  --shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.btn {
  background: var(--main-color);
  color: white;
  padding: 10px 24px;
  border: none;
  border-radius: var(--radius);
  cursor: pointer;
  transition: background 0.3s ease, transform 0.2s ease;
}
.btn:hover {
  background: var(--main-dark);
  transform: translateY(-2px);
}

.card {
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
}

a {
  color: var(--main-color);
  transition: color 0.2s;
}
a:hover { color: var(--main-dark); }""",
  "codeExplanation": {
    "ar": [
      ":root جذر الصفحة: مكان تعريف المتغيرات العامة لتصل لكل العناصر.",
      "--main-color اسم مخصص يبدأ بشرطتين، وvar() تستدعيه في أي خاصية.",
      "transition تكتب على الحالة الطبيعية لا على hover: الخاصية ثم المدة ثم المنحنى.",
      "تحديد خصائص بعينها في transition أفضل أداءً من all.",
      "translateY(-2px) ترفع العنصر قليلًا فيبدو وكأنه يستجيب للمس.",
      "cursor: pointer تظهر يد الفأرة فوق الزر فتلمح لقابلية الضغط.",
      "تغيير قيمة --main-color مرة واحدة يعيد تلوين الموقع كله."
    ],
    "en": [
      ":root is the page root: where global variables are defined to reach every element.",
      "--main-color is a custom name starting with two dashes, called by var() in any property.",
      "transition goes on the normal state, not on hover: property, duration, curve.",
      "Naming specific properties in transition performs better than all.",
      "translateY(-2px) lifts the element slightly, making it feel touch-responsive.",
      "cursor: pointer shows the mouse hand over the button, hinting at clickability.",
      "Changing --main-color once recolors the entire site."
    ]
  },
  "commonMistakes": {
    "ar": [
      "كتابة transition على hover: تعمل ذهابًا وتقفز رجوعًا؛ مكانها الحالة الطبيعية.",
      "مدد طويلة (ثانية فأكثر) تجعل الواجهة بطيئة ثقيلة.",
      "تعريف المتغير داخل عنصر عميق فيختفي عن باقي الصفحة؛ :root مكانه.",
      "نسيان var() وكتابة اسم المتغير مجردًا فلا يعمل.",
      "hover على عناصر الموبايل: لا فأرة هناك، فلا تجعل وظيفة أساسية تعتمد عليه."
    ],
    "en": [
      "Writing transition on hover: it works going in and jumps back; its place is the normal state.",
      "Long durations (a second or more) making the interface slow and heavy.",
      "Defining the variable inside a deep element, hiding it from the rest of the page; :root is its place.",
      "Forgetting var() and writing the variable name bare, so it does nothing.",
      "hover on mobile elements: no mouse there, so never let a core function depend on it."
    ]
  },
  "exercise": {
    "ar": "جدد صفحتك باللمسات الأخيرة: عرّف خمسة متغيرات في :root (لونان ولون نص ونصف قطر وظل) واستبدل بها كل القيم المكررة. أضف transition ناعمة وأثر hover رافعًا لكل زر وبطاقة ورابط. غيّر اللون الرئيسي بسطر واحد وتأكد أن الموقع كله تبعك.",
    "en": "Renew your page with finishing touches: define five variables in :root (two colors, a text color, a radius, a shadow) and replace every repeated value with them. Add smooth transitions and a lifting hover effect to every button, card, and link. Change the primary color with one line and confirm the whole site follows."
  },
  "summary": {
    "ar": "المتغيرات في :root توحد القيم وتغيرها من مكان واحد، وhover يضيف التفاعل، وtransition على الحالة الطبيعية ينعّم كل تغيير. ثلاثتها معًا تحول التصميم الثابت لواجهة حية متسقة.",
    "en": "Variables in :root unify values and change them from one place, hover adds interaction, and transition on the normal state smooths every change. Together the three turn a static design into a living, consistent interface."
  }
}
]
