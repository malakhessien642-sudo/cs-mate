# -*- coding: utf-8 -*-
# Expanded content for JavaScript lessons 1-7 (applied by array order)
UPDATES = [
{
  "explanation": {
    "ar": "JavaScript هي لغة المتصفح: كل صفحة تفاعلية زرتها تعتمد عليها. بينما HTML يبني هيكل الصفحة وCSS يجمّلها، JavaScript هي التي تجعلها حية: أزرار تستجيب، قوائم تتحرك، بيانات تُجلب دون إعادة تحميل. ظهرت عام 1995 داخل متصفح Netscape، واليوم تعمل في كل متصفح وعلى الخوادم بـ Node.js وفي تطبيقات الموبايل وسطح المكتب. تُنفَّذ مباشرة داخل المتصفح دون تثبيت أي شيء: افتح أدوات المطور (F12) ثم تبويب Console واكتب الكود وشاهد النتيجة فورًا. في هذا المسار سنتعلم أساسيات اللغة ثم التعامل مع صفحات الويب الفعلية عبر DOM.",
    "en": "JavaScript is the language of the browser: every interactive page you have visited depends on it. While HTML builds the page's structure and CSS styles it, JavaScript makes it alive: responsive buttons, moving menus, data fetched without reloading. It appeared in 1995 inside the Netscape browser, and today it runs in every browser, on servers with Node.js, and in mobile and desktop apps. It executes right inside your browser with nothing to install: open developer tools (F12), go to the Console tab, type code, and see results instantly. In this track we learn the language fundamentals and then how to work with real web pages through the DOM."
  },
  "code": """// أول كود JavaScript لك
console.log("Hello, World!");

// تنبيه منبثق في المتصفح
alert("Welcome to CS Mate!");

// عمليات حسابية مباشرة
console.log(10 + 5);
console.log("2" + "3");   // 23 انتبه!

// تجربة سريعة في Console المتصفح
// اضغط F12 ثم اكتب: 5 * 8""",
  "codeExplanation": {
    "ar": [
      "console.log() تطبع في وحدة تحكم المتصفح (Console) وهي أداة المطور الأولى للتجربة والتتبع.",
      "alert() تعرض نافذة منبثقة برسالة، وتستخدم للتجارب السريعة فقط وليس في المواقع الحقيقية.",
      "السطر الذي يبدأ بـ // تعليق يتجاهله المتصفح، ونستخدمه لشرح الكود.",
      "console.log(10 + 5) يحسب أولًا ثم يطبع 15 لأن الأرقام بلا اقتباس.",
      "\"2\" + \"3\" ناتجها \"23\" لأن علامة + مع النصوص تعني الدمج وليس الجمع.",
      "كل سطر ينتهي بفاصلة منقوطة ; وهي اختيارية في JavaScript لكن الالتزام بها عادة جيدة.",
      "لا نحتاج ملفات في البداية: تبويب Console في أدوات المطور يكفي لتجربة كل أمثلة الدرس."
    ],
    "en": [
      "console.log() prints to the browser's console, the developer's first tool for experimenting and tracing.",
      "alert() shows a popup message; it is for quick experiments only, not real websites.",
      "A line starting with // is a comment the browser ignores; we use comments to explain code.",
      "console.log(10 + 5) calculates first, then prints 15 because the numbers are unquoted.",
      "\"2\" + \"3\" results in \"23\" because + with strings means joining, not adding.",
      "Every line ends with a semicolon ; which is optional in JavaScript but a good habit to keep.",
      "We need no files at first: the Console tab in developer tools is enough to try every example in this lesson."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الخلط بين console.log وalert؛ الأولى للمطور والثانية توقف الصفحة برسالة منبثقة.",
      "نسيان أن + مع النصوص تدمج ولا تجمع، فتكون \"2\" + \"3\" تساوي \"23\".",
      "كتابة Console.Log بأحرف كبيرة؛ JavaScript حساسة لحالة الأحرف.",
      "البحث عن الناتج في الصفحة نفسها؛ ناتج console.log يظهر في Console فقط.",
      "نسيان علامة الاقتباس الختامية حول النص فيظهر SyntaxError."
    ],
    "en": [
      "Mixing up console.log and alert; the first is for developers, the second halts the page with a popup.",
      "Forgetting that + joins strings instead of adding, so \"2\" + \"3\" equals \"23\".",
      "Writing Console.Log in capitals; JavaScript is case-sensitive.",
      "Looking for output on the page itself; console.log output appears only in the Console.",
      "Forgetting the closing quote around text, which raises a SyntaxError."
    ]
  },
  "exercise": {
    "ar": "افتح Console في متصفحك (F12) واكتب ثلاثة أسطر: تطبع اسمك، ثم عمرك، ثم ناتج 7 * 6. جرّب بعدها \"10\" + 5 ولاحظ النتيجة، واكتب تعليقًا يشرح لماذا ظهرت هكذا.",
    "en": "Open your browser's Console (F12) and type three lines: print your name, then your age, then the result of 7 * 6. Then try \"10\" + 5, notice the result, and write a comment explaining why it came out that way."
  },
  "summary": {
    "ar": "JavaScript لغة المتصفح التي تضيف التفاعل للصفحات، وتعمل فورًا من تبويب Console دون تثبيت. console.log() هي أداتنا الأولى للطباعة والتجربة.",
    "en": "JavaScript is the browser's language that adds interactivity to pages, and it runs instantly from the Console tab with no installation. console.log() is our first tool for printing and experimenting."
  }
},
{
  "explanation": {
    "ar": "المتغير حاوية نخزن فيها قيمة باسم نستخدمه لاحقًا. في JavaScript الحديثة نعرّف المتغيرات بكلمتين: let للمتغير الذي سيتغير، وconst للثابت الذي لن يتغير، وكلمة var القديمة ستقابلها في كود قديم لكن تجنبها في كودك. الأنواع الأساسية: number للأرقام كلها (صحيحة وعشرية بلا فرق)، وstring للنصوص، وboolean للقيمتين true وfalse، بالإضافة إلى undefined لمتغير لم تُسند له قيمة بعد، وnull لقيمة فارغة مقصودة. الدالة typeof تخبرك بنوع أي قيمة. وكما في Python، اختر أسماء معبرة بصيغة camelCase مثل studentName: تبدأ بحرف صغير وكل كلمة جديدة بحرف كبير.",
    "en": "A variable is a container that stores a value under a name we reuse later. In modern JavaScript we declare variables with two words: let for a variable that will change, and const for one that will not; the older var shows up in old code but avoid it in yours. The basic types are: number for all numbers (whole and decimal alike), string for text, boolean for true and false, plus undefined for a variable not yet assigned, and null for a deliberately empty value. The typeof operator tells you any value's type. And as in Python, pick expressive names in camelCase like studentName: starting lowercase with each new word capitalized."
  },
  "code": """// let للمتغير و const للثابت
let name = "Malak";
let age = 19;
const COUNTRY = "Egypt";

// الأنواع الأساسية
let score = 95.5;          // number
let isActive = true;       // boolean
let city;                  // undefined
let middleName = null;     // null مقصودة

console.log(typeof score);       // "number"
console.log(typeof name);        // "string"
console.log(typeof isActive);    // "boolean"
console.log(typeof city);        // "undefined"

// تحديث let مسموح، وتحديث const ممنوع
age = 20;
console.log(age);
// COUNTRY = "France";         // خطأ!""",
  "codeExplanation": {
    "ar": [
      "let age = 19 تنشئ متغيرًا يمكن تغييره لاحقًا بإسناد جديد.",
      "const COUNTRY ثابت: محاولة تغييره تسبب TypeError، واستخدمه كخيار افتراضي حتى تحتاج التغيير.",
      "كل الأرقام في JavaScript نوع واحد number سواء 19 أو 95.5.",
      "city بدون قيمة تكون undefined تلقائيًا، أما null فنضعها بأنفسنا لنقول \"لا قيمة عمدًا\".",
      "typeof يرجع اسم النوع كنص، مفيد جدًا عند تتبع الأخطاء.",
      "age = 20 بلا let: التعريف مرة واحدة فقط، وبعدها نسند قيمًا جديدة بالاسم وحده.",
      "الأسماء بصيغة camelCase: studentName وليس student_name كما في Python."
    ],
    "en": [
      "let age = 19 creates a variable that can be changed later with a new assignment.",
      "const COUNTRY is constant: reassigning it raises a TypeError. Use const by default until you need change.",
      "All numbers in JavaScript are one number type, whether 19 or 95.5.",
      "city without a value is automatically undefined, while null is set by us to say \"deliberately no value\".",
      "typeof returns the type's name as text, very useful when tracing errors.",
      "age = 20 has no let: declaration happens once, then we assign new values by name alone.",
      "Names use camelCase: studentName, not student_name as in Python."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام let لكل شيء؛ ابدأ بـ const ولا تتحول لـ let إلا عند الحاجة الفعلية للتغيير.",
      "إعادة تعريف نفس المتغير بـ let مرتين في نفس النطاق فيحدث SyntaxError.",
      "الخلط بين undefined (لم تُسند قيمة) وnull (قيمة فارغة مقصودة).",
      "نسيان أن typeof null يرجع \"object\"، وهي علة تاريخية مشهورة في اللغة.",
      "استخدام var في كود جديد؛ له سلوكيات قديمة مربكة في النطاق."
    ],
    "en": [
      "Using let for everything; start with const and switch to let only when you actually need change.",
      "Redeclaring the same variable with let twice in one scope, which raises a SyntaxError.",
      "Mixing up undefined (never assigned) with null (deliberately empty).",
      "Forgetting that typeof null returns \"object\", a famous historical quirk of the language.",
      "Using var in new code; it has confusing old scoping behaviors."
    ]
  },
  "exercise": {
    "ar": "عرّف ثلاثة متغيرات: اسمك بـ const، وعمرك بـ let، وعدد ساعات نومك الليلة الماضية. اطبع نوع كل واحد بـ typeof، ثم زد عمرك سنة واطبع الجملة \"سأكون في العام القادم X سنة\" باستخدام المتغير.",
    "en": "Declare three variables: your name with const, your age with let, and how many hours you slept last night. Print each one's type with typeof, then increase your age by one and print the sentence \"Next year I will be X years old\" using the variable."
  },
  "summary": {
    "ar": "نعرّف المتغيرات بـ let للمتغير وconst للثابت، والأنواع الأساسية number وstring وboolean مع undefined وnull. القاعدة: const أولًا، وlet عند الحاجة فقط.",
    "en": "We declare variables with let for changeable ones and const for fixed ones, and the basic types are number, string, and boolean alongside undefined and null. The rule: const first, let only when needed."
  }
},
{
  "explanation": {
    "ar": "العمليات في JavaScript قريبة مما تعرفه: الجمع + والطرح - والضرب * والقسمة / وباقي القسمة % والأس **. الفرق الأهم عن Python أن القسمة / واحدة فقط وترجع دائمًا الناتج الدقيق (7 / 2 يساوي 3.5)، ولا توجد قسمة صحيحة بـ // بل نستخدم Math.floor() عند الحاجة. وللمقارنة مجموعة عوامل: > و< و>= و<=، والمساواة لها قصة مهمة: == تقارن مع تحويل الأنواع تلقائيًا فيكون \"5\" == 5 صحيحًا، بينما === تقارن القيمة والنوع معًا فيكون \"5\" === 5 خطأ. القاعدة الذهبية: استخدم === و!== دائمًا لتجنب مفاجآت التحويل التلقائي. ولدمج الشروط نستخدم && (و) و|| (أو) و! (نفي).",
    "en": "JavaScript operators are close to what you know: addition +, subtraction -, multiplication *, division /, remainder %, and exponent **. The key difference from Python is that / is the only division and always returns the exact result (7 / 2 is 3.5); there is no // floor division, so we use Math.floor() when needed. For comparison we have >, <, >=, <=, and equality has an important story: == compares with automatic type conversion, so \"5\" == 5 is true, while === compares value and type together, so \"5\" === 5 is false. The golden rule: always use === and !== to avoid conversion surprises. To combine conditions we use && (and), || (or), and ! (not)."
  },
  "code": """// العمليات الحسابية
console.log(7 + 3);    // 10
console.log(7 / 2);    // 3.5
console.log(7 % 2);    // 1 باقي القسمة
console.log(2 ** 10);  // 1024

// المقارنة: == مقابل ===
console.log(5 == "5");    // true تحويل تلقائي
console.log(5 === "5");   // false النوع مختلف
console.log(5 === 5);     // true
console.log(5 !== 3);     // true

// عوامل منطقية
let age = 19;
let hasId = true;
console.log(age >= 18 && hasId);   // true
console.log(age < 13 || age > 60); // false
console.log(!hasId);               // false

// اختصارات التحديث
let score = 10;
score += 5;
score *= 2;
console.log(score);   // 30""",
  "codeExplanation": {
    "ar": [
      "القسمة / ترجع الناتج الدقيق دائمًا، ولعدد صحيح استخدم Math.floor(7 / 2).",
      "% يرجع باقي القسمة، وn % 2 === 0 هو فحص الأرقام الزوجية القياسي.",
      "== تحوّل الأنواع قبل المقارنة فينجذب المبتدئون لنتائج غريبة مثل \"5\" == 5.",
      "=== لا تحوّل شيئًا: القيمة والنوع يجب أن يتطابقا، وهي الاختيار الآمن دائمًا.",
      "&& ترجع true فقط إذا صح الطرفان، و|| يكفي فيها صحة طرف واحد.",
      "! تقلب القيمة المنطقية: !true تساوي false.",
      "score += 5 اختصار لـ score = score + 5 وتوجد -= و*= و/= بنفس الأسلوب."
    ],
    "en": [
      "Division / always returns the exact result; for a whole number use Math.floor(7 / 2).",
      "% returns the remainder, and n % 2 === 0 is the standard even-number check.",
      "== converts types before comparing, luring beginners into weird results like \"5\" == 5.",
      "=== converts nothing: value and type must both match, and it is always the safe choice.",
      "&& returns true only when both sides hold, while || needs just one side.",
      "! flips the Boolean value: !true is false.",
      "score += 5 is shorthand for score = score + 5, and -=, *=, /= work the same way."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام == بدل === فتمر مقارنات غير مقصودة مثل 0 == \"\".",
      "كتابة = واحدة في الشرط بدل === فيُخزَّن المتغير بدل المقارنة.",
      "توقع وجود // للقسمة الصحيحة كما في Python؛ هنا هي بداية تعليق!",
      "نسيان أن \"10\" + 5 يساوي \"105\" بينما \"10\" - 5 يساوي 5، لأن - تحول النص لرقم و+ تدمج.",
      "الخلط بين && و&؛ الثانية عملية على البتات وليست منطقية."
    ],
    "en": [
      "Using == instead of ===, letting unintended comparisons pass like 0 == \"\".",
      "Writing a single = in a condition instead of ===, which assigns the variable instead of comparing.",
      "Expecting // floor division like Python; here it starts a comment!",
      "Forgetting that \"10\" + 5 is \"105\" while \"10\" - 5 is 5, because - converts text to a number while + joins.",
      "Mixing up && with &; the second is a bitwise operation, not a logical one."
    ]
  },
  "exercise": {
    "ar": "خزّن رقمين في متغيرين، ثم اطبع: مجموعهما وحاصل ضربهما وباقي قسمة الأول على الثاني. بعدها اطبع نتائج المقارنات التالية بـ ===: هل الأول أكبر من الثاني؟ وهل هما متساويان؟ وهل الأول زوجي؟",
    "en": "Store two numbers in two variables, then print: their sum, their product, and the remainder of dividing the first by the second. Then print the results of these comparisons with ===: is the first greater than the second? Are they equal? Is the first even?"
  },
  "summary": {
    "ar": "العمليات الحسابية مألوفة مع قسمة واحدة دقيقة وباقي قسمة % وأس **. للمقارنة استخدم === و!== دائمًا، وادمج الشروط بـ && و|| و!.",
    "en": "Arithmetic operators are familiar with one exact division, remainder %, and exponent **. For comparison always use === and !==, and combine conditions with &&, ||, and !."
  }
},
{
  "explanation": {
    "ar": "في بيئة المتصفح نستقبل مدخلات المستخدم بعدة طرق: prompt() تعرض نافذة تطلب نصًا، وحقول HTML (وهي الطريقة الحقيقية في المواقع وسنصل إليها مع DOM)، وكلاهما يرجع نصًا string دائمًا. هنا تظهر أهمية التحويل بين الأنواع: Number() تحول النص لرقم (وترجع NaN إن فشل التحويل)، وString() تحول أي قيمة لنص، وBoolean() تحول لقيمة منطقية مع قاعدة مهمة: القيم \"الفارغة\" مثل 0 و\"\" وnull وundefined تتحول لـ false وما عداها true. وبدائل سريعة ستقابلها كثيرًا: parseInt() وparseFloat() لاستخراج رقم من بداية نص مثل \"42px\". ومعرفة typeof بعد التحويل تؤكد أن كل شيء صار كما تريد.",
    "en": "In the browser we take user input in several ways: prompt() shows a dialog asking for text, and HTML fields (the real way on websites, which we reach with the DOM); both always return a string. That is where type conversion matters: Number() converts text to a number (returning NaN if conversion fails), String() converts any value to text, and Boolean() converts to a Boolean with an important rule: \"empty\" values like 0, \"\", null, and undefined become false and everything else becomes true. Quick alternatives you will meet often: parseInt() and parseFloat() extract a number from the start of text like \"42px\". And checking typeof after conversion confirms everything became what you wanted."
  },
  "code": """// prompt يرجع نصًا دائمًا
let input = prompt("Enter your age:");
console.log(typeof input);   // "string"

// التحويل لرقم
let age = Number(input);
console.log(typeof age);     // "number"
console.log(age + 1);

// تحويلات أخرى
console.log(Number("42"));      // 42
console.log(Number("abc"));     // NaN
console.log(String(100));       // "100"
console.log(parseInt("42px"));  // 42
console.log(parseFloat("3.5kg")); // 3.5

// Boolean وقاعدة القيم الفارغة
console.log(Boolean(0));        // false
console.log(Boolean(""));       // false
console.log(Boolean("hello"));  // true
console.log(Boolean(7));        // true""",
  "codeExplanation": {
    "ar": [
      "prompt() توقف التنفيذ حتى يكتب المستخدم وتضغط OK، وترجع ما كتبه كنص أو null إن ضغط Cancel.",
      "Number(\"42\") تحول النص لرقم حقيقي يمكن جمعه ومقارنته.",
      "NaN تعني Not a Number وتظهر عندما يفشل التحويل، ويمكن فحصها بـ Number.isNaN().",
      "parseInt(\"42px\") يقرأ الأرقام من بداية النص ويتوقف عند أول حرف غير رقمي.",
      "String(100) تحول الرقم لنص \"100\" لدمجه بأمان في الرسائل.",
      "Boolean() تطبق قاعدة بسيطة: 0 و\"\" وnull وundefined وNaN كلها false والباقي true.",
      "عند جمع مدخل نصي برقم مباشرة تحصل على دمج نصي، لذلك التحويل خطوة لا تُنسى."
    ],
    "en": [
      "prompt() pauses until the user types and presses OK, returning their text, or null if they press Cancel.",
      "Number(\"42\") converts text into a real number that can be added and compared.",
      "NaN means Not a Number and appears when conversion fails; check it with Number.isNaN().",
      "parseInt(\"42px\") reads digits from the start of the text and stops at the first non-digit.",
      "String(100) converts the number to the text \"100\" for safe blending into messages.",
      "Boolean() applies a simple rule: 0, \"\", null, undefined, and NaN are all false; the rest are true.",
      "Adding raw text input to a number gives string joining, so conversion is a step never to skip."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان تحويل مدخل prompt() قبل الحساب فتظهر نتائج دمج نصي غريبة.",
      "افتراض أن Number(\"abc\") يرجع صفرًا؛ يرجع NaN الذي يلوث كل عملية بعده.",
      "الخلط بين parseInt وNumber: الأول يتساهل مع \"42px\" والثاني يرجع NaN.",
      "توقع أن Boolean(\"false\") تساوي false؛ أي نص غير فارغ يساوي true.",
      "استخدام parseInt على كسور عشرية فيحذف الجزء العشري؛ استخدم parseFloat."
    ],
    "en": [
      "Forgetting to convert prompt() input before calculating, producing weird string-joining results.",
      "Assuming Number(\"abc\") returns zero; it returns NaN, which poisons every operation after it.",
      "Mixing up parseInt and Number: the first tolerates \"42px\", the second returns NaN.",
      "Expecting Boolean(\"false\") to be false; any non-empty string is true.",
      "Using parseInt on decimals, which drops the fraction; use parseFloat."
    ]
  },
  "exercise": {
    "ar": "اكتب كودًا يسأل المستخدم عن سنة ميلاده بـ prompt()، يحوّلها لرقم، ثم يعرض بـ alert() عمره التقريبي في 2026. جرّب إدخال حروف بدل أرقام وأضف فحصًا بـ Number.isNaN() يعرض رسالة \"من فضلك أدخل رقمًا صحيحًا\".",
    "en": "Write code that asks the user for their birth year with prompt(), converts it to a number, then shows their approximate age in 2026 with alert(). Try entering letters instead of digits and add a Number.isNaN() check that shows \"Please enter a valid number\"."
  },
  "summary": {
    "ar": "مدخلات المستخدم تصل نصوصًا دائمًا، فنحولها بـ Number() أو parseInt() قبل الحساب. القيم الفارغة (0 و\"\" وnull) تتحول لـ false مع Boolean()، وNaN علامة تحويل فاشل تستحق الفحص.",
    "en": "User input always arrives as text, so we convert it with Number() or parseInt() before calculating. Empty values (0, \"\", null) become false with Boolean(), and NaN marks a failed conversion worth checking."
  }
},
{
  "explanation": {
    "ar": "الجمل الشرطية تجعل البرنامج يختار طريقه: if تفحص شرطًا وتنفذ كتلته فقط إذا كان true، وelse if تضيف فحصًا آخر عند فشل ما قبله، وelse تلتقط كل الحالات الباقية. على عكس Python، لا توجد إزاحة إلزامية هنا: الكتل تحاط بأقواس معقوفة { }، لكن تنسيق الكود بإزاحة ثابتة يظل عادة أساسية للقراءة. يمكن دمج الشروط بـ && و|| و!، ويمكن تداخل if داخل if. وهناك اختصار مفيد للحالات البسيطة يسمى العامل الثلاثي: condition ? valueIfTrue : valueIfFalse، يستخدم كثيرًا لاختيار قيمة في سطر واحد. وتذكر أن === هي طريقة المقارنة الآمنة داخل الشروط.",
    "en": "Conditional statements let the program choose its path: if checks a condition and runs its block only when true, else if adds another check when the previous fails, and else catches every remaining case. Unlike Python, indentation is not required here: blocks are wrapped in curly braces { }, though consistent indentation remains an essential readability habit. Conditions combine with &&, ||, and !, and if statements can nest inside each other. There is also a handy shortcut for simple cases called the ternary operator: condition ? valueIfTrue : valueIfFalse, often used to pick a value in one line. And remember that === is the safe way to compare inside conditions."
  },
  "code": """let grade = 85;

if (grade >= 90) {
  console.log("Excellent");
} else if (grade >= 75) {
  console.log("Very good");
} else if (grade >= 50) {
  console.log("Pass");
} else {
  console.log("Fail");
}

// دمج الشروط
let age = 19;
let hasTicket = true;
if (age >= 18 && hasTicket) {
  console.log("Enjoy the movie!");
}

// العامل الثلاثي للحالات البسيطة
let status = age >= 18 ? "adult" : "minor";
console.log(status);

// تداخل الشروط
let temperature = 30;
if (temperature > 25) {
  if (temperature > 40) {
    console.log("Too hot!");
  } else {
    console.log("Nice weather");
  }
}""",
  "codeExplanation": {
    "ar": [
      "الشرط بين قوسين ( ) والكتلة بين معقوفتين { }، وكلاهما إلزامي.",
      "else if تُفحص بالترتيب ويتوقف التنفيذ عند أول شرط صحيح.",
      "else بلا شرط: تعمل فقط عندما تفشل كل الشروط السابقة.",
      "الأقواس المعقوفة يمكن حذفها لسطر واحد، لكن إبقاءها دائمًا يمنع أخطاء شائعة.",
      "grade >= 18 && hasTicket لا يسمح بالدخول إلا بتحقق الشرطين معًا.",
      "العامل الثلاثي ? : يختار قيمة في سطر واحد، مثالي للرسائل القصيرة.",
      "if الداخلية تُفحص فقط عندما يتحقق الخارجية، وهكذا تُبنى القرارات متعددة المستويات."
    ],
    "en": [
      "The condition goes in parentheses ( ) and the block in curly braces { }; both are required.",
      "else if checks run in order and stop at the first true condition.",
      "else takes no condition: it runs only when every previous condition failed.",
      "Curly braces can be dropped for a single line, but always keeping them prevents common bugs.",
      "grade >= 18 && hasTicket allows entry only when both conditions hold.",
      "The ternary ? : picks a value in one line, perfect for short messages.",
      "The inner if is checked only when the outer one holds, which is how multi-level decisions are built."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان الأقواس المعقوفة ثم إضافة سطر ثانٍ ظانًا أنه داخل الشرط.",
      "كتابة if (age = 18) بعلامة إسناد واحدة؛ الشرط سيخزن 18 ويعتبر صحيحًا دائمًا.",
      "وضع فاصلة منقوطة بعد قوس الشرط مباشرة فتنفصل الكتلة عن if.",
      "ترتيب الشروط من الأوسع للأضيق؛ الفحص يتوقف عند أول نجاح فضع الأضيق أولًا.",
      "الإفراط في التداخل حتى يصعب تتبع الكود؛ مستويان أو ثلاثة حد معقول."
    ],
    "en": [
      "Forgetting curly braces, then adding a second line assuming it belongs to the condition.",
      "Writing if (age = 18) with one equals sign; the condition assigns 18 and counts as true forever.",
      "Putting a semicolon right after the condition's parenthesis, detaching the block from the if.",
      "Ordering conditions from widest to narrowest; checking stops at the first success, so put the narrowest first.",
      "Over-nesting until the code becomes hard to follow; two or three levels is a sane limit."
    ]
  },
  "exercise": {
    "ar": "اكتب كودًا يخزن درجة حرارة اليوم، ثم يطبع: \"بارد\" إن كانت أقل من 15، و\"معتدل\" من 15 إلى 25، و\"حار\" من 26 إلى 35، و\"حار جدًا\" فوق ذلك. ثم استخدم العامل الثلاثي لطباعة \"خذ معك جاكيت\" أو \"الجو مناسب\" حسب كون الحرارة أقل من 18.",
    "en": "Write code that stores today's temperature, then prints: \"Cold\" below 15, \"Mild\" from 15 to 25, \"Hot\" from 26 to 35, and \"Very hot\" above that. Then use the ternary operator to print \"Take a jacket\" or \"Weather is fine\" depending on whether the temperature is below 18."
  },
  "summary": {
    "ar": "if وelse if وelse تبني قرارات متدرجة، والأقواس المعقوفة تحدد الكتل بدل الإزاحة. العامل الثلاثي ? : اختصار أنيق للاختيارات البسيطة، و=== هي أساس المقارنات داخل الشروط.",
    "en": "if, else if, and else build graduated decisions, and curly braces define the blocks instead of indentation. The ternary ? : is a neat shortcut for simple choices, and === is the foundation of comparisons inside conditions."
  }
},
{
  "explanation": {
    "ar": "عندما تقارن قيمة واحدة باحتمالات كثيرة محددة، تصبح سلسلة else if طويلة ومرهقة، وهنا يأتي switch: تسلمه قيمة ويقفز مباشرة إلى case المطابقة لها. كل case تنتهي بـ break، وبدونه يستمر التنفيذ في الحالات التالية (يسمى fall-through) وهو مصدر أخطاء شهير، لكنه مفيد أحيانًا عمدًا لتجميع حالات متعددة لنفس النتيجة. حالة default في النهاية تلتقط ما لم يطابقه أي case. انتبه: switch يقارن بمساواة صارمة === تلقائيًا، فلا يصلح للمقارنات المرنة أو المدى مثل \"أكبر من 80\"؛ تلك مكانها if. استخدم switch للقيم المنفصلة المعروفة: أيام الأسبوع، أكواد الحالة، خيارات القوائم.",
    "en": "When you compare one value against many specific possibilities, a long else if chain becomes tiring, and that is where switch comes in: you hand it a value and it jumps straight to the matching case. Each case ends with break; without it, execution continues into the following cases (called fall-through), a famous bug source that is also occasionally useful on purpose to group several cases into one result. The default case at the end catches whatever no case matched. Note: switch compares with strict equality === automatically, so it does not fit flexible or range comparisons like \"greater than 80\"; those belong to if. Use switch for known discrete values: weekdays, status codes, menu options."
  },
  "code": """let day = "Friday";

switch (day) {
  case "Friday":
  case "Saturday":
    console.log("Weekend!");
    break;
  case "Sunday":
    console.log("Start of the week");
    break;
  case "Thursday":
    console.log("Almost weekend");
    break;
  default:
    console.log("Regular day");
}

// مثال رقمي: تقدير الطالب
let grade = 2;
let message;
switch (grade) {
  case 1:
    message = "Excellent";
    break;
  case 2:
    message = "Good";
    break;
  default:
    message = "Keep going";
}
console.log(message);""",
  "codeExplanation": {
    "ar": [
      "switch (day) تأخذ القيمة وتقارنها بكل case بمساواة صارمة.",
      "كتابة case فوق case بدون break بينهما تجمع الحالتين لنفس الكود: الجمعة والسبت عطلة.",
      "break يخرج من switch بالكامل؛ بدونه يكمل تنفيذ الحالات التالية حتى لو لم تطابق.",
      "default تعمل عندما لا يطابق أي case، وهي اختيارية لكن وجودها عادة آمنة.",
      "يمكن تخزين النتيجة في متغير داخل كل case بدل الطباعة المباشرة.",
      "switch لا يفهم الشروط المركبة أو المقارنات مثل > أو <، بل القيم المتطابقة فقط."
    ],
    "en": [
      "switch (day) takes the value and compares it against every case with strict equality.",
      "Stacking one case over another with no break between groups both into the same code: Friday and Saturday are the weekend.",
      "break exits the whole switch; without it, execution continues into the following cases even if they do not match.",
      "default runs when no case matches; it is optional but a safe habit to include.",
      "You can store the result in a variable inside each case instead of printing directly.",
      "switch does not understand compound conditions or comparisons like > or <; only exact matching values."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان break فيسقط التنفيذ للحالات التالية وتظهر نتائج مكررة.",
      "محاولة كتابة مدى مثل case grade > 80؛ switch يقارن قيمًا محددة فقط.",
      "مقارنة رقم بنص: case \"5\" لا يطابق القيمة 5 لأن المقارنة صارمة.",
      "نسيان default ثم صمت البرنامج تمامًا عند قيمة غير متوقعة.",
      "تكرار نفس case مرتين؛ الثانية لن تُصل إليها أبدًا."
    ],
    "en": [
      "Forgetting break, so execution falls into the following cases and prints duplicate results.",
      "Trying a range like case grade > 80; switch matches specific values only.",
      "Comparing a number to a string: case \"5\" never matches the value 5 because comparison is strict.",
      "Skipping default, so the program stays completely silent on an unexpected value.",
      "Repeating the same case twice; the second is never reached."
    ]
  },
  "exercise": {
    "ar": "اكتب switch على رقم الشهر (1 إلى 12) يطبع اسمه بالعربية. اجعل الأشهر 12 و1 و2 تطبع معًا \"فصل الشتاء\" باستخدام fall-through مقصود، وأضف default تطبع \"رقم شهر غير صحيح\".",
    "en": "Write a switch over the month number (1 to 12) that prints its name in Arabic. Make months 12, 1, and 2 print \"Winter season\" together using deliberate fall-through, and add a default that prints \"Invalid month number\"."
  },
  "summary": {
    "ar": "switch بديل منظم لسلاسل else if عند مقارنة قيمة واحدة باحتمالات محددة، مع break لإنهاء كل حالة وdefault للحالات غير المتوقعة. يقارن بصرامة === فلا يناسب المدى والشروط المركبة.",
    "en": "switch is an organized alternative to else if chains when comparing one value against specific possibilities, with break ending each case and default catching the unexpected. It compares strictly with ===, so it does not suit ranges or compound conditions."
  }
},
{
  "explanation": {
    "ar": "الحلقات تكرر الكود دون إعادة كتابته، وفي JavaScript ثلاث صيغ أساسية. حلقة for الكلاسيكية بثلاثة أجزاء: البداية والشرط والتحديث، مثل for (let i = 0; i < 5; i++)، وتستخدم عندما تعرف عدد التكرارات. حلقة while تكرر ما دام الشرط صحيحًا وتناسب التكرارات المجهولة العدد. وحلقة do...while تشبه while لكنها تنفذ الكتلة مرة واحدة على الأقل قبل فحص الشرط. داخل الحلقة: break يخرج فورًا وcontinue يتخطى بقية اللفة. وعامل الزيادة i++ يعني i = i + 1 وله أخ i-- للنقصان. ستقابل لاحقًا صيغًا أحدث مثل for...of مع المصفوفات، لكن إتقان هذه الثلاث يغطي كل الحالات.",
    "en": "Loops repeat code without rewriting it, and JavaScript has three basic forms. The classic for loop has three parts: start, condition, and update, like for (let i = 0; i < 5; i++), used when you know the iteration count. The while loop repeats as long as its condition is true and suits unknown counts. The do...while loop resembles while but runs its block at least once before checking the condition. Inside a loop: break exits immediately and continue skips the rest of the pass. The increment operator i++ means i = i + 1 and has a sibling i-- for decrementing. You will meet newer forms like for...of with arrays later, but mastering these three covers every case."
  },
  "code": """// حلقة for الكلاسيكية
for (let i = 0; i < 5; i++) {
  console.log("Iteration", i);
}

// العد التنازلي
for (let i = 5; i > 0; i--) {
  console.log(i);
}

// while للتكرار المجهول
let count = 1;
while (count <= 3) {
  console.log("Count:", count);
  count++;
}

// do...while تنفذ مرة على الأقل
let n = 100;
do {
  console.log("Runs once even though", n);
} while (n < 10);

// break وcontinue
for (let i = 1; i <= 10; i++) {
  if (i % 2 === 0) continue;   // تخطي الزوجي
  if (i > 7) break;            // توقف
  console.log("Odd:", i);
}""",
  "codeExplanation": {
    "ar": [
      "for (let i = 0; i < 5; i++) تُقرأ: ابدأ بصفر، وكرر ما دام أقل من 5، وزد واحدًا بعد كل لفة.",
      "المتغير i معرّف بـ let داخل الحلقة فيعيش داخلها فقط ولا يتسرب خارجها.",
      "i-- تنقص واحدًا كل لفة، وهكذا نعد تنازليًا من 5 إلى 1.",
      "while تفحص الشرط قبل كل لفة، وإن كان false من البداية لا تنفذ شيئًا أبدًا.",
      "do...while تؤجل الفحص لما بعد التنفيذ، فيعمل الكود مرة مهما كان الشرط.",
      "continue يقفز لبداية اللفة التالية دون إكمال أسطر اللفة الحالية.",
      "break ينهي الحلقة فورًا، وهنا يوقفها عندما يتجاوز i الرقم 7."
    ],
    "en": [
      "for (let i = 0; i < 5; i++) reads: start at zero, repeat while below 5, and add one after each pass.",
      "The variable i is declared with let inside the loop, so it lives only inside it and never leaks out.",
      "i-- subtracts one each pass, which is how we count down from 5 to 1.",
      "while checks the condition before each pass, and if it is false from the start it never runs.",
      "do...while postpones the check until after running, so the code runs once whatever the condition.",
      "continue jumps to the start of the next pass without finishing the current one.",
      "break ends the loop immediately, here stopping it once i passes 7."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان تحديث العداد داخل while فتدور للأبد وتجمد الصفحة.",
      "كتابة i <= 5 عندما تريد 5 لفات من صفر؛ ستحصل على 6 لفات.",
      "استخدام == بدل === في شرط الحلقة.",
      "تعديل شرط الحلقة بطريقة لا تجعله false أبدًا.",
      "الخلط بين break وcontinue: الأول يوقف كل شيء والثاني يتخطى لفة واحدة."
    ],
    "en": [
      "Forgetting to update the counter inside while, looping forever and freezing the page.",
      "Writing i <= 5 when you want 5 passes from zero; you get 6 passes.",
      "Using == instead of === in the loop condition.",
      "Updating the loop condition in a way that never becomes false.",
      "Mixing up break and continue: the first stops everything, the second skips one pass."
    ]
  },
  "exercise": {
    "ar": "اطبع جدول ضرب 9 من 1 إلى 12 بحلقة for بصيغة \"9 x 4 = 36\". ثم اكتب حلقة while تجمع الأرقام من 1 حتى يتجاوز المجموع 50 واطبع عند أي رقم توقفت وكم كان المجموع.",
    "en": "Print the multiplication table of 9 from 1 to 12 with a for loop in the form \"9 x 4 = 36\". Then write a while loop that adds numbers starting from 1 until the total passes 50, and print at which number it stopped and what the total was."
  },
  "summary": {
    "ar": "for بعدد معروف من اللفات، وwhile ما دام الشرط صحيحًا، وdo...while تنفذ مرة على الأقل. نتحكم بالسير بـ break وcontinue، والعداد i++ هو نبض الحلقات.",
    "en": "for runs a known number of passes, while runs as long as its condition holds, and do...while runs at least once. We steer the flow with break and continue, and the counter i++ is the heartbeat of loops."
  }
}
]
