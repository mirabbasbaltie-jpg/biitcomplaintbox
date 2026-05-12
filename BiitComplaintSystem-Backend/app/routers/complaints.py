from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas
import json

router = APIRouter(prefix="/complaints", tags=["complaints"])

@router.get('/categories', response_model=list[schemas.CategoryOut])
def categories(db: Session = Depends(get_db)):
    return crud.list_categories(db)

@router.get('/subcategories', response_model=list[schemas.SubcategoryOut])
def subcategories(category_id: int | None = None, db: Session = Depends(get_db)):
    return crud.list_subcategories(db, category_id)

@router.post('', response_model=schemas.ComplaintOut)
def add(payload: str = Form(...), evidence: UploadFile | None = File(None), db: Session = Depends(get_db)):
    data = schemas.ComplaintCreate(**json.loads(payload))
    if crud.duplicate_exists(db, data):
        raise HTTPException(409, 'already submitted. You can submit after 2 or 3 days.')
    b = evidence.file.read() if evidence else None
    return crud.create_complaint(db, data, b, evidence.filename if evidence else None)

@router.get('/user/{user_id}', response_model=list[schemas.ComplaintOut])
def user_complaints(user_id: str, q: str | None = None, status: str | None = None, db: Session = Depends(get_db)):
    return crud.list_user_complaints(db, user_id, q, status)
