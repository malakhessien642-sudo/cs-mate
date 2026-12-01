# -*- coding: utf-8 -*-
# Expanded content for Java lessons 5-8
UPDATES = [
{
  "explanation": {
    "ar": "الحلقات تكرر الكود دون إعادة كتابته. for المنظمة بعدد معلوم: ثلاثة أجزاء بين القوسين (التهيئة; الشرط; التحديث): for (int i = 0; i < 10; i++). while تكرر ما دام الشرط متحققًا وتناسب العدد المجهول مسبقًا: اقرأ حتى يدخل المستخدم \"خروج\". وdo-while تضمن تنفيذ الجسم مرة قبل أول فحص، مثالية للقوائم. وللمصفوفات والمجموعات حلقة for-each المختصرة: for (int n : numbers) تقرأ كل عنصر بلا فهرس. وداخل الحلقات: break يخرج فورًا، وcontinue يقفز لبداية الدورة التالية. والحلقات المتداخلة (حلقة داخل حلقة) للجداول والأنماط: الداخلية تكمل دوراتها كلها لكل دورة واحدة من الخارجية. القاعدة الذهبية: تأكد أن شيئًا داخل الحلقة يقرب الشرط من نهايته وإلا علقت في حلقة لا نهائية.",
    "en": "Loops repeat code without rewriting it. Structured for suits known counts: three parts in parentheses (initialization; condition; update): for (int i = 0; i < 10; i++). while repeats while its condition holds, suiting counts unknown beforehand: read until the user enters \"exit\". do-while guarantees one body run before the first check, ideal for menus. For arrays and collections there is the compact for-each loop: for (int n : numbers) reads every element with no index. Inside loops: break exits immediately, and continue jumps to the next round's start. Nested loops (a loop inside a loop) serve tables and patterns: the inner completes all its rounds for each single outer round. The golden rule: make sure something inside the loop moves the condition toward its end, or you hang in an infinite loop."
  },
  "code": """// for: جدول الضرب
for (int i = 1; i <= 10; i++) {
    System.out.println(\"7 × \" + i + \" = \" + (7 * i));
}

// while: عدّ حتى هدف
int total = 0, n = 1;
while (n <= 100) {
    total += n;
    n++;
}
System.out.println(\"المجموع: \" + total);   // 5050

// do-while: قائمة تظهر مرة على الأقل
java.util.Scanner in = new java.util.Scanner(System.in);
int choice;
do {
    System.out.println(\"1: تحية  2: الوقت  0: خروج\");
    choice = in.nextInt();
} while (choice != 0);

// for-each على مصفوفة
String[] names = {\"ملك\", \"عمر\", \"سارة\"};
for (String name : names) {
    System.out.println(\"أهلًا \" + name);
}

// حلقات متداخلة: نمط نجوم
for (int row = 1; row <= 4; row++) {
    for (int col = 1; col <= row; col++) {
        System.out.print(\"* \");
    }
    System.out.println();
}
// *
// * *
// * * *
// * * * *""",
  "codeExplanation": {
    "ar": [
      "int i = 1 بداية، i <= 10 شرط الاستمرار، i++ خطوة ما بعد كل دورة.",
      "المتغير i معلن داخل for فيموت بانتهائها: نطاق نظيف لا يتسرب.",
      "while تناسب \"كرر حتى يتحقق هدف\" بعدد دورات غير معلوم.",
      "do-while تفحص بعد التنفيذ فتضمن ظهور القائمة مرة مهما كان الإدخال.",
      "for-each تقرأ العناصر واحدًا واحدًا بلا فهرس ولا أخطاء حدود.",
      "المتداخلة: الخارجية للصفوف والداخلية للأعمدة، والداخلية تبدأ من جديد كل صف.",
      "println الفارغة بعد الداخلية تنقل لسطر جديد فيكتمل شكل المثلث."
    ],
    "en": [
      "int i = 1 is the start, i <= 10 the continuation condition, i++ the post-round step.",
      "The variable i is declared inside the for, dying with it: a clean scope that never leaks.",
      "while suits \"repeat until a goal is met\" with an unknown round count.",
      "do-while checks after execution, guaranteeing the menu shows once whatever the input.",
      "for-each reads elements one by one with no index and no boundary errors.",
      "Nesting: the outer for rows, the inner for columns, the inner restarting each row.",
      "The empty println after the inner loop moves to a new line, completing the triangle shape."
    ]
  },
  "commonMistakes": {
    "ar": [
      "فاصلة منقوطة بعد قوس for مباشرة فتصبح حلقة فارغة والجسم سطرًا عاديًا.",
      "نسيان تحديث متغير while فيدور للأبد.",
      "خطأ الخطوة الواحدة: < مقابل <= فيختلف عدد الدورات بواحدة.",
      "continue في مكان يتخطى فيه تحديث العداد فيعلق بلا نهاية.",
      "متداخلة بمتغير واحد i للاثنتين فتتلاعب الداخلية بعدّاد الخارجية."
    ],
    "en": [
      "A semicolon right after the for parentheses, making an empty loop and the body a plain line.",
      "Forgetting to update a while's variable, looping forever.",
      "The off-by-one error: < versus <= changing the round count by one.",
      "continue placed where it skips the counter update, hanging endlessly.",
      "Nesting with one variable i for both loops, the inner tampering with the outer's counter."
    ]
  },
  "exercise": {
    "ar": "اكتب ثلاثة تدريبات: for تطبع مربعات الأرقام 1 إلى 10 (الرقم ومربعه)، وwhile تقسم رقمًا يدخله المستخدم على 2 باستمرار حتى يصل أقل من 1 وتطبع عدد الخطوات، ونمط مثلث معكوس بالنجوم (5 أسطر تتناقص). ثم حوّل طباعة مصفوفة أسماء من for التقليدية إلى for-each.",
    "en": "Write three exercises: a for printing the squares of 1 to 10 (the number and its square), a while halving a user-entered number until below 1, printing the step count, and an inverted star triangle pattern (5 shrinking lines). Then convert printing a names array from classic for to for-each."
  },
  "summary": {
    "ar": "for للعدد المعلوم، while للمشروط، do-while للمضمون أول مرة، وfor-each للمجموعات بلا فهرس. break يخرج وcontinue يتخطى، والمتداخلة تبني الأنماط والجداول.",
    "en": "for is for known counts, while for conditional, do-while for a guaranteed first run, and for-each for collections with no index. break exits and continue skips, and nesting builds patterns and tables."
  }
},
{
  "explanation": {
    "ar": "المصفوفة في Java صف ثابت الطول من عناصر نوع واحد. الإعلان بقوسين مربعين بعد النوع: int[] grades، والإنشاء بالحجم new int[5] (تملأ بالأصفار افتراضيًا) أو بالقيم مباشرة {85, 92, 78} عند الإعلان نفسه. الفهرسة من صفر إلى length - 1، وlength خاصية (بلا قوسين بعكس النصوص length()). تجاوز الحدود يرمي ArrayIndexOutOfBoundsException الشهير. والمرور بـ for التقليدية عندما يهمك الفهرس أو التعديل، وبـ for-each للقراءة السريعة. وللعمليات الجاهزة كلاس Arrays المساعد: Arrays.sort للترتيب وArrays.toString للطباعة المقروءة وArrays.copyOf للنسخ. وتوجد مصفوفات متعددة الأبعاد: int[][] matrix جدول من صفوف وأعمدة، تصل لخانته بقوسين matrix[0][1].",
    "en": "An array in Java is a fixed-length row of single-type elements. Declaration uses square brackets after the type: int[] grades; creation is by size new int[5] (zero-filled by default) or by direct values {85, 92, 78} at declaration itself. Indexing runs from zero to length - 1, with length a property (no parentheses, unlike strings' length()). Crossing the bounds throws the famous ArrayIndexOutOfBoundsException. Traverse with classic for when the index or modification matters, and for-each for quick reading. For ready operations there is the Arrays helper class: Arrays.sort for sorting, Arrays.toString for readable printing, and Arrays.copyOf for copying. Multidimensional arrays exist too: int[][] matrix is a table of rows and columns, its cell reached with double brackets matrix[0][1]."
  },
  "code": """import java.util.Arrays;

public class ArrayDemo {
    public static void main(String[] args) {
        // إنشاء وتهيئة
        int[] grades = {85, 92, 78, 60, 95};
        String[] days = new String[3];
        days[0] = \"السبت\"; days[1] = \"الأحد\"; days[2] = \"الاثنين\";

        // الوصول والطول
        System.out.println(grades[0]);        // 85
        System.out.println(grades.length);    // 5
        // grades[5];  // استثناء: تجاوز الحدود!

        // المرور والمعالجة
        int total = 0, max = grades[0];
        for (int i = 0; i < grades.length; i++) {
            total += grades[i];
            if (grades[i] > max) max = grades[i];
        }
        System.out.println(\"المتوسط: \" + (double) total / grades.length);
        System.out.println(\"الأعلى: \" + max);

        // for-each للقراءة
        for (int g : grades) System.out.print(g + \" \");

        // أدوات جاهزة
        Arrays.sort(grades);
        System.out.println(Arrays.toString(grades));

        // مصفوفة ثنائية
        int[][] matrix = {{1, 2, 3}, {4, 5, 6}};
        System.out.println(matrix[1][2]);     // 6
    }
}""",
  "codeExplanation": {
    "ar": [
      "{85, 92, 78} تهيئة مباشرة تحدد الحجم تلقائيًا من عدد القيم.",
      "new String[3] تنشئ ثلاث خانات فارغة (null للأنواع الكائنية).",
      "length خاصية وليست دالة: بلا قوسين في المصفوفات، بقوسين في النصوص.",
      "max يبدأ بأول عنصر لا بصفر: لو كل الدرجات سالبة لفشل الصفر.",
      "(double) total تحويل قبل القسمة لنتيجة عشرية.",
      "Arrays.sort ترتب تصاعديًا في المكان نفسه، وtoString تجعل الطباعة [60, 78, 85...].",
      "matrix[1][2]: الصف 1 ثم العمود 2، وكلاهما من صفر."
    ],
    "en": [
      "{85, 92, 78} direct initialization sizes the array automatically from the value count.",
      "new String[3] creates three empty slots (null for object types).",
      "length is a property, not a method: no parentheses on arrays, parentheses on strings.",
      "max starts from the first element, not zero: all-negative grades would defeat zero.",
      "(double) total converts before division for a decimal result.",
      "Arrays.sort sorts ascending in place, and toString renders printing as [60, 78, 85...].",
      "matrix[1][2]: row 1 then column 2, both from zero."
    ]
  },
  "commonMistakes": {
    "ar": [
      "الوصول للفهرس length متناسيًا البدء من صفر: آخر فهرس هو length - 1.",
      "قوسان بعد length في مصفوفة فيرفض المترجم؛ الأقواس لدالة النصوص.",
      "طباعة المصفوفة مباشرة فيظهر عنوان ذاكرة غامض بدل toString.",
      "مصفوفة معلنة بلا new ولا قيم فتبقى null وترمي استثناء عند اللمس.",
      "محاولة تمديد المصفوفة بعد إنشائها؛ الحجم ثابت فاستخدم ArrayList للمرونة."
    ],
    "en": [
      "Reaching index length, forgetting the zero start: the last index is length - 1.",
      "Parentheses after length on an array, refused by the compiler; parentheses belong to the string method.",
      "Printing the array directly, showing a cryptic memory address instead of toString.",
      "An array declared with no new and no values stays null and throws when touched.",
      "Trying to extend the array after creation; size is fixed, so use ArrayList for flexibility."
    ]
  },
  "exercise": {
    "ar": "أنشئ مصفوفة درجات 10 طلاب. احسب واطبع: المتوسط، الأعلى، الأدنى، وعدد المتفوقين (85+). رتّبها بـ Arrays.sort واطبعها بـ toString. ثم أنشئ جدول ضرب ثنائي الأبعاد 3×3 في مصفوفة matrix واطبعه بصفوف متساوية بحلقتين متداخلتين.",
    "en": "Create an array of 10 students' grades. Compute and print: the average, highest, lowest, and excellence count (85+). Sort it with Arrays.sort and print with toString. Then build a 3x3 multiplication table in a matrix array and print it in even rows with two nested loops."
  },
  "summary": {
    "ar": "المصفوفة ثابتة الطول بفهرسة من صفر وخاصية length بلا قوسين. أنشئها بالقيم أو بـ new بالحجم، امشِ عليها بـ for أو for-each، واستعن بكلاس Arrays للترتيب والطباعة والنسخ.",
    "en": "An array is fixed-length, zero-indexed, with a parenthesis-free length property. Create it with values or new with a size, walk it with for or for-each, and lean on the Arrays class for sorting, printing, and copying."
  }
},
{
  "explanation": {
    "ar": "الدالة (method) كتلة كود مسماة تنفذ مهمة عند استدعائها: تكتب المنطق مرة وتستخدمه بلا حدود. في Java تعيش الدوال داخل الكلاسات، وبما أن main ثابتة (static) فالدوال التي تستدعيها مباشرة تكون static أيضًا في هذه المرحلة. التعريف: نوع الإرجاع ثم الاسم ثم المعاملات: static int add(int a, int b)، وvoid لما لا يعيد شيئًا. return تخرج القيمة وتنهي الدالة فورًا. والمعاملات نسخ من القيم المرسلة (pass by value): تعديلها داخل الدالة لا يمس أصلها. وoverloading يسمح بدوال بنفس الاسم تفرقها معاملاتها: add(int, int) وadd(double, double) وadd(int, int, int) ثلاث دوال يختار المترجم بينها حسب الاستدعاء. قاعدة الجودة: دالة صغيرة لمهمة واحدة باسم فعل واضح مثل calculateAverage.",
    "en": "A method is a named code block performing a task when called: write the logic once, use it boundlessly. In Java, methods live inside classes, and since main is static, methods it calls directly are static too at this stage. The definition: return type, then name, then parameters: static int add(int a, int b), with void for what returns nothing. return exits the value and ends the method instantly. Parameters are copies of the sent values (pass by value): modifying them inside the method never touches their origins. Overloading permits same-named methods told apart by their parameters: add(int, int), add(double, double), and add(int, int, int) are three methods the compiler picks between by the call. The quality rule: a small method doing one task under a clear verb name like calculateAverage."
  },
  "code": """public class MethodsDemo {
    // دالة بلا إرجاع
    static void greet(String name) {
        System.out.println(\"أهلًا \" + name + \"!\");
    }

    // دالة تعيد قيمة
    static int add(int a, int b) {
        return a + b;
    }

    // overloading: نفس الاسم، معاملات مختلفة
    static double add(double a, double b) {
        return a + b;
    }
    static int add(int a, int b, int c) {
        return a + b + c;
    }

    static boolean isPassing(int grade) {
        return grade >= 50;
    }

    static double average(int[] numbers) {
        int sum = 0;
        for (int n : numbers) sum += n;
        return (double) sum / numbers.length;
    }

    public static void main(String[] args) {
        greet(\"ملك\");
        System.out.println(add(3, 4));          // 7: int
        System.out.println(add(2.5, 4.5));      // 7.0: double
        System.out.println(add(1, 2, 3));       // 6: ثلاثية

        int[] grades = {85, 90, 78};
        System.out.println(\"المتوسط: \" + average(grades));

        if (isPassing(65)) System.out.println(\"ناجح\");
    }
}""",
  "codeExplanation": {
    "ar": [
      "static لأن main ثابتة ولا تستطيع استدعاء دوال كائنية مباشرة في هذه المرحلة.",
      "void تعلن \"أنفذ فقط بلا رد\"، بينما int وdouble وboolean وعود بقيم.",
      "المعاملات أنواعها إجبارية في التعريف والاستدعاء بالترتيب والنوع.",
      "overloading يختار المترجم أنسب نسخة بعدد المعاملات وأنواعها في الاستدعاء.",
      "المصفوفات تمرر للدوال كأي نوع، وداخلها تتعامل بـ length كالمعتاد.",
      "return المبكرة تخرج فورًا: isPassing تعيد نتيجة الشرط مباشرة بلا if."
    ],
    "en": [
      "static because main is static and cannot call instance methods directly at this stage.",
      "void declares \"execute only, no reply\", while int, double, and boolean return values.",
      "Parameter types are mandatory in the definition, and calls match by order and type.",
      "With overloading the compiler picks the fittest version by the call's parameter count and types.",
      "Arrays pass to methods like any type, handled inside with length as usual.",
      "Early return exits instantly: isPassing returns the condition's result directly, no if."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان static فتعجز main عن استدعاء الدالة بخطأ غامض للمبتدئ.",
      "دالة بنوع إرجاع بلا return في كل المسارات فيرفض المترجم.",
      "توقع أن تعديل معامل رقمي داخل الدالة يغير المتغير الأصلي؛ القيم تنسخ.",
      "overloading يختلف بنوع الإرجاع فقط؛ التوقيع هو الاسم والمعاملات معًا.",
      "دالة عملاقة بمئات الأسطر؛ قسّمها لوحدات صغيرة مسماة."
    ],
    "en": [
      "Forgetting static, so main cannot call the method, with an error cryptic to beginners.",
      "A typed method missing return on some path, refused by the compiler.",
      "Expecting a numeric parameter modified inside the method to change the original variable; values are copied.",
      "Overloading differing by return type only; the signature is the name and parameters together.",
      "A giant method of hundreds of lines; split it into small named units."
    ]
  },
  "exercise": {
    "ar": "اكتب مكتبة دوال صغيرة: max(int, int) وmax(double, double) بـ overloading، وisPrime(int) تعيد boolean، وreverse(String) تعيد النص مقلوبًا، وcountAbove(int[] arr, int limit) تعد العناصر فوق الحد. اختبر كل واحدة من main بثلاثة استدعاءات مختلفة.",
    "en": "Write a small method library: max(int, int) and max(double, double) via overloading, isPrime(int) returning boolean, reverse(String) returning the text flipped, and countAbove(int[] arr, int limit) counting elements over the limit. Test each from main with three different calls."
  },
  "summary": {
    "ar": "الدالة تعريفها بنوع إرجاع واسم ومعاملات، static لتصلها main، وvoid أو return للإرجاع. المعاملات نسخ لا تؤثر في أصولها، وoverloading يكثر الاسم الواحد بمعاملات مختلفة.",
    "en": "A method is defined by return type, name, and parameters, static for main to reach, with void or return for output. Parameters are copies leaving their origins untouched, and overloading multiplies one name across differing parameters."
  }
},
{
  "explanation": {
    "ar": "البرمجة الكائنية قلب Java النابض: كل شيء كلاس. الكلاس قالب يجمع البيانات (حقول) والسلوك (دوال)، والكائن نسخة حية منه بـ new لها بياناتها المستقلة. الحقول غالبًا private حمايةً (تغليف)، ويصل إليها الخارج بدوال getters وsetters عامة تفحص وتضبط. الباني (constructor) دالة خاصة باسم الكلاس بلا نوع إرجاع تعمل لحظة الإنشاء لتهيئة الكائن، وthis تشير للكائن الحالي وتميز الحقل عن المعامل المتطابق الاسم. الدوال غير static تنتمي للكائنات: تستدعى بالنقطة على كائن وتقرأ حقوله مباشرة. الفارق الجوهري عن الدوال static: دالة الكائن تعرف \"من أنا\" عبر this فتعمل على بيانات صاحبها. بهذا يتحول الكود لكائنات تتفاعل: كل طالب يعرف اسمه ودرجته ويحسب نتيجته بنفسه.",
    "en": "Object-Oriented Programming is Java's beating heart: everything is a class. The class is a template bundling data (fields) and behavior (methods), and the object is its live copy via new with independent data. Fields are usually private for protection (encapsulation), reached from outside through public getters and setters that check and adjust. The constructor is a special class-named method with no return type running at creation to initialize the object, and this refers to the current object, telling the field apart from the same-named parameter. Non-static methods belong to objects: called by dot on an object, reading its fields directly. The core difference from static methods: an object method knows \"who I am\" through this, working on its owner's data. Code thus turns into interacting objects: each student knows their name and grade and computes their own result."
  },
  "code": """class Student {
    // حقول خاصة (تغليف)
    private String name;
    private int grade;

    // الباني: تهيئة عند الميلاد
    public Student(String name, int grade) {
        this.name = name;       // this.الحقل = المعامل
        setGrade(grade);        // فحص عبر الـ setter
    }

    // getters و setters
    public String getName() { return name; }

    public int getGrade() { return grade; }

    public void setGrade(int grade) {
        if (grade >= 0 && grade <= 100) {
            this.grade = grade;
        } else {
            System.out.println(\"درجة غير صالحة!\");
        }
    }

    // سلوك الكائن
    public boolean isExcellent() {
        return grade >= 90;
    }

    public void introduce() {
        System.out.println(\"أنا \" + name + \" ودرجتي \" + grade);
    }
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student(\"ملك\", 95);
        Student s2 = new Student(\"عمر\", 70);

        s1.introduce();
        s2.setGrade(120);          // مرفوض: فوق 100
        s2.setGrade(88);           // مقبول

        if (s1.isExcellent()) {
            System.out.println(s1.getName() + \" متفوقة\");
        }
    }
}""",
  "codeExplanation": {
    "ar": [
      "private تحجب الحقول عن الخارج: لا s1.grade مباشرة بل عبر البوابات.",
      "الباني باسم الكلاس تمامًا وبلا نوع إرجاع ولو void.",
      "this.name = name: اليسار حقل الكائن واليمين معامل الباني.",
      "استدعاء setGrade من الباني يوحد الفحص في مكان واحد.",
      "الـ setter يفحص قبل التعيين: درجة فوق 100 ترفض وتطبع تحذيرًا.",
      "isExcellent وintroduce دوال كائنية تقرأ حقول صاحبها بلا معاملات.",
      "كل كائن (s1 وs2) يحمل نسخته المستقلة من الحقول."
    ],
    "en": [
      "private hides fields from outside: no direct s1.grade, only through the gates.",
      "The constructor bears the class name exactly, with no return type, not even void.",
      "this.name = name: the left is the object's field, the right the constructor's parameter.",
      "Calling setGrade from the constructor unifies checking in one place.",
      "The setter checks before assigning: a grade over 100 is refused with a warning.",
      "isExcellent and introduce are object methods reading their owner's fields with no parameters.",
      "Each object (s1 and s2) carries its independent copy of the fields."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان this في الباني فيعيّن المعامل نفسه لنفسه ويبقى الحقل فارغًا.",
      "void على الباني فيتحول لدالة عادية لا تعمل عند new.",
      "حقول public مكشوفة تتنازل عن كل حماية التغليف.",
      "استدعاء دالة كائنية على الكلاس نفسه بدل كائن منه.",
      "إنشاء كائن وعدم ربطه بمتغير فيضيع فورًا بلا مرجع."
    ],
    "en": [
      "Forgetting this in the constructor, so the parameter assigns itself and the field stays empty.",
      "void on the constructor, turning it into an ordinary method that never runs on new.",
      "Exposed public fields surrendering all encapsulation protection.",
      "Calling an object method on the class itself instead of an object from it.",
      "Creating an object without binding it to a variable, lost instantly with no reference."
    ]
  },
  "exercise": {
    "ar": "صمم كلاس BankAccount مغلّفًا: رصيد private ورقم حساب يقرأ فقط. باني يشترط رصيدًا افتتاحيًا غير سالب. دوال deposit وwithdraw (ترفض السحب فوق الرصيد وتعيد boolean) وgetBalance. أنشئ حسابين، حرّك أموالًا بينهما (سحب من الأول وإيداع في الثاني إن نجح السحب)، واطبع الرصيدين قبل وبعد.",
    "en": "Design an encapsulated BankAccount class: a private balance and a read-only account number. A constructor requiring a non-negative opening balance. Methods deposit and withdraw (refusing overdrafts, returning boolean) and getBalance. Create two accounts, move money between them (withdraw from the first and deposit in the second if the withdrawal succeeded), and print both balances before and after."
  },
  "summary": {
    "ar": "الكلاس قالب بيانات وسلوك والكائن نسخته بـ new. الحقول private خلف getters وsetters، والباني يهيئ عند الميلاد بـ this، ودوال الكائن تعمل على بيانات صاحبها.",
    "en": "A class is a data-and-behavior template and an object its copy via new. Fields stay private behind getters and setters, the constructor initializes at birth with this, and object methods work on their owner's data."
  }
}
]
