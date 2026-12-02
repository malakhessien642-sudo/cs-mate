from tracklib import *
L = []
def add(*a): L.append(a)
add("مقدمة في Flutter وDart","Introduction to Flutter and Dart",
"Flutter أداة من جوجل لبناء تطبيقات موبايل وويب وسطح مكتب بكود واحد، وتستخدم لغة Dart. كل شيء في Flutter عبارة عن Widget. البرنامج يبدأ من الدالة main.",
"Flutter is Google's toolkit for building mobile, web and desktop apps from one codebase, using the Dart language. Everything in Flutter is a Widget. A program starts at the main function.",
'void main() {\n  print("Hello, Flutter!");\n  print("Welcome to CS Mate");\n}',
["main هي نقطة بداية Dart.","print تطبع نصًا في الكونسول.","Flutter يبني الواجهات من Widgets متداخلة."],
["main is where Dart starts.","print writes text to the console.","Flutter builds screens from nested Widgets."],
["نسيان الفاصلة المنقوطة في آخر السطر.","كتابة Main بحرف كبير.","الاعتقاد أن Flutter لغة منفصلة عن Dart."],
["Forgetting the semicolon at the end of a line.","Writing Main with a capital letter.","Thinking Flutter is a language separate from Dart."],
"اكتب برنامج Dart يطبع اسمك ومدينتك.","Write a Dart program that prints your name and city.",
"Flutter إطار عمل وDart هي لغته، والواجهات تتكون من Widgets.","Flutter is the framework, Dart is its language, and screens are made of Widgets.")
add("المتغيرات في Dart","Variables in Dart",
"نعرّف المتغير بـ var فتستنتج Dart نوعه، أو بنوع صريح مثل int وString وdouble وbool. final لقيمة تُحدد مرة واحدة وconst لثابت وقت الترجمة.",
"Declare a variable with var and Dart infers its type, or use an explicit type such as int, String, double and bool. final is set once and const is a compile-time constant.",
'void main() {\n  var name = "Malak";\n  int age = 19;\n  double gpa = 3.8;\n  bool student = true;\n  final city = "Cairo";\n  const pi = 3.14;\n  print("$name $age $gpa $student $city $pi");\n}',
["$name يدخل قيمة المتغير داخل النص.","final لا يتغير بعد إسناده.","var تستنتج النوع من القيمة."],
["$name inserts a variable's value into a string.","final cannot change after assignment.","var infers the type from the value."],
["محاولة تغيير final أو const.","استخدام علامات اقتباس مفردة وكتابة $ بشكل خاطئ.","تخزين نص في int."],
["Trying to change a final or const.","Writing $ interpolation incorrectly.","Storing text in an int."],
"عرّف متغيرات عن نفسك واطبعها داخل جملة واحدة.","Define variables about yourself and print them in one sentence.",
"المتغيرات تخزن البيانات وfinal وconst تحمي القيم الثابتة.","Variables store data, and final and const protect fixed values.")
add("الدوال","Functions",
"الدالة كتلة كود لها اسم. نحدد نوع الإرجاع والمعاملات. المعاملات المسماة بأقواس معقوفة تجعل الاستدعاء أوضح، والدالة السهمية => لدوال التعبير الواحد.",
"A function is a named block of code. We declare the return type and parameters. Named parameters in braces make calls clearer, and the arrow => is for single-expression functions.",
'int square(int x) => x * x;\n\nString greet({required String name, int times = 1}) {\n  return ("Hi $name! " * times).trim();\n}\n\nvoid main() {\n  print(square(6));\n  print(greet(name: "Malak", times: 2));\n}',
["=> اختصار لـ return.","required تجعل المعامل المسمى إجباريًا.","times له قيمة افتراضية."],
["=> is a shortcut for return.","required makes the named parameter mandatory.","times has a default value."],
["نسيان required في معامل مسمى بلا قيمة افتراضية.","نسيان اسم المعامل عند الاستدعاء.","إرجاع نوع مختلف عن المعلن."],
["Forgetting required on a named parameter with no default.","Forgetting the parameter name at the call.","Returning a different type than declared."],
"اكتب دالة ترجع متوسط رقمين.","Write a function that returns the average of two numbers.",
"الدوال تقسم الكود، والمعاملات المسماة تجعل الاستدعاء مقروءًا.","Functions split code and named parameters keep calls readable.")
add("الشروط والحلقات","Conditions and Loops",
"if وelse وelse if للقرارات، وswitch لمقارنة قيمة بعدة خيارات. الحلقات: for وfor-in وwhile. العامل الثلاثي condition ? a : b للاختيار السريع.",
"if, else and else if make decisions, and switch compares one value to many options. Loops: for, for-in and while. The ternary condition ? a : b picks quickly.",
'void main() {\n  int score = 82;\n  if (score >= 90) {\n    print("A");\n  } else if (score >= 75) {\n    print("B");\n  } else {\n    print("C");\n  }\n  for (var i = 1; i <= 3; i++) {\n    print("Round $i");\n  }\n  var label = score > 50 ? "pass" : "fail";\n  print(label);\n}',
["الشروط تُفحص من الأعلى.","for فيها بداية وشرط وخطوة.","الثلاثي اختصار لـ if else."],
["Conditions are checked from the top.","for has a start, a condition and a step.","The ternary is a short if else."],
["حلقة لا نهائية.","فارق بمقدار واحد في الشرط.","استخدام = بدل == في الشرط."],
["An infinite loop.","Off-by-one in the condition.","Using = instead of == in a condition."],
"اطبع الأرقام الزوجية من 1 إلى 20.","Print the even numbers from 1 to 20.",
"الشروط والحلقات تتحكم في مسار البرنامج.","Conditions and loops control the program flow.")
add("القوائم والخرائط","Lists and Maps",
"List تخزن عناصر مرتبة ويبدأ فهرسها من 0. Map تخزن أزواج مفتاح وقيمة. Set تخزن قيمًا فريدة. لكل منها دوال مثل add وremove وlength.",
"A List stores ordered items with zero-based indexes. A Map stores key-value pairs. A Set stores unique values. Each has methods like add, remove and length.",
'void main() {\n  List<String> langs = ["Dart", "Python"];\n  langs.add("Java");\n  print(langs.length);\n  Map<String, int> ages = {"Malak": 19, "Sara": 21};\n  ages["Omar"] = 23;\n  for (var e in ages.entries) {\n    print("${e.key}: ${e.value}");\n  }\n  var doubled = [1, 2, 3].map((x) => x * 2).toList();\n  print(doubled);\n}',
["List<String> تقبل نصوصًا فقط.","${...} للتعبيرات داخل النص.","map تحول كل عنصر لقيمة جديدة."],
["List<String> accepts only strings.","${...} is for expressions inside text.","map transforms each item into a new value."],
["الوصول لفهرس غير موجود.","نسيان toList بعد map.","الخلط بين المفتاح والقيمة."],
["Accessing an index that does not exist.","Forgetting toList after map.","Mixing up key and value."],
"خزّن أسماء أصدقائك في List واطبعها بحلقة.","Store your friends' names in a List and print them in a loop.",
"القوائم والخرائط هي أساس تخزين البيانات في التطبيقات.","Lists and Maps are the base of data storage in apps.")
add("الأصناف والكائنات","Classes and Objects",
"الصنف يصف كائنًا بخصائصه ودواله. المُنشئ يهيئ الخصائص، وthis.name اختصار لتعيين الخاصية مباشرة. الاسم الذي يبدأ بـ _ يكون خاصًا بالملف.",
"A class describes an object with properties and methods. The constructor sets properties, and this.name is a shortcut to assign directly. A name starting with _ is private to the file.",
'class Student {\n  final String name;\n  int _score;\n  Student(this.name, this._score);\n\n  void addPoints(int p) {\n    if (p > 0) _score += p;\n  }\n  int get score => _score;\n}\n\nvoid main() {\n  var s = Student("Malak", 80);\n  s.addPoints(10);\n  print("${s.name}: ${s.score}");\n}',
["this.name يعين الخاصية من المعامل.","_score خاصة بالملف.","get ينشئ خاصية للقراءة فقط."],
["this.name assigns the property from the parameter.","_score is private to the file.","get creates a read-only property."],
["محاولة تغيير خاصية final.","نسيان تهيئة خاصية مطلوبة.","كتابة new دون حاجة."],
["Trying to change a final property.","Forgetting to initialize a required property.","Writing new when it is not needed."],
"أنشئ صنف Book بعنوان وسعر ودالة تطبعه.","Create a Book class with a title, a price and a method that prints it.",
"الأصناف تجمع البيانات والسلوك في كائنات.","Classes bundle data and behavior into objects.")
add("أمان القيم الفارغة","Null Safety",
"في Dart الحديثة المتغير لا يقبل null إلا إذا كتبت ? بعد النوع. العامل ?? يعطي قيمة بديلة، وعامل ?. يستدعي بأمان، وعلامة ! تقول إنك متأكد أنه ليس null.",
"In modern Dart a variable cannot be null unless you add ? after the type. The ?? operator gives a fallback, ?. calls safely, and ! says you are sure it is not null.",
'void main() {\n  String? nick;\n  print(nick ?? "no nickname");\n  print(nick?.length);\n  nick = "Queen";\n  print(nick.length);\n  String? maybe = null;\n  // print(maybe!.length);  // would crash\n}',
["String? يقبل null.","?? قيمة بديلة عند null.","?. لا تفشل إذا كان null."],
["String? accepts null.","?? is a fallback when null.","?. does not fail when null."],
["استخدام ! بدون تأكد فيحدث انهيار.","نسيان ? عند إسناد null.","تجاهل تحذيرات المحرر."],
["Using ! without being sure, causing a crash.","Forgetting ? when assigning null.","Ignoring editor warnings."],
"اكتب دالة تأخذ String? وتطبع طوله أو صفرًا.","Write a function taking String? that prints its length or zero.",
"null safety يمنع أكثر الأخطاء شيوعًا قبل التشغيل.","Null safety stops the most common errors before running.")
add("أول تطبيق Flutter","Your First Flutter App",
"التطبيق يبدأ من runApp التي تأخذ Widget الجذر. MaterialApp يعطي التصميم الأساسي وScaffold يوفر الهيكل: شريط علوي وجسم.",
"An app starts from runApp, which takes the root Widget. MaterialApp gives the base design and Scaffold provides the structure: an app bar and a body.",
'import "package:flutter/material.dart";\n\nvoid main() {\n  runApp(const MyApp());\n}\n\nclass MyApp extends StatelessWidget {\n  const MyApp({super.key});\n  @override\n  Widget build(BuildContext context) {\n    return MaterialApp(\n      home: Scaffold(\n        appBar: AppBar(title: const Text("CS Mate")),\n        body: const Center(child: Text("Hello Flutter")),\n      ),\n    );\n  }\n}',
["StatelessWidget لا يتغير شكله.","build ترجع شجرة Widgets.","Center يضع ابنه في المنتصف."],
["StatelessWidget never changes its look.","build returns a tree of Widgets.","Center places its child in the middle."],
["نسيان import لحزمة material.","فواصل ناقصة بين الخصائص.","نسيان extends StatelessWidget."],
["Forgetting the material import.","Missing commas between properties.","Forgetting extends StatelessWidget."],
"غيّر عنوان الشريط والنص في المنتصف إلى اسمك.","Change the app bar title and center text to your name.",
"كل تطبيق Flutter شجرة Widgets تبدأ من runApp.","Every Flutter app is a Widget tree starting at runApp.")
add("عناصر النص والحاويات","Text and Container Widgets",
"Text يعرض نصًا ويمكن تنسيقه بـ TextStyle. Container صندوق يدعم الحجم واللون والحواف والتباعد padding وmargin.",
"Text shows text and can be styled with TextStyle. Container is a box with size, color, borders and spacing through padding and margin.",
'Container(\n  width: 220,\n  padding: const EdgeInsets.all(16),\n  margin: const EdgeInsets.all(12),\n  decoration: BoxDecoration(\n    color: Colors.deepPurple,\n    borderRadius: BorderRadius.circular(16),\n  ),\n  child: const Text(\n    "CS Mate",\n    style: TextStyle(color: Colors.white, fontSize: 22),\n  ),\n)',
["padding داخل الصندوق وmargin خارجه.","BoxDecoration للألوان والحواف.","TextStyle تحدد اللون والحجم."],
["padding is inside the box and margin outside.","BoxDecoration handles colors and borders.","TextStyle sets color and size."],
["وضع color و decoration معًا في Container.","الخلط بين padding وmargin.","نسيان const مما يبطئ البناء."],
["Setting both color and decoration on a Container.","Mixing up padding and margin.","Forgetting const which slows rebuilds."],
"أنشئ بطاقة بلون وحواف دائرية ونص بداخلها.","Create a card with a color, rounded corners and text inside.",
"Text وContainer أساس تنسيق أي واجهة.","Text and Container are the basics of styling any screen.")
add("التخطيط Row وColumn","Layout: Row and Column",
"Row ترتب العناصر أفقيًا وColumn عموديًا. mainAxisAlignment يوزع على المحور الرئيسي وcrossAxisAlignment على المحور المعاكس. Expanded تملأ المساحة المتاحة.",
"Row lays out children horizontally and Column vertically. mainAxisAlignment spreads along the main axis and crossAxisAlignment along the other. Expanded fills the available space.",
'Column(\n  mainAxisAlignment: MainAxisAlignment.center,\n  children: [\n    const Text("Title"),\n    const SizedBox(height: 12),\n    Row(\n      mainAxisAlignment: MainAxisAlignment.spaceBetween,\n      children: const [\n        Icon(Icons.star),\n        Text("4.8"),\n        Icon(Icons.favorite),\n      ],\n    ),\n  ],\n)',
["SizedBox يضع مسافة ثابتة.","spaceBetween يوزع العناصر بالتساوي.","children قائمة Widgets."],
["SizedBox adds a fixed gap.","spaceBetween spreads items evenly.","children is a list of Widgets."],
["تجاوز العرض (overflow) بوضع Row طويل.","الخلط بين المحورين.","نسيان Expanded مع نص طويل."],
["Overflow from a long Row.","Mixing up the two axes.","Forgetting Expanded with long text."],
"ابنِ صفًا فيه ثلاث أيقونات وتحته عمود من نصين.","Build a row with three icons and a column of two texts below.",
"Row وColumn هما أساس ترتيب الواجهات.","Row and Column are the base of arranging screens.")
add("Stateless وStateful وsetState","Stateless, Stateful and setState",
"StatelessWidget ثابت. StatefulWidget له حالة تتغير، ونستدعي setState لإعادة بناء الواجهة بعد تغيير القيمة.",
"A StatelessWidget is fixed. A StatefulWidget has changing state, and we call setState to rebuild the screen after changing a value.",
'class Counter extends StatefulWidget {\n  const Counter({super.key});\n  @override\n  State<Counter> createState() => _CounterState();\n}\n\nclass _CounterState extends State<Counter> {\n  int count = 0;\n  @override\n  Widget build(BuildContext context) {\n    return ElevatedButton(\n      onPressed: () {\n        setState(() => count++);\n      },\n      child: Text("Clicked $count"),\n    );\n  }\n}',
["الحالة تُخزن في كلاس State.","setState تعيد البناء.","onPressed يُنفَّذ عند الضغط."],
["State lives in the State class.","setState triggers a rebuild.","onPressed runs on tap."],
["تغيير المتغير بدون setState فلا تتحدث الواجهة.","استخدام Stateless عند الحاجة لحالة.","استدعاء setState داخل build."],
["Changing the variable without setState so the screen does not update.","Using Stateless when state is needed.","Calling setState inside build."],
"اجعل العداد يزيد وينقص بزرين.","Make the counter increase and decrease with two buttons.",
"setState هي أبسط طريقة لتحديث الواجهة عند تغير البيانات.","setState is the simplest way to refresh the screen when data changes.")
add("القوائم ListView","ListView",
"ListView تعرض عناصر قابلة للتمرير. ListView.builder مناسبة للقوائم الطويلة لأنها تبني العناصر الظاهرة فقط. ListTile عنصر جاهز بعنوان وأيقونة.",
"ListView shows scrollable items. ListView.builder suits long lists because it builds only the visible items. ListTile is a ready item with a title and icon.",
'final items = ["Dart", "Flutter", "Firebase"];\n\nListView.builder(\n  itemCount: items.length,\n  itemBuilder: (context, i) {\n    return ListTile(\n      leading: const Icon(Icons.code),\n      title: Text(items[i]),\n      onTap: () => print(items[i]),\n    );\n  },\n)',
["itemCount عدد العناصر.","itemBuilder يبني العنصر حسب الفهرس.","onTap ينفذ عند الضغط."],
["itemCount is the item count.","itemBuilder builds an item by index.","onTap runs on tap."],
["نسيان itemCount.","وضع ListView داخل Column بدون Expanded.","فهرس خارج حدود القائمة."],
["Forgetting itemCount.","Putting a ListView inside a Column without Expanded.","An index out of the list range."],
"اعرض قائمة من 20 رقمًا بـ ListView.builder.","Show a list of 20 numbers with ListView.builder.",
"ListView.builder هي الطريقة الفعالة لعرض القوائم الطويلة.","ListView.builder is the efficient way to show long lists.")
add("الصور والأيقونات","Images and Icons",
"Image.asset لصور داخل المشروع تُسجل في pubspec.yaml، وImage.network لصور من الإنترنت. Icon يعرض أيقونة جاهزة من Icons.",
"Image.asset shows images bundled with the project and declared in pubspec.yaml, and Image.network loads images from the internet. Icon shows a ready icon from Icons.",
'// pubspec.yaml:  flutter:\n//                   assets:\n//                     - assets/logo.png\n\nColumn(\n  children: [\n    Image.asset("assets/logo.png", width: 80),\n    Image.network(\n      "https://picsum.photos/200",\n      width: 120,\n      fit: BoxFit.cover,\n    ),\n    const Icon(Icons.home, size: 32, color: Colors.teal),\n  ],\n)',
["الأصول تُعرّف في pubspec.yaml.","fit يتحكم بملء الصورة.","size وcolor للأيقونة."],
["Assets are declared in pubspec.yaml.","fit controls how the image fills.","size and color style the icon."],
["نسيان تسجيل الصورة في pubspec.","مسافات خاطئة في ملف yaml.","صور كبيرة جدًا تبطئ التطبيق."],
["Forgetting to register the image in pubspec.","Wrong indentation in the yaml file.","Very large images slow the app."],
"أضف صورة شخصية ونص تحتها في شاشة.","Add a profile image with text below it on a screen.",
"الصور والأيقونات تعطي الواجهة هوية بصرية.","Images and icons give a screen its visual identity.")
add("الأزرار وحقول الإدخال","Buttons and Text Fields",
"TextField لإدخال نص ويُقرأ بواسطة TextEditingController. ElevatedButton وTextButton وIconButton أنواع أزرار. نتخلص من controller في dispose.",
"TextField takes text input and is read with a TextEditingController. ElevatedButton, TextButton and IconButton are button types. We release the controller in dispose.",
'final controller = TextEditingController();\n\nColumn(\n  children: [\n    TextField(\n      controller: controller,\n      decoration: const InputDecoration(labelText: "Your name"),\n    ),\n    ElevatedButton(\n      onPressed: () => print("Hi ${controller.text}"),\n      child: const Text("Say hi"),\n    ),\n  ],\n)',
["controller.text يقرأ ما كتبه المستخدم.","InputDecoration يضيف عنوانًا للحقل.","ElevatedButton زر بارز."],
["controller.text reads what the user typed.","InputDecoration adds a label.","ElevatedButton is a raised button."],
["نسيان dispose للـ controller.","قراءة النص قبل أن يكتب المستخدم.","وضع TextField داخل Row بدون Expanded."],
["Forgetting to dispose the controller.","Reading the text before the user types.","Putting a TextField in a Row without Expanded."],
"ابنِ شاشة فيها حقل اسم وزر يعرض ترحيبًا.","Build a screen with a name field and a button that shows a greeting.",
"TextField والأزرار أساس التفاعل مع المستخدم.","TextField and buttons are the base of user interaction.")
add("التنقل بين الشاشات","Navigation",
"Navigator.push تنتقل لشاشة جديدة وNavigator.pop ترجع. يمكن تمرير بيانات عبر مُنشئ الشاشة الجديدة.",
"Navigator.push moves to a new screen and Navigator.pop goes back. You can pass data through the new screen's constructor.",
'class DetailPage extends StatelessWidget {\n  final String title;\n  const DetailPage({super.key, required this.title});\n  @override\n  Widget build(BuildContext context) => Scaffold(\n        appBar: AppBar(title: Text(title)),\n        body: Center(\n          child: ElevatedButton(\n            onPressed: () => Navigator.pop(context),\n            child: const Text("Back"),\n          ),\n        ),\n      );\n}\n\n// from a button:\n// Navigator.push(context, MaterialPageRoute(builder: (_) => const DetailPage(title: "Details")));',
["MaterialPageRoute يبني الشاشة الجديدة.","pop ترجع للشاشة السابقة.","title يُمرَّر عبر المُنشئ."],
["MaterialPageRoute builds the new screen.","pop returns to the previous screen.","title is passed via the constructor."],
["نسيان context عند الاستدعاء.","تمرير بيانات ناقصة.","استخدام push بدل pop للرجوع."],
["Forgetting context at the call.","Passing incomplete data.","Using push instead of pop to go back."],
"أضف شاشتين: قائمة وتفاصيل تظهر عند الضغط على عنصر.","Add two screens: a list and a details page opened by tapping an item.",
"Navigator يدير مكدس الشاشات.","Navigator manages the stack of screens.")
add("النماذج والتحقق","Forms and Validation",
"Form مع GlobalKey يتحقق من حقول TextFormField دفعة واحدة. validator ترجع نص الخطأ أو null إذا كانت القيمة صحيحة.",
"A Form with a GlobalKey validates its TextFormFields together. A validator returns an error text or null when the value is valid.",
'final formKey = GlobalKey<FormState>();\n\nForm(\n  key: formKey,\n  child: Column(\n    children: [\n      TextFormField(\n        validator: (v) {\n          if (v == null || v.isEmpty) return "Required";\n          if (!v.contains("@")) return "Invalid email";\n          return null;\n        },\n      ),\n      ElevatedButton(\n        onPressed: () {\n          if (formKey.currentState!.validate()) print("ok");\n        },\n        child: const Text("Submit"),\n      ),\n    ],\n  ),\n)',
["validate تشغل كل validators.","null تعني القيمة صحيحة.","formKey يربط الزر بالنموذج."],
["validate runs every validator.","null means the value is valid.","formKey links the button to the form."],
["إرجاع نص فارغ بدل null.","نسيان تمرير key للنموذج.","التحقق فقط من الفراغ."],
["Returning empty text instead of null.","Forgetting to pass the key to the form.","Only checking for empty."],
"اصنع نموذج تسجيل بحقل بريد وحقل كلمة مرور (6 أحرف على الأقل).","Build a signup form with an email field and a password field (6 characters minimum).",
"التحقق يمنع إرسال بيانات خاطئة.","Validation stops bad data from being submitted.")
add("التنسيق والثيمات","Styling and Themes",
"ThemeData في MaterialApp يوحد الألوان والخطوط لكل التطبيق. ColorScheme.fromSeed يولد لونًا متناسقًا، ويمكن إضافة darkTheme للوضع الليلي.",
"ThemeData in MaterialApp unifies colors and fonts across the whole app. ColorScheme.fromSeed generates a harmonious palette, and darkTheme adds a dark mode.",
'MaterialApp(\n  theme: ThemeData(\n    colorScheme: ColorScheme.fromSeed(seedColor: Colors.deepPurple),\n    useMaterial3: true,\n  ),\n  darkTheme: ThemeData(\n    colorScheme: ColorScheme.fromSeed(\n      seedColor: Colors.deepPurple,\n      brightness: Brightness.dark,\n    ),\n  ),\n  themeMode: ThemeMode.system,\n  home: const Scaffold(),\n)',
["fromSeed يبني لوحة ألوان من لون واحد.","themeMode يختار الوضع.","Theme.of(context) يقرأ الثيم."],
["fromSeed builds a palette from one color.","themeMode picks the mode.","Theme.of(context) reads the theme."],
["كتابة ألوان ثابتة في كل Widget بدل الثيم.","نسيان brightness في الثيم الليلي.","تعارض ألوان النص والخلفية."],
["Hard-coding colors in every Widget instead of the theme.","Forgetting brightness in the dark theme.","Text and background colors clashing."],
"أضف ثيمًا فاتحًا وليليًا لتطبيقك.","Add a light and a dark theme to your app.",
"الثيم يعطي مظهرًا موحدًا ويسهل تغيير الألوان.","A theme gives a consistent look and makes color changes easy.")
add("Future وasync وHTTP","Future, async and HTTP",
"Future يمثل قيمة ستصل لاحقًا. async وawait تجعلان الكود المتتالي واضحًا. لجلب بيانات من الإنترنت نستخدم حزمة http ونحوّل JSON إلى Map.",
"A Future represents a value that arrives later. async and await keep sequential code readable. To fetch data from the internet we use the http package and decode JSON into a Map.",
'import "dart:convert";\nimport "package:http/http.dart" as http;\n\nFuture<String> fetchTitle() async {\n  final res = await http.get(\n    Uri.parse("https://jsonplaceholder.typicode.com/todos/1"),\n  );\n  if (res.statusCode != 200) throw Exception("failed");\n  final data = jsonDecode(res.body) as Map<String, dynamic>;\n  return data["title"];\n}\n\nvoid main() async {\n  print(await fetchTitle());\n}',
["await ينتظر الـ Future.","statusCode 200 تعني نجاح الطلب.","jsonDecode تحول النص إلى Map."],
["await waits for the Future.","statusCode 200 means the request succeeded.","jsonDecode turns text into a Map."],
["نسيان await.","عدم معالجة الأخطاء والشبكة.","نسيان إضافة http في pubspec."],
["Forgetting await.","Not handling errors and network failures.","Forgetting to add http to pubspec."],
"اجلب قائمة منشورات واطبع عناوين أول خمسة.","Fetch a list of posts and print the first five titles.",
"Future وasync أساس العمل مع الشبكة دون تجميد الواجهة.","Future and async are the base of networking without freezing the screen.")
add("إدارة الحالة باستخدام Provider","State Management with Provider",
"عند اتساع التطبيق نحتاج مشاركة الحالة بين الشاشات. Provider يضع كائن ChangeNotifier أعلى الشجرة، وأي Widget يستمع له يتحدث عند notifyListeners.",
"As an app grows we need to share state between screens. Provider puts a ChangeNotifier high in the tree, and any Widget listening to it rebuilds on notifyListeners.",
'import "package:provider/provider.dart";\n\nclass CartModel extends ChangeNotifier {\n  final List<String> items = [];\n  void add(String x) {\n    items.add(x);\n    notifyListeners();\n  }\n}\n\n// main: runApp(ChangeNotifierProvider(create: (_) => CartModel(), child: const MyApp()));\n\nclass CartCount extends StatelessWidget {\n  const CartCount({super.key});\n  @override\n  Widget build(BuildContext context) {\n    final n = context.watch<CartModel>().items.length;\n    return Text("Items: $n");\n  }\n}',
["notifyListeners تخبر المستمعين.","context.watch تستمع وتعيد البناء.","context.read للاستدعاء بدون استماع."],
["notifyListeners tells listeners.","context.watch listens and rebuilds.","context.read calls without listening."],
["نسيان notifyListeners.","وضع Provider تحت الشاشات التي تحتاجه.","استخدام watch داخل onPressed."],
["Forgetting notifyListeners.","Placing Provider below the screens that need it.","Using watch inside onPressed."],
"اصنع عداد سلة مشتريات مشتركًا بين شاشتين.","Build a shopping-cart counter shared between two screens.",
"Provider يشارك الحالة بين الشاشات بشكل منظم.","Provider shares state between screens in an organized way.")
add("البناء والنشر","Build and Release",
"لنشر التطبيق نبني نسخة release. للأندرويد نبني APK أو App Bundle، وللويب build web. نضبط اسم التطبيق والأيقونة والإصدار في pubspec.yaml وملفات المنصة.",
"To publish an app we build a release version. For Android we build an APK or App Bundle, and for web we run build web. We set the app name, icon and version in pubspec.yaml and the platform files.",
'// terminal commands:\n//   flutter doctor\n//   flutter test\n//   flutter build apk --release\n//   flutter build appbundle\n//   flutter build web\n\n// pubspec.yaml\n//   name: cs_mate_app\n//   version: 1.0.0+1\n\nvoid main() {\n  print("Ready to release");\n}',
["flutter doctor يفحص بيئة العمل.","apk للتجربة وappbundle للمتجر.","الإصدار 1.0.0+1 يعني الرقم والبناء."],
["flutter doctor checks your setup.","apk is for testing and appbundle is for the store.","Version 1.0.0+1 means the version and build number.","."][:3],
["نشر نسخة debug.","نسيان رفع رقم البناء قبل كل نشر.","عدم اختبار التطبيق على جهاز حقيقي."],
["Publishing a debug build.","Forgetting to raise the build number before each release.","Not testing on a real device."],
"اكتب قائمة بخطوات تجهيز تطبيقك للنشر على Google Play.","Write a checklist of steps to prepare your app for Google Play.",
"النشر يحتاج بناء release واختبارًا وضبط الإصدار.","Releasing needs a release build, testing and a set version.")
Q = []
def q(a,e,o,k): Q.append((a,e,o,k))
q("ما اللغة التي يستخدمها Flutter؟","Which language does Flutter use?",["Java","Kotlin","Dart","Swift"],2)
q("من أين يبدأ برنامج Dart؟","Where does a Dart program start?",["start()","main()","run()","init()"],1)
q("أي كلمة تعرّف قيمة تُحدد مرة واحدة؟","Which keyword defines a value set only once?",["var","final","dynamic","let"],1)
q("ما معنى => في Dart؟","What does => mean in Dart?",["مقارنة","اختصار لـ return","تعليق","حلقة"],1)
q("كيف تدرج متغيرًا داخل نص؟","How do you insert a variable inside a string?",["{name}","$name","%name","#name"],1)
q("أي نوع يخزن أزواج مفتاح وقيمة؟","Which type stores key-value pairs?",["List","Set","Map","Tuple"],2)
q("ماذا تعني String? ؟","What does String? mean?",["نص فارغ","نص يقبل null","نص ثابت","نص طويل"],1)
q("ما فائدة العامل ?? ؟","What is the ?? operator for?",["جمع","قيمة بديلة عند null","مقارنة","تعليق"],1)
q("أي دالة تشغل التطبيق؟","Which function starts the app UI?",["runApp","startApp","launch","main2"],0)
q("أي Widget يرتب عناصره أفقيًا؟","Which Widget lays children horizontally?",["Column","Row","Stack","ListView"],1)
q("أي Widget يرتب عناصره عموديًا؟","Which Widget lays children vertically?",["Row","Column","Center","Padding"],1)
q("ما الذي يحدّث الواجهة في StatefulWidget؟","What refreshes the UI in a StatefulWidget?",["refresh()","setState","update()","build()"],1)
q("ما الأفضل لعرض قائمة طويلة؟","What is best for a long list?",["Column","ListView.builder","Row","Stack"],1)
q("أين تُسجّل الصور داخل المشروع؟","Where do you register bundled images?",["main.dart","pubspec.yaml","android.xml","readme"],1)
q("ما الذي يقرأ نص TextField؟","What reads a TextField's text?",["TextEditingController","TextReader","FieldValue","InputText"],0)
q("أي دالة تنتقل لشاشة جديدة؟","Which call moves to a new screen?",["Navigator.push","Navigator.go","Screen.open","Route.add"],0)
q("ماذا ترجع validator عندما تكون القيمة صحيحة؟","What does a validator return when the value is valid?",["true","null","''","0"],1)
q("ما الكلمة التي تنتظر نتيجة Future؟","Which keyword waits for a Future's result?",["wait","await","then فقط","pause"],1)
q("أي كلمة تخبر Provider أن البيانات تغيرت؟","What tells Provider the data changed?",["refresh","notifyListeners","setState","emit"],1)
q("أي أمر يبني حزمة Android للمتجر؟","Which command builds an Android bundle for the store?",["flutter run","flutter build appbundle","flutter doctor","flutter clean"],1)
course = {"id":"flutter","name":{"ar":"فلاتر","en":"Flutter"},"category":"programming","icon":"Fl","color":"#02569b","level":{"ar":"مبتدئ إلى متقدم","en":"Beginner to Advanced"},"description":{"ar":"ابنِ تطبيقات موبايل جميلة بكود واحد باستخدام Dart وFlutter.","en":"Build beautiful mobile apps from one codebase with Dart and Flutter."},"lessons":20}
video = {"ar":"أفضل كورس Flutter بالعربي (ثروت سامي)","en":"Best Flutter course in Arabic (Tharwat Samy)","channel":"Tharwat Samy","url":"https://www.youtube.com/playlist?list=PLGVaNq6mHinjCPki-3xraQdGWKVz7PhgI"}
merge("flutter", course, build_lessons("flutter", L), build_exam(Q), video)
