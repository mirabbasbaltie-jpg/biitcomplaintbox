from fastapi import APIRouter
router = APIRouter(prefix='/users', tags=['users'])

@router.get('/health')
def health():
    return {'module': 'users', 'status': 'ok'}
