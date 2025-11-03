from fastapi import FastAPI
from app.db.database import Base, engine
from app.api import users

# Create DB tables (for demo, usually done via Alembic migrations)
# Base.metadata.create_all(bind=engine)

app = FastAPI(title="User CRUD API")

app.include_router(users.router)

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI + SQLAlchemy + Pydantic!!"}

@app.get("/health")
def health():
    return {"message": "This is health route, Application is running!"}
