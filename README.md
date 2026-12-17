\# Task 01 - Define Interfaces - Sensor Monitor



\## What I did

Defined the virtual sensor interface and units for a simulated sensor monitor.

No real hardware used. All inputs are fictional practice data.



\## Inputs

\- task-brief.pdf - Task instruction

\- practice-data.csv - 24 rows, 6 columns: sample\_id, timestamp, sensor, value, threshold, status

\- data-dictionary.csv - Meaning of each column

\- validation-template.csv - Blank template for validation



\## Assumptions

\- temperature unit = °C, voltage = V, current = A

\- value and threshold must be in SAME unit

\- status (open/pending/closed) is record status, not sensor health

\- Original CSV has 0 missing values, so T02 uses 1 clearly labelled synthetic row



\## How to reproduce

1\. Open practice-data.csv

2\. Check each row against Interface\_Spec.md

3\. Check validation.csv - T01, T02, T03 should all be PASS

4\. Example: SAMPLE-0001 voltage 42 V < 60 V = OK, SAMPLE-0003 temp 71 °C > 56 °C = OVER\_THRESHOLD



\## Limitations

\- No real sensors, no ADC, no I2C/SPI driver - interface definition only

\- No calibration or noise handling - for next task

\- Synthetic row used only for missing-value test



\## Outputs

\- Interface\_Spec.md - Rule book

\- validation.csv - Filled validation with evidence

\- README.md - This file

