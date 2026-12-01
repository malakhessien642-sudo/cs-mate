# -*- coding: utf-8 -*-
# Expanded content for Java lessons 1-4
UPDATES = [
{
  "explanation": {
    "ar": "Java لغة قوية شديدة الانتشار: تطبيقات أندرويد وأنظمة البنوك والشركات الكبرى تعمل بها، وشعارها \"اكتب مرة، شغّل في أي مكان\" لأن الكود يترجم لـ bytecode تعمله آلة Java الافتراضية (JVM) على أي نظام. كل برنامج Java يعيش داخل كلاس، وكل كلاس في ملف بنفس اسمه تمامًا: HelloWorld.java يحمل public class HelloWorld. ونقطة الانطلاق دالة خاصة بصيغة ثابتة تحفظها: public static void main(String[] args). أمر الطباعة System.out.println يطبع النص وينزل سطرًا، وprintln بلا وسيط تطبع سطرًا فارغًا، وprint تطبع دون نزول. كل جملة تنتهي بفاصلة منقوطة، والكتل بين قوسين معقوصين. دورة العمل: تكتب الكود، والمترجم javac يحوله لملف class، ثم java يشغله. الفرق عن Python: Java صارمة الأنواع وأطول كتابة لكنها أسرع تنفيذًا وأدق اكتشافًا للأخطاء قبل التشغيل.",
    "en": "Java is a powerful, widely used language: Android apps, banking systems, and large enterprises run on it, and its motto is \"write once, run anywhere\" because code compiles to bytecode that the Java Virtual Machine (JVM) runs on any system. Every Java program lives inside a class, and every class in a file bearing its exact name: HelloWorld.java holds public class HelloWorld. The entry point is a special method with a fixed signature you memorize: public static void main(String[] args). The print command System.out.println prints text and moves down a line, println with no argument prints an empty line, and print prints without advancing. Every statement ends with a semicolon, and blocks sit in curly braces. The workflow: you write code, the javac compiler turns it into a class file, then java runs it. Compared to Python: Java is strictly typed and wordier, but faster to execute and more precise at catching errors before running."
  },
  "code": """// الملف: HelloWorld.java
public class HelloWorld {
    public static void main(String[] args) {
        // أول سطر لك في Java
        System.out.println(\"أهلًا بالعالم!\");

        // println تنزل سطرًا بعد الطباعة
        System.out.println(\"السطر الأول\");
        System.out.println(\"السطر الثاني\");

        // print لا تنزل
        System.out.print(\"أ\");
        System.out.print(\"ب\");
        System.out.print(\"ج\");
        System.out.println();   // سطر فارغ

        // طباعة قيم محسوبة
        System.out.println(\"نتيجة الجمع: \" + (5 + 3));
        System.out.println(2026 - 2007 + \" سنة من الخبرة\");
    }
}

// الترجمة والتشغيل من الطرفية:
// javac HelloWorld.java   → ينتج HelloWorld.class
// java HelloWorld         → يشغّل البرنامج""",
  "codeExplanation": {
    "ar": [
      "public class HelloWorld: اسم الكلاس يطابق اسم الملف حرفيًا وإلا رفض المترجم.",
      "main هي البوابة التي يبدأ منها التنفيذ دائمًا؛ بصمتها الثابتة لا تتغير.",
      "String[] args وسيط سطر الأوامر، وجوده إجباري في التوقيع.",
      "// تعليق سطر واحد، و/* */ للتعليقات الممتدة.",
      "System.out.println أمر طويل لكنه منطقي: النظام ثم الخرج ثم \"اطبع سطرًا\".",
      "+ مع النصوص يلصق (concatenation)، والأقواس حول 5 + 3 تضمن الجمع قبل اللصق.",
      "javac يترجم وjava يشغل بلا امتداد الملف في أمر التشغيل."
    ],
    "en": [
      "public class HelloWorld: the class name matches the file name literally or the compiler refuses.",
      "main is the gate execution always starts from; its fixed signature never changes.",
      "String[] args is the command-line parameter, mandatory in the signature.",
      "// is a one-line comment, and /* */ is for extended comments.",
      "System.out.println is a long command but logical: System, then out, then \"print line\".",
      "+ with text concatenates, and parentheses around 5 + 3 guarantee adding before gluing.",
      "javac compiles, and java runs without the file extension in the run command."
    ]
  },
  "commonMistakes": {
    "ar": [
      "اسم الملف مختلف عن اسم الكلاس العام فيرفض javac الترجمة.",
      "نسيان الفاصلة المنقوطة في نهاية الجملة: أشهر خطأ للمبتدئ.",
      "كتابة main خطأ كـ Main أو mian فلا يجد التشغيل نقطة البداية.",
      "خلط println وprint فيتشابك الإخراج على سطر واحد دون قصد.",
      "حالة الأحرف: java حساسة لها تمامًا فـ System غير system."
    ],
    "en": [
      "A file name differing from the public class name, so javac refuses to compile.",
      "Forgetting the semicolon at a statement's end: the most famous beginner error.",
      "Misspelling main as Main or mian, so the runner finds no entry point.",
      "Mixing up println and print, tangling output on one line unintentionally.",
      "Letter case: Java is fully case-sensitive, so System differs from system."
    ]
  },
  "exercise": {
    "ar": "أنشئ ملف AboutMe.java بكلاس بنفس الاسم يطبع: اسمك وسنك ومدينتك، كل منها في سطر بـ println، ثم \"أتعلم Java\" ثلاث مرات على سطر واحد بـ print، ثم عبارة محسوبة \"سأتقن البرمجة في سنة 2027\" بحساب 2026 + 1 داخل الطباعة. ترجم بـ javac وشغّل بـ java وتأكد من الإخراج.",
    "en": "Create an AboutMe.java file with a same-named class printing: your name, age, and city, each on its own line with println, then \"learning Java\" three times on one line with print, then a computed sentence \"I will master programming in 2027\" by calculating 2026 + 1 inside the print. Compile with javac, run with java, and verify the output."
  },
  "summary": {
    "ar": "برنامج Java كلاس في ملف بنفس اسمه، وmain ذات التوقيع الثابت بوابة التنفيذ، وSystem.out.println للطباعة. javac يترجم وjava يشغل، والفاصلة المنقوطة ختام كل جملة.",
    "en": "A Java program is a class in a same-named file, main with its fixed signature is the execution gate, and System.out.println prints. javac compiles and java runs, and the semicolon closes every statement."
  }
},
{
  "explanation": {
    "ar": "المتغير صندوق باسم يخزن قيمة، وفي Java يجب إعلان نوعه أولًا ويلتزم به طوال حياته. الأنواع الأولية الأساسية: int للأعداد الصحيحة، وdouble للعشرية (الافتراضي للكسور)، وboolean للقيمتين true وfalse، وchar لحرف واحد بعلامتي اقتباس مفردتين، وlong للصحيحة الضخمة، وfloat للعشرية الأقل دقة. أما النصوص فنوعها String بحرف كبير لأنه كلاس وليس أوليًا، وقيمه بعلامتي اقتباس مزدوجتين. الإعلان والتعيين: int age = 19; ثم التعديل بلا نوع: age = 20;. وfinal تصنع ثابتًا لا يتغير: final double PI = 3.14159; وأسماء الثوابت بأحرف كبيرة بالتقليد. وقواعد التسمية: تبدأ بحرف أو _ أو $، وبلا مسافات، وبأسلوب camelCase للمتغيرات. وانتبه: القسمة بين صحيحين تقطع الكسر (7 / 2 تعطي 3)، والحل أن يكون أحد الطرفين double.",
    "en": "A variable is a named box storing a value, and in Java its type must be declared first, committing to it for life. The basic primitive types: int for integers, double for decimals (the default for fractions), boolean for true and false, char for a single character in single quotes, long for huge integers, and float for lower-precision decimals. Text uses String with a capital S because it is a class, not a primitive, and its values take double quotes. Declaration and assignment: int age = 19; then modification without the type: age = 20;. final makes an unchangeable constant: final double PI = 3.14159;, with constants named in capitals by convention. Naming rules: start with a letter, _, or $; no spaces; camelCase for variables. Beware: division between two integers truncates the fraction (7 / 2 gives 3); the fix is making one side a double."
  },
  "code": """public class Variables {
    public static void main(String[] args) {
        // الأنواع الأساسية
        int age = 19;
        double gpa = 3.85;
        boolean isStudent = true;
        char grade = 'A';
        String name = \"ملك\";

        // طباعة مركبة
        System.out.println(\"الاسم: \" + name);
        System.out.println(\"السن: \" + age + \"، المعدل: \" + gpa);

        // تعديل القيمة بلا إعادة ذكر النوع
        age = 20;
        System.out.println(\"السن الجديد: \" + age);

        // ثابت لا يتغير
        final double PI = 3.14159;
        double circleArea = PI * 5 * 5;
        // PI = 3.14;  // خطأ ترجمة: ثابت!

        // فخ القسمة الصحيحة
        System.out.println(7 / 2);        // 3
        System.out.println(7.0 / 2);      // 3.5
        System.out.println((double) 7 / 2); // 3.5 بالتحويل

        // أنواع أخرى
        long worldPopulation = 8100000000L;
        float temperature = 36.5f;
    }
}""",
  "codeExplanation": {
    "ar": [
      "int age = 19: النوع ثم الاسم ثم القيمة؛ النوع يقال مرة واحدة عند الإعلان فقط.",
      "double للكسور أدق من float، وهو الاختيار الافتراضي في الحسابات.",
      "char باقتباس مفرد لحرف واحد، وString باقتباس مزدوج لأي طول.",
      "final تمنع إعادة التعيين: محاولة تغيير PI يكشفها المترجم قبل التشغيل.",
      "اللاحقة L وf تميز long وfloat عن int وdouble الافتراضيين.",
      "(double) 7 تحويل صريح (casting) يجبر القسمة على نتيجة عشرية.",
      "+ تلصق النصوص والقيم في عبارات الطباعة."
    ],
    "en": [
      "int age = 19: type, then name, then value; the type is said once at declaration only.",
      "double is more precise than float and the default choice for calculations.",
      "char takes single quotes for one character; String takes double quotes at any length.",
      "final blocks reassignment: attempting to change PI is caught by the compiler before running.",
      "The L and f suffixes distinguish long and float from the default int and double.",
      "(double) 7 is explicit casting, forcing the division into a decimal result.",
      "+ glues text and values in print statements."
    ]
  },
  "commonMistakes": {
    "ar": [
      "إعادة كتابة النوع عند التعديل (int age = 20) فيظنها المترجم متغيرًا جديدًا مكررًا.",
      "حرف بعلامتي اقتباس مزدوجتين فيصبح String لا char.",
      "نسيان أن القسمة الصحيحة تقطع الكسر فتأتي النتائج ناقصة بصمت.",
      "تخزين نص في int أو العكس؛ Java صارمة لا تحول تلقائيًا بينهما.",
      "أسماء متغيرات تبدأ برقم أو تحمل مسافات فترفض الترجمة."
    ],
    "en": [
      "Restating the type when modifying (int age = 20), so the compiler reads a duplicate new variable.",
      "A character in double quotes becomes a String, not a char.",
      "Forgetting integer division truncates fractions, so results come silently short.",
      "Storing text in an int or vice versa; strict Java does not convert between them automatically.",
      "Variable names starting with a digit or holding spaces, refused at compilation."
    ]
  },
  "exercise": {
    "ar": "أنشئ كلاس Profile يعلن متغيرات: اسمك (String)، سنك (int)، طولك بالمتر (double)، حرفك المفضل (char)، وهل تحب القهوة (boolean). اطبعها في جمل وصفية، ثم زد سنك سنة واحدة وأعد طباعته. عرّف ثابت BIRTH_YEAR واحسب سنك منه (2026 - BIRTH_YEAR) واطبع النتيجة.",
    "en": "Create a Profile class declaring variables: your name (String), age (int), height in meters (double), favorite letter (char), and whether you like coffee (boolean). Print them in descriptive sentences, then increase your age by one year and reprint it. Define a constant BIRTH_YEAR and compute your age from it (2026 - BIRTH_YEAR), printing the result."
  },
  "summary": {
    "ar": "المتغير في Java بنوع معلن: int وdouble وboolean وchar وlong وfloat أولية، وString كلاس للنصوص. final للثوابت، والقسمة الصحيحة تقطع الكسر فحوّل طرفًا لـ double.",
    "en": "A Java variable has a declared type: int, double, boolean, char, long, and float are primitive, while String is a text class. final for constants, and integer division truncates fractions, so convert one side to double."
  }
},
{
  "explanation": {
    "ar": "المعاملات تنفذ العمليات على القيم. الحسابية: + و- و* و/ و% للباقي (10 % 3 = 1)، والمختصرة المركبة: += و-= و*= تعدل المتغير نفسه (x += 5 تعني x = x + 5)، والزيادة والنقصان بخطوة: x++ وx--. المقارنة تعيد boolean: == للتساوي و!= لعدمه و< و> و<= و>=. والمنطقية تركب الشروط: && للاشتراط المزدوج و|| لكفاية أحدهما و! للنفي. ولقراءة إدخال المستخدم نستخدم كلاس Scanner: نستورده بـ import java.util.Scanner وننشئه على System.in ثم نقرأ بدوال حسب النوع: nextLine() لسطر نصي كامل، وnext() لكلمة واحدة، وnextInt() لعدد صحيح، وnextDouble() لعشري. الفخ الشهير: بعد nextInt يبقى محرف السطر الجديد عالقًا فيلتهمه nextLine التالي فارغًا؛ الحل nextLine() إضافية تبتلعه قبل القراءة النصية.",
    "en": "Operators perform operations on values. Arithmetic: +, -, *, /, and % for remainder (10 % 3 = 1), and compound shortcuts: +=, -=, *= modify the variable itself (x += 5 means x = x + 5), plus single-step increment and decrement: x++ and x--. Comparison returns boolean: == for equality, != for inequality, <, >, <=, >=. Logical operators compose conditions: && requiring both, || needing either, ! for negation. For reading user input we use the Scanner class: import it with import java.util.Scanner, create it on System.in, then read by type-specific methods: nextLine() for a full text line, next() for one word, nextInt() for an integer, and nextDouble() for a decimal. The famous trap: after nextInt, the leftover newline character is swallowed empty by the next nextLine; the fix is an extra nextLine() to consume it before the text read."
  },
  "code": """import java.util.Scanner;

public class InputDemo {
    public static void main(String[] args) {
        // معاملات حسابية
        int a = 10, b = 3;
        System.out.println(\"الجمع: \" + (a + b));
        System.out.println(\"الباقي: \" + (a % b));   // 1
        a += 5;    // أصبح 15
        a++;       // أصبح 16

        // مقارنة ومنطق
        int age = 19;
        boolean isAdult = age >= 18;          // true
        boolean canVote = isAdult && age < 90;

        // قراءة المدخلات
        Scanner input = new Scanner(System.in);

        System.out.print(\"ما اسمك؟ \");
        String name = input.nextLine();

        System.out.print(\"كم عمرك؟ \");
        int userAge = input.nextInt();

        input.nextLine();   // ابتلاع السطر العالق

        System.out.print(\"ما مدينتك؟ \");
        String city = input.nextLine();

        System.out.println(\"أهلًا \" + name + \" من \" + city);
        System.out.println(\"بعد 5 سنوات: \" + (userAge + 5));
        input.close();
    }
}""",
  "codeExplanation": {
    "ar": [
      "import في أول الملف تجلب Scanner من مكتبة java.util.",
      "a % b باقي القسمة: مفيد للزوجي والفردي (n % 2 == 0 يعني زوجي).",
      "a += 5 وa++ تعديلات على المتغير نفسه بلا إعادة تعيين يدوية.",
      "المقارنة تخزن نتيجتها المنطقية في boolean وتبنى عليها الشروط لاحقًا.",
      "new Scanner(System.in) تنشئ قارئًا يستمع للوحة المفاتيح.",
      "nextInt() تقرأ رقمًا فقط، وإدخال نص مكانه يرمي خطأ InputMismatch.",
      "input.nextLine() البلعم: تتخلص من بقايا Enter بعد قراءة رقمية.",
      "input.close() تغلق القارئ في النهاية: عادة نظافة جيدة."
    ],
    "en": [
      "import at the file's top brings Scanner from the java.util library.",
      "a % b is the remainder: useful for even/odd checks (n % 2 == 0 means even).",
      "a += 5 and a++ modify the variable itself with no manual reassignment.",
      "A comparison stores its Boolean result in a boolean, upon which conditions are later built.",
      "new Scanner(System.in) creates a reader listening to the keyboard.",
      "nextInt() reads a number only; entering text there throws an InputMismatch error.",
      "The extra input.nextLine() is a swallower: it discards the Enter leftovers after a numeric read.",
      "input.close() shuts the reader at the end: a good cleanliness habit."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان import java.util.Scanner فيظهر خطأ \"لا يجد الرمز Scanner\".",
      "قراءة نص بعد رقم دون سطر الابتلاع فيقرأ فراغًا بدل إدخال المستخدم.",
      "مقارنة نصوص بـ ==؛ تقارن المراجع لا المحتوى، والصحيح equals().",
      "الخلط بين = تعيين و== مقارنة داخل الشرط.",
      "إدخال كسور عشرية بفاصلة عربية أو نص في nextInt فيتعطل البرنامج."
    ],
    "en": [
      "Forgetting import java.util.Scanner, producing a \"cannot find symbol Scanner\" error.",
      "Reading text after a number without the swallowing line, reading emptiness instead of user input.",
      "Comparing strings with ==; that compares references, not content, and equals() is correct.",
      "Mixing up = assignment with == comparison inside a condition.",
      "Entering decimals with an Arabic comma or text into nextInt, crashing the program."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامج حاسبة بسيطة: اقرأ رقمين (nextDouble) وعملية (+ أو - أو * أو / بـ next)، واحسب النتيجة واطبعها. أضف فحصًا بالمعاملات المنطقية: إن كانت العملية قسمة والمقسوم عليه صفر اطبع تحذيرًا بدل الحساب. جرّب إدخال الاسم بعد رقم ولاحظ فخ السطر العالق وحلله.",
    "en": "Write a simple calculator program: read two numbers (nextDouble) and an operation (+, -, *, or / via next), compute and print the result. Add a check with logical operators: if the operation is division and the divisor is zero, print a warning instead of computing. Try entering a name after a number, observe the leftover-line trap, and resolve it."
  },
  "summary": {
    "ar": "المعاملات الحسابية والمختصرة والمقارنة والمنطقية أدوات العمليات اليومية، وScanner مع nextLine وnextInt يقرأ المدخلات بنوعها، مع سطر ابتلاع بعد القراءة الرقمية.",
    "en": "Arithmetic, compound, comparison, and logical operators are daily operation tools, and Scanner with nextLine and nextInt reads input by type, with a swallowing line after numeric reads."
  }
},
{
  "explanation": {
    "ar": "اتخاذ القرار في Java يبدأ بـ if: شرط بين قوسين نتيجته boolean، فإن true نُفذ الجسم وإلا تخطاه. else if تسلسل فحوصًا مرتبة وelse تلتقط الباقي. وعند مقارنة قيمة واحدة بثوابت كثيرة تلمع switch: كل case قيمة تنتهي بـ break وإلا سقط التنفيذ للحالة التالية (fall-through)، وdefault للمطابق لاشيء. وJava الحديثة تقدم صيغة switch بالسهم -> الأنظف: بلا break ولا سقوط. وتذكر قاعدة النصوص الذهبية: قارنها بـ equals لا بـ == لأن == تقارن المراجع لا المحتوى: name.equals(\"ملك\")، ولتجاهل حالة الأحرف equalsIgnoreCase. وللشروط القصيرة السريعة المعامل الثلاثي: نوع النتيجة = شرط ? قيمة_صح : قيمة_خطأ، مثالي للتعيينات البسيطة في سطر واحد.",
    "en": "Decision-making in Java starts with if: a parenthesized condition yielding boolean, running the body on true and skipping it otherwise. else if chains ordered checks and else catches the rest. When comparing one value against many constants, switch shines: each case is a value ending with break, otherwise execution falls through to the next case, with default for the matchless. Modern Java offers the cleaner arrow switch -> form: no break and no falling. Remember the golden string rule: compare with equals, not ==, because == compares references, not content: name.equals(\"Malak\"), and equalsIgnoreCase ignores letter case. For quick short conditions there is the ternary operator: result = condition ? trueValue : falseValue, ideal for one-line simple assignments."
  },
  "code": """int score = 85;

// if - else if - else
if (score >= 90) {
    System.out.println(\"ممتاز\");
} else if (score >= 75) {
    System.out.println(\"جيد جدًا\");
} else if (score >= 50) {
    System.out.println(\"ناجح\");
} else {
    System.out.println(\"راسب\");
}

// switch الكلاسيكية
int day = 3;
switch (day) {
    case 1:
        System.out.println(\"السبت\");
        break;
    case 2:
        System.out.println(\"الأحد\");
        break;
    default:
        System.out.println(\"يوم آخر\");
        break;
}

// switch الحديثة بالسهم (Java 14+)
String type = switch (day) {
    case 1, 7 -> \"عطلة\";
    case 2, 3, 4, 5, 6 -> \"عمل\";
    default -> \"يوم غير معروف\";
};

// مقارنة النصوص الصحيحة
String name = \"ملك\";
if (name.equals(\"ملك\")) {
    System.out.println(\"أهلًا ملك\");
}

// المعامل الثلاثي
String result = score >= 50 ? \"ناجح\" : \"راسب\";""",
  "codeExplanation": {
    "ar": [
      "الشرط في if إجباريًا boolean؛ لا تقبل Java أرقامًا كشروط بعكس لغات أخرى.",
      "ترتيب else if من الأضيق للأوسع ضروري: أول شرط صحيح يغلق الباب على الباقي.",
      "نسيان break في switch الكلاسيكية يكمل التنفيذ في الحالات التالية حتى break أو النهاية.",
      "case 1, 7 -> تجمع قيمًا متعددة لنفس النتيجة في الصيغة الحديثة.",
      "switch بالسهم يمكن أن تعيد قيمة وتخزن في متغير كما في مثال type.",
      "equals تطابق المحتوى حرفًا حرفًا، بينما == تسأل: هل هما نفس الكائن في الذاكرة؟",
      "الثلاثي ?: اختصار if-else للتعيين: شرط ? صح : خطأ."
    ],
    "en": [
      "The if condition is mandatorily boolean; Java accepts no numbers as conditions, unlike other languages.",
      "Ordering else if from narrowest to widest is essential: the first true condition closes the door on the rest.",
      "Forgetting break in classic switch continues execution into following cases until a break or the end.",
      "case 1, 7 -> groups multiple values for one result in the modern form.",
      "Arrow switch can return a value stored in a variable, as in the type example.",
      "equals matches content letter by letter, while == asks: are they the same object in memory?",
      "The ternary ?: is an if-else shortcut for assignment: condition ? true : false."
    ]
  },
  "commonMistakes": {
    "ar": [
      "مقارنة نصوص بـ == فتنجح أحيانًا بالمصادفة وتفشل في الإنتاج.",
      "نسيان break في switch الكلاسيكية فتتنفذ حالات لم تطلبها.",
      "شرط if (x = 5) بتعيين؛ يرفضه مترجم Java لحسن الحظ غالبًا.",
      "أقواس معقوفة مهملة مع else فيتبعها سطر واحد فقط وتتيه باقي الأسطر.",
      "switch على String في نسخ Java القديمة جدًا؛ مدعومة منذ Java 7."
    ],
    "en": [
      "Comparing strings with ==, succeeding sometimes by luck and failing in production.",
      "Forgetting break in classic switch, executing cases you never asked for.",
      "An if (x = 5) condition assigning; Java's compiler luckily refuses it most times.",
      "Dropped braces with else, so it binds one line only and the rest stray.",
      "switch on String in very old Java versions; supported since Java 7."
    ]
  },
  "exercise": {
    "ar": "اكتب برنامج مطعم: اقرأ رقم وجبة (1: فطار، 2: غداء، 3: عشاء) واطبع وصفها بـ switch السهمية. ثم اقرأ عمر العميل واحسب السعر: أقل من 12 بنصف الثمن، و65 فأكثر بخصم 25%، وغير ذلك بالسعر الكامل، باستخدام if-else if-else. اطبع الفاتورة النهائية بالمعامل الثلاثي لإضافة كلمة \"مدعوم\" أو \"كامل\".",
    "en": "Write a restaurant program: read a meal number (1: breakfast, 2: lunch, 3: dinner) and print its description with arrow switch. Then read the customer's age and compute the price: under 12 at half price, 65 or more at 25% off, otherwise full price, using if-else if-else. Print the final bill with the ternary operator adding the word \"discounted\" or \"full\"."
  },
  "summary": {
    "ar": "if وelse تفرع حسب شروط boolean، وswitch تطابق قيمة بثوابت بـ break أو بالسهم الحديث. النصوص تقارن بـ equals، والمعامل الثلاثي ?: يختصر التعيين الشرطي لسطر.",
    "en": "if and else branch on boolean conditions, and switch matches a value against constants with break or the modern arrow. Strings compare with equals, and the ternary ?: shortens conditional assignment to one line."
  }
}
]
