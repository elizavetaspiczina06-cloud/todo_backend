from pydantic import BaseModel

from models.task import Task


class TasksResponse(BaseModel):
    data: list[Task]

