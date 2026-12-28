# Task-03 - Test Sensor Logic

## What this task does
Tests sensor values for missing, out-of-range, alert and normal cases.

## Rules
- If value is empty -> INVALID_MISSING
- If value < 0 or > 120 -> CONSTRAINT_VIOLATION
- If value > threshold -> ALERT
- Else -> NORMAL

## Files
- practice-data.csv - 24 records
- data-dictionary.csv - meaning of columns
- test_sensor_logic.py - logic code
- test-results.csv - output for 24 records
- validation.csv - 5 test cases, all PASS

## How to run
python test_sensor_logic.py

## Result
Tested 24 samples. All 5 validation tests PASS.