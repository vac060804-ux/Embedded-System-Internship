# Interface Spec - Task 01 - Sensor Monitor

## 1. Sensors and Units

| sensor in CSV | Interface Name | Unit | Meaning |
| temperature | TEMP_01 | °C | Temperature in Celsius |
| voltage | VOLT_01 | V | Voltage in Volts |
| current | CURR_01 | A | Current in Amps |

Rule: value and threshold must ALWAYS be in SAME unit. Never mix °C with °F, V with mV.

## 2. One Reading Format

| Field | Type | Rule |
| sample_id | Text | Must start with SAMPLE-, keep as text, never do maths on it |
| timestamp | ISO Date/Time | Format: 2026-01-01T08:00:00Z, must be valid date |
| sensor | Text | Only allowed: temperature, voltage, current |
| value | Number | Must be a number, not empty, in unit from Section 1 |
| threshold | Number | Must be a number, in SAME unit as value |
| status | Text | Only allowed: open, pending, closed - this is record status, NOT sensor health |

## 3. Validation Rules

- If value is empty / missing = SENSOR_FAULT - reject row
- If sensor is not one of the 3 allowed = SENSOR_FAULT - reject row
- If value > threshold = OVER_THRESHOLD - flag, but keep row
- If value <= threshold = OK - accept, no alert

## 4. Examples from practice-data.csv

- SAMPLE-0001: voltage 42 V, threshold 60 V -> 42 <= 60 = OK
- SAMPLE-0003: temperature 71 °C, threshold 56 °C -> 71 > 56 = OVER_THRESHOLD