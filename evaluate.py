import csv
from core import ask

rows = list(csv.DictReader(open("data/eval.csv", encoding="utf-8")))
results = []
for row in rows:
    out = {"question": row["question"]}
    for name, grounded in (("model_only", False), ("with_search", True)):
        answer = ask(row["question"], grounded)
        out[name] = answer
        out[name + "_pass"] = any(k.lower() in answer.lower()
                                  for k in row["must_include"].split("|"))
    results.append(out)

with open("data/results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

for name in ("model_only", "with_search"):
    print(name, sum(r[name + "_pass"] for r in results), "/", len(results))
