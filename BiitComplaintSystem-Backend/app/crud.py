from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from . import models

def list_categories(db: Session):
    return db.scalars(select(models.Category)).all()

def list_subcategories(db: Session, category_id: int | None = None):
    stmt = select(models.Subcategory)
    if category_id:
        stmt = stmt.where(models.Subcategory.category_id == category_id)
    return db.scalars(stmt).all()

def effectiveness(description: str) -> str:
    d = description.lower()
    score = 0
    if any(k in d for k in ["urgent", "critical", "emergency", "dangerous"]): score += 3
    if any(k in d for k in ["serious", "severe", "major"]): score += 2
    if any(k in d for k in ["problem", "issue", "broken"]): score += 1
    return "high" if score >= 3 else "medium" if score >= 1 else "low"

def create_complaint(db: Session, payload, evidence_bytes=None, image_name=None):
    complaint = models.Complaint(**payload.model_dump(), effectiveness=effectiveness(payload.description), evidence_image=evidence_bytes, evidence_image_name=image_name)
    db.add(complaint)
    db.commit()
    db.refresh(complaint)
    return complaint

def duplicate_exists(db: Session, payload):
    return db.query(models.Complaint).filter_by(
        category_id=payload.category_id,
        subcategory_id=payload.subcategory_id,
        location=payload.location,
        submitted_by_id=payload.submitted_by_id
    ).order_by(models.Complaint.submitted_dt.desc()).first() is not None

def list_user_complaints(db: Session, user_id: str, q: str | None = None, status: str | None = None):
    stmt = db.query(models.Complaint).filter(models.Complaint.submitted_by_id == user_id)
    if status:
        stmt = stmt.filter(models.Complaint.status == status)
    if q:
        like = f"%{q}%"
        stmt = stmt.filter(or_(models.Complaint.description.ilike(like), models.Complaint.location.ilike(like)))
    return stmt.order_by(models.Complaint.submitted_dt.desc()).all()
