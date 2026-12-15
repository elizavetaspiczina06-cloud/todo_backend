from uuid import UUID

from pydantic import BaseModel

class Task(BaseModel):
    id: UUID
    title: str
    description: str
    completed: bool