from fastapi import FastAPI
from app.router import router as task_router
app = FastAPI(title="Practica Api con Fast Api")

app.include_router(task_router)

@app.get("/")
def home():
    return {"mensaje":"Api funcionando"}

