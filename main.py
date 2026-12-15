import logging
import sys

from fastapi import FastAPI
from uvicorn import run

from app.handlers import tasks_router


def create_main_app():
    app = FastAPI()
    app.include_router(tasks_router)
    logging.basicConfig(
        level=logging.INFO,
        stream=sys.stdout,
        format="%(asctime)s [%(levelname)s] %(message)s"
    )
    return app


if __name__ == "__main__":
    run(app=create_main_app, port=5000, host="127.0.0.1")
