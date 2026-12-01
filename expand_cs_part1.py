# -*- coding: utf-8 -*-
# Expanded content for C# lessons 1-10 (lessons 1-4 already expanded: empty dicts keep them)
UPDATES = [
{},
{},
{},
{},
{
  "explanation": {
    "ar": "البرنامج الذكي يتخذ قرارات: إن تحقق شرط نفّذ كودًا، وإلا نفّذ غيره. أداة ذلك الأولى هي if: تفحص شرطًا منطقيًا نتيجته true أو false، فإن كان true نُفّذ ما بداخل الأقواس المعقوفة. وelse تحمل البديل عند فشل الشرط، وelse if تسلسل شروطًا متعددة يفحصها بالترتيب ويتوقف عند أول شرط صحيح. الشروط تُبنى بمعاملات المقارنة (== و!= و> و<) وتُركّب بالمعاملات المنطقية: && يعني \"و\" (يشترط تحقق الطرفين معًا)، و|| يعني \"أو\" (يكفي تحقق أحدهما)، و! للنفي. وعند مقارنة متغير واحد بقيم كثيرة، تكون switch أوضح وأنظف من سلسلة else if طويلة: كل case قيمة محتملة تنتهي بـ break، وdefault للحالة التي لا تطابق شيئًا.",
    "en": "A smart program makes decisions: if a condition holds, run this code; otherwise run something else. The first tool is if: it tests a Boolean condition whose result is true or false, and runs the braces' body only when true. else carries the alternative when the condition fails, and else if chains multiple conditions checked in order, stopping at the first true one. Conditions are built with comparison operators (==, !=, >, <) and composed with logical operators: && means \"and\" (both sides must hold), || means \"or\" (one side suffices), and ! negates. When comparing one variable against many values, switch is clearer and cleaner than a long else-if chain: each case is a possible value ending with break, and default handles whatever matches nothing."
  },
  "code": """int grade = 85;

if (grade >= 90)
{
    Console.WriteLine(\"ممتاز\");
}
else if (grade >= 75)
{
    Console.WriteLine(\"جيد جدًا\");
}
else if (grade >= 50)
{
    Console.WriteLine(\"ناجح\");
}
else
{
    Console.WriteLine(\"راسب\");
}

// تركيب الشروط
int age = 20;
bool hasID = true;
if (age >= 18 && hasID)
{
    Console.WriteLine(\"مسموح بالدخول\");
}

// switch للقيم الكثيرة
int day = 3;
switch (day)
{
    case 1:
        Console.WriteLine(\"السبت\");
        break;
    case 2:
        Console.WriteLine(\"الأحد\");
        break;
    case 3:
        Console.WriteLine(\"الاثنين\");
        break;
    default:
        Console.WriteLine(\"يوم آخر\");
        break;
}""",
  "codeExplanation": {
    "ar": [
      "الشرط grade >= 90 يُقيَّم أولًا؛ إن كان true يتخطى البرنامج كل الفروع الباقية.",
      "else if تُفحص بالترتيب، لذا رتّب الشروط من الأضيق للأوسع.",
      "else الأخيرة بلا شرط: تلتقط كل ما لم تلتقطه الشروط السابقة.",
      "&& تتطلب تحقق الشرطين معًا: السن 18 فأكثر ووجود بطاقة هوية.",
      "كل case في switch تنتهي بـ break وإلا استمر التنفيذ في الحالة التالية.",
      "default تعمل مثل else الأخيرة: تنفذ عندما لا تطابق أي case."
    ],
    "en": [
      "The condition grade >= 90 is evaluated first; when true, the program skips every remaining branch.",
      "else if branches are checked in order, so arrange conditions from narrowest to widest.",
      "The final else has no condition: it catches whatever the previous conditions missed.",
      "&& requires both conditions together: age 18 or more plus having an ID.",
      "Each case in a switch ends with break, otherwise execution falls into the next case.",
      "default works like the final else: it runs when no case matches."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استخدام = (تعيين) بدل == (مقارنة) داخل الشرط.",
      "نسيان break في switch فتتسلل الحالات إلى بعضها.",
      "ترتيب الشروط خطأ: الشرط الأوسع قبل الأضيق فيلتهم كل شيء.",
      "شروط متداخلة بلا أقواس معقوفة فيتبع else سطرًا واحدًا فقط.",
      "كتابة a == b == c ظنًا أنها تقارن الثلاثة؛ قارن كل زوج على حدة بـ &&."
    ],
    "en": [
      "Using = (assignment) instead of == (comparison) inside a condition.",
      "Forgetting break in a switch, so cases bleed into each other.",
      "Wrong condition order: the widest before the narrowest, swallowing everything.",
      "Nested conditions without braces, so else binds to a single line only.",
      "Writing a == b == c expecting it to compare all three; compare each pair separately with &&."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامج حاسبة درجات: اقرأ درجة الطالب من المستخدم، واطبع التقدير (ممتاز 90+، جيد جدًا 75+، جيد 60+، مقبول 50+، راسب أقل). ثم أضف شرطًا إضافيًا: إن كانت الدرجة أكبر من 100 أو أصغر من 0 اطبع \"درجة غير صالحة\".",
    "en": "Write a grade calculator: read the student's score from the user and print the rating (excellent 90+, very good 75+, good 60+, pass 50+, fail below). Then add a guard: if the score is over 100 or under 0, print \"invalid score\"."
  },
  "summary": {
    "ar": "if وelse if وelse تفرّع التنفيذ حسب شروط منطقية تُبنى بالمقارنة وتُركّب بـ && و|| و!. وswitch بديل أنيق عند مقارنة متغير واحد بقيم كثيرة، بشرط break بعد كل case.",
    "en": "if, else if, and else branch execution on Boolean conditions built with comparisons and composed with &&, ||, and !. switch is an elegant alternative when comparing one variable against many values, provided each case ends with break."
  }
},
{
  "explanation": {
    "ar": "الحلقات تنفذ الكود مرات دون تكرار كتابته. حلقة for الأنسب عندما تعرف عدد التكرارات مسبقًا: ثلاثة أجزاء بين قوسين مفصولة بفواصل منقوطة: التهيئة (int i = 0) تعمل مرة واحدة، والشرط (i < 10) يُفحص قبل كل دورة، والتحديث (i++) بعد كل دورة. حلقة while تكرر ما دام الشرط متحققًا وهي الأنسب عندما لا تعرف عدد المرات مسبقًا: كرر حتى يدخل المستخدم قيمة صالحة مثلًا. وdo-while مثلها لكنها تنفذ الجسم مرة واحدة على الأقل قبل فحص الشرط. وداخل أي حلقة: break يخرج منها فورًا، وcontinue يتخطى بقية الدورة الحالية وينتقل للتالية. احذر الحلقة اللانهائية: إن لم يتغير شيء يقرب الشرط من false فلن تتوقف أبدًا.",
    "en": "Loops run code repeatedly without rewriting it. The for loop fits best when you know the iteration count in advance: three parts inside parentheses separated by semicolons: initialization (int i = 0) runs once, the condition (i < 10) is checked before each round, and the update (i++) runs after each round. The while loop repeats as long as its condition holds and fits when the count is unknown beforehand: repeat until the user enters a valid value, say. do-while is similar but runs the body at least once before checking the condition. Inside any loop: break exits it immediately, and continue skips the rest of the current round for the next. Beware the infinite loop: if nothing moves the condition toward false, it never stops."
  },
  "code": """// for: عدد معلوم من التكرارات
for (int i = 1; i <= 5; i++)
{
    Console.WriteLine(\"الدورة رقم \" + i);
}

// while: كرر حتى يتحقق هدف
int total = 0;
int number = 1;
while (number <= 100)
{
    total += number;
    number++;
}
Console.WriteLine(\"المجموع: \" + total);

// do-while: نفّذ مرة على الأقل
string answer;
do
{
    Console.WriteLine(\"هل تريد المتابعة؟ (نعم/لا)\");
    answer = Console.ReadLine();
} while (answer != \"لا\");

// break و continue
for (int i = 1; i <= 10; i++)
{
    if (i % 2 == 0) continue;  // تخطَّ الزوجي
    if (i > 7) break;          // توقف بعد 7
    Console.WriteLine(i);      // 1, 3, 5, 7
}""",
  "codeExplanation": {
    "ar": [
      "int i = 1 تحدد البداية، i <= 5 حد الاستمرار، i++ خطوة كل دورة.",
      "المتغير i معلن داخل for فلا يوجد خارجها، وهذا نطاق نظيف.",
      "while تفحص الشرط أولًا: إن كان false من البداية لن ينفذ الجسم إطلاقًا.",
      "do-while تضمن تنفيذ الجسم مرة قبل أول فحص، مثالية لقوائم الاختيار وطلبات الإدخال.",
      "total += number اختصار لـ total = total + number.",
      "continue يقفز للدورة التالية مباشرة دون تنفيذ ما بعده في الجسم.",
      "break يكسر الحلقة كلها، وهنا توقفنا قبل تجاوز 7 رغم أن الشرط يسمح بالمزيد."
    ],
    "en": [
      "int i = 1 sets the start, i <= 5 the continuation bound, i++ each round's step.",
      "The variable i is declared inside the for, so it does not exist outside: clean scope.",
      "while checks first: if the condition is false from the start, the body never runs.",
      "do-while guarantees the body runs once before the first check, ideal for menus and input prompts.",
      "total += number is shorthand for total = total + number.",
      "continue jumps straight to the next round without running the rest of the body.",
      "break shatters the whole loop; here we stopped before passing 7 though the condition allowed more."
    ]
  },
  "commonMistakes": {
    "ar": [
      "حلقة لانهائية لنسيان تحديث المتغير داخل while.",
      "خطأ الخطوة الواحدة: i < 10 تعطي 10 دورات (0 إلى 9) لا 9.",
      "استخدام = بدل == في شرط الحلقة فيتغير المتغير بدل مقارنته.",
      "فاصلة منقوطة بعد قوس for مباشرة فتصبح الحلقة فارغة والجسم منفصلًا.",
      "break داخل حلقات متداخلة يكسر أقرب حلقة فقط، لا كلها."
    ],
    "en": [
      "An infinite loop from forgetting to update the variable inside a while.",
      "The off-by-one error: i < 10 gives 10 rounds (0 to 9), not 9.",
      "Using = instead of == in the loop condition, changing the variable instead of comparing it.",
      "A semicolon right after the for parentheses, making the loop empty and the body detached.",
      "break in nested loops breaks only the nearest loop, not all of them."
    ]
  },
  "exercise": {
    "ar": "اكتب ثلاث حلقات: الأولى for تطبع جدول ضرب 7 من 1 إلى 10، والثانية while تجمع الأرقام من 1 حتى يتجاوز المجموع 500 وتطبع عند أي رقم توقفت، والثالثة do-while تعرض قائمة خيارات (1: تحية، 2: وداع، 0: خروج) حتى يختار المستخدم 0.",
    "en": "Write three loops: a for printing the 7 times table from 1 to 10, a while summing numbers from 1 until the total exceeds 500, printing where it stopped, and a do-while showing a menu (1: greet, 2: farewell, 0: exit) until the user picks 0."
  },
  "summary": {
    "ar": "for للعدد المعلوم، وwhile للتكرار المشروط، وdo-while لتنفيذ مضمون أول مرة. break يخرج من الحلقة وcontinue يتخطى الدورة، وتأكد دائمًا أن الشرط يسير نحو false.",
    "en": "for is for known counts, while for conditional repetition, and do-while for a guaranteed first run. break exits the loop and continue skips the round; always make sure the condition heads toward false."
  }
},
{
  "explanation": {
    "ar": "المصفوفة (Array) صف ثابت الطول من عناصر النوع نفسه تخزنها في أماكن متجاورة وتصل إليها برقم المكان (الفهرس). الإعلان يحدد النوع ثم قوسين مربعين: int[] numbers، والإنشاء بالحجم new int[5] أو بالقيم مباشرة new int[] {1, 2, 3} أو بصيغة مختصرة {1, 2, 3}. الفهرسة تبدأ من صفر: أول عنصر numbers[0] وآخرها numbers[numbers.Length - 1]، وLength خاصية تعطي عدد العناصر. تجاوز الحدود خطأ شائع قاتل: طلب numbers[5] من مصفوفة حجمها 5 يرمي استثناء ويوقف البرنامج. المصفوفات ممتازة للبيانات الثابتة العدد كأيام الأسبوع ودرجات مادة واحدة؛ فإن احتجت إضافة وحذفًا متكررًا فالقائمة List أريح.",
    "en": "An array is a fixed-length row of same-type elements stored adjacently and reached by position number (the index). Declaration sets the type then square brackets: int[] numbers; creation is by size new int[5] or by values directly new int[] {1, 2, 3} or the short form {1, 2, 3}. Indexing starts at zero: the first element is numbers[0] and the last is numbers[numbers.Length - 1], with Length a property giving the element count. Going out of bounds is a common fatal error: asking for numbers[5] from a size-5 array throws an exception and stops the program. Arrays excel at fixed-count data like weekdays and one subject's grades; when you need frequent adding and removing, a List is more comfortable."
  },
  "code": """// إنشاء بطرق مختلفة
int[] grades = new int[5];              // خمس خانات صفرية
int[] scores = new int[] {90, 80, 70};
string[] days = {\"السبت\", \"الأحد\", \"الاثنين\"};

// تعبئة وقراءة
grades[0] = 85;
grades[1] = 92;
Console.WriteLine(grades[0]);           // 85
Console.WriteLine(grades.Length);       // 5

// المرور على كل العناصر
int total = 0;
for (int i = 0; i < scores.Length; i++)
{
    total += scores[i];
    Console.WriteLine($\"العنصر {i}: {scores[i]}\");
}
double avg = (double)total / scores.Length;
Console.WriteLine(\"المتوسط: \" + avg);

// البحث عن قيمة
int target = 80;
int foundAt = -1;
for (int i = 0; i < scores.Length; i++)
{
    if (scores[i] == target) { foundAt = i; break; }
}
Console.WriteLine(foundAt);             // 1""",
  "codeExplanation": {
    "ar": [
      "new int[5] تحجز 5 خانات كلها بالقيمة الافتراضية للنوع: صفر للأرقام.",
      "الإنشاء بالقيم يحدد الحجم تلقائيًا من عدد العناصر المعطاة.",
      "grades[0] = 85 تعيين، وgrades[0] في الطباعة قراءة، وكلاهما بنفس الصيغة.",
      "Length خاصية مدمجة تعطي العدد، فلا تحفظ الحجم في متغير منفصل.",
      "المرور النمطي: من 0 إلى Length - 1 بخطوة واحدة.",
      "(double)total تحويل صريح لضمان قسمة عشرية لا صحيحة.",
      "foundAt = -1 إشارة متفق عليها لـ \"لم أجد\"، وتتحقق منها بعد الحلقة."
    ],
    "en": [
      "new int[5] reserves 5 slots, all at the type's default: zero for numbers.",
      "Creating with values sets the size automatically from the given element count.",
      "grades[0] = 85 is assignment, and grades[0] in printing is reading; same syntax.",
      "Length is a built-in property giving the count, so do not track size in a separate variable.",
      "The standard traversal: from 0 to Length - 1, one step at a time.",
      "(double)total is an explicit cast ensuring decimal division, not integer.",
      "foundAt = -1 is an agreed \"not found\" signal you check after the loop."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الوصول لـ numbers[numbers.Length] متناسيًا أن الفهرسة من صفر.",
      "الخلط بين الحجم 5 وآخر فهرس صالح 4.",
      "مصفوفة غير مهيأة: أعلنتها ولم تنشئها بـ new فيرمى استثناء null.",
      "محاولة تغيير الحجم بعد الإنشاء؛ المصفوفة ثابتة الطول.",
      "حلقة بحد ثابت i < 5 بدل i < arr.Length فتنكسر عند تغيير الحجم."
    ],
    "en": [
      "Reaching numbers[numbers.Length], forgetting indexing starts at zero.",
      "Mixing up size 5 with the last valid index 4.",
      "An uninitialized array: declared but never created with new, so a null exception is thrown.",
      "Trying to change the size after creation; arrays are fixed-length.",
      "A loop hardcoded to i < 5 instead of i < arr.Length, breaking when the size changes."
    ]
  },
  "exercise": {
    "ar": "أنشئ مصفوفة بدرجات 8 طلاب، واحسب واطبع: المجموع، المتوسط، أعلى درجة، أدنى درجة، وعدد الناجحين (50 فأكثر). ثم ابحث عن درجة 77 واطبع فهرسها أو \"غير موجودة\".",
    "en": "Create an array of 8 students' grades, then compute and print: the sum, the average, the highest grade, the lowest grade, and the pass count (50 or more). Then search for grade 77 and print its index or \"not found\"."
  },
  "summary": {
    "ar": "المصفوفة تخزن عناصر من نوع واحد بطول ثابت، فهرستها من صفر إلى Length-1. أنشئها بالحجم أو بالقيم، وامشِ عليها بـ for من 0 إلى Length، واحذر تجاوز الحدود.",
    "en": "An array stores same-type elements at a fixed length, indexed from zero to Length-1. Create it by size or by values, walk it with a for from 0 to Length, and beware going out of bounds."
  }
},
{
  "explanation": {
    "ar": "الدالة (Method) كتلة كود لها اسم تنفذ مهمة محددة عندما تستدعيها، فتكتب المنطق مرة وتستخدمه ألف مرة. تعريفها يحدد نوع الإرجاع والاسم والمعاملات: static int Add(int a, int b). المعاملات مداخل الدالة، والقيمة التي تعيدها بكلمة return هي مخرجها. الدوال التي لا تعيد شيئًا نوعها void. الاستدعاء بسيط: اكتب الاسم ومرّر القيم بالترتيب نفسه. فوائد الدوال ثلاث: منع التكرار، وتنظيم البرنامج لوحدات صغيرة مفهومة، وسهولة الاختبار والإصلاح لأن الخطأ محصور في مكان واحد. القاعدة الذهبية: إذا كتبت نفس الأسطر مرتين فحوّلها دالة، واجعل كل دالة تفعل شيئًا واحدًا يدل عليه اسمها.",
    "en": "A method is a named block of code that performs a specific task when called, so you write the logic once and use it a thousand times. Its definition sets the return type, name, and parameters: static int Add(int a, int b). Parameters are the method's inputs, and the value it sends back with return is its output. Methods returning nothing have type void. Calling is simple: write the name and pass values in the same order. Methods bring three benefits: no repetition, a program organized into small understandable units, and easy testing and fixing since an error is confined to one place. The golden rule: if you write the same lines twice, make them a method, and let each method do one thing its name declares."
  },
  "code": """static void Greet(string name)
{
    Console.WriteLine($\"أهلًا {name}!\");
}

static int Add(int a, int b)
{
    return a + b;
}

static double Average(int x, int y, int z)
{
    return (x + y + z) / 3.0;
}

static bool IsPassing(int grade)
{
    return grade >= 50;
}

static void Main()
{
    Greet(\"ملك\");
    int sum = Add(10, 20);
    Console.WriteLine(\"المجموع: \" + sum);
    Console.WriteLine(\"المتوسط: \" + Average(80, 90, 100));
    if (IsPassing(65))
        Console.WriteLine(\"ناجح\");
}""",
  "codeExplanation": {
    "ar": [
      "void تعني \"لا تعيد قيمة\"؛ مهمتها التنفيذ فقط كالطباعة.",
      "int Add تعني الدالة تعيد رقمًا صحيحًا، وreturn هي لحظة الإرجاع والخروج.",
      "المعاملات a وb متغيرات محلية تستقبل القيم المرسلة عند الاستدعاء.",
      "return ينهي الدالة فورًا: أي كود بعده في نفس المسار لن ينفذ.",
      "Add(10, 20) ترسل 10 لـ a و20 لـ b بالترتيب، والنتيجة تخزن في sum.",
      "قسمة على 3.0 (عدد عشري) لضمان نتيجة عشرية لا صحيحة مقطوعة.",
      "Main هي نقطة انطلاق البرنامج، وكل دالة أخرى تعمل فقط حين تستدعى."
    ],
    "en": [
      "void means \"returns nothing\"; its job is execution only, like printing.",
      "int Add means the method returns an integer, and return is the moment of returning and exiting.",
      "Parameters a and b are local variables receiving the values sent at call time.",
      "return ends the method immediately: any code after it on that path never runs.",
      "Add(10, 20) sends 10 to a and 20 to b in order, with the result stored in sum.",
      "Dividing by 3.0 (a decimal) guarantees a decimal result, not a truncated integer one.",
      "Main is the program's entry point; every other method runs only when called."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان return في دالة نوعها غير void فيرفض المترجم الترجمة.",
      "ترتيب المعاملات خطأ عند الاستدعاء فتصل القيم للمتغيرات الخاطئة.",
      "تعريف دالة داخل دالة أخرى؛ التعريف يكون على مستوى الكلاس.",
      "دالة ضخمة تفعل عشرة أشياء؛ قسّمها لدوال صغيرة بأسماء واضحة.",
      "محاولة استخدام متغير معرف داخل دالة من خارجها؛ نطاقه محصور فيها."
    ],
    "en": [
      "Forgetting return in a non-void method, so the compiler refuses to compile.",
      "Wrong parameter order at the call, sending values to the wrong variables.",
      "Defining a method inside another method; definitions live at class level.",
      "A huge method doing ten things; split it into small, clearly named methods.",
      "Trying to use a variable defined inside a method from outside it; its scope is confined."
    ]
  },
  "exercise": {
    "ar": "اكتب أربع دوال: Max(int a, int b) تعيد الأكبر، IsEven(int n) تعيد true للزوجي، Repeat(string text, int times) تطبع النص بعدد المرات، وFullName(string first, string last) تعيد الاسم كاملًا. استدعِ كل واحدة مرتين بقيم مختلفة من Main.",
    "en": "Write four methods: Max(int a, int b) returning the larger, IsEven(int n) returning true for even, Repeat(string text, int times) printing text that many times, and FullName(string first, string last) returning the full name. Call each one twice with different values from Main."
  },
  "summary": {
    "ar": "الدالة وحدة كود معاد استخدامها: تعريفها بنوع إرجاع واسم ومعاملات، وتعيد قيمتها بـ return أو تكون void بلا إرجاع. دالة صغيرة لمهمة واحدة باسم واضح هي علامة الكود النظيف.",
    "en": "A method is a reusable code unit: defined with a return type, name, and parameters, returning its value with return or being void with no return. A small method doing one task under a clear name is the mark of clean code."
  }
},
{
  "explanation": {
    "ar": "النص string سلسلة أحرف، وفي C# كائن غني بالدوال الجاهزة. أهم خاصية Length لعدد الأحرف. وللبحث والفحص: Contains للتحقق من وجود نص داخل آخر، وStartsWith وEndsWith للبداية والنهاية، وIndexOf لموضع أول ظهور (أو -1 عند الغياب). وللتحويل: ToUpper وToLower لحالة الأحرف، وTrim لإزالة المسافات من الطرفين، وReplace للاستبدال، وSubstring لاقتطاع جزء. وللتقسيم Split تحول النص لمصفوفة حسب فاصل، وعكسها string.Join للدمج. وبناء النصوص بالحشو $\"مرحبا {name}\" أوضح من الوصل بـ +. وتذكر: النصوص في C# غير قابلة للتعديل (immutable)، فكل دالة تعيد نسخة جديدة ولا تغير الأصل؛ يجب استقبال النتيجة في متغير.",
    "en": "A string is a sequence of characters, and in C# an object rich with ready methods. The key property is Length for the character count. For searching and checking: Contains verifies one text exists inside another, StartsWith and EndsWith test the start and end, and IndexOf finds the first occurrence's position (or -1 when absent). For transforming: ToUpper and ToLower for letter case, Trim removes edge whitespace, Replace substitutes, and Substring cuts a portion. Split breaks text into an array by a separator, and its opposite string.Join merges. Building text with interpolation $\"hello {name}\" reads better than + concatenation. Remember: strings in C# are immutable, so every method returns a new copy without changing the original; you must capture the result in a variable."
  },
  "code": """string name = \"  Malak Hussein  \";
Console.WriteLine(name.Length);          // 18 مع المسافات

string clean = name.Trim();
Console.WriteLine(clean);                // \"Malak Hussein\"
Console.WriteLine(clean.ToUpper());      // \"MALAK HUSSEIN\"
Console.WriteLine(clean.Contains(\"Hus\"));  // True
Console.WriteLine(clean.StartsWith(\"Mal\")); // True
Console.WriteLine(clean.IndexOf(\"Hussein\")); // 6

// الاقتطاع والاستبدال
string first = clean.Substring(0, 5);    // \"Malak\"
string masked = clean.Replace(\"Hussein\", \"H.\");

// التقسيم والدمج
string data = \"أحمد,سارة,عمر,ليلى\";
string[] names = data.Split(',');
Console.WriteLine(names[2]);             // عمر
string joined = string.Join(\" | \", names);

// الحشو النصي
int age = 19;
Console.WriteLine($\"الاسم: {first}، العمر: {age}\");""",
  "codeExplanation": {
    "ar": [
      "Length تحسب كل شيء بما فيه المسافات، لذا Trim أولًا عند استقبال إدخال المستخدم.",
      "Trim تعيد نسخة نظيفة؛ الأصل name بقي كما هو لأن النصوص immutable.",
      "IndexOf تعيد فهرس أول ظهور بدءًا من صفر، و-1 إن لم تجد شيئًا.",
      "Substring(0, 5) تبدأ من الفهرس 0 وتأخذ 5 أحرف: البداية ثم العدد.",
      "Split(',') تقطع عند كل فاصلة وتعيد مصفوفة نصوص.",
      "string.Join دالة ثابتة على النوع string نفسه، الفاصل أولًا ثم المصفوفة.",
      "$\"\" مع {name} حشو نصي: أسرع قراءة وكتابة من الوصل بـ +."
    ],
    "en": [
      "Length counts everything including spaces, so Trim first when taking user input.",
      "Trim returns a clean copy; the original name stays as is because strings are immutable.",
      "IndexOf returns the first occurrence's index from zero, and -1 when nothing is found.",
      "Substring(0, 5) starts at index 0 and takes 5 characters: start then count.",
      "Split(',') cuts at each comma and returns a string array.",
      "string.Join is a static method on the string type itself: separator first, then the array.",
      "$\"\" with {name} is interpolation: faster to read and write than + concatenation."
    ]
  },
  "commonMistakes": {
    "ar": [
      "استدعاء name.ToUpper() دون استقبال النتيجة فيظن المبتدئ أن name تغير.",
      "نسيان Trim قبل مقارنة إدخال المستخدم فتفشل المقارنة بسبب مسافة زائدة.",
      "Substring بطول يتجاوز نهاية النص فيرمى استثناء.",
      "مقارنة نصوص باعتبار الحالة: \"Malak\" لا تساوي \"malak\" إلا بتجاهل الحالة.",
      "وصل نصوص كثيرة في حلقة بـ +؛ للكميات الكبيرة استخدم StringBuilder."
    ],
    "en": [
      "Calling name.ToUpper() without capturing the result, so the beginner thinks name changed.",
      "Skipping Trim before comparing user input, so the comparison fails over a stray space.",
      "A Substring length running past the text's end, throwing an exception.",
      "Comparing text case-sensitively: \"Malak\" does not equal \"malak\" unless case is ignored.",
      "Concatenating many strings in a loop with +; for big volumes use StringBuilder."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامجًا يستقبل بريدًا إلكترونيًا من المستخدم ثم: ينظفه بـ Trim وToLower، يتحقق أنه Contains علامة @ ونقطة بعدها، يستخرج اسم المستخدم (ما قبل @) بـ Substring وIndexOf، ويطبع رسالة ترحيب بالحشو النصي.",
    "en": "Write a program taking an email from the user, then: clean it with Trim and ToLower, check it Contains an @ with a dot after it, extract the username (before @) with Substring and IndexOf, and print a welcome message with interpolation."
  },
  "summary": {
    "ar": "النص كائن بدوال جاهزة: Length للعدد، Contains وIndexOf للبحث، Trim وReplace وSubstring للتشكيل، Split وJoin للتقسيم والدمج. النصوص immutable فاستقبل النتيجة دائمًا في متغير.",
    "en": "A string is an object with ready methods: Length counts, Contains and IndexOf search, Trim, Replace, and Substring reshape, Split and Join divide and merge. Strings are immutable, so always capture the result in a variable."
  }
},
{
  "explanation": {
    "ar": "القائمة List<T> مصفوفة مرنة تنمو وتنكمش أثناء التشغيل، وهي الاختيار اليومي في C#. تعريفها يحتاج using System.Collections.Generic أعلى الملف، ونوع العناصر بين قوسي الزاوية: List<int> numbers أو List<string> names. الإضافة بـ Add في النهاية وInsert في موضع محدد، والحذف بـ Remove (أول تطابق للقيمة) أو RemoveAt (بالفهرس) أو RemoveAll (بشرط). الوصول بالفهرس كالمصفوفة تمامًا، وCount بديل Length. وللفحص: Contains لوجود قيمة، وIndexOf لموضعها، وClear لإفراغ القائمة كلها. اختر List عندما لا تعرف العدد مسبقًا أو تحتاج إضافة وحذفًا متكررين، واترك Array للبيانات الثابتة العدد.",
    "en": "List<T> is a flexible array that grows and shrinks at runtime, and it is the everyday choice in C#. Declaring it needs using System.Collections.Generic at the file's top, with the element type in angle brackets: List<int> numbers or List<string> names. Add appends at the end and Insert places at a specific position; removal is by Remove (first value match), RemoveAt (by index), or RemoveAll (by condition). Index access works exactly like arrays, with Count replacing Length. For checking: Contains tests a value's presence, IndexOf finds its position, and Clear empties the whole list. Pick List when the count is unknown in advance or you need frequent adding and removing, and leave Array for fixed-count data."
  },
  "code": """using System.Collections.Generic;

List<string> tasks = new List<string>();

// إضافة
tasks.Add(\"مذاكرة الرياضيات\");
tasks.Add(\"قراءة 20 صفحة\");
tasks.Add(\"التمرين\");
tasks.Insert(0, \"الأهم أولًا\");   // في البداية

// قراءة وتعديل
Console.WriteLine(tasks[1]);        // مذاكرة الرياضيات
tasks[1] = \"مذاكرة الفيزياء\";
Console.WriteLine(tasks.Count);     // 4

// فحص وحذف
if (tasks.Contains(\"التمرين\"))
{
    tasks.Remove(\"التمرين\");       // بالقيمة
}
tasks.RemoveAt(0);                  // بالفهرس

// المرور
for (int i = 0; i < tasks.Count; i++)
{
    Console.WriteLine($\"{i + 1}. {tasks[i]}\");
}

// حذف بشرط
List<int> nums = new List<int> {1, 2, 3, 4, 5, 6};
nums.RemoveAll(n => n % 2 == 0);    // حذف الزوجي
Console.WriteLine(string.Join(\", \", nums)); // 1, 3, 5""",
  "codeExplanation": {
    "ar": [
      "List<string> قائمة نصوص؛ النوع بين < > يمنع إدخال نوع آخر بالخطأ.",
      "Add تضيف في النهاية وCount يزيد واحدًا تلقائيًا.",
      "Insert(0, item) تدفع العناصر الحالية خانة للخلف وتضع الجديد في المقدمة.",
      "Remove تحذف أول تطابق للقيمة وتعيد true إن وجدته وfalse إن لم تجده.",
      "RemoveAt(0) تحذف بالموقع وتسحب الباقي خطوة للأمام.",
      "RemoveAll مع n => n % 2 == 0 تعبير lambda: شرط يطبق على كل عنصر n.",
      "المرور بنفس منطق المصفوفة مع استبدال Length بـ Count."
    ],
    "en": [
      "List<string> is a text list; the type inside < > blocks wrong-type inserts.",
      "Add appends at the end and Count grows by one automatically.",
      "Insert(0, item) pushes existing elements one slot back and puts the new one first.",
      "Remove deletes the first value match, returning true when found and false otherwise.",
      "RemoveAt(0) deletes by position and pulls the rest one step forward.",
      "RemoveAll with n => n % 2 == 0 is a lambda expression: a condition applied to every element n.",
      "Traversal follows the same array logic with Count replacing Length."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان using System.Collections.Generic فيظهر خطأ أن List غير معروفة.",
      "الحذف أثناء المرور بـ for تصاعديًا فيتخطى الفحص عناصر؛ امشِ عكسيًا أو استخدم RemoveAll.",
      "الخلط بين Remove (بالقيمة) وRemoveAt (بالفهرس).",
      "الوصول لـ list[0] في قائمة فارغة فيرمى استثناء.",
      "توقع أن Remove تحذف كل التطابقات؛ هي تحذف الأول فقط."
    ],
    "en": [
      "Forgetting using System.Collections.Generic, so List appears unknown.",
      "Removing while walking forward with a for, skipping elements; walk backward or use RemoveAll.",
      "Mixing up Remove (by value) with RemoveAt (by index).",
      "Reaching list[0] on an empty list, throwing an exception.",
      "Expecting Remove to delete all matches; it deletes only the first."
    ]
  },
  "exercise": {
    "ar": "ابنِ مدير مهام: قائمة تبدأ فارغة، أضف إليها 5 مهام، أدرج مهمة عاجلة في المقدمة، اعرضها مرقمة، احذف مهمة بالقيمة وأخرى بالفهرس، ثم اعرض العدد المتبقي ورسالة \"لا مهام\" إن أصبحت فارغة.",
    "en": "Build a task manager: start with an empty list, add 5 tasks, insert an urgent task at the front, display them numbered, remove one task by value and another by index, then show the remaining count and a \"no tasks\" message if it became empty."
  },
  "summary": {
    "ar": "List<T> قائمة مرنة الحجم: Add وInsert للإضافة، Remove وRemoveAt وRemoveAll للحذف، Count للعدد، والفهرسة كالمصفوفات. هي الأداة الافتراضية للبيانات المتغيرة العدد.",
    "en": "List<T> is a flexibly sized list: Add and Insert add, Remove, RemoveAt, and RemoveAll delete, Count gives the size, and indexing works like arrays. It is the default tool for data of changing count."
  }
}
]
