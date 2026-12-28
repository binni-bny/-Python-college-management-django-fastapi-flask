# College Management System

Student records and performance dashboard using a synthetic Kaggle dataset (6,607 students).

![Dashboard](dashboard.png)

## What each framework does
- **Django:** database, login and admin panel
- **FastAPI:** student and at-risk APIs
- **Flask:** dashboard with charts

A student is marked "at risk" if attendance is below 75% or exam score is below 60.

## Run it
1. `pip install -r requirements.txt`
2. Download [Student Performance Factors](https://www.kaggle.com/datasets/lainguyn123/student-performance-factors) into `data/`
3. `python manage.py migrate`
4. `python manage.py import_students`
5. `python manage.py createsuperuser`
6. `python -m uvicorn main:app --reload`
7. Log in at `/admin/`, then open `/flask/`

![Dashboard](dashboard.png)

![Attendance chart](dashboard2.png)