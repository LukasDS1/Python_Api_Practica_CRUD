from fastapi import APIRouter,HTTPException,status
from app.schemas import TaskResponse,Taskcreate
from app.services import task_service

router =APIRouter(prefix="/tasks",tags=["tasks"])

@router.post("/create",response_model= TaskResponse,status_code= status.HTTP_201_CREATED)
def createTask(user_input:Taskcreate):
    taskcreado = task_service.crear_tarea(user_input)

    if not taskcreado:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Error")
    return  taskcreado


@router.get("/get",response_model= list,status_code=status.HTTP_200_OK)
def getAllTask():
    tareas = task_service.obtener_tareas()

    if not tareas:
        raise HTTPException(status_code= status.HTTP_204_NO_CONTENT,detail="No tareas")
    return  tareas


@router.get("/get/{id}",response_model= TaskResponse,status_code=status.HTTP_200_OK)
def getAllTask(id:int):
    tareas = task_service.obtener_una_tarea(id)

    if not tareas:
        raise HTTPException(status_code= status.HTTP_204_NO_CONTENT,detail="No tareas")
    return  tareas

@router.patch("/patch/{id}",response_model=TaskResponse,status_code=status.HTTP_200_OK)
def patchtareas(id:int):
    patch = task_service.completar_un_item(id)

    if not patch:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="no")
    return patch