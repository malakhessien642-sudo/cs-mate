# -*- coding: utf-8 -*-
import json, sys
sys.path.insert(0, ".")
from expand_py_part1 import UPDATES as U1
from expand_py_part2 import UPDATES as U2
from expand_py_part3 import UPDATES as U3

lines = open("data.js", encoding="utf-8").read().splitlines()
assert lines[0].startswith("window.CSM_COURSES="), "bad line1"
assert lines[1].startswith("window.CSM_LESSONS="), "bad line2"
courses = json.loads(lines[0][len("window.CSM_COURSES="):].rstrip(";"))
lessons = json.loads(lines[1][len("window.CSM_LESSONS="):].rstrip(";"))

updates = {}
for u in (U1, U2, U3):
    updates.update(u)

py = lessons["python"]
by_id = {l["id"]: l for l in py}
missing = [k for k in updates if k not in by_id]
assert not missing, missing
assert len(updates) == len(py) == 20, (len(updates), len(py))

for lid, fields in updates.items():
    by_id[lid].update(fields)

with open("data.js", "w", encoding="utf-8") as f:
    f.write("window.CSM_COURSES=" + json.dumps(courses, ensure_ascii=False) + ";\n")
    f.write("window.CSM_LESSONS=" + json.dumps(lessons, ensure_ascii=False) + ";\n")
print("merged ok; data.js size:", __import__("os").path.getsize("data.js"))
