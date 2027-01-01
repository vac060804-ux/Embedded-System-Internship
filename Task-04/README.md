# Task-04 - Document Prototype

## 1. What is this task?
This is a simulated sensor monitor project. I documented a virtual prototype without using any physical hardware.

## 2. Input
- practice-data.csv - 24 synthetic samples
- data-dictionary.csv - explains all 6 fields: sample_id, timestamp, sensor, value, threshold, status
- All data is fictional practice data, not real client data.

## 3. Assumptions
- Temperature in °C, Voltage in V, Current in A
- Threshold is fixed for each sample
- Missing value means sensor fault, not zero
- Value must be between 0 to 120, otherwise it is constraint violation

## 4. Setup
- Local environment only, no real board
- Language: Python
- File used: test_sensor_logic.py
- No login, no credentials, no production system used

## 5. Virtual Wiring
- Temperature Sensor -> Pin A0
- Voltage Sensor -> Pin A1
- Current Sensor -> Pin A2
- This is virtual wiring only, not connected to real hardware.

## 6. Validation
- T01 Normal - PASS
- T02 Missing - PASS
- T03 Constraint Violation - PASS
- Details in validation.csv
- All expected and observed results matched.

## 7. Limitations
- No physical deployment
- No real sensor testing
- No live / real-time data
- Only synthetic data used

## 8. Workflow
practice-data.csv -> test_sensor_logic.py -> test-results.csv -> Prototype Documentation

## 9. How to Reproduce
1. Open practice-data.csv
2. Run test_sensor_logic.py
3. Check test-results.csv
4. Compare with validation.csv