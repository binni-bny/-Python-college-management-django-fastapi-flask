import os
from types import SimpleNamespace

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
from django.core.wsgi import get_wsgi_application
django_app = get_wsgi_application()

from django.conf import settings
from django.contrib.auth import get_user
from django.contrib.sessions.backends.db import SessionStore
from django.contrib.staticfiles.handlers import StaticFilesHandler
from django.db.models import Q
from fastapi import FastAPI, Request, HTTPException, Depends, Query
from a2wsgi import WSGIMiddleware
from college.models import Student
from dashboard import flask_app
app = FastAPI(title="College Management API")

FIELDS = ["roll_no", "gender", "school_type", "attendance", "exam_score"]

def staff_only(request: Request):
    session = SessionStore(request.cookies.get(settings.SESSION_COOKIE_NAME))
    user = get_user(SimpleNamespace(session=session))
    if not user.is_staff:
        raise HTTPException(401, "Log in at /admin/ first")

@app.get("/api/students", dependencies=[Depends(staff_only)])
def students(limit: int = Query(20, ge=1, le=100)):
    return list(Student.objects.order_by("roll_no").values(*FIELDS)[:limit])

@app.get("/api/at-risk", dependencies=[Depends(staff_only)])
def at_risk(limit: int = Query(20, ge=1, le=100)):
    found = Student.objects.filter(Q(attendance__lt=75) | Q(exam_score__lt=60))
    return {
        "total": found.count(),
        "students": list(found.order_by("roll_no").values(*FIELDS)[:limit]),
    }
app.mount("/flask", WSGIMiddleware(flask_app))
app.mount("/", WSGIMiddleware(StaticFilesHandler(django_app)))  # keep last