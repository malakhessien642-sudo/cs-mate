# -*- coding: utf-8 -*-
import json, re, os
LRM = "\u200e"
# Latin token with optional () or [] suffixes, or an operator run like == or >=
TOKEN = re.compile(r'[A-Za-z_][A-Za-z0-9_.\-/]*(?:\([^()\n]*\)|\[[^\[\]\n]*\])*|[=!<>+\-*/%]{2,}')

def fix(s):
    if not isinstance(s, str) or not s:
        return s
    if LRM in s:
        return s
    # only touch strings that contain Arabic
    if not re.search(r'[\u0600-\u06FF]', s):
        return s
    return TOKEN.sub(lambda m: LRM + m.group(0) + LRM, s)

def fix_obj(o):
    changed = 0
    if isinstance(o, dict):
        for k, v in o.items():
            nv, c = fix_obj(v)
            if c: o[k] = nv; changed += c
    elif isinstance(o, list):
        for i, v in enumerate(o):
            nv, c = fix_obj(v)
            if c: o[i] = nv; changed += c
    elif isinstance(o, str):
        nv = fix(o)
        if nv != o: return nv, 1
    return o, 0

lines = open("data.js", encoding="utf-8").read().splitlines()
courses = json.loads(lines[0][len("window.CSM_COURSES="):].rstrip(";"))
lessons = json.loads(lines[1][len("window.CSM_LESSONS="):].rstrip(";"))

total = 0
# course-level Arabic strings (name/description/level) but NOT lesson code fields
for c in courses:
    for f in ("name", "description", "level"):
        nv, c2 = fix_obj(c[f])
        if c2: c[f] = nv; total += c2
for track, ls in lessons.items():
    for l in ls:
        for f in ("title", "explanation", "codeExplanation", "commonMistakes", "exercise", "summary"):
            if f in l:
                nv, c2 = fix_obj(l[f])
                if c2: l[f] = nv; total += c2

with open("data.js", "w", encoding="utf-8") as f:
    f.write("window.CSM_COURSES=" + json.dumps(courses, ensure_ascii=False) + ";\n")
    f.write("window.CSM_LESSONS=" + json.dumps(lessons, ensure_ascii=False) + ";\n")
print("strings fixed:", total, "size:", os.path.getsize("data.js"))
