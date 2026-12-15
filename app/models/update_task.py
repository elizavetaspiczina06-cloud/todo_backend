from pydantic import BaseModel


class TaskUpdate(BaseModel):

    completed: bool
