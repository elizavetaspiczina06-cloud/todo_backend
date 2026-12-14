from pydantic import BaseModel, Field, field_validator


class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str
    completed: bool

    @field_validator("title")
    @classmethod
    def check_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Название задачи не может состоять только из пробелов")
        return value