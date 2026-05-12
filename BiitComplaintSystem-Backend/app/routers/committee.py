from fastapi import APIRouter
router = APIRouter(prefix='/committee', tags=['committee'])

@router.get('/health')
def health():
    return {'module': 'committee', 'status': 'ok'}
