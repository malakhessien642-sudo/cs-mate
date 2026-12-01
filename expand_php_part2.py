# -*- coding: utf-8 -*-
# Expanded content for PHP lessons 5-8
UPDATES = [
{
  "explanation": {
    "ar": "المصفوفات أقوى أنواع PHP وأكثرها استخدامًا، وتأتي بنوعين. الرقمية المفهرسة: قائمة مرتبة بأرقام تلقائية من صفر: $colors = [\"أحمر\", \"أخضر\"]. والترابطية: قاموس بمفاتيح مسماة: $user = [\"name\" => \"ملك\", \"age\" => 19]. الإضافة بـ $arr[] = \"جديد\" للمفهرسة أو بمفتاح للترابطية، والوصول بـ $arr[0] أو $user[\"name\"]. ودوالها الجاهزة كنز: count للعدد، وarray_push وarray_pop للإضافة والإزالة من النهاية، وin_array للبحث عن قيمة، وarray_keys وarray_values لفصل المفاتيح عن القيم، وarray_merge للدمج، وsort وrsort للترتيب، وarray_map وarray_filter للتحويل والتصفية. والمرور دائمًا بـ foreach. والمصفوفات المتداخلة (مصفوفة مصفوفات) تنموذج قوائم الكائنات: كل منتج مصفوفة داخل مصفوفة المنتجات، وهو شكل بيانات قواعد البيانات نفسه.",
    "en": "Arrays are PHP's strongest, most used type, coming in two kinds. Numerically indexed: an ordered list with automatic numbers from zero: $colors = [\"red\", \"green\"]. Associative: a dictionary with named keys: $user = [\"name\" => \"Malak\", \"age\" => 19]. Adding is via $arr[] = \"new\" for indexed arrays or by key for associative ones, and access via $arr[0] or $user[\"name\"]. Their ready functions are a treasure: count for size, array_push and array_pop for end addition and removal, in_array for value search, array_keys and array_values for separating keys from values, array_merge for merging, sort and rsort for sorting, and array_map and array_filter for transforming and filtering. Traversal is always via foreach. Nested arrays (arrays of arrays) model object lists: each product an array inside the products array, the very shape of database data."
  },
  "code": """<?php
// مفهرسة
$colors = [\"أحمر\", \"أخضر\", \"أزرق\"];
$colors[] = \"أصفر\";              // إضافة في النهاية
echo $colors[1];                  // أخضر
echo count($colors);              // 4

// ترابطية
$user = [
    \"name\" => \"ملك\",
    \"age\"  => 19,
    \"city\" => \"القاهرة\",
];
$user[\"email\"] = \"m@example.com\";   // إضافة بمفتاح
echo $user[\"name\"];

// فحص الوجود بأمان
if (isset($user[\"phone\"])) {
    echo $user[\"phone\"];
} else {
    echo \"لا يوجد هاتف\";
}

// دوال مفيدة
$nums = [5, 2, 8, 1, 9];
sort($nums);                      // [1, 2, 5, 8, 9]
echo in_array(8, $nums);          // 1 (موجود)
$doubled = array_map(fn($n) => $n * 2, $nums);
$big = array_filter($nums, fn($n) => $n > 4);

// متداخلة: قائمة منتجات
$products = [
    [\"name\" => \"سماعة\", \"price\" => 450],
    [\"name\" => \"شاحن\",  \"price\" => 200],
];
foreach ($products as $p) {
    echo $p[\"name\"] . \": \" . $p[\"price\"] . \"<br>\";
}
?>""",
  "codeExplanation": {
    "ar": [
      "[] الصيغة الحديثة المختصرة لإنشاء المصفوفات (بدل array() القديمة).",
      "$colors[] بقوسين فارغين تضيف بأول فهرس متاح تلقائيًا.",
      "isset تفحص وجود المفتاح قبل استخدامه فتجنب تحذيرات المفاتيح الغائبة.",
      "sort ترتب المفهرسة تصاعديًا وتعيد ترقيم المفاتيح، وللترابطية asort تحفظ المفاتيح.",
      "fn($n) => $n * 2 دالة سهمية قصيرة تمرر لـ array_map لتطبق على كل عنصر.",
      "array_filter تبقي ما يحقق الشرط فقط وتحفظ مفاتيحه الأصلية.",
      "المتداخلة: $p مصفوفة ترابطية تمثل منتجًا واحدًا في كل دورة."
    ],
    "en": [
      "[] is the modern short array syntax (replacing the old array()).",
      "$colors[] with empty brackets appends at the first available index automatically.",
      "isset checks a key's existence before use, avoiding missing-key warnings.",
      "sort orders indexed arrays ascending, renumbering keys; for associative ones, asort preserves keys.",
      "fn($n) => $n * 2 is a short arrow function passed to array_map, applying to each element.",
      "array_filter keeps only what meets the condition, preserving original keys.",
      "Nesting: $p is an associative array representing one product each round."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الوصول لمفتاح غير موجود دون isset فيظهر تحذير وقيمة null.",
      "sort على مصفوفة ترابطية فتفقد مفاتيحها المسماة إلى الأبد.",
      "الخلط بين in_array (تبحث قيمة) وarray_key_exists (تبحث مفتاحًا).",
      "نسيان أن array_filter تحفظ المفاتيح فتظهر فجوات في الفهارس.",
      "تعديل قيم foreach دون مرجع & فلا يتغير الأصل."
    ],
    "en": [
      "Accessing a missing key without isset, showing a warning and a null value.",
      "Sorting an associative array with sort, losing its named keys forever.",
      "Mixing up in_array (searches values) with array_key_exists (searches keys).",
      "Forgetting array_filter preserves keys, leaving gaps in the indexes.",
      "Modifying foreach values without an & reference, so the original never changes."
    ]
  },
  "exercise": {
    "ar": "ابنِ سجل طلاب: مصفوفة متداخلة بخمسة طلاب (اسم ودرجة ومدينة). اعرضهم في جدول HTML، واحسب المتوسط بجمع داخل foreach، واستخرج المتفوقين (90+) بـ array_filter، ورتّبهم بالدرجة تنازليًا بـ usort مع دالة مقارنة، واطبع أسماء المدن الفريدة بـ array_unique على array_column.",
    "en": "Build a student register: a nested array of five students (name, grade, city). Display them in an HTML table, compute the average by summing inside a foreach, extract top students (90+) with array_filter, sort by grade descending with usort and a comparison function, and print the unique city names via array_unique over array_column."
  },
  "summary": {
    "ar": "مصفوفات PHP مفهرسة بالأرقام أو ترابطية بالمفاتيح، تضاف بـ [] وتقرأ بـ [مفتاح] وتفحص بـ isset. دوالها (count وsort وarray_map وarray_filter) وforeach تنجز كل معالجة يومية، والمتداخلة منها تنموذج البيانات الحقيقية.",
    "en": "PHP arrays are number-indexed or key-associative, added to with [], read via [key], and checked with isset. Their functions (count, sort, array_map, array_filter) plus foreach handle every daily task, and nested ones model real data."
  }
},
{
  "explanation": {
    "ar": "الدوال تنظم كود PHP لوحدات قابلة لإعادة الاستخدام. التعريف بكلمة function ثم الاسم ثم المعاملات: function greet($name) { ... }، والاستدعاء بالاسم مباشرة بلا كلاس. return تعيد قيمة وتنهي التنفيذ، وبلا return تعيد الدالة null ضمنًا. والمعاملات تقبل قيمًا افتراضية فتصبح اختيارية: function greet($name, $greeting = \"أهلًا\"). والقاعدة المفاجئة للقادمين من لغات أخرى: المتغيرات العامة خارج الدالة غير مرئية داخلها تلقائيًا؛ النطاق معزول، وكل دالة عالمها المستقل (وهذا في الحقيقة حماية ممتازة). مرر ما تحتاجه الدالة معاملات بدل الاعتماد على الخارج. وتقبل PHP دوال مجهولة تخزن في متغيرات، ودوال سهمية قصيرة fn($x) => $x * 2 للاستخدامات السريعة مع array_map وأخواتها. ومع PHP الحديثة يمكن تحديد أنواع المعاملات والإرجاع (type hints) لأخطاء تُكشف مبكرًا.",
    "en": "Functions organize PHP code into reusable units. Definition uses the word function, then the name, then parameters: function greet($name) { ... }, called directly by name with no class. return sends back a value and ends execution, and without return the function implicitly yields null. Parameters accept default values, becoming optional: function greet($name, $greeting = \"hello\"). The rule surprising newcomers from other languages: global variables outside a function are invisible inside it automatically; scope is isolated, each function its own world (which is actually excellent protection). Pass what the function needs as parameters instead of leaning on the outside. PHP also accepts anonymous functions stored in variables, and short arrow functions fn($x) => $x * 2 for quick use with array_map and its siblings. Modern PHP allows parameter and return type hints, surfacing errors early."
  },
  "code": """<?php
// دالة أساسية
function greet($name) {
    return \"أهلًا \" . $name . \"!\";
}
echo greet(\"ملك\");

// معاملات افتراضية
function orderDrink($drink, $size = \"وسط\", $sugar = true) {
    $s = $sugar ? \"بسكر\" : \"بدون سكر\";
    return \"$drink حجم $size $s\";
}
echo orderDrink(\"قهوة\");                 // الافتراضيات تعمل
echo orderDrink(\"شاي\", \"كبير\", false);

// أنواع صريحة (PHP 7+)
function add(int $a, int $b): int {
    return $a + $b;
}
function average(array $nums): float {
    return array_sum($nums) / count($nums);
}

// النطاق معزول
$rate = 0.14;
function addTax($price) {
    // $rate غير موجودة هنا!
    return $price * 1.14;
}
// الأفضل: تمريرها معاملًا
function addTax2($price, $rate) {
    return $price * (1 + $rate);
}

// دالة مجهولة وسهمية
$discount = function($p) { return $p * 0.9; };
$prices = [100, 200, 300];
$sale = array_map(fn($p) => $p * 0.75, $prices);
?>""",
  "codeExplanation": {
    "ar": [
      "function greet($name) تعريف، وgreet(\"ملك\") استدعاء بلا بادئات.",
      "المعاملات الافتراضية تأتي في النهاية دائمًا: الاختياري بعد الإجباري.",
      "orderDrink(\"قهوة\") تستخدم كل الافتراضيات، والقيم المرسلة تطابق بالترتيب.",
      "int $a و: int تلميحات أنواع: المحرك يرفض قيمة مخالفة مبكرًا بدل أعطال صامتة.",
      "داخل الدالة لا ترى $rate الخارجية: مررها معاملًا كما في addTax2.",
      "الدالة المجهولة تخزن في متغير وتستدعى بـ $discount(100).",
      "fn السهمية تلتقط متغيرات خارجها تلقائيًا بعكس المجهولة الكاملة."
    ],
    "en": [
      "function greet($name) is the definition, and greet(\"Malak\") the call, with no prefixes.",
      "Default parameters always come last: optional after mandatory.",
      "orderDrink(\"coffee\") uses every default, and sent values match by position.",
      "int $a and : int are type hints: the engine rejects mismatched values early instead of failing silently.",
      "Inside the function, the outer $rate is invisible: pass it as a parameter as in addTax2.",
      "The anonymous function stores in a variable, called via $discount(100).",
      "The fn arrow captures outer variables automatically, unlike the full anonymous form."
    ]
  },
  "commonMistakes": {
    "ar": [
      "توقع رؤية المتغيرات العامة داخل الدالة فتجدها فارغة؛ مررها معاملات.",
      "معامل افتراضي قبل إجباري في التعريف فيرفضه المحرك.",
      "نسيان return فتعيد الدالة null وتتعطل الحسابات التالية.",
      "تلميح نوع int وتمرير نص \"خمسة\" فيرمي TypeError.",
      "إعادة تعريف دالة بنفس الاسم مرتين (بملفات مضمنة متكررة) فتتعطل الصفحة."
    ],
    "en": [
      "Expecting global variables to be visible inside a function, finding them empty; pass them as parameters.",
      "A default parameter before a mandatory one in the definition, refused by the engine.",
      "Forgetting return, so the function yields null and later calculations break.",
      "An int type hint receiving the text \"five\", throwing a TypeError.",
      "Redefining a same-named function twice (via repeatedly included files), crashing the page."
    ]
  },
  "exercise": {
    "ar": "اكتب مكتبة متجر بأربع دوال: formatPrice($amount, $currency = \"جنيه\") تعيد السعر منسقًا برقمين عشريين، وcartTotal(array $items): float تجمع أسعار مصفوفة منتجات، وapplyDiscount($total, $percent) بفحص أن النسبة بين 0 و100 وإلا تعيد الإجمالي كما هو، وshippingCost($total) مجاني فوق 500 وإلا 30. استدعها معًا لتبني فاتورة كاملة مطبوعة.",
    "en": "Write a shop library of four functions: formatPrice($amount, $currency = \"pounds\") returning the price formatted to two decimals, cartTotal(array $items): float summing a products array's prices, applyDiscount($total, $percent) checking the percentage is 0-100 or returning the total unchanged, and shippingCost($total), free over 500, else 30. Call them together to build a complete printed invoice."
  },
  "summary": {
    "ar": "function تعرف الدوال بمعاملات افتراضية اختيارية وreturn للإرجاع، والنطاق معزول فمرر ما تحتاجه. تلميحات الأنواع تكشف الأخطاء مبكرًا، والدوال المجهولة والسهمية تخدم الاستخدامات السريعة.",
    "en": "function defines functions with optional default parameters and return for output, with isolated scope, so pass what you need. Type hints surface errors early, and anonymous and arrow functions serve quick uses."
  }
},
{
  "explanation": {
    "ar": "النماذج جسر تفاعل المستخدم مع الخادم: نموذج HTML يجمع البيانات ويرسلها لملف PHP يعالجها. النموذج يحدد action (أين تذهب البيانات) وmethod (كيف). الطريقتان: GET تلحق البيانات بالعنوان ?name=malak&age=19 فتصلح للبحث والفلاتر (مرئية وقابلة للمشاركة ومحدودة الطول)، وPOST ترسلها مخفية في جسم الطلب فتصلح للتسجيل والبيانات الحساسة والطويلة. في PHP تصل البيانات مصفوفات سحرية جاهزة: $_GET و$_POST و$_REQUEST، مفاتيحها أسماء حقول النموذج (خاصية name في كل input). وقواعد الأمان الذهبية: لا تثق بأي مدخل أبدًا: افحص الوجود بـ isset أو ??، ونظف بـ trim، وتحقق من النوع، وعند عرض مدخلات المستخدم في الصفحة مررها بـ htmlspecialchars دائمًا لمنع هجمات XSS التي تزرع كودًا خبيثًا في صفحتك.",
    "en": "Forms are the bridge of user-server interaction: an HTML form collects data and sends it to a PHP file for processing. The form sets action (where data goes) and method (how). The two methods: GET appends data to the address as ?name=malak&age=19, suiting search and filters (visible, shareable, length-limited), while POST sends it hidden in the request body, suiting registration and sensitive or long data. In PHP, data arrives in ready magic arrays: $_GET, $_POST, and $_REQUEST, keyed by the form fields' names (the name attribute on each input). Golden security rules: never trust any input: check existence with isset or ??, clean with trim, verify the type, and when displaying user input on the page, always pass it through htmlspecialchars to block XSS attacks that plant malicious code in your page."
  },
  "code": """<!-- الملف: form.html -->
<form action=\"welcome.php\" method=\"POST\">
  <label>الاسم: <input type=\"text\" name=\"username\" required></label>
  <label>السن: <input type=\"number\" name=\"age\" min=\"1\"></label>
  <label>المدينة:
    <select name=\"city\">
      <option value=\"cairo\">القاهرة</option>
      <option value=\"giza\">الجيزة</option>
    </select>
  </label>
  <button type=\"submit\">أرسل</button>
</form>

<?php
// الملف: welcome.php
if ($_SERVER[\"REQUEST_METHOD\"] === \"POST\") {
    // استقبال آمن مع قيم افتراضية
    $name = trim($_POST[\"username\"] ?? \"\");
    $age  = (int) ($_POST[\"age\"] ?? 0);
    $city = $_POST[\"city\"] ?? \"غير محددة\";

    // تحقق
    if ($name === \"\") {
        echo \"الاسم مطلوب!\";
    } elseif ($age < 1 || $age > 120) {
        echo \"سن غير منطقي!\";
    } else {
        // عرض آمن: htmlspecialchars ضد XSS
        echo \"<h2>أهلًا \" . htmlspecialchars($name) . \"</h2>\";
        echo \"<p>سنك $age وتسكن في \" . htmlspecialchars($city) . \"</p>\";
    }
} else {
    echo \"أرسل النموذج أولًا\";
}
?>""",
  "codeExplanation": {
    "ar": [
      "method=\"POST\" ترسل البيانات مخفية في جسم الطلب لا في العنوان.",
      "خاصية name في كل input هي مفتاحه في مصفوفة $_POST.",
      "$_SERVER[\"REQUEST_METHOD\"] تخبرك هل وصلت الصفحة بإرسال نموذج أم زيارة عادية.",
      "?? \"\" قيمة افتراضية تحمي من تحذيرات المفاتيح الغائبة.",
      "trim تنظف المسافات الطرفية، و(int) يحول النص الوارد لرقم مضمون.",
      "htmlspecialchars تحول < و> لرموز آمنة فيظهر النص نصًا لا كودًا منفذًا.",
      "required وmin تحقق أولي في المتصفح، لكن تحقق الخادم هو الحامي الحقيقي."
    ],
    "en": [
      "method=\"POST\" sends data hidden in the request body, not in the address.",
      "The name attribute on each input is its key in the $_POST array.",
      "$_SERVER[\"REQUEST_METHOD\"] tells whether the page arrived via form submission or an ordinary visit.",
      "?? \"\" supplies a default guarding against missing-key warnings.",
      "trim cleans edge whitespace, and (int) converts incoming text to a guaranteed number.",
      "htmlspecialchars converts < and > to safe entities, so text renders as text, not executed code.",
      "required and min are a first browser-side check, but server-side checking is the real guard."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان name على الحقول فلا تصل بياناتها أبدًا مهما كتب المستخدم.",
      "عرض مدخلات المستخدم مباشرة بلا htmlspecialchars: باب مفتوح لـ XSS.",
      "استخدام GET لكلمات السر والبيانات الحساسة فتظهر في العنوان والسجلات.",
      "الثقة بتحقق المتصفح وحده؛ يتجاوزه أي طلب يدوي، فكرره على الخادم.",
      "قراءة $_POST[\"field\"] مباشرة بلا ?? فتنفجر تحذيرات عند الغياب."
    ],
    "en": [
      "Forgetting name on fields, so their data never arrives whatever the user types.",
      "Displaying user input directly without htmlspecialchars: an open door to XSS.",
      "Using GET for passwords and sensitive data, exposing them in the address and logs.",
      "Trusting browser validation alone; any manual request bypasses it, so repeat checks on the server.",
      "Reading $_POST[\"field\"] directly without ??, exploding warnings on absence."
    ]
  },
  "exercise": {
    "ar": "ابنِ نموذج تسجيل دورة: اسم وبريد ودورة مختارة من قائمة ومستوى (مبتدئ/متقدم). عالجه في نفس الملف بفحص REQUEST_METHOD: تحقق من الاسم غير الفارغ والبريد بـ filter_var مع FILTER_VALIDATE_EMAIL، واعرض بطاقة تأكيد منسقة بكل البيانات عبر htmlspecialchars، مع رسالة خطأ واضحة لكل حقل فاشل.",
    "en": "Build a course registration form: name, email, a course chosen from a list, and a level (beginner/advanced). Process it in the same file by checking REQUEST_METHOD: validate the non-empty name and the email with filter_var and FILTER_VALIDATE_EMAIL, and show a formatted confirmation card with all data through htmlspecialchars, with a clear error message per failing field."
  },
  "summary": {
    "ar": "النموذج يرسل بـ GET الظاهرة أو POST المخفية، وتصل البيانات لـ $_GET و$_POST بمفاتيح name. القواعد الذهبية: افحص الوجود بـ ?? ونظف بـ trim وتحقق على الخادم واعرض دائمًا عبر htmlspecialchars.",
    "en": "The form sends via visible GET or hidden POST, data arriving in $_GET and $_POST keyed by name. Golden rules: check existence with ??, clean with trim, validate on the server, and always display through htmlspecialchars."
  }
},
{
  "explanation": {
    "ar": "PDO هي الطريقة الاحترافية الموحدة للتعامل مع قواعد البيانات في PHP: واجهة واحدة تعمل مع MySQL وPostgreSQL وSQLite وغيرها، فتبدل قاعدة البيانات بتغيير سطر الاتصال فقط. الاتصال بكائن PDO يحمل عنوان الخادم واسم القاعدة وبيانات الدخول، داخل try-catch لالتقاط فشل الاتصال بأمان. القاعدة الأمنية الأهم في تاريخ PHP: Prepared Statements دائمًا. لا تضع مدخلات المستخدم في نص SQL أبدًا (حقن SQL يسرق قواعد بيانات كاملة)، بل استخدم prepare بعلامات استفهام :placeholder ثم execute بالقيم، فتعزل قاعدة البيانات الأوامر عن البيانات تمامًا. قراءة النتائج بـ fetch لصف واحد أو fetchAll لكل الصفوف كمصفوفات ترابطية. والتعديلات (INSERT وUPDATE وDELETE) بنفس prepare وexecute، وrowCount تخبرك كم صفًا تأثر.",
    "en": "PDO is PHP's professional, unified way of working with databases: one interface working with MySQL, PostgreSQL, SQLite, and more, switching databases by changing just the connection line. The connection is a PDO object carrying the server address, database name, and credentials, wrapped in try-catch to safely catch connection failure. The most important security rule in PHP history: Prepared Statements, always. Never place user input inside SQL text (SQL injection steals whole databases); instead use prepare with :placeholder marks then execute with values, so the database fully separates commands from data. Results are read with fetch for one row or fetchAll for all rows as associative arrays. Modifications (INSERT, UPDATE, DELETE) use the same prepare and execute, and rowCount tells you how many rows were affected."
  },
  "code": """<?php
// الاتصال بأمان
try {
    $db = new PDO(
        \"mysql:host=localhost;dbname=school;charset=utf8mb4\",
        \"dbuser\",
        \"dbpass\"
    );
    $db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (PDOException $e) {
    die(\"فشل الاتصال بقاعدة البيانات\");
}

// قراءة آمنة بـ prepared statement
$city = $_GET[\"city\"] ?? \"القاهرة\";
$stmt = $db->prepare(\"SELECT * FROM students WHERE city = :city\");
$stmt->execute([\"city\" => $city]);
$students = $stmt->fetchAll(PDO::FETCH_ASSOC);

foreach ($students as $s) {
    echo htmlspecialchars($s[\"name\"]) . \" - \" . $s[\"age\"] . \"<br>\";
}

// صف واحد
$stmt = $db->prepare(\"SELECT * FROM students WHERE id = ?\");
$stmt->execute([3]);
$student = $stmt->fetch(PDO::FETCH_ASSOC);

// إدخال آمن
$stmt = $db->prepare(
    \"INSERT INTO students (name, age, city) VALUES (?, ?, ?)\"
);
$stmt->execute([\"ملك\", 19, \"القاهرة\"]);
echo \"أضيف الطالب رقم \" . $db->lastInsertId();

// تعديل وحذف
$stmt = $db->prepare(\"UPDATE students SET age = age + 1 WHERE id = ?\");
$stmt->execute([3]);
echo $stmt->rowCount() . \" صف تأثر\";
?>""",
  "codeExplanation": {
    "ar": [
      "سلسلة الاتصال DSN تحدد نوع القاعدة والخادم واسمها والترميز utf8mb4 الضروري للعربية.",
      "ERRMODE_EXCEPTION يجعل أخطاء SQL تظهر استثناءات تلتقطها بدل صمت مميت.",
      "die توقف الصفحة برسالة عامة: لا تعرض تفاصيل الخطأ التقنية للزائر أبدًا.",
      ":city علامة موضع مسماة، و? موضع مرقم: كلاهما يفصل البيانات عن الأمر فصلًا تامًا.",
      "execute([\"city\" => $city]) تمرر القيمة عبر القناة الآمنة لا داخل نص SQL.",
      "FETCH_ASSOC تعيد الصفوف مصفوفات ترابطية بالأسماء لا الأرقام.",
      "lastInsertId تعيد معرف الصف المدرج للتو: مفيدة للربط الفوري."
    ],
    "en": [
      "The DSN connection string sets the database type, server, name, and the utf8mb4 charset, vital for Arabic.",
      "ERRMODE_EXCEPTION makes SQL errors surface as catchable exceptions instead of deadly silence.",
      "die stops the page with a generic message: never show technical error details to visitors.",
      ":city is a named placeholder, and ? a numbered one: both fully separating data from command.",
      "execute([\"city\" => $city]) passes the value through the safe channel, not inside the SQL text.",
      "FETCH_ASSOC returns rows as associative arrays by name, not number.",
      "lastInsertId returns the just-inserted row's id: useful for immediate linking."
    ]
  },
  "commonMistakes": {
    "ar": [
      "لصق مدخلات المستخدم في نص SQL بـ . أو \"$var\": حقن SQL جاهز بلا حماية.",
      "نسيان charset=utf8mb4 فتتحول العربية لرموز ؟؟؟ غامضة.",
      "عرض رسالة الخطأ التقنية $e->getMessage() للزوار فتكشف بنية القاعدة.",
      "خلط ترتيب القيم في execute مع علامات ? المرقمة.",
      "نسيان fetch فاستخدام $stmt نفسه كأنه البيانات."
    ],
    "en": [
      "Gluing user input into SQL text with . or \"$var\": ready-made unprotected SQL injection.",
      "Forgetting charset=utf8mb4, so Arabic turns into cryptic ؟؟؟ symbols.",
      "Showing visitors the technical error message $e->getMessage(), revealing the database structure.",
      "Mixing up the value order in execute with numbered ? marks.",
      "Forgetting fetch, using $stmt itself as if it were the data."
    ]
  },
  "exercise": {
    "ar": "ابنِ دفتر زوار: أنشئ قاعدة sqlite وجدول guests (معرف واسم ورسالة ووقت). نموذج باسم ورسالة يحفظ بـ prepared statement، وصفحة تعرض آخر 10 رسائل بجدول (مع htmlspecialchars للعرض). جرّب إدخال نص بوسوم HTML وتأكد أنه يظهر نصًا آمنًا، وأدخل علامة استفهام وتأكد أن prepare حماها.",
    "en": "Build a guestbook: create a SQLite database and a guests table (id, name, message, time). A form with name and message saved via prepared statement, and a page showing the latest 10 messages in a table (with htmlspecialchars on display). Try entering text with HTML tags and confirm it shows as safe text, and enter a quote mark, confirming prepare protected it."
  },
  "summary": {
    "ar": "PDO توصلك بأي قاعدة بيانات بواجهة واحدة داخل try-catch. القاعدة المقدسة: prepared statements بـ prepare وexecute دائمًا، فلا مدخلات في نص SQL أبدًا. fetch وfetchAll للقراءة وrowCount للتعديلات.",
    "en": "PDO connects you to any database with one interface inside try-catch. The sacred rule: prepared statements with prepare and execute, always, with no input in SQL text ever. fetch and fetchAll read, rowCount reports modifications."
  }
}
]
