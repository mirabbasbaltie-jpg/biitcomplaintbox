from fastapi import FastAPI
from .database import Base, engine
from .routers import auth, complaints, users, committee, admin, chat

app = FastAPI(title='BiitComplaintSystem API')
Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(complaints.router)
app.include_router(users.router)
app.include_router(committee.router)
app.include_router(admin.router)
app.include_router(chat.router)

@app.get('/')
def root():
    return {'name': 'BiitComplaintSystem API', 'status': 'running'}
