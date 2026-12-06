# Weekly Study Time Tracker

A menu-driven Python capstone application to log weekly study sessions, analyze study time with NumPy and Pandas, visualize results with Matplotlib, and handle invalid inputs or missing files gracefully.

## 1. Program Plan
- *Record Fields:* day (1–7, where 1 = Monday), subject (string), and minutes (positive integer).
- *Console Menu:* Loop-driven CLI supporting adding a session, viewing saved sessions, viewing the NumPy/Pandas summary, generating charts, and exiting.
- *Storage & OOP:* StudySession class validates and encapsulates session records persisted in study_log.csv.
- *Analysis & Charts:* Uses NumPy for total, average, and longest session metrics; Pandas groupby for subject and day totals; and Matplotlib for chart_by_subject.png (bar chart) and chart_by_day.png (line chart ordered by day 1–7)[cite: 7, 8].
- *Error Handling:* Uses try/except to catch invalid inputs and missing CSV files with clear messages.

## 2. Setup and How to Run
```bash
pip install -r requirements.txt
python tracker.py
