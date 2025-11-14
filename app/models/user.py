from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class User(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(User):
    id: int
    created_at: datetime
    updated_at: datetime

class UpdateUser(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None    