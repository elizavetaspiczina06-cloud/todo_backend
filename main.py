from fastapi import FastAPI


app = FastAPI()
tasks = dict()

@app.get("/")
def create_main_app():
    return {"message": "rooster ko-ko"}

