# Task 02 - Simulate Firmware | Sensor Monitor Simulator

## What this does
Simulates firmware that reads a sensor value and checks it against a threshold.
No real hardware is used. Input is synthetic practice data.

## Files
- practice-data.csv - Original input (24 records, 6 fields) - DO NOT EDIT
- simulator.py - Simulator code
- output.csv - Generated output (original columns + state + decision)
- validation.csv - 3 validation cases

## Input columns (exact, do not rename)
sample_id, timestamp, sensor, value, threshold, status

## Logic
1. If value or threshold is empty / non-numeric -> INVALID_MISSING -> HOLD
2. If value < 0 or value > 100 or threshold <= 0 -> CONSTRAINT_VIOLATION -> HOLD
3. Else if value > threshold -> ALERT
4. Else -> NORMAL

## How to run
1. Keep practice-data.csv and simulator.py in same folder
2. Run: python simulator.py
3. Check output.csv is created

## Assumptions
- Values are synthetic, range 0-100 is assumed valid.
- Original status field (open/pending/closed) is preserved, not used for logic.
- Missing values are NOT silently filled - they are flagged as INVALID_MISSING.

## Limitations
- No real sensor, no live hardware, no network.
- No calibration, no time-based filtering.

## Results on practice-data.csv
Total: 24 | NORMAL: 11 | ALERT: 13 | INVALID_MISSING: 0 | CONSTRAINT_VIOLATION: 0