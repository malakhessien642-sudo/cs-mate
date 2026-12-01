# -*- coding: utf-8 -*-
# Expanded content for SQL lessons 5-8
UPDATES = [
{
  "explanation": {
    "ar": "UPDATE تعدّل بيانات موجودة وDELETE تحذفها، وكلتاهما جملة خطيرة لأنها تعمل على كل الصفوف المطابقة دفعة واحدة. UPDATE students SET city = 'المنصورة' WHERE id = 3 تغير مدينة الطالب 3 فقط. وبلا WHERE تتغير كل صفوف الجدول بلا رجعة سهلة، ونفس الشيء في DELETE FROM students WHERE id = 3: صف واحد يحذف، وبلا WHERE يُفرغ الجدول كله. القاعدة الذهبية قبل أي تعديل أو حذف: نفّذ نفس الشرط بـ SELECT أولًا وتأكد أن الصفوف الظاهرة هي فعلًا ما تريد المساس به، ثم حوّلها لـ UPDATE أو DELETE. ويمكن تحديث عدة أعمدة بفواصل: SET age = 20, city = 'طنطا'. ويمكن التعديل حسابيًا من القيمة الحالية: SET salary = salary * 1.1 لزيادة 10%. وللأمان في المشاريع الحقيقية: النسخ الاحتياطي والمعاملات (transactions) هما صديقك.",
    "en": "UPDATE modifies existing data and DELETE removes it, and both are dangerous statements because they act on every matching row at once. UPDATE students SET city = 'Mansoura' WHERE id = 3 changes only student 3's city. Without WHERE, every row in the table changes with no easy undo, and likewise DELETE FROM students WHERE id = 3: one row deleted, but without WHERE the whole table empties. The golden rule before any modification or deletion: run the same condition as a SELECT first and confirm the visible rows are exactly what you mean to touch, then convert it to UPDATE or DELETE. Multiple columns update with commas: SET age = 20, city = 'Tanta'. Updates can compute from the current value: SET salary = salary * 1.1 for a 10% raise. For safety in real projects: backups and transactions are your friends."
  },
  "code": """-- أولًا: تحقق مما سيمسّه التعديل
SELECT * FROM students WHERE city = 'القاهرة';

-- ثم نفّذ بأمان
UPDATE students
SET city = 'القاهرة الجديدة'
WHERE city = 'القاهرة';

-- تحديث عدة أعمدة
UPDATE students
SET age = 20, city = 'طنطا'
WHERE id = 1;

-- تعديل حسابي من القيمة الحالية
UPDATE products
SET price = price * 1.10
WHERE category = 'إلكترونيات';

-- حذف صف واحد
DELETE FROM students WHERE id = 5;

-- حذف بشرط
DELETE FROM products WHERE stock = 0;

-- كارثة بلا WHERE (لا تفعلها):
-- DELETE FROM students;   -- يفرغ الجدول كله!""",
  "codeExplanation": {
    "ar": [
      "SELECT بنفس WHERE قبل التعديل: ترى الضحايا قبل الفعل.",
      "SET تحدد العمود والقيمة الجديدة، وتتعدد بفواصل.",
      "price = price * 1.10 تقرأ القيمة الحالية وتحسب منها لكل صف على حدة.",
      "WHERE في UPDATE وDELETE يستقبل كل شروط الفلترة التي تعلمناها.",
      "DELETE يحذف الصف كله؛ لحذف قيمة عمود فقط استخدم UPDATE مع NULL.",
      "بلا WHERE تعمل الجملة على الجدول كله: أخطر سطرين في SQL."
    ],
    "en": [
      "SELECT with the same WHERE before modifying: you see the victims before the act.",
      "SET names the column and new value, multiplied with commas.",
      "price = price * 1.10 reads the current value and computes from it, per row.",
      "WHERE in UPDATE and DELETE accepts every filtering condition we learned.",
      "DELETE removes the whole row; to clear one column's value use UPDATE with NULL.",
      "Without WHERE the statement hits the entire table: the two most dangerous lines in SQL."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان WHERE فتعديل أو حذف الجدول كله في ثانية.",
      "شرط واسع بالخطأ (age > 0 بدل age > 60) فيصيب صفوفًا بريئة.",
      "تعديل مباشر بلا SELECT استطلاعي أولًا.",
      "الخلط بين DELETE (يحذف صفوفًا) وDROP TABLE (يهدم الجدول نفسه).",
      "توقع زر تراجع بعد التنفيذ؛ بلا معاملة أو نسخة احتياطية لا يوجد undo."
    ],
    "en": [
      "Forgetting WHERE, modifying or deleting the whole table in a second.",
      "An accidentally wide condition (age > 0 instead of age > 60) hitting innocent rows.",
      "Modifying directly with no exploratory SELECT first.",
      "Mixing up DELETE (removes rows) with DROP TABLE (demolishes the table itself).",
      "Expecting an undo button after execution; without a transaction or backup, there is no undo."
    ]
  },
  "exercise": {
    "ar": "على جدول products: ارفع أسعار فئة واحدة 10% بعد SELECT استطلاعي، وصحّح خطأ إملائيًا في اسم منتج واحد بمعرفه، وصفّر مخزون المنتجات المتوقفة، واحذف منتجًا واحدًا بمعرفه. قبل كل جملة نفّذ SELECT بنفس الشرط وقارن عدد الصفوف المتوقع بالفعلي.",
    "en": "On the products table: raise one category's prices by 10% after an exploratory SELECT, fix a typo in one product's name by its id, zero the stock of discontinued products, and delete one product by its id. Before each statement run a SELECT with the same condition and compare expected with actual row counts."
  },
  "summary": {
    "ar": "UPDATE مع SET يعدل وDELETE يحذف، وكلاهما يعمل على كل ما يطابق WHERE. القاعدة الذهبية: SELECT بنفس الشرط أولًا، فبلا WHERE تمس الجملة الجدول كله بلا رجعة.",
    "en": "UPDATE with SET modifies and DELETE removes, both acting on everything matching WHERE. The golden rule: SELECT with the same condition first, for without WHERE the statement touches the whole table irreversibly."
  }
},
{
  "explanation": {
    "ar": "CREATE TABLE تبني جدولًا جديدًا: تسمي الأعمدة وتحدد نوع بيانات كل منها وقيوده. الأنواع الأساسية: INT للأرقام الصحيحة، وVARCHAR(n) للنصوص بطول أقصى، وTEXT للنصوص الطويلة، وDECIMAL(10,2) للأموال والكسور الدقيقة، وDATE وDATETIME للتواريخ، وBOOLEAN للصواب والخطأ. القيود تحمي البيانات: PRIMARY KEY معرف فريد لكل صف (غالبًا id مع AUTO_INCREMENT)، وNOT NULL يمنع الفراغ، وUNIQUE يمنع التكرار (كالبريد الإلكتروني)، وDEFAULT قيمة جاهزة عند الإهمال، وFOREIGN KEY يربط جدولًا بجدول: order_items.product_id يشير لـ products.id فلا يقبل منتجًا غير موجود، وهو ما يحفظ اتساق البيانات (Referential Integrity). التصميم الجيد يبدأ على الورق: ما الجداول؟ ما أعمدتها؟ كيف تترابط؟",
    "en": "CREATE TABLE builds a new table: you name the columns and set each one's data type and constraints. The basic types: INT for integers, VARCHAR(n) for text with a maximum length, TEXT for long text, DECIMAL(10,2) for money and precise fractions, DATE and DATETIME for dates, and BOOLEAN for true/false. Constraints protect the data: PRIMARY KEY is a unique identifier per row (usually an id with AUTO_INCREMENT), NOT NULL forbids blanks, UNIQUE forbids duplicates (like an email), DEFAULT supplies a ready value when skipped, and FOREIGN KEY links a table to a table: order_items.product_id pointing at products.id refuses a nonexistent product, preserving data consistency (referential integrity). Good design starts on paper: what tables? what columns? how do they relate?"
  },
  "code": """-- جدول بسيط
CREATE TABLE students (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150) UNIQUE,
  age INT,
  city VARCHAR(50) DEFAULT 'القاهرة',
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- جداول مترابطة
CREATE TABLE products (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  price DECIMAL(10, 2) NOT NULL,
  stock INT DEFAULT 0
);

CREATE TABLE orders (
  id INT PRIMARY KEY AUTO_INCREMENT,
  student_id INT NOT NULL,
  product_id INT NOT NULL,
  quantity INT NOT NULL,
  order_date DATE,
  FOREIGN KEY (student_id) REFERENCES students(id),
  FOREIGN KEY (product_id) REFERENCES products(id)
);

-- حذف جدول (يهدمه بالكامل)
DROP TABLE IF EXISTS temp_table;""",
  "codeExplanation": {
    "ar": [
      "كل عمود: اسمه ثم نوعه ثم قيوده بالترتيب، وتفصل الفواصل بين الأعمدة.",
      "AUTO_INCREMENT يجعل id يتولد متسلسلًا 1، 2، 3 مع كل إدراج.",
      "UNIQUE على البريد تمنع تسجيل نفس البريد مرتين على مستوى قاعدة البيانات.",
      "DEFAULT 'القاهرة' تملأ الحقل تلقائيًا عندما لا تمرر قيمة له.",
      "DECIMAL(10,2) عشر خانات منها اثنتان عشريتان: دقة مثالية للأموال بعكس FLOAT.",
      "FOREIGN KEY تمنع طلبًا لطالب أو منتج غير موجود: البيانات تبقى متسقة.",
      "IF EXISTS تمنع الخطأ عند حذف جدول غير موجود أصلًا."
    ],
    "en": [
      "Each column: its name, then type, then constraints in order, commas separating columns.",
      "AUTO_INCREMENT makes id generate sequentially: 1, 2, 3 with each insert.",
      "UNIQUE on email blocks registering the same email twice at the database level.",
      "DEFAULT fills the field automatically when no value is passed for it.",
      "DECIMAL(10,2) means ten digits, two after the point: perfect money precision, unlike FLOAT.",
      "FOREIGN KEY blocks an order for a nonexistent student or product: data stays consistent.",
      "IF EXISTS prevents errors when dropping a table that was never there."
    ]
  },
  "commonMistakes": {
    "ar": [
      "FLOAT للأموال فتتراكم أخطاء التقريب؛ DECIMAL هو الصحيح.",
      "جدول بلا مفتاح أساسي فيستحيل تمييز صف بعينه بثقة.",
      "VARCHAR بلا حد مدروس: ضخم بلا داعٍ أو ضيق يقطع البيانات.",
      "نسيان FOREIGN KEY فتتراكم سجلات يتيمة تشير لصفوف محذوفة.",
      "DROP TABLE بلا نسخة احتياطية؛ الحذف نهائي وبالبيانات كلها."
    ],
    "en": [
      "FLOAT for money, accumulating rounding errors; DECIMAL is the right choice.",
      "A table with no primary key, making single-row identification unreliable.",
      "VARCHAR with a careless limit: needlessly huge or tight enough to cut data.",
      "Skipping FOREIGN KEY, accumulating orphan records pointing at deleted rows.",
      "DROP TABLE with no backup; deletion is final, data and all."
    ]
  },
  "exercise": {
    "ar": "صمم قاعدة مكتبة: جدول authors (معرف واسم ودولة)، وجدول books (معرف وعنوان وسنة نشر وسعر ومعرف مؤلف مفتاحًا أجنبيًا)، وجدول members ببريد فريد وتاريخ اشتراك افتراضي هو اليوم. أنشئها وأدرج صفين في كل منها وتأكد أن المفتاح الأجنبي يرفض كتابًا لمؤلف غير موجود.",
    "en": "Design a library database: an authors table (id, name, country), a books table (id, title, publish year, price, author id as a foreign key), and a members table with a unique email and a subscription date defaulting to today. Create them, insert two rows into each, and confirm the foreign key refuses a book with a nonexistent author."
  },
  "summary": {
    "ar": "CREATE TABLE تعرف الأعمدة بأنواعها (INT وVARCHAR وDECIMAL وغيرها) وقيودها: PRIMARY KEY للهوية، NOT NULL وUNIQUE للسلامة، DEFAULT للقيم الجاهزة، وFOREIGN KEY لربط الجداول بحفظ الاتساق.",
    "en": "CREATE TABLE defines columns with their types (INT, VARCHAR, DECIMAL, and others) and constraints: PRIMARY KEY for identity, NOT NULL and UNIQUE for integrity, DEFAULT for ready values, and FOREIGN KEY for linking tables while preserving consistency."
  }
},
{
  "explanation": {
    "ar": "الدوال التجميعية تلخص عمودًا كاملًا في رقم واحد: COUNT تعد الصفوف، وSUM تجمع، وAVG تحسب المتوسط، وMAX وMIN تجدان الأقصى والأدنى. SELECT COUNT(*) FROM students يعد كل الطلاب، وCOUNT(city) تعد الصفوف غير الفارغة في ذلك العمود فقط. لكن القوة الحقيقية مع GROUP BY: تقسم الصفوف لمجموعات حسب عمود ثم تطبق التجميع على كل مجموعة. SELECT city, COUNT(*) FROM students GROUP BY city يعطي عدد الطلاب في كل مدينة. وبعد التجميع تأتي HAVING لتصفية المجموعات نفسها: HAVING COUNT(*) > 5 للمدن التي بها أكثر من خمسة طلاب. الفرق الجوهري: WHERE تصفي الصفوف قبل التجميع، وHAVING تصفي المجموعات بعده، ولا يمكن استخدام الدوال التجميعية في WHERE أبدًا.",
    "en": "Aggregate functions summarize a whole column into one number: COUNT counts rows, SUM adds, AVG averages, and MAX and MIN find the extremes. SELECT COUNT(*) FROM students counts all students, while COUNT(city) counts only rows where that column is not empty. The real power comes with GROUP BY: it splits rows into groups by a column, then applies aggregation per group. SELECT city, COUNT(*) FROM students GROUP BY city gives the student count per city. After grouping comes HAVING to filter the groups themselves: HAVING COUNT(*) > 5 for cities with more than five students. The key difference: WHERE filters rows before grouping, HAVING filters groups after it, and aggregate functions can never appear in WHERE."
  },
  "code": """-- تلخيص الجدول كله
SELECT COUNT(*) AS total_students,
       AVG(grade) AS average_grade,
       MAX(grade) AS highest,
       MIN(grade) AS lowest,
       SUM(scholarship) AS total_scholarships
FROM students;

-- عدد الطلاب ومتوسط الدرجات لكل مدينة
SELECT city,
       COUNT(*) AS student_count,
       AVG(grade) AS avg_grade
FROM students
GROUP BY city;

-- المدن التي بها أكثر من 5 طلاب
SELECT city, COUNT(*) AS student_count
FROM students
GROUP BY city
HAVING COUNT(*) > 5;

-- WHERE قبل التجميع وHAVING بعده معًا
SELECT category, AVG(price) AS avg_price
FROM products
WHERE stock > 0            -- صفوف متوفرة فقط
GROUP BY category
HAVING AVG(price) > 100    -- فئات غالية فقط
ORDER BY avg_price DESC;""",
  "codeExplanation": {
    "ar": [
      "COUNT(*) تعد كل الصفوف حتى ذات القيم الفارغة، وCOUNT(column) تتجاهل NULL.",
      "AS تعطي أعمدة النتيجة أسماء واضحة بدل أسماء الدوال.",
      "كل عمود في SELECT بجانب التجميع يجب أن يكون في GROUP BY أو داخل دالة تجميعية.",
      "GROUP BY city تصنع مجموعة لكل قيمة مدينة وتطبق الدوال على كل منها.",
      "HAVING تعمل بعد التجميع لذا تقبل COUNT وAVG وغيرها.",
      "الترتيب الكامل: WHERE تصفي صفوفًا ثم GROUP BY تجمع ثم HAVING تصفي مجموعات ثم ORDER BY يرتب."
    ],
    "en": [
      "COUNT(*) counts all rows including those with blanks, while COUNT(column) skips NULLs.",
      "AS gives result columns clear names instead of function names.",
      "Every column in SELECT beside aggregates must be in GROUP BY or inside an aggregate function.",
      "GROUP BY city makes one group per city value and applies the functions to each.",
      "HAVING runs after grouping, so it accepts COUNT, AVG, and the rest.",
      "The full order: WHERE filters rows, then GROUP BY groups, then HAVING filters groups, then ORDER BY sorts."
    ]
  },
  "commonMistakes": {
    "ar": [
      "دالة تجميعية في WHERE فيرفضها المعيار؛ مكانها HAVING.",
      "عمود عادي في SELECT غائب عن GROUP BY فيرفضه المحرك أو يعطي قيمة عشوائية.",
      "الخلط بين COUNT(*) وCOUNT(column) فيتساقط من العدّ صفوف الفراغات.",
      "AVG على عمود يحوي NULL متوقعًا حسابها أصفارًا؛ هي تتجاهلها فيرتفع المتوسط.",
      "GROUP BY بلا دالة تجميعية فتصبح DISTINCT مكلفة بلا فائدة."
    ],
    "en": [
      "An aggregate function in WHERE, refused by the standard; its place is HAVING.",
      "A plain column in SELECT missing from GROUP BY, refused by the engine or returning an arbitrary value.",
      "Mixing up COUNT(*) and COUNT(column), losing blank rows from the count.",
      "AVG over a NULL-bearing column while expecting them counted as zeros; they are skipped, inflating the average.",
      "GROUP BY with no aggregate function, becoming a costly pointless DISTINCT."
    ]
  },
  "exercise": {
    "ar": "على جدول orders (customer_id, total, status, created_at): احسب عدد الطلبات وإجمالي المبيعات ومتوسط قيمة الطلب، ثم لكل عميل عدد طلباته ومجموع إنفاقه مرتبًا تنازليًا، ثم العملاء المنفقين فوق 1000 فقط، وأخيرًا عدد الطلبات المكتملة (status = 'done') لكل شهر.",
    "en": "On an orders table (customer_id, total, status, created_at): compute the order count, total sales, and average order value; then each customer's order count and total spending sorted descending; then only customers spending over 1000; and finally the count of completed orders (status = 'done') per month."
  },
  "summary": {
    "ar": "COUNT وSUM وAVG وMAX وMIN تلخص الأعمدة، وGROUP BY تقسم لمجموعات تُجمع كلٌّ على حدة، وHAVING تصفي المجموعات بعد التجميع بينما WHERE تصفي الصفوف قبله.",
    "en": "COUNT, SUM, AVG, MAX, and MIN summarize columns, GROUP BY splits into groups aggregated separately, and HAVING filters groups after grouping while WHERE filters rows before it."
  }
},
{
  "explanation": {
    "ar": "البيانات الحقيقية موزعة على جداول مترابطة، وJOIN تجمعها في نتيجة واحدة. INNER JOIN تعيد فقط الصفوف المتطابقة في الجدولين: الطلاب الذين لهم طلبات فعلًا. LEFT JOIN تعيد كل صفوف الجدول الأيسر حتى بلا تطابق، وتملأ أعمدة اليمين بـ NULL: كل الطلاب حتى من لم يطلبوا. الصيغة: FROM students s JOIN orders o ON s.id = o.student_id حيث ON تحدد شرط الربط بالمفاتيح، والألقاب المختصرة (s وo) بـ AS تريح من كتابة الأسماء الطويلة. عند تشابه أسماء الأعمدة بين الجدولين وجب التأهيل باسم الجدول: students.id وorders.id. ويمكن ربط أكثر من جدول بسلسلة JOINs: الطلب مع الطالب مع المنتج. قاعدة الفهم: ارسم الجدولين وحدد عمود الربط (المفتاح الأجنبي) ثم اسأل: أريد المتطابق فقط أم الكل من جهة؟",
    "en": "Real data is spread across linked tables, and JOIN combines it into one result. INNER JOIN returns only rows matching in both tables: students who actually have orders. LEFT JOIN returns every row from the left table even without a match, filling the right columns with NULL: all students, including those who never ordered. The form: FROM students s JOIN orders o ON s.id = o.student_id, where ON sets the linking condition via keys, and short aliases (s and o) with AS spare writing long names. When column names collide between tables, qualify with the table name: students.id and orders.id. More than two tables can be linked in a JOIN chain: the order with the student with the product. The rule of understanding: draw the two tables, identify the linking column (the foreign key), then ask: do I want matches only or everything from one side?"
  },
  "code": """-- الطلاب مع طلباتهم (المتطابقون فقط)
SELECT s.name, o.order_date, o.total
FROM students s
INNER JOIN orders o ON s.id = o.student_id;

-- كل الطلاب حتى بلا طلبات
SELECT s.name, o.total
FROM students s
LEFT JOIN orders o ON s.id = o.student_id;
-- الطالب بلا طلبات تظهر total له NULL

-- من لم يطلبوا أبدًا
SELECT s.name
FROM students s
LEFT JOIN orders o ON s.id = o.student_id
WHERE o.id IS NULL;

-- ثلاثة جداول: الطلب وصاحبه ومنتجه
SELECT s.name AS student,
       p.name AS product,
       o.quantity,
       p.price * o.quantity AS line_total
FROM orders o
JOIN students s ON o.student_id = s.id
JOIN products p ON o.product_id = p.id
ORDER BY line_total DESC;""",
  "codeExplanation": {
    "ar": [
      "ON s.id = o.student_id: شرط الربط بين المفتاح الأساسي والأجنبي.",
      "الألقاب s وo اختصارات تجعل الجملة أخف وأوضح.",
      "INNER JOIN تسقط الطالب بلا طلبات والطلب اليتيم بلا طالب.",
      "LEFT JOIN تحفظ كل الأيسر؛ غياب التطابق يظهر NULL في أعمدة اليمين.",
      "WHERE o.id IS NULL خدعة كلاسيكية لاصطياد من لا تطابق لهم.",
      "ربط ثلاثة جداول بسلسلتين ON، كل JOIN تضيف جدولًا بشرط ربطه.",
      "التأهيل s.name وp.name ضروري لأن كلا الجدولين له عمود name."
    ],
    "en": [
      "ON s.id = o.student_id: the linking condition between primary and foreign keys.",
      "The aliases s and o are shortcuts making the statement lighter and clearer.",
      "INNER JOIN drops the orderless student and the orphaned order alike.",
      "LEFT JOIN keeps all of the left side; missing matches appear as NULL in right columns.",
      "WHERE o.id IS NULL is a classic trick for catching those with no match.",
      "Three tables link through two ON clauses, each JOIN adding a table with its linking condition.",
      "Qualifying s.name and p.name is necessary since both tables have a name column."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان ON فينتج حاصل ضرب ديكارتي: كل صف مع كل صف وانفجار في النتائج.",
      "LEFT JOIN ثم WHERE على عمود اليمين تحولها عمليًا لـ INNER بإسقاط صفوف NULL.",
      "عمود غير مؤهل بجدوله وهو موجود في الاثنين فيظهر خطأ ambiguous.",
      "ربط بعمود خاطئ غير المفتاح فتأتي بيانات متطابقة زورًا.",
      "توقع أن JOIN تعدل الجداول؛ هي نتيجة عرض فقط ولا تغير شيئًا."
    ],
    "en": [
      "Forgetting ON, producing a Cartesian product: every row with every row and an explosion of results.",
      "LEFT JOIN then a WHERE on a right column, practically converting it to INNER by dropping NULL rows.",
      "An unqualified column existing in both tables, raising an ambiguous error.",
      "Linking on a wrong non-key column, yielding falsely matched data.",
      "Expecting JOIN to modify the tables; it is a display result only, changing nothing."
    ]
  },
  "exercise": {
    "ar": "على جداول المكتبة (authors وbooks وmembers وborrows بمفتاحين أجنبيين): اعرض كل كتاب مع اسم مؤلفه، ثم كل المؤلفين مع عدد كتبهم حتى من لم يؤلفوا (LEFT JOIN + GROUP BY)، ثم تقرير الاستعارات: اسم العضو وعنوان الكتاب وتاريخ الاستعارة بربط ثلاثة جداول، وأخيرًا الأعضاء الذين لم يستعيروا قط.",
    "en": "On the library tables (authors, books, members, and borrows with two foreign keys): show each book with its author's name, then all authors with their book counts including those who never wrote (LEFT JOIN + GROUP BY), then a borrowings report: member name, book title, and borrow date via a three-table join, and finally members who never borrowed."
  },
  "summary": {
    "ar": "JOIN تربط الجداول بشرط ON على المفاتيح: INNER للمتطابقين فقط وLEFT لكل الأيسر مع NULL للفاقدين. ألقِب الجداول وأهّل الأعمدة المتشابهة، وتقنية IS NULL تصطاد من لا تطابق لهم.",
    "en": "JOIN links tables with an ON condition over keys: INNER for matches only, LEFT for all of the left with NULL for the missing. Alias tables and qualify colliding columns, and the IS NULL trick catches the matchless."
  }
}
]
