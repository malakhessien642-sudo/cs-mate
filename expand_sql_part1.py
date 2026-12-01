# -*- coding: utf-8 -*-
# Expanded content for SQL lessons 1-4
UPDATES = [
{
  "explanation": {
    "ar": "SQL هي لغة التعامل مع قواعد البيانات العلائقية: بها تسأل البيانات وتضيفها وتعدلها وتحذفها. قاعدة البيانات مجموعة جداول، والجدول صفوف (سجلات) وأعمدة (حقول): جدول students مثلًا فيه صف لكل طالب وأعمدة كالاسم والعمر والمدينة. وجملة SELECT هي أشهر جملة على الإطلاق: تطلب من قاعدة البيانات إرجاع بيانات. SELECT * FROM students تعني \"أحضر كل الأعمدة من كل الصفوف\"، والنجمة تعني كل الأعمدة. وللدقة: SELECT name, age FROM students تحضر عمودين فقط، وهي عادة أفضل من النجمة لأنك تأخذ ما تحتاجه فقط. ويمكن إعادة تسمية العمود في النتيجة بـ AS: SELECT name AS student_name. وSQL ليست حساسة لحالة الأحرف في كلماتها (select تعمل) لكن التقليد كتابتها بأحرف كبيرة للوضوح.",
    "en": "SQL is the language for working with relational databases: with it you ask for data, add it, modify it, and delete it. A database is a set of tables, and a table is rows (records) and columns (fields): a students table, for example, holds one row per student and columns like name, age, and city. The SELECT statement is the most famous statement of all: it asks the database to return data. SELECT * FROM students means \"bring every column from every row\", the star meaning all columns. For precision: SELECT name, age FROM students fetches only two columns, a better habit than the star since you take only what you need. A column can be renamed in the result with AS: SELECT name AS student_name. SQL is not case-sensitive in its keywords (select works), but tradition writes them capitalized for clarity."
  },
  "code": """-- جدول students:
-- id | name  | age | city
-- 1  | ملك   | 19  | القاهرة
-- 2  | عمر   | 22  | الجيزة
-- 3  | سارة  | 20  | القاهرة

-- كل البيانات
SELECT * FROM students;

-- أعمدة محددة فقط
SELECT name, age FROM students;

-- إعادة تسمية العمود في النتيجة
SELECT name AS student_name, city AS town
FROM students;

-- قيم مميزة بلا تكرار
SELECT DISTINCT city FROM students;
-- النتيجة: القاهرة، الجيزة (القاهرة مرة واحدة)""",
  "codeExplanation": {
    "ar": [
      "-- يبدأ تعليقًا في SQL، والسطر بعده غير منفذ.",
      "SELECT * تجلب كل الأعمدة: سريعة للاستكشاف لكنها مهدرة في التطبيقات الحقيقية.",
      "تحديد الأعمدة بالاسم أسرع وأوضح: خذ ما تحتاجه فقط.",
      "AS student_name تغير عنوان العمود في النتيجة دون المساس بالجدول.",
      "DISTINCT تحذف الصفوف المكررة في النتيجة وتبقي القيم الفريدة.",
      "كل جملة SQL تنتهي بفاصلة منقوطة؛ المتصفحات الحديثة تتساهل لكن اكتبها دائمًا."
    ],
    "en": [
      "-- starts a comment in SQL; the rest of the line is not executed.",
      "SELECT * fetches all columns: quick for exploring but wasteful in real applications.",
      "Naming the columns is faster and clearer: take only what you need.",
      "AS student_name changes the column's heading in the result without touching the table.",
      "DISTINCT removes duplicate rows from the result, keeping unique values.",
      "Every SQL statement ends with a semicolon; modern engines tolerate its absence but always write it."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام SELECT * دائمًا حتى مع الحاجة لعمودين من عشرين.",
      "نسيان FROM فيظن المحرك أنك تختار من فراغ.",
      "خلط ترتيب الجملة: FROM قبل SELECT خطأ تركيبي.",
      "توقع أن AS تغير اسم العمود في الجدول نفسه؛ هي تجميلية للنتيجة فقط.",
      "كتابة اسم عمود بخطأ إملائي فيظهر خطأ \"عمود غير موجود\"."
    ],
    "en": [
      "Using SELECT * always, even when two of twenty columns are needed.",
      "Forgetting FROM, leaving the engine selecting from nowhere.",
      "Mixing up statement order: FROM before SELECT is a syntax error.",
      "Expecting AS to rename the column in the table itself; it only beautifies the result.",
      "Misspelling a column name, producing a \"column not found\" error."
    ]
  },
  "exercise": {
    "ar": "لديك جدول employees بأعمدة id وname وdepartment وsalary وcity. اكتب أربع جمل: كل البيانات، الأسماء والرواتب فقط، الأسماء بعنوان معرب employee_name، وقائمة الأقسام بلا تكرار. نفّذها في أي محرر SQL أونلاين وتأكد من النتائج.",
    "en": "Given an employees table with columns id, name, department, salary, and city, write four statements: all data, names and salaries only, names under the Arabic heading employee_name, and a duplicate-free department list. Run them in any online SQL editor and verify the results."
  },
  "summary": {
    "ar": "SQL لغة قواعد البيانات، وجداولها صفوف وأعمدة. SELECT تستعلم: * للكل، أسماء الأعمدة للدقة، AS لإعادة التسمية في النتيجة، وDISTINCT لإزالة التكرار.",
    "en": "SQL is the database language, its tables rows and columns. SELECT queries: * for everything, column names for precision, AS for renaming in the result, and DISTINCT for removing duplicates."
  }
},
{
  "explanation": {
    "ar": "WHERE هي فلتر SQL: تختار من الصفوف ما يطابق شرطًا فقط. SELECT * FROM students WHERE age > 18 تحضر من تجاوز الثامنة عشرة. شروط المقارنة المعتادة كلها موجودة: = و!= (أو <>) و> و< و>= و<=. وتُركّب بـ AND (يجب تحقق الشرطين) وOR (يكفي أحدهما) وNOT للنفي، مع أقواس لضبط الأولوية لأن AND تسبق OR. ومعاملات خاصة تسهل الحياة: BETWEEN للمجالات (age BETWEEN 18 و25 يشمل الطرفين)، وIN لقائمة قيم (city IN ('القاهرة', 'الجيزة')) بدل OR المتكررة، وLIKE لأنماط النصوص مع % التي تعني \"أي شيء\" (name LIKE 'م%' للأسماء البادئة بميم)، وIS NULL للقيم الفارغة لأن = NULL لا تعمل أبدًا. تذكر: النصوص بين علامتي اقتباس مفردتين.",
    "en": "WHERE is SQL's filter: it picks only rows matching a condition. SELECT * FROM students WHERE age > 18 fetches those over eighteen. All the usual comparisons exist: =, != (or <>), >, <, >=, <=. They combine with AND (both conditions required), OR (either suffices), and NOT for negation, with parentheses to control precedence since AND binds before OR. Special operators ease life: BETWEEN for ranges (age BETWEEN 18 AND 25, endpoints included), IN for a value list (city IN ('Cairo', 'Giza')) replacing repeated ORs, LIKE for text patterns with % meaning \"anything\" (name LIKE 'M%' for names starting with M), and IS NULL for empty values since = NULL never works. Remember: text values go in single quotes."
  },
  "code": """-- شرط بسيط
SELECT * FROM students WHERE age > 18;

-- تركيب بـ AND و OR مع أقواس
SELECT name, city FROM students
WHERE (city = 'القاهرة' OR city = 'الجيزة')
  AND age >= 20;

-- نفس النتيجة بـ IN
SELECT name FROM students
WHERE city IN ('القاهرة', 'الجيزة');

-- مجال شامل الطرفين
SELECT * FROM students
WHERE age BETWEEN 18 AND 22;

-- نمط نصي
SELECT * FROM students
WHERE name LIKE '%حسين';   -- تنتهي بحسين

-- القيم الفارغة
SELECT * FROM students
WHERE city IS NULL;        -- وليس = NULL""",
  "codeExplanation": {
    "ar": [
      "WHERE تأتي بعد FROM وقبل أي ترتيب أو تجميع.",
      "الأقواس ضرورية مع خلط AND وOR لأن AND أسبق تنفيذًا.",
      "IN اختصار أنيق لسلسلة OR على نفس العمود.",
      "BETWEEN يشمل الطرفين: 18 و22 داخلان في النتيجة.",
      "% في LIKE تعني صفر حرف أو أكثر: '%حسين' تلتقط كل ما ينتهي بها.",
      "NULL ليست قيمة بل \"غياب قيمة\"، فلا تقارنها بـ = بل بـ IS NULL.",
      "النصوص بعلامتي اقتباس مفردتين، والأرقام بلا اقتباس."
    ],
    "en": [
      "WHERE comes after FROM and before any sorting or grouping.",
      "Parentheses are essential when mixing AND and OR, since AND runs first.",
      "IN is an elegant shortcut for a chain of ORs on the same column.",
      "BETWEEN includes both endpoints: 18 and 22 are in the result.",
      "% in LIKE means zero or more characters: '%حسين' catches anything ending with it.",
      "NULL is not a value but \"absence of value\", so compare it with IS NULL, never =.",
      "Text values take single quotes; numbers take none."
    ]
  },
  "commonMistakes": {
    "ar": [
      "= NULL بدل IS NULL فلا يعود أي صف أبدًا حتى لو وُجدت فراغات.",
      "خلط AND وOR بلا أقواس فيأتي التفسير عكس المقصود.",
      "علامتا اقتباس مزدوجتان للنصوص؛ بعض المحركات ترفضها أو تفسرها كأسماء أعمدة.",
      "WHERE بعد ORDER BY؛ ترتيب الجمل: FROM ثم WHERE ثم GROUP BY ثم ORDER BY.",
      "LIKE بلا % فيصبح مساواة عادية بلا معنى."
    ],
    "en": [
      "= NULL instead of IS NULL, never returning any row even when blanks exist.",
      "Mixing AND and OR without parentheses, so the interpretation comes out opposite the intent.",
      "Double quotes for text; some engines refuse them or read them as column names.",
      "WHERE after ORDER BY; clause order is FROM, WHERE, GROUP BY, then ORDER BY.",
      "LIKE with no %, becoming a pointless plain equality."
    ]
  },
  "exercise": {
    "ar": "على جدول employees اكتب خمس جمل: موظفو قسم IT، من رواتبهم بين 5000 و9000، من يعملون في القاهرة أو الإسكندرية بـ IN، من أسماؤهم تبدأ بحرف أ بـ LIKE، ومن خانة المدير لديهم فارغة. جرّب خلط AND وOR بأقواس وبدونها وقارن النتائج.",
    "en": "On the employees table write five statements: IT department staff, those with salaries between 5000 and 9000, those working in Cairo or Alexandria via IN, those whose names start with the letter A via LIKE, and those with an empty manager field. Try mixing AND and OR with and without parentheses and compare results."
  },
  "summary": {
    "ar": "WHERE تصفي الصفوف بشروط المقارنة المركبة بـ AND وOR بأقواس. BETWEEN للمجالات، IN للقوائم، LIKE مع % للأنماط النصية، وIS NULL للفراغات. النصوص باقتباس مفرد.",
    "en": "WHERE filters rows with comparison conditions composed by AND and OR in parentheses. BETWEEN for ranges, IN for lists, LIKE with % for text patterns, and IS NULL for blanks. Text takes single quotes."
  }
},
{
  "explanation": {
    "ar": "بعد جلب البيانات وتصفيتها نحتاج ترتيبها وتحديد كميتها. ORDER BY يرتب النتيجة بعمود أو أكثر: تصاعديًا افتراضيًا (ASC) أو تنازليًا بـ DESC. SELECT * FROM students ORDER BY grade DESC يعرض الأعلى درجة أولًا. ويمكن الترتيب بأكثر من عمود: ORDER BY city ASC, grade DESC يرتب بالمدينة أولًا ثم بالدرجة داخل كل مدينة. LIMIT يقتطع عدد الصفوف المعادة: LIMIT 5 لأول خمسة فقط، ومع ORDER BY يصنع قوائم \"الأفضل\": أعلى 10 درجات، أحدث 3 طلبات. وفي معيار SQL يوجد OFFSET للتخطي (LIMIT 10 OFFSET 20 يعني تخطَّ أول 20 وأحضر العشرة التالية) وهو أساس ترقيم الصفحات في المواقع. تذكر الترتيب الصارم للجمل: SELECT ثم FROM ثم WHERE ثم ORDER BY ثم LIMIT.",
    "en": "After fetching and filtering data we need to order it and limit its amount. ORDER BY sorts the result by one or more columns: ascending by default (ASC) or descending with DESC. SELECT * FROM students ORDER BY grade DESC shows the highest grade first. Sorting by multiple columns works too: ORDER BY city ASC, grade DESC sorts by city first, then by grade within each city. LIMIT caps the returned row count: LIMIT 5 for just the first five, and with ORDER BY it makes \"top\" lists: top 10 grades, latest 3 orders. Standard SQL also has OFFSET for skipping (LIMIT 10 OFFSET 20 means skip the first 20 and fetch the next ten), the basis of website pagination. Remember the strict clause order: SELECT, then FROM, then WHERE, then ORDER BY, then LIMIT."
  },
  "code": """-- الأعلى درجة أولًا
SELECT name, grade FROM students
ORDER BY grade DESC;

-- ترتيب مزدوج: المدينة ثم الدرجة
SELECT name, city, grade FROM students
ORDER BY city ASC, grade DESC;

-- أفضل 3 طلاب
SELECT name, grade FROM students
ORDER BY grade DESC
LIMIT 3;

-- أحدث 5 طلبات
SELECT * FROM orders
ORDER BY created_at DESC
LIMIT 5;

-- ترقيم الصفحات: الصفحة الثالثة (10 لكل صفحة)
SELECT name FROM students
ORDER BY name
LIMIT 10 OFFSET 20;""",
  "codeExplanation": {
    "ar": [
      "ASC افتراضية فلا حاجة لكتابتها، لكن كتابتها تزيد الوضوح.",
      "الترتيب المزدوج يحسم التعادل في العمود الأول بالعمود الثاني.",
      "DESC مع LIMIT 3 تعطي \"أفضل ثلاثة\": رتّب ثم اقتطع.",
      "ترتيب التنفيذ المنطقي: WHERE يصفّي أولًا ثم ORDER BY يرتب ثم LIMIT يقتطع.",
      "OFFSET 20 يتخطى أول صفحتين (10 + 10) فيبدأ من السجل 21.",
      "الترتيب بالنصوص يتبع الترتيب الأبجدي حسب ترميز قاعدة البيانات."
    ],
    "en": [
      "ASC is the default, so it need not be written, though writing it adds clarity.",
      "Multi-column sorting breaks ties in the first column with the second.",
      "DESC with LIMIT 3 yields the \"top three\": sort, then cut.",
      "Logical execution order: WHERE filters first, then ORDER BY sorts, then LIMIT cuts.",
      "OFFSET 20 skips the first two pages (10 + 10), starting at record 21.",
      "Text sorting follows alphabetical order per the database's collation."
    ]
  },
  "commonMistakes": {
    "ar": [
      "LIMIT قبل ORDER BY؛ القواعد الصارمة ترفض القلب.",
      "نسيان DESC فيأتي \"الأفضل\" بالأسوأ أولًا.",
      "توقع ترتيب ثابت بلا ORDER BY؛ قاعدة البيانات لا تضمن أي ترتيب افتراضي.",
      "حساب OFFSET خطأ فيترقيم الصفحات مكررًا أو ناقصًا سجلات.",
      "ترتيب عمود نصي يحمل أرقامًا فتأتي '10' قبل '9' أبجديًا."
    ],
    "en": [
      "LIMIT before ORDER BY; the strict rules refuse the inversion.",
      "Forgetting DESC, so the \"best\" list arrives worst-first.",
      "Expecting a stable order without ORDER BY; the database guarantees no default order.",
      "Miscalculating OFFSET, paginating with duplicated or missing records.",
      "Sorting a text column holding numbers, so '10' comes before '9' alphabetically."
    ]
  },
  "exercise": {
    "ar": "على جدول products (name, price, stock, category): اعرض المنتجات بالسعر من الأعلى للأدنى، ثم أغلى 5 منتجات، ثم مرتبة بالفئة ثم بالسعر داخل كل فئة، وأخيرًا اكتب جملة الصفحة الثانية من المنتجات الرخيصة (أقل من 100) بمعدل 10 لكل صفحة.",
    "en": "On a products table (name, price, stock, category): show products by price high to low, then the 5 most expensive, then sorted by category and by price within each, and finally write the second-page statement for cheap products (under 100) at 10 per page."
  },
  "summary": {
    "ar": "ORDER BY يرتب تصاعديًا افتراضيًا أو تنازليًا بـ DESC وبأعمدة متعددة، وLIMIT يقتطع العدد ومعه OFFSET للتخطي وترقيم الصفحات. النظام: صفِّ ثم رتّب ثم اقتطع.",
    "en": "ORDER BY sorts ascending by default or descending with DESC, over multiple columns, and LIMIT caps the count with OFFSET for skipping and pagination. The system: filter, then sort, then cut."
  }
},
{
  "explanation": {
    "ar": "INSERT INTO تضيف صفوفًا جديدة للجدول، ولها صيغتان. الصيغة الصريحة (والأفضل دائمًا) تسمي الأعمدة: INSERT INTO students (name, age, city) VALUES ('ملك', 19, 'القاهرة'). الصيغة المختصرة بلا أسماء تمرر القيم بترتيب أعمدة الجدول كلها، وهي هشة: أي تغيير في بنية الجدول يكسرها بصمت أو بخطأ. ويمكن إدراج عدة صفوف دفعة واحدة بفصل مجموعات القيم بفواصل، وهي أسرع بكثير من جمل متفرقة. الأعمدة غير المذكورة تأخذ قيمتها الافتراضية أو NULL، والأعمدة NOT NULL بلا افتراضي يجب تمريرها وإلا فشلت الجملة. والعمود التلقائي AUTO_INCREMENT (كالمعرف id) يُترك عادة ليولد رقمًا جديدًا بنفسه. النصوص بعلامتي اقتباس مفردتين، والتواريخ أيضًا بصيغة 'YYYY-MM-DD'.",
    "en": "INSERT INTO adds new rows to a table, and it has two forms. The explicit form (always the best) names the columns: INSERT INTO students (name, age, city) VALUES ('Malak', 19, 'Cairo'). The short form without names passes values in the table's full column order, and it is fragile: any change to the table structure breaks it, silently or loudly. Multiple rows can be inserted in one batch by separating value groups with commas, much faster than scattered statements. Unmentioned columns take their default value or NULL, and NOT NULL columns with no default must be passed or the statement fails. An AUTO_INCREMENT column (like the id) is usually left to generate its own new number. Text takes single quotes, and dates too, in 'YYYY-MM-DD' form."
  },
  "code": """-- إدراج صف واحد بأسماء الأعمدة
INSERT INTO students (name, age, city)
VALUES ('ملك', 19, 'القاهرة');

-- عدة صفوف دفعة واحدة
INSERT INTO students (name, age, city) VALUES
  ('عمر', 22, 'الجيزة'),
  ('سارة', 20, 'الإسكندرية'),
  ('ليلى', 21, 'القاهرة');

-- عمود بقيمته الافتراضية (status الافتراضي 'نشط')
INSERT INTO students (name, age) VALUES ('كريم', 23);

-- منتج بتاريخ اليوم
INSERT INTO products (name, price, created_at)
VALUES ('سماعة لاسلكية', 450, '2026-12-02');

-- خطأ شائع: قيمة نصية بلا اقتباس
-- INSERT INTO students (name) VALUES (ملك);  -- فاشلة""",
  "codeExplanation": {
    "ar": [
      "تسمية الأعمدة بعد اسم الجدول تجعل الجملة واضحة ومحصنة ضد تغير الترتيب.",
      "القيم في VALUES بنفس ترتيب الأعمدة المذكورة تمامًا: أول لأول وثانٍ لثانٍ.",
      "الإدراج الجماعي بفواصل بين مجموعات القيم أسرع من ثلاث جمل منفصلة.",
      "عمود مهمل يأخذ DEFAULT إن وجدت أو NULL، وخطأ إن كان NOT NULL بلا افتراضي.",
      "لا تمرر id التلقائي؛ قاعدة البيانات تولده.",
      "التواريخ نصوص بصيغة ISO: سنة-شهر-يوم بأصفار بادئة."
    ],
    "en": [
      "Naming the columns after the table name makes the statement clear and immune to order changes.",
      "VALUES follow the mentioned columns' order exactly: first to first, second to second.",
      "Batch insertion with commas between value groups beats three separate statements in speed.",
      "A skipped column takes its DEFAULT if any, or NULL, and errors if NOT NULL with no default.",
      "Never pass the auto id; the database generates it.",
      "Dates are text in ISO form: year-month-day with leading zeros."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الصيغة المختصرة بلا أسماء أعمدة فتنكسر عند أول تعديل للجدول.",
      "نسيان الاقتباس حول نص فيفسره المحرك كعمود أو يخطئ.",
      "ترتيب قيم لا يطابق ترتيب الأعمدة المعلنة فتدخل البيانات في خانات خاطئة.",
      "تمرير قيمة لعمود AUTO_INCREMENT فتتعارض مع التوليد التلقائي.",
      "نسيان عمود NOT NULL بلا افتراضي فترفض قاعدة البيانات الصف كله."
    ],
    "en": [
      "The short form without column names, breaking at the first table change.",
      "Forgetting quotes around text, so the engine reads it as a column or errors.",
      "A value order not matching the declared column order, landing data in the wrong slots.",
      "Passing a value to an AUTO_INCREMENT column, clashing with auto-generation.",
      "Skipping a NOT NULL column with no default, so the database refuses the whole row."
    ]
  },
  "exercise": {
    "ar": "على جدول products (id تلقائي، name، price، stock، category): أدرج منتجًا واحدًا بالصيغة الصريحة، ثم أدرج أربعة منتجات دفعة واحدة، ثم منتجًا بلا stock (بافتراض أن افتراضيها صفر). تحقق بـ SELECT بعد كل خطوة وتأكد من قيم id المتولدة تلقائيًا.",
    "en": "On a products table (auto id, name, price, stock, category): insert one product with the explicit form, then insert four products in one batch, then a product with no stock (assuming its default is zero). Verify with SELECT after each step and confirm the auto-generated id values."
  },
  "summary": {
    "ar": "INSERT INTO تضيف الصفوف: سمِّ الأعمدة دائمًا ومرر القيم بترتيبها، وأدرج دفعات بفواصل. الأعمدة المهملة تأخذ افتراضيها أو NULL، والمعرف التلقائي يُترك لقاعدة البيانات.",
    "en": "INSERT INTO adds rows: always name the columns and pass values in their order, and batch inserts with commas. Skipped columns take their default or NULL, and the auto id is left to the database."
  }
}
]
