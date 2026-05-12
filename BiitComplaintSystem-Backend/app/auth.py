import re
from sqlalchemy.orm import Session
from . import models

def detect_role(login_id: str) -> str | None:
    if re.match(r"^\d{2}-A@\d{4}$", login_id):
        return "admin"
    if re.match(r"^\d{4}-ARID-\d{4}$", login_id):
        return "student"
    if re.match(r"^T-Biit-\d{4}$", login_id):
        return "teacher"
    if re.match(r"^\d{2}-Biit-\d{4}$", login_id):
        return "committee"
    return None

def authenticate(db: Session, login_id: str, password: str):
    role = detect_role(login_id)
    if role == "admin":
        user = db.get(models.Admin, login_id)
    elif role == "student":
        user = db.get(models.Student, login_id)
    elif role == "teacher":
        user = db.get(models.Teacher, login_id)
    elif role == "committee":
        user = db.get(models.Committee, login_id)
    else:
        return None
    if not user or user.password != password:
        return None
    return role, user
