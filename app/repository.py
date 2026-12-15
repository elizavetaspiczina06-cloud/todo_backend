from uuid import UUID, uuid4

from errors import TaskNotFoundError, TooMuchTasksError
from models.creation_task import TaskCreation
from models.task import Task
from models.tasks_response import TasksResponse
from models.update_task import TaskUpdate


tasks: dict[UUID, Task] = {}


def read_all_tasks() -> TasksResponse:
    return TasksResponse(data=list(tasks.values()))


def read_task_by_id(id: UUID) -> Task:
    task = tasks.get(id)
    if task is None:
        raise TaskNotFoundError
    
    return task


def create_task(cmd: TaskCreation) -> Task:
    if len(tasks) > 100:
        raise TooMuchTasksError
    id = uuid4()
    task = Task(
        id=id,
        title=cmd.title,
        description=cmd.description,
        completed=False,
    )
    tasks[id] = task
    return task


def update_task(id: UUID, cmd: TaskUpdate) -> Task:
    task = read_task_by_id(id)
    task.completed = cmd.completed
    tasks[id] = task
    return task


def delete_task(id: UUID) -> Task:
    return tasks.pop(id)