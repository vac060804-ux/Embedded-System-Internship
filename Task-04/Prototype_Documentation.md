# Task-04 - Prototype Documentation

## 1. Objective
To document a virtual sensor monitor prototype without physical deployment. This prototype shows how sensors would be connected and how sensor values are classified.

## 2. Inputs
- practice-data.csv - 24 synthetic samples
- data-dictionary.csv - meaning of all 6 fields
- All inputs are fictional practice data, not real client data.

## 3. Virtual Wiring Diagram
Sensor | Virtual Pin | Unit | Threshold Range | Connection
Temperature | A0 | °C | 40 to 60 | Temperature Sensor -> Microcontroller Pin A0
Voltage | A1 | V | 40 to 60 | Voltage Sensor -> Microcontroller Pin A1
Current | A2 | A | 40 to 60 | Current Sensor -> Microcontroller Pin A2
Power: 5V virtual supply
Ground: Common GND
Output: http://test-results.csv

_Note: This is virtual wiring only. No physical board, no real sensor connected._

## 4. Sensor Logic
Condition | Result
Value is missing / empty | INVALID_MISSING
Value < 0 or Value > 120 | CONSTRAINT_VIOLATION
Value > Threshold | ALERT
Value <= Threshold | NORMAL
Logic is implemented in test_sensor_logic.py in function classify(value, threshold)

## 5. Validation Evidence
test_id | test_case | expected | observed | pass_fail | evidence
T01 | Normal input | NORMAL | NORMAL | PASS | http://practice-data.csv SAMPLE-0001, Voltage 42 < 60
T02 | Missing input | INVALID_MISSING | INVALID_MISSING | PASS | Synthetic SYN-001, value = empty
T03 | Constraint violation | CONSTRAINT_VIOLATION | CONSTRAINT_VIOLATION | PASS | Synthetic SYN-002, value 150 > 120
All 3 tests PASS. Full results in validation.csv and test-results.csv

## 6. Assumptions
- Units are fixed: Temperature in °C, Voltage in V, Current in A
- Threshold is given in input file
- Missing value is fault, not zero

## 7. Limitations
- No physical deployment
- No real hardware testing
- No live data, only synthetic data
- No network / cloud connection
- Cannot detect real sensor damage, only data-level faults

## 8. Workflow
practice-data.csv -> test_sensor_logic.py -> test-results.csv -> Prototype Documentation

## 9. Reproducibility
1. Open practice-data.csv
2. Run test_sensor_logic.py
3. Check output in test-results.csv
4. Compare with validation.csv
