# -*- coding: utf-8 -*-
# Expanded content for JavaScript lessons 15-20 (applied by array order)
UPDATES = [
{
  "explanation": {
    "ar": "كل الأرقام في JavaScript من نوع number واحد، ولها دوال مفيدة: toFixed(2) لتنسيق الخانات العشرية، وNumber.isInteger() للفحص، وتحويل النصوص بـ Number() وparseInt() كما تعلمنا. كائن Math يوفر الرياضيات الجاهزة: Math.round للتقريب وMath.floor للأسفل وMath.ceil للأعلى وMath.max وMath.min وMath.abs، وأشهرها Math.random() التي ترجع رقمًا عشوائيًا بين 0 و1 نحوله لأي مدى نريده. وللتواريخ كائن Date: new Date() يلتقط اللحظة الحالية، ومنه نستخرج السنة والشهر واليوم بدوال getFullYear وgetMonth وgetDate، مع ملاحظة أن الشهور تُعد من صفر (يناير = 0). التعامل مع التواريخ بدقة أعمق يحتاج مكتبات، لكن الأساسيات تكفي لمعظم الاستخدامات اليومية.",
    "en": "All numbers in JavaScript are one number type, with handy methods: toFixed(2) for decimal formatting, Number.isInteger() for checking, and text conversion with Number() and parseInt() as we learned. The Math object offers ready math: Math.round for rounding, Math.floor down, Math.ceil up, Math.max, Math.min, Math.abs, and most famously Math.random(), which returns a random number between 0 and 1 that we scale to any range we want. For dates there is the Date object: new Date() captures the current moment, from which we extract the year, month, and day with getFullYear, getMonth, and getDate, noting that months count from zero (January = 0). Serious date work calls for libraries, but the basics cover most everyday uses."
  },
  "code": """// تنسيق الأرقام
let price = 99.456;
console.log(price.toFixed(2));       // "99.46"
console.log(Number.isInteger(10));   // true

// كائن Math
console.log(Math.round(4.6));   // 5
console.log(Math.floor(4.9));   // 4
console.log(Math.ceil(4.1));    // 5
console.log(Math.max(3, 9, 5)); // 9
console.log(Math.abs(-7));      // 7

// رقم عشوائي من 1 إلى 10
let randomNum = Math.floor(Math.random() * 10) + 1;
console.log(randomNum);

// التواريخ
let now = new Date();
console.log(now.getFullYear());  // السنة
console.log(now.getMonth());     // الشهر (يناير = 0)
console.log(now.getDate());      // يوم الشهر
console.log(now.getDay());       // يوم الأسبوع (الأحد = 0)

let birthday = new Date(2007, 1, 1);  // 1 فبراير 2007
console.log(birthday.getFullYear());""",
  "codeExplanation": {
    "ar": [
      "toFixed(2) ترجع نصًا منسقًا بخانتين عشريتين، مثالية للأسعار والعملات.",
      "Math.floor يحذف الكسر دائمًا للأسفل، وMath.ceil يرفع للأعلى، وMath.round للأقرب.",
      "Math.random() ترجع قيمة من 0 (شامل) إلى 1 (غير شامل) في كل نداء.",
      "الوصفة Math.floor(Math.random() * 10) + 1 تحول المدى لأرقام صحيحة من 1 إلى 10.",
      "new Date() بلا وسائط تعني الآن، وnew Date(2007, 1, 1) تبني تاريخًا محددًا.",
      "الشهر الثاني وسيطًا هو 1 وليس 2 لأن العد يبدأ من صفر: يناير 0 وفبراير 1.",
      "getDay() ترجع يوم الأسبوع رقمًا حيث الأحد 0 والسبت 6."
    ],
    "en": [
      "toFixed(2) returns text formatted to two decimal places, ideal for prices and currencies.",
      "Math.floor always rounds down, Math.ceil rounds up, and Math.round goes to the nearest.",
      "Math.random() returns a value from 0 (inclusive) to 1 (exclusive) on every call.",
      "The recipe Math.floor(Math.random() * 10) + 1 scales the range to whole numbers from 1 to 10.",
      "new Date() with no arguments means now, and new Date(2007, 1, 1) builds a specific date.",
      "The second argument month is 1, not 2, because counting starts at zero: January is 0 and February is 1.",
      "getDay() returns the weekday as a number where Sunday is 0 and Saturday is 6."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان أن الشهور تبدأ من صفر في Date فيظهر التاريخ متأخرًا شهرًا.",
      "توقع أن toFixed ترجع رقمًا؛ ترجع نصًا وحوّله بـ Number() إن احتجت الحساب بعده.",
      "استخدام Math.random() وحيدة لتوليد رقم من 1 لـ 10؛ قد ترجع 0.99 فتحتاج floor والمدى.",
      "الخلط بين getDate() (يوم الشهر) وgetDay() (يوم الأسبوع).",
      "تخزين تاريخ كسلسلة عمليات على now دون نسخه؛ الكائنات تتغير بالمرجع."
    ],
    "en": [
      "Forgetting months start at zero in Date, so the date comes out a month late.",
      "Expecting toFixed to return a number; it returns text, so convert with Number() if you need math after it.",
      "Using Math.random() alone to generate 1-10; it can return 0.99, so you need floor and the range.",
      "Mixing up getDate() (day of month) with getDay() (day of week).",
      "Storing a date then mutating through the same reference; objects change by reference."
    ]
  },
  "exercise": {
    "ar": "اكتب كود لعبة نرد: متغيران player وcomputer يأخذ كل منهما رقمًا عشوائيًا من 1 إلى 6، ثم اطبع الرقمين ومن فاز أو \"تعادل\". بعدها اطبع تاريخ اليوم بصيغة \"اليوم/الشهر/السنة\" منتبهًا لإضافة 1 للشهر.",
    "en": "Write dice game code: two variables player and computer each get a random number from 1 to 6, then print both numbers and who won or \"Tie\". Then print today's date as \"day/month/year\", remembering to add 1 to the month."
  },
  "summary": {
    "ar": "Math توفر التقريب والقيم العشوائية والعمليات الجاهزة، وtoFixed تنسق الأرقام للعرض. Date يلتقط اللحظات ويستخرج مكوناتها مع قاعدة الشهور من صفر.",
    "en": "Math provides rounding, random values, and ready operations, while toFixed formats numbers for display. Date captures moments and extracts their parts, with the months-from-zero rule."
  }
},
{
  "explanation": {
    "ar": "DOM (Document Object Model) هو تمثيل المتصفح للصفحة كشجرة كائنات حية: كل وسم HTML يصبح كائنًا نقرؤه ونعدله بـ JavaScript، وهنا تلتقي اللغة بالصفحات الحقيقية. نصل للعناصر بعدة طرق: document.getElementById() للمعرف الفريد، وquerySelector() بأي محدد CSS مثل \".card\" أو \"#title\" وترجع أول مطابقة، وquerySelectorAll() ترجع كل المطابقات كقائمة. بعد الوصول نقرأ المحتوى بـ textContent أو نغيره بالإسناد، ونعدل التنسيق بـ element.style، ونضيف ونحذف أصناف CSS بـ classList.add() وremove() وtoggle(). وننشئ عناصر جديدة بـ createElement() ونلحقها بالصفحة بـ appendChild(). مع هذه الأدوات تصبح الصفحة كلها قابلة للبرمجة: تغيير نصوص وإظهار وإخفاء وبناء قوائم ديناميكيًا.",
    "en": "The DOM (Document Object Model) is the browser's representation of the page as a live tree of objects: every HTML tag becomes an object we read and modify with JavaScript, and this is where the language meets real pages. We reach elements in several ways: document.getElementById() for the unique id, querySelector() with any CSS selector like \".card\" or \"#title\" returning the first match, and querySelectorAll() returning all matches as a list. Once reached, we read content with textContent or change it by assignment, adjust styling with element.style, and add or remove CSS classes with classList.add(), remove(), and toggle(). We create new elements with createElement() and attach them to the page with appendChild(). With these tools the whole page becomes programmable: changing text, showing and hiding, and building lists dynamically."
  },
  "code": """// لنفترض صفحة فيها <h1 id="title">Old</h1>

// الوصول للعناصر
let title = document.getElementById("title");
let firstCard = document.querySelector(".card");
let allItems = document.querySelectorAll("li");

// قراءة وتغيير المحتوى
console.log(title.textContent);
title.textContent = "New Title!";

// تغيير التنسيق والأصناف
title.style.color = "tomato";
title.classList.add("highlight");
title.classList.toggle("hidden");

// إنشاء عنصر جديد وإلحاقه
let li = document.createElement("li");
li.textContent = "Added by JavaScript";
document.querySelector("ul").appendChild(li);

// المرور على مجموعة عناصر
allItems.forEach(item => {
  console.log(item.textContent);
});""",
  "codeExplanation": {
    "ar": [
      "getElementById(\"title\") تبحث عن المعرف الفريد بدون علامة #.",
      "querySelector(\".card\") تقبل نفس محددات CSS: نقطة للكلاس و# للمعرف واسم الوسم مباشرة.",
      "querySelectorAll ترجع NodeList تشبه المصفوفة وتدعم forEach.",
      "textContent يقرأ ويكتب النص الخام، وهو أأمن من innerHTML الذي ينفذ وسوم HTML.",
      "element.style.color يعدل تنسيقًا مباشرًا، لكن الأفضل غالبًا تبديل أصناف CSS بـ classList.",
      "createElement() تنشئ العنصر في الذاكرة، ولا يظهر حتى نلحقه بـ appendChild() أو append().",
      "كل تغيير على DOM ينعكس فورًا على ما يراه المستخدم دون إعادة تحميل."
    ],
    "en": [
      "getElementById(\"title\") searches for the unique id with no # sign.",
      "querySelector(\".card\") accepts the same selectors as CSS: a dot for classes, # for ids, and bare tag names.",
      "querySelectorAll returns a NodeList resembling an array that supports forEach.",
      "textContent reads and writes raw text, safer than innerHTML which executes HTML tags.",
      "element.style.color edits styling directly, but toggling CSS classes with classList is often better.",
      "createElement() builds the element in memory; it does not appear until attached with appendChild() or append().",
      "Every DOM change reflects instantly on what the user sees, with no page reload."
    ]
  },
  "commonMistakes": {
    "ar": [
      "كتابة getElementById(\"#title\") بالعلامة #؛ هذه الدالة تريد الاسم وحده.",
      "تشغيل الكود قبل تحميل الصفحة؛ ضع السكريبت آخر body أو استخدم defer.",
      "استخدام innerHTML مع نص من المستخدم فيفتح بابًا لهجمات XSS.",
      "توقع أن querySelectorAll ترجع مصفوفة كاملة؛ استخدم [...list] لتحويلها إن احتجت map.",
      "نسيان إلحاق العنصر الجديد بالصفحة فيبقى في الذاكرة غير مرئي."
    ],
    "en": [
      "Writing getElementById(\"#title\") with the # sign; this method wants the bare name.",
      "Running code before the page loads; place the script at the end of body or use defer.",
      "Using innerHTML with user-provided text, opening the door to XSS attacks.",
      "Expecting querySelectorAll to return a full array; use [...list] to convert it if you need map.",
      "Forgetting to attach the new element to the page, leaving it invisible in memory."
    ]
  },
  "exercise": {
    "ar": "أنشئ صفحة HTML بسيطة فيها عنوان بمعرف title وقائمة فارغة ul وزر. بـ JavaScript: غيّر نص العنوان لاسمك، وأضف ثلاثة عناصر li لقائمة هواياتك، واجعل العنوان يتغير لونه عند إضافة كل عنصر.",
    "en": "Create a simple HTML page with a heading of id title, an empty ul list, and a button. With JavaScript: change the heading text to your name, add three li items of your hobbies, and make the heading change color with each added item."
  },
  "summary": {
    "ar": "DOM يحول الصفحة لكائنات حية: نصل إليها بـ getElementById وquerySelector، ونغيرها بـ textContent وclassList، ونبني عناصر جديدة بـ createElement وappendChild. هذا هو الجسر بين JavaScript والويب الحقيقي.",
    "en": "The DOM turns a page into live objects: we reach them with getElementById and querySelector, change them with textContent and classList, and build new ones with createElement and appendChild. This is the bridge between JavaScript and the real web."
  }
},
{
  "explanation": {
    "ar": "الأحداث (events) هي نبض الصفحات التفاعلية: نقرة زر، كتابة في حقل، تحريك الفأرة، إرسال نموذج، تحميل الصفحة. نستمع لأي حدث بـ addEventListener() التي تأخذ اسم الحدث ودالة تُنفذ عند وقوعه: button.addEventListener(\"click\", handleClick). الدالة تستقبل كائن الحدث event الذي يحمل تفاصيل: أي عنصر أطلقه event.target، وأي زر ضُغط، وإحداثيات النقرة. مع النماذج نستخدم event.preventDefault() لمنع السلوك الافتراضي مثل إعادة تحميل الصفحة عند الإرسال. ويمكن لعنصر واحد أن يستمع لأحداث كثيرة، ولحدث واحد أن يشغل دوال عديدة. فكرة \"لا تسأل الصفحة باستمرار، بل دعها تناديك عندما يحدث شيء\" هي أساس البرمجة بالأحداث.",
    "en": "Events are the pulse of interactive pages: a button click, typing in a field, moving the mouse, submitting a form, loading the page. We listen to any event with addEventListener(), which takes the event name and a function to run when it fires: button.addEventListener(\"click\", handleClick). The function receives an event object carrying details: which element fired it (event.target), which key was pressed, click coordinates. With forms we use event.preventDefault() to stop default behavior like the page reloading on submit. One element can listen to many events, and one event can trigger many functions. The idea of \"don't keep asking the page; let it call you when something happens\" is the foundation of event-driven programming."
  },
  "code": """// لنفترض <button id="btn">Click me</button> و<input id="nameInput">

let btn = document.getElementById("btn");

// الاستماع للنقر
btn.addEventListener("click", function(event) {
  console.log("Clicked!", event.target);
  btn.textContent = "Clicked ✓";
});

// بسهمية أقصر
btn.addEventListener("dblclick", () => {
  console.log("Double clicked");
});

// حدث الكتابة في حقل
let input = document.getElementById("nameInput");
input.addEventListener("input", (event) => {
  console.log("Current value:", event.target.value);
});

// نموذج مع منع السلوك الافتراضي
let form = document.querySelector("form");
form.addEventListener("submit", (event) => {
  event.preventDefault();   // لا تعيد تحميل الصفحة
  console.log("Form data:", input.value);
});""",
  "codeExplanation": {
    "ar": [
      "addEventListener(\"click\", fn) تربط الدالة بالحدث دون أن تنفذها الآن؛ تنفذ عند وقوعه فقط.",
      "الدالة المسماة أو السهمية كلاهما يصلح، والسهمية أشهر في الكود الحديث.",
      "event.target هو العنصر الذي وقع عليه الحدث فعليًا.",
      "event.target.value يقرأ ما كتبه المستخدم في الحقل لحظة الحدث.",
      "حدث input يشتعل مع كل حرف يُكتب، مناسب للبحث الفوري والتحقق المباشر.",
      "preventDefault() مع submit يمنع إعادة التحميل لنعالج البيانات بـ JavaScript.",
      "توجد أحداث كثيرة: mouseover وkeydown وscroll وload بنفس الأسلوب تمامًا."
    ],
    "en": [
      "addEventListener(\"click\", fn) binds the function to the event without running it now; it runs only when the event fires.",
      "Named functions or arrows both work, and arrows are more common in modern code.",
      "event.target is the element the event actually happened on.",
      "event.target.value reads what the user typed in the field at the moment of the event.",
      "The input event fires with every typed character, suiting live search and instant validation.",
      "preventDefault() with submit stops the reload so we handle the data with JavaScript.",
      "Many events exist: mouseover, keydown, scroll, and load, all used in exactly the same way."
    ]
  },
  "commonMistakes": {
    "ar": [
      "كتابة addEventListener(\"click\", handleClick()) بأقواس فتنفذ الدالة فورًا بدل ربطها.",
      "نسيان preventDefault() مع النماذج فتُعاد تحميل الصفحة وتضيع البيانات.",
      "ربط المستمع قبل وجود العنصر في الصفحة فيرجع null ويفشل الربط.",
      "تكرار ربط نفس المستمع داخل حلقة فيتضاعف تنفيذه.",
      "استخدام onlick القديمة ونحوها؛ addEventListener أمرن وتدعم مستمعين متعددين."
    ],
    "en": [
      "Writing addEventListener(\"click\", handleClick()) with parentheses, running the function now instead of binding it.",
      "Forgetting preventDefault() with forms, so the page reloads and the data is lost.",
      "Binding the listener before the element exists, so it returns null and the binding fails.",
      "Re-binding the same listener inside a loop, multiplying its executions.",
      "Using the old onclick style; addEventListener is more flexible and supports multiple listeners."
    ]
  },
  "exercise": {
    "ar": "ابنِ عداد نقاط: زران + و- وعنصر يعرض الرقم الحالي يبدأ من صفر. كل نقرة + تزيد الرقم وتلونه أخضر، وكل نقرة - تنقصه وتلونه أحمر إن صار سالبًا. أضف حقلًا نصيًا يحدّث عنوان الصفحة أثناء الكتابة بحدث input.",
    "en": "Build a score counter: + and - buttons and an element showing the current number starting at zero. Each + click raises the number and colors it green, and each - click lowers it, coloring it red when negative. Add a text field that updates the page heading as you type with the input event."
  },
  "summary": {
    "ar": "addEventListener تربط دوال بأحداث الصفحة فتستجيب للمستخدم لحظيًا، وكائن event يحمل تفاصيل ما حدث، وpreventDefault() يوقف السلوك الافتراضي عند الحاجة. البرمجة بالأحداث هي روح تفاعلية الويب.",
    "en": "addEventListener binds functions to page events so they respond to the user instantly, the event object carries the details of what happened, and preventDefault() stops default behavior when needed. Event-driven programming is the soul of web interactivity."
  }
},
{
  "explanation": {
    "ar": "منذ 2015 (ES6) تطورت JavaScript بميزات صارت أساس الكود الحديث. أهمها: let وconst اللتان تعرفهما، والدوال السهمية =>، وtemplate literals بالعلامة `. والتفريغ (destructuring) يستخرج قيم الكائنات والمصفوفات لمتغيرات في سطر: const {name, age} = student. وعامل النشر ... (spread) ينسخ ويدمج المصفوفات والكائنات: [...arr1, ...arr2]. والمعاملات الافتراضية والباقية (rest) في الدوال. وfor...of للمرور على القيم. هذه الميزات ليست كماليات: أي مشروع حديث أو مكتبة مثل React مبنية عليها بالكامل، وفهمها يجعل قراءة الكود الاحترافي طبيعية بدل أن تبدو رموزًا غامضة.",
    "en": "Since 2015 (ES6), JavaScript has evolved with features that became the foundation of modern code. The most important: let and const which you know, arrow functions =>, and template literals with backticks. Destructuring pulls values from objects and arrays into variables in one line: const {name, age} = student. The spread operator ... copies and merges arrays and objects: [...arr1, ...arr2]. And default and rest parameters in functions. And for...of for looping over values. These features are not luxuries: any modern project or library like React is built entirely on them, and understanding them makes professional code read naturally instead of looking like cryptic symbols."
  },
  "code": """// تفريغ الكائنات
const student = { name: "Malak", age: 19, city: "Cairo" };
const { name, age } = student;
console.log(name, age);

// تفريغ المصفوفات
const colors = ["red", "green", "blue"];
const [first, , third] = colors;
console.log(first, third);   // red blue

// النشر spread: نسخ ودمج
const arr1 = [1, 2];
const arr2 = [...arr1, 3, 4];
console.log(arr2);           // [1, 2, 3, 4]

const updated = { ...student, age: 20 };
console.log(updated.age);    // 20

// المعامل الباقي rest
const sum = (...nums) => nums.reduce((s, n) => s + n, 0);
console.log(sum(1, 2, 3, 4));   // 10

// سلسلة اختيارية ?.
const user = { profile: null };
console.log(user.profile?.name);   // undefined بلا خطأ""",
  "codeExplanation": {
    "ar": [
      "const {name, age} = student تنشئ متغيرين بنفس اسمي الخاصيتين وتسحب قيمتيهما.",
      "في تفريغ المصفوفة الترتيب هو الحكم، والفاصلة الفارغة تتخطى عنصرًا.",
      "...arr1 تنشر عناصر المصفوفة داخل الجديدة، فينتج نسخة مستقلة عن الأصل.",
      "{ ...student, age: 20 } ينسخ كل الخصائص ثم يستبدل age: نمط أساسي في React.",
      "...nums في المعاملات تجمع كل القيم الممررة في مصفوفة واحدة (عكس النشر).",
      "?. الاختيارية تتوقف بأمان وترجع undefined بدل رمي خطأ عندما يكون الوسيط null.",
      "const في السطر الأول لا تمنع تعديل محتوى الكائن، بل تمنع إعادة إسناد المتغير نفسه."
    ],
    "en": [
      "const {name, age} = student creates two variables named after the properties and pulls their values.",
      "In array destructuring order rules, and an empty comma skips an item.",
      "...arr1 spreads the array's items into the new one, producing a copy independent of the original.",
      "{ ...student, age: 20 } copies every property then overrides age: a core React pattern.",
      "...nums in parameters gathers every passed value into one array (the reverse of spreading).",
      "The optional ?. chain stops safely and returns undefined instead of throwing when the middle is null.",
      "const on the first line does not prevent editing the object's content, only reassigning the variable itself."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الخلط بين ... للنشر (فك العناصر) وrest (جمعها)؛ الاتجاه يحدده مكانها.",
      "تفريغ خاصية غير موجودة وتوقع خطأ؛ ترجع undefined بصمت.",
      "ظن أن النشر ينسخ العمق كله؛ ينسخ مستوى واحد فقط والكائنات الداخلية تبقى مشتركة.",
      "نسيان اسم الخاصية يجب أن يطابق في تفريغ الكائن: {n} لن تجد name.",
      "الإفراط في ?. حتى تختفي أخطاء حقيقية كان يجب أن تظهر."
    ],
    "en": [
      "Mixing up ... as spread (unpacking) and rest (gathering); its location decides the direction.",
      "Destructuring a missing property and expecting an error; it silently returns undefined.",
      "Assuming spread copies all depth; it copies one level only and inner objects stay shared.",
      "Forgetting the property name must match in object destructuring: {n} will not find name.",
      "Overusing ?. until real errors that should have surfaced disappear."
    ]
  },
  "exercise": {
    "ar": "لديك كائن course به title وlevel ومصفوفة lessons. فرّغ title وlevel في متغيرين واطبعهما. أنشئ نسخة جديدة من الكائن بمستوى \"Advanced\" دون تعديل الأصل باستخدام النشر. ثم اكتب دالة سهمية تقبل أي عدد من الأرقام بـ rest وترجع أكبرها.",
    "en": "You have a course object with title, level, and a lessons array. Destructure title and level into variables and print them. Create a new copy of the object with level \"Advanced\" without touching the original, using spread. Then write an arrow function accepting any count of numbers via rest and returning the largest."
  },
  "summary": {
    "ar": "ميزات ES6 الحديثة — التفريغ والنشر وrest والسلسلة الاختيارية — تجعل الكود أقصر وأوضح، وهي أساس كل أطر العمل الحديثة. أتقنها هنا وستقرأ كود المحترفين بلا حواجز.",
    "en": "Modern ES6 features, destructuring, spread, rest, and optional chaining, make code shorter and clearer, and they are the foundation of every modern framework. Master them here and professional code reads without barriers."
  }
},
{
  "explanation": {
    "ar": "الأخطاء نوعان: أخطاء تمنع الكود من العمل أصلًا (SyntaxError تكتشف قبل التشغيل)، وأخطاء أثناء التشغيل (runtime) مثل ReferenceError لمتغير غير موجود وTypeError لعملية على نوع خاطئ. نحمي الكود المحفوف بالخطر بـ try...catch: يُنفذ try وإن وقع خطأ يقفز لـ catch حاملًا كائن الخطأ الذي يحمل message مفيدة، وfinally تعمل دائمًا للتنظيف. ويمكن رمي أخطاءنا بـ throw new Error(\"message\") عند مدخلات غير منطقية. والتصحيح (debugging) مهارة مستقلة: console.log في النقاط الحرجة يكشف قيم المتغيرات، ورسالة الخطأ في Console تخبرك بالملف ورقم السطر ونوع المشكلة، ونقاط التوقف (breakpoints) في تبويب Sources توقف التنفيذ سطرًا سطرًا لتفحص كل شيء.",
    "en": "Errors come in two kinds: errors that prevent code from running at all (SyntaxError, caught before execution), and runtime errors like ReferenceError for a missing variable and TypeError for an operation on the wrong type. We protect risky code with try...catch: try runs, and if an error occurs, execution jumps to catch carrying an error object with a useful message, while finally always runs for cleanup. We can also throw our own errors with throw new Error(\"message\") for illogical input. And debugging is a skill of its own: console.log at critical points reveals variable values, the error message in the Console names the file, line number, and problem type, and breakpoints in the Sources tab pause execution line by line so you can inspect everything."
  },
  "code": """// try...catch أساسية
try {
  let data = JSON.parse("{broken json}");
} catch (error) {
  console.log("Failed:", error.message);
} finally {
  console.log("Attempt finished");
}

// رمي خطأ مخصص
function setAge(age) {
  if (age < 0 || age > 150) {
    throw new Error("Invalid age: " + age);
  }
  return age;
}

try {
  setAge(-5);
} catch (e) {
  console.log(e.message);   // Invalid age: -5
}

// التصحيح بالطباعة الذكية
function average(nums) {
  console.log("input:", nums);              // نقطة فحص
  let total = nums.reduce((s, n) => s + n, 0);
  console.log("total:", total);
  return total / nums.length;
}
console.log(average([10, 20, 30]));""",
  "codeExplanation": {
    "ar": [
      "try تحوي الكود الخطير، وأول خطأ يوقفها وينتقل فورًا لـ catch.",
      "error.message رسالة الخطأ النصية، وerror.name نوعه مثل SyntaxError.",
      "finally تعمل في الحالتين: نجاح أو فشل، مكانها تنظيف الموارد.",
      "throw new Error() تصنع خطأ برسالتك توقف التنفيذ كأي خطأ مدمج.",
      "setAge ترفض القيم غير المنطقية مبكرًا بدل أن تفسد الحسابات لاحقًا (fail fast).",
      "طباعة المدخلات والقيم الوسيطة بـ console.log أسرع طريقة لتتبع النتائج الخاطئة.",
      "رسالة الخطأ في Console قابلة للنقر وتنقلك للسطر المعيب مباشرة."
    ],
    "en": [
      "try holds the risky code, and the first error stops it and jumps straight to catch.",
      "error.message is the error's text, and error.name its type, like SyntaxError.",
      "finally runs in both cases, success or failure; its place is resource cleanup.",
      "throw new Error() creates an error with your message, halting execution like any built-in error.",
      "setAge rejects illogical values early instead of letting them corrupt later calculations (fail fast).",
      "Printing inputs and intermediate values with console.log is the fastest way to trace wrong results.",
      "The error message in the Console is clickable and takes you straight to the faulty line."
    ]
  },
  "commonMistakes": {
    "ar": [
      "catch فارغة تبتلع الخطأ بصمت فيستحيل معرفة ما حدث.",
      "وضع برنامج كامل في try واحدة؛ ضع فقط الأسطر المحفوفة بالخطر.",
      "تجاهل رقم السطر في رسالة الخطأ وهو أقصر طريق للحل.",
      "رمي نص عادي throw \"error\" بدل كائن Error فتفقد message وstack.",
      "الاعتماد على الطباعة وحدها مع أخطاء متشابكة؛ جرّب breakpoints للفحص خطوة بخطوة."
    ],
    "en": [
      "An empty catch that silently swallows the error, making it impossible to know what happened.",
      "Wrapping a whole program in one try; include only the risky lines.",
      "Ignoring the line number in the error message, which is the shortest path to the fix.",
      "Throwing plain text throw \"error\" instead of an Error object, losing message and stack.",
      "Relying on printing alone with tangled bugs; try breakpoints for step-by-step inspection."
    ]
  },
  "exercise": {
    "ar": "اكتب دالة divide(a, b) ترمي خطأ \"Cannot divide by zero\" عندما تكون b صفرًا، وترجع الناتج غير ذلك. نادها داخل try...catch ثلاث مرات: بقيمتين صحيحتين، وبصفر، وبنص بدل رقم، واطبع النتيجة أو رسالة الخطأ في كل مرة مع finally يطبع \"انتهت المحاولة\".",
    "en": "Write a divide(a, b) function that throws \"Cannot divide by zero\" when b is zero and returns the result otherwise. Call it inside try...catch three times: with two valid numbers, with zero, and with text instead of a number, printing the result or the error message each time, with a finally that prints \"Attempt finished\"."
  },
  "summary": {
    "ar": "try...catch يحمي الكود الخطير وfinally ينظف دائمًا، وthrow يرمي أخطاء مخصصة للمدخلات غير المنطقية. رسائل الأخطاء وconsole.log وbreakpoints أدوات التصحيح الثلاث التي لا غنى عنها.",
    "en": "try...catch protects risky code and finally always cleans up, while throw raises custom errors for illogical input. Error messages, console.log, and breakpoints are the three debugging tools you cannot do without."
  }
},
{
  "explanation": {
    "ar": "بعض العمليات تأخذ وقتًا: جلب بيانات من خادم، قراءة ملف، انتظار مؤقت. JavaScript لا تتوقف وتنتظر (لأنها ذات خيط واحد)، بل تعمل بلا تزامن (asynchronous): تبدأ العملية وتكمل عملها، وعندما تنتهي العملية تنفذ ما طلبناه. الآلية الحديثة هي Promise: وعد بنتيجة مستقبلية إما نجاح أو فشل. نستهلكه بصيغة async/await الأنيقة: نعلّم الدالة بـ async ونضع await قبل العملية فيتوقف هذا السطر فقط حتى تصل النتيجة دون تجميد الصفحة. والدالة async ترجع Promise دائمًا، ونلتقط أخطاء العمليات غير المتزامنة بـ try...catch عادي حول await. وأشهر استخدام حقيقي هو fetch() لجلب البيانات من الخوادم: fetch ترجع Promise، وresponse.json() أيضًا، فنستخدم await مرتين.",
    "en": "Some operations take time: fetching data from a server, reading a file, waiting on a timer. JavaScript does not stop and wait (being single-threaded); it works asynchronously: it starts the operation and carries on, and when the operation finishes it runs what we asked. The modern mechanism is the Promise: a promise of a future result, either success or failure. We consume it with the elegant async/await syntax: mark the function async and place await before the operation, so that line alone pauses until the result arrives without freezing the page. An async function always returns a Promise, and we catch async errors with ordinary try...catch around await. The most common real use is fetch() for getting data from servers: fetch returns a Promise, and response.json() does too, so we use await twice."
  },
  "code": """// مؤقت بسيط بـ Promise
const wait = (ms) => new Promise(resolve => setTimeout(resolve, ms));

// async/await
async function main() {
  console.log("Start");
  await wait(2000);            // انتظر ثانيتين
  console.log("After 2 seconds");
}
main();

// جلب بيانات حقيقية بـ fetch
async function loadUsers() {
  try {
    const response = await fetch("https://jsonplaceholder.typicode.com/users");
    const users = await response.json();
    console.log(users.length, "users loaded");
    console.log(users[0].name);
  } catch (error) {
    console.log("Network failed:", error.message);
  }
}
loadUsers();

// Promise.all لعمليات متوازية
async function loadBoth() {
  const [users, posts] = await Promise.all([
    fetch("https://jsonplaceholder.typicode.com/users").then(r => r.json()),
    fetch("https://jsonplaceholder.typicode.com/posts").then(r => r.json())
  ]);
  console.log(users.length, posts.length);
}""",
  "codeExplanation": {
    "ar": [
      "Promise يمثل نتيجة لم تصل بعد: pending ثم إما fulfilled (نجاح) أو rejected (فشل).",
      "setTimeout(resolve, ms) ينادي resolve بعد المدة فتكتمل الوعود.",
      "كلمة async قبل الدالة تسمح باستخدام await داخلها وتجعلها ترجع Promise.",
      "await يوقف تنفيذ هذه الدالة فقط حتى تصل النتيجة، وباقي الصفحة حية وتستجيب.",
      "fetch() ترجع Promise بالاستجابة، وresponse.json() ترجع Promise بالبيانات الجاهزة؛ لذلك await مرتين.",
      "try...catch حول await تلتقط أخطاء الشبكة والفشل كأي كود عادي.",
      "Promise.all تشغل عمليات كثيرة معًا وتنتظر اكتمالها جميعًا، أسرع من انتظارها واحدة تلو الأخرى."
    ],
    "en": [
      "A Promise represents a result not yet arrived: pending, then either fulfilled (success) or rejected (failure).",
      "setTimeout(resolve, ms) calls resolve after the duration, completing the promise.",
      "The async keyword before a function allows await inside it and makes it return a Promise.",
      "await pauses this function only until the result arrives, while the rest of the page stays alive and responsive.",
      "fetch() returns a Promise of the response, and response.json() returns a Promise of the ready data; hence two awaits.",
      "try...catch around await catches network and failure errors like any ordinary code.",
      "Promise.all runs many operations together and waits for all of them, faster than awaiting them one by one."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان await فتتعامل مع Promise نفسه بدل نتيجته وتظهر [object Promise].",
      "استخدام await داخل دالة غير معلمة بـ async فيحدث SyntaxError.",
      "نسيان await الثانية مع response.json() فتحصل على Promise بدل البيانات.",
      "ظن أن الكود بعد fetch ينتظرها تلقائيًا؛ بلا await يتنفذ قبل وصول البيانات.",
      "عدم التقاط أخطاء الشبكة؛ fetch لا يرمي خطأ عند 404 بل عند فشل الاتصال نفسه فافحص response.ok."
    ],
    "en": [
      "Forgetting await, so you handle the Promise itself instead of its result and see [object Promise].",
      "Using await inside a function not marked async, which raises a SyntaxError.",
      "Skipping the second await with response.json(), getting a Promise instead of the data.",
      "Assuming code after fetch waits for it automatically; without await it runs before the data arrives.",
      "Not catching network errors; fetch throws only on connection failure, not on 404, so check response.ok."
    ]
  },
  "exercise": {
    "ar": "اكتب دالة async تجلب قائمة المهام من https://jsonplaceholder.typicode.com/todos وتطبع أول خمس مهام مكتملة (completed === true) باستخدام filter وslice. غلّفها بـ try...catch، وأضف await wait(1000) قبل الجلب واطبع \"جاري التحميل...\" حتى يرى المستخدم ما يحدث.",
    "en": "Write an async function that fetches the todo list from https://jsonplaceholder.typicode.com/todos and prints the first five completed ones (completed === true) using filter and slice. Wrap it in try...catch, add await wait(1000) before fetching, and print \"Loading...\" so the user sees what is happening."
  },
  "summary": {
    "ar": "العمليات البطيئة تعمل بلا تزامن عبر Promises، وصيغة async/await تجعلها تقرأ ككود عادي: await ينتظر النتيجة دون تجميد الصفحة، وtry...catch يلتقط الفشل. fetch مع await مرتين هو نمط جلب البيانات القياسي.",
    "en": "Slow operations run asynchronously through Promises, and the async/await syntax makes them read like ordinary code: await waits for the result without freezing the page, and try...catch catches failure. fetch with two awaits is the standard data-fetching pattern."
  }
}
]
