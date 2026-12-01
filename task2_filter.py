import json
import csv

sample_data = [
    {"name": "Shirisha", "age": 22, "city": "Kakinada", "score": 85},
    {"name": "Ravi", "age": 19, "city": "Vizag", "score": 45},
    {"name": "Priya", "age": 24, "city": "Kakinada", "score": 92},
]

with open("data.json", "w") as f:
    json.dump(sample_data, f, indent=2)

with open("data.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name","age","city","score"])
    writer.writeheader()
    writer.writerows(sample_data)

with open("data.json") as f:
    records = json.load(f)

filtered = [r for r in records if r["score"] >= 60]
for r in filtered:
    r["status"] = "Pass"
    r["city"] = r["city"].upper()

with open("summary_audit.txt", "w") as f:
    f.write(f"Total Records: {len(records)}\n")
    f.write(f"Filtered Records: {len(filtered)}\n")
    f.write(f"Filtered Data: {filtered}\n")

print("Task 2 Done!")
print(filtered)
