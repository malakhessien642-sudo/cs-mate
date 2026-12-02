import json, re
ROOT = "/tmp/cs-mate/"
def build_lessons(tid, rows):
    out = []
    for n, r in enumerate(rows, 1):
        (ta, te, ea, ee, code, nA, nE, mA, mE, xa, xe, sa, se) = r
        lvl = "Beginner" if n <= 7 else ("Intermediate" if n <= 14 else "Advanced")
        out.append({"id": "%s-%02d" % (tid, n), "title": {"ar": ta, "en": te}, "duration": "15 min", "level": lvl,
                    "explanation": {"ar": ea, "en": ee}, "code": code,
                    "codeExplanation": {"ar": nA, "en": nE}, "commonMistakes": {"ar": mA, "en": mE},
                    "exercise": {"ar": xa, "en": xe}, "summary": {"ar": sa, "en": se}})
    return out
def build_exam(rows):
    return [{"q": {"ar": a, "en": e}, "o": o, "a": k} for (a, e, o, k) in rows]
def merge(tid, course, lessons, exam, video):
    assert len(lessons) == 20 and len(exam) == 20, (len(lessons), len(exam))
    for q in exam:
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4
    p = ROOT + "data.js"; d = open(p, encoding="utf-8").read()
    i = d.index("window.CSM_LESSONS=")
    cs = json.loads(d[len("window.CSM_COURSES="):i].rstrip().rstrip(";"))
    ls = json.loads(d[i + len("window.CSM_LESSONS="):].rstrip().rstrip(";"))
    cs = [c for c in cs if c["id"] != tid] + [course]
    ls[tid] = lessons
    open(p, "w", encoding="utf-8").write("window.CSM_COURSES=" + json.dumps(cs, ensure_ascii=False) + ";\nwindow.CSM_LESSONS=" + json.dumps(ls, ensure_ascii=False) + ";\n")
    p = ROOT + "exams.js"; e = open(p, encoding="utf-8").read()
    ex = json.loads(e[len("window.CSM_EXAMS="):].rstrip().rstrip(";")); ex[tid] = exam
    open(p, "w", encoding="utf-8").write("window.CSM_EXAMS=" + json.dumps(ex, ensure_ascii=False, indent=1) + ";\n")
    p = ROOT + "videos.js"; v = open(p, encoding="utf-8").read()
    v = re.sub(r"\n  %s: \[.*?\],?(?=\n)" % tid, "", v)
    line = "\n  %s: [{ title: { ar: %s, en: %s }, channel: %s, url: %s }]," % (tid, json.dumps(video["ar"], ensure_ascii=False), json.dumps(video["en"], ensure_ascii=False), json.dumps(video["channel"]), json.dumps(video["url"]))
    v = v.replace("window.CSM_VIDEOS = {", "window.CSM_VIDEOS = {" + line, 1)
    open(p, "w", encoding="utf-8").write(v)
    print("merged", tid)
