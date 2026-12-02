from tracklib import *
L = []
def add(*a): L.append(a)
add("مقدمة في TypeScript","Introduction to TypeScript",
"TypeScript هي JavaScript مع أنواع بيانات ثابتة. تكتب كود .ts ثم يحوله المترجم tsc إلى JavaScript عادي. فائدتها اكتشاف الأخطاء وأنت تكتب قبل تشغيل البرنامج.",
"TypeScript is JavaScript with static types. You write .ts code and the tsc compiler turns it into plain JavaScript. Its benefit is catching mistakes while you type, before the program runs.",
'// install: npm install -g typescript\n// compile: tsc hello.ts\nconst message: string = "Hello, TypeScript";\nconsole.log(message);\n\n// message = 42;  // error: number is not a string',
["الأنواع تُكتب بعد النقطتين.","الخطأ يظهر في المحرر قبل التشغيل.","الملف الناتج JavaScript يعمل في أي مكان."],
["Types are written after a colon.","The error shows in the editor before running.","The output file is JavaScript that runs anywhere."],
["الاعتقاد أن TypeScript تعمل مباشرة في المتصفح بدون ترجمة.","تجاهل أخطاء المحرر.","كتابة الأنواع بحروف كبيرة مثل String."],
["Thinking TypeScript runs in the browser without compiling.","Ignoring editor errors.","Writing types capitalized like String."],
"اكتب متغيرًا نصيًا لاسمك ورقميًا لعمرك مع الأنواع، ثم اطبعهما.","Write a string variable for your name and a number for your age with types, then print them.",
"TypeScript تضيف أنواعًا ثابتة فوق JavaScript وتترجم إليها.","TypeScript adds static types on top of JavaScript and compiles to it.")
add("الأنواع الأساسية","Basic Types",
"الأنواع الأساسية: string وnumber وboolean. هناك أيضًا any الذي يعطل الفحص وunknown الأكثر أمانًا، وnull وundefined.",
"Basic types: string, number and boolean. There is also any, which turns checking off, the safer unknown, plus null and undefined.",
'let title: string = "CS Mate";\nlet students: number = 120;\nlet active: boolean = true;\nlet anything: any = 5;\nlet safe: unknown = "text";\n\nconsole.log(title, students, active);',
["كل متغير له نوع واحد.","any يتجاوز الفحص فاستخدمه بحذر.","unknown يجبرك على الفحص قبل الاستخدام."],
["Each variable has one type.","any skips checking so use it carefully.","unknown forces a check before use."],
["الإفراط في استخدام any.","تخزين نص في متغير رقمي.","نسيان أن الأنواع تختفي بعد الترجمة."],
["Overusing any.","Storing text in a number variable.","Forgetting types disappear after compiling."],
"عرّف ثلاثة متغيرات بأنواع مختلفة وجرّب إسناد قيمة بنوع خاطئ لترى الخطأ.","Declare three variables of different types and try a wrong-type assignment to see the error.",
"الأنواع الأساسية تحمي من إسناد قيم غير مناسبة.","Basic types protect you from assigning unsuitable values.")
add("استنتاج النوع","Type Inference",
"TypeScript تستنتج النوع من القيمة الأولية، فلا تحتاج كتابته دائمًا. اكتب النوع صراحة عندما لا توجد قيمة أولية أو لجعل الكود أوضح.",
"TypeScript infers the type from the initial value, so you do not always write it. Add the type yourself when there is no initial value or for clarity.",
'let city = "Cairo";\nlet year = 2026;\nlet scores = [90, 85];\n\nlet later: string;\nlater = "assigned afterwards";\n\nconsole.log(city, year, scores, later);',
["city استُنتج أنه string.","scores استُنتج أنه number[].","later يحتاج نوعًا لأنه بلا قيمة أولية."],
["city is inferred as string.","scores is inferred as number[].","later needs a type because it has no initial value."],
["كتابة النوع في كل مكان بدون حاجة.","ترك متغير بلا نوع وبلا قيمة فيصبح any.","تغيير نوع المتغير بعد استنتاجه."],
["Writing the type everywhere without need.","Leaving a variable with no type and no value, which becomes any.","Changing a variable's type after it is inferred."],
"عرّف متغيرات بدون أنواع ومرّر المؤشر فوقها في المحرر لترى النوع المستنتج.","Declare variables without types and hover over them in the editor to see the inferred type.",
"الاستنتاج يقلل الكتابة ويحافظ على الأمان.","Inference reduces typing while keeping safety.")
add("المصفوفات والـ tuple","Arrays and Tuples",
"المصفوفة المكتوبة تحدد نوع عناصرها مثل number[]. أما tuple فمصفوفة بطول ثابت وأنواع محددة لكل موضع.",
"A typed array fixes its element type, like number[]. A tuple is an array with a fixed length and a specific type per position.",
'let nums: number[] = [1, 2, 3];\nnums.push(4);\n\nlet user: [string, number] = ["Malak", 19];\nconsole.log(user[0], user[1]);\nconsole.log(nums.length);',
["number[] تقبل أرقامًا فقط.","tuple يحدد نوع كل موضع بالترتيب.","push تضيف عنصرًا في النهاية."],
["number[] accepts numbers only.","A tuple fixes the type of each position in order.","push adds an element at the end."],
["دفع نص داخل مصفوفة أرقام.","ترتيب خاطئ لقيم tuple.","استخدام tuple حيث تكفي مصفوفة."],
["Pushing text into a number array.","Wrong order of tuple values.","Using a tuple where an array is enough."],
"عرّف tuple لمنتج: اسم وسعر وصحة المخزون.","Define a tuple for a product: name, price and in-stock flag.",
"المصفوفات والـ tuple تصف مجموعات البيانات بدقة.","Arrays and tuples describe collections of data precisely.")
add("التعداد enum","Enums",
"enum يعرّف مجموعة ثوابت لها أسماء مفهومة بدل أرقام أو نصوص مبعثرة، مثل أيام الأسبوع أو حالات الطلب.",
"An enum defines a set of named constants instead of scattered numbers or strings, like weekdays or order statuses.",
'enum Status {\n  Pending,\n  Shipped,\n  Delivered\n}\n\nlet s: Status = Status.Shipped;\nconsole.log(s);\nconsole.log(Status[s]);',
["القيم تبدأ من 0 تلقائيًا.","Status.Shipped تعطي 1.","Status[1] تعطي الاسم Shipped."],
["Values start at 0 automatically.","Status.Shipped gives 1.","Status[1] gives the name Shipped."],
["الاعتماد على الأرقام مباشرة بدل الأسماء.","تغيير ترتيب enum بعد حفظ قيمه في قاعدة بيانات.","وضع فاصلة منقوطة بعد الأعضاء."],
["Using raw numbers instead of names.","Reordering an enum after its values were stored.","Putting semicolons after members."],
"عرّف enum لاتجاهات Up وDown وLeft وRight واستخدمه في دالة.","Define an enum for Up, Down, Left, Right and use it in a function.",
"enum يعطي أسماء واضحة لمجموعة قيم محددة.","An enum gives clear names to a fixed set of values.")
add("أنواع الدوال","Typing Functions",
"نحدد نوع كل معامل ونوع القيمة المرجعة بعد الأقواس. void لدالة لا ترجع شيئًا. TypeScript تتحقق من عدد ونوع المعاملات عند الاستدعاء.",
"We type each parameter and the return value after the parentheses. void means nothing is returned. TypeScript checks the count and type of arguments at the call.",
'function add(a: number, b: number): number {\n  return a + b;\n}\n\nconst greet = (name: string): void => {\n  console.log("Hi " + name);\n};\n\nconsole.log(add(2, 3));\ngreet("Malak");',
["a و b أرقام والناتج رقم.","الدالة السهمية يمكن كتابة نوعها أيضًا.","add(2, \"3\") سيعطي خطأ."],
["a and b are numbers and the result is a number.","Arrow functions can be typed too.","add(2, \"3\") would be an error."],
["نسيان نوع القيمة المرجعة والاعتماد على any.","تمرير عدد معاملات خاطئ.","إرجاع نوع مختلف عن المعلن."],
["Skipping the return type and relying on any.","Passing the wrong number of arguments.","Returning a different type than declared."],
"اكتب دالة تأخذ نصًا ورقمًا وترجع النص مكررًا بعدد المرات.","Write a function taking a string and a number that returns the text repeated that many times.",
"أنواع الدوال تمنع استدعاءات خاطئة قبل التشغيل.","Function types stop wrong calls before running.")
add("معاملات اختيارية وافتراضية","Optional and Default Parameters",
"علامة ? تجعل المعامل اختياريًا ويكون نوعه مع undefined. القيمة الافتراضية تُستخدم عندما لا يُمرَّر المعامل. معاملات rest تجمع الباقي في مصفوفة.",
"A ? makes a parameter optional, so it may be undefined. A default value is used when the argument is missing. Rest parameters gather the remainder into an array.",
'function hello(name: string, title?: string): string {\n  return title ? title + " " + name : name;\n}\nfunction power(x: number, p: number = 2): number {\n  return x ** p;\n}\nfunction total(...nums: number[]): number {\n  return nums.reduce((a, b) => a + b, 0);\n}\nconsole.log(hello("Malak"), power(5), total(1, 2, 3));',
["title? اختياري.","p تساوي 2 إذا لم تُمرر.","...nums تجمع أي عدد من الأرقام."],
["title? is optional.","p equals 2 if not passed.","...nums collects any number of numbers."],
["وضع معامل اختياري قبل معامل إجباري.","نسيان فحص undefined قبل استخدام المعامل الاختياري.","الخلط بين ? والقيمة الافتراضية."],
["Putting an optional parameter before a required one.","Forgetting to check undefined before using an optional parameter.","Mixing up ? and a default value."],
"اكتب دالة تجمع أي عدد من الأرقام بمعامل rest.","Write a function that sums any number of numbers with a rest parameter.",
"المعاملات الاختيارية والافتراضية تجعل الدوال مرنة.","Optional and default parameters make functions flexible.")
add("أنواع الاتحاد","Union Types",
"نوع الاتحاد يسمح بأكثر من نوع باستخدام |. مثل string | number. للتعامل معه بأمان نفحص النوع قبل الاستخدام.",
"A union type allows more than one type using |, such as string | number. To use it safely, check the type first.",
'function show(id: string | number): string {\n  if (typeof id === "string") {\n    return id.toUpperCase();\n  }\n  return "#" + id.toFixed(0);\n}\nconsole.log(show("abc"), show(42));',
["id قد يكون نصًا أو رقمًا.","typeof تفحص النوع وقت التشغيل.","داخل if يعرف المترجم أنه string."],
["id may be a string or a number.","typeof checks the type at run time.","Inside the if, the compiler knows it is a string.","."][:3],
["استخدام دالة نص على نوع قد يكون رقمًا.","نسيان الفحص قبل الاستخدام.","كتابة & بدل | ."],
["Using a string method on a value that may be a number.","Forgetting the check before use.","Writing & instead of |."],
"اكتب دالة تقبل number | string وتطبع طولها أو مربعها حسب النوع.","Write a function accepting number | string that prints length or square depending on type.",
"الاتحاد يعبر عن قيم متعددة الأنواع مع فحص آمن.","Unions express multi-type values with safe checking.")
add("الأنواع الحرفية والأسماء المستعارة","Literal Types and Aliases",
"النوع الحرفي يقيد المتغير بقيم محددة مثل \"left\" | \"right\". type تعطي اسمًا لنوع مركب لإعادة استخدامه.",
"A literal type limits a variable to specific values such as \"left\" | \"right\". type gives a name to a complex type so you can reuse it.",
'type Direction = "left" | "right";\ntype ID = string | number;\n\nlet d: Direction = "left";\nlet userId: ID = 101;\n\nfunction move(dir: Direction) {\n  console.log("Moving " + dir);\n}\nmove(d);',
["Direction يقبل قيمتين فقط.","ID اسم بديل لاتحاد.","move(\"up\") سيعطي خطأ."],
["Direction accepts only two values.","ID is an alias for a union.","move(\"up\") would be an error."],
["كتابة قيمة بحروف مختلفة عن المسموح.","تكرار نفس الاتحاد بدل إنشاء alias.","الخلط بين نوع حرفي ومتغير."],
["Writing a value that differs in case from the allowed ones.","Repeating the same union instead of an alias.","Confusing a literal type with a variable."],
"عرّف alias للأدوار admin | user | guest واستخدمه في دالة.","Define an alias for roles admin | user | guest and use it in a function.",
"الأنواع الحرفية والـ alias تجعل القيم المسموحة صريحة.","Literal types and aliases make allowed values explicit.")
add("الواجهات interface","Interfaces",
"interface تصف شكل الكائن: أسماء الخصائص وأنواعها. أي كائن يطابق الشكل مقبول. الخاصية الاختيارية تُكتب بـ ? والقراءة فقط بـ readonly.",
"An interface describes the shape of an object: property names and types. Any object matching the shape is accepted. Optional properties use ? and read-only use readonly.",
'interface User {\n  readonly id: number;\n  name: string;\n  email?: string;\n}\n\nconst u: User = { id: 1, name: "Malak" };\nconsole.log(u.name);\n// u.id = 2;  // error: read-only',
["id للقراءة فقط.","email اختيارية.","الكائن يجب أن يحتوي الخصائص المطلوبة."],
["id is read-only.","email is optional.","The object must contain the required properties."],
["نسيان خاصية مطلوبة.","كتابة خاصية زائدة غير معرفة.","محاولة تغيير خاصية readonly."],
["Missing a required property.","Adding an undeclared extra property.","Trying to change a readonly property."],
"عرّف واجهة Product واكتب دالة تطبع منتجًا.","Define a Product interface and write a function that prints a product.",
"الواجهات تصف شكل البيانات وتكشف الأخطاء مبكرًا.","Interfaces describe data shape and reveal errors early.")
add("توريث الواجهات","Extending Interfaces",
"extends تجعل واجهة جديدة ترث خصائص واجهة موجودة وتضيف عليها. يمكن الوراثة من أكثر من واجهة بفواصل.",
"extends lets a new interface inherit properties from an existing one and add more. You can extend several interfaces separated by commas.",
'interface Person {\n  name: string;\n}\ninterface Student extends Person {\n  grade: number;\n}\n\nconst s: Student = { name: "Sara", grade: 95 };\nconsole.log(s.name, s.grade);',
["Student يملك name من Person.","نضيف grade فقط.","الكائن يجب أن يحتوي الخاصيتين."],
["Student gets name from Person.","We add only grade.","The object must contain both properties."],
["إعادة كتابة خصائص الأب بدل الوراثة.","تعارض نوع خاصية مع الأب.","الخلط بين extends في الواجهات والأصناف."],
["Rewriting parent properties instead of extending.","A property type conflicting with the parent.","Mixing interface extends with class extends."],
"عرّف Animal ثم Dog يرث منها ويضيف خاصية breed.","Define Animal and a Dog that extends it and adds a breed property.",
"الوراثة تعيد استخدام تعريفات الأنواع.","Extending reuses type definitions.")
add("الأصناف في TypeScript","Classes",
"الأصناف في TypeScript تضيف أنواعًا للخصائص وتحكمًا بالوصول: public وprivate وprotected. مختصر المُنشئ يعرّف الخصائص مباشرة من المعاملات.",
"TypeScript classes add property types and access control: public, private and protected. A constructor shorthand declares properties right from the parameters.",
'class Account {\n  private balance: number = 0;\n  constructor(public owner: string) {}\n\n  deposit(x: number): void {\n    if (x > 0) this.balance += x;\n  }\n  getBalance(): number {\n    return this.balance;\n  }\n}\nconst a = new Account("Malak");\na.deposit(100);\nconsole.log(a.owner, a.getBalance());',
["public owner في المُنشئ تعرّف الخاصية وتعطيها قيمة.","balance خاصة داخل الصنف فقط.","new ينشئ كائنًا."],
["public owner in the constructor declares and sets the property.","balance is private to the class.","new creates an object."],
["الوصول لعضو private من الخارج.","نسيان this داخل الدوال.","نسيان new عند الإنشاء."],
["Accessing a private member from outside.","Forgetting this inside methods.","Forgetting new when creating."],
"أضف withdraw ترفض مبلغًا أكبر من الرصيد.","Add withdraw that rejects an amount larger than the balance.",
"الأصناف المكتوبة تجمع البيانات والسلوك بأمان.","Typed classes combine data and behavior safely.")
add("تنفيذ الواجهات والأصناف المجردة","Implements and Abstract Classes",
"implements تُلزم الصنف بتنفيذ شكل واجهة. الصنف abstract لا يُنشأ منه كائن مباشرة ويفرض على الأبناء تنفيذ دواله المجردة.",
"implements forces a class to follow an interface. An abstract class cannot be instantiated directly and forces children to implement its abstract methods.",
'interface Printable {\n  print(): void;\n}\nclass Doc implements Printable {\n  print() { console.log("printing doc"); }\n}\n\nabstract class Shape {\n  abstract area(): number;\n}\nclass Square extends Shape {\n  constructor(private s: number) { super(); }\n  area() { return this.s * this.s; }\n}\nnew Doc().print();\nconsole.log(new Square(4).area());',
["Doc يجب أن يعرّف print.","Shape لا يمكن إنشاؤه بـ new.","Square ينفذ area وإلا يظهر خطأ."],
["Doc must define print.","Shape cannot be created with new.","Square implements area or an error appears."],
["نسيان تنفيذ دالة من الواجهة.","محاولة new على صنف abstract.","نسيان super في مُنشئ الابن."],
["Forgetting to implement a method from the interface.","Trying new on an abstract class.","Forgetting super in the child constructor."],
"اجعل Circle يرث Shape وينفذ area.","Make Circle extend Shape and implement area.",
"implements وabstract تفرضان عقودًا واضحة بين الأجزاء.","implements and abstract enforce clear contracts between parts.")
add("الأنواع العامة generics","Generics",
"generics تسمح بكتابة دالة أو صنف يعمل مع أنواع مختلفة مع الحفاظ على الأمان. نكتب نوعًا متغيرًا مثل T بين <>.",
"Generics let you write a function or class that works with different types while staying safe. We use a type variable such as T inside <>.",
'function first<T>(items: T[]): T {\n  return items[0];\n}\nconsole.log(first<number>([5, 6, 7]));\nconsole.log(first(["a", "b"]));\n\nclass Box<T> {\n  constructor(public value: T) {}\n}\nconst b = new Box<string>("gift");\nconsole.log(b.value);',
["T يُحدد عند الاستدعاء.","النوع يُستنتج غالبًا تلقائيًا.","Box<string> صندوق يحمل نصًا."],
["T is chosen at the call.","The type is often inferred automatically.","Box<string> is a box holding text."],
["استخدام any بدل generics فيضيع الأمان.","كتابة عملية غير مدعومة لـ T.","تمرير أنواع متضاربة."],
["Using any instead of generics and losing safety.","Doing an operation T does not support.","Passing conflicting types."],
"اكتب دالة عامة last ترجع آخر عنصر في مصفوفة.","Write a generic function last that returns the last element of an array.",
"generics تعيد استخدام الكود لأي نوع بدون فقدان الفحص.","Generics reuse code for any type without losing checking.")
add("قيود الأنواع العامة","Generic Constraints",
"extends داخل generics تقيّد النوع بشرط، مثل أن يملك خاصية length. فنستطيع استخدام تلك الخاصية بأمان.",
"extends inside generics limits the type with a requirement, such as having a length property. Then we can use that property safely.",
'function longest<T extends { length: number }>(a: T, b: T): T {\n  return a.length >= b.length ? a : b;\n}\nconsole.log(longest("hello", "hi"));\nconsole.log(longest([1, 2, 3], [4]));\n// longest(5, 6);  // error: number has no length',
["T يجب أن يملك length.","تعمل مع النصوص والمصفوفات.","الأرقام مرفوضة."],
["T must have a length.","Works with strings and arrays.","Numbers are rejected."],
["نسيان القيد ثم استخدام خاصية غير مضمونة.","قيد صارم أكثر من اللازم.","الخلط بين extends للوراثة وللقيد."],
["Skipping the constraint and using an unguaranteed property.","A constraint stricter than necessary.","Mixing extends for inheritance and for constraints."],
"اكتب دالة عامة تقبل كائنًا له id وتطبعه.","Write a generic function accepting an object with an id and printing it.",
"القيود تجعل generics أقوى وأكثر أمانًا.","Constraints make generics stronger and safer.")
add("تضييق الأنواع","Type Narrowing",
"التضييق هو تقليص النوع داخل الكود باستخدام فحوص مثل typeof وinstanceof وin. بعد الفحص يعرف المترجم النوع الأدق.",
"Narrowing reduces a type inside code using checks such as typeof, instanceof and in. After the check the compiler knows the more precise type.",
'type Cat = { meow: () => void };\ntype Dog = { bark: () => void };\n\nfunction speak(pet: Cat | Dog) {\n  if ("meow" in pet) {\n    pet.meow();\n  } else {\n    pet.bark();\n  }\n}\nspeak({ bark: () => console.log("woof") });\n\nfunction len(x: string | string[]) {\n  return typeof x === "string" ? x.length : x.length;\n}',
["in تفحص وجود خاصية.","داخل if النوع Cat.","في else النوع Dog."],
["in checks whether a property exists.","Inside the if the type is Cat.","In the else it is Dog."],
["استخدام عضو قبل التضييق.","فحص خاطئ لا يضيّق شيئًا.","التعدد على null بدون فحص."],
["Using a member before narrowing.","A wrong check that narrows nothing.","Using a possibly null value without checking."],
"اكتب دالة تقبل number | string | boolean وتطبع شيئًا مختلفًا لكل نوع.","Write a function taking number | string | boolean that prints something different per type.",
"التضييق يربط الفحص وقت التشغيل بالأنواع وقت الترجمة.","Narrowing links run-time checks to compile-time types.")
add("أنواع المساعدة Utility Types","Utility Types",
"TypeScript تقدم أنواعًا جاهزة: Partial تجعل كل الخصائص اختيارية، وRequired تجعلها إجبارية، وPick تختار بعضها، وOmit تحذف بعضها، وReadonly تجعلها للقراءة فقط.",
"TypeScript ships helper types: Partial makes all properties optional, Required makes them required, Pick selects some, Omit removes some, and Readonly makes them read-only.",
'interface User {\n  id: number;\n  name: string;\n  email: string;\n}\nconst patch: Partial<User> = { name: "New name" };\nconst card: Pick<User, "id" | "name"> = { id: 1, name: "Malak" };\nconst noEmail: Omit<User, "email"> = { id: 2, name: "Sara" };\nconst fixed: Readonly<User> = { id: 3, name: "A", email: "a@b.c" };\nconsole.log(patch, card, noEmail, fixed);',
["Partial مناسب لتحديث جزئي.","Pick وOmit يبنيان أنواعًا من نوع قائم.","Readonly يمنع التعديل."],
["Partial suits partial updates.","Pick and Omit build types from an existing one.","Readonly blocks changes."],
["كتابة نوع جديد بالكامل بدل استخدام Pick.","استخدام Partial ثم افتراض وجود كل الخصائص.","الخلط بين Pick وOmit."],
["Writing a whole new type instead of using Pick.","Using Partial then assuming all properties exist.","Mixing up Pick and Omit."],
"اكتب دالة updateUser تقبل Partial<User> وتدمجها مع مستخدم.","Write updateUser accepting Partial<User> and merging it into a user.",
"أنواع المساعدة تبني أنواعًا جديدة من القديمة بسطر واحد.","Utility types build new types from old ones in one line.")
add("الوحدات import وexport","Modules: import and export",
"الوحدات تقسم الكود لملفات. export يجعل عنصرًا متاحًا لملف آخر وimport يستدعيه. يمكن تصدير الأنواع أيضًا.",
"Modules split code into files. export makes an item available to another file and import brings it in. Types can be exported too.",
'// math.ts\nexport function add(a: number, b: number): number {\n  return a + b;\n}\nexport interface Point {\n  x: number;\n  y: number;\n}\nexport default "CS Mate";\n\n// app.ts\n// import label, { add, Point } from "./math";\n// console.log(label, add(1, 2));',
["export لكل عنصر عام.","default تصدير افتراضي واحد في الملف.","import بين أقواس معقوفة للأسماء."],
["export for each public item.","default is one default export per file.","import uses braces for named items."],
["نسيان export فلا يظهر العنصر.","كتابة مسار الاستيراد بشكل خاطئ.","الخلط بين default وnamed."],
["Forgetting export so the item is invisible.","A wrong import path.","Mixing default and named imports."],
"قسّم دوال حساب إلى ملف math.ts واستوردها في app.ts.","Split calculation functions into math.ts and import them in app.ts.",
"الوحدات تنظم المشروع وتجعل الكود قابلًا لإعادة الاستخدام.","Modules organize a project and make code reusable.")
add("البرمجة غير المتزامنة وإعداد tsconfig","Async Code and tsconfig",
"Promise<T> يصف قيمة ستصل لاحقًا، وasync/await تجعل الكود أوضح. ملف tsconfig.json يحدد خيارات المترجم مثل strict لتفعيل أصرم فحص.",
"Promise<T> describes a value that will arrive later, and async/await makes code clearer. The tsconfig.json file sets compiler options such as strict for the tightest checking.",
'// tsconfig.json: { "compilerOptions": { "target": "ES2020", "strict": true } }\n\nasync function getName(id: number): Promise<string> {\n  return "User " + id;\n}\n\nasync function main() {\n  try {\n    const name = await getName(7);\n    console.log(name);\n  } catch (e) {\n    console.log("failed");\n  }\n}\nmain();',
["Promise<string> تعني وعدًا بنص.","await ينتظر النتيجة داخل async.","strict تفعّل كل فحوص الأمان."],
["Promise<string> promises a string.","await waits for the result inside async.","strict turns on all safety checks."],
["نسيان await فيكون الناتج Promise.","استخدام await خارج دالة async.","تعطيل strict لتجنب الأخطاء."],
["Forgetting await so you get a Promise.","Using await outside an async function.","Turning off strict to avoid errors."],
"اكتب دالة async ترجع رقمًا بعد تأخير ثم استدعها بـ await.","Write an async function that returns a number after a delay and call it with await.",
"async مع الأنواع وtsconfig صارم يعطيان كودًا موثوقًا.","Async with types and a strict tsconfig give dependable code.")
add("تأكيد النوع وkeyof","Type Assertions and keyof",
"تأكيد النوع as يخبر المترجم بنوع تعرفه أنت أفضل منه، مثل عنصر من DOM. وkeyof تنتج اتحادًا من أسماء مفاتيح نوع ما، فنقرأ الخصائص بأمان.",
"A type assertion with as tells the compiler a type you know better than it does, such as a DOM element. keyof produces a union of an object type's key names so you can read properties safely.",
'interface User {\n  id: number;\n  name: string;\n}\nconst u: User = { id: 1, name: "Malak" };\n\nfunction read<K extends keyof User>(key: K): User[K] {\n  return u[key];\n}\nconsole.log(read("name"));\n\nconst raw: unknown = "42";\nconst n = Number(raw as string);\nconsole.log(n + 1);',
["keyof User تساوي \"id\" | \"name\".","User[K] نوع قيمة المفتاح المختار.","as تغير نظرة المترجم فقط ولا تحول القيمة."],
["keyof User equals \"id\" | \"name\".","User[K] is the type of the chosen key's value.","as changes only what the compiler believes, not the value."],
["استخدام as لإخفاء خطأ حقيقي.","كتابة مفتاح غير موجود.","الاعتقاد أن as تحوّل النوع فعليًا."],
["Using as to hide a real error.","Writing a key that does not exist.","Thinking as actually converts the value."],
"اكتب دالة getProp عامة تأخذ كائنًا ومفتاحًا من keyof وترجع القيمة.","Write a generic getProp taking an object and a key of keyof and returning the value.",
"keyof وas يعطيان تحكمًا دقيقًا في الأنواع عند الحاجة.","keyof and as give precise control over types when needed.")
Q = []
def q(a,e,o,k): Q.append((a,e,o,k))
q("ما الذي تضيفه TypeScript إلى JavaScript؟","What does TypeScript add to JavaScript?",["مكتبات واجهة","أنواع ثابتة","قواعد بيانات","خادم"],1)
q("ما الأمر الذي يترجم ملف TypeScript؟","Which command compiles a TypeScript file?",["node","tsc","npm run","ts-run"],1)
q("كيف تكتب نوع متغير نصي؟","How do you type a string variable?",["let a = string","let a: string","let string a","a: let string"],1)
q("ما الذي يعطل فحص الأنواع؟","What turns off type checking?",["unknown","never","any","void"],2)
q("ما نوع [\"Malak\", 19] إذا عُرّف tuple؟","What type describes [\"Malak\", 19] as a tuple?",["string[]","[string, number]","any[]","number[]"],1)
q("ما قيمة Status.Shipped إذا كانت الثانية في enum بلا قيم؟","What is the value of the second member in an enum with no values?",["0","1","2","undefined"],1)
q("ماذا تعني void كنوع إرجاع؟","What does void mean as a return type?",["ترجع نصًا","لا ترجع شيئًا","ترجع خطأ","ترجع null فقط"],1)
q("ماذا تفعل علامة ? بعد اسم معامل؟","What does ? after a parameter name do?",["تجعله مطلوبًا","تجعله اختياريًا","تحذفه","تجعله ثابتًا"],1)
q("كيف تكتب نوعًا يقبل نصًا أو رقمًا؟","How do you write a type accepting a string or number?",["string & number","string | number","string, number","string + number"],1)
q("ما فائدة النوع الحرفي \"left\" | \"right\"؟","What is a literal type like \"left\" | \"right\" for?",["تسريع الترجمة","تقييد القيم المسموحة","حذف النوع","تحويل لنص"],1)
q("أي كلمة تجعل خاصية في الواجهة للقراءة فقط؟","Which keyword makes an interface property read-only?",["const","readonly","final","static"],1)
q("كيف ترث واجهة من أخرى؟","How does one interface inherit from another?",["inherits","extends","implements","from"],1)
q("ما معنى private في صنف؟","What does private mean in a class?",["متاح للجميع","داخل الصنف فقط","للقراءة فقط","ثابت"],1)
q("أي كلمة تُلزم صنفًا بشكل واجهة؟","Which keyword binds a class to an interface?",["extends","implements","uses","abstract"],1)
q("ما الصنف الذي لا يمكن إنشاء كائن منه؟","Which class cannot be instantiated?",["final","abstract","static","private"],1)
q("ما الرمز الذي يمثل نوعًا عامًا غالبًا؟","What commonly stands for a generic type?",["X","T","G فقط","N"],1)
q("أي فحص يضيّق نوع نص أو رقم؟","Which check narrows string vs number?",["typeof","delete","new","void"],0)
q("أي نوع مساعد يجعل كل الخصائص اختيارية؟","Which utility type makes all properties optional?",["Required","Partial","Readonly","Pick"],1)
q("ما الكلمة التي تتيح استخدام عنصر في ملف آخر؟","Which keyword makes an item usable in another file?",["share","export","public","open"],1)
q("ما نوع دالة async؟","What does an async function return?",["قيمة مباشرة","Promise","void دائمًا","undefined"],1)
course = {"id":"typescript","name":{"ar":"تايب سكريبت","en":"TypeScript"},"category":"web","icon":"TS","color":"#3178c6","level":{"ar":"مبتدئ إلى متقدم","en":"Beginner to Advanced"},"description":{"ar":"أضف أنواعًا ثابتة لجافاسكريبت واكتب كودًا أكثر أمانًا ووضوحًا.","en":"Add static types to JavaScript and write safer, clearer code."},"lessons":20}
video = {"ar":"كورس TypeScript بالعربي (Index Academy، المدرّس غير مؤكد)","en":"TypeScript course in Arabic (Index Academy, instructor unverified)","channel":"Index Academy","url":"https://www.youtube.com/playlist?list=PLDQ11FgmbqQNDkXDd5SScLPqJM5w4Kgjc"}
merge("typescript", course, build_lessons("typescript", L), build_exam(Q), video)
