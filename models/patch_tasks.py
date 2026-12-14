from pydantic import BaseModel, Field, field_validator


class PatchTask(BaseModel):
    title: str|None = None
    description: str|None = None
    completed: bool|None = None
