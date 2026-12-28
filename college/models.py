from django.db import models

class Student(models.Model):
    roll_no = models.CharField(max_length=10, unique=True)
    gender = models.CharField(max_length=10)
    school_type = models.CharField(max_length=10)
    hours_studied = models.IntegerField()
    attendance = models.IntegerField()
    previous_score = models.IntegerField()
    exam_score = models.IntegerField()

    @property
    def at_risk(self):
        return self.attendance < 75 or self.exam_score < 60

    def __str__(self):
        return self.roll_no