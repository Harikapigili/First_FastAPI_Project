from sqlalchemy import Column, Integer, String, Boolean, DateTime 
from sqlalchemy.sql import func
from app.database import Base
class User(Base):
    #SQLAlchemy the users table in database and this defines the actual database schema 
    #Each attribute becomes a column in the database
    __tablename__="users"
    id=Column(Integer, primary_key=True, index=True) #primary key should be unique and not null
    email=Column(String(255), unique=True, index=True, nullable=False) #email should be unique and indexed for fast lookups
    username=Column(String(50), unique=True, index=True, nullable=False)
    hashed_password=Column(String(255), nullable=False) #Should use hashed password never store plain text
    is_active=Column(Boolean, default=True) #User status
    #TimeStamps automatically managed
    created_at=Column(DateTime(timezone=True), server_default=func.now())
    updated_at=Column(DateTime(timezone=True), onupdate=func.now())
    
    