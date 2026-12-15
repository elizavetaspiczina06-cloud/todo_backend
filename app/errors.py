from re import M

from fastapi import HTTPException, status


class BaseCustomError(HTTPException):

    status_code: int
    message: str

    def __init__(
        self,
        headers: dict | None = None,
    ) -> None:
        super().__init__(
            status_code=self.status_code,
            detail=self.message,
            headers=headers,
        )


class TaskNotFoundError(BaseCustomError):

    status_code = status.HTTP_404_NOT_FOUND
    message = "Task not found error"


class TooMuchTasksError(BaseCustomError):

    status_code = status.HTTP_400_BAD_REQUEST
    message = "Tasks count more than 100. Delete some before creating."