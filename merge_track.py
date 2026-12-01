# -*- coding: utf-8 -*-
import json, sys, importlib, os

track = sys.argv[1]           # e.g. javascript
modules = sys.argv[2:]        # e.g. expand_js_part1 expand_js_part2 ...

lines = open("data.js", encoding="utf-8").read().splitlines()
courses = json.loads(lines[0][len("window.CSM_COURSES="):].rstrip(";"))
lessons = json.loads(lines[1][len("window.CSM_LESSONS="):].rstrip(";"))

updates = []
for m in modules:
    updates.extend(importlib.import_module(m).UPDATES)

ls = lessons[track]
assert len(updates) == len(ls), (len(updates), len(ls))
for lesson, fields in zip(ls, updates):
    lesson.update(fields)

with open("data.js", "w", encoding="utf-8") as f:
    f.write("window.CSM_COURSES=" + json.dumps(courses, ensure_ascii=False) + ";\n")
    f.write("window.CSM_LESSONS=" + json.dumps(lessons, ensure_ascii=False) + ";\n")
print(track, "merged:", len(updates), "lessons; size:", os.path.getsize("data.js"))
