# -*- coding: utf-8 -*-
import json

NEW = {
"csharp": [
 {"q":{"ar":"ما معنى var x = 5; في C#؟","en":"What does var x = 5; mean in C#?"},"o":["المترجم يستنتج أن x من نوع int","x كائن ديناميكي بلا نوع","x ثابت لا يتغير","خطأ لأن النوع غير مكتوب"],"a":0},
 {"q":{"ar":"أي كلمة مفتاحية تعرّف حلقة تتكرر طالما الشرط متحقق؟","en":"Which keyword defines a loop that repeats while a condition is true?"},"o":["while","using","lock","sealed"],"a":0},
 {"q":{"ar":"ما هو الـ constructor؟","en":"What is a constructor?"},"o":["دالة بنفس اسم الكلاس تعمل عند إنشاء كائن جديد","حقل ثابت في الكلاس","دالة تحذف الكائن من الذاكرة","نوع خاص من الخصائص"],"a":0},
 {"q":{"ar":"ماذا تعني static على دالة؟","en":"What does the static keyword mean on a method?"},"o":["الدالة تخص الكلاس نفسه وليس كائنًا منه","لا يمكن تغيير محتواها","تعمل تلقائيًا عند بدء البرنامج","تصبح خاصة private"],"a":0},
 {"q":{"ar":"كيف تقرأ سطرًا من إدخال المستخدم في الكونسول؟","en":"How do you read a line of user input from the console?"},"o":["Console.ReadLine()","Console.Print()","input()","Console.Write()"],"a":0},
 {"q":{"ar":"ما ناتج true && false؟","en":"What is the result of true && false?"},"o":["false","true","1","خطأ في الترجمة"],"a":0},
 {"q":{"ar":"أي مجموعة تخزن بيانات على شكل مفتاح/قيمة؟","en":"Which collection stores key/value pairs?"},"o":["Dictionary<string,int>","List<int>","Queue<int>","HashSet<int>"],"a":0},
 {"q":{"ar":"ماذا يفعل using مع كائن IDisposable؟","en":"What does the using statement do with an IDisposable object?"},"o":["يتخلص منه تلقائيًا في نهاية البلوك","يستورد مكتبة أثناء التشغيل","يجعل الكائن static","يمنع الوصول إليه من الثريدات"],"a":0}
],
"css": [
 {"q":{"ar":"أي خاصية تحدد المسافة بين أسطر النص؟","en":"Which property sets the spacing between lines of text?"},"o":["line-height","letter-spacing","text-indent","word-spacing"],"a":0},
 {"q":{"ar":"كيف توسّط عناصر flex أفقيًا ورأسيًا معًا؟","en":"How do you center flex children both horizontally and vertically?"},"o":["justify-content:center مع align-items:center","text-align:center فقط","float:center","margin:top auto"],"a":0},
 {"q":{"ar":"ما الفرق بين display:none و visibility:hidden؟","en":"What is the difference between display:none and visibility:hidden?"},"o":["display:none يزيل العنصر من التخطيط، بينما visibility:hidden يخفيه ويبقي مكانه","لا فرق بينهما إطلاقًا","visibility:hidden يحذف العنصر من الصفحة","display:none يعمل على النصوص فقط"],"a":0},
 {"q":{"ar":"أي pseudo-class تنسّق الرابط عند مرور الماوس فوقه؟","en":"Which pseudo-class styles a link when the mouse is over it?"},"o":[":hover",":active",":focus",":visited"],"a":0},
 {"q":{"ar":"أي خاصية تصنع زوايا دائرية للعنصر؟","en":"Which property makes rounded corners?"},"o":["border-radius","corner-radius","border-curve","radius"],"a":0},
 {"q":{"ar":"ماذا تعني font-weight: 700؟","en":"What does font-weight: 700 mean?"},"o":["نص عريض (Bold)","حجم خط 70 بكسل","تباعد أسطر 700","نص مائل"],"a":0},
 {"q":{"ar":"أي قيمة position تبقي العنصر ثابتًا أثناء التمرير؟","en":"Which position value keeps an element fixed while scrolling?"},"o":["position: fixed","position: relative","position: static","position: absolute"],"a":0},
 {"q":{"ar":"ماذا يفعل المحدد * في CSS؟","en":"What does the * selector do in CSS?"},"o":["يختار كل العناصر","يختار أول عنصر فقط","يختار العناصر الأبناء فقط","يضرب القيم في رقم"],"a":0}
],
"html": [
 {"q":{"ar":"أي وسم يعرّف فقرة نصية؟","en":"Which tag defines a paragraph?"},"o":["<p>","<par>","<text>","<pg>"],"a":0},
 {"q":{"ar":"كيف تكتب تعليقًا في HTML؟","en":"How do you write a comment in HTML?"},"o":["<!-- comment -->","// comment","/* comment */","# comment"],"a":0},
 {"q":{"ar":"أي خاصية تفتح الرابط في تبويب جديد؟","en":"Which attribute opens a link in a new tab?"},"o":["target=\"_blank\"","new=\"tab\"","href=\"_new\"","open=\"blank\""],"a":0},
 {"q":{"ar":"أي نوع input يخفي الحروف المكتوبة؟","en":"Which input type hides the typed characters?"},"o":["password","hidden","secret","text"],"a":0},
 {"q":{"ar":"أي وسم يضمّن فيديو في الصفحة؟","en":"Which tag embeds a video in the page?"},"o":["<video>","<media>","<movie>","<vid>"],"a":0},
 {"q":{"ar":"ماذا يفعل الوسم <br>؟","en":"What does the <br> tag do?"},"o":["ينزل سطرًا جديدًا","يضع خطًا أفقيًا","يجعل النص عريضًا","ينشئ فقرة جديدة"],"a":0},
 {"q":{"ar":"أي وسم يجمع حقول النموذج في مجموعة لها عنوان؟","en":"Which tag groups form fields with a caption?"},"o":["<fieldset> مع <legend>","<group>","<formset>","<box>"],"a":0},
 {"q":{"ar":"أي وسم يعرّف قائمة منسدلة؟","en":"Which tag defines a dropdown list?"},"o":["<select>","<dropdown>","<list>","<options>"],"a":0}
],
"java": [
 {"q":{"ar":"أي كلمة مفتاحية تنشئ كائنًا جديدًا؟","en":"Which keyword creates a new object?"},"o":["new","create","make","object"],"a":0},
 {"q":{"ar":"ما حجم النوع int في Java؟","en":"What is the size of int in Java?"},"o":["32 بت","16 بت","64 بت","حسب النظام"],"a":0},
 {"q":{"ar":"أي حلقة أنسب عندما تعرف عدد التكرارات مسبقًا؟","en":"Which loop fits best when you know the number of repetitions?"},"o":["for","while","do-while","foreach فقط"],"a":0},
 {"q":{"ar":"ماذا يطبع System.out.println(3 + 4 + \"!\")؟","en":"What does System.out.println(3 + 4 + \"!\") print?"},"o":["7!","34!","3+4!","خطأ"],"a":0},
 {"q":{"ar":"أي كلمة مفتاحية توقف الحلقة فورًا؟","en":"Which keyword stops a loop immediately?"},"o":["break","stop","exit","end"],"a":0},
 {"q":{"ar":"كيف تحصل على طول النص s؟","en":"How do you get the length of a String s?"},"o":["s.length()","s.length","length(s)","s.size()"],"a":0},
 {"q":{"ar":"ما هو الـ method overloading؟","en":"What is method overloading?"},"o":["دوال بنفس الاسم ومعاملات مختلفة","إعادة تعريف دالة في كلاس ابن","دالة تستدعي نفسها","دالة بلا معاملات"],"a":0},
 {"q":{"ar":"أي كلاس يُستخدم لقراءة إدخال المستخدم من الكونسول؟","en":"Which class reads user input from the console?"},"o":["Scanner","Reader","Input","Console"],"a":0}
],
"javascript": [
 {"q":{"ar":"ماذا يطبع console.log([1,2,3].length)؟","en":"What does console.log([1,2,3].length) print?"},"o":["3","2","[1,2,3]","undefined"],"a":0},
 {"q":{"ar":"أي دالة تحذف آخر عنصر من المصفوفة؟","en":"Which method removes the last item of an array?"},"o":["pop()","shift()","slice()","remove()"],"a":0},
 {"q":{"ar":"ما ناتج 0.1 + 0.2 === 0.3؟","en":"What is 0.1 + 0.2 === 0.3?"},"o":["false","true","0.3","خطأ"],"a":0},
 {"q":{"ar":"كيف تكتب template literal فيه متغير name؟","en":"How do you write a template literal with a name variable?"},"o":["`Hello ${name}`","'Hello ' + ${name}","\"Hello %name\"","`Hello name`"],"a":0},
 {"q":{"ar":"ماذا يفعل setTimeout(f, 1000)؟","en":"What does setTimeout(f, 1000) do?"},"o":["ينفذ f مرة واحدة بعد ثانية تقريبًا","ينفذ f كل ثانية","يوقف التنفيذ ثانية","ينفذ f فورًا"],"a":0},
 {"q":{"ar":"أي دالة تحوّل الكائن إلى نص JSON؟","en":"Which method turns an object into a JSON string?"},"o":["JSON.stringify","JSON.parse","toJSON(obj)","String(json)"],"a":0},
 {"q":{"ar":"ماذا يرجع 'abc'.toUpperCase()؟","en":"What does 'abc'.toUpperCase() return?"},"o":["ABC","abc","Abc","خطأ"],"a":0},
 {"q":{"ar":"أي كلمة مفتاحية تعرّف متغيرًا بمدى البلوك ويمكن إعادة تعيينه؟","en":"Which keyword declares a block-scoped variable that can be reassigned?"},"o":["let","const","var فقط","static"],"a":0}
],
"php": [
 {"q":{"ar":"كيف تكتب تعليقًا من سطر واحد في PHP؟","en":"How do you write a single-line comment in PHP?"},"o":["// comment","<!-- comment -->","** comment **","#comment فقط"],"a":0},
 {"q":{"ar":"ماذا ترجع strlen('hello')؟","en":"What does strlen('hello') return?"},"o":["5","4","6","hello"],"a":0},
 {"q":{"ar":"أي دالة تتحقق أن المتغير موجود وليس null؟","en":"Which function checks that a variable is set and not null?"},"o":["isset()","exists()","defined()","check()"],"a":0},
 {"q":{"ar":"كيف تضمّن ملف PHP آخر بحيث يسبب غيابه خطأ فادحًا؟","en":"How do you include another PHP file so a missing file is a fatal error?"},"o":["require","include","import","using"],"a":0},
 {"q":{"ar":"ما الطريقة الصحيحة لإنهاء جملة PHP؟","en":"What is the correct way to end a PHP statement?"},"o":["فاصلة منقوطة ;","نقطة .","سطر جديد فقط","فاصلة ,"],"a":0},
 {"q":{"ar":"ماذا تحتوي $_GET؟","en":"What does $_GET contain?"},"o":["معاملات الاستعلام من الرابط URL","بيانات النماذج المرسلة POST","ملفات الكوكيز فقط","متغيرات الجلسة"],"a":0},
 {"q":{"ar":"أي دالة تدمج عناصر المصفوفة في نص واحد؟","en":"Which function joins array elements into one string?"},"o":["implode()","explode()","join_all()","concat()"],"a":0},
 {"q":{"ar":"كيف تحوّل المتصفح لصفحة أخرى من PHP؟","en":"How do you redirect the browser to another page from PHP?"},"o":["header('Location: page.php')","redirect('page.php')","location('page.php')","go('page.php')"],"a":0}
],
"python": [
 {"q":{"ar":"ماذا يولد range(2, 10, 2)؟","en":"What does range(2, 10, 2) generate?"},"o":["2, 4, 6, 8","2, 4, 6, 8, 10","2, 3, 4, 5","0, 2, 4, 6, 8"],"a":0},
 {"q":{"ar":"أي دالة تقسم 'a,b' إلى ['a','b']؟","en":"Which method splits 'a,b' into ['a','b']?"},"o":["split(',')","cut(',')","divide(',')","explode(',')"],"a":0},
 {"q":{"ar":"ما ناتج print('ha' * 2)؟","en":"What is the output of print('ha' * 2)?"},"o":["haha","ha2","haha2","خطأ"],"a":0},
 {"q":{"ar":"أي كلمة مفتاحية تنشئ دالة مجهولة؟","en":"Which keyword creates an anonymous function?"},"o":["lambda","def","func","anon"],"a":0},
 {"q":{"ar":"ما الطريقة الآمنة لفتح ملف للقراءة؟","en":"What is the safe way to open a file for reading?"},"o":["with open('f.txt') as f:","f = open('f.txt') بدون إغلاق","read('f.txt')","file.open('f.txt')"],"a":0},
 {"q":{"ar":"ماذا يرجع nums[1:3] إذا كانت nums = [10, 20, 30, 40]؟","en":"What does nums[1:3] return when nums = [10, 20, 30, 40]?"},"o":["[20, 30]","[10, 20]","[20, 30, 40]","[30]"],"a":0},
 {"q":{"ar":"أي مكتبة تستوردها للأرقام العشوائية؟","en":"Which module do you import for random numbers?"},"o":["random","rand","math فقط","numbers"],"a":0}
],
"sql": [
 {"q":{"ar":"أي أمر ينشئ جدولًا جديدًا؟","en":"Which command creates a new table?"},"o":["CREATE TABLE","NEW TABLE","ADD TABLE","MAKE TABLE"],"a":0},
 {"q":{"ar":"كيف تعرض القيم المختلفة فقط لعمود؟","en":"How do you return only the distinct values of a column?"},"o":["SELECT DISTINCT","SELECT UNIQUE","SELECT ONLY","SELECT DIFFERENT"],"a":0},
 {"q":{"ar":"ماذا يفعل LIMIT 5؟","en":"What does LIMIT 5 do?"},"o":["يرجع 5 صفوف كحد أقصى","يحذف أول 5 صفوف","يرتب 5 أعمدة","يقسم النتيجة إلى 5"],"a":0},
 {"q":{"ar":"أي نمط مع LIKE يطابق النصوص التي تبدأ بـ 'A'؟","en":"Which LIKE pattern matches strings starting with 'A'?"},"o":["'A%'","'%A'","'_A'","'A_'"],"a":0},
 {"q":{"ar":"كيف تعيد تسمية عمود في نتيجة الاستعلام؟","en":"How do you rename a column in the query result?"},"o":["AS","RENAME","ALIAS فقط","NAME"],"a":0},
 {"q":{"ar":"أي أمر يعدّل صفوفًا موجودة؟","en":"Which command modifies existing rows?"},"o":["UPDATE","MODIFY","CHANGE","ALTER ROW"],"a":0},
 {"q":{"ar":"ماذا يفعل ORDER BY price بدون تحديد؟","en":"What does ORDER BY price do without ASC or DESC?"},"o":["يرتب تصاعديًا","يرتب تنازليًا","لا يرتب شيئًا","خطأ"],"a":0},
 {"q":{"ar":"ماذا يحسب COUNT(*)؟","en":"What does COUNT(*) count?"},"o":["كل الصفوف بما فيها القيم الفارغة","الأعمدة فقط","القيم غير الفارغة فقط","الجداول"],"a":0}
]
}

s = open("exams.js", encoding="utf-8").read().strip()
prefix = "window.CSM_EXAMS="
assert s.startswith(prefix)
d = json.loads(s[len(prefix):].rstrip(";"))
for track, qs in NEW.items():
    bank = d[track]
    existing = {q["q"]["en"] for q in bank}
    for q in qs:
        assert q["q"]["en"] not in existing, q["q"]["en"]
        bank.append(q)
open("exams.js", "w", encoding="utf-8").write(prefix + json.dumps(d, ensure_ascii=False, indent=1) + ";\n")
print({k: len(v) for k, v in d.items()})
