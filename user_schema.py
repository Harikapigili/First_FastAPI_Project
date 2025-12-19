from pydantic import BaseModel, EmailStr, Field 
from datetime import datetime
from typing import Optional
class UserBase(BaseModel):
    #Base schema with common fields Used as parent class for other schemas
    email:EmailStr #validates email format
    username:str=Field(...,min_length=3,max_length=50)
class UserCreate(UserBase):
    #schema for creating a new user used for request body validation
    password:str=Field(...,min_length=8)
class UserUpdate(BaseModel):
    #Schema for updating all fields optional user can update any field
    email:Optional[str]=Field(None,min_length=3,max_length=50)
    password:Optional[str]=Field(None,min_length=8)
    is_active:Optional[bool]=None
class UserResponse(UserBase):
    #Schema for API responses(never includes password and matches what we want to send to the client)
    id:int
    is_active:bool
    created_at:datetime
    updated_at:Optional[datetime]=None
    
    class Config:
        #allows pydantic to work with Sqlalchemy models
        from_attributes=True
    