from pydantic import BaseModel
from datetime import datetime

class Task(BaseModel):
    title: str
    user_id: int

class TaskResponse(Task):
    id: int
    created_at: datetime
    updated_at: datetime

class UpdateTaskTitle(BaseModel):
    title: str
