from pydantic import BaseModel

from app.models.task import Task


class TasksResponse(BaseModel):
    data: list[Task]

