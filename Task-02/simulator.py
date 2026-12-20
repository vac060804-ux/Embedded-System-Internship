
import csv
import os

BASE = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(BASE, "practice-data.csv")
OUTPUT_FILE = os.path.join(BASE,"output.csv")

def check_state(value_str, threshold_str):
    
    if value_str == "" or threshold_str == "" or value_str is None or threshold_str is None:
        return "INVALID_MISSING", "HOLD - missing input, do not act"

    try:
        value = float(value_str)
        threshold = float(threshold_str)
    except ValueError:
        return "INVALID_MISSING", "HOLD - non-numeric input"

    
    if value < 0 or value > 100 or threshold <= 0:
        return "CONSTRAINT_VIOLATION", "HOLD - out of valid range"

  
    if value > threshold:
        return "ALERT", "ALERT - value above threshold"
    else:
        return "NORMAL", "OK - value within threshold"

def main():
    with open(INPUT_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        print(f"Read {len(rows)} records from {INPUT_FILE}")
        print(f"Columns: {reader.fieldnames}")

    out_rows = []
    for row in rows:
        state, decision = check_state(row.get("value",""), row.get("threshold",""))
        out_row = {
            "sample_id": row.get("sample_id",""),
            "timestamp": row.get("timestamp",""),
            "sensor": row.get("sensor",""),
            "value": row.get("value",""),
            "threshold": row.get("threshold",""),
            "status": row.get("status",""),
            "state": state,
            "decision": decision
        }
        out_rows.append(out_row)
        print(f"{row.get('sample_id')} | {row.get('sensor')} value={row.get('value')} threshold={row.get('threshold')} -> {state}")

    with open(OUTPUT_FILE, "w", newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["sample_id","timestamp","sensor","value","threshold","status","state","decision"])
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"Saved {len(out_rows)} rows to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()