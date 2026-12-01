# -*- coding: utf-8 -*-
# Expanded content for Python lessons 15-20
UPDATES = {
"python-15": {
  "explanation": {
    "ar": "حتى أفضل المبرمجين تواجه برامجهم أخطاء أثناء التشغيل: ملف غير موجود، أو إدخال مستخدم غير متوقع، أو قسمة على صفر. بدل أن ينهار البرنامج برسالة غامضة، نتوقع الأخطاء ونتعامل معها بجملة try/except: نضع الكود المحفوف بالخطر داخل try، وإذا حدث خطأ ينتقل التنفيذ فورًا إلى كتلة except المناسبة بدل توقف البرنامج. لكل خطأ نوع له اسم: ValueError عند تحويل نص لا يصلح رقمًا، وZeroDivisionError عند القسمة على صفر، وFileNotFoundError عند غياب ملف، وTypeError عند عملية على أنواع غير متوافقة. يمكن التقاط نوع محدد أو أكثر، وإضافة else تعمل عندما لا يحدث خطأ، وfinally تعمل دائمًا سواء حدث خطأ أم لا وهي مثالية لإغلاق الموارد. المعالجة الجيدة للأخطاء هي الفرق بين برنامج تعليمي وبرنامج يثق به المستخدمون.",
    "en": "Even the best programmers see their programs hit runtime errors: a missing file, unexpected user input, or division by zero. Instead of crashing with a cryptic message, we anticipate errors and handle them with try/except: risky code goes inside try, and if an error occurs, execution jumps straight to the matching except block instead of stopping. Every error type has a name: ValueError for unconvertible text, ZeroDivisionError for division by zero, FileNotFoundError for a missing file, and TypeError for an operation on incompatible types. You can catch one specific type or several, add an else that runs when no error occurs, and a finally that always runs either way, ideal for releasing resources. Good error handling is the difference between a toy program and one users can trust."
  },
  "code": """# مثال أساسي
try:
    number = int(input("Enter a number: "))
    print(100 / number)
except ValueError:
    print("That was not a number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")

# else وfinally
try:
    age = int("19")
except ValueError:
    print("Bad value")
else:
    print("Converted:", age)    # تعمل عند النجاح فقط
finally:
    print("Done either way")    # تعمل دائمًا

# التقاط الخطأ كائنًا وطباعة رسالته
try:
    items = [1, 2, 3]
    print(items[10])
except IndexError as e:
    print("Index problem:", e)

# التقاط أي خطأ غير متوقع
try:
    result = "5" + 5
except Exception as e:
    print("Unexpected:", type(e).__name__)""",
  "codeExplanation": {
    "ar": [
      "الكود داخل try يُنفذ طبيعيًا حتى يحدث خطأ، فينتقل التنفيذ فورًا لأول except مطابق.",
      "except ValueError تلتقط فقط أخطاء القيمة، وأخطاء الأنواع الأخرى تمر لغيرها.",
      "ترتيب except مهم: الأنواع المحددة أولًا ثم العامة، لأن أول مطابقة تفوز.",
      "except ... as e يخزن كائن الخطأ في e لنطبع رسالته التفصيلية.",
      "else تعمل فقط عندما تنجح try بلا أخطاء، فتفصل منطق النجاح عن منطق المعالجة.",
      "finally تعمل دائمًا، وتستخدم لإغلاق ملفات أو اتصالات مهما حدث.",
      "Exception هي الأم التي ترث منها كل الأخطاء تقريبًا، والتقاطها يمسك أي خطأ غير متوقع.",
      "type(e).__name__ يعطي اسم نوع الخطأ كنص، مفيد أثناء التطوير والتتبع."
    ],
    "en": [
      "Code inside try runs normally until an error occurs, then execution jumps straight to the first matching except.",
      "except ValueError catches only value errors; other error types pass through to other handlers.",
      "except order matters: specific types first, then general ones, because the first match wins.",
      "except ... as e stores the error object in e so we can print its detailed message.",
      "else runs only when try succeeds with no errors, separating success logic from handling logic.",
      "finally always runs, used to close files or connections no matter what happened.",
      "Exception is the parent that nearly all errors inherit from; catching it grabs any unexpected error.",
      "type(e).__name__ gives the error type's name as text, useful during development and debugging."
    ]
  },
  "commonMistakes": {
    "ar": [
      "التقاط Exception العامة أولًا فتبتلع الأخطاء المحددة قبل الوصول إليها.",
      "except فارغة تمامًا تخفي الأخطاء وتجعل تتبع المشاكل كابوسًا؛ اطبع أو سجل دائمًا.",
      "وضع الكود كله داخل try واحدة كبيرة؛ ضع فقط الأسطر المحفوفة بالخطر.",
      "نسيان أن except تعمل بدل الكود الفاشل لا بعده؛ ما بعد الخطأ داخل try لا يُنفذ.",
      "استخدام except للتحكم في المنطق العادي بدل الشروط؛ هي للحالات الاستثنائية فقط.",
      "الخلط بين except TypeError وexcept ValueError؛ تحقق من نوع الخطأ الفعلي برسالته."
    ],
    "en": [
      "Catching the general Exception first, swallowing specific errors before they are reached.",
      "A completely empty except that hides errors and makes debugging a nightmare; always print or log.",
      "Putting the whole program inside one giant try; include only the risky lines.",
      "Forgetting that except replaces the failed code, not follows it; anything after the error inside try never runs.",
      "Using except for ordinary logic instead of conditions; it is for exceptional cases only.",
      "Mixing up except TypeError and except ValueError; check the actual error type in its message."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامج قسمة آمن: يسأل المستخدم عن عددين ويقسم الأول على الثاني داخل try، مع معالجة ValueError برسالة \"أدخل أرقامًا صحيحة\" وZeroDivisionError برسالة \"لا يمكن القسمة على صفر\". أضف حلقة while تعيد السؤال حتى تنجح العملية، وfinally تطبع \"شكرًا لاستخدام البرنامج\".",
    "en": "Write a safe division program: ask the user for two numbers and divide the first by the second inside try, handling ValueError with \"Please enter valid numbers\" and ZeroDivisionError with \"Cannot divide by zero\". Add a while loop that asks again until the operation succeeds, and a finally that prints \"Thanks for using the program\"."
  },
  "summary": {
    "ar": "try/except تحمي البرنامج من الانهيار: الكود الخطير في try والمعالجة في except حسب نوع الخطأ، مع else للنجاح وfinally للتنظيف الدائم. معرفة أسماء الأخطاء الشائعة تجعل المعالجة دقيقة ورسائلك مفيدة.",
    "en": "try/except protects a program from crashing: risky code in try and handling in except by error type, with else for success and finally for guaranteed cleanup. Knowing the common error names makes handling precise and your messages helpful."
  }
},
"python-16": {
  "explanation": {
    "ar": "الوحدة (module) ملف Python يحوي دوالًا ومتغيرات جاهزة نستوردها ونستخدمها بدل كتابة كل شيء من الصفر. تأتي Python بمكتبة قياسية ضخمة: math للعمليات الرياضية المتقدمة، وrandom للأرقام والاختيارات العشوائية، وdatetime للتواريخ والأوقات، وos للتعامل مع نظام التشغيل. نستورد الوحدة كاملة بـ import math ثم ننادي math.sqrt(25)، أو نستورد أجزاء محددة بـ from math import sqrt فننادي sqrt(25) مباشرة، ويمكن إعطاء الوحدة اسمًا مختصرًا بـ as مثل import datetime as dt. وكل ملف .py تكتبه هو وحدة يمكن لملف آخر استيرادها، وهكذا تنقسم المشاريع الكبيرة لملفات منظمة. وما لا توفره المكتبة القياسية تجده في مكتبات خارجية تُثبت بأداة pip، مثل requests للويب وpandas للبيانات.",
    "en": "A module is a Python file holding ready-made functions and variables we import and use instead of writing everything from scratch. Python ships with a huge standard library: math for advanced math, random for random numbers and picks, datetime for dates and times, and os for operating system tasks. We import a whole module with import math then call math.sqrt(25), or import specific parts with from math import sqrt and call sqrt(25) directly, and we can give a module a short alias with as, like import datetime as dt. Every .py file you write is itself a module another file can import, which is how large projects split into organized files. And what the standard library lacks lives in third-party packages installed with the pip tool, like requests for the web and pandas for data."
  },
  "code": """# استيراد وحدة كاملة
import math
print(math.sqrt(25))     # 5.0
print(math.pi)           # 3.14159...
print(math.floor(9.8))   # 9

# استيراد أجزاء محددة
from random import randint, choice
print(randint(1, 10))                  # رقم عشوائي من 1 لـ 10
print(choice(["red", "green", "blue"]))

# اسم مختصر بـ as
import datetime as dt
today = dt.date.today()
print("Today:", today)
print("Year:", today.year)

# وحدة من كودك: ملف mytools.py يحتوي
# def double(x):
#     return x * 2
# ثم في ملف آخر:
# from mytools import double
# print(double(5))""",
  "codeExplanation": {
    "ar": [
      "import math يجلب الوحدة كاملة، ونسبق كل دالة باسم الوحدة math.sqrt لتفادي تضارب الأسماء.",
      "math.pi ثابت جاهز، والمكتبات الجيدة توفر ثوابت بجانب الدوال.",
      "from random import randint يجلب الدالة وحدها فنناديها باسمها مباشرة دون بادئة.",
      "randint(1, 10) يرجع رقمًا عشوائيًا بين الطرفين شاملًا الطرفين معًا.",
      "choice() تختار عنصرًا عشوائيًا من قائمة، مثالية للألعاب والتجارب.",
      "import datetime as dt يعطي اسمًا مختصرًا، وdt.date.today() يرجع تاريخ اليوم.",
      "ملفاتك الخاصة وحدات أيضًا: عرّف دالة في ملف واستوردها في آخر من نفس المجلد.",
      "pip install requests يثبت مكتبات خارجية من الطرفية، لكنها خارج نطاق المكتبة القياسية."
    ],
    "en": [
      "import math fetches the whole module, and we prefix every function with math.sqrt to avoid name clashes.",
      "math.pi is a ready constant; good libraries offer constants alongside functions.",
      "from random import randint fetches just that function so we call it directly with no prefix.",
      "randint(1, 10) returns a random number between the two ends, both ends included.",
      "choice() picks a random item from a list, perfect for games and experiments.",
      "import datetime as dt gives a short alias, and dt.date.today() returns today's date.",
      "Your own files are modules too: define a function in one file and import it from another in the same folder.",
      "pip install requests adds third-party packages from the terminal, but those live outside the standard library."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استدعاء sqrt(25) بعد import math فقط؛ إما from الاستيراد الجزئي أو البادئة math.",
      "تسمية ملفك باسم وحدة قياسية مثل random.py فيتعارض مع المكتبة الحقيقية.",
      "استيراد الوحدة داخل الحلقة؛ الاستيراد مرة واحدة أعلى الملف.",
      "نسيان أن randint يشمل الطرفين على عكس range التي تستثني النهاية.",
      "توقع أن القيم العشوائية ثابتة بين التشغيلات؛ كل تشغيل يعطي قيمًا جديدة.",
      "تثبيت مكتبة بـ pip ثم كتابة اسمها خطأ في import؛ أسماء التثبيت والاستيراد قد تختلف."
    ],
    "en": [
      "Calling sqrt(25) after only import math; either use the partial from import or the math prefix.",
      "Naming your file like a standard module such as random.py, which clashes with the real library.",
      "Importing inside a loop; import once at the top of the file.",
      "Forgetting that randint includes both ends, unlike range which excludes the end.",
      "Expecting random values to stay the same between runs; every run gives new values.",
      "Installing a package with pip then misspelling it in import; install and import names can differ."
    ]
  },
  "exercise": {
    "ar": "اكتب لعبة تخمين: البرنامج يختار رقمًا عشوائيًا من 1 إلى 20 بـ randint، والمستخدم يخمن في حلقة، والبرنامج يرد بـ \"أكبر\" أو \"أصغر\" حتى يصيب، ثم يطبع عدد المحاولات. استخدم datetime لتسجيل وقت بدء اللعبة ووقت الفوز.",
    "en": "Write a guessing game: the program picks a random number from 1 to 20 with randint, the user guesses in a loop, and the program replies \"higher\" or \"lower\" until they hit it, then prints the attempt count. Use datetime to record when the game started and when it was won."
  },
  "summary": {
    "ar": "الوحدات تنظيم الكود في ملفات قابلة لإعادة الاستخدام: import للوحدة كاملة، وfrom ... import لأجزاء محددة، وas للأسماء المختصرة. المكتبة القياسية تغطي الرياضيات والعشوائية والتواريخ، وpip يفتح باب آلاف المكتبات الخارجية.",
    "en": "Modules organize code into reusable files: import for a whole module, from ... import for specific parts, and as for short aliases. The standard library covers math, randomness, and dates, while pip opens the door to thousands of third-party packages."
  }
},
"python-17": {
  "explanation": {
    "ar": "البرمجة كائنية التوجه (OOP) أسلوب تفكير ينظم البرنامج حول كائنات تشبه أشياء العالم الحقيقي: طالب، سيارة، حساب بنكي. الفكرة أن نجمع البيانات والسلوك معًا في وحدة واحدة بدل متغيرات ودوال مبعثرة. الكلاس (class) هو القالب أو المخطط الذي يصف ما يملكه الكائن من خصائص (attributes) مثل الاسم والعمر، وما يفعله من دوال تسمى methods مثل يدرس أو يسجل. والكائن (object) هو نسخة حقيقية مبنية من ذلك القالب: class \"طالب\" قالب، وكل طالب فعلي object منه. لماذا نتعب أنفسنا؟ لأن المشاريع الكبيرة بلا تنظيم تتحول لفوضى: OOP تجعل كل جزء مسؤولًا عن بياناته، وتسهل إعادة الاستخدام والتعديل دون كسر باقي البرنامج. المفاهيم الأربعة الكبرى التي ستقابلها لاحقًا: التغليف والوراثة وتعدد الأشكال والتجريد، وأساسها جميعًا فهم الفرق بين القالب والنسخة.",
    "en": "Object-oriented programming (OOP) is a way of thinking that organizes a program around objects resembling real-world things: a student, a car, a bank account. The idea is to bundle data and behavior together in one unit instead of scattered variables and functions. A class is the template or blueprint describing what an object has, its attributes like name and age, and what it does, functions called methods like study or enroll. An object is a real instance built from that template: the \"student\" class is the blueprint, and every actual student is an object made from it. Why bother? Because large projects without structure turn into chaos: OOP makes each part responsible for its own data and eases reuse and modification without breaking the rest of the program. The four big concepts you will meet later are encapsulation, inheritance, polymorphism, and abstraction, and understanding template versus instance is the foundation of them all."
  },
  "code": """# بدون OOP: بيانات مبعثرة
student1_name = "Malak"
student1_grade = 95
student2_name = "Omar"
student2_grade = 88

# مع OOP: قالب واحد ونسخ متعددة
class Student:
    def describe(self):
        print(f"{self.name} scored {self.grade}")

# إنشاء كائنين من القالب
s1 = Student()
s1.name = "Malak"
s1.grade = 95

s2 = Student()
s2.name = "Omar"
s2.grade = 88

s1.describe()    # Malak scored 95
s2.describe()    # Omar scored 88

# الكائن يحمل نوعه
print(type(s1))    # <class '__main__.Student'>""",
  "codeExplanation": {
    "ar": [
      "المتغيرات المبعثرة تعمل في برنامج صغير، لكنها تنهار مع عشرات الطلاب وتكرار الأنماط.",
      "class Student: تعرّف قالبًا جديدًا، وأسماء الكلاسات تبدأ بحرف كبير بالاصطلاح.",
      "الدالة داخل الكلاس تسمى method، وأول معامل لها دائمًا self الذي يشير للكائن نفسه.",
      "self.name يعني خاصية name الخاصة بهذا الكائن تحديدًا، فلكل كائن بياناته المستقلة.",
      "s1 = Student() تنشئ كائنًا جديدًا من القالب، مثل طباعة نسخة من نموذج.",
      "s1.name = \"Malak\" تخزن بيانات داخل الكائن، وتسمى attribute.",
      "s1.describe() تنادي الدالة على الكائن، وPython تمرر s1 تلقائيًا كـ self.",
      "s1 وs2 من نفس القالب لكن بياناتهما مستقلة تمامًا؛ تعديل أحدهما لا يمس الآخر."
    ],
    "en": [
      "Scattered variables work in a small program but collapse with dozens of students and repeated patterns.",
      "class Student: defines a new template, and class names start with a capital letter by convention.",
      "A function inside a class is called a method, and its first parameter is always self, pointing to the object itself.",
      "self.name means the name attribute of this specific object, so each object keeps its own independent data.",
      "s1 = Student() creates a new object from the template, like printing a copy from a form.",
      "s1.name = \"Malak\" stores data inside the object, called an attribute.",
      "s1.describe() calls the method on the object, and Python passes s1 automatically as self.",
      "s1 and s2 come from the same template but their data is fully independent; changing one never touches the other."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الخلط بين الكلاس (القالب) والكائن (النسخة)؛ لا بيانات حقيقية داخل القالب نفسه.",
      "نسيان معامل self في تعريف الدالة داخل الكلاس.",
      "تمرير قيمة لـ self عند النداء؛ Python تمررها تلقائيًا.",
      "كتابة اسم الكلاس بحرف صغير؛ الاصطلاح PascalCase مثل StudentAccount.",
      "ظن أن الكائنات من نفس الكلاس تتشارك بياناتها؛ لكل كائن نسخته المستقلة من الخصائص.",
      "تعقيد برنامج بسيط بكلاسات دون داعٍ؛ استخدم OOP عندما تتكرر الكيانات وتتشابك بياناتها."
    ],
    "en": [
      "Mixing up the class (the template) with the object (the instance); no real data lives inside the template itself.",
      "Forgetting the self parameter in a method definition inside the class.",
      "Passing a value for self when calling; Python passes it automatically.",
      "Writing a class name in lowercase; the convention is PascalCase like StudentAccount.",
      "Assuming objects of the same class share their data; each object has its own independent copy of the attributes.",
      "Over-engineering a simple program with needless classes; use OOP when entities repeat and their data intertwines."
    ]
  },
  "exercise": {
    "ar": "صمم كلاس Book له خاصية title وauthor، ودالة info() تطبع \"عنوان الكتاب لمؤلفه\". أنشئ ثلاثة كائنات لكتب تحبها ونادِ info() على كل منها. ثم فكر: لو أردت إضافة سنة النشر، أين تضيفها في القالب وماذا يحدث للكائنات القديمة؟",
    "en": "Design a Book class with title and author attributes and an info() method that prints \"title by author\". Create three objects for books you like and call info() on each. Then think: if you wanted to add a publish year, where would it go in the template, and what happens to the old objects?"
  },
  "summary": {
    "ar": "OOP تجمع البيانات والسلوك في كائنات: الكلاس قالب يصف الخصائص والدوال، والكائن نسخة حقيقية منه ببيانات مستقلة. self هو الجسر الذي يصل الدالة بالكائن الذي تعمل عليه.",
    "en": "OOP bundles data and behavior into objects: the class is a template describing attributes and methods, and the object is a real instance with independent data. self is the bridge connecting a method to the object it works on."
  }
},
"python-18": {
  "explanation": {
    "ar": "إنشاء كائن ثم تعبئة خصائصه سطرًا سطرًا ممل ومعرض للنسيان، والحل هو الباني (constructor): دالة خاصة اسمها __init__ تعمل تلقائيًا لحظة إنشاء الكائن وتستقبل القيم الأولية. به تُبنى الكائنات كاملة في سطر واحد: Student(\"Malak\", 95) بدل ثلاثة أسطر. داخل __init__ نخزن القيم في self ليعيش كل كائن ببياناته. ويمكن إعطاء معاملات __init__ قيمًا افتراضية كأي دالة. وتوجد دوال سحرية أخرى تبدأ وتنتهي بشرطتين: أشهرها __str__ التي تحدد ما يُطبع عند تمرير الكائن لـ print، فيظهر نص معبر بدل عنوان ذاكرة غامض. مع الباني والدوال يصبح الكلاس وحدة متكاملة: ينشئ نفسه، يصف نفسه، وينفذ سلوكه.",
    "en": "Creating an object and then filling its attributes line by line is tedious and error-prone, and the fix is the constructor: a special method named __init__ that runs automatically the moment an object is created and receives its initial values. With it, objects are built complete in one line: Student(\"Malak\", 95) instead of three lines. Inside __init__ we store the values on self so each object lives with its own data. Constructor parameters can carry defaults like any function. Other magic methods start and end with double underscores: the most famous is __str__, which defines what prints when the object is passed to print, showing a meaningful line instead of a cryptic memory address. With a constructor and methods, a class becomes a complete unit: it builds itself, describes itself, and performs its behavior."
  },
  "code": """class Student:
    def __init__(self, name, grade, track="Python"):
        self.name = name
        self.grade = grade
        self.track = track

    def __str__(self):
        return f"Student({self.name}, {self.grade})"

    def is_passing(self):
        return self.grade >= 50

    def letter_grade(self):
        if self.grade >= 90:
            return "A"
        elif self.grade >= 75:
            return "B"
        elif self.grade >= 50:
            return "C"
        return "F"

# الإنشاء في سطر واحد عبر الباني
s1 = Student("Malak", 95)
s2 = Student("Omar", 45, track="JavaScript")

print(s1)                  # __str__ تعمل تلقائيًا
print(s2.name, s2.track)
print(s1.letter_grade())   # A
print(s2.is_passing())     # False

# قائمة من الكائنات
students = [s1, s2, Student("Sara", 88)]
for st in students:
    if st.is_passing():
        print(st.name, "passed with", st.letter_grade())""",
  "codeExplanation": {
    "ar": [
      "__init__ تُنادى تلقائيًا عند Student(\"Malak\", 95) وتستقبل القيم وتخزنها في self.",
      "track=\"Python\" معامل افتراضي في الباني، فيعمل الاستدعاء بدونه أو معه.",
      "self.grade = grade يربط القيمة الممررة بالكائن الجديد لتبقى معه.",
      "__str__ تحدد تمثيل الكائن كنص، وتعمل ضمنيًا عند print أو دمج الكائن في نص.",
      "is_passing ترجع نتيجة شرط مباشرة، وletter_grade تحسب التقدير بمنطق الشروط الذي تعلمناه.",
      "print(s1) لا يطبع عنوان ذاكرة بعد تعريف __str__ بل النص المعبر الذي كتبناه.",
      "الكائنات تُخزن في قوائم كأي قيمة، وتُمر عليها الحلقات وتنادي دوالها.",
      "لاحظ التكامل: القائمة والحلقة والشرط والكائنات كلها في مثال واحد حقيقي."
    ],
    "en": [
      "__init__ is called automatically by Student(\"Malak\", 95); it receives the values and stores them on self.",
      "track=\"Python\" is a defaulted constructor parameter, so the call works with or without it.",
      "self.grade = grade binds the passed value to the new object so it stays with it.",
      "__str__ defines the object's text representation, working implicitly on print or string blending.",
      "is_passing returns a condition's result directly, and letter_grade computes the rating with the condition logic we learned.",
      "After defining __str__, print(s1) shows our meaningful text, not a memory address.",
      "Objects store in lists like any value, loops walk over them, and their methods get called.",
      "Notice the integration: list, loop, condition, and objects all in one realistic example."
    ]
  },
  "commonMistakes": {
    "ar": [
      "كتابة _init_ بشرطة واحدة؛ الاسم الصحيح بشرطتين سفليتين من كل جانب __init__.",
      "نسيان تخزين القيم في self داخل الباني، فتضيع بمجرد انتهاء الدالة.",
      "تعريف __str__ بلا return؛ يجب أن ترجع نصًا لا أن تطبع.",
      "تمرير self عند إنشاء الكائن؛ Python تمرره تلقائيًا مثل كل الدوال.",
      "نداء الدالة دون أقواس s1.is_passing فيُعاد تعريفها بدل نتيجتها.",
      "نسيان self عند الوصول لخاصية داخل دالة أخرى؛ اكتب self.name وليس name."
    ],
    "en": [
      "Writing _init_ with single underscores; the correct name has double underscores on both sides, __init__.",
      "Forgetting to store the values on self inside the constructor, so they vanish when it returns.",
      "Defining __str__ without a return; it must return text, not print.",
      "Passing self when creating the object; Python passes it automatically like every method.",
      "Calling a method without parentheses, s1.is_passing, returning its definition instead of its result.",
      "Forgetting self when reaching an attribute inside another method; write self.name, not name."
    ]
  },
  "exercise": {
    "ar": "أنشئ كلاس BankAccount بانيه يستقبل اسم صاحب الحساب ورصيدًا افتتاحيًا افتراضه صفر. أضف دوال deposit(amount) وwithdraw(amount) التي ترفض السحب إن تجاوز الرصيد، و__str__ تعرض \"حساب فلان: رصيده كذا\". جرّب عمليات إيداع وسحب متتالية على حسابين مختلفين.",
    "en": "Create a BankAccount class whose constructor takes the owner's name and an opening balance defaulting to zero. Add deposit(amount) and withdraw(amount) methods that refuse withdrawals exceeding the balance, and a __str__ showing \"X's account: balance Y\". Try a sequence of deposits and withdrawals on two different accounts."
  },
  "summary": {
    "ar": "الباني __init__ يعمل تلقائيًا عند إنشاء الكائن ويخزن قيمه الأولية في self، فيُبنى الكائن جاهزًا في سطر واحد. الدوال السحرية مثل __str__ تمنح الكائن سلوكًا طبيعيًا مع print والعمليات المدمجة.",
    "en": "The __init__ constructor runs automatically when an object is created and stores its initial values on self, so the object is built ready in one line. Magic methods like __str__ give the object natural behavior with print and built-in operations."
  }
},
"python-19": {
  "explanation": {
    "ar": "حان وقت الجمع: في هذا المشروع نبني نظام إدارة درجات طلاب كاملًا باستخدام كل ما تعلمناه. الفكرة: كلاس Student يمثل الطالب باسمه ودرجاته، مع دوال تحسب متوسطه وأعلى درجاته وتقديره. ثم كلاس GradeManager يدير مجموعة الطلاب: يضيف ويبحث ويعرض إحصائيات الفصل كله. لاحظ كيف تجتمع المفاهيم: الباني __init__ لتجهيز كل كائن، والقوائم لتخزين الدرجات والطلاب، والحلقات للمرور والحساب، والشروط لاتخاذ القرارات، والدوال لتقسيم العمل لوحدات صغيرة، والدوال المدمجة مثل sum وmax وlen لتبسيط الحسابات. اقرأ الكود أولًا كقصة: من يمسك البيانات؟ من يحسب؟ من يعرض؟ ثم جرب تعديله بنفسك.",
    "en": "Time to put it all together: in this project we build a complete student grade management system using everything we learned. The idea: a Student class represents each student with their name and grades, with methods computing their average, top grade, and rating. Then a GradeManager class manages the whole group: adding, searching, and showing class-wide statistics. Notice how the concepts converge: the __init__ constructor preparing each object, lists storing grades and students, loops for traversal and calculation, conditions for decisions, functions splitting work into small units, and built-ins like sum, max, and len simplifying the math. Read the code first as a story: who holds the data? Who computes? Who displays? Then try modifying it yourself."
  },
  "codeExplanation": {
    "ar": [
      "كلاس Student يخزن الاسم وقائمة درجات، فيبدأ الطالب بقائمة فارغة تُملأ بـ add_grade.",
      "average يحمي نفسه من القسمة على صفر بشرط: إن لم توجد درجات يرجع صفرًا.",
      "sum(self.grades) / len(self.grades) متوسط حسابي كامل في سطر واحد بفضل الدوال المدمجة.",
      "letter_grade يطبق سلسلة الشروط على المتوسط ليرجع تقديرًا حرفيًا.",
      "كلاس GradeManager يملك قائمة كائنات Student ويديرها، وهذا نمط شائع: كائنات تدير كائنات.",
      "add_student يضيف كائنًا للقائمة، وfind_student يبحث بالاسم بحلقة وشرط ويرجع الكائن أو None.",
      "class_average يجمع متوسطات الطلاب في قائمة صغيرة ثم يحسب متوسطها بنفس أسلوب average.",
      "top_student يستخدم max مع مفتاح key ليجد الطالب صاحب أعلى متوسط دون كتابة حلقة مقارنة.",
      "الجزء التجريبي أسفل الكود ينشئ مديرًا وطلابًا ويضيف درجات ويعرض التقرير النهائي.",
      "جرّب تتبع سطر واحد بعينه: من أي كلاس يأتي؟ ومن ناداه؟ وما الذي يغيره؟"
    ],
    "en": [
      "The Student class stores a name and a grade list, so a student starts with an empty list filled by add_grade.",
      "average guards itself against division by zero with a condition: no grades means returning zero.",
      "sum(self.grades) / len(self.grades) is a full arithmetic mean in one line thanks to built-ins.",
      "letter_grade applies a condition chain to the average to return a letter rating.",
      "The GradeManager class owns a list of Student objects and manages them, a common pattern: objects managing objects.",
      "add_student appends an object to the list, and find_student searches by name with a loop and a condition, returning the object or None.",
      "class_average gathers student averages into a small list then averages them with the same approach as average.",
      "top_student uses max with a key to find the student with the highest average without writing a comparison loop.",
      "The demo section at the bottom builds a manager and students, adds grades, and prints the final report.",
      "Try tracing one specific line: which class does it come from? Who called it? What does it change?"
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان حالة الطالب بلا درجات في average فيحدث ZeroDivisionError.",
      "تخزين الدرجات مباشرة في GradeManager بدل ربطها بكل طالب، فتضيع ملكية البيانات.",
      "مقارنة الأسماء بحالة أحرف مختلفة عند البحث؛ طبّق lower() على الطرفين للمقارنة العادلة.",
      "نسيان إرجاع قيمة من find_student عند عدم العثور، فتُستخدم None لاحقًا كأنها كائن.",
      "تعديل الكود دون فهم تدفقه؛ اقرأ المشروع كاملًا قبل أي تغيير.",
      "الخلط بين متوسط طالب واحد ومتوسط الفصل كله؛ كل منهما حساب منفصل."
    ],
    "en": [
      "Forgetting the no-grades case in average, causing a ZeroDivisionError.",
      "Storing grades directly in GradeManager instead of linking them to each student, losing data ownership.",
      "Comparing names with different letter cases when searching; apply lower() to both sides for a fair comparison.",
      "Forgetting to return a value from find_student when nothing matches, so None is later used as if it were an object.",
      "Editing code without understanding its flow; read the whole project before any change.",
      "Mixing up one student's average with the whole class average; each is a separate calculation."
    ]
  },
  "exercise": {
    "ar": "طوّر المشروع: أضف دالة remove_student(name) تحذف طالبًا بالاسم، ودالة failing_students() ترجع قائمة الطلاب الذين متوسطهم أقل من 50. ثم أضف خاصية track لكل طالب ودالة تعرض تقريرًا منفصلًا لكل مسار.",
    "en": "Extend the project: add a remove_student(name) method that deletes a student by name, and a failing_students() method returning the list of students whose average is below 50. Then add a track attribute to each student and a method that prints a separate report per track."
  },
  "summary": {
    "ar": "المشروع يجمع كل مفاهيم المسار: كلاسان يتعاونان، وكائنات داخل قوائم، وحلقات وشروط ودوال مدمجة تحول البيانات الخام إلى تقرير مفيد. فهم هذا الكود جيدًا يعني أنك جاهز لبناء برامجك الخاصة.",
    "en": "The project unites every concept in the track: two cooperating classes, objects inside lists, and loops, conditions, and built-ins turning raw data into a useful report. Understanding this code well means you are ready to build programs of your own."
  }
},
"python-20": {
  "explanation": {
    "ar": "وصلت لنهاية مسار Python، وهذا الدرس يربط الخيوط ويرسم طريقك القادم. مررنا معًا على الأساسيات كلها: الطباعة والمتغيرات وأنواع البيانات، والإدخال والإخراج، والعمليات الحسابية والنصوص، والشروط والحلقات، وبنى البيانات الأربع (القوائم والـ tuple والمجموعات والقواميس)، والدوال ومعاملاتها، والملفات ومعالجة الأخطاء، والوحدات، وأساسيات البرمجة كائنية التوجه. التقييم النهائي في الكود أسفله يختبر هذه المفاهيم عمليًا. وبعد الأساسيات تفتح Python أبوابًا كثيرة: تطوير الويب بـ Flask أو Django، وتحليل البيانات بـ pandas، والذكاء الاصطناعي بـ scikit-learn وPyTorch، والأتمتة بسكريبتات تنجز مهامك اليومية. النصيحة الأهم: لا تنتقل لمكتبة جديدة قبل أن تكتب عشرة برامج صغيرة بيدك، فالأساس المتين أثمن من أي أداة.",
    "en": "You have reached the end of the Python track, and this lesson ties the threads together and maps your road ahead. Together we covered all the fundamentals: printing, variables, and data types; input and output; arithmetic and strings; conditions and loops; the four data structures (lists, tuples, sets, and dictionaries); functions and their parameters; files and error handling; modules; and object-oriented programming basics. The final assessment in the code below tests these concepts hands-on. Beyond the fundamentals, Python opens many doors: web development with Flask or Django, data analysis with pandas, AI with scikit-learn and PyTorch, and automation with scripts that finish your daily tasks. The most important advice: do not jump to a new library before writing ten small programs with your own hands, because a solid foundation is worth more than any tool."
  },
  "codeExplanation": {
    "ar": [
      "الأسئلة العشرة تغطي المسار كله: أنواع، شروط، حلقات، قوائم، قواميس، دوال، وOOP.",
      "القائمة questions تخزن كل سؤال كقاموس: نص السؤال والاختيارات ورقم الإجابة الصحيحة.",
      "الحلقة الخارجية تعرض سؤالًا تلو الآخر، والداخلية تعرض اختياراته مرقمة.",
      "int(input()) يأخذ رقم اختيار المستخدم، ونقارنه بالإجابة المخزنة لنحسب النقاط.",
      "try/except تحمي البرنامج من إدخال غير رقمي فلا ينهار الاختبار.",
      "النسبة النهائية score / len(questions) * 100 تحول النقاط لنسبة مئوية.",
      "الشروط المتدرجة في النهاية تترجم النسبة لرسالة تشجيعية مناسبة.",
      "لاحظ أن بنية هذا التقييم نفسها (قواميس داخل قائمة) هي نفس فكرة الدرس 11 مطبقة عمليًا."
    ],
    "en": [
      "The ten questions cover the whole track: types, conditions, loops, lists, dictionaries, functions, and OOP.",
      "The questions list stores each question as a dictionary: the text, the options, and the correct answer's index.",
      "The outer loop shows question after question, and the inner one prints its numbered options.",
      "int(input()) takes the user's option number, and we compare it with the stored answer to count the score.",
      "try/except protects the program from non-numeric input so the quiz never crashes.",
      "The final score / len(questions) * 100 converts points into a percentage.",
      "The graduated conditions at the end translate the percentage into a fitting encouraging message.",
      "Notice this quiz's own structure (dictionaries inside a list) is exactly the idea of lesson 11 applied for real."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الانتقال لمكتبات متقدمة قبل إتقان الأساسيات؛ افهم هذا التقييم أولًا.",
      "حفظ الإجابات دون فهم؛ عد لأي درس أخطأت في سؤاله وأعد قراءته.",
      "نسيان أن الترقيم يبدأ من صفر عند فحص الإجابة الصحيحة في الكود.",
      "محاولة حفظ النتيجة دون ملف؛ استخدم ما تعلمته في درس الملفات لحفظ أعلى نتيجة.",
      "تجاهل الأخطاء أثناء التجربة؛ كل خطأ قرأته وفهمته هو درس إضافي مجاني.",
      "التوقف هنا؛ الأساسيات بلا تطبيق مستمر تُنسى سريعًا."
    ],
    "en": [
      "Jumping to advanced libraries before mastering the fundamentals; understand this quiz first.",
      "Memorizing answers without understanding; revisit any lesson whose question you missed.",
      "Forgetting that indexing starts at zero when checking the correct answer in the code.",
      "Trying to save the result without a file; use what you learned in the files lesson to store a high score.",
      "Ignoring errors while experimenting; every error you read and understand is a free extra lesson.",
      "Stopping here; fundamentals without steady practice fade fast."
    ]
  },
  "exercise": {
    "ar": "أجب عن التقييم العشرة أسئلة، ثم طوّره: أضف خمسة أسئلة من عندك عن الشروط والحلقات، واحفظ أعلى نتيجة في ملف highscore.txt بحيث يقارن البرنامج نتيجتك الجديدة بالرقم القياسي ويهنئك عند كسره.",
    "en": "Take the ten-question quiz, then extend it: add five questions of your own about conditions and loops, and save the high score in highscore.txt so the program compares your new result with the record and congratulates you when you break it."
  },
  "summary": {
    "ar": "أنهيت أساسيات Python كاملة من الطباعة حتى البرمجة كائنية التوجه، والتقييم يثبت فهمك عمليًا. الخطوة القادمة: مشاريع صغيرة كثيرة بيدك، ثم اختر اتجاهك بين الويب والبيانات والذكاء الاصطناعي والأتمتة.",
    "en": "You have completed the full Python fundamentals from printing to object-oriented programming, and the quiz proves your understanding hands-on. Next step: many small projects of your own, then pick a direction among web, data, AI, and automation."
  }
}
}
