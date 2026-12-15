import logging
from uuid import UUID

from models.creation_task import TaskCreation
from models.task import Task
from models.tasks_response import TasksResponse
from models.update_task import TaskUpdate
import repository


def get_all_tasks() -> TasksResponse:
    logging.info("Reading all tasks")
    return repository.read_all_tasks()


def get_task_by_id(id: UUID) -> Task:
    logging.info("Reading task by id %s", id)
    return repository.read_task_by_id(id=id)


def create_task(cmd: TaskCreation) -> Task:
    logging.debug("Creating task")
    task = repository.create_task(cmd)
    logging.info("Task %s created successfully", task.id)
    return task


def finish_task(id: UUID) -> Task:
    logging.debug("Finishing task")
    task = repository.update_task(
        id, 
        TaskUpdate(
            completed=True,
        ),
    )
    logging.info("Task %s finished successfully", task.id)
    return task


def delete_task(id: UUID) -> None:
    logging.debug("Deleteing task %s", id)
    task = repository.delete_task(id)
    logging.info("Task %s deleted successfully", task.id)
