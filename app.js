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
  return { done: s.done && typeof s.done === "object" ? s.done : {}, marks: Array.isArray(s.marks) ? s.marks : [], quiz: s.quiz && typeof s.quiz === "object" ? s.quiz : {}, last: s.last || null, exam: s.exam && typeof s.exam === "object" ? s.exam : {} };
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
  [a, b].forEach(function (x) { Object.keys(x.exam || {}).forEach(function (k) { var e = x.exam[k], cur = o.exam[k]; if (e && e.passed && (!cur || (e.date || "") < (cur.date || "") || !cur.passed)) o.exam[k] = e; }); });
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
        var prof = snap.exists() && snap.data().profile ? snap.data().profile : {};
        if (prof.certName) wr("csmate_certname", prof.certName);
        if (prof.certPhoto) wr("csmate_certphoto", prof.certPhoto);
        countSignup(f, !snap.exists());
        return cloudWrite(f, false);
      }).then(function () { cloudSaveProfile(); });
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

function cloudSaveProfile() {
  if (!user) return;
  getFb().then(function (f) {
    return f.F.setDoc(f.F.doc(f.db, "csmate_users", user.uid), { profile: { certName: rd("csmate_certname", ""), certPhoto: rd("csmate_certphoto", "") } }, { merge: true });
  }).catch(function (e) { cloudOk = false; var m = niceError(e); if (m) toast(m); });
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
    '<div class="csm-actions"><a class="csm-btn pri" href="#lesson/' + id + "/" + cont + '">' + esc(d ? t("cont") : t("start")) + "</a>" + (d >= ls.length ? '<a class="csm-btn ' + (passed(id) ? "ok" : "") + '" href="#exam/' + id + '">&#128221; ' + esc(t("examBtn")) + "</a>" + (passed(id) ? '<button class="csm-btn ok" type="button" id="certBtn">&#127942; ' + esc(t("certBtn")) + "</button>" : "") : "") + "</div></div>" +
    guestNote() + '<div class="csm-list">' + ls.map(function (l, i) {
      return '<a class="csm-item' + (isDone(id, l.id) ? " done" : "") + '" href="#lesson/' + id + "/" + i + '"><span class="n">' + (isDone(id, l.id) ? "&#10003;" : i + 1) + '</span><span class="t">' + esc(tx(l.title)) + "</span>" +
        (isMark(id, l.id) ? '<span class="s">&#9733;</span>' : "") + '<span class="d">' + esc(l.duration || "") + "</span></a>";
    }).join("") + "</div>" + videosHtml(id) + "</div>";
  bindGuest(); if ($("#certBtn")) $("#certBtn").onclick = function () { openCert(id); }; window.scrollTo(0, 0);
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
    '<section class="csm-card"><h2>' + esc(t("exercise")) + "</h2><p>" + esc(tx(l.exercise)) + "</p></section>" + interactiveHtml(cid, i, l) +
    '<section class="csm-card"><h2>' + esc(t("summary")) + "</h2><p>" + esc(tx(l.summary)) + "</p></section>" +
    (qs.length ? '<section class="csm-card" id="quizBox"><h2>' + esc(t("quiz")) + (best ? " (" + best.s + "/" + best.t + ")" : "") + "</h2>" +
      qs.map(function (q, qi) {
        return '<div class="csm-q"><b>' + esc(q.text).replace(/\n/g, "<br>") + "</b>" + q.opts.map(function (o, oi) {
          return '<label class="csm-opt"><input type="radio" name="q' + qi + '" value="' + oi + '"><span dir="auto">' + esc(o) + "</span></label>";
        }).join("") + "</div>";
      }).join("") + '<div class="csm-msg" id="qMsg"></div><button class="csm-btn pri" type="button" id="qCheck">' + esc(t("check")) + "</button></section>" : "") +
    '<div class="csm-actions"><button class="csm-btn' + (done ? " ok" : " pri") + '" type="button" id="doneBtn">' + (done ? "&#10003; " + esc(t("done")) : esc(t("markDone"))) + "</button>" +
    '<button class="csm-btn" type="button" id="markBtn">' + (mk ? "&#9733; " + esc(t("marked")) : "&#9734; " + esc(t("mark"))) + "</button></div>" +
    '<div class="csm-actions"><a class="csm-btn' + (i === 0 ? " off" : "") + '" href="#lesson/' + cid + "/" + (i - 1) + '">&larr; ' + esc(t("prev")) + "</a>" +
    '<a class="csm-btn' + (i === ls.length - 1 ? " off" : "") + '" href="#lesson/' + cid + "/" + (i + 1) + '">' + esc(t("next")) + " &rarr;</a></div></div>";
  $("#appView").innerHTML = html;
  bindGuest(); bindInteractive(cid, i, l); window.scrollTo(0, 0);
  $("#copyBtn").onclick = function () {
    var txt = l.code, ok = function () { toast(t("copied")); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(ok, ok); else ok();
  };
  $("#doneBtn").onclick = function () { var was = allDone(cid); toggleDone(cid, l.id); viewLesson(cid, i); if (!was && allDone(cid)) toast(t("examBtn") + ": " + tx(course(cid).name)); };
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

/* ---------- final exam + completion certificate ---------- */
var PASS = 0.7, EXAM_N = 10;
T.ar.examBtn = "الاختبار النهائي"; T.ar.examTitle = "الاختبار النهائي"; T.ar.examIntro = "10 أسئلة من دروس المسار. تحتاج 70% أو أكثر لتحصل على الشهادة. يمكنك إعادة المحاولة بأسئلة جديدة."; T.ar.examSubmit = "تسليم الاختبار";
T.ar.examPass = "مبروك! نجحت في الاختبار"; T.ar.examFail = "لم تصل لنسبة النجاح بعد. راجع الدروس وحاول مرة أخرى."; T.ar.examRetry = "إعادة المحاولة"; T.ar.examLocked = "أكمل كل دروس المسار أولًا لفتح الاختبار النهائي.";
T.ar.certBtn = "شهادتك"; T.ar.certName = "اكتب اسمك كما تريده في الشهادة"; T.ar.certMake = "إنشاء الشهادة"; T.ar.certDl = "تحميل الشهادة (صورة)"; T.ar.certPrint = "طباعة / حفظ PDF"; T.ar.certClose = "إغلاق"; T.ar.certEdit = "تغيير الاسم";
T.ar.scoreWord = "النتيجة"; T.ar.certPhoto = "أضف صورتك الشخصية (اختياري)"; T.ar.certPhotoRm = "إزالة الصورة";
T.en.examBtn = "Final exam"; T.en.examTitle = "Final exam"; T.en.examIntro = "10 questions from the track lessons. You need 70% or more to earn the certificate. You can retry with new questions."; T.en.examSubmit = "Submit exam";
T.en.examPass = "Congratulations! You passed the exam"; T.en.examFail = "You have not reached the pass mark yet. Review the lessons and try again."; T.en.examRetry = "Try again"; T.en.examLocked = "Finish every lesson in the track first to unlock the final exam.";
T.en.certBtn = "Your certificate"; T.en.certName = "Type your name as it should appear on the certificate"; T.en.certMake = "Create certificate"; T.en.certDl = "Download certificate (image)"; T.en.certPrint = "Print / Save as PDF"; T.en.certClose = "Close"; T.en.certEdit = "Change name";
T.en.scoreWord = "Score"; T.en.certPhoto = "Add your profile photo (optional)"; T.en.certPhotoRm = "Remove photo";
T.ar.vidTitle = "شاهد على يوتيوب"; T.ar.vidDesc = "شروحات مختارة لهذا المسار على يوتيوب."; T.ar.vidWatch = "شاهد على يوتيوب";
T.ar.playTitle = "جرّب الكود بنفسك"; T.ar.playRun = "تشغيل"; T.ar.playReset = "إعادة"; T.ar.playOut = "الناتج";
T.ar.fillTitle = "أكمل الكود الناقص"; T.ar.fillCheck = "تحقق"; T.ar.fillHint = "تلميح"; T.ar.fillOk = "صحيح! أحسنت"; T.ar.fillBad = "غير صحيح، حاول مرة أخرى"; T.ar.fillHintPre = "الكلمة الناقصة تبدأ بـ";
T.en.playTitle = "Try the code yourself"; T.en.playRun = "Run"; T.en.playReset = "Reset"; T.en.playOut = "Output";
T.en.fillTitle = "Complete the missing code"; T.en.fillCheck = "Check"; T.en.fillHint = "Hint"; T.en.fillOk = "Correct! Well done"; T.en.fillBad = "Not quite, try again"; T.en.fillHintPre = "The missing word starts with";
T.ar.statsTitle = "إحصائيات المنصة"; T.ar.stVisitors = "زيارة للمنصة"; T.ar.stToday = "زيارة اليوم"; T.ar.stUsers = "حساب مسجل"; T.ar.stWait = "جاري تحميل الأرقام...";
T.ar.certPromoTitle = "أنهِ المسار واحصل على شهادة"; T.ar.certPromoDesc = "كل مسار ينتهي باختبار نهائي. اجتزه بنسبة 70% أو أكثر وتحصل على شهادة إتمام باسمك، جاهزة للتحميل أو الطباعة. ويمكنك إضافة صورتك الشخصية لتظهر على الشهادة. هكذا تبدو:"; T.ar.certPromoBtn = "ابدأ مسارك الآن";
T.en.certPromoTitle = "Finish a track, earn a certificate"; T.en.certPromoDesc = "Every track ends with a final exam. Pass it with 70% or more and get a completion certificate with your name, ready to download or print. You can also add your own photo so it appears on the certificate. This is how it looks:"; T.en.certPromoBtn = "Start your track now";
T.en.statsTitle = "Platform stats"; T.en.stVisitors = "total visits"; T.en.stToday = "visits today"; T.en.stUsers = "registered accounts"; T.en.stWait = "Loading numbers...";
T.en.vidTitle = "Watch on YouTube"; T.en.vidDesc = "Hand-picked YouTube tutorials for this track."; T.en.vidWatch = "Watch on YouTube";
function localDate() { var d = new Date(), z = function (n) { return (n < 10 ? "0" : "") + n; }; return d.getFullYear() + "-" + z(d.getMonth() + 1) + "-" + z(d.getDate()); }
function allDone(cid) { var n = (LESSONS[cid] || []).length; return n > 0 && doneCount(cid) >= n; }
function passed(cid) { return !!(state.exam && state.exam[cid] && state.exam[cid].passed); }
function certHash(s) { var h = 5381; for (var i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(16).toUpperCase().padStart(8, "0"); }
function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
function buildExam(cid) {
  var bank = window.CSM_EXAMS && window.CSM_EXAMS[cid];
  if (bank && bank.length >= EXAM_N) {
    return shuffle(bank.slice()).slice(0, EXAM_N).map(function (q) {
      var texts = q.o.map(function (o) { return typeof o === "string" ? o : (o[lang] || o.en); }), correct = texts[q.a], opts = shuffle(texts.slice());
      return { text: q.q[lang] || q.q.en, opts: opts, ans: opts.indexOf(correct) };
    });
  }
  var idx = shuffle((LESSONS[cid] || []).map(function (l, i) { return i; })), out = [];
  for (var k = 0; k < idx.length && out.length < EXAM_N; k++) {
    var qs = makeQuiz(cid, idx[k]); if (!qs.length) continue;
    var q = qs[Math.floor(Math.random() * qs.length)], correct = q.opts[q.ans], opts = shuffle(q.opts);
    out.push({ text: q.text, opts: opts, ans: opts.indexOf(correct) });
  }
  return out;
}
function viewExam(cid) {
  var c = course(cid);
  if (!c || !(LESSONS[cid] || []).length) { location.hash = "#home"; return; }
  show("app"); window.scrollTo(0, 0);
  var back = '<a class="csm-back" href="#course/' + cid + '">&larr; ' + esc(tx(c.name)) + "</a>";
  if (!allDone(cid)) { $("#appView").innerHTML = '<div class="csm-wrap">' + back + '<section class="csm-card"><p>' + esc(t("examLocked")) + "</p></section></div>"; return; }
  var qs = buildExam(cid);
  $("#appView").innerHTML = '<div class="csm-wrap">' + back + '<div class="csm-head"><h1>' + esc(t("examTitle")) + ' <bdi dir="ltr">' + esc(tx(c.name)) + "</bdi></h1><p>" + esc(t("examIntro")) + "</p></div>" +
    '<section class="csm-card">' + qs.map(function (q, qi) {
      return '<div class="csm-q"><p style="font-weight:700;white-space:pre-line">' + (qi + 1) + ". " + esc(q.text) + "</p>" + q.opts.map(function (o, oi) {
        return '<label class="csm-opt"><input type="radio" name="x' + qi + '" value="' + oi + '"><span dir="auto">' + esc(o) + "</span></label>";
      }).join("") + "</div>";
    }).join("") + '<div class="csm-msg" id="xMsg"></div><div class="csm-actions"><button class="csm-btn pri" type="button" id="xGo">' + esc(t("examSubmit")) + '</button></div></section><div id="xRes"></div></div>';
  $("#xGo").onclick = function () {
    var ok = 0, all = true;
    qs.forEach(function (q, qi) { if (!$('input[name="x' + qi + '"]:checked')) all = false; });
    if (!all) { $("#xMsg").textContent = t("pickAll"); $("#xMsg").className = "csm-msg err"; return; }
    qs.forEach(function (q, qi) {
      var sel = Number($('input[name="x' + qi + '"]:checked').value), labels = $$('input[name="x' + qi + '"]').map(function (r) { return r.parentNode; });
      labels.forEach(function (lb, oi) { lb.className = "csm-opt" + (oi === q.ans ? " good" : oi === sel ? " bad" : ""); });
      if (sel === q.ans) ok++;
    });
    var pct = Math.round((ok / qs.length) * 100), pass = ok / qs.length >= PASS;
    $("#xGo").disabled = true;
    state.exam = state.exam || {};
    var prev = state.exam[cid];
    if (pass && !(prev && prev.passed)) state.exam[cid] = { passed: true, pct: pct, date: localDate() };
    else if (pass && prev && pct > prev.pct) { prev.pct = pct; }
    persist();
    $("#xMsg").textContent = t("scoreWord") + ": " + ok + " / " + qs.length + " (" + pct + "%)";
    $("#xMsg").className = "csm-msg " + (pass ? "ok" : "err");
    $("#xRes").innerHTML = '<section class="csm-card"><h2>' + esc(pass ? t("examPass") : t("examFail")) + '</h2><div class="csm-actions">' +
      (pass ? '<button class="csm-btn ok" type="button" id="xCert">&#127942; ' + esc(t("certBtn")) + "</button>" : "") +
      '<button class="csm-btn" type="button" id="xRetry">' + esc(t("examRetry")) + "</button></div></section>";
    if (pass) $("#xCert").onclick = function () { openCert(cid); };
    $("#xRetry").onclick = function () { viewExam(cid); };
    $("#xRes").scrollIntoView();
  };
}
function loadFonts() {
  if (!document.fonts || !document.fonts.load) return Promise.resolve();
  return Promise.all(["800 60px 'Playfair Display'", "600 30px 'Playfair Display'", "400 60px 'Great Vibes'", "800 60px Cairo", "500 30px Cairo", "500 30px Inter", "700 30px Inter"].map(function (f) { return document.fonts.load(f, "AaشHello"); })).catch(function () {});
}
function drawCert(cid, name, photo, exOverride) {
  var c = course(cid), ex = exOverride || state.exam[cid], W = 1600, H = 1130, cv = document.createElement("canvas"); cv.width = W; cv.height = H;
  var g = cv.getContext("2d"), SERIF = "'Playfair Display', Georgia, serif", AR = "Cairo, 'Noto Sans Arabic', Arial, sans-serif", SANS = "Inter, Arial, sans-serif", SCRIPT = "'Great Vibes', 'Brush Script MT', cursive";
  var NAVY = "#f1f3ff", GOLD = "#a855f7", GOLD2 = "#36d9f5", INK = "#aeb4d6", BLUE = "#4f8cff";
  var bg = g.createLinearGradient(0, 0, W, H); bg.addColorStop(0, "#080914"); bg.addColorStop(1, "#161a3a"); g.fillStyle = bg; g.fillRect(0, 0, W, H);
  // faint watermark pattern
  g.save(); g.globalAlpha = 0.045; g.fillStyle = NAVY; g.font = "800 120px " + SANS; g.textAlign = "center";
  for (var yy = 160; yy < H; yy += 220) for (var xx = 130 + ((yy / 220) % 2) * 130; xx < W; xx += 260) g.fillText("</>", xx, yy);
  g.restore();
  // borders
  var gb = g.createLinearGradient(0, 0, W, 0); gb.addColorStop(0, GOLD); gb.addColorStop(0.5, BLUE); gb.addColorStop(1, GOLD2);
  g.strokeStyle = gb; g.lineWidth = 14; g.strokeRect(34, 34, W - 68, H - 68);
  g.strokeStyle = "#2c3160"; g.lineWidth = 3; g.strokeRect(62, 62, W - 124, H - 124);
  g.strokeStyle = GOLD; g.lineWidth = 1.5; g.strokeRect(74, 74, W - 148, H - 148);
  [[74, 74, 1, 1], [W - 74, 74, -1, 1], [74, H - 74, 1, -1], [W - 74, H - 74, -1, -1]].forEach(function (p) {
    g.save(); g.translate(p[0], p[1]); g.scale(p[2], p[3]); g.fillStyle = BLUE; g.fillRect(0, 0, 64, 10); g.fillRect(0, 0, 10, 64);
    g.fillStyle = GOLD; g.beginPath(); g.moveTo(26, 26); g.lineTo(46, 26); g.lineTo(26, 46); g.closePath(); g.fill(); g.restore();
  });
  if (photo) {
    var px = W - 215, py = 192, pr = 62, pg = g.createLinearGradient(px - pr, py - pr, px + pr, py + pr); pg.addColorStop(0, GOLD); pg.addColorStop(0.5, BLUE); pg.addColorStop(1, GOLD2);
    g.fillStyle = pg; g.beginPath(); g.arc(px, py, pr + 7, 0, Math.PI * 2); g.fill();
    g.save(); g.beginPath(); g.arc(px, py, pr, 0, Math.PI * 2); g.clip();
    var sc = Math.max((2 * pr) / photo.width, (2 * pr) / photo.height), dw = photo.width * sc, dh = photo.height * sc;
    g.drawImage(photo, px - dw / 2, py - dh / 2, dw, dh); g.restore();
  }
  g.textAlign = "center"; g.direction = "ltr";
  function T1(txt, y, font, color, dir) { g.direction = dir || "ltr"; g.font = font; g.fillStyle = color; g.fillText(txt, W / 2, y); g.direction = "ltr"; }
  // logo
  var r = 40, lx = W / 2 - r, ly = 118; var lg = g.createLinearGradient(lx, ly, lx + 2 * r, ly + 2 * r); lg.addColorStop(0, GOLD); lg.addColorStop(1, BLUE); g.fillStyle = lg; g.beginPath(); g.moveTo(lx + 14, ly); g.arcTo(lx + 2 * r, ly, lx + 2 * r, ly + 2 * r, 14); g.arcTo(lx + 2 * r, ly + 2 * r, lx, ly + 2 * r, 14); g.arcTo(lx, ly + 2 * r, lx, ly, 14); g.arcTo(lx, ly, lx + 2 * r, ly, 14); g.fill();
  T1("</>", ly + 54, "800 32px " + SANS, "#ffffff");
  T1("CS MATE", 250, "700 30px " + SANS, NAVY);
  T1("CERTIFICATE OF COMPLETION", 335, "800 66px " + SERIF, NAVY);
  T1("شهادة إتمام", 405, "800 52px " + AR, GOLD, "rtl");
  g.strokeStyle = GOLD; g.lineWidth = 2; g.beginPath(); g.moveTo(W / 2 - 160, 435); g.lineTo(W / 2 + 160, 435); g.stroke();
  g.fillStyle = GOLD; g.beginPath(); g.moveTo(W / 2, 427); g.lineTo(W / 2 + 8, 435); g.lineTo(W / 2, 443); g.lineTo(W / 2 - 8, 435); g.fill();
  T1("This is to certify that  |  نشهد بأن", 490, "500 27px " + SANS, INK);
  var isAr = /[\u0600-\u06FF]/.test(name), size = 96, f;
  function nf(s) { return isAr ? "800 " + s + "px " + AR : "400 " + s + "px " + SCRIPT; }
  g.font = nf(size); while (g.measureText(name).width > W - 360 && size > 36) { size -= 4; g.font = nf(size); }
  T1(name, 598, nf(size), NAVY, isAr ? "rtl" : "ltr");
  g.strokeStyle = BLUE; g.lineWidth = 1.5; g.beginPath(); g.moveTo(330, 628); g.lineTo(W - 330, 628); g.stroke();
  T1("has successfully completed the track and passed the final exam", 688, "500 27px " + SANS, INK);
  T1("أتمّ بنجاح مسار الدورة واجتاز الاختبار النهائي", 730, "500 27px " + AR, INK, "rtl");
  var cname = tx(c.name); T1(c.name.en + (c.name.ar && c.name.ar !== c.name.en ? "  |  " + c.name.ar : ""), 805, "800 58px " + SERIF, NAVY);
  T1((ex.pct) + "%  " + "score  |  النتيجة", 858, "600 27px " + SANS, GOLD);
  // seal
  var sx = W / 2, sy = 950, sr = 66, i;
  var rg = g.createLinearGradient(sx - 70, sy, sx + 70, sy); rg.addColorStop(0, GOLD); rg.addColorStop(1, BLUE); g.fillStyle = rg; g.beginPath(); g.moveTo(sx - 38, sy + 40); g.lineTo(sx - 70, sy + 125); g.lineTo(sx - 40, sy + 108); g.lineTo(sx - 18, sy + 128); g.lineTo(sx - 6, sy + 55); g.fill();
  g.beginPath(); g.moveTo(sx + 38, sy + 40); g.lineTo(sx + 70, sy + 125); g.lineTo(sx + 40, sy + 108); g.lineTo(sx + 18, sy + 128); g.lineTo(sx + 6, sy + 55); g.fill();
  var sg = g.createRadialGradient(sx - 15, sy - 20, 10, sx, sy, sr + 6); sg.addColorStop(0, GOLD2); sg.addColorStop(0.5, BLUE); sg.addColorStop(1, GOLD);
  g.fillStyle = sg; g.beginPath(); for (i = 0; i < 48; i++) { var a = (i / 48) * Math.PI * 2, rr = i % 2 ? sr : sr + 7; g.lineTo(sx + Math.cos(a) * rr, sy + Math.sin(a) * rr); } g.closePath(); g.fill();
  g.strokeStyle = "#ffffff"; g.lineWidth = 3; g.beginPath(); g.arc(sx, sy, sr - 12, 0, Math.PI * 2); g.stroke();
  g.fillStyle = "#ffffff"; g.beginPath(); for (i = 0; i < 10; i++) { var b = -Math.PI / 2 + (i * Math.PI) / 5, q = i % 2 ? 11 : 26; g.lineTo(sx + Math.cos(b) * q, sy - 6 + Math.sin(b) * q); } g.closePath(); g.fill();
  T1("CS MATE", sy + 40, "800 15px " + SANS, "#ffffff");
  // signature (left) and date/id (right)
  g.strokeStyle = NAVY; g.lineWidth = 1.5; g.beginPath(); g.moveTo(190, 990); g.lineTo(500, 990); g.stroke();
  g.textAlign = "center"; g.font = "400 58px " + SCRIPT; g.fillStyle = NAVY; g.fillText("Queen", 345, 962);
  g.font = "500 20px " + SANS; g.fillStyle = INK; g.fillText("Authorized signature", 345, 1015);
  g.direction = "rtl"; g.font = "500 20px " + AR; g.fillText("توقيع المنصة", 345, 1042); g.direction = "ltr";
  g.strokeStyle = NAVY; g.beginPath(); g.moveTo(W - 500, 990); g.lineTo(W - 190, 990); g.stroke();
  g.font = "700 28px " + SANS; g.fillStyle = NAVY; g.fillText(ex.date, W - 345, 972);
  g.font = "500 20px " + SANS; g.fillStyle = INK; g.fillText("Date of issue", W - 345, 1015);
  g.direction = "rtl"; g.font = "500 20px " + AR; g.fillText("تاريخ الإصدار", W - 345, 1042); g.direction = "ltr";
  var id = "CSM-" + cid.toUpperCase().slice(0, 4) + "-" + certHash(name + "|" + cid + "|" + ex.date);
  g.font = "500 16px " + SANS; g.fillStyle = "#8a90b8"; g.fillText("No. " + id, W - 345, 1070);
  return cv;
}
function renderCertPreview() {
  var img = document.getElementById("certPreviewImg");
  if (!img) return;
  loadFonts().then(function () {
    try {
      var name = lang === "ar" ? "اسم الطالب" : "Student Name";
      var av = document.createElement("canvas"); av.width = 320; av.height = 320;
      var a = av.getContext("2d"), ag = a.createLinearGradient(0, 0, 320, 320); ag.addColorStop(0, "#3b3f7a"); ag.addColorStop(1, "#1c2050");
      a.fillStyle = ag; a.fillRect(0, 0, 320, 320); a.fillStyle = "#aeb4d6";
      a.beginPath(); a.arc(160, 125, 58, 0, Math.PI * 2); a.fill();
      a.beginPath(); a.ellipse(160, 300, 105, 85, 0, 0, Math.PI * 2); a.fill();
      var cv = drawCert("python", name, av, { pct: 100, date: "2026-01-01" });
      img.src = cv.toDataURL("image/png");
    } catch (e) {}
  });
}
function openCert(cid) {
  var m = $("#authModal"), saved = rd("csmate_certname", "") || (user && user.displayName) || "", photoUrl = rd("csmate_certphoto", "");
  function close() { m.hidden = true; m.innerHTML = ""; }
  function ask() {
    m.hidden = false;
    m.innerHTML = '<div class="csm-card" style="max-width:480px;width:100%"><h2>' + esc(t("examPass")) + '</h2><label class="csm-field"><span>' + esc(t("certName")) + '</span><input id="certNm" type="text" value="' + esc(saved) + '" style="direction:inherit"></label>' +
      '<label class="csm-field"><span>' + esc(t("certPhoto")) + '</span><input id="certPh" type="file" accept="image/*"></label>' + (photoUrl ? '<div style="display:flex;align-items:center;gap:10px;margin-bottom:12px"><img src="' + photoUrl + '" alt="" style="width:48px;height:48px;border-radius:50%;object-fit:cover"><button class="csm-btn" id="certPhRm" type="button">' + esc(t("certPhotoRm")) + "</button></div>" : "") +
      '<div class="csm-actions"><button class="csm-btn pri" id="certGo" type="button">' + esc(t("certMake")) + '</button><button class="csm-btn" id="certX" type="button">' + esc(t("certClose")) + "</button></div></div>";
    $("#certX").onclick = close;
    if ($("#certPhRm")) $("#certPhRm").onclick = function () { photoUrl = ""; wr("csmate_certphoto", ""); cloudSaveProfile(); ask(); };
    $("#certPh").onchange = function () {
      var f = this.files && this.files[0]; if (!f) return;
      var rdr = new FileReader(); rdr.onload = function () {
        var im = new Image(); im.onload = function () {
          var c2 = document.createElement("canvas"), n = 320, sc = Math.max(n / im.width, n / im.height); c2.width = n; c2.height = n;
          c2.getContext("2d").drawImage(im, (n - im.width * sc) / 2, (n - im.height * sc) / 2, im.width * sc, im.height * sc);
          photoUrl = c2.toDataURL("image/jpeg", 0.85); wr("csmate_certphoto", photoUrl); cloudSaveProfile();
          var nv = $("#certNm").value; saved = nv.trim() || saved; ask();
        }; im.src = rdr.result;
      }; rdr.readAsDataURL(f);
    };
    $("#certGo").onclick = function () { var v = $("#certNm").value.trim(); if (!v) { $("#certNm").focus(); return; } saved = v; wr("csmate_certname", v); cloudSaveProfile(); view(v); };
  }
  function view(name) {
    var imgP = photoUrl ? new Promise(function (res) { var im = new Image(); im.onload = function () { res(im); }; im.onerror = function () { res(null); }; im.src = photoUrl; }) : Promise.resolve(null);
    Promise.all([loadFonts(), imgP]).then(function (r) {
      var cv = drawCert(cid, name, r[1]), url = cv.toDataURL("image/png");
      m.hidden = false;
      m.innerHTML = '<div class="csm-card" style="max-width:960px;width:100%;max-height:92vh;overflow:auto"><img id="certImg" alt="certificate" src="' + url + '" style="width:100%;border-radius:8px;display:block">' +
        '<div class="csm-actions" style="margin-top:14px"><a class="csm-btn pri" id="certDl" download="CS-MATE-certificate-' + esc(cid) + '.png" href="' + url + '">' + esc(t("certDl")) + '</a><button class="csm-btn" id="certPr" type="button">' + esc(t("certPrint")) + '</button><button class="csm-btn" id="certEd" type="button">' + esc(t("certEdit")) + '</button><button class="csm-btn" id="certX" type="button">' + esc(t("certClose")) + "</button></div></div>";
      $("#certX").onclick = close; $("#certEd").onclick = ask;
      $("#certPr").onclick = function () { var w = window.open("", "_blank"); if (!w) return; w.document.write('<img src="' + url + '" style="width:100%" onload="print()">'); w.document.close(); };
    });
  }
  if (!passed(cid)) { location.hash = "#exam/" + cid; return; }
  if (saved) view(saved); else ask();
}
function videosHtml(cid) {
  var v = (window.CSM_VIDEOS && window.CSM_VIDEOS[cid]) || [];
  if (!v.length) return "";
  return '<section class="csm-card" id="videos"><h2>&#9654; ' + esc(t("vidTitle")) + "</h2><p>" + esc(t("vidDesc")) + '</p><div class="csm-list">' + v.map(function (x) {
    return '<a class="csm-item" href="' + esc(x.url) + '" target="_blank" rel="noopener noreferrer"><span class="n">&#9654;</span><span class="t">' + esc(tx(x.title)) + (x.channel ? '<div style="font-size:12px;opacity:.7">' + esc(x.channel) + "</div>" : "") + '</span><span class="d">' + esc(t("vidWatch")) + "</span></a>";
  }).join("") + "</div></section>";
}

/* ---------- interactive exercises ---------- */
var WEB_RUN = { html: 1, css: 1, javascript: 1 };
var FILL_TOKENS = {
  python: ["print", "def", "return", "for", "while", "if", "else", "import", "class", "len", "range", "with", "lambda", "try", "except", "input", "open", "append", "in"],
  java: ["public", "static", "void", "class", "new", "return", "int", "String", "System.out.println", "import", "for", "while", "if", "else", "boolean", "double"],
  csharp: ["using", "public", "static", "void", "class", "Console.WriteLine", "int", "string", "return", "new", "if", "else", "for", "foreach", "while", "var"],
  php: ["echo", "function", "if", "else", "foreach", "while", "for", "return", "class", "require", "include", "new", "public", "as"],
  cpp: ["cout", "cin", "int", "return", "for", "while", "if", "else", "include", "class", "void", "string", "vector", "double", "bool", "struct", "public", "template"],
  typescript: ["let", "const", "function", "interface", "type", "class", "return", "string", "number", "boolean", "extends", "implements", "readonly", "enum", "export", "public", "private", "async"],
  flutter: ["void", "final", "var", "class", "return", "if", "else", "for", "while", "extends", "import", "String", "int", "double", "bool", "List", "Widget", "async", "await"],
  sql: ["SELECT", "FROM", "WHERE", "INSERT", "UPDATE", "DELETE", "JOIN", "GROUP BY", "ORDER BY", "VALUES", "INTO", "CREATE", "TABLE", "AND", "OR", "NOT", "AS", "COUNT"]
};
function pickFill(cid, i, code) {
  var toks = FILL_TOKENS[cid]; if (!toks) return null;
  var seed = i * 7 + 3;
  for (var k = 0; k < toks.length; k++) {
    var tk = toks[(k + seed) % toks.length];
    var re = new RegExp("(^|[^\\w$.])" + tk.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "(?![\\w$])");
    var m = re.exec(code);
    if (m) return { token: tk, idx: m.index + m[1].length };
  }
  return null;
}
function interactiveHtml(cid, i, l) {
  if (!l.code) return "";
  if (WEB_RUN[cid]) {
    return '<section class="csm-card csm-play"><h2>&#9654; ' + esc(t("playTitle")) + "</h2>" +
      '<textarea id="playCode" dir="ltr" spellcheck="false">' + esc(l.code) + "</textarea>" +
      '<div class="csm-actions"><button class="csm-btn pri" type="button" id="playRun">&#9654; ' + esc(t("playRun")) + '</button><button class="csm-btn" type="button" id="playReset">' + esc(t("playReset")) + "</button></div>" +
      '<h2 style="margin-top:12px">' + esc(t("playOut")) + '</h2><iframe id="playFrame" class="csm-play-frame" sandbox="allow-scripts" title="playground"></iframe></section>';
  }
  var f = pickFill(cid, i, l.code);
  if (!f) return "";
  return '<section class="csm-card csm-play"><h2>&#9998; ' + esc(t("fillTitle")) + "</h2>" +
    '<pre class="csm-code csm-fill" dir="ltr">' + esc(l.code.slice(0, f.idx)) + '<input id="fillIn" class="csm-fill-in" size="' + Math.max(4, f.token.length + 1) + '" autocomplete="off" autocapitalize="off" spellcheck="false">' + esc(l.code.slice(f.idx + f.token.length)) + "</pre>" +
    '<div class="csm-msg" id="fillMsg"></div>' +
    '<div class="csm-actions"><button class="csm-btn pri" type="button" id="fillGo">' + esc(t("fillCheck")) + '</button><button class="csm-btn" type="button" id="fillHint">' + esc(t("fillHint")) + "</button></div></section>";
}
function runPlayground(cid, ta, fr) {
  var code = ta.value;
  if (cid === "html") { fr.srcdoc = code; return; }
  if (cid === "css") {
    fr.srcdoc = '<!DOCTYPE html><html dir="rtl"><head><meta charset="utf-8"><style>' + code + "</style></head><body>" +
      "<h1>عنوان رئيسي</h1><h2>عنوان فرعي</h2><p>فقرة نصية فيها <a href=\"#\">رابط</a> لتجربة التنسيق عليه.</p>" +
      '<div class="hero card box"><strong>صندوق تجريبي</strong><p>محتوى داخل الصندوق.</p></div>' +
      "<button>زر</button> <input placeholder=\"حقل إدخال\">" +
      "<ul><li>عنصر أول</li><li>عنصر ثاني</li></ul>" +
      '<table border="1"><tr><th>اسم</th><th>قيمة</th></tr><tr><td>أ</td><td>1</td></tr></table>' +
      "</body></html>";
    return;
  }
  var safe = code.replace(/<\/script/gi, "<\\/script");
  fr.srcdoc = '<!DOCTYPE html><meta charset="utf-8"><pre id="o" style="font:13px/1.7 monospace;margin:8px;white-space:pre-wrap;direction:ltr;text-align:left"></pre><scr' + 'ipt>' +
    'var o=document.getElementById("o");function s(x){if(typeof x==="string")return x;if(x===undefined)return "undefined";try{return JSON.stringify(x)}catch(e){return String(x)}}' +
    'function p(){o.textContent+=[].slice.call(arguments).map(s).join(" ")+"\\n"}' +
    'console.log=p;console.error=p;console.warn=p;window.onerror=function(m){o.textContent+="Error: "+m+"\\n"};' +
    "try{\n" + safe + "\n}catch(e){o.textContent+=\"Error: \"+e.message+\"\\n\"}" +
    "</scr" + "ipt>";
}

function bindInteractive(cid, i, l) {
  if (!l.code) return;
  if (WEB_RUN[cid]) {
    var ta = $("#playCode"), fr = $("#playFrame"); if (!ta || !fr) return;
    $("#playRun").onclick = function () { runPlayground(cid, ta, fr); };
    $("#playReset").onclick = function () { ta.value = l.code; runPlayground(cid, ta, fr); };
    runPlayground(cid, ta, fr);
    return;
  }
  var fi = $("#fillIn"); if (!fi) return;
  var f = pickFill(cid, i, l.code); if (!f) return;
  var ci = cid === "sql";
  $("#fillGo").onclick = function () {
    var v = fi.value.trim(), ok = ci ? v.toUpperCase() === f.token.toUpperCase() : v === f.token;
    var msg = $("#fillMsg");
    if (!v) { msg.textContent = t("fillBad"); msg.className = "csm-msg err"; return; }
    msg.textContent = ok ? t("fillOk") : t("fillBad");
    msg.className = "csm-msg " + (ok ? "ok" : "err");
    fi.classList.toggle("good", ok);
    if (ok) fi.disabled = true;
  };
  fi.addEventListener("keydown", function (e) { if (e.key === "Enter") $("#fillGo").click(); });
  $("#fillHint").onclick = function () {
    var msg = $("#fillMsg");
    msg.textContent = t("fillHintPre") + " \"" + f.token[0] + "\" (" + f.token.length + ")";
    msg.className = "csm-msg";
    fi.focus();
  };
}

/* ---------- visit + signup counters ---------- */
function countVisit() {
  if (!cfgOk()) return;
  try { if (sessionStorage.getItem("csmate_counted")) return; sessionStorage.setItem("csmate_counted", "1"); } catch (e) {}
  getFb().then(function (f) {
    var day = localDate();
    return Promise.all([
      f.F.setDoc(f.F.doc(f.db, "metrics", "visitors"), { total: f.F.increment(1) }, { merge: true }),
      f.F.setDoc(f.F.doc(f.db, "metrics", "day-" + day), { visits: f.F.increment(1), date: day }, { merge: true })
    ]);
  }).catch(function () {});
}
function countSignup(f, isNew) {
  if (!isNew) return;
  f.F.setDoc(f.F.doc(f.db, "metrics", "users"), { total: f.F.increment(1) }, { merge: true }).catch(function () {});
}
function viewStats() {
  show("app"); window.scrollTo(0, 0);
  $("#appView").innerHTML = '<div class="csm-wrap"><div class="csm-head"><h1>' + esc(t("statsTitle")) + '</h1></div>' +
    '<section class="csm-card"><div class="csm-stats" id="statsBox" style="display:flex;gap:24px;flex-wrap:wrap"><p>' + esc(t("stWait")) + "</p></div></section></div>";
  getFb().then(function (f) {
    var d = function (n) { return (f.F.getDocFromServer || f.F.getDoc)(f.F.doc(f.db, "metrics", n)).then(function (s) { return s.exists() ? s.data() : {}; }); };
    return Promise.all([d("visitors"), d("day-" + localDate()), d("users")]);
  }).then(function (r) {
    var box = $("#statsBox"); if (!box) return;
    function stat(n, label) { return '<div class="csm-stat"><b>' + (n || 0) + "</b><span>" + esc(label) + "</span></div>"; }
    box.innerHTML = stat(r[0].total, t("stVisitors")) + stat(r[1].visits, t("stToday")) + stat(r[2].total, t("stUsers"));
  }).catch(function () { var box = $("#statsBox"); if (box) box.innerHTML = "<p>" + esc(t("err_gen")) + "</p>"; });
}

/* ---------- routing ---------- */
function route() {
  var h = (location.hash || "#home").replace(/^#/, ""), p = h.split("/");
  $("#mainNav").classList.remove("is-open"); $("#menuToggle").setAttribute("aria-expanded", "false");
  if (p[0] === "course") return viewCourse(p[1]);
  if (p[0] === "lesson") return viewLesson(p[1], Number(p[2]) || 0);
  if (p[0] === "exam") return viewExam(p[1]);
  if (p[0] === "account") return viewAccount();
  if (p[0] === "stats") return viewStats();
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
  renderAccountBtn(); renderStats(); renderCertPreview();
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
countVisit();
})();
