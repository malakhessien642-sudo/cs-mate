# -*- coding: utf-8 -*-
# Expanded content for C# lessons 18-20
UPDATES = [
{
  "explanation": {
    "ar": "تعدد الأشكال (Polymorphism) يعني \"نفس الاستدعاء، سلوك مختلف حسب الكائن الفعلي\". الأساس ثلاث كلمات: virtual على دالة الأب يعلنها قابلة لإعادة التعريف، وoverride على دالة الابن يعيد كتابتها بسلوكه الخاص، وnew (الأقل استخدامًا) يخفي دالة الأب دون ربط حقيقي. السحر يظهر عند التعامل مع كائنات الأبناء عبر مرجع من نوع الأب: قائمة من نوع Person تحمل طلابًا وموظفين، واستدعاء Introduce() على كل عنصر ينفذ نسخة الابن الصحيحة تلقائيًا رغم أن نوع المرجع واحد. هذا يتيح كودًا عامًا يعمل مع أنواع لم تُكتب بعد: أضف كلاسًا جديدًا يرث ويعيد التعريف، ويعمل معه الكود القديم دون تعديل سطر واحد فيه.",
    "en": "Polymorphism means \"same call, different behavior depending on the actual object\". The foundation is three words: virtual on a parent method declares it redefinable, override on the child's method rewrites it with its own behavior, and new (less used) hides the parent's method without true binding. The magic appears when handling child objects through a parent-typed reference: a list of Person holding students and employees, where calling Introduce() on each element runs the correct child version automatically despite the single reference type. This enables general code working with types not yet written: add a new class that inherits and overrides, and old code works with it without changing a single line."
  },
  "code": """class Shape
{
    public virtual double Area()
    {
        return 0;
    }

    public virtual string Describe()
    {
        return \"شكل عام\";
    }
}

class Circle : Shape
{
    public double Radius { get; set; }
    public Circle(double r) { Radius = r; }

    public override double Area()
    {
        return Math.PI * Radius * Radius;
    }

    public override string Describe()
    {
        return $\"دائرة نصف قطرها {Radius}\";
    }
}

class Rectangle : Shape
{
    public double W { get; set; }
    public double H { get; set; }
    public Rectangle(double w, double h) { W = w; H = h; }

    public override double Area() { return W * H; }
    public override string Describe() { return $\"مستطيل {W}×{H}\"; }
}

class Program
{
    static void Main()
    {
        List<Shape> shapes = new List<Shape>
        {
            new Circle(3),
            new Rectangle(4, 5),
            new Circle(1)
        };

        foreach (Shape s in shapes)
        {
            // نفس السطر، سلوك مختلف لكل كائن
            Console.WriteLine($\"{s.Describe()}، المساحة: {s.Area():F2}\");
        }
    }
}""",
  "codeExplanation": {
    "ar": [
      "virtual في الأب إذن رسمي: \"يمكن للأبناء إعادة تعريفي\".",
      "override في الابن إلزامي لإعادة التعريف؛ بلاها تخفي الدالة فقط وتنكسر الفكرة.",
      "قائمة من نوع Shape تحمل أي وريث لها: هذه مرونة مرجع الأب.",
      "s.Area() تستدعي نسخة النوع الحقيقي للكائن (Circle أو Rectangle) لا نوع المرجع.",
      "المترجم يربط الاستدعاء بالنسخة الصحيحة وقت التشغيل، وهو ما يسمى الربط الديناميكي.",
      ":F2 تنسيق طباعة برقمين عشريين.",
      "إضافة Triangle لاحقًا لا تتطلب تعديل حلقة الطباعة إطلاقًا."
    ],
    "en": [
      "virtual in the parent is formal permission: \"children may redefine me\".",
      "override in the child is mandatory for redefinition; without it the method merely hides and the idea breaks.",
      "A Shape-typed list holds any of its descendants: this is parent-reference flexibility.",
      "s.Area() calls the object's real type version (Circle or Rectangle), not the reference type's.",
      "The compiler binds the call to the right version at runtime, known as dynamic binding.",
      ":F2 is a print format with two decimal places.",
      "Adding Triangle later requires zero changes to the printing loop."
    ]
  },
  "commonMistakes": {
    "ar": [
      "نسيان virtual في الأب فترفض override في الابن الترجمة.",
      "استخدام new بدل override دون قصد فيستدعى سلوك الأب عبر مرجع الأب.",
      "توقيع الدالة في الابن مختلف عن الأب (معاملات مختلفة) فتصبح دالة جديدة لا override.",
      "الخلط بين overloading (نفس الاسم معاملات مختلفة) وoverriding (إعادة تعريف وراثية).",
      "تعدد أشكال بلا حاجة؛ لا تجعل كل شيء virtual احترازيًا."
    ],
    "en": [
      "Forgetting virtual in the parent, so the child's override fails compilation.",
      "Using new instead of override unintentionally, invoking parent behavior through a parent reference.",
      "The child's method signature differing from the parent's (different parameters), becoming a new method rather than an override.",
      "Mixing up overloading (same name, different parameters) with overriding (inheritance-based redefinition).",
      "Polymorphism without need; do not make everything virtual precautionarily."
    ]
  },
  "exercise": {
    "ar": "صمم كلاس Employee بدالة virtual CalculatePay()، وورث منه HourlyEmployee (الأجر = الساعات × سعر الساعة) وSalariedEmployee (راتب شهري ثابت). املأ قائمة من نوع Employee بمزيج من الاثنين، واطبع راتب كل واحد بحلقة واحدة، ولاحظ أن الكود لا يعرف نوع كل كائن ولا يحتاج أن يعرف.",
    "en": "Design an Employee class with a virtual CalculatePay() method, then inherit HourlyEmployee (pay = hours × hourly rate) and SalariedEmployee (fixed monthly salary). Fill an Employee-typed list with a mix of both and print each one's pay in a single loop, noting the code neither knows nor needs each object's type."
  },
  "summary": {
    "ar": "تعدد الأشكال يربط الاستدعاء بالسلوك الحقيقي وقت التشغيل: virtual يفتح الباب وoverride يعيد التعريف. مرجع الأب يجمع الأبناء في قائمة واحدة، والكود العام يرحّب بأنواع مستقبلية بلا تعديل.",
    "en": "Polymorphism binds the call to the real behavior at runtime: virtual opens the door and override redefines. A parent reference gathers children in one list, and general code welcomes future types unchanged."
  }
},
{
  "explanation": {
    "ar": "الكلاس المجرد (abstract class) قالب ناقص لا يصنع كائنات بنفسه بل يُورَّث فقط: يحمل ما هو مشترك جاهزًا، ويترك ما يختلف دوال abstract بلا جسم يجب على كل ابن تنفيذها. الواجهة (interface) عقد خالص: أسماء دوال وخصائص بلا أي تنفيذ (تقليديًا)، وأي كلاس يوقّعها يلتزم بتنفيذ كل ما فيها. الفرق العملي بينهما: الكلاس المجرد للأقارب الذين يتشاركون كودًا وبيانات (is-a مع تفاصيل مشتركة)، والواجهة لقدرة مستقلة يمكن لأي كلاس اكتسابها مهما كان نسبه، والكلاس يوقّع عدة واجهات بينما يرث كلاسًا واحدًا. الواجهات تُسمى عادة بحرف I ثم صفة: IDrawable وIPrintable وIComparable. كلاهما يحقق تعدد الأشكال ويجعل الكود يعتمد على العقود لا التفاصيل.",
    "en": "An abstract class is an incomplete template that makes no objects itself and is only inherited: it carries the shared parts ready-made and leaves the differing parts as bodiless abstract methods every child must implement. An interface is a pure contract: method and property names with no implementation (traditionally), and any class signing it commits to implementing everything in it. The practical difference: abstract classes suit relatives sharing code and data (is-a with shared details), while interfaces suit an independent capability any class can gain whatever its lineage, and a class may sign many interfaces but inherit only one class. Interfaces are conventionally named with I then an adjective: IDrawable, IPrintable, IComparable. Both achieve polymorphism and make code depend on contracts, not details."
  },
  "code": """// واجهة: عقد قدرة
interface IPayable
{
    double CalculatePay();
}

// كلاس مجرد: قاعدة مشتركة
abstract class Employee : IPayable
{
    public string Name { get; set; }

    public Employee(string name) { Name = name; }

    // مشترك جاهز
    public void ClockIn()
    {
        Console.WriteLine($\"{Name} سجّل حضوره\");
    }

    // مجرد: كل ابن ينفذه بطريقته
    public abstract double CalculatePay();
}

class HourlyEmployee : Employee
{
    public double Hours { get; set; }
    public double Rate { get; set; }

    public HourlyEmployee(string name, double hours, double rate)
        : base(name) { Hours = hours; Rate = rate; }

    public override double CalculatePay() { return Hours * Rate; }
}

class Manager : Employee
{
    public double Salary { get; set; }

    public Manager(string name, double salary)
        : base(name) { Salary = salary; }

    public override double CalculatePay() { return Salary; }
}

class Program
{
    static void Main()
    {
        List<IPayable> staff = new List<IPayable>
        {
            new HourlyEmployee(\"ملك\", 160, 50),
            new Manager(\"عمر\", 15000)
        };
        foreach (IPayable p in staff)
            Console.WriteLine(p.CalculatePay());
        // new Employee(\"x\");  // خطأ: المجرد لا يُنشأ
    }
}""",
  "codeExplanation": {
    "ar": [
      "IPayable عقد: من يوقعه يعد بدالة CalculatePay تعيد double.",
      "abstract class Employee: لا يمكن إنشاء كائن منه مباشرة أبدًا.",
      "ClockIn دالة عادية جاهزة يرثها كل الأبناء كما هي.",
      "abstract double CalculatePay() بلا جسم ولا أقواس: التوقيع فقط والتنفيذ على الأبناء.",
      "Employee : IPayable توقيع الواجهة، والوفاء بالعقد يتم في الأبناء عبر override للدالة المجردة.",
      "قائمة IPayable تجمع كل من وقّع العقد مهما اختلفت أنسابهم."
    ],
    "en": [
      "IPayable is a contract: whoever signs promises a CalculatePay method returning double.",
      "abstract class Employee can never be instantiated directly.",
      "ClockIn is an ordinary ready method all children inherit as is.",
      "abstract double CalculatePay() has no body and no braces: the signature only, with implementation on the children.",
      "Employee : IPayable signs the interface, and honoring the contract happens in the children via overriding the abstract method.",
      "An IPayable list gathers every contract signer whatever their lineages."
    ]
  },
  "commonMistakes": {
    "ar": [
      "محاولة new على كلاس مجرد فيرفض المترجم.",
      "ابن لا ينفذ كل دوال الواجهة فيرفض الترجمة حتى يكتمل العقد.",
      "وضع حقول بيانات داخل interface؛ الواجهات للعقود لا للحالة.",
      "اختيار abstract بينما الواجهة تكفي: لا تنفيذ مشترك يعني واجهة.",
      "نسيان override عند تنفيذ الدالة المجردة الموروثة."
    ],
    "en": [
      "Trying new on an abstract class, refused by the compiler.",
      "A child not implementing every interface method, refused compilation until the contract completes.",
      "Placing data fields inside an interface; interfaces are for contracts, not state.",
      "Choosing abstract when an interface suffices: no shared implementation means interface.",
      "Forgetting override when implementing an inherited abstract method."
    ]
  },
  "exercise": {
    "ar": "صمم واجهة IShape بدالة Area() ودالة Perimeter()، وكلاسًا مجردًا ShapeBase يوقّعها ويضيف خاصية Name ودالة PrintInfo() جاهزة تطبع الاسم والمساحة. ثم نفّذ Circle وSquare وTriangle، واملأ قائمة IShape واطبع معلومات كل شكل.",
    "en": "Design an IShape interface with Area() and Perimeter() methods, and an abstract ShapeBase class signing it while adding a Name property and a ready PrintInfo() method printing name and area. Then implement Circle, Square, and Triangle, fill an IShape list, and print each shape's info."
  },
  "summary": {
    "ar": "الكلاس المجرد قاعدة ناقصة للأقارب: مشترك جاهز ومجرد يفرض التنفيذ. الواجهة عقد قدرة خالص يجمع غير الأقارب، والكلاس يوقع عدة واجهات. كلاهما يبني كودًا يعتمد على العقود.",
    "en": "An abstract class is an incomplete base for relatives: ready shared parts plus abstract members forcing implementation. An interface is a pure capability contract gathering non-relatives, and a class may sign many. Both build code depending on contracts."
  }
},
{
  "explanation": {
    "ar": "التركيب (Composition) بديل الوراثة الأذكى غالبًا: بدل أن تقول \"السيارة هي مركبة\" تقول \"السيارة لها محرك\". علاقة has-a: الكلاس يملك كائنًا من كلاس آخر كحقل فيه، فيعيد استخدام قدراته بتفويض المهام إليه. لماذا يتفوق على الوراثة أحيانًا؟ الوراثة تربط الابن بالأب رباطًا صلبًا: أي تغيير في الأب يهز كل الأبناء، والعلاقة ثابتة مدى الحياة. التركيب مرن: تستبدل المكوّن بآخر حتى أثناء التشغيل، وتجمع عدة مكونات بلا سقف (الوراثة أب واحد فقط)، وكل مكوّن يُختبر ويُطور مستقلًا. القاعدة المشهورة: \"فضّل التركيب على الوراثة\". ورّث عندما تكون is-a حقيقية ومستقرة، وركّب عندما تكون العلاقة has-a أو \"يستخدم\" أو قابلة للتغيير.",
    "en": "Composition is often the smarter alternative to inheritance: instead of saying \"a car is a vehicle\" you say \"a car has an engine\". A has-a relationship: the class owns an object of another class as a field, reusing its capabilities by delegating tasks to it. Why does it beat inheritance sometimes? Inheritance chains child to parent rigidly: any parent change shakes every child, and the relationship is fixed for life. Composition is flexible: swap a component for another even at runtime, combine several components with no ceiling (inheritance allows one parent only), and each component is tested and developed independently. The famous rule: \"favor composition over inheritance\". Inherit when is-a is genuine and stable; compose when the relationship is has-a, \"uses\", or changeable."
  },
  "code": """// مكونات مستقلة
class Engine
{
    public int HorsePower { get; set; }
    public Engine(int hp) { HorsePower = hp; }
    public void Start()
    {
        Console.WriteLine($\"المحرك {HorsePower} حصان يعمل\");
    }
}

class Gps
{
    public void Navigate(string destination)
    {
        Console.WriteLine($\"التوجيه إلى {destination}\");
    }
}

// التركيب: السيارة لها محرك ولها ملاحة
class Car
{
    private Engine engine;      // has-a
    private Gps gps;            // has-a
    public string Brand { get; set; }

    public Car(string brand, Engine engine, Gps gps)
    {
        Brand = brand;
        this.engine = engine;
        this.gps = gps;
    }

    public void Drive(string destination)
    {
        engine.Start();           // تفويض للمكوّن
        gps.Navigate(destination);
        Console.WriteLine($\"{Brand} في الطريق!\");
    }
}

class Program
{
    static void Main()
    {
        Engine v6 = new Engine(300);
        Gps gps = new Gps();
        Car car = new Car(\"تويوتا\", v6, gps);
        car.Drive(\"الجامعة\");

        // استبدال المكوّن بسهولة
        Car electric = new Car(\"تسلا\", new Engine(450), gps);
        electric.Drive(\"المطار\");
    }
}""",
  "codeExplanation": {
    "ar": [
      "Engine وGps كلاسان مستقلان يمكن اختبارهما واستخدامهما في أي مكان.",
      "Car تحملهما كحقلين private: امتلاك داخلي بلا وراثة من أي منهما.",
      "حقن المكونات عبر الباني يجعل Car مرنة: أي محرك يناسبها.",
      "Drive تفوّض: لا تعرف Car كيف يعمل المحرك، فقط تطلب منه العمل.",
      "استبدال Engine بآخر أقوى لسيارة أخرى تم بسطر واحد دون مساس بكود Car.",
      "لو احتجنا Gps بخريطة مختلفة غدًا، نمرر نوعًا جديدًا يحقق نفس الوظيفة."
    ],
    "en": [
      "Engine and Gps are independent classes, testable and usable anywhere.",
      "Car holds them as two private fields: internal ownership with no inheritance from either.",
      "Injecting components through the constructor makes Car flexible: any engine fits.",
      "Drive delegates: Car knows not how the engine works, only asks it to work.",
      "Swapping the engine for a stronger one in another car took one line, untouched Car code.",
      "If we need a different-map Gps tomorrow, we pass a new type fulfilling the same job."
    ]
  },
  "commonMistakes": {
    "ar": [
      "وراثة لمجرد إعادة استخدام كود؛ إعادة الاستخدام وظيفة التركيب.",
      "إنشاء المكونات داخل الكلاس بـ new صريح فيصبح الاستبدال مستحيلًا؛ مررها عبر الباني.",
      "كشف المكونات public فيتجاوز الخارج قواعد الكلاس المالك.",
      "تفويض أعمى يعيد تغليف كل دوال المكون بلا إضافة؛ فوّض ما يخدم واجهة كلاسك فقط.",
      "الخوف من كثرة الكلاسات الصغيرة؛ عشرة كلاسات مركزة خير من كلاس واحد متضخم."
    ],
    "en": [
      "Inheriting merely to reuse code; reuse is composition's job.",
      "Creating components inside the class with explicit new, making swapping impossible; pass them through the constructor.",
      "Exposing components as public, letting outsiders bypass the owning class's rules.",
      "Blind delegation rewrapping every component method with no added value; delegate only what serves your class's interface.",
      "Fearing many small classes; ten focused classes beat one bloated class."
    ]
  },
  "exercise": {
    "ar": "صمم نظام كمبيوتر بالتركيب: كلاس Processor وRAM وStorage مستقلة، وكلاس Computer يملكها جميعًا عبر بانيه، مع دالة Specs() تطبع المواصفات ودالة Run() تفوّض للمعالج. أنشئ جهازين بمكونات مختلفة تمامًا دون تعديل كلاس Computer.",
    "en": "Design a computer system with composition: independent Processor, RAM, and Storage classes, and a Computer class owning all three through its constructor, with a Specs() method printing the specs and a Run() method delegating to the processor. Build two machines with completely different components without touching the Computer class."
  },
  "summary": {
    "ar": "التركيب يبني الكلاس من مكونات يملكها (has-a) ويفوض إليها، مرن الاستبدال ومتعدد المكونات وسليم الاختبار. \"فضّل التركيب على الوراثة\" قاعدة تصميم خالدة.",
    "en": "Composition builds a class from components it owns (has-a) and delegates to, with flexible swapping, unlimited components, and sound testing. \"Favor composition over inheritance\" is a timeless design rule."
  }
}
]
