# -*- coding: utf-8 -*-
# Expanded content for Python lessons 1-7
UPDATES = {
"python-01": {
  "explanation": {
    "ar": "Python لغة برمجة عالية المستوى ظهرت عام 1991 على يد المطوّر Guido van Rossum، وصُممت لتكون قريبة من اللغة الإنجليزية وسهلة القراءة. فكرتها الأساسية هي البساطة: ما يحتاج عشرة أسطر في لغات أخرى يمكن كتابته في Python بسطرين أو ثلاثة. تُستخدم اليوم في تطوير الويب (مواقع مثل Instagram وSpotify تعتمد عليها)، وتحليل البيانات، والذكاء الاصطناعي وتعلم الآلة، والأتمتة وكتابة السكريبتات. Python لغة مفسَّرة (interpreted): المفسّر يقرأ الكود وينفذه سطرًا بسطر دون خطوة ترجمة منفصلة، وهذا يجعل التجربة والتعديل سريعين. وبفضل شهرتها ستجد مجتمعًا ضخمًا ومكتبات جاهزة لأي مهمة تقريبًا، ولهذا تُعد الاختيار الأول عالميًا لتعلم البرمجة من الصفر.",
    "en": "Python is a high-level programming language created in 1991 by Guido van Rossum, designed to read almost like English. Its core idea is simplicity: what takes ten lines in other languages often takes two or three in Python. Today it powers web development (sites like Instagram and Spotify rely on it), data analysis, artificial intelligence and machine learning, and automation scripts. Python is an interpreted language: the interpreter reads and runs your code line by line with no separate compilation step, which makes experimenting fast. Thanks to its popularity you will find a huge community and ready-made libraries for almost any task, which is why it is the world's most common first language for beginners."
  },
  "code": """# أول برنامج لك في Python
print("Hello, World!")
print("Welcome to CS Mate")

# Python تنفذ العمليات الحسابية مباشرة
print(10 + 5)
print(2 * 8)

# طباعة أكثر من قيمة في سطر واحد
print("I am", 19, "years old")

# تكرار نص بعلامة الضرب
print("=" * 20)
print("Learning Python is fun!")""",
  "codeExplanation": {
    "ar": [
      "print() هي الدالة الأساسية لعرض أي نص أو قيمة على الشاشة.",
      "السطر الذي يبدأ بـ # تعليق يتجاهله المفسر تمامًا، ونستخدمه لشرح الكود لأنفسنا وللآخرين.",
      "النصوص تُكتب بين علامتي اقتباس \" \" أو ' '، وكلتاهما صحيحة في Python.",
      "في print(10 + 5) لا توجد علامات اقتباس حول الأرقام، فتُحسب العملية أولًا ثم يُطبع الناتج 15.",
      "يمكن تمرير أكثر من قيمة إلى print مفصولة بفواصل، فتُطبع متجاورة وتفصل بينها مسافة.",
      "المقطع \"I am\" نص أما 19 فرقم، وPython تتعامل مع كل نوع بطريقة مختلفة.",
      "\"=\" * 20 يكرر النص عشرين مرة ليرسم خطًا فاصلًا في المخرجات.",
      "المفسر ينفذ الأسطر بالترتيب من الأعلى إلى الأسفل، سطرًا واحدًا في كل مرة."
    ],
    "en": [
      "print() is the core function for displaying any text or value on the screen.",
      "A line starting with # is a comment; the interpreter ignores it completely. We use comments to explain code.",
      "Strings are written inside double or single quotes; both are valid in Python.",
      "In print(10 + 5) there are no quotes around the numbers, so the operation is calculated first and 15 is printed.",
      "You can pass several values to print separated by commas; they print side by side with a space between them.",
      "\"I am\" is text while 19 is a number, and Python treats each type differently.",
      "\"=\" * 20 repeats the string twenty times to draw a divider line in the output.",
      "The interpreter runs lines in order from top to bottom, one line at a time."
    ]
  },
  "commonMistakes": {
    "ar": [
      "كتابة Print أو PRINT بدل print؛ لأن Python حساسة لحالة الأحرف.",
      "نسيان علامة الاقتباس الختامية فيظهر خطأ SyntaxError.",
      "بدء النص بعلامة اقتباس وإنهاؤه بعلامة مختلفة مثل \"Hello'.",
      "وضع أرقام العملية الحسابية بين علامتي اقتباس، فتُعامل كنص وتُطبع كما هي بدل أن تُحسب.",
      "نسيان الأقواس بعد print، وهي إلزامية في Python 3.",
      "تشغيل الملف قبل حفظ آخر التعديلات فيظهر ناتج قديم."
    ],
    "en": [
      "Writing Print or PRINT instead of print; Python is case-sensitive.",
      "Forgetting the closing quotation mark, which raises a SyntaxError.",
      "Opening a string with one quote type and closing it with another, like \"Hello'.",
      "Putting the numbers of a calculation inside quotes, so they print as text instead of being calculated.",
      "Forgetting the parentheses after print; they are required in Python 3.",
      "Running the file before saving your latest edits, so you see old output."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامجًا من ثلاثة أسطر: يطبع اسمك في السطر الأول، وعمرك في السطر الثاني، ثم يحسب ويطبع عمرك بعد خمس سنوات باستخدام الجمع. أضف تعليقًا فوق كل سطر يشرح ما يفعله.",
    "en": "Write a three-line program: print your name on the first line, your age on the second, then calculate and print your age in five years using addition. Add a comment above each line explaining what it does."
  },
  "summary": {
    "ar": "Python لغة بسيطة القراءة واسعة الاستخدامات، وتُنفَّذ سطرًا بسطر بواسطة المفسر. دالة print() هي أول أداة نتعلمها لعرض النصوص والأرقام ونتائج العمليات الحسابية.",
    "en": "Python is a readable, versatile language executed line by line by the interpreter. The print() function is the first tool we learn for displaying text, numbers, and calculation results."
  }
},
"python-02": {
  "explanation": {
    "ar": "لكي يعمل كود Python نحتاج إلى مفسّر (interpreter)، وهو برنامج يقرأ الكود وينفذه. هناك ثلاث طرق شائعة للتشغيل. الأولى الوضع التفاعلي (interactive mode): اكتب python في الطرفية وستظهر علامة <<< حيث تجرب الأوامر سطرًا بسطر وترى النتيجة فورًا، وهي ممتازة للتجارب السريعة. الثانية حفظ الكود في ملف بامتداد .py ثم تشغيله بالأمر python filename.py، وهذه هي الطريقة المعتادة في المشاريع الحقيقية لأن الملف يبقى محفوظًا وقابلًا لإعادة التشغيل والمشاركة. الثالثة استخدام محررات أونلاين تعمل من المتصفح دون تثبيت أي شيء مثل Replit أو Programiz أو Google Colab، وهي عملية جدًا عند التعلم من الموبايل. أيًا كانت الطريقة، النتيجة واحدة لأن المفسر نفسه هو الذي ينفذ الكود.",
    "en": "To run Python code you need an interpreter, the program that reads your code and executes it. There are three common ways to run code. First, interactive mode: type python in the terminal and you get a >>> prompt where you try commands line by line and see results instantly, which is great for quick experiments. Second, save your code in a .py file and run it with python filename.py; this is the standard way in real projects because the file stays saved and can be re-run and shared. Third, use browser-based editors like Replit, Programiz, or Google Colab that need no installation, which is very practical when learning from a phone. Whichever way you choose, the result is the same because the same interpreter executes the code."
  },
  "code": """# ملف: first_program.py
# شغّله من الطرفية بالأمر: python first_program.py

print("My first program")
print("=" * 25)

# عمليات حسابية بسيطة
print("Sum:", 10 + 5)
print("Double:", 10 * 2)
print("Half:", 10 / 2)

# المفسر ينفذ الأسطر بالترتيب
print("Line 1")
print("Line 2")
print("Line 3")""",
  "codeExplanation": {
    "ar": [
      "هذا ملف Python حقيقي يُحفظ باسم first_program.py ثم يُشغَّل من الطرفية.",
      "الطرفية (Terminal أو CMD) هي النافذة السوداء التي نكتب فيها أوامر التشغيل.",
      "الأمر python first_program.py يطلب من المفسر قراءة الملف وتنفيذه كاملًا، وهو أمر طرفية وليس سطرًا داخل الملف.",
      "print(\"Sum:\", 10 + 5) يطبع النص ثم ناتج الجمع في سطر واحد لأن الفاصلة تفصل القيمتين.",
      "الأسطر تُنفذ بالترتيب من أول الملف إلى آخره، وإذا حدث خطأ يتوقف التنفيذ عند ذلك السطر.",
      "في الوضع التفاعلي نكتب السطر ونضغط Enter فتظهر النتيجة مباشرة دون إنشاء ملف.",
      "قسمة 10 / 2 تعطي 5.0 وليس 5، لأن القسمة في Python ترجع دائمًا عددًا عشريًا."
    ],
    "en": [
      "This is a real Python file saved as first_program.py and run from the terminal.",
      "The terminal (Terminal or CMD) is the window where we type run commands.",
      "The command python first_program.py asks the interpreter to read and execute the whole file; it is a terminal command, not a line inside the file.",
      "print(\"Sum:\", 10 + 5) prints the text then the sum on one line because the comma separates the two values.",
      "Lines run in order from the top of the file to the bottom, and if an error occurs execution stops at that line.",
      "In interactive mode you type a line and press Enter to see the result immediately without creating a file.",
      "Dividing 10 / 2 gives 5.0, not 5, because division in Python always returns a decimal number."
    ]
  },
  "commonMistakes": {
    "ar": [
      "كتابة python first_program.py داخل ملف الكود نفسه؛ هذا أمر يُكتب في الطرفية فقط.",
      "تشغيل الملف من مجلد مختلف دون الانتقال إلى مجلده أولًا بأمر cd.",
      "حفظ الملف بامتداد .txt بدل .py فلا يتعرف عليه المفسر.",
      "تجاهل رسالة الخطأ؛ هي تخبرك برقم السطر وسبب المشكلة بالضبط.",
      "الخلط بين المحرر الذي نكتب فيه الكود والمفسر الذي ينفذه؛ فهما شيئان مختلفان.",
      "على بعض الأنظمة الأمر الصحيح هو python3 وليس python."
    ],
    "en": [
      "Typing python first_program.py inside the code file itself; this command belongs in the terminal only.",
      "Running the file from a different folder without first moving into its folder with cd.",
      "Saving the file with a .txt extension instead of .py so the interpreter does not recognize it.",
      "Ignoring the error message; it tells you the exact line number and cause of the problem.",
      "Confusing the editor where you write code with the interpreter that runs it; they are two different things.",
      "On some systems the correct command is python3, not python."
    ]
  },
  "exercise": {
    "ar": "أنشئ ملفًا باسم info.py يطبع ثلاثة أسطر: اسمك، ومدينتك، وجملة عن هدفك من تعلم البرمجة. شغّله من الطرفية أو من محرر أونلاين وتأكد أن الأسطر ظهرت بالترتيب، ثم تعمّد كتابة خطأ في سطر واحد ولاحظ رسالة الخطأ ورقم السطر الذي تذكره.",
    "en": "Create a file named info.py that prints three lines: your name, your city, and a sentence about your goal for learning programming. Run it from the terminal or an online editor and confirm the lines appear in order, then deliberately introduce an error in one line and read the error message and the line number it reports."
  },
  "summary": {
    "ar": "كود Python يُنفَّذ بواسطة المفسر سواء من ملف .py أو من الوضع التفاعلي أو من محرر أونلاين، والنتيجة واحدة. رسائل الخطأ صديقك: اقرأها دائمًا لأنها تحدد رقم السطر وسبب المشكلة.",
    "en": "Python code is executed by the interpreter whether from a .py file, interactive mode, or an online editor, with the same result. Error messages are your friend: always read them because they name the line number and the cause of the problem."
  }
},
"python-03": {
  "explanation": {
    "ar": "المتغير (variable) هو اسم نحجز به مكانًا في الذاكرة لتخزين قيمة نستخدمها لاحقًا، مثل name = \"Malak\". لا نحتاج في Python إلى الإعلان عن نوع المتغير مسبقًا؛ اللغة تستنتج النوع تلقائيًا من القيمة، وهذه الخاصية تسمى dynamic typing. الأنواع الأساسية أربعة: int للأعداد الصحيحة مثل 19، وfloat للأعداد العشرية مثل 1.65، وstr للنصوص مثل \"Malak\"، وbool للقيم المنطقية وهي True أو False فقط. يمكن معرفة نوع أي قيمة بالدالة type()، ويمكن تحويل القيم بين الأنواع بدوال مثل int() وfloat() وstr()، وهذا التحويل يسمى casting. لأسماء المتغيرات قواعد: تبدأ بحرف أو شرطة سفلية، ولا تبدأ برقم، ولا تحتوي على مسافات، ولا تكون كلمة محجوزة مثل if أو print. اختر دائمًا اسمًا يصف المحتوى مثل student_count بدل x، فالكود الواضح يُقرأ أكثر مما يُكتب.",
    "en": "A variable is a name that reserves a place in memory to store a value you use later, like name = \"Malak\". In Python you never declare the type in advance; the language infers it automatically from the value, a feature called dynamic typing. The four basic types are: int for whole numbers like 19, float for decimals like 1.65, str for text like \"Malak\", and bool for the logical values True or False only. You can check any value's type with type(), and convert between types with functions like int(), float(), and str(), a process called casting. Variable names have rules: they start with a letter or underscore, never with a digit, contain no spaces, and cannot be reserved words like if or print. Always pick a name that describes the content, like student_count instead of x, because code is read far more often than it is written."
  },
  "code": """# أنواع البيانات الأساسية
name = "Malak"        # str نص
age = 19              # int عدد صحيح
height = 1.65         # float عدد عشري
is_learning = True    # bool قيمة منطقية

# معرفة نوع كل متغير
print(type(name))
print(type(age))
print(type(height))
print(type(is_learning))

# التحويل بين الأنواع casting
age_as_text = str(age)
print("Age as text:", age_as_text)
print(type(age_as_text))

number = int("25")
print(number + 5)

# تحديث قيمة متغير موجود
score = 10
score = score + 5
print("Score:", score)""",
  "codeExplanation": {
    "ar": [
      "علامة = هنا تعني التخزين وليس المساواة الرياضية: خزّن القيمة التي على اليمين في الاسم الذي على اليسار.",
      "name يخزن نصًا لأن القيمة بين علامتي اقتباس، وtype() ستطبع <class 'str'>.",
      "19 بدون علامتي اقتباس وبدون فاصلة عشرية فهو int، أما 1.65 فهو float.",
      "True وFalse تُكتبان بحرف كبير في البداية، وكتابتهما بحرف صغير يسبب خطأ.",
      "str(age) يحول العدد 19 إلى النص \"19\" دون تغيير المتغير الأصلي.",
      "int(\"25\") يحول النص \"25\" إلى عدد صحيح يمكن جمعه، فيكون الناتج 30.",
      "score = score + 5 يقرأ القيمة القديمة ويجمع 5 ثم يخزن الناتج في نفس المتغير.",
      "المتغير يحتفظ بآخر قيمة خُزنت فيه فقط، والقيمة القديمة تُستبدل عند التحديث."
    ],
    "en": [
      "The = sign here means storage, not mathematical equality: store the value on the right in the name on the left.",
      "name stores text because the value is in quotes, and type() prints <class 'str'>.",
      "19 without quotes and without a decimal point is an int, while 1.65 is a float.",
      "True and False start with a capital letter; writing them lowercase causes an error.",
      "str(age) converts the number 19 to the text \"19\" without changing the original variable.",
      "int(\"25\") converts the text \"25\" into an integer that can be added, giving 30.",
      "score = score + 5 reads the old value, adds 5, and stores the result back in the same variable.",
      "A variable keeps only the last value stored in it; the old value is replaced on update."
    ]
  },
  "commonMistakes": {
    "ar": [
      "كتابة true أو false بأحرف صغيرة بدل True وFalse.",
      "بدء اسم المتغير برقم مثل 1name، أو استخدام مسافة في الاسم.",
      "استخدام كلمة محجوزة كاسم متغير مثل print = 5 فيتعطل استخدام print بعدها.",
      "محاولة جمع نص مع رقم مثل \"5\" + 3 دون تحويل النص أولًا بـ int().",
      "الخلط بين = للتخزين و== للمقارنة الذي سنتعلمه في درس الشروط.",
      "افتراض أن type() تغير النوع؛ هي تعرض النوع فقط ولا تحوله."
    ],
    "en": [
      "Writing true or false in lowercase instead of True and False.",
      "Starting a variable name with a digit like 1name, or using a space in the name.",
      "Using a reserved word as a variable name like print = 5, which breaks print afterwards.",
      "Trying to add text to a number like \"5\" + 3 without converting the text first with int().",
      "Confusing = for assignment with == for comparison, which we learn in the conditions lesson.",
      "Assuming type() changes the type; it only displays it and converts nothing."
    ]
  },
  "exercise": {
    "ar": "أنشئ أربعة متغيرات: اسمك، وعمرك، وطولك بالمتر، وهل تحب البرمجة (True أو False). اطبع نوع كل متغير باستخدام type()، ثم حوّل عمرك إلى نص واطبعه مع جملة ترحيب في سطر واحد.",
    "en": "Create four variables: your name, your age, your height in meters, and whether you like programming (True or False). Print the type of each variable using type(), then convert your age to text and print it with a welcome sentence on one line."
  },
  "summary": {
    "ar": "المتغير اسم يشير إلى قيمة، والأنواع الأساسية هي int وfloat وstr وbool. نستخدم type() لمعرفة النوع، ودوال مثل int() وstr() للتحويل بين الأنواع عند الحاجة.",
    "en": "A variable is a name that points to a value, and the basic types are int, float, str, and bool. We use type() to check a type, and functions like int() and str() to convert between types when needed."
  }
},
"python-04": {
  "explanation": {
    "ar": "أي برنامج مفيد يتفاعل مع مستخدمه: يأخذ مدخلات (input) ويعرض مخرجات (output). الدالة print() التي نعرفها تملك خيارين مفيدين: sep يحدد الفاصل بين القيم (افتراضيًا مسافة)، وend يحدد ما يُطبع في نهاية السطر (افتراضيًا سطر جديد). ولدمج المتغيرات داخل النصوص بشكل مرتب نستخدم f-string: نضع حرف f قبل علامة الاقتباس ونكتب اسم المتغير بين أقواس معقوفة { } فيُستبدل بقيمته مباشرة. أما الدالة input() فتوقف البرنامج وتنتظر المستخدم ليكتب شيئًا ثم يضغط Enter، وترجع ما كتبه. نقطة مهمة جدًا: input() ترجع نصًا str دائمًا حتى لو كتب المستخدم أرقامًا، لذلك نحتاج int() أو float() لتحويل المدخل قبل استخدامه في عمليات حسابية.",
    "en": "Any useful program interacts with its user: it takes input and shows output. The print() function we know has two handy options: sep sets the separator between values (a space by default), and end sets what prints at the end of the line (a new line by default). To blend variables into text neatly we use f-strings: put the letter f before the quote and write the variable name inside curly braces { } and it is replaced by its value. The input() function pauses the program and waits for the user to type something and press Enter, then returns what they typed. A very important point: input() always returns a str, even if the user types digits, so we need int() or float() to convert the input before using it in calculations."
  },
  "code": """# التحكم في شكل الطباعة
print("Hello", "World")              # الفاصل الافتراضي مسافة
print("Hello", "World", sep="-")     # فاصل مخصص
print("Loading", end="...")          # بدون سطر جديد
print("Done")

# f-string لدمج المتغيرات داخل النص
name = "Malak"
age = 19
print(f"My name is {name} and I am {age}")
print(f"Next year I will be {age + 1}")

# الإدخال من المستخدم
user_name = input("What is your name? ")
print(f"Welcome, {user_name}!")

# input ترجع نصًا دائمًا، فنحوّله لرقم
birth_year = int(input("Your birth year? "))
print(f"You are about {2026 - birth_year} years old")""",
  "codeExplanation": {
    "ar": [
      "sep=\"-\" يجعل الفاصل بين القيم شرطة بدل المسافة الافتراضية، فيظهر Hello-World.",
      "end=\"...\" يمنع الانتقال لسطر جديد بعد الطباعة، فيلتصق السطر التالي بنفس السطر.",
      "حرف f قبل علامة الاقتباس يفعّل وضع f-string ويسمح بتضمين متغيرات داخل النص.",
      "داخل f-string يُستبدل {name} بقيمة المتغير، ويمكن كتابة تعبير كامل مثل {age + 1}.",
      "input() تعرض الرسالة التي بين قوسيها ثم تنتظر المستخدم وترجع ما كتبه.",
      "النص الذي ترجعه input() نخزنه في متغير لنستخدمه لاحقًا في البرنامج.",
      "int(input(...)) نمط شائع: نأخذ المدخل ونحوله لعدد صحيح في خطوة واحدة.",
      "بدون التحويل سيكون \"2007\" نصًا، والطرح من 2026 سيسبب خطأ TypeError."
    ],
    "en": [
      "sep=\"-\" makes the separator between values a dash instead of the default space, printing Hello-World.",
      "end=\"...\" prevents moving to a new line after printing, so the next print continues on the same line.",
      "The letter f before the quote enables f-string mode and lets you embed variables inside text.",
      "Inside an f-string, {name} is replaced by the variable's value, and you can write a full expression like {age + 1}.",
      "input() shows the message in its parentheses, waits for the user, and returns what they typed.",
      "We store the text returned by input() in a variable so we can use it later in the program.",
      "int(input(...)) is a common pattern: take the input and convert it to an integer in one step.",
      "Without conversion \"2007\" stays text, and subtracting it from 2026 raises a TypeError."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان حرف f قبل النص فتُطبع {name} حرفيًا بدل قيمة المتغير.",
      "استخدام مدخل input() في عملية حسابية دون تحويله بـ int() أو float().",
      "كتابة int(input()) على مدخل يحتوي حروفًا فيحدث خطأ ValueError.",
      "الخلط بين sep وend: الأول بين القيم، والثاني في نهاية السطر.",
      "نسيان الأقواس المعقوفة حول اسم المتغير داخل f-string.",
      "وضع علامات اقتباس من نفس النوع داخل النص وخارجه فينقطع النص."
    ],
    "en": [
      "Forgetting the f before the string, so {name} prints literally instead of the variable's value.",
      "Using input() in a calculation without converting it with int() or float().",
      "Applying int() to input containing letters, which raises a ValueError.",
      "Mixing up sep and end: the first goes between values, the second at the end of the line.",
      "Forgetting the curly braces around the variable name inside an f-string.",
      "Using the same quote type inside and outside the string, which cuts the string short."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامجًا يسأل المستخدم عن اسمه وسنة ميلاده، ثم يطبع جملة واحدة بصيغة f-string تقول: \"أهلًا يا (الاسم)، عمرك تقريبًا (العمر) سنة\". جرّب البرنامج بأكثر من اسم وتأكد أن الحساب صحيح.",
    "en": "Write a program that asks the user for their name and birth year, then prints one f-string sentence: \"Hello (name), you are about (age) years old\". Try the program with several names and make sure the calculation is correct."
  },
  "summary": {
    "ar": "print() تعرض المخرجات ومعها sep وend للتحكم في الشكل، وinput() تأخذ المدخلات وترجعها نصًا دائمًا. صيغة f-string هي الطريقة الأسهل لدمج المتغيرات والحسابات داخل النصوص.",
    "en": "print() shows output with sep and end to control its shape, and input() takes input and always returns it as text. The f-string is the easiest way to blend variables and calculations into text."
  }
},
"python-05": {
  "explanation": {
    "ar": "تدعم Python كل العمليات الحسابية المعتادة وبعضها برموز مميزة: الجمع + والطرح - والضرب * والقسمة / والأس ** (مثل 2 ** 3 يساوي 8). وهناك عمليتان تحتاجان انتباهًا: القسمة الصحيحة // ترجع الناتج بدون الكسر (9 // 2 يساوي 4)، وباقي القسمة % يرجع الباقي فقط (9 % 2 يساوي 1)، وهو مفيد جدًا لمعرفة هل الرقم زوجي أم فردي لأن أي رقم زوجي باقي قسمته على 2 يساوي صفرًا. تتبع العمليات ترتيب الأولويات الرياضية: الأقواس أولًا ثم الأس ثم الضرب والقسمة ثم الجمع والطرح. ولتحديث متغير بسرعة نستخدم الاختصارات المركبة مثل += و-= و*= بدل كتابة x = x + 5.",
    "en": "Python supports all the usual arithmetic operations plus a few with special symbols: addition +, subtraction -, multiplication *, division /, and exponent ** (2 ** 3 equals 8). Two operations need attention: floor division // returns the result without the fraction (9 // 2 is 4), and the modulo % returns only the remainder (9 % 2 is 1), which is very useful for checking if a number is even or odd because any even number has remainder 0 when divided by 2. Operations follow mathematical precedence: parentheses first, then exponents, then multiplication and division, then addition and subtraction. To update a variable quickly we use compound shortcuts like +=, -=, and *= instead of writing x = x + 5."
  },
  "code": """# العمليات الأساسية
print(7 + 3)     # 10
print(7 - 3)     # 4
print(7 * 3)     # 21
print(7 / 2)     # 3.5 قسمة عادية
print(7 // 2)    # 3 قسمة صحيحة بدون كسر
print(7 % 2)     # 1 باقي القسمة
print(2 ** 10)   # 1024 الأس

# ترتيب الأولويات
print(2 + 3 * 4)      # 14 وليس 20
print((2 + 3) * 4)    # 20 الأقواس أولًا

# هل الرقم زوجي؟
number = 42
print(number % 2)     # 0 يعني زوجي

# الاختصارات المركبة
score = 100
score += 20    # score = score + 20
score -= 5     # score = score - 5
score *= 2     # score = score * 2
print(score)   # 230""",
  "codeExplanation": {
    "ar": [
      "القسمة العادية / ترجع دائمًا float حتى لو كان الناتج عددًا صحيحًا مثل 10 / 2 تعطي 5.0.",
      "القسمة الصحيحة // تحذف الجزء العشري تمامًا دون تقريب، فـ 7 // 2 تعطي 3 وليس 3.5.",
      "باقي القسمة % يرجع ما يتبقى بعد القسمة، وهو أساس كثير من الخوارزميات البسيطة.",
      "الأس ** يرفع الرقم لقوة، و2 ** 10 تعني 2 مضروبة في نفسها عشر مرات.",
      "في 2 + 3 * 4 يُحسب الضرب أولًا لأن أولويته أعلى، والأقواس تغيّر هذا الترتيب.",
      "number % 2 == 0 هي الطريقة القياسية لفحص الأرقام الزوجية، وإذا كان الناتج 1 فالرقم فردي.",
      "score += 20 اختصار لـ score = score + 20، وتوجد نسخ مماثلة لكل العمليات.",
      "الاختصارات المركبة تقرأ القيمة الحالية وتعدلها وتخزنها في نفس المتغير."
    ],
    "en": [
      "Regular division / always returns a float even when the result is whole, like 10 / 2 giving 5.0.",
      "Floor division // drops the decimal part entirely without rounding, so 7 // 2 gives 3, not 3.5.",
      "The modulo % returns what is left after division, the basis of many simple algorithms.",
      "The exponent ** raises a number to a power; 2 ** 10 means 2 multiplied by itself ten times.",
      "In 2 + 3 * 4 the multiplication runs first because it has higher precedence, and parentheses change that order.",
      "number % 2 == 0 is the standard even-number check; if the result is 1, the number is odd.",
      "score += 20 is shorthand for score = score + 20, and similar shortcuts exist for every operation.",
      "Compound shortcuts read the current value, modify it, and store it back in the same variable."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام ^ للأس بدل **؛ الرمز ^ له معنى آخر في Python.",
      "توقع أن / ترجع عددًا صحيحًا؛ هي ترجع float دائمًا.",
      "الخلط بين // و/، فالأولى تحذف الكسر والثانية تبقيه.",
      "نسيان أن * تسبق + في الأولوية، فتُحسب 2 + 3 * 4 نتيجتها 14 وليس 20.",
      "كتابة =+ بدل +=؛ الأولى تعني تخزين رقم موجب وليست إضافة.",
      "القسمة على صفر، وهي تسبب خطأ ZeroDivisionError يوقف البرنامج."
    ],
    "en": [
      "Using ^ for exponents instead of **; the ^ symbol means something else in Python.",
      "Expecting / to return an integer; it always returns a float.",
      "Mixing up // and /: the first drops the fraction, the second keeps it.",
      "Forgetting that * outranks + in precedence, so 2 + 3 * 4 is 14, not 20.",
      "Writing =+ instead of +=; the first stores a positive number instead of adding.",
      "Dividing by zero, which raises a ZeroDivisionError that stops the program."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامجًا يخزن رقمًا في متغير، ثم يطبع: ضعف الرقم، ومربعه باستخدام **، وباقي قسمته على 3، وهل هو زوجي أم فردي باستخدام %. جرّب البرنامج مع 10 ثم مع 7 وقارن النتائج.",
    "en": "Write a program that stores a number in a variable, then prints: double the number, its square using **, its remainder when divided by 3, and whether it is even or odd using %. Run it with 10 and then with 7 and compare the results."
  },
  "summary": {
    "ar": "العمليات الحسابية في Python تشمل + و- و* و/ و// و% و** مع ترتيب أولويات رياضي واضح. الاختصارات المركبة مثل += تجعل تحديث المتغيرات أقصر وأوضح.",
    "en": "Python arithmetic includes +, -, *, /, //, %, and ** with clear mathematical precedence. Compound shortcuts like += make updating variables shorter and clearer."
  }
},
"python-06": {
  "explanation": {
    "ar": "النص (string) تسلسل من الحروف، وكل حرف له رقم موقع يسمى index يبدأ من صفر وليس واحد، فيكون أول حرف هو text[0]. ويمكن العد من النهاية بأرقام سالبة، فـ text[-1] هو آخر حرف. ولأخذ جزء من النص نستخدم التقطيع (slicing) بالصيغة text[start:end] التي ترجع الحروف من start حتى ما قبل end. الدالة len() ترجع عدد حروف النص. والنصوص في Python غير قابلة للتعديل (immutable): لا يمكن تغيير حرف داخلها، لكن يمكن إنشاء نص جديد معدل. وللنصوص دوال جاهزة كثيرة نستدعيها بنقطة بعد الاسم مثل text.upper() للتكبير وtext.strip() لإزالة المسافات الزائدة وtext.split() لتقسيم النص إلى قائمة كلمات.",
    "en": "A string is a sequence of characters, and each character has a position number called an index that starts at zero, not one, so the first character is text[0]. You can also count from the end with negative numbers, so text[-1] is the last character. To take part of a string we use slicing with the form text[start:end], which returns characters from start up to but not including end. The len() function returns the number of characters. Strings in Python are immutable: you cannot change a character inside them, but you can build a new modified string. Strings come with many built-in methods called with a dot after the name, like text.upper() to capitalize, text.strip() to remove extra spaces, and text.split() to break text into a list of words."
  },
  "code": """text = "I love Python programming"

print(len(text))        # 25 طول النص
print(text[0])          # I أول حرف
print(text[-1])         # g آخر حرف
print(text[7:13])       # Python تقطيع جزء

# دوال جاهزة على النصوص
print(text.upper())
print(text.lower())
print(text.replace("Python", "coding"))
print(text.find("love"))       # 2 موقع الكلمة
print(text.split())            # قائمة بالكلمات
print(text.count("o"))         # 3 عدد التكرارات

# تنظيف المسافات الزائدة
name = "  malak  "
print(name.strip())

# دمج قائمة كلمات في نص واحد
words = ["I", "love", "Python"]
print(" ".join(words))

# فحص بداية النص
print(text.startswith("I love"))   # True""",
  "codeExplanation": {
    "ar": [
      "len(text) ترجع 25 لأنها تعد كل شيء بما فيه المسافات بين الكلمات.",
      "text[0] يرجع أول حرف لأن الترقيم يبدأ من صفر، وهذا ثابت في معظم لغات البرمجة.",
      "text[-1] اختصار لآخر حرف دون معرفة طول النص.",
      "text[7:13] يأخذ الحروف من الموقع 7 إلى 12، فالموقع 13 غير مشمول في النتيجة.",
      "text.upper() يرجع نسخة مكبّرة من النص، والنص الأصلي لا يتغير لأن النصوص immutable.",
      "text.split() بدون وسطاء يقسم على المسافات ويرجع قائمة، وسنتعلم القوائم بالتفصيل لاحقًا.",
      "text.find(\"love\") يرجع موقع أول ظهور للكلمة، أو -1 إذا لم توجد.",
      "\" \".join(words) عكس split: يدمج عناصر القائمة في نص واحد تفصل بينها مسافة.",
      "name.strip() يزيل المسافات من الطرفين فقط ولا يمس المسافات داخل النص."
    ],
    "en": [
      "len(text) returns 25 because it counts everything including the spaces between words.",
      "text[0] returns the first character because indexing starts at zero, which is standard in most programming languages.",
      "text[-1] is a shortcut for the last character without knowing the string's length.",
      "text[7:13] takes characters from index 7 to 12; index 13 is not included in the result.",
      "text.upper() returns an uppercase copy; the original string never changes because strings are immutable.",
      "text.split() with no arguments splits on spaces and returns a list, which we study in detail later.",
      "text.find(\"love\") returns the position of the word's first occurrence, or -1 if it is absent.",
      "\" \".join(words) is the reverse of split: it merges the list's items into one string separated by spaces.",
      "name.strip() removes spaces from both ends only and leaves spaces inside the text untouched."
    ]
  },
  "commonMistakes": {
    "ar": [
      "افتراض أن أول حرف هو text[1]؛ الترقيم يبدأ من صفر.",
      "توقع أن text[7:13] تشمل الحرف رقم 13؛ نهاية المدى غير مشمولة.",
      "محاولة تغيير حرف داخل النص مباشرة مثل text[0] = \"i\"؛ النصوص غير قابلة للتعديل.",
      "نسيان أن دوال النصوص ترجع نصًا جديدًا؛ اكتب text = text.upper() لحفظ التغيير.",
      "الخلط بين find التي ترجع -1 عند عدم الوجود وindex التي تسبب خطأ.",
      "استخدام split() على نص مفصول بفواصل ثم توقع تقسيمه صحيحًا؛ مرّر split(\",\") للفواصل."
    ],
    "en": [
      "Assuming the first character is text[1]; indexing starts at zero.",
      "Expecting text[7:13] to include character 13; the end of the range is excluded.",
      "Trying to change a character directly like text[0] = \"i\"; strings are immutable.",
      "Forgetting that string methods return a new string; write text = text.upper() to keep the change.",
      "Mixing up find, which returns -1 when absent, with index, which raises an error.",
      "Calling split() on comma-separated text and expecting it to work; pass split(\",\") for commas."
    ]
  },
  "exercise": {
    "ar": "خزّن اسمك الكامل في متغير، ثم اطبع: عدد حروفه، وأول حرف وآخر حرف، والاسم الأول فقط باستخدام التقطيع أو split، والاسم كله بأحرف كبيرة. ثم استبدل اسمك الأول باسم آخر باستخدام replace واطبع النتيجة.",
    "en": "Store your full name in a variable, then print: its length, the first and last characters, only your first name using slicing or split, and the whole name in uppercase. Then replace your first name with another name using replace and print the result."
  },
  "summary": {
    "ar": "النص تسلسل حروف يبدأ ترقيمه من صفر، ونأخذ أجزاء منه بالتقطيع [start:end]. دوال النصوص مثل upper وsplit وstrip ترجع نصًا جديدًا دائمًا لأن النصوص غير قابلة للتعديل.",
    "en": "A string is a sequence of characters indexed from zero, and we take parts of it with slicing [start:end]. String methods like upper, split, and strip always return a new string because strings are immutable."
  }
},
"python-07": {
  "explanation": {
    "ar": "الجمل الشرطية تجعل البرنامج يتخذ قرارات: ينفذ كودًا معينًا فقط إذا تحقق شرط. تبدأ البنية بكلمة if متبوعة بشرط نتيجته True أو False، ثم نقطتين، ثم كتلة الكود المطلوب تنفيذها مزاحة أربع مسافات للداخل. هذه الإزاحة (indentation) ليست تجميلية في Python بل هي التي تحدد أي الأسطر تابعة للشرط. نستخدم elif لإضافة شرط آخر يُفحص فقط إذا فشل ما قبله، وelse لتغطية كل الحالات المتبقية. الشروط تُبنى بعوامل المقارنة == للمساواة و!= لعدم المساواة و< و> و<= و>=، ويمكن دمج أكثر من شرط بـ and (يجب تحقق الجميع) وor (يكفي تحقق واحد) وnot للنفي. انتبه للفرق الجوهري بين = للتخزين و== للمقارنة.",
    "en": "Conditional statements let a program make decisions: it runs certain code only when a condition holds. The structure starts with if followed by a condition that evaluates to True or False, then a colon, then a block of code indented four spaces. This indentation is not cosmetic in Python; it is what defines which lines belong to the condition. We use elif to add another condition checked only when the previous ones failed, and else to cover all remaining cases. Conditions are built with comparison operators == for equality, != for inequality, and <, >, <=, >=, and you can combine conditions with and (all must hold), or (one is enough), and not to negate. Watch the crucial difference between = for assignment and == for comparison."
  },
  "code": """age = 19

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

grade = 85

if grade >= 90:
    print("Excellent")
elif grade >= 75:
    print("Very good")
elif grade >= 50:
    print("Pass")
else:
    print("Fail")

# دمج الشروط
has_id = True
if age >= 18 and has_id:
    print("You can enter")

day = "Friday"
if day == "Friday" or day == "Saturday":
    print("Weekend!")

# الإزاحة تحدد تبعية السطر
if age >= 18:
    print("Inside if")
    print("Still inside")
print("Outside if, always runs")""",
  "codeExplanation": {
    "ar": [
      "if age >= 18: تفحص الشرط، وإذا كان True نُفذت الأسطر المزاحة تحته فقط.",
      "else لا تأخذ شرطًا أبدًا؛ تعمل تلقائيًا عندما تفشل كل الشروط السابقة.",
      "elif اختصار else if، وتُفحص شروطها بالترتيب ويتوقف الفحص عند أول شرط صحيح.",
      "في مثال الدرجات، 85 تحقق شرط >= 75 فيُطبع Very good ولا يُنظر في باقي الشروط.",
      "and تتطلب تحقق الشرطين معًا، وor يكفي فيها تحقق أحدهما.",
      "== تقارن قيمتين، بينما = تخزن قيمة في متغير؛ الخلط بينهما من أشهر أخطاء المبتدئين.",
      "السطر الأخير بلا إزاحة فهو خارج if تمامًا ويُنفذ دائمًا مهما كانت نتيجة الشرط.",
      "يمكن وضع if داخل if أخرى (تداخل) مع زيادة الإزاحة أربع مسافات إضافية لكل مستوى."
    ],
    "en": [
      "if age >= 18: checks the condition, and only when it is True do the indented lines under it run.",
      "else never takes a condition; it runs automatically when every previous condition failed.",
      "elif is short for else if; its conditions are checked in order and checking stops at the first true one.",
      "In the grades example, 85 satisfies >= 75, so Very good prints and the remaining conditions are skipped.",
      "and requires both conditions to hold, while or needs only one of them.",
      "== compares two values while = stores a value in a variable; mixing them up is one of the most common beginner mistakes.",
      "The last line has no indentation, so it is completely outside the if and always runs regardless of the condition.",
      "You can place an if inside another if (nesting) by adding four more spaces of indentation per level."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام = بدل == في الشرط فيحدث خطأ SyntaxError.",
      "نسيان النقطتين : في نهاية سطر if أو elif أو else.",
      "إزاحة غير متسقة (مسافتان هنا وأربع هناك) فيرفض المفسر الكود.",
      "خلط tabs مع مسافات في الإزاحة؛ التزم بأربع مسافات دائمًا.",
      "كتابة شرط بعد else وهي لا تقبل شرطًا.",
      "ترتيب الشروط عشوائيًا؛ ضع الأضيق أولًا لأن الفحص يتوقف عند أول شرط صحيح."
    ],
    "en": [
      "Using = instead of == in a condition, which raises a SyntaxError.",
      "Forgetting the colon : at the end of an if, elif, or else line.",
      "Inconsistent indentation (two spaces here, four there), which the interpreter rejects.",
      "Mixing tabs with spaces in indentation; always stick to four spaces.",
      "Writing a condition after else, which accepts none.",
      "Ordering conditions randomly; put the narrowest first because checking stops at the first true condition."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامجًا يأخذ درجة الطالب بـ input() ثم يطبع تقديره: ممتاز من 90، جيد جدًا من 75، جيد من 60، مقبول من 50، وراسب دون ذلك. جرّب البرنامج مع 95 و70 و45 وتأكد أن كل درجة تعطي التقدير الصحيح.",
    "en": "Write a program that takes a student's grade with input() then prints their rating: Excellent from 90, Very Good from 75, Good from 60, Pass from 50, and Fail below that. Test it with 95, 70, and 45 and make sure each grade gives the right rating."
  },
  "summary": {
    "ar": "if وelif وelse تجعل البرنامج يختار ما ينفذه بناءً على شروط نتيجتها True أو False. الإزاحة هي التي تحدد الكتلة التابعة لكل شرط، و== للمقارنة بينما = للتخزين.",
    "en": "if, elif, and else let a program choose what to run based on conditions that evaluate to True or False. Indentation defines which block belongs to each condition, and == compares while = assigns."
  }
}
}
