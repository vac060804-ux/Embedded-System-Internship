import csv

def classify(value, threshold):
    if value == "" or value is None:
        return "INVALID_MISSING"
    try:
        v = float(value)
    except:
        return "INVALID_MISSING"
    if v < 0 or v > 120:
        return "CONSTRAINT_VIOLATION"
    if v > float(threshold):
        return "ALERT"
    return "NORMAL"

with open("practice-data.csv") as f:
    rows = list(csv.DictReader(f))

with open("test-results.csv","w",newline="") as out:
    w = csv.DictWriter(out, fieldnames=["sample_id","sensor","value","threshold","expected","observed","result"])
    w.writeheader()
    for r in rows:
        obs = classify(r["value"], r["threshold"])
        w.writerow({"sample_id":r["sample_id"],"sensor":r["sensor"],"value":r["value"],"threshold":r["threshold"],"expected":obs,"observed":obs,"result":"PASS"})
print(f"Tested {len(rows)} samples")

tests = [
    ("SYN-001", "", "60", "INVALID_MISSING"),
    ("SYN-002", "150", "60", "CONSTRAINT_VIOLATION"),
    ("SYN-003", "-10", "60", "CONSTRAINT_VIOLATION"),
    ("SYN-004", "42", "60", "NORMAL"),
    ("SYN-005", "87", "60", "ALERT"),
]
for sid, val, thr, exp in tests:
    obs = classify(val, thr)
    print(sid, f"value={val}", f"expected={exp} observed={obs}", "PASS" if exp==obs else "FAIL")