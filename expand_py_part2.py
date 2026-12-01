# -*- coding: utf-8 -*-
# Expanded content for Python lessons 8-14
UPDATES = {
"python-08": {
  "explanation": {
    "ar": "الحلقات (loops) تجعل البرنامج يكرر كودًا دون أن نعيد كتابته. حلقة for تمر على عناصر تسلسل واحدًا واحدًا، وأشهر استخدام لها مع range() التي تولد سلسلة أرقام: range(5) تعطي من 0 إلى 4، وrange(1, 6) من 1 إلى 5، وrange(0, 10, 2) بالتخطي بخطوة 2. حلقة while تكرر ما دام الشرط صحيحًا، وتستخدم عندما لا نعرف عدد التكرارات مسبقًا مثل انتظار إدخال صحيح من المستخدم. داخل الحلقة نتحكم بالسير بأمرين: break يخرج من الحلقة فورًا، وcontinue يتخطى بقية اللفة الحالية وينتقل للفة التالية. ويمكن وضع حلقة داخل حلقة (nested loops) لمعالجة الجداول والأنماط، مع الانتباه لأن كل مستوى يحتاج إزاحة إضافية.",
    "en": "Loops make a program repeat code without rewriting it. A for loop walks through a sequence's items one by one, most often with range() which generates number series: range(5) gives 0 to 4, range(1, 6) gives 1 to 5, and range(0, 10, 2) steps by 2. A while loop repeats as long as its condition is true, used when we do not know the iteration count in advance, like waiting for valid user input. Inside a loop two commands control the flow: break exits the loop immediately, and continue skips the rest of the current pass and moves to the next one. Loops can also be nested inside each other to process tables and patterns, noting that each level needs extra indentation."
  },
  "code": """# حلقة for مع range
for i in range(5):
    print("Iteration", i)

for n in range(1, 6):
    print(n, "*", n, "=", n * n)

# المرور على نص حرفًا حرفًا
for letter in "Python":
    print(letter)

# حلقة while بشرط
count = 1
while count <= 5:
    print("Count:", count)
    count += 1

# break وcontinue
for n in range(1, 11):
    if n % 2 == 0:
        continue      # تخطي الأرقام الزوجية
    if n > 7:
        break         # إيقاف الحلقة
    print("Odd:", n)""",
  "codeExplanation": {
    "ar": [
      "for i in range(5): تنفذ الكتلة خمس مرات وتأخذ i القيم 0 ثم 1 حتى 4.",
      "range(1, 6) يبدأ من 1 ويتوقف قبل 6، فالنهاية غير مشمولة دائمًا.",
      "النص تسلسل أيضًا، لذلك تمر عليه for حرفًا حرفًا.",
      "while count <= 5: تفحص الشرط قبل كل لفة وتتوقف عندما يصبح False.",
      "داخل while نحرص على تحديث المتغير count += 1 وإلا استمرت الحلقة للأبد.",
      "continue يتخطى بقية أسطر اللفة الحالية فقط ولا يخرج من الحلقة.",
      "break ينهي الحلقة كلها فورًا وينتقل التنفيذ لما بعدها.",
      "شرط n > 7 مع break يجعل الحلقة تطبع الأرقام الفردية 1 و3 و5 و7 ثم تتوقف."
    ],
    "en": [
      "for i in range(5): runs the block five times with i taking 0 then 1 up to 4.",
      "range(1, 6) starts at 1 and stops before 6; the end is always excluded.",
      "A string is a sequence too, so for walks through it character by character.",
      "while count <= 5: checks the condition before each pass and stops when it becomes False.",
      "Inside a while we make sure to update the variable count += 1, otherwise the loop runs forever.",
      "continue skips only the rest of the current pass and does not exit the loop.",
      "break ends the whole loop immediately and execution moves to what comes after it.",
      "The condition n > 7 with break makes the loop print the odd numbers 1, 3, 5, 7 then stop."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان تحديث متغير الشرط داخل while فينتج infinite loop لا يتوقف.",
      "توقع أن range(5) تشمل الرقم 5؛ النهاية غير مشمولة.",
      "وضع break عندما المقصود continue، فيتوقف كل شيء بدل تخطي لفة واحدة.",
      "نسيان النقطتين بعد سطر for أو while.",
      "تعديل عناصر قائمة أثناء المرور عليها بنفس الحلقة مما يسبب نتائج غير متوقعة.",
      "إزاحة خاطئة تجعل سطرًا داخل الحلقة وهو المفروض خارجها أو العكس."
    ],
    "en": [
      "Forgetting to update the condition variable inside while, producing an infinite loop.",
      "Expecting range(5) to include 5; the end is excluded.",
      "Using break when continue was meant, stopping everything instead of skipping one pass.",
      "Forgetting the colon after a for or while line.",
      "Modifying a list's items while looping over it with the same loop, causing unexpected results.",
      "Wrong indentation that puts a line inside the loop when it belongs outside, or the reverse."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامجًا يطبع جدول ضرب الرقم 7 من 1 إلى 12 بصيغة \"7 x 3 = 21\". ثم أضف حلقة while تسأل المستخدم عن كلمة سر حتى يكتب \"python\" فيطبع \"Correct!\" ويتوقف.",
    "en": "Write a program that prints the multiplication table of 7 from 1 to 12 in the form \"7 x 3 = 21\". Then add a while loop that keeps asking the user for a password until they type \"python\", then prints \"Correct!\" and stops."
  },
  "summary": {
    "ar": "for تكرر بعدد معروف من المرات غالبًا مع range()، وwhile تكرر ما دام الشرط صحيحًا. نتحكم في السير بـ break للخروج وcontinue للتخطي، والإزاحة الصحيحة أساس عمل الحلقات.",
    "en": "for repeats a usually known number of times, often with range(), while while repeats as long as its condition is true. We control the flow with break to exit and continue to skip, and correct indentation is essential to how loops work."
  }
},
"python-09": {
  "explanation": {
    "ar": "القائمة (list) هي أهم بنية بيانات في Python: مجموعة مرتبة من العناصر تُكتب بين قوسين مربعين [ ] ويمكن أن تجمع أي أنواع، مثل [\"Ali\", 20, True]. ترتيب العناصر محفوظ، وكل عنصر له index يبدأ من صفر تمامًا كحروف النصوص، مع دعم الترقيم السالب والتقطيع [start:end]. الفرق الجوهري عن النصوص أن القوائم قابلة للتعديل (mutable): نضيف بـ append() للنهاية وinsert() في موقع محدد، ونحذف بـ remove() أول ظهور لقيمة أو pop() حسب الموقع، ونعدل عنصرًا مباشرة بالإسناد fruits[0] = \"mango\". ونتعامل معها بدوال مدمجة: len() للعدد، وin للفحص هل قيمة موجودة، وsort() للترتيب، وsum() وmax() وmin() للقوائم الرقمية. والمرور على القائمة بحلقة for هو النمط الأكثر استخدامًا في البرمجة اليومية.",
    "en": "The list is Python's most important data structure: an ordered collection of items written between square brackets [ ] that can mix any types, like [\"Ali\", 20, True]. Item order is preserved, and each item has an index starting from zero exactly like string characters, including negative indexing and slicing [start:end]. The key difference from strings is that lists are mutable: we add with append() at the end and insert() at a position, remove with remove() for the first occurrence of a value or pop() by position, and change an item directly with fruits[0] = \"mango\". Built-in helpers include len() for the count, in to check whether a value exists, sort() for ordering, and sum(), max(), min() for numeric lists. Looping over a list with for is the most common pattern in everyday programming."
  },
  "code": """# إنشاء قائمة والوصول لعناصرها
fruits = ["apple", "banana", "cherry", "mango"]
print(fruits[0])       # apple أول عنصر
print(fruits[-1])      # mango آخر عنصر
print(fruits[1:3])     # ['banana', 'cherry']
print(len(fruits))     # 4

# الإضافة
fruits.append("orange")      # في النهاية
fruits.insert(1, "kiwi")     # في موقع محدد
print(fruits)

# الحذف
fruits.remove("banana")      # أول ظهور للقيمة
last = fruits.pop()          # حذف الآخر وإرجاعه
print("Removed:", last)

# التعديل المباشر
fruits[0] = "green apple"

# الفحص والترتيب
print("mango" in fruits)     # True
fruits.sort()
print(fruits)

# المرور على القائمة
for fruit in fruits:
    print("I like", fruit)

# قائمة أرقام مع دوال مدمجة
grades = [85, 92, 78, 90]
print("Total:", sum(grades))
print("Best:", max(grades))
print("Average:", sum(grades) / len(grades))""",
  "codeExplanation": {
    "ar": [
      "القوسان المربعان [ ] هما علامة القائمة، والعناصر تفصل بينها فواصل.",
      "fruits[0] أول عنصر وfruits[-1] آخر عنصر، والتقطيع fruits[1:3] يرجع قائمة فرعية جديدة.",
      "append() تضيف عنصرًا واحدًا في نهاية القائمة، وهي أكثر دالة استخدامًا.",
      "insert(1, \"kiwi\") تدخل العنصر في الموقع 1 وتزيح الباقي لليمين.",
      "remove(\"banana\") تحذف أول عنصر يطابق القيمة، وتسبب خطأ إذا لم تكن موجودة.",
      "pop() بدون وسيطة تحذف آخر عنصر وترجعه، ومع رقم pop(0) تحذف من الموقع المحدد.",
      "sort() ترتب القائمة نفسها تصاعديًا وتعدل الأصل، بينما sorted() ترجع نسخة مرتبة دون تغيير الأصل.",
      "\"mango\" in fruits فحص سريع يرجع True أو False دون حلقة.",
      "for fruit in fruits: تمر على كل عنصر بالترتيب وتخزنه في المتغير fruit داخل اللفة.",
      "sum() وmax() وlen() تجعل حساب المجموع والمتوسط سطرًا واحدًا."
    ],
    "en": [
      "Square brackets [ ] mark a list, and items are separated by commas.",
      "fruits[0] is the first item and fruits[-1] the last, and the slice fruits[1:3] returns a new sub-list.",
      "append() adds one item at the end of the list; it is the most used method.",
      "insert(1, \"kiwi\") places the item at index 1 and shifts the rest right.",
      "remove(\"banana\") deletes the first item matching the value and raises an error if it is absent.",
      "pop() with no argument removes and returns the last item; pop(0) removes by position.",
      "sort() orders the list itself in place, while sorted() returns an ordered copy without changing the original.",
      "\"mango\" in fruits is a quick True/False existence check with no loop needed.",
      "for fruit in fruits: visits every item in order, storing it in the variable fruit for that pass.",
      "sum(), max(), and len() turn totals and averages into one-liners."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الوصول لموقع خارج حدود القائمة مثل fruits[10] فيحدث خطأ IndexError.",
      "استخدام append لإضافة أكثر من عنصر دفعة واحدة؛ استخدم extend أو الدمج بـ +.",
      "حذف عناصر من القائمة أثناء المرور عليها بنفس الحلقة فتُتخطى عناصر.",
      "الخلط بين remove (بالقيمة) وpop (بالموقع) وdel fruits[0].",
      "توقع أن sort() ترجع قائمة؛ هي ترجع None وتعدل القائمة نفسها.",
      "نسخ القائمة بـ list2 = list1 فيتغير الاثنان معًا؛ استخدم list1.copy() للنسخ الحقيقي."
    ],
    "en": [
      "Accessing an index beyond the list like fruits[10], which raises an IndexError.",
      "Using append to add several items at once; use extend or concatenate with +.",
      "Removing items from a list while looping over it in the same loop, which skips elements.",
      "Mixing up remove (by value), pop (by position), and del fruits[0].",
      "Expecting sort() to return a list; it returns None and modifies the list itself.",
      "Copying a list with list2 = list1 so both change together; use list1.copy() for a real copy."
    ]
  },
  "exercise": {
    "ar": "أنشئ قائمة بدرجات خمسة طلاب، ثم اطبع: عدد الدرجات، وأعلى درجة وأقل درجة، والمتوسط. أضف درجة جديدة بـ append، ثم احذف أقل درجة بـ remove وmin معًا، واطبع القائمة النهائية مرتبة تنازليًا بتمرير reverse=True لدالة sort.",
    "en": "Create a list of five students' grades, then print: the count, the highest and lowest grades, and the average. Add a new grade with append, then remove the lowest grade using remove and min together, and print the final list sorted descending by passing reverse=True to sort."
  },
  "summary": {
    "ar": "القائمة مجموعة مرتبة قابلة للتعديل بين قوسين مربعين، نصل لعناصرها بالفهرس ونضيف بـ append ونحذف بـ remove أو pop. دوال مثل len وin وsort وsum تجعل معظم العمليات سطرًا واحدًا، والمرور بـ for هو النمط الأساسي.",
    "en": "A list is an ordered, mutable collection in square brackets; we reach items by index, add with append, and delete with remove or pop. Functions like len, in, sort, and sum turn most operations into one-liners, and looping with for is the core pattern."
  }
},
"python-10": {
  "explanation": {
    "ar": "بجانب القوائم توجد بنيتان مهمتان. الأولى الـ tuple: مجموعة مرتبة تُكتب بين قوسين عاديين ( ) وتشبه القائمة في كل شيء تقريبًا لكنها غير قابلة للتعديل (immutable)؛ بعد إنشائها لا يمكن تغيير أو إضافة أو حذف عناصرها. نستخدمها للبيانات الثابتة التي لا يجب أن تتغير مثل إحداثيات نقطة أو أبعاد شاشة، وهي أسرع وأكثر أمانًا من القائمة في هذه الحالات. الثانية الـ set: مجموعة غير مرتبة تُكتب بين أقواس معقوفة { } ولا تقبل عناصر مكررة أبدًا، فإضافة قيمة موجودة لا تغير شيئًا. تتألق المجموعات في عمليات المقارنة الرياضية: الاتحاد union والتقاطع intersection والفرق difference، وهي أسرع بكثير من القوائم في فحص الوجود بـ in. يمكن التحويل بين الأنواع الثلاثة بدوال list() وtuple() وset().",
    "en": "Besides lists there are two important structures. First the tuple: an ordered collection written in parentheses ( ) that resembles a list in almost everything except it is immutable; after creation you cannot change, add, or remove its items. We use tuples for fixed data that must not change, like a point's coordinates or screen dimensions, where they are faster and safer than lists. Second the set: an unordered collection in curly braces { } that never accepts duplicates, so adding an existing value changes nothing. Sets shine in mathematical comparison operations: union, intersection, and difference, and they are far faster than lists for existence checks with in. You can convert between the three types with list(), tuple(), and set()."
  },
  "code": """# tuple: مرتبة وثابتة
point = (10, 20)
print(point[0])          # 10
# point[0] = 99          # خطأ! غير قابلة للتعديل

# تفريغ القيم unpacking
x, y = point
print("x:", x, "y:", y)

# set: بلا تكرار وبلا ترتيب
numbers = {1, 2, 2, 3, 3, 3}
print(numbers)           # {1, 2, 3}
numbers.add(4)
numbers.add(4)           # لا تغيير

# إزالة التكرار من قائمة
grades = [90, 85, 90, 70, 85]
unique = list(set(grades))
print(unique)            # كل قيمة مرة واحدة

# عمليات المجموعات
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b)             # الاتحاد {1,2,3,4,5,6}
print(a & b)             # التقاطع {3,4}
print(a - b)             # الفرق {1,2}""",
  "codeExplanation": {
    "ar": [
      "point = (10, 20) تنشئ tuple من عنصرين، والوصول بالفهرس يعمل كالقوائم تمامًا.",
      "محاولة تعديل عنصر داخل tuple تسبب TypeError لأنها مصممة للبيانات الثابتة.",
      "x, y = point تفريغ (unpacking): توزيع عناصر المجموعة على متغيرات في سطر واحد.",
      "المجموعة {1, 2, 2, 3, 3, 3} تخزن فعليًا {1, 2, 3} لأن التكرار ممنوع.",
      "add() تضيف عنصرًا للمجموعة، وإضافة قيمة موجودة لا تفعل شيئًا ولا تسبب خطأ.",
      "list(set(grades)) حيلة شهيرة لحذف التكرارات من قائمة، مع فقدان الترتيب الأصلي.",
      "الرمز | يحسب الاتحاد: كل العناصر من المجموعتين دون تكرار.",
      "الرمز & يحسب التقاطع: العناصر المشتركة فقط، والرمز - يحسب الفرق.",
      "فحص \"a\" in my_set أسرع بكثير من نفس الفحص في قائمة كبيرة."
    ],
    "en": [
      "point = (10, 20) creates a two-item tuple, and index access works exactly like lists.",
      "Trying to modify an item inside a tuple raises a TypeError because tuples are built for fixed data.",
      "x, y = point is unpacking: spreading the collection's items across variables in one line.",
      "The set {1, 2, 2, 3, 3, 3} actually stores {1, 2, 3} because duplicates are forbidden.",
      "add() inserts an item into the set; adding an existing value does nothing and raises no error.",
      "list(set(grades)) is a famous trick to strip duplicates from a list, at the cost of the original order.",
      "The | operator computes the union: every item from both sets without repetition.",
      "The & operator computes the intersection: only shared items, and - computes the difference.",
      "Checking \"a\" in my_set is far faster than the same check on a large list."
    ]
  },
  "commonMistakes": {
    "ar": [
      "محاولة تعديل tuple بعد إنشائها؛ إذا احتجت التعديل فاستخدم list.",
      "إنشاء tuple من عنصر واحد بكتابة (5)؛ هذه مجرد قوسين، والصحيح (5,).",
      "توقع ترتيب ثابت داخل set؛ المجموعات غير مرتبة ولا تدعم الفهرسة بالأرقام.",
      "كتابة {} لإنشاء مجموعة فارغة؛ هذا ينشئ dictionary فارغًا، والصحيح set().",
      "الخلط بين add للمجموعات وappend للقوائم.",
      "نسيان أن list(set(x)) تفقد الترتيب الأصلي للعناصر."
    ],
    "en": [
      "Trying to modify a tuple after creation; if you need changes, use a list.",
      "Creating a one-item tuple with (5); that is just parentheses, the correct form is (5,).",
      "Expecting a fixed order inside a set; sets are unordered and do not support numeric indexing.",
      "Writing {} for an empty set; that creates an empty dictionary, and the correct form is set().",
      "Mixing up add for sets with append for lists.",
      "Forgetting that list(set(x)) loses the original item order."
    ]
  },
  "exercise": {
    "ar": "أنشئ tuple باسمك وعمرك ومدينتك ثم فرّغها في ثلاثة متغيرات واطبعها. بعدها أنشئ مجموعتين: الأولى لغات برمجة تعرفها والثانية لغات تريد تعلمها، واطبع اللغات المشتركة بينهما واللغات الموجودة في الأولى فقط.",
    "en": "Create a tuple with your name, age, and city, then unpack it into three variables and print them. Then create two sets: programming languages you know and languages you want to learn, and print the languages shared between them and those only in the first set."
  },
  "summary": {
    "ar": "tuple مثل القائمة لكن ثابتة لا تتغير، ونستخدمها للبيانات المحمية من التعديل. set مجموعة غير مرتبة بلا تكرار تتفوق في حذف المكرر وعمليات الاتحاد والتقاطع والفرق.",
    "en": "A tuple is like a list but fixed and unchangeable, used for data protected from modification. A set is an unordered, duplicate-free collection that excels at removing duplicates and at union, intersection, and difference operations."
  }
},
"python-11": {
  "explanation": {
    "ar": "القاموس (dictionary) يخزن البيانات كأزواج من مفتاح وقيمة (key: value) بين أقواس معقوفة، مثل بطاقة تعريف: {\"name\": \"Malak\", \"age\": 19}. بدل الوصول بالموقع الرقمي كالقوائم، نصل بالمفتاح مباشرة student[\"name\"]، وهذا يجعل البيانات معبرة عن نفسها. المفاتيح يجب أن تكون فريدة ومن نوع ثابت (نص أو رقم غالبًا)، أما القيم فأي نوع حتى قوائم وقواميس أخرى، وهكذا نبني هياكل بيانات متداخلة تصف أشياء حقيقية. نضيف مفتاحًا جديدًا أو نعدل قيمة بالإسناد المباشر، ونحذف بـ del أو pop()، ونستخدم get() كبديل آمن يرجع None بدل الخطأ عند غياب المفتاح. وللمرور نستخدم keys() وvalues() وأهمها items() التي ترجع كل زوج معًا.",
    "en": "A dictionary stores data as key-value pairs between curly braces, like an ID card: {\"name\": \"Malak\", \"age\": 19}. Instead of numeric positions like lists, we look values up by key, student[\"name\"], which makes data self-describing. Keys must be unique and of a fixed type (usually strings or numbers), while values can be anything, even lists and other dictionaries, letting us build nested structures that describe real things. We add a new key or change a value with direct assignment, delete with del or pop(), and use get() as a safe alternative that returns None instead of an error when a key is missing. For looping we use keys(), values(), and most importantly items(), which yields each pair together."
  },
  "code": """# إنشاء قاموس
student = {
    "name": "Malak",
    "age": 19,
    "skills": ["Python", "HTML"],
    "is_active": True
}

# الوصول بالمفتاح
print(student["name"])
print(student.get("age"))
print(student.get("phone", "Not set"))   # قيمة افتراضية

# الإضافة والتعديل
student["city"] = "Cairo"        # مفتاح جديد
student["age"] = 20              # تعديل قيمة
print(student)

# الحذف
student.pop("is_active")

# المرور على الأزواج
for key, value in student.items():
    print(key, "->", value)

# قاموس داخل قاموس
classroom = {
    "first": {"name": "Sara", "grade": 90},
    "second": {"name": "Omar", "grade": 85}
}
print(classroom["first"]["grade"])   # 90""",
  "codeExplanation": {
    "ar": [
      "كل عنصر في القاموس مكتوب key: value وتفصل الفواصل بين الأزواج.",
      "student[\"name\"] يرجع القيمة المرتبطة بالمفتاح مباشرة دون معرفة موقعه.",
      "الوصول بمفتاح غير موجود يسبب KeyError، بينما get() ترجع None أو قيمة افتراضية تحددها أنت.",
      "student[\"city\"] = \"Cairo\" تنشئ مفتاحًا جديدًا إن لم يوجد أو تعدل قيمته إن وجد.",
      "pop(\"is_active\") تحذف الزوج وترجع قيمته، وdel student[\"age\"] بديل يحذف دون إرجاع.",
      "student.items() ترجع كل زوج (مفتاح، قيمة) لنفرغهما في متغيرين داخل حلقة for.",
      "القيمة يمكن أن تكون قائمة مثل skills أو قاموسًا كاملًا مثل عناصر classroom.",
      "classroom[\"first\"][\"grade\"] وصول متسلسل: قاموس داخل قاموس، مفتاح بعد مفتاح.",
      "المهارة \"Python\" داخل القائمة تُصل إليها بـ student[\"skills\"][0]."
    ],
    "en": [
      "Every dictionary item is written key: value, with commas separating the pairs.",
      "student[\"name\"] returns the value linked to the key directly, with no position needed.",
      "Accessing a missing key raises a KeyError, while get() returns None or a default you choose.",
      "student[\"city\"] = \"Cairo\" creates the key if absent or updates its value if present.",
      "pop(\"is_active\") removes the pair and returns its value; del student[\"age\"] deletes without returning.",
      "student.items() yields every (key, value) pair so we can unpack both into variables inside a for loop.",
      "A value can be a list like skills or a whole dictionary like the entries of classroom.",
      "classroom[\"first\"][\"grade\"] is chained access: a dictionary inside a dictionary, key after key.",
      "The skill \"Python\" inside the list is reached with student[\"skills\"][0]."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الوصول لمفتاح غير موجود مباشرة فيحدث KeyError؛ استخدم get() عند الشك.",
      "استخدام مفتاح قابل للتعديل مثل قائمة؛ المفاتيح يجب أن تكون ثابتة (نص أو رقم أو tuple).",
      "تكرار نفس المفتاح مرتين في التعريف، فتبقى القيمة الأخيرة فقط.",
      "الخلط بين أقواس القاموس { } والقائمة [ ] عند الوصول: student[\"name\"] وليس student[name].",
      "المرور على القاموس بـ for key in student ثم نسيان أن key مجرد المفتاح وليس الزوج كاملًا.",
      "توقع ترتيب مضمون في النسخ القديمة؛ من Python 3.7 الترتيب محفوظ حسب الإضافة."
    ],
    "en": [
      "Accessing a missing key directly, which raises a KeyError; use get() when unsure.",
      "Using a mutable key like a list; keys must be fixed (string, number, or tuple).",
      "Repeating the same key twice in the definition; only the last value survives.",
      "Mixing up dictionary braces { } and list brackets [ ] on access: student[\"name\"], not student[name].",
      "Looping with for key in student then forgetting that key is only the key, not the whole pair.",
      "Assuming no guaranteed order; since Python 3.7 insertion order is preserved."
    ]
  },
  "exercise": {
    "ar": "أنشئ قاموسًا يمثل كتابًا: العنوان والمؤلف وسنة النشر وعدد الصفحات. اطبع كل زوج بصيغة \"title -> Python Basics\" باستخدام items(). ثم أضف مفتاح \"rating\"، وعدّل عدد الصفحات، واحذف سنة النشر، واطبع القاموس بعد كل تعديل لتتابع التغيير.",
    "en": "Create a dictionary representing a book: title, author, publish year, and page count. Print every pair as \"title -> Python Basics\" using items(). Then add a \"rating\" key, update the page count, delete the publish year, and print the dictionary after each change to follow the changes."
  },
  "summary": {
    "ar": "القاموس يخزن أزواج مفتاح وقيمة ويصل للقيم بالاسم لا بالموقع، وهو أساس تمثيل الكيانات الحقيقية في البرامج. نستخدم get() للوصول الآمن وitems() للمرور على كل الأزواج، ويمكن تداخل القواميس والقوائم لبناء هياكل معقدة.",
    "en": "A dictionary stores key-value pairs and reaches values by name, not position, making it the foundation for representing real-world entities. We use get() for safe access and items() to loop over all pairs, and dictionaries and lists can nest to build complex structures."
  }
},
"python-12": {
  "explanation": {
    "ar": "الدالة (function) قطعة كود لها اسم نعرّفها مرة ونستدعيها كلما احتجناها، فنمنع التكرار وننظم البرنامج لوحدات صغيرة مفهومة. نعرّفها بكلمة def ثم الاسم ثم أقواس قد تحوي معاملات (parameters) وهي مدخلات الدالة، ثم نقطتين وكتلة مزاحة. ولإرجاع نتيجة نستخدم return التي تسلّم القيمة لمن استدعى الدالة وتنهي تنفيذها فورًا؛ الدالة بلا return ترجع None. المتغيرات المعرفة داخل الدالة محلية (local) لا تُرى خارجها، وهذا العزل يحمي باقي البرنامج من التداخل. القاعدة الذهبية: كلما وجدت نفسك تنسخ نفس الأسطر، حوّلها إلى دالة تستقبل ما يتغير كمعاملات.",
    "en": "A function is a named piece of code we define once and call whenever needed, preventing repetition and organizing the program into small, understandable units. We define it with the word def, then the name, then parentheses that may hold parameters (the function's inputs), then a colon and an indented block. To hand back a result we use return, which delivers the value to the caller and ends the function immediately; a function without return gives back None. Variables defined inside a function are local and invisible outside it, and this isolation protects the rest of the program from interference. The golden rule: whenever you catch yourself copying the same lines, turn them into a function that takes whatever changes as parameters."
  },
  "code": """# تعريف دالة بسيطة
def greet():
    print("Welcome to CS Mate!")

greet()    # استدعاء
greet()    # نستدعيها كما نشاء

# دالة تستقبل معاملًا
def greet_user(name):
    print(f"Hello, {name}!")

greet_user("Malak")
greet_user("Omar")

# دالة ترجع قيمة
def square(number):
    return number * number

result = square(7)
print("Result:", result)

# دالة تجمع فكرة كاملة
def is_even(n):
    return n % 2 == 0

print(is_even(10))   # True
print(is_even(7))    # False

# المتغيرات المحلية لا تُرى خارج الدالة
def test():
    local_var = 5
    print("Inside:", local_var)

test()
# print(local_var)   # خطأ! غير موجودة هنا""",
  "codeExplanation": {
    "ar": [
      "def greet(): تعرّف الدالة فقط دون تنفيذ؛ الكود داخلها لا يعمل حتى نستدعيها.",
      "الاستدعاء بكتابة الاسم مع أقواس greet()، ويمكن تكراره في أي مكان.",
      "name داخل الأقواس معامل: متغير يستقبل قيمته عند الاستدعاء.",
      "return number * number ترجع الناتج وتخرج من الدالة، وأي سطر بعدها لا يُنفذ.",
      "result = square(7) يخزن القيمة المرجعة في متغير لنستخدمها لاحقًا.",
      "is_even ترجع نتيجة المقارنة مباشرة True أو False دون if.",
      "يمكن استخدام ناتج الدالة في أي مكان يقبل قيمة: داخل print أو شرط أو عملية حسابية.",
      "local_var موجودة فقط أثناء تنفيذ test، ومحاولة استخدامها خارجها تسبب NameError."
    ],
    "en": [
      "def greet(): only defines the function; its code does not run until we call it.",
      "Calling means writing the name with parentheses, greet(), and it can be repeated anywhere.",
      "name inside the parentheses is a parameter: a variable that receives its value at call time.",
      "return number * number hands back the result and exits the function; any line after it never runs.",
      "result = square(7) stores the returned value in a variable for later use.",
      "is_even returns the comparison result directly, True or False, with no if needed.",
      "A function's result can be used anywhere a value fits: inside print, a condition, or a calculation.",
      "local_var exists only while test runs; using it outside raises a NameError."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان الأقواس عند الاستدعاء فيُعاد تعريف الدالة نفسه بدل تنفيذها.",
      "استخدام print داخل الدالة عندما المطلوب return؛ الطباعة تعرض والإرجاع يسلّم قيمة قابلة للاستخدام.",
      "محاولة استخدام متغير محلي خارج دالته.",
      "تعريف الدالة بعد استدعائها؛ التعريف يجب أن يسبق الاستدعاء في الملف.",
      "نسيان النقطتين أو الإزاحة في كتلة الدالة.",
      "إعطاء الدالة اسمًا يطابق دالة مدمجة مثل print أو len فتُخفي الأصلية."
    ],
    "en": [
      "Forgetting the parentheses when calling, which returns the function itself instead of running it.",
      "Using print inside a function when return is needed; printing displays while returning hands back a usable value.",
      "Trying to use a local variable outside its function.",
      "Defining the function after calling it; the definition must come before the call in the file.",
      "Forgetting the colon or the indentation in the function block.",
      "Naming a function like a built-in such as print or len, which hides the original."
    ]
  },
  "exercise": {
    "ar": "اكتب ثلاث دوال: الأولى add(a, b) ترجع مجموع عددين، والثانية average(numbers) ترجع متوسط قائمة أرقام، والثالثة grade_letter(score) ترجع \"A\" أو \"B\" أو \"C\" حسب الدرجة. استدعِ كل دالة ثلاث مرات بقيم مختلفة واطبع النتائج.",
    "en": "Write three functions: add(a, b) returning the sum of two numbers, average(numbers) returning the average of a list of numbers, and grade_letter(score) returning \"A\", \"B\", or \"C\" based on the score. Call each function three times with different values and print the results."
  },
  "summary": {
    "ar": "الدالة وحدة كود معاد استخدامها تُعرَّف بـ def وتُستدعى باسمها، وتستقبل مدخلات عبر المعاملات وترجع نتائج عبر return. المتغيرات المحلية داخلها معزولة عن باقي البرنامج، وهذا يجعل الكود منظمًا وآمنًا.",
    "en": "A function is a reusable unit of code defined with def and called by name; it takes inputs through parameters and returns results through return. Its local variables are isolated from the rest of the program, keeping code organized and safe."
  }
},
"python-13": {
  "explanation": {
    "ar": "المعاملات تجعل الدوال مرنة، ولها أنماط كثيرة. المعاملات الموضعية (positional) تُطابق بالترتيب: أول قيمة لأول معامل. ويمكن التسمية الصريحة (keyword arguments) بكتابة الاسم مع القيمة فلا يهم الترتيب. وللمعامل قيمة افتراضية (default) تُستخدم عندما لا يمررها المستدعي، مثل def greet(name, lang=\"ar\"). وترجع الدالة أكثر من قيمة بكتابتها مفصولة بفواصل في return، فتُغلف تلقائيًا كـ tuple يمكن تفريغه في متغيرات. ولعدد غير معروف من المدخلات نستخدم *args التي تجمع كل القيم الزائدة في tuple. القاعدة المهمة: المعاملات ذات القيم الافتراضية تأتي دائمًا بعد المعاملات العادية في التعريف.",
    "en": "Parameters make functions flexible, and they come in several patterns. Positional parameters match by order: the first value goes to the first parameter. You can also name them explicitly (keyword arguments) so order stops mattering. A parameter can carry a default value used when the caller passes nothing, like def greet(name, lang=\"ar\"). A function returns multiple values by listing them comma-separated in return; they are automatically packed into a tuple you can unpack into variables. For an unknown number of inputs we use *args, which gathers every extra value into a tuple. The key rule: parameters with defaults always come after plain parameters in the definition."
  },
  "code": """# موضعية ومُسماة
def introduce(name, age):
    print(f"{name} is {age} years old")

introduce("Malak", 19)              # موضعية
introduce(age=25, name="Sara")      # مُسماة بأي ترتيب

# قيمة افتراضية
def greet(name, lang="ar"):
    if lang == "ar":
        print(f"أهلًا يا {name}")
    else:
        print(f"Hello {name}")

greet("Malak")           # تستخدم الافتراضي
greet("Sam", lang="en")

# إرجاع أكثر من قيمة
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([3, 9, 1, 7])
print("Low:", low, "High:", high)

# عدد غير محدود من المدخلات
def total(*args):
    return sum(args)

print(total(1, 2, 3))
print(total(10, 20, 30, 40, 50))""",
  "codeExplanation": {
    "ar": [
      "introduce(\"Malak\", 19) تمرير موضعي: \"Malak\" لـ name و19 لـ age حسب الترتيب.",
      "introduce(age=25, name=\"Sara\") تمرير مُسمى يجعل الترتيب غير مهم ويزيد وضوح الاستدعاء.",
      "lang=\"ar\" قيمة افتراضية: إن لم يمررها المستدعي استخدمت الدالة \"ar\".",
      "المعاملات الافتراضية تأتي بعد العادية، فلا يصح def f(a=1, b).",
      "return min(numbers), max(numbers) ترجع قيمتين معًا كـ tuple واحد.",
      "low, high = ... تفريغ مباشر للقيمتين في متغيرين منفصلين.",
      "*args تجمع أي عدد من المدخلات الموضعية في tuple اسمه args.",
      "داخل total نتعامل مع args كأي tuple، وهنا نمرره لـ sum مباشرة."
    ],
    "en": [
      "introduce(\"Malak\", 19) is positional passing: \"Malak\" to name and 19 to age by order.",
      "introduce(age=25, name=\"Sara\") is keyword passing, which makes order irrelevant and the call clearer.",
      "lang=\"ar\" is a default value: when the caller omits it, the function uses \"ar\".",
      "Defaulted parameters come after plain ones; def f(a=1, b) is invalid.",
      "return min(numbers), max(numbers) returns two values together as one tuple.",
      "low, high = ... unpacks the two values directly into separate variables.",
      "*args gathers any number of positional inputs into a tuple named args.",
      "Inside total we treat args like any tuple, here passing it straight to sum."
    ]
  },
  "commonMistakes": {
    "ar": [
      "وضع معامل بقيمة افتراضية قبل معامل عادي في التعريف؛ الترتيب الصحيح: العادية أولًا.",
      "نسيان أن القيمة الافتراضية تُستخدم فقط عند عدم التمرير، وأي قيمة ممررة تغلبها.",
      "الخلط بين معاملات التعريف (parameters) وقيم الاستدعاء (arguments).",
      "توقع أن return ترجع قائمة عند فصل القيم بفواصل؛ هي ترجع tuple.",
      "استخدام قائمة كقيمة افتراضية def f(items=[])؛ تُشارك بين الاستدعاءات وتسبب مفاجآت، والصحيح None ثم إنشاء القائمة داخل الدالة.",
      "تمرير عدد أقل من المعاملات المطلوبة فيحدث TypeError."
    ],
    "en": [
      "Placing a defaulted parameter before a plain one in the definition; plain parameters come first.",
      "Forgetting the default is used only when nothing is passed; any passed value wins.",
      "Mixing up definition-time parameters with call-time arguments.",
      "Expecting return with comma-separated values to give a list; it gives a tuple.",
      "Using a list as a default, def f(items=[]); it is shared across calls and causes surprises. The right way is None, then create the list inside the function.",
      "Passing fewer values than required parameters, which raises a TypeError."
    ]
  },
  "exercise": {
    "ar": "اكتب دالة bill(price, tax=0.14, discount=0) تحسب السعر النهائي بعد إضافة الضريبة وخصم النسبة، وترجع قيمتين: السعر قبل الضريبة بعد الخصم والسعر النهائي. جرّبها: مرة بالسعر فقط، ومرة بخصم 10%، ومرة بتمرير كل القيم بالأسماء.",
    "en": "Write a function bill(price, tax=0.14, discount=0) that computes the final price after adding tax and subtracting the discount percentage, and returns two values: the discounted price before tax and the final price. Try it: once with the price only, once with a 10% discount, and once passing every value by name."
  },
  "summary": {
    "ar": "المعاملات أنماط: موضعية بالترتيب، ومُسماة بالاسم، وافتراضية بقيمة جاهزة، و*args لعدد مفتوح. الدالة ترجع عدة قيم مفصولة بفواصل كـ tuple يمكن تفريغه مباشرة.",
    "en": "Parameters come in patterns: positional by order, keyword by name, defaulted with ready values, and *args for an open count. A function returns several comma-separated values as a tuple that unpacks directly."
  }
},
"python-14": {
  "explanation": {
    "ar": "التعامل مع الملفات يتيح للبرنامج حفظ البيانات وقراءتها بعد إغلاقه. الأساس دالة open() التي تأخذ اسم الملف ووضع الفتح: \"r\" للقراءة (الوضع الافتراضي، ويسبب خطأ إن لم يوجد الملف)، و\"w\" للكتابة (ينشئ الملف أو يمسح محتواه بالكامل)، و\"a\" للإلحاق (يضيف في النهاية دون مسح الموجود). الطريقة الصحيحة الحديثة هي جملة with التي تفتح الملف وتغلقه تلقائيًا حتى لو حدث خطأ، فلا يبقى ملف معلق أو بيانات غير محفوظة. للقراءة نستخدم read() للمحتوى كاملًا أو readlines() لقائمة أسطر، وللكتابة write() التي تكتب نصًا ولا تضيف سطرًا جديدًا تلقائيًا فنكتب \\n بأنفسنا. معالجة ملفات النصوص هي بوابة مشاريع حقيقية مثل حفظ نتائج الطلاب وسجلات الاستخدام.",
    "en": "File handling lets a program save data and read it back after it closes. The foundation is open(), which takes a file name and a mode: \"r\" for reading (the default, raising an error if the file is missing), \"w\" for writing (creates the file or wipes its content entirely), and \"a\" for appending (adds at the end without wiping). The correct modern way is the with statement, which opens the file and closes it automatically even if an error occurs, so no file stays locked and no data goes unsaved. For reading we use read() for the whole content or readlines() for a list of lines, and for writing write(), which writes text without adding a newline, so we write \\n ourselves. Working with text files is the gateway to real projects like saving student results and usage logs."
  },
  "code": """# الكتابة في ملف (وضع w ينشئ أو يمسح)
with open("notes.txt", "w") as f:
    f.write("First line\\n")
    f.write("Second line\\n")

# الإلحاق دون مسح الموجود (وضع a)
with open("notes.txt", "a") as f:
    f.write("Third line\\n")

# قراءة المحتوى كاملًا
with open("notes.txt", "r") as f:
    content = f.read()
print(content)

# قراءة سطرًا سطرًا
with open("notes.txt", "r") as f:
    for line in f:
        print("Line:", line.strip())

# مثال عملي: حفظ درجات
grades = {"Malak": 95, "Omar": 88}
with open("grades.txt", "w") as f:
    for name, grade in grades.items():
        f.write(f"{name},{grade}\\n")""",
  "codeExplanation": {
    "ar": [
      "with open(...) as f: يفتح الملف ويسميه f داخل الكتلة، ويغلقه تلقائيًا عند الخروج منها.",
      "وضع \"w\" خطر إن أخطأت الاسم: يمسح محتوى الملف الموجود كاملًا قبل الكتابة.",
      "وضع \"a\" يحافظ على الموجود ويكتب بعده، مناسب للسجلات.",
      "f.write() لا تنتقل لسطر جديد بنفسها، لذلك ننهي كل سطر بـ \\n.",
      "f.read() يقرأ الملف كله كنص واحد، مناسب للملفات الصغيرة.",
      "المرور على الملف بـ for line in f يقرأ سطرًا بسطر بذاكرة قليلة، وكل سطر ينتهي بـ \\n لذلك نستخدم strip().",
      "مثال الدرجات يكتب كل زوج بصيغة اسم,درجة وهو أسلوب CSV المشهور.",
      "عند قراءة ملف غير موجود بوضع \"r\" يظهر FileNotFoundError ويمكن التعامل معه بـ try كما في درس الأخطاء."
    ],
    "en": [
      "with open(...) as f: opens the file, names it f inside the block, and closes it automatically on exit.",
      "Mode \"w\" is dangerous with a wrong name: it wipes the existing file's content before writing.",
      "Mode \"a\" keeps what exists and writes after it, which suits logs.",
      "f.write() does not move to a new line by itself, so we end each line with \\n.",
      "f.read() reads the whole file as one string, suitable for small files.",
      "Looping with for line in f reads line by line with little memory, and each line ends with \\n, so we use strip().",
      "The grades example writes each pair as name,grade, the famous CSV style.",
      "Reading a missing file in mode \"r\" raises a FileNotFoundError, which can be handled with try as in the exceptions lesson."
    ]
  },
  "commonMistakes": {
    "ar": [
      "فتح الملف بـ open() دون with ثم نسيان close() فيبقى الملف معلقًا.",
      "الكتابة بوضع \"w\" على ملف مهم فيُمسح محتواه نهائيًا.",
      "نسيان \\n في write() فتلتصق الأسطر كلها في سطر واحد.",
      "محاولة قراءة ملف مفتوح أصلًا بوضع \"w\"؛ الأوضاع لا تتجمع إلا برموز خاصة مثل \"r+\".",
      "نسيان strip() عند طباعة الأسطر فتظهر أسطر فارغة زائدة بسبب \\n المخفية.",
      "كتابة أرقام مباشرة بـ f.write(95)؛ الدالة تقبل النصوص فقط فحوّل بـ str()."
    ],
    "en": [
      "Opening with open() without with, then forgetting close(), leaving the file hanging.",
      "Writing with mode \"w\" on an important file, wiping its content permanently.",
      "Forgetting \\n in write(), so all lines stick together on one line.",
      "Trying to read a file opened in mode \"w\"; modes combine only with special symbols like \"r+\".",
      "Forgetting strip() when printing lines, so extra blank lines appear because of hidden \\n.",
      "Writing numbers directly with f.write(95); the function accepts text only, so convert with str()."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامجًا يسأل المستخدم عن ثلاث ملاحظات ويحفظها في ملف todo.txt سطرًا تحت سطر. ثم اقرأ الملف واطبع الملاحظات مرقمة (1. و2. و3.). أعد تشغيل البرنامج ولاحظ الفرق بين فتحه بوضع \"w\" ووضع \"a\".",
    "en": "Write a program that asks the user for three notes and saves them in todo.txt, one per line. Then read the file and print the notes numbered (1., 2., 3.). Run the program again and notice the difference between opening it in mode \"w\" and mode \"a\"."
  },
  "summary": {
    "ar": "open() مع with هي الطريقة الآمنة للتعامل مع الملفات: \"r\" للقراءة و\"w\" للكتابة مع المسح و\"a\" للإلحاق. نقرأ بـ read() أو سطرًا بسطر، ونكتب بـ write() مع \\n يدوية، والإغلاق التلقائي يحمي البيانات.",
    "en": "open() with with is the safe way to handle files: \"r\" to read, \"w\" to write with wiping, and \"a\" to append. We read with read() or line by line, write with write() plus manual \\n, and automatic closing protects the data."
  }
}
}
