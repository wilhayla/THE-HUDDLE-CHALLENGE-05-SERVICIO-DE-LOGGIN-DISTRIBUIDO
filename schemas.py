from pydantic import BaseModel, Field   # biblioteca para validacion de datos
from typing import Optional
from datetime import datetime

'''este código crea una estructura autodescriptiva para manejar entradas de registro, 
asegurando que los datos que se reciben o envían cumplan con los tipos, formatos y reglas definidos'''



# para validar los datos en mis endpoint(POST) /logs

class LogEntrySchema(BaseModel):
    id: Optional[int] = Field(default=None, description="Identificador unico para la entrada de log")
    timestamp: datetime = Field(default_factory=datetime.now, description="Fecha para la entrada de log")
    level: str = Field(..., max_length=50, description="Nivel de log (ej., INFO, ERROR, DEBUG, ETC)")
    message: str = Field(..., max_length=255, description="Descripcion del log")
    service_name: Optional[str] = Field(default=None, max_length=100, description="Nombre del servicio que genera la entrada de log")



'''Cuando creas un objeto a partir de una clase que hereda de BaseModel, 
Pydantic revisa automáticamente si los datos que le pasas cumplen con el 
tipo de dato y las reglas que definiste. Si un campo espera un número 
entero y le das un texto, BaseModel lanzará un error'''    