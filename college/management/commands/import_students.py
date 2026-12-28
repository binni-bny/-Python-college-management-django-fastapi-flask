import pandas as pd
from django.core.management.base import BaseCommand
from college.models import Student

class Command(BaseCommand):
    def handle(self, *args, **options):
        df = pd.read_csv("data/StudentPerformanceFactors.csv")
        students = [
            Student(
                roll_no=f"STU{i:05d}",
                gender=row.Gender,
                school_type=row.School_Type,
                hours_studied=row.Hours_Studied,
                attendance=row.Attendance,
                previous_score=row.Previous_Scores,
                exam_score=row.Exam_Score,
            )
            for i, row in enumerate(df.itertuples(), start=1)
        ]
        Student.objects.bulk_create(students, ignore_conflicts=True)
        self.stdout.write(f"Students in database: {Student.objects.count()}")