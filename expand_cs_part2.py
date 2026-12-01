# -*- coding: utf-8 -*-
# Expanded content for C# lessons 11-14
UPDATES = [
{
  "explanation": {
    "ar": "البحث والترتيب عمليتان لا تخلو منهما قائمة. البحث الخطي يمر على العناصر واحدًا واحدًا حتى يجد الهدف: بسيط ويعمل على أي قائمة مرتبة كانت أو لا، وتكلفته تتناسب مع طول القائمة. أما البحث الثنائي فأسرع بكثير لكنه يشترط قائمة مرتبة: يقارن بوسط القائمة فيستبعد نصفها دفعة واحدة، ثم نصف الباقي، وهكذا حتى يجد الهدف. والترتيب ينظم العناصر تصاعديًا أو تنازليًا، وC# توفره جاهزًا بـ Sort للقوائم وArray.Sort للمصفوفات، مع Reverse للعكس. خوارزميات الترتيب اليدوية مثل الترتيب الفقاعي (Bubble Sort) مهمة تعليميًا: تقارن كل عنصرين متجاورين وتبدلهما إن كانا بترتيب خاطئ، وتكرر حتى يستقر كل شيء.",
    "en": "Searching and sorting are two operations no list goes without. Linear search walks element by element until it finds the target: simple, works on any list sorted or not, and its cost grows with the list's length. Binary search is far faster but demands a sorted list: it compares with the middle element, discarding half the list at once, then half of what remains, and so on until the target appears. Sorting orders elements ascending or descending, and C# provides it ready-made with Sort for lists and Array.Sort for arrays, plus Reverse for flipping. Manual sorting algorithms like Bubble Sort matter educationally: compare each adjacent pair and swap when wrongly ordered, repeating until everything settles."
  },
  "code": """List<int> nums = new List<int> {42, 7, 19, 3, 25};

// بحث خطي يدوي
int target = 19;
int foundAt = -1;
for (int i = 0; i < nums.Count; i++)
{
    if (nums[i] == target) { foundAt = i; break; }
}
Console.WriteLine(foundAt);   // 2

// البحث الجاهز
int pos = nums.IndexOf(19);   // 2

// الترتيب الجاهز
nums.Sort();                       // 3, 7, 19, 25, 42
Console.WriteLine(string.Join(\", \", nums));
nums.Reverse();                    // 42, 25, 19, 7, 3

// ترتيب فقاعي يدوي
int[] arr = {5, 2, 8, 1};
for (int pass = 0; pass < arr.Length - 1; pass++)
{
    for (int i = 0; i < arr.Length - 1 - pass; i++)
    {
        if (arr[i] > arr[i + 1])
        {
            int temp = arr[i];
            arr[i] = arr[i + 1];
            arr[i + 1] = temp;
        }
    }
}
Console.WriteLine(string.Join(\", \", arr));  // 1, 2, 5, 8""",
  "codeExplanation": {
    "ar": [
      "البحث الخطي يفحص من البداية ويتوقف بـ break عند أول تطابق.",
      "IndexOf الجاهزة تعيد فهرس أول تطابق أو -1، وهي بحث خطي مُغلّف.",
      "Sort ترتب القائمة نفسها تصاعديًا دون إنشاء نسخة جديدة.",
      "Reverse تعكس الترتيب الحالي، فبعد Sort تعطي ترتيبًا تنازليًا.",
      "الفقاعي: الحلقة الخارجية تعد الجولات، والداخلية تقارن الجيران وتبدل.",
      "آلية التبديل الثلاثية: احفظ في temp، انقل، ثم أعد من temp.",
      "arr.Length - 1 - pass تقلص نطاق كل جولة لأن آخر العناصر استقر في مكانه."
    ],
    "en": [
      "Linear search checks from the start and stops with break at the first match.",
      "The ready IndexOf returns the first match's index or -1; it is wrapped linear search.",
      "Sort orders the list itself ascending without making a new copy.",
      "Reverse flips the current order, so after Sort it yields descending order.",
      "Bubble sort: the outer loop counts passes, the inner compares neighbors and swaps.",
      "The three-step swap: save in temp, move over, then restore from temp.",
      "arr.Length - 1 - pass shrinks each pass since the tail elements already settled."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان آلية temp عند التبديل فتضيع قيمة أحد العنصرين.",
      "تطبيق البحث الثنائي على قائمة غير مرتبة فتأتي النتيجة خاطئة بصمت.",
      "توقع أن Sort تعيد قائمة جديدة؛ هي تعدل القائمة نفسها.",
      "كتابة خوارزمية ترتيب يدويًا في مشروع حقيقي بينما Sort جاهزة وأسرع.",
      "الحلقة الداخلية بحد خاطئ في الفقاعي فتتجاوز حدود المصفوفة."
    ],
    "en": [
      "Forgetting the temp step when swapping, losing one element's value.",
      "Applying binary search to an unsorted list, getting a silently wrong result.",
      "Expecting Sort to return a new list; it modifies the list itself.",
      "Hand-writing a sort algorithm in a real project when Sort is ready and faster.",
      "A wrong bound on the inner loop in bubble sort, running past the array's end."
    ]
  },
  "exercise": {
    "ar": "أنشئ قائمة بعشرة أرقام عشوائية. ابحث خطيًا عن رقم يدخله المستخدم واطبع موضعه أو \"غير موجود\". رتّب القائمة واطبعها، ثم نفّذ ترتيبًا فقاعيًا يدويًا على نسخة أخرى وقارن النتيجتين. أخيرًا اطبع أكبر وأصغر قيمة بعد الترتيب.",
    "en": "Create a list of ten random numbers. Linear-search for a user-entered number, printing its position or \"not found\". Sort the list and print it, then run a manual bubble sort on another copy and compare results. Finally print the largest and smallest values after sorting."
  },
  "summary": {
    "ar": "البحث الخطي يعمل في كل حال والثنائي يتطلب ترتيبًا مسبقًا. Sort وReverse وIndexOf تغطي الاحتياج اليومي جاهزة، والترتيب الفقاعي تدريب ممتاز على الحلقات المتداخلة والتبديل.",
    "en": "Linear search works in every case, while binary search requires prior sorting. Sort, Reverse, and IndexOf cover daily needs ready-made, and bubble sort is excellent practice for nested loops and swapping."
  }
},
{
  "explanation": {
    "ar": "حلقة foreach هي الطريقة الأنظف للمرور على كل عناصر مجموعة عندما لا يهمك رقم الفهرس. صيغتها تقرأ كجملة عربية: \"لكل عنصر item من نوع string في القائمة names نفّذ كذا\". تنشئ متغيرًا مؤقتًا يأخذ قيمة العنصر الحالي في كل دورة، وتتوقف تلقائيًا عند نهاية المجموعة: لا فهرس تديره، ولا شرط حدود تخطئ فيه، ولا احتمال لتجاوز النهاية. تعمل على المصفوفات والقوائم وكل المجموعات. قيدها الوحيد: متغير الدورة نسخة للقراءة، فلا يمكنك تعديل عناصر المجموعة عبره ولا حذفها أثناء المرور؛ إن احتجت التعديل بالفهرس أو الحذف فعُد لـ for الكلاسيكية.",
    "en": "The foreach loop is the cleanest way to walk every element of a collection when the index number does not matter. Its form reads like a sentence: \"for each item of type string in the list names, do this\". It creates a temporary variable taking the current element's value each round and stops automatically at the collection's end: no index to manage, no boundary condition to get wrong, and no chance of overrunning the end. It works on arrays, lists, and every collection. Its only limit: the loop variable is a read-only copy, so you cannot modify collection elements through it nor delete during traversal; when you need index-based editing or deletion, return to the classic for."
  },
  "code": """List<string> students = new List<string> {\"ملك\", \"عمر\", \"سارة\"};

// المرور البسيط
foreach (string student in students)
{
    Console.WriteLine(\"أهلًا \" + student);
}

// على المصفوفات أيضًا
int[] grades = {85, 92, 78, 60, 45};
int total = 0;
int passing = 0;
foreach (int g in grades)
{
    total += g;
    if (g >= 50) passing++;
}
Console.WriteLine($\"المتوسط: {(double)total / grades.Length}\");
Console.WriteLine($\"الناجحون: {passing} من {grades.Length}\");

// foreach على نص: كل حرف
string word = \"code\";
foreach (char c in word)
{
    Console.Write(c + \"-\");   // c-o-d-e-
}

// مقارنة: نفس المهمة بـ for
for (int i = 0; i < students.Count; i++)
{
    Console.WriteLine($\"الطالب {i}: {students[i]}\");
}""",
  "codeExplanation": {
    "ar": [
      "foreach (string student in students): النوع ثم اسم مؤقت ثم in ثم المجموعة.",
      "يمكن كتابة var مكان النوع الصريح والمترجم يستنتجه.",
      "المتغير student يتجدد كل دورة بقيمة العنصر التالي حتى النهاية.",
      "النص string مجموعة أحرف، فـ foreach عليه يمر حرفًا حرفًا بنوع char.",
      "جمع الدرجات وعدّ الناجحين مثالان مثاليان لـ foreach: قراءة فقط بلا فهرس.",
      "عندما تحتاج رقم العنصر (كطباعة \"الطالب 0\") تعود for خيارك."
    ],
    "en": [
      "foreach (string student in students): type, then a temporary name, then in, then the collection.",
      "You may write var instead of the explicit type and the compiler infers it.",
      "The variable student refreshes each round with the next element's value until the end.",
      "A string is a collection of characters, so foreach over it walks char by char.",
      "Summing grades and counting passers are ideal foreach cases: read-only with no index.",
      "When you need the element number (like printing \"student 0\"), for becomes your choice again."
    ]
  },
  "commonMistakes": {
    "ar": [
      "محاولة تعديل العنصر عبر متغير الدورة؛ التعديل يطرأ على نسخة لا على الأصل.",
      "الحذف أو الإضافة للمجموعة أثناء foreach فيرمى استثناء فورًا.",
      "استخدام foreach ثم الحاجة للفهرس داخلها؛ خطّط للحلقة المناسبة مسبقًا.",
      "الخلط بين نوع عناصر المجموعة ونوع متغير الدورة.",
      "foreach على مجموعة null فيرمى استثناء؛ تحقق أو هيئ المجموعة أولًا."
    ],
    "en": [
      "Trying to modify the element through the loop variable; the change lands on a copy, not the original.",
      "Deleting from or adding to the collection during foreach, throwing an immediate exception.",
      "Using foreach then needing the index inside it; pick the right loop up front.",
      "Mixing up the collection's element type with the loop variable's type.",
      "Running foreach over a null collection, throwing an exception; check or initialize first."
    ]
  },
  "exercise": {
    "ar": "لديك قائمة أسعار منتجات. بـ foreach اطبع كل سعر، واحسب الإجمالي والمتوسط، وعدّ المنتجات فوق 100 جنيه. ثم بـ foreach على اسمك اطبع كل حرف في سطر. أخيرًا أعد كتابة أول مهمة بـ for وقارن الوضوح.",
    "en": "Given a list of product prices: with foreach print each price, compute the total and average, and count products over 100 pounds. Then with foreach over your name print each letter on its own line. Finally rewrite the first task with for and compare clarity."
  },
  "summary": {
    "ar": "foreach تمشي على كل عناصر المجموعة تلقائيًا بلا فهرس ولا أخطاء حدود، وهي الخيار الأول للقراءة. عند الحاجة للفهرس أو التعديل أو الحذف أثناء المرور، استخدم for.",
    "en": "foreach walks every collection element automatically with no index and no boundary errors, making it the first choice for reading. When you need the index, modification, or deletion mid-traversal, use for."
  }
},
{
  "explanation": {
    "ar": "مع نمو المشروع يصبح ملف واحد فوضى، والتنظيم عادة احترافية من اليوم الأول. القاعدة الأساسية: كل كلاس في ملف خاص بنفس اسمه، فكلاس Student يعيش في ملف Student.cs. والمساحات الاسمية (namespaces) تجمّع الكلاسات المترابطة تحت مظلة واحدة وتمنع تصادم الأسماء، وusing في أعلى الملف يستورد مساحة اسمية لاستخدام محتواها بلا بادئة. مشروع C# النموذجي يقسم ملفاته لمجلدات حسب الدور: مجلد Models لكلاسات البيانات، وServices للمنطق، وProgram.cs كنقطة انطلاق رفيعة تستدعي ولا تحتوي. والملف .csproj يحمل إعدادات المشروع والمكتبات. التنظيم الجيد يجعل العثور على أي كود أمرًا ثواني، والتعديل آمنًا لأن كل ملف مسؤول عن شيء واحد.",
    "en": "As a project grows, one file becomes chaos, and organization is a professional habit from day one. The core rule: each class in its own file bearing its name, so the Student class lives in Student.cs. Namespaces group related classes under one umbrella and prevent name collisions, and using at the file's top imports a namespace so its contents are used without a prefix. A typical C# project splits files into folders by role: a Models folder for data classes, Services for logic, and Program.cs as a thin entry point that calls rather than contains. The .csproj file carries project settings and libraries. Good organization makes finding any code a matter of seconds and editing safe because each file owns one thing."
  },
  "code": """// ===== الملف: Program.cs =====
using System;
using MyApp.Models;
using MyApp.Services;

class Program
{
    static void Main()
    {
        Student s = new Student(\"ملك\", 95);
        ReportService service = new ReportService();
        service.PrintReport(s);
    }
}

// ===== الملف: Models/Student.cs =====
namespace MyApp.Models
{
    class Student
    {
        public string Name;
        public int Grade;
        public Student(string name, int grade)
        {
            Name = name;
            Grade = grade;
        }
    }
}

// ===== الملف: Services/ReportService.cs =====
namespace MyApp.Services
{
    class ReportService
    {
        public void PrintReport(MyApp.Models.Student s)
        {
            Console.WriteLine($\"{s.Name}: {s.Grade}\");
        }
    }
}""",
  "codeExplanation": {
    "ar": [
      "كل ملف يحمل كلاسًا واحدًا بنفس اسمه: Student.cs للكلاس Student.",
      "namespace MyApp.Models تضع الكلاس في مساحة اسمية تصف دوره ومكانه.",
      "using MyApp.Models في Program.cs تغني عن كتابة الاسم الكامل كل مرة.",
      "بلا using تضطر للاسم الكامل MyApp.Models.Student كما في معامل PrintReport.",
      "Program.cs رفيع: ينشئ الكائنات ويستدعي الخدمات ولا يحمل منطقًا بنفسه.",
      "التقسيم Models/Services يفصل البيانات عن العمليات عليها، فكل مجلد مسؤولية."
    ],
    "en": [
      "Each file holds one class bearing its name: Student.cs for the Student class.",
      "namespace MyApp.Models places the class in a namespace describing its role and location.",
      "using MyApp.Models in Program.cs spares writing the full name every time.",
      "Without using you must write the full name MyApp.Models.Student, as in PrintReport's parameter.",
      "Program.cs is thin: it creates objects and calls services without holding logic itself.",
      "The Models/Services split separates data from operations on it, one responsibility per folder."
    ]
  },
  "commonMistakes": {
    "ar": [
      "مشروع كامل في Program.cs واحد حتى يستحيل العثور على أي شيء.",
      "اسم الملف لا يطابق اسم الكلاس فيتيه المطور عند البحث.",
      "نسيان using أو الاسم الكامل فيظهر خطأ \"النوع غير موجود\".",
      "مساحات اسمية متداخلة عشوائيًا بلا علاقة ببنية المجلدات.",
      "منطق وطباعة وبيانات مخلوطة في كلاس واحد؛ افصل المسؤوليات."
    ],
    "en": [
      "A whole project in one Program.cs until nothing can be found.",
      "A file name not matching its class name, losing developers during search.",
      "Forgetting using or the full name, producing a \"type not found\" error.",
      "Randomly nested namespaces unrelated to the folder structure.",
      "Logic, printing, and data mixed in one class; separate the responsibilities."
    ]
  },
  "exercise": {
    "ar": "أعد هيكلة برنامج سابق لك: أنشئ مجلد Models فيه كلاس Book بثلاث خصائص، ومجلد Services فيه كلاس LibraryService بدالة إضافة كتاب ودالة عرض الكل، واجعل Program.cs ينشئ المكتبة ويضيف ثلاثة كتب ويعرضها فقط. شغّل المشروع وتأكد من سلامته.",
    "en": "Restructure a previous program of yours: create a Models folder with a Book class of three properties, a Services folder with a LibraryService class holding an add-book method and a show-all method, and make Program.cs only create the library, add three books, and display them. Run the project and confirm it works."
  },
  "summary": {
    "ar": "كلاس لكل ملف بنفس الاسم، وnamespaces وusing لتنظيم الأسماء واستيرادها، ومجلدات حسب الدور (Models وServices) وProgram.cs رفيع. التنظيم المبكر يوفر ساعات لاحقًا.",
    "en": "One class per file under the same name, namespaces and using to organize and import names, role-based folders (Models, Services), and a thin Program.cs. Early organization saves hours later."
  }
},
{
  "explanation": {
    "ar": "البرمجة الكائنية (OOP) طريقة تفكير تنظم الكود حول \"كائنات\" تحاكي أشياء الواقع. الكلاس (class) هو القالب أو المخطط: يصف ما يملكه الشيء من بيانات (حقول وخصائص) وما يفعله (دوال). والكائن (object) هو النسخة الحية المصنوعة من القالب بكلمة new: كلاس واحد Student تصنع منه ألف كائن طالب، كل ببياناته المستقلة. الحقل (field) متغير يعيش داخل الكلاس يحمل حالة الكائن، والدالة (method) سلوكه. الصياغة الأساسية: عرّف الكلاس خارج Main، ثم أنشئ منه كائنات بـ new، وصل لأعضائه بالنقطة obj.Name وobj.Method(). بهذا يتحول البرنامج من كومة أسطر متشابكة إلى كائنات واضحة تتعاون، يسهل فهمها وتوسيعها وإصلاحها.",
    "en": "Object-Oriented Programming (OOP) is a way of thinking that organizes code around \"objects\" mimicking real-world things. The class is the template or blueprint: it describes what a thing owns as data (fields and properties) and what it does (methods). The object is the live copy made from the template with the word new: one Student class yields a thousand student objects, each with independent data. A field is a variable living inside the class, carrying the object's state; a method is its behavior. The basic flow: define the class outside Main, create objects from it with new, and reach its members with the dot obj.Name and obj.Method(). The program thus turns from a tangled pile of lines into clear cooperating objects, easy to understand, extend, and fix."
  },
  "code": """class Student
{
    // حقول: بيانات الكائن
    public string Name;
    public int Grade;
    public int Absences;

    // دالة: سلوك الكائن
    public void Introduce()
    {
        Console.WriteLine($\"أنا {Name} ودرجتي {Grade}\");
    }

    public bool IsExcellent()
    {
        return Grade >= 90;
    }

    public void AddAbsence()
    {
        Absences++;
    }
}

class Program
{
    static void Main()
    {
        Student s1 = new Student();
        s1.Name = \"ملك\";
        s1.Grade = 95;
        s1.Introduce();                 // أنا ملك ودرجتي 95

        Student s2 = new Student();
        s2.Name = \"عمر\";
        s2.Grade = 70;
        s2.AddAbsence();
        s2.AddAbsence();

        if (s1.IsExcellent())
            Console.WriteLine(\"طالبة متفوقة!\");
        Console.WriteLine($\"غياب عمر: {s2.Absences}\");  // 2
    }
}""",
  "codeExplanation": {
    "ar": [
      "class Student تعرّف القالب: ثلاثة حقول وثلاث دوال.",
      "public يجعل العضو متاحًا من خارج الكلاس؛ بلاها يبقى خاصًا به.",
      "new Student() تصنع كائنًا جديدًا مستقل البيانات في الذاكرة.",
      "s1 وs2 كائنان من قالب واحد، تعديل أحدهما لا يمس الآخر.",
      "النقطة هي جسر الوصول: s1.Name تقرأ حقل الكائن s1 تحديدًا.",
      "داخل الدالة يشير الاسم المجرد Name لحقل الكائن نفسه الذي استدعاها.",
      "IsExcellent تغلّف قاعدة \"90 فأكثر\" في اسم معبّر بدل تكرار الشرط في كل مكان."
    ],
    "en": [
      "class Student defines the template: three fields and three methods.",
      "public makes a member reachable from outside the class; without it, it stays private.",
      "new Student() creates a new object with independent data in memory.",
      "s1 and s2 are two objects from one template; modifying one never touches the other.",
      "The dot is the access bridge: s1.Name reads the field of object s1 specifically.",
      "Inside a method, the bare name Name refers to the field of the very object that called it.",
      "IsExcellent wraps the \"90 or more\" rule in an expressive name instead of repeating the condition everywhere."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان new فيبقى المتغير null ويرمى استثناء عند أول استخدام.",
      "الخلط بين الكلاس (القالب) والكائن (النسخة) في الحديث والكود.",
      "تعريف الكلاس داخل Main أو داخل دالة؛ مكانه على مستوى الملف.",
      "نسيان public فيصبح العضو غير reachable من Main.",
      "ظن أن الكائنات من نفس الكلاس تتشارك بياناتها؛ لكل كائن نسخته المستقلة."
    ],
    "en": [
      "Forgetting new, leaving the variable null and throwing an exception on first use.",
      "Mixing up the class (the template) with the object (the copy) in speech and code.",
      "Defining the class inside Main or a method; its place is at file level.",
      "Forgetting public, making the member unreachable from Main.",
      "Assuming objects of one class share their data; each object has its independent copy."
    ]
  },
  "exercise": {
    "ar": "صمم كلاس Book بحقول Title وAuthor وPages وCurrentPage، ودوال: Info() تطبع بيانات الكتاب، Read(int pages) تقدّم صفحة القراءة بشرط ألا تتجاوز Pages، وProgress() تعيد نسبة القراءة. أنشئ كتابين مختلفين، اقرأ في كل منهما، واطبع تقريرًا عنهما.",
    "en": "Design a Book class with fields Title, Author, Pages, and CurrentPage, and methods: Info() printing the book's data, Read(int pages) advancing the reading page without exceeding Pages, and Progress() returning the reading percentage. Create two different books, read in each, and print a report on both."
  },
  "summary": {
    "ar": "الكلاس قالب يجمع بيانات وسلوكًا، والكائن نسخة مستقلة منه بـ new. الوصول بالنقطة، وpublic للظهور الخارجي. OOP تنظم البرنامج لكائنات مفهومة تتعاون بدل أسطر متشابكة.",
    "en": "A class is a template bundling data and behavior, and an object is its independent copy made with new. Access is via the dot, and public grants outside visibility. OOP organizes a program into clear cooperating objects instead of tangled lines."
  }
}
]
