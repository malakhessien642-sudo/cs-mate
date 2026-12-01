# -*- coding: utf-8 -*-
# Expanded content for JavaScript lessons 8-14 (applied by array order)
UPDATES = [
{
  "explanation": {
    "ar": "الدالة قطعة كود مسماة نعرّفها مرة ونستدعيها كلما احتجناها، فنقسم البرنامج لوحدات صغيرة قابلة لإعادة الاستخدام. نعرّفها بكلمة function ثم الاسم ثم المعاملات بين قوسين ثم الكتلة بين معقوفتين. وترجع الدالة نتيجة بـ return التي تنهي تنفيذها فورًا؛ وبلا return ترجع undefined. وفي JavaScript الدوال قيم من الطراز الأول: يمكن تخزينها في متغيرات وتمريرها كمعاملات لدوال أخرى. والصيغة الحديثة الأشهر هي الدوال السهمية (arrow functions): const add = (a, b) => a + b، وهي مختصرة وستقابلها في كل كود حديث تقريبًا. القاعدة كما في أي لغة: كود يتكرر = دالة تنتظر أن تُكتب.",
    "en": "A function is a named piece of code we define once and call whenever needed, splitting the program into small reusable units. We define it with the word function, then the name, then parameters in parentheses, then the block in curly braces. A function returns a result with return, which ends its execution immediately; without return it gives back undefined. In JavaScript, functions are first-class values: they can be stored in variables and passed as arguments to other functions. The most common modern form is arrow functions: const add = (a, b) => a + b, a shorter syntax you will meet in nearly all modern code. The rule as in any language: repeated code equals a function waiting to be written."
  },
  "code": """// تعريف واستدعاء
function greet(name) {
  console.log("Hello, " + name + "!");
}
greet("Malak");

// دالة ترجع قيمة
function square(n) {
  return n * n;
}
let result = square(7);
console.log(result);   // 49

// قيمة افتراضية للمعامل
function welcome(name = "guest") {
  return "Welcome, " + name;
}
console.log(welcome());

// دالة سهمية arrow function
const add = (a, b) => a + b;
console.log(add(3, 4));   // 7

// سهمية بكتلة كاملة
const isEven = (n) => {
  return n % 2 === 0;
};
console.log(isEven(10));   // true""",
  "codeExplanation": {
    "ar": [
      "function greet(name) تعرّف الدالة، ولا يعمل كودها حتى نستدعيها بـ greet(\"Malak\").",
      "return n * n ترجع الناتج لمن نادى الدالة وتنهيها؛ ما بعدها لا يُنفذ.",
      "name = \"guest\" قيمة افتراضية تُستخدم عند الاستدعاء بدون قيمة.",
      "const add = (a, b) => a + b دالة سهمية: بلا كلمة function وبلا return للسطر الواحد.",
      "عندما تحتاج السهمية أكثر من سطر نفتح { } ونكتب return صراحة.",
      "الدوال قيم: يمكن إسنادها لمتغيرات وتمريرها لدوال أخرى كما سنرى مع المصفوفات.",
      "الدالة بلا return ترجع undefined تلقائيًا."
    ],
    "en": [
      "function greet(name) defines the function; its code does not run until we call greet(\"Malak\").",
      "return n * n hands the result to the caller and ends the function; anything after it never runs.",
      "name = \"guest\" is a default value used when the call passes nothing.",
      "const add = (a, b) => a + b is an arrow function: no function keyword, and no return needed for a one-liner.",
      "When an arrow function needs more than one line we open { } and write return explicitly.",
      "Functions are values: they can be assigned to variables and passed to other functions, as we will see with arrays.",
      "A function without return gives back undefined automatically."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان الأقواس عند الاستدعاء فيُعاد تعريف الدالة نفسه بدل نتيجتها.",
      "استخدام console.log داخل الدالة عندما المطلوب return لاستخدام النتيجة لاحقًا.",
      "نسيان return في دالة سهمية متعددة الأسطر فترجع undefined.",
      "تعريف معامل افتراضي قبل معامل عادي: (a = 1, b) غير صحيحة.",
      "ظن أن المعاملات تتطابق بالاسم؛ هي تتطابق بالترتيب."
    ],
    "en": [
      "Forgetting the parentheses when calling, which returns the function itself instead of its result.",
      "Using console.log inside a function when return is needed to use the result later.",
      "Forgetting return in a multi-line arrow function, so it returns undefined.",
      "Defining a defaulted parameter before a plain one: (a = 1, b) is invalid.",
      "Assuming parameters match by name; they match by order."
    ]
  },
  "exercise": {
    "ar": "اكتب ثلاث دوال سهمية: double(n) ترجع الضعف، وmaxOfTwo(a, b) ترجع الأكبر، وdescribe(name, age = 18) ترجع جملة تعريف. استدعِ كل واحدة ثلاث مرات بقيم مختلفة واطبع النتائج بـ console.log.",
    "en": "Write three arrow functions: double(n) returning the double, maxOfTwo(a, b) returning the larger, and describe(name, age = 18) returning an introduction sentence. Call each one three times with different values and print the results with console.log."
  },
  "summary": {
    "ar": "الدالة وحدة كود قابلة لإعادة الاستخدام تُعرَّف بـ function أو بالصيغة السهمية =>، وتستقبل معاملات وترجع نتيجة بـ return. الدوال في JavaScript قيم كاملة تُخزن وتُمرر.",
    "en": "A function is a reusable unit of code defined with function or the arrow syntax =>, taking parameters and returning a result with return. Functions in JavaScript are full values that get stored and passed around."
  }
},
{
  "explanation": {
    "ar": "نطاق المتغير (scope) يحدد أين يُرى المتغير وأين يختفي. في JavaScript الحديثة ثلاثة مستويات: النطاق العام (global) لما عُرّف خارج كل شيء ويُرى في كل مكان، ونطاق الدالة (function scope) لما عُرّف داخل دالة فلا يُرى خارجها، ونطاق الكتلة (block scope) لما عُرّف بـ let أو const داخل أي معقوفتين { } حتى لو كانت مجرد if أو for. هذا السلوك الكتلي هو أكبر فرق عملي عن var القديمة التي تتجاهل كتل if وتتسرب خارجها. قاعدة مهمة: المتغير الداخلي يمكن أن يحجب (shadow) متغيرًا خارجيًا بنفس الاسم، فيُستخدم الأقرب نطاقًا. والعادة الذهبية: قلّل المتغيرات العامة قدر الإمكان، فكل متغير عام هو خطأ ينتظر مكانًا يصطدم به.",
    "en": "A variable's scope decides where it can be seen and where it disappears. Modern JavaScript has three levels: global scope for anything declared outside everything and visible everywhere, function scope for what is declared inside a function and invisible outside it, and block scope for anything declared with let or const inside any curly braces { }, even a plain if or for. This block behavior is the biggest practical difference from old var, which ignores if blocks and leaks out of them. A key rule: an inner variable can shadow an outer one with the same name, and the nearest scope wins. The golden habit: minimize global variables, because every global is a bug waiting for a place to collide."
  },
  "code": """let globalVar = "I am global";

function test() {
  let functionVar = "I live in test()";
  console.log(globalVar);      // تعمل
  console.log(functionVar);    // تعمل
}
test();
// console.log(functionVar);   // خطأ: غير مرئية هنا

// نطاق الكتلة مع let وconst
if (true) {
  let blockVar = "inside the block";
  const PI = 3.14;
  console.log(blockVar);       // تعمل
}
// console.log(blockVar);      // خطأ: انتهت مع }

// الحجب shadowing
let name = "outer";
function demo() {
  let name = "inner";
  console.log(name);   // "inner" الأقرب يفوز
}
demo();
console.log(name);     // "outer" لم تتغير""",
  "codeExplanation": {
    "ar": [
      "globalVar معرّفة في أعلى الملف فيراها كل جزء من الكود.",
      "functionVar تعيش داخل test() فقط، ومحاولة استخدامها خارجها تسبب ReferenceError.",
      "let داخل معقوفتي if تبقى حبيسة الكتلة؛ هذه هي block scope.",
      "var القديمة كانت ستتسرب خارج كتلة if، ولهذا نتجنبها.",
      "name الداخلية تحجب الخارجية داخل demo() فقط، والخارجية تبقى سليمة بعد انتهاء الدالة.",
      "البحث عن متغير يبدأ من النطاق الحالي ثم يصعد للأعلى مستوى بمستوى حتى يجده أو يفشل."
    ],
    "en": [
      "globalVar is declared at the top of the file, so every part of the code sees it.",
      "functionVar lives only inside test(), and using it outside raises a ReferenceError.",
      "let inside an if's braces stays locked in the block; that is block scope.",
      "Old var would have leaked out of the if block, which is why we avoid it.",
      "The inner name shadows the outer one inside demo() only, and the outer one stays intact after the function ends.",
      "Variable lookup starts in the current scope, then climbs level by level until it finds the name or fails."
    ]
  },
  "commonMistakes": {
    "ar": [
      "توقع وصول أي متغير من أي مكان؛ النطاق يحدد الرؤية.",
      "استخدام var فتتسرب المتغيرات خارج كتل if وfor وتسبب تداخلات غامضة.",
      "حجب متغير خارجي بلا قصد باستخدام نفس الاسم داخل دالة.",
      "نسيان let أو const عند التعريف فيتحول المتغير لعام تلقائيًا (في الوضع غير الصارم).",
      "الاعتماد على متغيرات عامة كثيرة للتواصل بين الدوال بدل المعاملات والقيم المرجعة."
    ],
    "en": [
      "Expecting any variable to be reachable from anywhere; scope controls visibility.",
      "Using var, so variables leak out of if and for blocks and cause mysterious interference.",
      "Accidentally shadowing an outer variable by reusing its name inside a function.",
      "Forgetting let or const when declaring, turning the variable into an automatic global (in non-strict mode).",
      "Relying on many globals to communicate between functions instead of parameters and return values."
    ]
  },
  "exercise": {
    "ar": "اكتب دالة counter() تعرّف بداخلها متغير count = 0 وتزيده واحدًا وتطبعه. نادها ثلاث مرات ولاحظ أن العد يبدأ من جديد في كل مرة لأن المتغير محلي. ثم حوّل count لمتغير عام ونادها ثلاث مرات أخرى وقارن النتائج واشرح الفرق في تعليق.",
    "en": "Write a counter() function that declares a local count = 0, increments it, and prints it. Call it three times and notice the count restarts each call because the variable is local. Then move count to a global variable, call it three more times, compare the results, and explain the difference in a comment."
  },
  "summary": {
    "ar": "النطاق يحدد رؤية المتغير: عام في كل مكان، وداخل دالة حبيسها، وداخل معقوفتين حبيسهما مع let وconst. المتغير الأقرب يحجب الأبعد، وتقليل المتغيرات العامة يحمي الكود من التداخل.",
    "en": "Scope controls a variable's visibility: global everywhere, function-local inside its function, and block-local inside braces with let and const. The nearest variable shadows the farther one, and minimizing globals protects code from interference."
  }
},
{
  "explanation": {
    "ar": "المصفوفة (array) قائمة مرتبة من القيم تُكتب بين قوسين مربعين [ ]، وهي نظير قائمة Python. كل عنصر له index يبدأ من صفر، ونصل إليه بـ arr[0]، والخاصية length تعطي عدد العناصر. المصفوفات قابلة للتعديل: نضيف في النهاية بـ push() ونحذف منها بـ pop()، ونضيف في البداية بـ unshift() ونحذف منها بـ shift(). وفحص الوجود بـ includes()، ومعرفة موقع قيمة بـ indexOf(). والمرور عليها أسهل بـ for...of الحديثة: for (const item of arr). والمصفوفة في JavaScript مرنة: تجمع أرقامًا ونصوصًا وحتى كائنات ومصفوفات أخرى في نفس المصفوفة، وlength تتحدث تلقائيًا مع كل إضافة وحذف.",
    "en": "An array is an ordered list of values written between square brackets [ ], the counterpart of Python's list. Each item has an index starting at zero, reached with arr[0], and the length property gives the item count. Arrays are mutable: we add at the end with push() and remove with pop(), add at the start with unshift() and remove with shift(). We check existence with includes() and find a value's position with indexOf(). Looping is easiest with the modern for...of: for (const item of arr). JavaScript arrays are flexible: they mix numbers, strings, even objects and other arrays in one array, and length updates itself with every addition and removal."
  },
  "code": """// إنشاء ووصول
let fruits = ["apple", "banana", "cherry"];
console.log(fruits[0]);        // apple
console.log(fruits.length);    // 3
console.log(fruits[fruits.length - 1]);  // آخر عنصر

// الإضافة والحذف
fruits.push("mango");      // نهاية
fruits.unshift("kiwi");    // بداية
console.log(fruits);

let last = fruits.pop();       // حذف الآخر
let first = fruits.shift();    // حذف الأول
console.log(last, first);

// الفحص والبحث
console.log(fruits.includes("banana"));  // true
console.log(fruits.indexOf("cherry"));   // 1

// المرور بـ for...of
for (const fruit of fruits) {
  console.log("I like", fruit);
}""",
  "codeExplanation": {
    "ar": [
      "fruits[0] أول عنصر لأن الترقيم يبدأ من صفر، وfruits.length عدد العناصر الحالي.",
      "fruits[fruits.length - 1] وصفة ثابتة للوصول لآخر عنصر مهما تغير الحجم.",
      "push() تضيف في النهاية وترجع الطول الجديد، وpop() تحذف الآخر وترجعه.",
      "unshift() وshift() تعملان على البداية، وهما أبطأ لأن كل العناصر تُزاح.",
      "includes() تفحص الوجود بمساواة صارمة وترجع true أو false.",
      "indexOf() ترجع موقع أول ظهور أو -1 إذا لم توجد القيمة.",
      "for...of تمر على القيم مباشرة دون التعامل مع الأرقام والفهارس."
    ],
    "en": [
      "fruits[0] is the first item because indexing starts at zero, and fruits.length is the current item count.",
      "fruits[fruits.length - 1] is a fixed recipe for reaching the last item whatever the size.",
      "push() adds at the end and returns the new length, and pop() removes the last item and returns it.",
      "unshift() and shift() work on the start; they are slower because every item shifts position.",
      "includes() checks existence with strict equality and returns true or false.",
      "indexOf() returns the position of the first occurrence, or -1 if the value is absent.",
      "for...of walks the values directly with no index handling."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الوصول لفهرس خارج الحدود يرجع undefined بصمت بدل خطأ واضح.",
      "الخلط بين push/pop للنهاية وunshift/shift للبداية.",
      "نسخ المصفوفة بـ arr2 = arr1 فيشير الاثنان لنفس البيانات؛ استخدم [...arr1] للنسخ.",
      "استخدام includes على كائنات؛ تقارن بالمرجع وليس بالمحتوى.",
      "نسيان أن pop() ترجع العنصر المحذوف نفسه وليس المصفوفة."
    ],
    "en": [
      "Accessing an out-of-range index silently returns undefined instead of a clear error.",
      "Mixing up push/pop for the end with unshift/shift for the start.",
      "Copying an array with arr2 = arr1 so both point at the same data; use [...arr1] to copy.",
      "Using includes on objects; it compares by reference, not by content.",
      "Forgetting that pop() returns the removed item itself, not the array."
    ]
  },
  "exercise": {
    "ar": "أنشئ مصفوفة بأسماء خمس مدن، ثم: أضف مدينة في النهاية وأخرى في البداية، احذف آخر مدينة، واطبع هل \"Cairo\" موجودة. في النهاية مر على المصفوفة بـ for...of واطبع كل مدينة مع رقم ترتيبها.",
    "en": "Create an array of five city names, then: add a city at the end and another at the start, remove the last city, and print whether \"Cairo\" exists. Finally loop over the array with for...of and print each city with its order number."
  },
  "summary": {
    "ar": "المصفوفة قائمة مرتبة تُفهرس من صفر، مع length للحجم وpush/pop للنهاية وunshift/shift للبداية. includes() للفحص وfor...of للمرور هما الأداتان الأكثر استخدامًا.",
    "en": "An array is an ordered list indexed from zero, with length for size and push/pop for the end and unshift/shift for the start. includes() for checking and for...of for looping are the two most used tools."
  }
},
{
  "explanation": {
    "ar": "قوة المصفوفات الحقيقية تظهر مع دوالها العليا التي تستقبل دوال أخرى كمعاملات. map() تحول كل عنصر لقيمة جديدة وترجع مصفوفة بنفس الطول. filter() تبقي العناصر التي تحقق شرطًا فقط. find() ترجع أول عنصر يطابق شرطًا أو undefined. reduce() تختصر المصفوفة كلها في قيمة واحدة كالمجموع. وهناك forEach() للمرور والتنفيذ دون إرجاع مصفوفة، وsome() تفحص هل يوجد عنصر واحد على الأقل يطابق، وevery() تفحص هل الكل يطابق. هذه الدوال مع الدوال السهمية تصنع كودًا قصيرًا معبرًا: grades.filter(g => g >= 50) يعطي كل الناجحين في سطر واحد. تذكر أن map وfilter لا تعدلان الأصل بل ترجعان مصفوفة جديدة.",
    "en": "The real power of arrays shows in their higher-order methods that take other functions as arguments. map() transforms every item into a new value and returns an array of the same length. filter() keeps only items that pass a test. find() returns the first item matching a test, or undefined. reduce() folds the whole array into one value like a total. There is also forEach() for running over items without returning an array, some() checking whether at least one item matches, and every() checking whether all do. These methods with arrow functions make short expressive code: grades.filter(g => g >= 50) gives every passing grade in one line. Remember that map and filter do not modify the original; they return a new array."
  },
  "code": """let numbers = [1, 2, 3, 4, 5, 6];

// map: تحويل كل عنصر
let doubled = numbers.map(n => n * 2);
console.log(doubled);          // [2, 4, 6, 8, 10, 12]

// filter: إبقاء ما يطابق الشرط
let evens = numbers.filter(n => n % 2 === 0);
console.log(evens);            // [2, 4, 6]

// find: أول مطابقة
let firstBig = numbers.find(n => n > 3);
console.log(firstBig);         // 4

// reduce: اختصار الكل في قيمة
let total = numbers.reduce((sum, n) => sum + n, 0);
console.log(total);            // 21

// some وevery
console.log(numbers.some(n => n > 5));   // true
console.log(numbers.every(n => n > 0));  // true

// تطبيق عملي: درجات
let grades = [45, 90, 72, 55, 30];
let passed = grades.filter(g => g >= 50);
let letters = grades.map(g => g >= 50 ? "Pass" : "Fail");
console.log(passed, letters);""",
  "codeExplanation": {
    "ar": [
      "map(n => n * 2) تمر على كل عنصر وتطبق السهمية وتجمع النتائج في مصفوفة جديدة.",
      "filter تبقي العنصر إذا رجعت السهمية true وتستبعده إذا رجعت false.",
      "find تتوقف عند أول عنصر يحقق الشرط وترجعه، ولا تكمل باقي المصفوفة.",
      "reduce((sum, n) => sum + n, 0) تبدأ sum بصفر وتضيف عنصرًا كل لفة حتى يكتمل المجموع.",
      "some تكفيها مطابقة واحدة لترجع true، وevery تحتاج الجميع.",
      "السلاسل ممكنة: grades.filter(...).map(...) لأن كل دالة ترجع مصفوفة جديدة.",
      "الأصل numbers لم يتغير بعد كل هذه العمليات؛ جرّب طباعته للتأكد."
    ],
    "en": [
      "map(n => n * 2) walks every item, applies the arrow, and collects the results in a new array.",
      "filter keeps an item when the arrow returns true and drops it on false.",
      "find stops at the first item passing the test and returns it without scanning the rest.",
      "reduce((sum, n) => sum + n, 0) starts sum at zero and adds one item per pass until the total is complete.",
      "some needs just one match to return true, while every needs all of them.",
      "Chaining works: grades.filter(...).map(...) because each method returns a new array.",
      "The original numbers never changed through all these operations; print it to confirm."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان أن map وfilter ترجعان مصفوفة جديدة؛ النتيجة تُفقد إن لم تخزنها.",
      "استخدام forEach وتوقع إرجاع مصفوفة؛ ترجع undefined دائمًا.",
      "نسيان القيمة الابتدائية في reduce مع مصفوفة قد تكون فارغة فيحدث خطأ.",
      "كتابة سهمية بمعقوفتين ونسيان return داخل map.",
      "تعديل المصفوفة الأصلية أثناء المرور عليها بنفس الدالة."
    ],
    "en": [
      "Forgetting that map and filter return a new array; the result is lost if you do not store it.",
      "Using forEach and expecting an array back; it always returns undefined.",
      "Skipping the initial value in reduce with an array that might be empty, which raises an error.",
      "Writing a braced arrow and forgetting return inside map.",
      "Modifying the original array while walking it with the same method."
    ]
  },
  "exercise": {
    "ar": "لديك مصفوفة أسعار [100, 250, 80, 300]. استخدم map لإضافة ضريبة 14% لكل سعر، ثم filter لاستخراج الأسعار فوق 200 بعد الضريبة، ثم reduce لحساب إجماليها. اطبع نتيجة كل خطوة.",
    "en": "You have a prices array [100, 250, 80, 300]. Use map to add 14% tax to each price, then filter to keep prices above 200 after tax, then reduce to compute their total. Print the result of each step."
  },
  "summary": {
    "ar": "map تحول وfilter تصفي وfind تجد وreduce تختصر، وكلها تستقبل دوال سهمية وترجع نتائج جديدة دون مس الأصل. إتقان هذه الأربع يغطي معظم معالجة البيانات اليومية.",
    "en": "map transforms, filter sifts, find locates, and reduce folds, all taking arrow functions and returning fresh results without touching the original. Mastering these four covers most everyday data processing."
  }
},
{
  "explanation": {
    "ar": "النصوص في JavaScript تشبه Python كثيرًا: ترقيم يبدأ من صفر، وlength للطول، ودوال جاهزة تُنادى بنقطة. أهم الدوال: toUpperCase() وtoLowerCase() لحالة الأحرف، وtrim() لإزالة مسافات الطرفين، وincludes() للفحص عن جزء، وindexOf() لموقع أول ظهور، وslice(start, end) لقص جزء مع دعم الأرقام السالبة، وreplace() لاستبدال أول ظهور، وsplit() لتقسيم النص لمصفوفة. والطريقة الحديثة المفضلة لبناء النصوص هي template literals بعلامة ` (backtick) بدل الاقتباس العادي: تسمح بتضمين المتغيرات مباشرة بـ ${name} وكتابة نصوص متعددة الأسطر دون محاذير. النصوص غير قابلة للتعديل: كل دالة ترجع نصًا جديدًا والأصل يبقى كما هو.",
    "en": "Strings in JavaScript closely resemble Python's: zero-based indexing, length for size, and ready methods called with a dot. The key methods: toUpperCase() and toLowerCase() for letter case, trim() for removing edge spaces, includes() for checking a part, indexOf() for the first occurrence's position, slice(start, end) for cutting a part with negative number support, replace() for swapping the first occurrence, and split() for breaking text into an array. The modern preferred way to build text is template literals with the backtick ` instead of regular quotes: they embed variables directly with ${name} and allow multi-line text without tricks. Strings are immutable: every method returns a new string and the original stays as it was."
  },
  "code": """let text = "I love JavaScript";

console.log(text.length);            // 17
console.log(text[0]);                // "I"
console.log(text.toUpperCase());
console.log(text.includes("love"));  // true
console.log(text.indexOf("Java"));   // 7
console.log(text.slice(7));          // "JavaScript"
console.log(text.slice(2, 6));       // "love"
console.log(text.replace("love", "like"));
console.log(text.split(" "));        // مصفوفة كلمات

let name = "  Malak  ";
console.log(name.trim());            // بدون مسافات زائدة

// template literals الطريقة الحديثة
let user = "Malak";
let age = 19;
console.log(`Hello ${user}, you are ${age}`);
console.log(`Next year: ${age + 1}`);

// نص متعدد الأسطر
let bio = `Line one
Line two`;
console.log(bio);""",
  "codeExplanation": {
    "ar": [
      "length خاصية وليست دالة: بلا أقواس بعدها، على عكس len() في Python.",
      "text.slice(7) يقص من الموقع 7 للنهاية، وslice(2, 6) من 2 حتى قبل 6.",
      "includes وindexOf يفحصان الوجود؛ الأولى true/false والثانية موقع أو -1.",
      "replace() تستبدل أول ظهور فقط، وللاستبدال الكامل استخدم replaceAll().",
      "split(\" \") يقسم على المسافات ويرجع مصفوفة تطبق عليها كل دوال المصفوفات.",
      "علامة ` تحول النص لـ template literal يقبل ${} للمتغيرات والأسطر المتعددة.",
      "داخل ${} يمكن أي تعبير: ${age + 1} تحسب وتطبع في مكانها."
    ],
    "en": [
      "length is a property, not a method: no parentheses after it, unlike len() in Python.",
      "text.slice(7) cuts from index 7 to the end, and slice(2, 6) from 2 up to before 6.",
      "includes and indexOf both check existence; the first returns true/false, the second a position or -1.",
      "replace() swaps only the first occurrence; for full replacement use replaceAll().",
      "split(\" \") divides on spaces and returns an array you can run all array methods on.",
      "The backtick ` turns text into a template literal that accepts ${} for variables and multiple lines.",
      "Inside ${} any expression works: ${age + 1} calculates and prints in place."
    ]
  },
  "commonMistakes": {
    "ar": [
      "كتابة text.length() بأقواس؛ length خاصية وليست دالة.",
      "توقع تغيير النص الأصلي بعد toUpperCase()؛ كل الدوال ترجع نصًا جديدًا.",
      "الخلط بين علامة ` والعلامة '؛ الأولى للـ template literals.",
      "نسيان $ قبل الأقواس المعقوفة فيكتب {name} حرفيًا في النص.",
      "استخدام replace وتوقع استبدال كل التكرارات؛ استخدم replaceAll للاستبدال الشامل."
    ],
    "en": [
      "Writing text.length() with parentheses; length is a property, not a method.",
      "Expecting the original string to change after toUpperCase(); every method returns a new string.",
      "Mixing up the backtick ` with the single quote '; the first is for template literals.",
      "Forgetting $ before the curly braces, so {name} prints literally in the text.",
      "Using replace and expecting all occurrences swapped; use replaceAll for full replacement."
    ]
  },
  "exercise": {
    "ar": "خزّن اسمك الثلاثي في متغير، ثم اطبع: عدد حروفه، واسمك الأول فقط بـ slice أو split، والاسم بأحرف كبيرة. ثم ابنِ بـ template literal جملة \"اسمي X وعدد حروف اسمي الأول Y\" بحساب القيم داخل ${} مباشرة.",
    "en": "Store your full three-part name in a variable, then print: its character count, your first name only with slice or split, and the name in uppercase. Then build with a template literal the sentence \"My name is X and my first name has Y letters\", computing the values inside ${} directly."
  },
  "summary": {
    "ar": "النصوص غير قابلة للتعديل ودوالها ترجع نصوصًا جديدة: slice للقص وsplit للتقسيم وtrim للتنظيف. template literals بالعلامة ` و${} هي الطريقة الحديثة الأفضل لبناء النصوص.",
    "en": "Strings are immutable and their methods return new strings: slice for cutting, split for dividing, trim for cleaning. Template literals with backticks and ${} are the best modern way to build text."
  }
},
{
  "explanation": {
    "ar": "الكائن (object) نظير قاموس Python: مجموعة أزواج key: value بين معقوفتين تصف شيئًا واحدًا، مثل طالب له اسم وعمر ومهارات. نصل للقيم بنقطة student.name أو بأقواس مربعة student[\"name\"]، والثانية ضرورية عندما يكون المفتاح في متغير أو يحتوي مسافات. نضيف ونعدل بالإسناد المباشر ونحذف بـ delete. ويمكن للكائن أن يحمل دوال كخصائص تسمى methods، وبداخلها تشير this للكائن نفسه. وللمرور على الكائن نستخدم Object.keys() وObject.values() وObject.entries() التي ترجع مصفوفات نطبق عليها forEach أو for...of. الكائنات هي قلب JavaScript: المصفوفات والدوال نفسها أنواع خاصة من الكائنات.",
    "en": "An object is the counterpart of Python's dictionary: a set of key: value pairs in curly braces describing one thing, like a student with a name, age, and skills. We reach values with a dot, student.name, or with square brackets, student[\"name\"], the second being necessary when the key lives in a variable or contains spaces. We add and update by direct assignment and delete with delete. An object can hold functions as properties called methods, and inside them this points to the object itself. To loop over an object we use Object.keys(), Object.values(), and Object.entries(), which return arrays we can run forEach or for...of on. Objects are the heart of JavaScript: arrays and functions themselves are special kinds of objects."
  },
  "code": """// إنشاء كائن
let student = {
  name: "Malak",
  age: 19,
  skills: ["Python", "JavaScript"],
  greet: function() {
    return `Hi, I am ${this.name}`;
  }
};

// الوصول بطريقتين
console.log(student.name);
console.log(student["age"]);

let key = "skills";
console.log(student[key]);     // المفتاح من متغير

// الإضافة والتعديل والحذف
student.city = "Cairo";
student.age = 20;
delete student.skills;

// method تستخدم this
console.log(student.greet());

// المرور على الكائن
for (const [k, v] of Object.entries(student)) {
  console.log(k, "=>", v);
}""",
  "codeExplanation": {
    "ar": [
      "كل خاصية تُكتب key: value وتفصل الفواصل بين الخصائص.",
      "student.name أقصر، وstudent[\"name\"] أمرن وتعمل مع مفاتيح متغيرة أو بها مسافات.",
      "student[key] لا تصلح بالنقطة: student.key ستبحث عن خاصية اسمها key حرفيًا.",
      "الإسناد على مفتاح غير موجود ينشئه، وعلى موجود يعدله.",
      "this داخل greet تشير لكائن student الذي نُوديت عليه الدالة.",
      "Object.entries(student) ترجع مصفوفة أزواج [مفتاح، قيمة] نفرغها بـ [k, v] في الحلقة.",
      "حذف خاصية بـ delete student.skills يزيلها نهائيًا من الكائن."
    ],
    "en": [
      "Every property is written key: value with commas between properties.",
      "student.name is shorter, and student[\"name\"] is more flexible, working with variable keys or keys containing spaces.",
      "student[key] has no dot form: student.key would look for a property literally named key.",
      "Assigning to a missing key creates it; assigning to an existing one updates it.",
      "this inside greet points to the student object the method was called on.",
      "Object.entries(student) returns an array of [key, value] pairs we unpack as [k, v] in the loop.",
      "Deleting with delete student.skills removes the property from the object for good."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام النقطة مع مفتاح في متغير: student.key بدل student[key].",
      "نسيان الفاصلة بين الخصائص فيحدث SyntaxError.",
      "استخدام this داخل دالة سهمية؛ السهمية لا تملك this خاصة بها.",
      "توقع ترتيب مضمون للمفاتيح في النسخ القديمة؛ الحديثة تحفظ ترتيب الإضافة للنصوص.",
      "مقارنة كائنين بـ ===؛ تقارن المرجع لا المحتوى، فكائنان متطابقان المحتوى مختلفان."
    ],
    "en": [
      "Using the dot with a variable key: student.key instead of student[key].",
      "Forgetting the comma between properties, which raises a SyntaxError.",
      "Using this inside an arrow function; arrows have no this of their own.",
      "Expecting a guaranteed key order in older engines; modern ones preserve insertion order for strings.",
      "Comparing two objects with ===; it compares references, not content, so two identical-looking objects are different."
    ]
  },
  "exercise": {
    "ar": "أنشئ كائنًا يمثل هاتفك: الماركة والموديل وسنة الإصدار ومصفوفة تطبيقاتك المفضلة. أضف method باسم describe() ترجع جملة تعريف باستخدام this وtemplate literal. ثم مر على الكائن بـ Object.entries() واطبع كل خاصية وقيمتها.",
    "en": "Create an object representing your phone: brand, model, release year, and an array of your favorite apps. Add a describe() method returning an introduction sentence using this and a template literal. Then loop over the object with Object.entries() and print every property and value."
  },
  "summary": {
    "ar": "الكائن يجمع خصائص ودوال تصف شيئًا واحدًا، ونصل لها بالنقطة أو الأقواس المربعة، وthis تربط الدالة بكائنها. Object.keys/values/entries تحول الكائن لمصفوفات جاهزة للحلقات.",
    "en": "An object bundles properties and methods describing one thing, reached by dot or square brackets, with this binding a method to its object. Object.keys/values/entries turn an object into arrays ready for loops."
  }
},
{
  "explanation": {
    "ar": "البيانات الحقيقية نادرًا ما تكون مسطحة: قائمة طلاب كل طالب فيها كائن، وكائن الطالب يحوي مصفوفة مهارات. هذا التداخل طبيعي ومتوقع، والوصول للقيم العميقة يتم بسلسلة من الفهارس والمفاتيح: students[0].skills[1] يعني أول طالب ثم مهارته الثانية. اقرأها من اليسار لليمين خطوة بخطوة ولن تضيع. JSON — الصيغة التي تتبادل بها المواقع البيانات — ليست إلا نصًا بشكل كائنات ومصفوفات متداخلة، وتحوله JavaScript لكائنات بـ JSON.parse() والعكس بـ JSON.stringify(). عند التعامل مع التداخل اكتب الوصول على مراحل: خزّن students[0] في متغير أولًا إن طال السطر، فالوضوح أهم من الاختصار.",
    "en": "Real data is rarely flat: a list of students where each student is an object, and the student object holds a skills array. This nesting is natural and expected, and deep values are reached by chaining indexes and keys: students[0].skills[1] means the first student, then their second skill. Read it left to right, one step at a time, and you will not get lost. JSON, the format websites use to exchange data, is nothing but text shaped like nested objects and arrays, and JavaScript converts it with JSON.parse() and back with JSON.stringify(). When working with nesting, write access in stages: store students[0] in a variable first if the line grows long; clarity beats brevity."
  },
  "code": """// مصفوفة كائنات
let students = [
  { name: "Malak", grades: [90, 95, 88] },
  { name: "Omar", grades: [70, 82] },
  { name: "Sara", grades: [100, 96, 94, 91] }
];

// الوصول المتسلسل
console.log(students[0].name);          // Malak
console.log(students[0].grades[1]);     // 95
console.log(students[2].grades.length); // 4

// حساب متوسط كل طالب
for (const st of students) {
  let total = st.grades.reduce((s, g) => s + g, 0);
  let avg = total / st.grades.length;
  console.log(`${st.name}: ${avg.toFixed(1)}`);
}

// JSON: التحويل من وإلى نص
let jsonText = JSON.stringify(students[0]);
console.log(jsonText);
let back = JSON.parse(jsonText);
console.log(back.name);""",
  "codeExplanation": {
    "ar": [
      "students مصفوفة، وكل عنصر فيها كائن بخاصية name ومصفوفة grades.",
      "students[0].name تقرأ: العنصر الأول ثم خاصية الاسم.",
      "students[0].grades[1] تضيف خطوة ثالثة: مصفوفة الدرجات ثم العنصر الثاني.",
      "داخل الحلقة st يمثل كائن طالب كاملًا، وst.grades مصفوفة عادية تطبق عليها reduce.",
      "toFixed(1) تنسق الرقم لخانة عشرية واحدة وترجعه نصًا.",
      "JSON.stringify() تحول الكائن لنص يصلح للإرسال عبر الشبكة أو التخزين.",
      "JSON.parse() تعيد النص لكائن حي تصل لخصائصه كالمعتاد."
    ],
    "en": [
      "students is an array, and each item is an object with a name property and a grades array.",
      "students[0].name reads: the first item, then the name property.",
      "students[0].grades[1] adds a third step: the grades array, then the second item.",
      "Inside the loop st holds a whole student object, and st.grades is a normal array that reduce works on.",
      "toFixed(1) formats the number to one decimal place and returns it as text.",
      "JSON.stringify() turns an object into text fit for sending over the network or storing.",
      "JSON.parse() turns the text back into a live object whose properties you reach as usual."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الخلط بين [] للمصفوفات والنقطة للكائنات في السلسلة الواحدة.",
      "الوصول لعمق دفعة واحدة في سطر طويل يصعب تتبع خطئه؛ قسّمه لمراحل.",
      "نسيان أن JSON يدعم النصوص والأرقام والكائنات والمصفوفات فقط، لا الدوال.",
      "محاولة JSON.parse() على نص غير صالح فيحدث خطأ؛ غلّفها بـ try...catch.",
      "توقع أن parse تحفظ الدوال داخل الكائن؛ JSON يفقدها."
    ],
    "en": [
      "Mixing up [] for arrays and the dot for objects within one chain.",
      "Going deep in one long line whose errors are hard to trace; split it into stages.",
      "Forgetting that JSON supports only strings, numbers, objects, and arrays, not functions.",
      "Running JSON.parse() on invalid text, which raises an error; wrap it in try...catch.",
      "Expecting parse to preserve methods inside the object; JSON loses them."
    ]
  },
  "exercise": {
    "ar": "أنشئ مصفوفة من ثلاثة كائنات كتب، كل كتاب له title وauthor ومصفوفة tags. اطبع عنوان كل كتاب مع أول tag له. ثم حوّل المصفوفة كاملة لنص JSON واطبعه، وأعد تحويله واطبع عدد الكتب.",
    "en": "Create an array of three book objects, each with a title, an author, and a tags array. Print each book's title with its first tag. Then convert the whole array to JSON text and print it, convert it back, and print the book count."
  },
  "summary": {
    "ar": "الكائنات والمصفوفات تتداخل لتمثيل بيانات العالم الحقيقي، والوصول المتسلسل من اليسار لليمين يصل لأي عمق. JSON.stringify وJSON.parse جسر النقل والتخزين بين الكائنات الحية والنصوص.",
    "en": "Objects and arrays nest to model real-world data, and chained access from left to right reaches any depth. JSON.stringify and JSON.parse are the transport and storage bridge between live objects and text."
  }
}
]
