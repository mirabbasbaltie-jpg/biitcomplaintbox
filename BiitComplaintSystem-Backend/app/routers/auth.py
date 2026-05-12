from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import LoginRequest, LoginResponse
from ..auth import authenticate

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post('/login', response_model=LoginResponse)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    result = authenticate(db, req.login_id, req.password)
    if not result:
        raise HTTPException(401, 'Invalid credentials')
    role, user = result
    uid = getattr(user, 'admin_id', None) or getattr(user, 'registration_id', None) or getattr(user, 'teacher_id', None) or getattr(user, 'member_id', None)
    return LoginResponse(role=role, user_id=uid, full_name=user.full_name)
