#Imports
from pydantic import BaseModel



#Clases
class Taskcreate(BaseModel):
    titulo : str
    description : str


class TaskResponse(BaseModel):
    id : int
    titulo : str
    description: str
    completada : bool

