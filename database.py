from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import get_settings
settings=get_settings()
#create database engine
#echo=True logs all SQL statements
engine=create_engine(settings.DATABASE_URL,
                     echo=settings.DEBUG)
#sessionlocal factory for creating database sessios and each request will get its own session
SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
#Base class for all SQLAlchemy models
Base=declarative_base()
#parent class 
def get_db():
    #dependency function that provides database session.
    #yields a database session and ensures its closed after use and FastAPI's dependency will call this for each request
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()