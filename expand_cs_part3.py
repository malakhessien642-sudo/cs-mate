# -*- coding: utf-8 -*-
# Expanded content for C# lessons 15-17
UPDATES = [
{
  "explanation": {
    "ar": "التغليف (Encapsulation) مبدأ \"أخفِ البيانات واحمها\": اجعل الحقول private فلا يعبث بها أحد من الخارج، ووفّر وصولًا مسيطرًا عليه عبر الخصائص (properties). الخاصية تبدو كحقل لكنها بوابة: get للقراءة وset للكتابة، وداخل set يمكنك فحص القيمة القادمة (المخزنة في كلمة value المحجوزة) ورفض غير المنطقي: سن سالب أو درجة فوق المئة. الصيغة المختصرة { get; set; } تكفي عندما لا فحص مطلوب، و{ get; private set; } تجعل القراءة عامة والتعديل من داخل الكلاس فقط. الفائدة الحقيقية: الكلاس يضمن سلامة بياناته بنفسه مهما استخدمه الآخرون، وتقدر تغيّر التخزين الداخلي لاحقًا دون كسر أي كود يستخدم الكلاس، لأن الواجهة العامة ثابتة.",
    "en": "Encapsulation is the \"hide and protect your data\" principle: make fields private so no one tampers with them from outside, and provide controlled access through properties. A property looks like a field but is a gate: get for reading and set for writing, and inside set you can inspect the incoming value (stored in the reserved word value) and reject the illogical: a negative age or a grade over a hundred. The short form { get; set; } suffices when no checking is needed, and { get; private set; } makes reading public while restricting modification to the class itself. The real benefit: the class guarantees its own data's integrity whoever uses it, and you can change the internal storage later without breaking any code using the class, since the public interface stays fixed."
  },
  "code": """class BankAccount
{
    private double balance;   // حقل مخفي

    public string Owner { get; private set; }

    public double Balance
    {
        get { return balance; }
        private set
        {
            if (value >= 0)
                balance = value;
            else
                Console.WriteLine(\"لا يوجد رصيد سالب!\");
        }
    }

    public BankAccount(string owner, double initial)
    {
        Owner = owner;
        Balance = initial;
    }

    public void Deposit(double amount)
    {
        if (amount > 0)
            balance += amount;
    }

    public bool Withdraw(double amount)
    {
        if (amount > 0 && amount <= balance)
        {
            balance -= amount;
            return true;
        }
        return false;
    }
}

class Program
{
    static void Main()
    {
        BankAccount acc = new BankAccount(\"ملك\", 1000);
        acc.Deposit(500);
        Console.WriteLine(acc.Balance);      // 1500
        acc.Withdraw(2000);                  // مرفوض: أكبر من الرصيد
        Console.WriteLine(acc.Balance);      // 1500
        // acc.balance = -999;  // خطأ ترجمة: الحقل private
    }
}""",
  "codeExplanation": {
    "ar": [
      "private double balance: الحقل الحقيقي مخفي تمامًا عن العالم الخارجي.",
      "الخاصية Balance تفحص في set فترفض القيمة السالبة وتحمي سلامة الحساب.",
      "private set على Owner تعني: يقرؤها الجميع ولا يغيرها إلا الكلاس نفسه.",
      "Deposit وWithdraw دوال عامة تفرض قواعد العمل: لا سحب فوق الرصيد.",
      "Withdraw تعيد bool لتخبر المستدعي بنجاح العملية أو فشلها.",
      "محاولة acc.balance مباشرة ترفضها المترجمة؛ هذا هو الحماية بعينها."
    ],
    "en": [
      "private double balance: the real field is fully hidden from the outside world.",
      "The Balance property checks in set, rejecting negative values and protecting account integrity.",
      "private set on Owner means: everyone reads it, only the class itself changes it.",
      "Deposit and Withdraw are public methods enforcing business rules: no overdrawing.",
      "Withdraw returns bool to tell the caller whether the operation succeeded or failed.",
      "Reaching acc.balance directly is refused by the compiler; that is the very protection."
    ]
  },
  "commonMistakes": {
    "ar": [
      "جعل كل الحقول public فيتنازل الكلاس عن حماية بياناته.",
      "نسيان كلمة value في set؛ هي الوسيط الذي يحمل القيمة القادمة.",
      "الفحص في مكان والتعديل المباشر في مكان آخر يتجاوز الفحص؛ اجعل كل تعديل يمر بالبوابة.",
      "خلط الحقل private بالخاصية public بنفس الاسم تقريبًا (balance وBalance) دون انتباه للحالة.",
      "منطق معقد داخل get يبطئ كل قراءة؛ أبقِ الخصائص خفيفة."
    ],
    "en": [
      "Making every field public, so the class abandons protecting its data.",
      "Forgetting the word value in set; it is the carrier of the incoming value.",
      "Checking in one place while direct edits elsewhere bypass the check; route all changes through the gate.",
      "Mixing up the private field and the public property of near-identical names (balance and Balance) without minding case.",
      "Heavy logic inside get slowing every read; keep properties light."
    ]
  },
  "exercise": {
    "ar": "صمم كلاس Student مغلّفًا: الاسم للقراءة فقط بعد الإنشاء، والدرجة خاصية ترفض أقل من 0 أو أكثر من 100، والغيابات لا تنقص أبدًا عن صفر. أضف دالة Promote() تنقل الطالب للصف التالي وتصفر غياباته. جرّب كسر كل قاعدة وتأكد أن الكلاس يصدها.",
    "en": "Design an encapsulated Student class: the name read-only after creation, the grade a property rejecting under 0 or over 100, and absences never dropping below zero. Add a Promote() method advancing the student a grade level and zeroing absences. Try breaking every rule and confirm the class blocks it."
  },
  "summary": {
    "ar": "التغليف يخفي الحقول بـ private ويحكم الوصول بخصائص get وset مع فحص value. الكلاس المغلّف يضمن سلامة بياناته بنفسه ويبقي واجهته ثابتة مهما تغير داخله.",
    "en": "Encapsulation hides fields with private and governs access through get and set properties checking value. An encapsulated class guarantees its own data's integrity and keeps its interface stable whatever changes inside."
  }
},
{
  "explanation": {
    "ar": "الباني (Constructor) دالة خاصة تعمل تلقائيًا لحظة إنشاء الكائن بـ new، مهمتها تهيئته لحالة صحيحة جاهزة للاستخدام. اسمها مطابق لاسم الكلاس حرفيًا وبلا نوع إرجاع إطلاقًا، ولا حتى void. فائدتها الجوهرية: تمنع ميلاد كائن \"ناقص\" بنسيان تهيئة حقل؛ تفرض المعاملات المطلوبة عند الإنشاء نفسه. ويمكن تعريف بناة متعددة بمعاملات مختلفة (overloading) فيختار المترجم الأنسب حسب ما مررته، والباني بلا معاملات يعمل افتراضيًا عند new Student(). والكلمة this داخل الكلاس تشير للكائن الحالي، وتستعمل غالبًا للتمييز بين معامل الباني وحقل الكلاس حين يتطابق الاسمان.",
    "en": "A constructor is a special method running automatically the moment an object is created with new, its job being initializing it to a valid, ready-to-use state. Its name matches the class name exactly and it has no return type at all, not even void. Its core benefit: preventing the birth of an \"incomplete\" object from a forgotten field initialization; it demands the required parameters at creation itself. Multiple constructors with different parameters can be defined (overloading), the compiler picking the fittest by what you pass, and the parameterless constructor runs by default on new Student(). The word this inside the class refers to the current object, mostly used to tell a constructor parameter apart from a class field when both share a name."
  },
  "code": """class Student
{
    public string Name { get; private set; }
    public int Grade { get; private set; }
    public int Year { get; private set; }

    // باني كامل
    public Student(string name, int grade, int year)
    {
        Name = name;
        Grade = grade;
        Year = year;
    }

    // باني أبسط: طالب جديد بلا درجة بعد
    public Student(string name)
    {
        Name = name;
        Grade = 0;
        Year = 1;
    }

    // this للتمييز عند تطابق الأسماء
    public void Rename(string Name)
    {
        this.Name = Name;   // حقل الكلاس = المعامل
    }
}

class Program
{
    static void Main()
    {
        Student s1 = new Student(\"ملك\", 95, 3);
        Student s2 = new Student(\"عمر\");      // الباني الأبسط
        Console.WriteLine($\"{s1.Name} - سنة {s1.Year} - {s1.Grade}\");
        Console.WriteLine($\"{s2.Name} - سنة {s2.Year} - {s2.Grade}\");
    }
}""",
  "codeExplanation": {
    "ar": [
      "public Student(...) بلا نوع إرجاع؛ وجود حتى void يحوله لدالة عادية لا باني.",
      "بوجود باني بمعاملات، يرفض new Student() بلا معاملات ما لم تعرّف بانيًا فارغًا.",
      "overloading: بانيان بنفس الاسم يفرق بينهما عدد المعاملات وأنواعها.",
      "الباني الأبسط يملأ قيمًا افتراضية معقولة: درجة صفر وسنة أولى.",
      "this.Name = Name: اليسار حقل الكلاس، واليمين معامل الدالة.",
      "كل كائن يمر ببانيه مرة واحدة عند الميلاد فقط ولا يمكن استدعاؤه لاحقًا."
    ],
    "en": [
      "public Student(...) has no return type; adding even void turns it into an ordinary method, not a constructor.",
      "With a parameterized constructor present, parameterless new Student() is refused unless you define an empty one.",
      "Overloading: two same-named constructors told apart by parameter count and types.",
      "The simpler constructor fills sensible defaults: zero grade and first year.",
      "this.Name = Name: the left is the class field, the right the method parameter.",
      "Each object passes through its constructor once at birth; it can never be called again."
    ]
  },
  "commonMistakes": {
    "ar": [
      "كتابة void قبل اسم الباني فيصبح دالة عادية لا تعمل عند new.",
      "اسم الباني لا يطابق اسم الكلاس تمامًا بما فيه حالة الأحرف.",
      "نسيان this عند تطابق اسم المعامل مع الحقل فيعيّن المعامل نفسه لنفسه.",
      "تعريف باني بمعاملات ثم دهشة من فشل new Student() الفارغ.",
      "منطق ثقيل داخل الباني كقراءة ملفات؛ أبقِ الإنشاء خفيفًا وسريعًا."
    ],
    "en": [
      "Writing void before the constructor name, turning it into an ordinary method that never runs on new.",
      "A constructor name not matching the class name exactly, case included.",
      "Forgetting this when parameter and field names collide, so the parameter assigns itself.",
      "Defining a parameterized constructor then wondering why empty new Student() fails.",
      "Heavy logic inside the constructor like file reading; keep creation light and fast."
    ]
  },
  "exercise": {
    "ar": "أضف لكلاس Book السابق ثلاثة بناة: كامل (عنوان ومؤلف وصفحات)، وجزئي (عنوان ومؤلف فقط بافتراض 100 صفحة)، وعنوان فقط (مؤلف \"غير معروف\"). أنشئ ثلاثة كتب بواحد من كل، واطبع بياناتها وتأكد من القيم الافتراضية.",
    "en": "Add three constructors to your previous Book class: full (title, author, pages), partial (title and author only, defaulting to 100 pages), and title-only (author \"unknown\"). Create three books, one per constructor, print their data, and verify the defaults."
  },
  "summary": {
    "ar": "الباني يهيئ الكائن لحظة ميلاده: باسم الكلاس بلا نوع إرجاع، ويتعدد بـ overloading لتسهيلات الإنشاء، وthis يفرق الحقل عن المعامل. كائن يولد مكتملًا أفضل من كائن يُرمم لاحقًا.",
    "en": "The constructor initializes the object at birth: class-named with no return type, multiplied via overloading for creation conveniences, with this telling field from parameter. An object born complete beats one repaired later."
  }
},
{
  "explanation": {
    "ar": "الوراثة (Inheritance) تتيح لكلاس أن يرث كلاسًا آخر فيكتسب حقوله ودواله دفعة واحدة دون إعادة كتابة. الكلاس الموروث منه يسمى الأب (base) والوارث يسمى الابن (derived)، والصيغة class Son : Father. الفكرة نمذجة علاقة \"is-a\": الطالب هو شخص، والموظف هو شخص، فيحمل كلاس Person المشترك (الاسم والسن) ويضيف كل ابن خصوصيته. الكلمة base داخل الابن تشير للأب: base.Name تصل لعضوه، وباني الابن يستدعي باني الأب بـ : base(...). وC# تسمح بأب واحد فقط لكل كلاس، عكس بعض اللغات. الوراثة قوية لكنها تُساء كثيرًا: ورّث فقط عندما تكون العلاقة \"is-a\" حقيقية وثابتة، وإلا فالتركيب (composition) أسلم كما سنرى.",
    "en": "Inheritance lets a class inherit another, gaining its fields and methods at once without rewriting. The inherited-from class is the base (parent), the inheritor the derived (child), written class Son : Father. The idea models an \"is-a\" relationship: a Student is a Person, an Employee is a Person, so the Person class carries the shared (name and age) and each child adds its specialty. The word base inside the child points to the parent: base.Name reaches its member, and the child's constructor calls the parent's with : base(...). C# allows only one base class per class, unlike some languages. Inheritance is powerful yet often misused: inherit only when the \"is-a\" relationship is genuine and stable; otherwise composition is safer, as we will see."
  },
  "code": """class Person
{
    public string Name { get; set; }
    public int Age { get; set; }

    public Person(string name, int age)
    {
        Name = name;
        Age = age;
    }

    public void Introduce()
    {
        Console.WriteLine($\"أنا {Name}، عمري {Age}\");
    }
}

class Student : Person
{
    public string Major { get; set; }

    public Student(string name, int age, string major)
        : base(name, age)      // استدعاء باني الأب
    {
        Major = major;
    }

    public void Study()
    {
        Console.WriteLine($\"{Name} يذاكر {Major}\");
    }
}

class Program
{
    static void Main()
    {
        Student s = new Student(\"ملك\", 19, \"علوم الحاسب\");
        s.Introduce();   // موروثة من Person
        s.Study();       // خاصة بـ Student
        Console.WriteLine(s.Age);   // حقل الأب متاح
    }
}""",
  "codeExplanation": {
    "ar": [
      "class Student : Person: كل ما هو public في Person صار جزءًا من Student.",
      "الابن يرث الاسم والسن وIntroduce دون كتابتها مجددًا.",
      ": base(name, age) يمرر للأب ما يحتاجه قبل تشغيل جسم باني الابن.",
      "الابن يضيف Major وStudy: التخصص الذي يبرر وجوده ككلاس مستقل.",
      "كائن Student يصلح حيث يطلب Person: هذه ثمرة العلاقة is-a.",
      "لو احتاج الأب تعديلًا مشتركًا، تعديل واحد يصل كل الأبناء تلقائيًا."
    ],
    "en": [
      "class Student : Person: everything public in Person becomes part of Student.",
      "The child inherits Name, Age, and Introduce without rewriting them.",
      ": base(name, age) passes the parent what it needs before the child's constructor body runs.",
      "The child adds Major and Study: the specialty justifying it as its own class.",
      "A Student object works wherever a Person is requested: that is the fruit of is-a.",
      "If the parent needs a shared change, one edit reaches all children automatically."
    ]
  },
  "commonMistakes": {
    "ar": [
      "وراثة بلا علاقة is-a حقيقية، كأن يرث Car من Wheel؛ العجلة جزء لا نوع.",
      "نسيان : base(...) فيفشل الترجمة عندما لا يوجد باني أب فارغ.",
      "محاولة وراثة أكثر من كلاس؛ C# تسمح بأب واحد فقط.",
      "توقع وراثة الأعضاء private؛ تبقى حبيسة الأب إلا عبر بواباته العامة.",
      "سلاسل وراثة عميقة (حفيد حفيد حفيد) يستحيل تتبعها؛ مستويان يكفيان غالبًا."
    ],
    "en": [
      "Inheriting with no genuine is-a relationship, like Car inheriting Wheel; a wheel is a part, not a kind.",
      "Forgetting : base(...), failing compilation when the parent has no parameterless constructor.",
      "Trying to inherit multiple classes; C# permits only one parent.",
      "Expecting private members to be inherited; they stay locked in the parent except through its public gates.",
      "Deep inheritance chains (great-great-grandchildren) impossible to follow; two levels usually suffice."
    ]
  },
  "exercise": {
    "ar": "صمم كلاس Vehicle بالحقول Brand وSpeed ودالة Move()، ثم ابنِ Car يضيف Doors وMotorcycle يضيف HasSidecar، كلاهما يرث Vehicle ويستدعي بانيه. أنشئ كائنًا من كل، واطبع تقريرًا يظهر الموروث والخاص. أضف دالة Describe() للأب تعيد وصفًا عامًا.",
    "en": "Design a Vehicle class with fields Brand and Speed and a Move() method, then build Car adding Doors and Motorcycle adding HasSidecar, both inheriting Vehicle and calling its constructor. Create one object of each, print a report showing inherited and specific members, and add a Describe() method to the parent returning a general description."
  },
  "summary": {
    "ar": "الوراثة بـ : تنقل أعضاء الأب للابن فتنموذج علاقة is-a وتمنع التكرار، وbase تصل الأب وتستدعي بانيه. أب واحد فقط في C#، ولا وراثة بلا علاقة منطقية حقيقية.",
    "en": "Inheritance via : moves parent members to the child, modeling is-a and preventing repetition, with base reaching the parent and calling its constructor. One parent only in C#, and no inheritance without a genuine logical relationship."
  }
}
]
