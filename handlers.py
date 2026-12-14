from main import app, tasks
from fastapi import status, Response, HTTPException


def is_task_exists(id:int):
    if id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    print()

@app.get("/tasks")
def get_tasks_list():
    return {tasks}

@app.get("/tasks/{id}")
def get_task_by_id(id: int):

    return {tasks}

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task():
    return {tasks}


@app.put("/tasks/{id}")
def update_task(id: int):
    is_task_exists(id)
    return tasks["id"]

@app.patch("/tasks/{id}", status_code=status.HTTP_200_OK)
def patch_task(id: int):
    is_task_exists(id)
    return tasks["id"]

@app.delete("/tasks/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(id: int):
    is_task_exists(id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)



