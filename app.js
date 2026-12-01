(function () {
"use strict";

var COURSES = window.CSM_COURSES || [];
var LESSONS = window.CSM_LESSONS || {};
var KEY = { lang: "csmate_language", theme: "csmate_theme", state: "csmate_state_v2" };

/* ---------- helpers ---------- */
function $(s, p) { return (p || document).querySelector(s); }
function $$(s, p) { return Array.prototype.slice.call((p || document).querySelectorAll(s)); }
function rd(k, f) { try { var v = localStorage.getItem(k); return v === null ? f : JSON.parse(v); } catch (e) { return f; } }
function wr(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }

/* ---------- translations ---------- */
var T = {
  ar: {
    navHome: "الرئيسية", navCourses: "لغات البرمجة", navRoadmap: "خطة التعلم", navAbout: "عن المنصة",
    heroBadge: "رحلتك إلى عالم البرمجة تبدأ هنا", heroTitle1: "فكّر بالكود.", heroTitle2: "وابنِ مستقبلك.",
    heroDesc: "تعلّم البرمجة من الصفر من خلال دروس مفصلة، وأمثلة عملية، واختبارات قصيرة تساعدك على بناء مهاراتك خطوة بخطوة.",
    heroStart: "ابدأ رحلتك البرمجية", heroExplore: "استكشف خطة التعلم",
    coursesTitle: "استكشف لغات البرمجة", coursesDesc: "اختر مسارك، وتعلّم من الأساسيات إلى الموضوعات المتقدمة.",
    searchPh: "ابحث عن لغة برمجة...", fAll: "كل المسارات", fProg: "برمجة", fWeb: "تطوير الويب", fDb: "قواعد البيانات",
    emptyTitle: "لم نعثر على نتائج", emptyDesc: "جرّب البحث بكلمات أخرى.",
    roadTitle: "ابدأ رحلتك بشكل صحيح", roadDesc: "تعلّم الأساسيات، وطبّق ما تتعلمه، ثم ابنِ مشروعاتك الخاصة.",
    s1t: "تعلّم الأساسيات", s1d: "افهم المتغيرات والشروط والحلقات والدوال قبل الانتقال إلى الموضوعات المتقدمة.",
    s2t: "اكتب الكود بنفسك", s2d: "جرّب الأمثلة، وحلّ التمارين، وافهم الأخطاء لتثبيت المفاهيم.",
    s3t: "ابنِ مشروعات حقيقية", s3d: "طبّق ما تعلمته في مشروعات صغيرة ثم انتقل تدريجيًا إلى مشروعات أكبر.",
    aboutTitle: "المعرفة الحقيقية تبدأ بالفهم والتطبيق.",
    aboutDesc: "CS MATE منصة تعليمية تهدف إلى تنظيم رحلة تعلم البرمجة، من المفاهيم الأساسية إلى التطبيقات العملية، من خلال شروحات مفصلة وأمثلة وتدريبات تساعدك على التقدم بثقة.",
    aboutBtn: "اكتشف المسارات", footerText: "تعلّم اليوم، واصنع حلول الغد.",
    courses: "مسارات", course1: "مسار", lessonsWord: "درس", soon: "قريبًا", start: "ابدأ التعلم", stTracks: "مسارات", stLessons: "درس", stQuiz: "اختبارات قصيرة", stBi: "عربي / English",
    back: "رجوع", backCourses: "كل المسارات", progress: "تقدمك", of: "من", lessonList: "قائمة الدروس",
    explain: "شرح الدرس", example: "مثال عملي", codeNotes: "شرح الكود", mistakes: "أخطاء شائعة", exercise: "تدريب", summary: "ملخص الدرس", quiz: "اختبار سريع",
    copy: "نسخ الكود", copied: "تم النسخ", markDone: "تحديد كمكتمل", done: "مكتمل", mark: "أضف للمفضلة", marked: "في المفضلة", prev: "الدرس السابق", next: "الدرس التالي",
    check: "تحقق من الإجابات", score: "نتيجتك", pickAll: "اختر إجابة لكل سؤال.", qSummary: "أي جملة تلخص هذا الدرس؟", qTopic: "أي درس يتحدث عن هذا الشرح؟", retry: "حاول مرة أخرى",
    signIn: "تسجيل الدخول", signUp: "إنشاء حساب", signOut: "تسجيل الخروج", account: "حسابي", name: "الاسم", email: "البريد الإلكتروني", password: "كلمة المرور",
    google: "المتابعة بحساب Google", haveAcc: "عندك حساب؟", noAcc: "ليس لديك حساب؟", or: "أو", loginSub: "سجّل دخولك لحفظ تقدمك ومفضلتك على أي جهاز.",
    guestNote: "أنت تتعلم كضيف، التقدم محفوظ على هذا المتصفح فقط.", guestLink: "سجّل الدخول لحفظه في حسابك",
    hello: "أهلًا", mySaved: "الدروس المفضلة", noSaved: "لا توجد دروس مفضلة بعد.", myProgress: "تقدمك في المسارات", lessonsDone: "دروس مكتملة", synced: "تم حفظ تقدمك في حسابك",
    welcome: "أهلًا بك في CS MATE", signedOut: "تم تسجيل الخروج", needName: "اكتب اسمك.", level: "المستوى", mins: "دقيقة", cont: "أكمل من حيث توقفت", notFound: "الصفحة غير موجودة.",
    err_invalid: "البريد أو كلمة المرور غير صحيحة.", err_exists: "هذا البريد مسجل بالفعل، سجّل الدخول.", err_weak: "كلمة المرور ضعيفة، استخدم 6 أحرف على الأقل.", err_email: "البريد الإلكتروني غير صالح.",
    err_net: "لا يوجد اتصال بالإنترنت.", err_domain: "عنوان الموقع غير مسموح به في Firebase (Authorized domains).", err_op: "طريقة تسجيل الدخول غير مفعّلة في Firebase.", err_rules: "قواعد Firestore تمنع الحفظ. حدّث الـ Rules.", err_many: "محاولات كثيرة، حاول بعد قليل.", err_gen: "حدث خطأ، حاول مرة أخرى.", err_cfg: "تعذر تحميل Firebase."
  },
  en: {
    navHome: "Home", navCourses: "Programming", navRoadmap: "Learning Roadmap", navAbout: "About",
    heroBadge: "Your coding journey starts here", heroTitle1: "Think in code.", heroTitle2: "Build your future.",
    heroDesc: "Learn programming from scratch with detailed lessons, practical examples, and short quizzes that build your skills step by step.",
    heroStart: "Start your coding journey", heroExplore: "Explore the roadmap",
    coursesTitle: "Explore programming languages", coursesDesc: "Choose your path and learn from the basics to advanced topics.",
    searchPh: "Search for a language...", fAll: "All tracks", fProg: "Programming", fWeb: "Web development", fDb: "Databases",
    emptyTitle: "No results found", emptyDesc: "Try different keywords.",
    roadTitle: "Start your journey the right way", roadDesc: "Learn the basics, practice what you learn, then build your own projects.",
    s1t: "Learn the basics", s1d: "Understand variables, conditions, loops, and functions before moving to advanced topics.",
    s2t: "Write the code yourself", s2d: "Try the examples, solve the exercises, and understand errors to lock in the concepts.",
    s3t: "Build real projects", s3d: "Apply what you learned in small projects, then move gradually to bigger ones.",
    aboutTitle: "Real knowledge starts with understanding and practice.",
    aboutDesc: "CS MATE is a learning platform that organizes your programming journey, from core concepts to practical applications, with detailed explanations, examples, and exercises.",
    aboutBtn: "Discover the tracks", footerText: "Learn today, build tomorrow's solutions.",
    courses: "tracks", course1: "track", lessonsWord: "lessons", soon: "Coming soon", start: "Start learning", stTracks: "tracks", stLessons: "lessons", stQuiz: "quick quizzes", stBi: "Arabic / English",
    back: "Back", backCourses: "All tracks", progress: "Your progress", of: "of", lessonList: "Lesson list",
    explain: "Lesson explanation", example: "Practical example", codeNotes: "Code explained", mistakes: "Common mistakes", exercise: "Exercise", summary: "Lesson summary", quiz: "Quick check",
    copy: "Copy code", copied: "Copied", markDone: "Mark as completed", done: "Completed", mark: "Bookmark", marked: "Bookmarked", prev: "Previous lesson", next: "Next lesson",
    check: "Check answers", score: "Your score", pickAll: "Pick an answer for every question.", qSummary: "Which sentence summarizes this lesson?", qTopic: "Which lesson does this explanation describe?", retry: "Try again",
    signIn: "Sign in", signUp: "Create account", signOut: "Sign out", account: "My account", name: "Name", email: "Email", password: "Password",
    google: "Continue with Google", haveAcc: "Already have an account?", noAcc: "No account yet?", or: "or", loginSub: "Sign in to save your progress and bookmarks on any device.",
    guestNote: "You are learning as a guest. Progress is saved on this browser only.", guestLink: "Sign in to save it to your account",
    hello: "Hello", mySaved: "Bookmarked lessons", noSaved: "No bookmarked lessons yet.", myProgress: "Your progress by track", lessonsDone: "lessons completed", synced: "Your progress is saved to your account",
    welcome: "Welcome to CS MATE", signedOut: "Signed out", needName: "Enter your name.", level: "Level", mins: "min", cont: "Continue where you left off", notFound: "Page not found.",
    err_invalid: "Wrong email or password.", err_exists: "This email is already registered. Sign in instead.", err_weak: "Password is too weak. Use at least 6 characters.", err_email: "Invalid email address.",
    err_net: "No internet connection.", err_domain: "This site address is not allowed in Firebase (Authorized domains).", err_op: "This sign-in method is not enabled in Firebase.", err_rules: "Firestore rules block saving. Update the Rules.", err_many: "Too many attempts. Try again shortly.", err_gen: "Something went wrong. Try again.", err_cfg: "Could not load Firebase."
  }
};

var lang = rd(KEY.lang, "ar"); if (lang !== "en") lang = "ar";
var theme = rd(KEY.theme, "dark"); if (theme !== "light") theme = "dark";
function t(k) { return (T[lang] && T[lang][k]) || T.en[k] || k; }
function tx(o) { if (o == null) return ""; if (typeof o === "string") return o; return o[lang] || o.en || o.ar || ""; }
function toast(m) {
  var el = $("#toast"); el.textContent = m; el.hidden = false;
  clearTimeout(toast._t); toast._t = setTimeout(function () { el.hidden = true; }, 2600);
}

/* ---------- progress state ---------- */
var state = normalize(rd(KEY.state, null));
function normalize(s) {
  s = s && typeof s === "object" ? s : {};
  return { done: s.done && typeof s.done === "object" ? s.done : {}, marks: Array.isArray(s.marks) ? s.marks : [], quiz: s.quiz && typeof s.quiz === "object" ? s.quiz : {}, last: s.last || null };
}
function merge(a, b) {
  var o = normalize({});
  [a, b].forEach(function (x) {
    Object.keys(x.done).forEach(function (c) {
      var set = o.done[c] || (o.done[c] = []);
      (x.done[c] || []).forEach(function (id) { if (set.indexOf(id) < 0) set.push(id); });
    });
    x.marks.forEach(function (m) { if (o.marks.indexOf(m) < 0) o.marks.push(m); });
    Object.keys(x.quiz).forEach(function (k) {
      var q = x.quiz[k], cur = o.quiz[k];
      if (!cur || (q && q.s / (q.t || 1) > cur.s / (cur.t || 1))) o.quiz[k] = q;
    });
  });
  o.last = (b.last || a.last) || null;
  return o;
}
function persist() { wr(KEY.state, state); cloudSave(); }
function isDone(c, id) { return (state.done[c] || []).indexOf(id) >= 0; }
function toggleDone(c, id) {
  var set = state.done[c] || (state.done[c] = []), i = set.indexOf(id);
  if (i >= 0) set.splice(i, 1); else set.push(id);
  persist();
}
function isMark(c, id) { return state.marks.indexOf(c + ":" + id) >= 0; }
function toggleMark(c, id) {
  var k = c + ":" + id, i = state.marks.indexOf(k);
  if (i >= 0) state.marks.splice(i, 1); else state.marks.push(k);
  persist();
}
function doneCount(c) { return (state.done[c] || []).filter(function (id) { return (LESSONS[c] || []).some(function (l) { return l.id === id; }); }).length; }

/* ---------- Firebase (same project as the museum site) ---------- */
var user = null, fbp = null, saveTimer = null, cloudOk = true;
function cfgOk() { var c = window.CSM_FIREBASE; return !!(c && c.apiKey && c.projectId); }
function getFb() {
  if (fbp) return fbp;
  if (!cfgOk()) return Promise.reject(new Error("config"));
  var BASE = "https://www.gstatic.com/firebasejs/12.11.0/";
  fbp = Promise.all([import(BASE + "firebase-app.js"), import(BASE + "firebase-auth.js"), import(BASE + "firebase-firestore.js")]).then(function (m) {
    var app = m[0].initializeApp(window.CSM_FIREBASE, "csmate");
    var auth = m[1].getAuth(app), db = m[2].getFirestore(app);
    m[1].onAuthStateChanged(auth, onUser);
    return { app: app, auth: auth, db: db, A: m[1], F: m[2] };
  });
  fbp.catch(function () { fbp = null; });
  return fbp;
}
function niceError(e) {
  var c = String((e && (e.code || e.message)) || "");
  if (c.indexOf("invalid-credential") > -1 || c.indexOf("wrong-password") > -1 || c.indexOf("user-not-found") > -1 || c.indexOf("invalid-login") > -1) return t("err_invalid");
  if (c.indexOf("email-already-in-use") > -1) return t("err_exists");
  if (c.indexOf("weak-password") > -1) return t("err_weak");
  if (c.indexOf("invalid-email") > -1) return t("err_email");
  if (c.indexOf("network") > -1) return t("err_net");
  if (c.indexOf("unauthorized-domain") > -1) return t("err_domain");
  if (c.indexOf("operation-not-allowed") > -1) return t("err_op");
  if (c.indexOf("permission-denied") > -1) return t("err_rules");
  if (c.indexOf("too-many") > -1) return t("err_many");
  if (c.indexOf("popup-closed") > -1 || c.indexOf("cancelled") > -1) return "";
  if (c === "config" || c.indexOf("import") > -1 || c.indexOf("fetch") > -1) return t("err_cfg");
  return t("err_gen");
}
function onUser(u) {
  user = u || null;
  renderAccountBtn();
  if (user) {
    getFb().then(function (f) {
      return f.F.getDoc(f.F.doc(f.db, "csmate_users", user.uid)).then(function (snap) {
        var remote = snap.exists() ? normalize(snap.data().state) : normalize({});
        state = merge(remote, state);
        wr(KEY.state, state);
        return cloudWrite(f, false);
      });
    }).then(function () { route(); }).catch(function (e) { cloudOk = false; var m = niceError(e); if (m) toast(m); });
  } else { route(); }
}
function cloudWrite(f, isNew) {
  var data = { name: user.displayName || "", email: user.email || "", state: state, updatedAt: f.F.serverTimestamp() };
  if (isNew) data.createdAt = f.F.serverTimestamp();
  return f.F.setDoc(f.F.doc(f.db, "csmate_users", user.uid), data, { merge: true });
}
function cloudSave() {
  if (!user) return;
  clearTimeout(saveTimer);
  saveTimer = setTimeout(function () {
    getFb().then(function (f) { return cloudWrite(f, false); }).then(function () { cloudOk = true; }).catch(function (e) { cloudOk = false; var m = niceError(e); if (m) toast(m); });
  }, 700);
}

/* ---------- auth modal ---------- */
var mode = "in";
function openAuth(m) {
  mode = m || "in";
  var box = $("#authModal"), up = mode === "up";
  box.innerHTML = '<div class="csm-box" role="dialog" aria-modal="true">' +
    '<button class="csm-x" type="button" id="authX" aria-label="close">&times;</button>' +
    "<h2>" + esc(up ? t("signUp") : t("signIn")) + '</h2><p class="sub">' + esc(t("loginSub")) + "</p>" +
    '<form id="authForm" novalidate>' +
    (up ? '<label class="csm-field"><span>' + esc(t("name")) + '</span><input id="aName" type="text" autocomplete="name" style="direction:inherit"></label>' : "") +
    '<label class="csm-field"><span>' + esc(t("email")) + '</span><input id="aEmail" type="email" autocomplete="email" inputmode="email"></label>' +
    '<label class="csm-field"><span>' + esc(t("password")) + '</span><input id="aPass" type="password" autocomplete="' + (up ? "new-password" : "current-password") + '"></label>' +
    '<div class="csm-msg" id="aMsg" aria-live="polite"></div>' +
    '<button class="csm-btn pri" type="submit" id="aGo" style="width:100%">' + esc(up ? t("signUp") : t("signIn")) + "</button></form>" +
    '<div class="csm-or">' + esc(t("or")) + '</div><button class="csm-btn" type="button" id="aGoogle" style="width:100%">' + esc(t("google")) + "</button>" +
    '<p class="csm-sw">' + esc(up ? t("haveAcc") : t("noAcc")) + ' <a id="aSw">' + esc(up ? t("signIn") : t("signUp")) + "</a></p></div>";
  box.hidden = false;
  var msg = function (m, ok) { var e = $("#aMsg"); e.textContent = m || ""; e.className = "csm-msg " + (ok ? "ok" : "err"); };
  $("#authX").onclick = closeAuth;
  box.onclick = function (e) { if (e.target === box) closeAuth(); };
  $("#aSw").onclick = function () { openAuth(up ? "in" : "up"); };
  $("#authForm").onsubmit = function (e) {
    e.preventDefault();
    var name = up ? $("#aName").value.trim() : "", em = $("#aEmail").value.trim(), pw = $("#aPass").value;
    if (up && !name) { msg(t("needName")); return; }
    if (!em) { msg(t("err_email")); return; }
    if (!pw) { msg(t("err_invalid")); return; }
    $("#aGo").disabled = true; msg("…", true);
    getFb().then(function (f) {
      if (!up) return f.A.signInWithEmailAndPassword(f.auth, em, pw);
      return f.A.createUserWithEmailAndPassword(f.auth, em, pw).then(function (cred) {
        return f.A.updateProfile(cred.user, { displayName: name }).then(function () {
          user = cred.user; renderAccountBtn(); return cloudWrite(f, true).catch(function (er) { cloudOk = false; var m = niceError(er); if (m) toast(m); });
        }).then(function () { return cred; });
      });
    }).then(function () { closeAuth(); toast(t("welcome")); }).catch(function (er) { $("#aGo").disabled = false; msg(niceError(er)); });
  };
  $("#aGoogle").onclick = function () {
    getFb().then(function (f) { return f.A.signInWithPopup(f.auth, new f.A.GoogleAuthProvider()); })
      .then(function () { closeAuth(); toast(t("welcome")); }).catch(function (er) { msg(niceError(er)); });
  };
}
function closeAuth() { $("#authModal").hidden = true; $("#authModal").innerHTML = ""; }
function renderAccountBtn() {
  var b = $("#accountBtn");
  if (user) { b.className = "csm-account-btn on"; b.textContent = (user.displayName || user.email || "").split(" ")[0] || t("account"); b.title = t("account"); }
  else { b.className = "csm-account-btn"; b.textContent = t("signIn"); b.title = t("signIn"); }
}

/* ---------- home ---------- */
function totalLessons() { return COURSES.reduce(function (n, c) { return n + (LESSONS[c.id] || []).length; }, 0); }
function renderStats() {
  var live = COURSES.filter(function (c) { return (LESSONS[c.id] || []).length; }).length;
  $("#heroStats").innerHTML =
    '<div class="csm-stat"><b>' + live + "</b><span>" + esc(t("stTracks")) + "</span></div>" +
    '<div class="csm-stat"><b>' + totalLessons() + "</b><span>" + esc(t("stLessons")) + "</span></div>" +
    '<div class="csm-stat"><b>' + totalLessons() * 2 + "</b><span>" + esc(t("stQuiz")) + "</span></div>" +
    '<div class="csm-stat"><b>AR/EN</b><span>' + esc(t("stBi")) + "</span></div>";
}
function filteredCourses() {
  var q = $("#courseSearch").value.trim().toLowerCase(), f = $("#courseFilter").value;
  return COURSES.filter(function (c) {
    if (f !== "all" && c.category !== f) return false;
    if (!q) return true;
    return (tx(c.name) + " " + c.id + " " + tx(c.description) + " " + c.name.ar + " " + c.name.en).toLowerCase().indexOf(q) > -1;
  });
}
function renderCourses() {
  var list = filteredCourses(), grid = $("#coursesGrid");
  grid.innerHTML = list.map(function (c) {
    var n = (LESSONS[c.id] || []).length, soon = n === 0, d = soon ? 0 : doneCount(c.id);
    return '<article class="course-card' + (soon ? " is-soon" : "") + '" data-course-id="' + c.id + '" style="--course-color:' + c.color + '">' +
      '<div class="course-card-top"><span class="course-icon"><bdi dir="ltr">' + esc(c.icon) + '</bdi></span><span class="course-level">' + esc(tx(c.level)) + "</span></div>" +
      '<h3><bdi dir="ltr">' + esc(tx(c.name)) + "</bdi></h3>" +
      '<p class="course-card-description">' + esc(tx(c.description)) + "</p>" +
      '<div class="course-card-footer"><span class="course-lessons">' + (soon ? esc(t("soon")) : (d ? d + " / " : "") + n + " " + esc(t("lessonsWord"))) + "</span>" +
      (soon ? '<button class="course-open-button" type="button" disabled>' + esc(t("soon")) + "</button>"
        : '<a class="course-open-button" href="#course/' + c.id + '">' + esc(t("start")) + "</a>") +
      "</div></article>";
  }).join("");
  $("#courseCount").textContent = list.length + " " + t("courses");
  $("#emptyState").hidden = list.length !== 0;
}

/* ---------- views ---------- */
function show(view) { $("#homeView").hidden = view !== "home"; $("#appView").hidden = view === "home"; }
function guestNote() {
  return user ? "" : '<div class="csm-note">' + esc(t("guestNote")) + ' <a id="gnLink">' + esc(t("guestLink")) + "</a></div>";
}
function bindGuest() { var a = $("#gnLink"); if (a) a.onclick = function () { openAuth("in"); }; }
function course(id) { return COURSES.filter(function (c) { return c.id === id; })[0]; }

function viewCourse(id) {
  var c = course(id), ls = LESSONS[id] || [];
  if (!c || !ls.length) { location.hash = "#home"; return; }
  show("app");
  var d = doneCount(id), pct = Math.round((d / ls.length) * 100);
  var cont = state.last && state.last.c === id ? state.last.i : 0;
  $("#appView").innerHTML = '<div class="csm-wrap"><a class="csm-back" href="#courses">&larr; ' + esc(t("backCourses")) + "</a>" +
    '<div class="csm-head"><div class="csm-meta"><span>' + esc(tx(c.level)) + "</span><span>" + ls.length + " " + esc(t("lessonsWord")) + '</span></div><h1><bdi dir="ltr">' + esc(tx(c.name)) + "</bdi></h1><p>" + esc(tx(c.description)) + "</p>" +
    '<div class="csm-bar"><i style="width:' + pct + '%"></i></div><p style="margin-top:8px;font-size:14px">' + esc(t("progress")) + ": " + d + " " + esc(t("of")) + " " + ls.length + " (" + pct + "%)</p>" +
    '<div class="csm-actions"><a class="csm-btn pri" href="#lesson/' + id + "/" + cont + '">' + esc(d ? t("cont") : t("start")) + "</a></div></div>" +
    guestNote() + '<div class="csm-list">' + ls.map(function (l, i) {
      return '<a class="csm-item' + (isDone(id, l.id) ? " done" : "") + '" href="#lesson/' + id + "/" + i + '"><span class="n">' + (isDone(id, l.id) ? "&#10003;" : i + 1) + '</span><span class="t">' + esc(tx(l.title)) + "</span>" +
        (isMark(id, l.id) ? '<span class="s">&#9733;</span>' : "") + '<span class="d">' + esc(l.duration || "") + "</span></a>";
    }).join("") + "</div></div>";
  bindGuest(); window.scrollTo(0, 0);
}

function pick(pool, n, seed) {
  var a = pool.slice(), out = [], s = seed + 7;
  while (a.length && out.length < n) { s = (s * 31 + 11) % 9973; out.push(a.splice(s % a.length, 1)[0]); }
  return out;
}
function makeQuiz(cid, i) {
  var ls = LESSONS[cid], l = ls[i], others = ls.filter(function (x, j) { return j !== i; }), qs = [];
  function q(text, correct, pool, seed) {
    var opts = pick(pool, 2, seed).concat([correct]), s = (seed * 5 + i) % opts.length, ro = [];
    opts.forEach(function (o, k) { ro[(k + s) % opts.length] = o; });
    qs.push({ text: text, opts: ro, ans: ro.indexOf(correct) });
  }
  var sum = tx(l.summary);
  if (sum && others.length >= 2) q(t("qSummary"), sum, others.map(function (x) { return tx(x.summary); }).filter(function (x) { return x && x !== sum; }), i + 1);
  var ex = tx(l.explanation), tt = tx(l.title);
  if (ex && others.length >= 2) {
    var short = ex.length > 170 ? ex.slice(0, 170).replace(/\s+\S*$/, "") + "..." : ex;
    q(t("qTopic") + "\n" + short, tt, others.map(function (x) { return tx(x.title); }).filter(function (x) { return x && x !== tt; }), i + 3);
  }
  return qs;
}

function viewLesson(cid, i) {
  var c = course(cid), ls = LESSONS[cid] || [], l = ls[i];
  if (!c || !l) { location.hash = "#home"; return; }
  show("app");
  state.last = { c: cid, i: i }; wr(KEY.state, state);
  var done = isDone(cid, l.id), mk = isMark(cid, l.id), best = state.quiz[cid + ":" + l.id];
  var notes = (l.codeNotes || (l.codeExplanation && (l.codeExplanation[lang] || l.codeExplanation.en))) || [];
  var mist = (l.commonMistakes && (l.commonMistakes[lang] || l.commonMistakes.en)) || [];
  if (typeof notes === "string") notes = notes.split(/\n+/).map(function (x) { return x.trim(); }).filter(Boolean);
  if (typeof mist === "string") mist = mist.split(/\n+/).map(function (x) { return x.trim(); }).filter(Boolean);
  var qs = makeQuiz(cid, i);
  var html = '<div class="csm-wrap"><a class="csm-back" href="#course/' + cid + '">&larr; ' + esc(t("lessonList")) + "</a>" +
    '<div class="csm-head"><div class="csm-meta"><span><bdi dir="ltr">' + esc(tx(c.name)) + "</bdi></span><span><bdi dir=\"ltr\">" + (i + 1) + " / " + ls.length + "</bdi></span>" +
    (l.duration ? "<span>" + esc(l.duration) + "</span>" : "") + (l.level ? "<span>" + esc(l.level) + "</span>" : "") + "</div>" +
    "<h1>" + esc(tx(l.title)) + '</h1><div class="csm-bar"><i style="width:' + Math.round(((i + 1) / ls.length) * 100) + '%"></i></div></div>' + guestNote() +
    '<section class="csm-card"><h2>' + esc(t("explain")) + "</h2><p>" + esc(tx(l.explanation)) + "</p></section>" +
    '<section class="csm-card"><h2>' + esc(t("example")) + '</h2><pre class="csm-code" id="code">' + esc(l.code) + '</pre><button class="csm-btn" type="button" id="copyBtn">' + esc(t("copy")) + "</button>" +
    (notes.length ? '<h2 style="margin-top:18px">' + esc(t("codeNotes")) + "</h2><ul>" + notes.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("") + "</ul>" : "") + "</section>" +
    (mist.length ? '<section class="csm-card"><h2>' + esc(t("mistakes")) + "</h2><ul>" + mist.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("") + "</ul></section>" : "") +
    '<section class="csm-card"><h2>' + esc(t("exercise")) + "</h2><p>" + esc(tx(l.exercise)) + "</p></section>" +
    '<section class="csm-card"><h2>' + esc(t("summary")) + "</h2><p>" + esc(tx(l.summary)) + "</p></section>" +
    (qs.length ? '<section class="csm-card" id="quizBox"><h2>' + esc(t("quiz")) + (best ? " (" + best.s + "/" + best.t + ")" : "") + "</h2>" +
      qs.map(function (q, qi) {
        return '<div class="csm-q"><b>' + esc(q.text).replace(/\n/g, "<br>") + "</b>" + q.opts.map(function (o, oi) {
          return '<label class="csm-opt"><input type="radio" name="q' + qi + '" value="' + oi + '"><span>' + esc(o) + "</span></label>";
        }).join("") + "</div>";
      }).join("") + '<div class="csm-msg" id="qMsg"></div><button class="csm-btn pri" type="button" id="qCheck">' + esc(t("check")) + "</button></section>" : "") +
    '<div class="csm-actions"><button class="csm-btn' + (done ? " ok" : " pri") + '" type="button" id="doneBtn">' + (done ? "&#10003; " + esc(t("done")) : esc(t("markDone"))) + "</button>" +
    '<button class="csm-btn" type="button" id="markBtn">' + (mk ? "&#9733; " + esc(t("marked")) : "&#9734; " + esc(t("mark"))) + "</button></div>" +
    '<div class="csm-actions"><a class="csm-btn' + (i === 0 ? " off" : "") + '" href="#lesson/' + cid + "/" + (i - 1) + '">&larr; ' + esc(t("prev")) + "</a>" +
    '<a class="csm-btn' + (i === ls.length - 1 ? " off" : "") + '" href="#lesson/' + cid + "/" + (i + 1) + '">' + esc(t("next")) + " &rarr;</a></div></div>";
  $("#appView").innerHTML = html;
  bindGuest(); window.scrollTo(0, 0);
  $("#copyBtn").onclick = function () {
    var txt = l.code, ok = function () { toast(t("copied")); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(ok, ok); else ok();
  };
  $("#doneBtn").onclick = function () { toggleDone(cid, l.id); viewLesson(cid, i); };
  $("#markBtn").onclick = function () { toggleMark(cid, l.id); viewLesson(cid, i); };
  var chk = $("#qCheck");
  if (chk) chk.onclick = function () {
    var ok = 0, all = true;
    qs.forEach(function (q, qi) {
      var sel = $('input[name="q' + qi + '"]:checked');
      if (!sel) { all = false; return; }
    });
    if (!all) { $("#qMsg").textContent = t("pickAll"); $("#qMsg").className = "csm-msg err"; return; }
    qs.forEach(function (q, qi) {
      var labels = $$('input[name="q' + qi + '"]').map(function (x) { return x.parentNode; });
      var sel = Number($('input[name="q' + qi + '"]:checked').value);
      labels.forEach(function (lb, oi) { lb.className = "csm-opt" + (oi === q.ans ? " good" : oi === sel ? " bad" : ""); });
      if (sel === q.ans) ok++;
    });
    var key = cid + ":" + l.id, cur = state.quiz[key];
    if (!cur || ok / qs.length >= cur.s / cur.t) state.quiz[key] = { s: ok, t: qs.length };
    persist();
    $("#qMsg").textContent = t("score") + ": " + ok + " / " + qs.length;
    $("#qMsg").className = "csm-msg " + (ok === qs.length ? "ok" : "err");
  };
}

function viewAccount() {
  if (!user) { location.hash = "#home"; openAuth("in"); return; }
  show("app");
  var marks = state.marks.map(function (k) {
    var p = k.split(":"), c = course(p[0]), ls = LESSONS[p[0]] || [], idx = -1;
    ls.forEach(function (l, j) { if (l.id === p[1]) idx = j; });
    return idx < 0 ? "" : '<a class="csm-item" href="#lesson/' + p[0] + "/" + idx + '"><span class="n">&#9733;</span><span class="t">' + esc(tx(ls[idx].title)) + '</span><span class="d"><bdi dir="ltr">' + esc(tx(c.name)) + "</bdi></span></a>";
  }).join("");
  var prog = COURSES.filter(function (c) { return (LESSONS[c.id] || []).length; }).map(function (c) {
    var n = LESSONS[c.id].length, d = doneCount(c.id);
    return '<a class="csm-item" href="#course/' + c.id + '"><span class="n"><bdi dir="ltr">' + esc(c.icon) + '</bdi></span><span class="t"><bdi dir="ltr">' + esc(tx(c.name)) + '</bdi><div class="csm-bar"><i style="width:' + Math.round((d / n) * 100) + '%"></i></div></span><span class="d">' + d + " / " + n + "</span></a>";
  }).join("");
  $("#appView").innerHTML = '<div class="csm-wrap"><div class="csm-head"><h1>' + esc(t("hello")) + " " + esc(user.displayName || "") + "</h1><p dir=\"ltr\" style=\"text-align:start\">" + esc(user.email || "") + "</p>" +
    '<p style="margin-top:8px;font-size:14px">' + esc(cloudOk ? t("synced") : t("err_rules")) + '</p><div class="csm-actions"><button class="csm-btn" type="button" id="outBtn">' + esc(t("signOut")) + "</button></div></div>" +
    '<section class="csm-card"><h2>' + esc(t("myProgress")) + '</h2><div class="csm-list">' + prog + "</div></section>" +
    '<section class="csm-card"><h2>' + esc(t("mySaved")) + '</h2><div class="csm-list">' + (marks || "<p>" + esc(t("noSaved")) + "</p>") + "</div></section></div>";
  $("#outBtn").onclick = function () {
    getFb().then(function (f) { return f.A.signOut(f.auth); }).then(function () { toast(t("signedOut")); location.hash = "#home"; });
  };
  window.scrollTo(0, 0);
}

/* ---------- routing ---------- */
function route() {
  var h = (location.hash || "#home").replace(/^#/, ""), p = h.split("/");
  $("#mainNav").classList.remove("is-open"); $("#menuToggle").setAttribute("aria-expanded", "false");
  if (p[0] === "course") return viewCourse(p[1]);
  if (p[0] === "lesson") return viewLesson(p[1], Number(p[2]) || 0);
  if (p[0] === "account") return viewAccount();
  show("home"); renderCourses();
  var target = document.getElementById(p[0] || "home");
  if (target && ["home", "courses", "roadmap", "about"].indexOf(p[0] || "home") > -1) {
    setTimeout(function () { target.scrollIntoView(); }, 0);
  }
}

/* ---------- static UI ---------- */
function applyStatic() {
  document.documentElement.lang = lang; document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  document.title = lang === "ar" ? "CS MATE | تعلم البرمجة" : "CS MATE | Learn Programming";
  $$("[data-t]").forEach(function (e) { e.textContent = t(e.getAttribute("data-t")); });
  $$("[data-tp]").forEach(function (e) { e.placeholder = t(e.getAttribute("data-tp")); });
  $("#languageToggle").textContent = lang === "ar" ? "EN" : "عربي";
  document.body.classList.toggle("light-theme", theme === "light");
  $("#themeIcon").textContent = theme === "light" ? "\uD83C\uDF19" : "\u2600\uFE0F";
  renderAccountBtn(); renderStats();
}
$("#languageToggle").onclick = function () { lang = lang === "ar" ? "en" : "ar"; wr(KEY.lang, lang); applyStatic(); route(); };
$("#themeToggle").onclick = function () { theme = theme === "light" ? "dark" : "light"; wr(KEY.theme, theme); applyStatic(); };
$("#accountBtn").onclick = function () { if (user) location.hash = "#account"; else openAuth("in"); };
$("#menuToggle").onclick = function () { var n = $("#mainNav"), o = n.classList.toggle("is-open"); this.setAttribute("aria-expanded", o ? "true" : "false"); };
$("#courseSearch").oninput = renderCourses;
$("#courseFilter").onchange = renderCourses;
$("#currentYear").textContent = new Date().getFullYear();
window.addEventListener("hashchange", route);
document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeAuth(); });

applyStatic();
route();
/* start Firebase quietly so a returning student is recognized */
if (cfgOk()) getFb().catch(function () {});
})();
