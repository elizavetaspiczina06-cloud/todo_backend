from uuid import UUID

from models.creation_task import TaskCreation
from models.task import Task


from fastapi import status, APIRouter

import logic
from models.tasks_response import TasksResponse
from models.update_task import TaskUpdate


tasks_router = APIRouter(
    prefix="/tasks",
    tags=["TASKS"],
)


@tasks_router.get(path="", status_code=status.HTTP_200_OK)
def get_tasks_list() -> TasksResponse:
    return logic.get_all_tasks()


@tasks_router.get(path="/{id}", status_code=status.HTTP_200_OK)
def get_task_by_id(id: UUID):
    return logic.get_task_by_id(id)


@tasks_router.post(path="", status_code=status.HTTP_201_CREATED)
def create_task(cmd: TaskCreation) -> Task:
    return logic.create_task(cmd)


@tasks_router.put("/{id}", status_code=status.HTTP_200_OK)
def finish_task(id: UUID):
    return logic.finish_task(id)


@tasks_router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(id: UUID):
    return logic.delete_task(id)
