from pydantic import BaseModel, EmailStr
from typing import List

class UserCreate(BaseModel):
    email:EmailStr
    password:str
    
class UserUpdate(BaseModel):
    email:EmailStr|None = None
    password:str |None = None
    is_active:bool |None = None
    is_admin:bool |None = None
     

class UserResponse(BaseModel):
    id:str
    email:EmailStr
    is_active:bool
    is_admin:bool
    
    class Config:
        from_attributes =True
        
class UserResponseEnvelope(BaseModel):
    success:bool
    message:str
    data:UserResponse        
    
class UserResponseList(BaseModel):
    success:bool
    message:str
    count:int
    data: List[UserResponse]
        
        
        
            