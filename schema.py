from pydantic import BaseModel,EmailStr # type: ignore
from typing import Optional


class UserCreate(BaseModel):
    name:str
    email:str
    password:str
    
    

class UserOut(BaseModel):
    id:int
    name:str
    email:EmailStr
    

    class config:
        orm_mode=True

class UserUpdate(BaseModel):
    name:Optional[str] = None
    email:Optional[EmailStr] = None
 