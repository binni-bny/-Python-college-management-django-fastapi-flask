from types import SimpleNamespace
from django.conf import settings
from django.contrib.auth import get_user
from django.contrib.sessions.backends.db import SessionStore
from django.db.models import Avg, Q
from flask import Flask, request, render_template_string
from college.models import Student

flask_app = Flask(__name__)

PAGE = """
<!doctype html>
<title>College Dashboard</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.js"></script>
<body style="font-family:sans-serif; max-width:700px; margin:auto">
<h1>College Dashboard</h1>
<p>Total students: {{ total }} | At risk: {{ risk }}</p>
<div style="max-width:350px"><canvas id="pie"></canvas></div>
<canvas id="bar"></canvas>
<script>
new Chart(document.getElementById("pie"), {type: "pie", data: {
  labels: ["At risk", "Not at risk"],
  datasets: [{data: [{{ risk }}, {{ total - risk }}]}]}});
new Chart(document.getElementById("bar"), {type: "bar", data: {
  labels: {{ labels|tojson }},
  datasets: [{label: "Average exam score by attendance %", data: {{ scores|tojson }}}]}});
</script>
"""

@flask_app.route("/")
def dashboard():
    session = SessionStore(request.cookies.get(settings.SESSION_COOKIE_NAME))
    if not get_user(SimpleNamespace(session=session)).is_staff:
        return "Log in at /admin/ first", 401

    bands = [(60, 69), (70, 79), (80, 89), (90, 100)]
    scores = [
        round(Student.objects.filter(attendance__range=b)
              .aggregate(a=Avg("exam_score"))["a"] or 0, 1)
        for b in bands
    ]
    return render_template_string(
        PAGE,
        total=Student.objects.count(),
        risk=Student.objects.filter(Q(attendance__lt=75) | Q(exam_score__lt=60)).count(),
        labels=[f"{low}-{high}" for low, high in bands],
        scores=scores,
    )