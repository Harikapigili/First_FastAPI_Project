from fastapi import FastAPI
from app.routers import user_routes as users
from app.database import engine,Base
from app.config import get_settings
settings=get_settings()
#create FastAPI application instance
app=FastAPI(
    title="My FastaPI Project", description="A complete FastAPI application with sqlalchemy and alembic", version="1.0.0",debug=settings.DEBUG)
#create all database tables
#in production use alembic migrations 
Base.metadata.create_all(bind=engine)
#include routers
app.include_router(users.router)
@app.get("/")
def root():
    return{"message":"welcome to FASTAPI", "status":"running"}
@app.get("/health")
def health_check():
    return {"status":"healthy"}