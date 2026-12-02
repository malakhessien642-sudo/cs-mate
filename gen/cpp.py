from tracklib import *
L = []
def add(*a): L.append(a)
add("مقدمة في C++","Introduction to C++",
"C++ لغة قوية وسريعة تُستخدم في الألعاب والأنظمة والتطبيقات التي تحتاج أداءً عاليًا. هي لغة مترجمة: تكتب الكود ثم يحوله المترجم (compiler) إلى برنامج تنفيذي. أي برنامج يبدأ من الدالة main.",
"C++ is a fast, powerful language used in games, operating systems and performance-critical software. It is compiled: you write code and a compiler turns it into an executable. Every program starts at the main function.",
'#include <iostream>\nusing namespace std;\n\nint main() {\n    cout << "Hello, World!" << endl;\n    cout << "Welcome to CS Mate" << endl;\n    return 0;\n}',
["include يستدعي مكتبة الإدخال والإخراج iostream.","main هي نقطة بداية البرنامج.","cout تطبع على الشاشة، وendl تنزل سطرًا جديدًا.","كل جملة تنتهي بفاصلة منقوطة ;"],
["#include brings in the iostream input/output library.","main is where the program starts.","cout prints to the screen and endl moves to a new line.","Every statement ends with a semicolon ;"],
["نسيان الفاصلة المنقوطة في آخر السطر.","كتابة Cout بدل cout؛ اللغة حساسة لحالة الأحرف.","نسيان using namespace std; أو كتابة std::cout بدونها."],
["Forgetting the semicolon at the end of a line.","Writing Cout instead of cout; the language is case-sensitive.","Forgetting using namespace std; or not writing std::cout."],
"اكتب برنامجًا يطبع اسمك في سطر وبلدك في سطر آخر.","Write a program that prints your name on one line and your country on another.",
"C++ لغة مترجمة وسريعة، والبرنامج يبدأ من main، وcout تطبع النتائج.","C++ is a fast compiled language; programs start at main and cout prints output.")
add("المتغيرات وأنواع البيانات","Variables and Data Types",
"المتغير مكان في الذاكرة له نوع واسم. أهم الأنواع: int للأعداد الصحيحة، double للأعداد العشرية، char للحرف الواحد، bool لصح أو خطأ، وstring للنصوص.",
"A variable is a named place in memory with a type. Main types: int for whole numbers, double for decimals, char for one character, bool for true/false, and string for text.",
'#include <iostream>\n#include <string>\nusing namespace std;\n\nint main() {\n    int age = 19;\n    double price = 9.99;\n    char grade = \'A\';\n    bool ok = true;\n    string name = "Malak";\n    cout << name << " " << age << " " << price << " " << grade << " " << ok << endl;\n    return 0;\n}',
["int للأعداد الصحيحة وdouble للكسور.","char يُكتب بين علامتي اقتباس مفردة.","string يحتاج مكتبة string ويُكتب بين اقتباس مزدوج.","bool تُطبع 1 للصح و0 للخطأ."],
["int holds whole numbers and double holds fractions.","char uses single quotes.","string needs the string library and uses double quotes.","bool prints as 1 for true and 0 for false."],
["استخدام int لرقم عشري فيُحذف الكسر.","الخلط بين علامة الاقتباس المفردة والمزدوجة.","استخدام متغير قبل تعريفه."],
["Using int for a decimal, which drops the fraction.","Mixing single and double quotes.","Using a variable before declaring it."],
"عرّف متغيرات لاسمك وعمرك وطولك ثم اطبعها.","Declare variables for your name, age and height, then print them.",
"لكل متغير نوع، واختيار النوع الصحيح يحفظ دقة البيانات.","Every variable has a type, and picking the right one keeps data accurate.")
add("الإدخال من المستخدم","Reading User Input",
"cin تقرأ قيمة من لوحة المفاتيح بعامل الاستخراج >>. لقراءة سطر كامل فيه مسافات استخدم getline.",
"cin reads a value from the keyboard with the >> operator. To read a full line with spaces use getline.",
'#include <iostream>\n#include <string>\nusing namespace std;\n\nint main() {\n    string name;\n    int age;\n    cout << "Your name: ";\n    getline(cin, name);\n    cout << "Your age: ";\n    cin >> age;\n    cout << "Hi " << name << ", next year you will be " << age + 1 << endl;\n    return 0;\n}',
["getline تقرأ السطر كاملًا بما فيه المسافات.","cin >> age تقرأ رقمًا.","يمكن إجراء حساب مباشرة داخل cout."],
["getline reads the whole line including spaces.","cin >> age reads a number.","You can calculate directly inside cout."],
["استخدام cin >> لقراءة اسم فيه مسافة فيقرأ الكلمة الأولى فقط.","عكس اتجاه العاملين << و>>.","خلط cin >> مع getline بدون تنظيف السطر."],
["Using cin >> for a name with spaces, which reads only the first word.","Swapping the << and >> operators.","Mixing cin >> and getline without clearing the leftover newline."],
"اطلب من المستخدم رقمين واطبع مجموعهما.","Ask the user for two numbers and print their sum.",
"cin للإدخال وcout للإخراج، وgetline للنصوص الطويلة.","cin is for input, cout for output, and getline for long text.")
add("العوامل","Operators",
"العوامل الحسابية: + - * / %. عوامل المقارنة: == != < > <= >=. العوامل المنطقية: && (و) || (أو) ! (ليس). قسمة عددين صحيحين تعطي عددًا صحيحًا.",
"Arithmetic operators: + - * / %. Comparison: == != < > <= >=. Logical: && (and) || (or) ! (not). Dividing two integers gives an integer.",
'#include <iostream>\nusing namespace std;\n\nint main() {\n    int a = 17, b = 5;\n    cout << a / b << endl;\n    cout << a % b << endl;\n    cout << (double)a / b << endl;\n    cout << (a > b && b > 0) << endl;\n    a += 3;\n    a++;\n    cout << a << endl;\n    return 0;\n}',
["17 / 5 تعطي 3 لأن القسمة صحيحة.","% يعطي باقي القسمة.","التحويل (double) يجعل القسمة عشرية.","+= و++ طرق مختصرة للزيادة."],
["17 / 5 gives 3 because it is integer division.","% gives the remainder.","The (double) cast makes the division decimal.","+= and ++ are shortcuts for increasing."],
["كتابة = بدل == في المقارنة.","توقع نتيجة عشرية من قسمة عددين صحيحين.","القسمة على صفر."],
["Writing = instead of == in a comparison.","Expecting a decimal from dividing two integers.","Dividing by zero."],
"احسب متوسط ثلاثة أرقام صحيحة واطبعه بكسوره.","Compute the average of three integers and print it with decimals.",
"العوامل الحسابية والمنطقية أساس أي حساب، وانتبه لقسمة الأعداد الصحيحة.","Arithmetic and logical operators power every calculation; watch integer division.")
add("الشروط if و else","Conditions: if and else",
"الشرط يجعل البرنامج يتخذ قرارًا. if تنفذ الكود إذا تحقق الشرط، وelse إذا لم يتحقق، وelse if لشرط إضافي.",
"Conditions let a program make decisions. if runs code when the condition is true, else when it is not, and else if adds another test.",
'#include <iostream>\nusing namespace std;\n\nint main() {\n    int score = 78;\n    if (score >= 90) {\n        cout << "Excellent" << endl;\n    } else if (score >= 70) {\n        cout << "Good" << endl;\n    } else {\n        cout << "Try again" << endl;\n    }\n    return 0;\n}',
["الشروط تُفحص بالترتيب من الأعلى.","أول شرط صحيح فقط هو الذي ينفذ.","الأقواس المعقوفة تحدد كتلة الكود."],
["Conditions are checked from the top down.","Only the first true branch runs.","Curly braces mark the code block."],
["وضع فاصلة منقوطة بعد if مباشرة.","استخدام = داخل الشرط.","ترتيب الشروط بشكل خاطئ."],
["Putting a semicolon right after if.","Using = inside the condition.","Ordering conditions wrongly."],
"اقرأ درجة حرارة واطبع: حار، معتدل، أو بارد.","Read a temperature and print: hot, mild, or cold.",
"if وelse if وelse تحدد المسار الذي يسلكه البرنامج.","if, else if and else choose the path the program takes.")
add("جملة switch","The switch Statement",
"switch تقارن متغيرًا بعدة قيم ثابتة وهي أوضح من كثرة else if. تحتاج break في نهاية كل حالة وإلا تكمل التنفيذ للحالة التالية.",
"switch compares one variable against several fixed values and is cleaner than many else ifs. Each case needs a break or execution falls through to the next.",
'#include <iostream>\nusing namespace std;\n\nint main() {\n    int day = 3;\n    switch (day) {\n        case 1: cout << "Mon" << endl; break;\n        case 2: cout << "Tue" << endl; break;\n        case 3: cout << "Wed" << endl; break;\n        default: cout << "Other" << endl;\n    }\n    return 0;\n}',
["case لكل قيمة محتملة.","break توقف التنفيذ بعد الحالة.","default للحالة التي لا تطابق أي قيمة."],
["case handles each possible value.","break stops execution after the case.","default handles any value that matches nothing."],
["نسيان break فتنفذ حالات إضافية.","استخدام switch مع نصوص string مباشرة؛ غير مسموح.","تكرار نفس قيمة case."],
["Forgetting break so extra cases run.","Using switch directly on a string; not allowed.","Repeating the same case value."],
"اكتب آلة حاسبة بسيطة تستخدم switch على العملية + - * /.","Build a simple calculator that uses switch on the operator + - * /.",
"switch مناسبة لمقارنة قيمة واحدة بعدة خيارات ثابتة.","switch fits comparing one value against many fixed options.")
add("الحلقات التكرارية","Loops",
"for مناسبة عندما نعرف عدد التكرارات، وwhile عندما نكرر حتى يتحقق شرط، وdo while تنفذ مرة واحدة على الأقل. break توقف الحلقة وcontinue تتخطى التكرار الحالي.",
"for suits a known number of repeats, while repeats until a condition fails, and do while runs at least once. break stops the loop and continue skips the current round.",
'#include <iostream>\nusing namespace std;\n\nint main() {\n    for (int i = 1; i <= 5; i++) {\n        cout << i << " ";\n    }\n    cout << endl;\n    int n = 10;\n    while (n > 0) {\n        n -= 3;\n    }\n    cout << n << endl;\n    return 0;\n}',
["for فيها بداية وشرط وزيادة.","while تفحص الشرط قبل كل تكرار.","n -= 3 تنقص القيمة بمقدار 3."],
["for has a start, a condition and a step.","while checks the condition before each round.","n -= 3 decreases the value by 3."],
["حلقة لا نهائية لأن الشرط لا يتغير أبدًا.","خطأ بمقدار واحد مثل < بدل <=.","فاصلة منقوطة بعد for تلغي الجسم."],
["An infinite loop because the condition never changes.","Off-by-one errors such as < instead of <=.","A semicolon after for that empties the body."],
"اطبع جدول الضرب لرقم يختاره المستخدم.","Print the multiplication table for a number the user picks.",
"الحلقات تكرر الكود، واختيار النوع المناسب يجعل الكود أوضح.","Loops repeat code; the right kind makes the code clearer.")
add("الدوال","Functions",
"الدالة كتلة كود لها اسم تُستدعى عند الحاجة. تحدد نوع القيمة المرجعة والمعاملات. void تعني أنها لا ترجع شيئًا. يجب تعريف الدالة قبل استدعائها أو إعلانها مسبقًا.",
"A function is a named block of code you can call when needed. It declares a return type and parameters. void means it returns nothing. A function must be defined or declared before it is called.",
'#include <iostream>\nusing namespace std;\n\nint square(int x) {\n    return x * x;\n}\n\nvoid greet(string name) {\n    cout << "Hello " << name << endl;\n}\n\nint main() {\n    greet("Malak");\n    cout << square(7) << endl;\n    return 0;\n}',
["square ترجع int وتأخذ معاملًا واحدًا.","greet من نوع void لا ترجع شيئًا.","الاستدعاء بكتابة الاسم مع الأقواس."],
["square returns an int and takes one parameter.","greet is void and returns nothing.","Call a function by writing its name with parentheses."],
["استدعاء دالة قبل تعريفها.","نسيان return في دالة ترجع قيمة.","تمرير عدد معاملات خاطئ."],
["Calling a function before defining it.","Forgetting return in a value-returning function.","Passing the wrong number of arguments."],
"اكتب دالة max2 ترجع الأكبر بين عددين.","Write a function max2 that returns the larger of two numbers.",
"الدوال تقسم البرنامج لأجزاء صغيرة قابلة لإعادة الاستخدام.","Functions split a program into small reusable parts.")
add("المصفوفات","Arrays",
"المصفوفة تخزن عدة قيم من نفس النوع بحجم ثابت. الفهرس يبدأ من 0 وآخر عنصر فهرسه الحجم ناقص واحد.",
"An array stores several values of one type with a fixed size. Indexes start at 0 and the last index is size minus one.",
'#include <iostream>\nusing namespace std;\n\nint main() {\n    int nums[5] = {4, 8, 15, 16, 23};\n    int sum = 0;\n    for (int i = 0; i < 5; i++) {\n        sum += nums[i];\n    }\n    cout << "Sum: " << sum << endl;\n    cout << "First: " << nums[0] << endl;\n    return 0;\n}',
["الحجم 5 يُحدد عند التعريف.","nums[0] هو أول عنصر.","الحلقة تمر على كل العناصر وتجمعها."],
["The size 5 is fixed at declaration.","nums[0] is the first element.","The loop visits every element and adds it up."],
["الوصول لفهرس خارج الحدود ينتج سلوكًا غير متوقع.","الاعتقاد أن الفهرس يبدأ من 1.","محاولة تغيير حجم المصفوفة."],
["Accessing an out-of-range index causes undefined behavior.","Thinking indexes start at 1.","Trying to resize an array."],
"اقرأ 5 أرقام من المستخدم واطبع أكبر رقم.","Read 5 numbers from the user and print the largest.",
"المصفوفة تجمع قيمًا متشابهة بحجم ثابت وفهرس يبدأ من الصفر.","An array groups similar values with a fixed size and zero-based indexes.")
add("النصوص string","Strings",
"نوع string يتعامل مع النصوص بسهولة. له دوال مثل length وsubstr وfind وappend، ويمكن دمج النصوص بعامل +.",
"The string type makes text easy. It has methods such as length, substr, find and append, and strings can be joined with +.",
'#include <iostream>\n#include <string>\nusing namespace std;\n\nint main() {\n    string s = "CS Mate";\n    cout << s.length() << endl;\n    cout << s.substr(0, 2) << endl;\n    cout << s.find("Mate") << endl;\n    s += " Rocks";\n    cout << s << endl;\n    return 0;\n}',
["length تعطي عدد الحروف.","substr(0, 2) تأخذ حرفين من البداية.","find ترجع موضع النص المطلوب.","+= يضيف نصًا في النهاية."],
["length gives the number of characters.","substr(0, 2) takes two characters from the start.","find returns the position of the searched text.","+= appends text at the end."],
["الاعتقاد أن find ترجع true أو false.","طلب substr بموضع خارج النص.","مقارنة النصوص بعلامة = بدل ==."],
["Thinking find returns true or false.","Calling substr with a position outside the text.","Comparing strings with = instead of ==."],
"اكتب برنامجًا يعكس نصًا يدخله المستخدم.","Write a program that reverses text entered by the user.",
"string يوفر دوال جاهزة للتعامل مع النصوص.","string provides ready-made methods for working with text.")
add("المتجهات vector","Vectors",
"vector مصفوفة ديناميكية يتغير حجمها. تضيف عنصرًا بـ push_back وتعرف الحجم بـ size ويمكن المرور عليها بحلقة range-based.",
"A vector is a dynamic array that can grow. Add with push_back, get the count with size, and loop with a range-based for.",
'#include <iostream>\n#include <vector>\nusing namespace std;\n\nint main() {\n    vector<int> v = {3, 1, 2};\n    v.push_back(10);\n    for (int x : v) {\n        cout << x << " ";\n    }\n    cout << endl << "Size: " << v.size() << endl;\n    return 0;\n}',
["vector<int> يحمل أعدادًا صحيحة.","push_back يضيف في النهاية.","for (int x : v) يمر على كل العناصر."],
["vector<int> holds integers.","push_back adds at the end.","for (int x : v) visits every element."],
["نسيان include <vector>.","استخدام v[i] بفهرس خارج الحجم.","نسيان نوع العناصر بين <>."],
["Forgetting include <vector>.","Using v[i] with an index beyond the size.","Forgetting the element type inside <>."],
"خزّن درجات طلاب في vector واحسب متوسطها.","Store student grades in a vector and compute their average.",
"vector بديل مرن للمصفوفات ويكبر عند الحاجة.","vector is a flexible array replacement that grows as needed.")
add("المؤشرات","Pointers",
"المؤشر متغير يخزن عنوان متغير آخر في الذاكرة. & يعطي العنوان، و* تصل للقيمة المخزنة في العنوان. المؤشر الفارغ nullptr لا يشير لشيء.",
"A pointer is a variable that stores the memory address of another variable. & gives the address and * reads the value at an address. nullptr points to nothing.",
'#include <iostream>\nusing namespace std;\n\nint main() {\n    int x = 10;\n    int* p = &x;\n    cout << p << endl;\n    cout << *p << endl;\n    *p = 25;\n    cout << x << endl;\n    return 0;\n}',
["p يخزن عنوان x.","*p يقرأ القيمة عند هذا العنوان.","تغيير *p يغير x نفسه."],
["p stores the address of x.","*p reads the value at that address.","Changing *p changes x itself."],
["استخدام مؤشر لم يُهيّأ.","الخلط بين p و*p.","الوصول عبر nullptr فيحدث انهيار."],
["Using an uninitialized pointer.","Mixing up p and *p.","Dereferencing nullptr, which crashes."],
"اكتب دالة تبدل قيمتي متغيرين باستخدام المؤشرات.","Write a function that swaps two variables using pointers.",
"المؤشرات تعطي وصولًا مباشرًا للذاكرة وتحتاج حذرًا.","Pointers give direct memory access and need care.")
add("المراجع","References",
"المرجع اسم بديل لمتغير موجود ويُعرّف بعلامة &. يُستخدم كثيرًا في الدوال لتعديل المتغير الأصلي أو لتفادي نسخ البيانات الكبيرة.",
"A reference is another name for an existing variable, declared with &. It is often used in functions to change the original variable or to avoid copying large data.",
'#include <iostream>\nusing namespace std;\n\nvoid addOne(int& n) {\n    n++;\n}\n\nint main() {\n    int a = 5;\n    addOne(a);\n    cout << a << endl;\n    int& r = a;\n    r = 100;\n    cout << a << endl;\n    return 0;\n}',
["int& n يعني أن n هو نفس المتغير الممرر.","بعد addOne قيمة a صارت 6.","r مجرد اسم آخر لـ a."],
["int& n means n is the very variable that was passed.","After addOne, a became 6.","r is just another name for a."],
["نسيان & فتُعدّل نسخة فقط.","محاولة جعل المرجع يشير لمتغير آخر لاحقًا.","ترك المرجع بدون تهيئة."],
["Forgetting & so only a copy changes.","Trying to rebind a reference later.","Leaving a reference uninitialized."],
"اكتب دالة swapRef تبدل قيمتين باستخدام المراجع.","Write swapRef that swaps two values using references.",
"المراجع أبسط وأكثر أمانًا من المؤشرات لتمرير المتغيرات.","References are simpler and safer than pointers for passing variables.")
add("البنى struct","Structs",
"struct يجمع عدة متغيرات مختلفة الأنواع تحت اسم واحد، مثل بيانات طالب: اسم وعمر ودرجة. تصل لكل حقل بالنقطة.",
"A struct groups variables of different types under one name, like a student: name, age and grade. Access each field with a dot.",
'#include <iostream>\n#include <string>\nusing namespace std;\n\nstruct Student {\n    string name;\n    int age;\n    double grade;\n};\n\nint main() {\n    Student s = {"Malak", 19, 92.5};\n    cout << s.name << " " << s.age << " " << s.grade << endl;\n    s.grade = 95;\n    cout << s.grade << endl;\n    return 0;\n}',
["struct يعرّف نوعًا جديدًا.","الحقول تُملأ بالترتيب.","s.grade تصل لحقل الدرجة."],
["struct defines a new type.","Fields are filled in order.","s.grade accesses the grade field."],
["نسيان الفاصلة المنقوطة بعد قوس struct.","ترتيب قيم التهيئة بشكل خاطئ.","نسيان النقطة عند الوصول للحقل."],
["Forgetting the semicolon after the struct brace.","Wrong order of initial values.","Forgetting the dot when accessing a field."],
"عرّف struct لكتاب بعنوان وسعر واطبع كتابين.","Define a struct for a book with title and price and print two books.",
"struct يجمع بيانات مرتبطة في كيان واحد.","A struct bundles related data into one entity.")
add("الأصناف class","Classes",
"class مثل struct لكن يضيف دوالًا داخله ويتحكم في الوصول. public متاح للجميع وprivate داخلي فقط. هذا أساس البرمجة الكائنية.",
"A class is like a struct but also holds functions and controls access. public is open to everyone and private is internal only. This is the base of object-oriented programming.",
'#include <iostream>\nusing namespace std;\n\nclass Account {\nprivate:\n    double balance = 0;\npublic:\n    void deposit(double x) { if (x > 0) balance += x; }\n    double getBalance() { return balance; }\n};\n\nint main() {\n    Account a;\n    a.deposit(100);\n    cout << a.getBalance() << endl;\n    return 0;\n}',
["balance مخفي ولا يعدل إلا عبر الدوال.","deposit تتحقق من الشرط قبل التعديل.","a كائن (object) من الصنف Account."],
["balance is hidden and changes only through methods.","deposit checks the rule before changing it.","a is an object of the class Account."],
["محاولة الوصول لعضو private من الخارج.","نسيان الفاصلة المنقوطة بعد class.","وضع كل شيء public."],
["Accessing a private member from outside.","Forgetting the semicolon after the class.","Making everything public."],
"أضف دالة withdraw ترفض السحب الأكبر من الرصيد.","Add a withdraw method that rejects amounts larger than the balance.",
"الصنف يجمع البيانات والدوال ويحمي الداخل بالتغليف.","A class combines data and functions and protects its inside through encapsulation.")
add("المُنشئات","Constructors",
"المُنشئ (constructor) دالة خاصة بنفس اسم الصنف تعمل تلقائيًا عند إنشاء الكائن لتهيئة قيمه. والمهدِّم (destructor) يعمل عند انتهاء الكائن.",
"A constructor is a special function with the class name that runs automatically when an object is created to set its values. A destructor runs when the object ends.",
'#include <iostream>\n#include <string>\nusing namespace std;\n\nclass Person {\npublic:\n    string name;\n    int age;\n    Person(string n, int a) : name(n), age(a) {}\n    void show() { cout << name << " (" << age << ")" << endl; }\n};\n\nint main() {\n    Person p("Malak", 19);\n    p.show();\n    return 0;\n}',
["المُنشئ بدون نوع إرجاع.","قائمة التهيئة بعد النقطتين تضع القيم مباشرة.","Person p(...) ينشئ الكائن ويستدعي المُنشئ."],
["A constructor has no return type.","The initializer list after the colon sets values directly.","Person p(...) creates the object and calls the constructor."],
["كتابة نوع إرجاع للمُنشئ.","إنشاء كائن بعدد معاملات لا يطابق أي مُنشئ.","نسيان تهيئة الأعضاء."],
["Writing a return type on a constructor.","Creating an object with arguments that match no constructor.","Forgetting to initialize members."],
"أنشئ صنف Rectangle له مُنشئ وطول وعرض ودالة area.","Create a Rectangle class with a constructor, width, height and an area method.",
"المُنشئ يضمن أن كل كائن يبدأ بقيم صحيحة.","A constructor guarantees every object starts with valid values.")
add("الوراثة","Inheritance",
"الوراثة تجعل صنفًا جديدًا يأخذ خصائص ودوال صنف موجود، فنعيد استخدام الكود. الصنف الابن يضيف أو يعدّل على الأب.",
"Inheritance lets a new class take the members and methods of an existing class so code is reused. The child adds to or changes the parent.",
'#include <iostream>\nusing namespace std;\n\nclass Animal {\npublic:\n    void eat() { cout << "eating" << endl; }\n};\n\nclass Dog : public Animal {\npublic:\n    void bark() { cout << "woof" << endl; }\n};\n\nint main() {\n    Dog d;\n    d.eat();\n    d.bark();\n    return 0;\n}',
["Dog : public Animal تعني أن Dog يرث من Animal.","Dog يستطيع استدعاء eat الموروثة.","bark خاصة بـ Dog فقط."],
["Dog : public Animal means Dog inherits from Animal.","Dog can call the inherited eat.","bark belongs to Dog only."],
["نسيان كلمة public في الوراثة.","وراثة بدون علاقة منطقية (هل هو نوع من؟).","الاعتماد على private في الأب ثم محاولة الوصول لها."],
["Forgetting public in the inheritance line.","Inheriting without a real is-a relationship.","Trying to reach the parent's private members."],
"أنشئ صنف Shape وورّث منه Circle وSquare.","Create a Shape class and derive Circle and Square from it.",
"الوراثة تعيد استخدام الكود وتبني علاقة هو-نوع-من.","Inheritance reuses code and models an is-a relationship.")
add("تعدد الأشكال","Polymorphism",
"باستخدام دوال virtual يستدعي البرنامج النسخة الصحيحة حسب النوع الفعلي للكائن وقت التشغيل، حتى لو استخدمنا مؤشرًا من نوع الأب.",
"With virtual functions the program calls the right version based on the object's real type at run time, even through a pointer of the parent type.",
'#include <iostream>\nusing namespace std;\n\nclass Shape {\npublic:\n    virtual void draw() { cout << "shape" << endl; }\n    virtual ~Shape() {}\n};\n\nclass Circle : public Shape {\npublic:\n    void draw() override { cout << "circle" << endl; }\n};\n\nint main() {\n    Shape* s = new Circle();\n    s->draw();\n    delete s;\n    return 0;\n}',
["virtual تسمح بإعادة تعريف الدالة في الابن.","override تتأكد أننا نعدل دالة فعلًا موجودة.","s من نوع Shape* لكنه يشير لـ Circle فتظهر circle.","delete يحرر الذاكرة."],
["virtual allows the child to redefine the function.","override checks you are really overriding something.","s is Shape* but points to a Circle, so circle prints.","delete frees the memory."],
["نسيان virtual فتُستدعى نسخة الأب.","نسيان المهدِّم virtual في الصنف الأب.","نسيان delete بعد new."],
["Forgetting virtual so the parent version runs.","Forgetting a virtual destructor in the parent.","Forgetting delete after new."],
"اجعل Square يعيد تعريف draw وجرّب مصفوفة مؤشرات Shape.","Make Square override draw and try an array of Shape pointers.",
"virtual تمكّن تعدد الأشكال: نفس الاستدعاء بسلوك حسب النوع.","virtual enables polymorphism: one call, behavior by actual type.")
add("القوالب templates","Templates",
"القالب يسمح بكتابة دالة أو صنف مرة واحدة تعمل مع أي نوع بيانات. المترجم ينشئ النسخة المناسبة لكل نوع تلقائيًا.",
"A template lets you write a function or class once that works with any type. The compiler builds the right version for each type automatically.",
'#include <iostream>\nusing namespace std;\n\ntemplate <typename T>\nT biggest(T a, T b) {\n    return (a > b) ? a : b;\n}\n\nint main() {\n    cout << biggest(3, 9) << endl;\n    cout << biggest(2.5, 1.5) << endl;\n    cout << biggest(string("a"), string("b")) << endl;\n    return 0;\n}',
["T نوع عام يُحدد عند الاستخدام.","نفس الدالة عملت مع int وdouble وstring.","العامل ?: اختصار لشرط if else."],
["T is a generic type chosen at use.","The same function worked for int, double and string.","The ?: operator is a short if/else."],
["تمرير نوعين مختلفين لنفس T.","استخدام عامل غير مدعوم من النوع.","رسائل أخطاء طويلة تخيف المبتدئ؛ اقرأ أول سطر."],
["Passing two different types for the same T.","Using an operator the type does not support.","Long error messages can scare beginners; read the first line."],
"اكتب قالب swapValues يبدل قيمتين من أي نوع.","Write a swapValues template that swaps two values of any type.",
"القوالب تمنع تكرار الكود لأنواع مختلفة.","Templates avoid repeating code for different types.")
add("خوارزميات STL وخرائط map","STL Algorithms and map",
"مكتبة STL تقدم خوارزميات جاهزة مثل sort وfind وcount، وحاويات مثل map التي تخزن أزواج مفتاح وقيمة.",
"The STL provides ready algorithms such as sort, find and count, and containers such as map that store key-value pairs.",
'#include <iostream>\n#include <vector>\n#include <algorithm>\n#include <map>\n#include <string>\nusing namespace std;\n\nint main() {\n    vector<int> v = {5, 2, 9, 1};\n    sort(v.begin(), v.end());\n    for (int x : v) cout << x << " ";\n    cout << endl;\n    map<string, int> ages;\n    ages["Malak"] = 19;\n    ages["Sara"] = 21;\n    cout << ages["Sara"] << endl;\n    return 0;\n}',
["sort ترتب من begin إلى end تصاعديًا.","map<string,int> يربط نصًا برقم.","ages[\"Sara\"] يجلب القيمة بالمفتاح."],
["sort orders from begin to end ascending.","map<string,int> links text to a number.","ages[\"Sara\"] fetches the value by key."],
["نسيان include <algorithm> أو <map>.","استخدام مفتاح غير موجود فيُنشأ بقيمة صفر.","تمرير مدى خاطئ لـ sort."],
["Forgetting include <algorithm> or <map>.","Reading a missing key creates it with value zero.","Passing the wrong range to sort."],
"عدّ تكرار كل كلمة في جملة باستخدام map.","Count how often each word appears in a sentence using map.",
"STL توفر أدوات جاهزة تختصر وقتًا كبيرًا.","The STL gives ready tools that save a lot of time.")
Q = []
def q(a,e,o,k): Q.append((a,e,o,k))
q("أي دالة يبدأ منها تنفيذ برنامج C++؟","Which function does a C++ program start from?",["start","main","run","init"],1)
q("أي نوع يخزن عددًا عشريًا؟","Which type stores a decimal number?",["int","char","double","bool"],2)
q("ما ناتج 17 / 5 بالأعداد الصحيحة؟","What is 17 / 5 with integers?",["3","3.4","4","2"],0)
q("ما ناتج 17 % 5؟","What is 17 % 5?",["3","2","1","5"],1)
q("أي أداة تقرأ من لوحة المفاتيح؟","Which object reads from the keyboard?",["cout","cin","print","read"],1)
q("ما الذي يقرأ سطرًا كاملًا بمسافاته؟","What reads a whole line with spaces?",["cin >>","getline","scanf","read"],1)
q("ماذا يحدث إذا نسيت break في case؟","What happens if you forget break in a case?",["خطأ ترجمة","تكمل الحالة التالية","يتوقف البرنامج","لا شيء"],1)
q("أي حلقة تنفذ مرة واحدة على الأقل؟","Which loop runs at least once?",["for","while","do while","foreach"],2)
q("ما فهرس أول عنصر في المصفوفة؟","What is the index of the first array element?",["1","0","-1","depends"],1)
q("أي دالة ترجع عدد حروف string؟","Which method returns the length of a string?",["size2","length","count","len"],1)
q("كيف تضيف عنصرًا لنهاية vector؟","How do you add an element to the end of a vector?",["add","insert_end","push_back","append"],2)
q("ماذا يعطي العامل & أمام متغير؟","What does & in front of a variable give?",["قيمته","عنوانه","حجمه","نوعه"],1)
q("ما معنى nullptr؟","What does nullptr mean?",["مؤشر صفري رقمي","مؤشر لا يشير لشيء","مصفوفة فارغة","نص فارغ"],1)
q("ما فائدة تمرير معامل بالمرجع int& ؟","What is the use of passing a parameter as int& ?",["تسريع الترجمة","تعديل المتغير الأصلي","حذف المتغير","جعله ثابتًا"],1)
q("كيف تصل لحقل داخل struct؟","How do you access a field inside a struct?",["s->x فقط","s.x","s::x","s[x]"],1)
q("ما معنى private داخل class؟","What does private mean inside a class?",["متاح للجميع","متاح داخل الصنف فقط","للقراءة فقط","محذوف"],1)
q("ما اسم دالة تعمل تلقائيًا عند إنشاء كائن؟","What runs automatically when an object is created?",["destructor","constructor","main","template"],1)
q("ما الكلمة المستخدمة لتفعيل تعدد الأشكال في الأب؟","Which keyword enables polymorphism in the parent?",["static","virtual","final","inline"],1)
q("ما الكلمة المستخدمة لتعريف دالة عامة لأي نوع؟","Which keyword defines a function generic over types?",["generic","template","typename فقط","any"],1)
q("أي دالة STL ترتب عناصر vector؟","Which STL function sorts a vector?",["order","arrange","sort","rank"],2)
cpp_lessons = build_lessons("cpp", L)
cpp_exam = build_exam(Q)
course = {"id":"cpp","name":{"ar":"C++","en":"C++"},"category":"programming","icon":"C+","color":"#00599c","level":{"ar":"مبتدئ إلى متقدم","en":"Beginner to Advanced"},"description":{"ar":"من الأساسيات إلى المؤشرات والبرمجة الكائنية والقوالب بلغة سريعة وقوية.","en":"From basics to pointers, object-oriented programming and templates in a fast, powerful language."},"lessons":20}
video = {"ar":"أساسيات البرمجة بلغة C++ (Elzero Web School، أسامة الزيرو)","en":"Fundamentals of Programming with C++ (Elzero Web School, Osama Elzero)","channel":"Elzero Web School","url":"https://www.youtube.com/playlist?list=PLDoPjvoNmBAwy-rS6WKudwVeb_x63EzgS"}
merge("cpp", course, cpp_lessons, cpp_exam, video)
