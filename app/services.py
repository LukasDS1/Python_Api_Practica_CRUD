#import
from app.schemas import Taskcreate,TaskResponse

#clase
class TaskService:

    def __init__(self):
        self._db = {}
        self._counter = 1


##funciones
    def crear_tarea(self, task_data:Taskcreate) -> TaskResponse:

        tarea_nueva = TaskResponse(
            id=self._counter,
            titulo= task_data.titulo,
            description=task_data.description,
            completada = False
        )

        self._db[tarea_nueva.id] ={
            "id":tarea_nueva.id,
            "titulo":tarea_nueva.titulo,
            "description":tarea_nueva.description,
            "completada":tarea_nueva.completada
        }
        self._counter += 1

        return  tarea_nueva

    def obtener_tareas(self):
       return list(self._db.values())

    def obtener_una_tarea(self,iditem:int):
        item = self._db.get(iditem)
        return item

    def completar_un_item(self,iditem:int):
        item = self._db.get(iditem)

        if item is None:
            return  None

        item["completada"] = True

        return  item






















task_service = TaskService()








