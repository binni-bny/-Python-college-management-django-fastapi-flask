from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ["roll_no", "gender", "attendance", "exam_score", "at_risk"]
    search_fields = ["roll_no"]
    list_filter = ["gender", "school_type"]