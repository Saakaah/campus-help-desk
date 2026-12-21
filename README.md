# Campus Computer Lab Help Desk

This repository has my work for the CS 117 Open Ended Lab.

## Files in this Repo

* `index.html` and `style.css`: Simple web page for the lab help desk.
* `devices_raw.csv`: Original messy device records.
* `devices_clean.csv`: Cleaned device records.
* `devices.db`: SQLite database made from the cleaned CSV file.
* `queries.sql`: Three SQL queries for lab staff.
* `backup_estimator.py`: Python program that checks backup size, space, and time.
* `report.md`: Short report with explanations, results, and screenshots.

## How to Run

1. For the web page, run `python -m http.server 8000` in this folder and open `http://localhost:8000` in your browser.
2. For the Python program, run `python backup_estimator.py` in the terminal.
3. For the database, open `devices.db` in DB Browser for SQLite and run the queries from `queries.sql`.
