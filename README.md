# Weekly Study Time Tracker

A menu-driven Python capstone application to log weekly study sessions, analyze study time with NumPy and Pandas, visualize results with Matplotlib, and handle invalid inputs or missing files gracefully.

## 1. Program Plan
- *Record Fields:* day (1–7, where 1 = Monday), subject (string), and minutes (positive integer).
- *Console Menu:* Loop-driven CLI supporting adding a session, viewing saved sessions, viewing the NumPy/Pandas summary, generating charts, and exiting.
- *Storage & OOP:* StudySession class validates and encapsulates session records persisted in study_log.csv.
- *Analysis & Charts:* Uses NumPy for total, average, and longest session metrics; Pandas groupby for subject and day totals; and Matplotlib for chart_by_subject.png (bar chart) and chart_by_day.png (line chart ordered by day 1–7).
- *Error Handling:* Uses try/except to catch invalid inputs and missing CSV files with clear messages.

## 2. Setup and How to Run
```bash
pip install -r requirements.txt
python tracker.py
```

## 3. Sample CSV
study_log.csv contains 11 sample sessions across Python, Math, and AI_ML spanning days 1 through 7.

## 4. Test Results
 * Valid Entry (day=4, subject="Python", minutes=45): Passed; appended cleanly to study_log.csv.

 * Invalid Minutes Entry (minutes=-5 and minutes=0): Passed; StudySession raised ValueError with a clear message rejecting non-positive minutes.

 * Missing CSV File (does_not_exist.csv): Passed; load_sessions_df raised FileNotFoundError and displayed a clear error message.

## 5. Observations from the Charts
 1. Subject Distribution (chart_by_subject.png): Study time is distributed across Python, Math, and AI_ML, with Python logged across frequent sessions and AI_ML showing high-minute individual study blocks.

 2. Weekly Day-by-Day Trend (chart_by_day.png): Plotting total minutes in chronological day order (1–7) makes daily study peaks and lighter days easy to compare across the week.
