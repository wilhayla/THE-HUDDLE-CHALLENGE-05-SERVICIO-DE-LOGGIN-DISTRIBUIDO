from fastapi import FastAPI, Depends, HTTPException, Header, status
from fastapi.security import OAuth2PasswordBearer  #para extraer el encabezado header(token)
import jwt
from jwt.exceptions import InvalidTokenError
from dotenv import load_dotenv
import os
from sqlalchemy.orm import Session
from database import get_db
from models import log_entry
from schemas import LogEntrySchema

load_dotenv() # carga todas las variables de entorno

SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY no está configurada en el archivo .env")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")  # se crea una instancia de OAuth2PasswordBearer

def validate_token(token: str = Depends(oauth2_scheme)): # oauth2_scheme se encarga de buscar el token de acceso
                                                         # en el encabezado de la solicitud, si encuentra se lo pasa
                                                         # como parametro a la funcion correspondiente
                                                         # si no encuentra lanza un error HTTP 401
    try:
        # Decodifica el token usando la clave secreta y el algoritmo
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"]) # payload guarda un diccionario con la informacion del token JWT

        # obtener información del payload, como el nombre del servicio
        service_name = payload.get("service_name")
        if not service_name:
            raise InvalidTokenError("No se encontró el nombre del servicio en el token")

        return service_name # Retornas el nombre del servicio validado
    
    except InvalidTokenError as err:
        # Si la decodificación falla, levanta una excepción HTTP
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de autenticación inválido",
            headers={"WWW-Authenticate": "Bearer"},
        )
       
app = FastAPI() # crea una instancia de FastAPI

@app.post("/logs")

def create_log_entry(
    log: LogEntrySchema,  #verifica que la estructura del log enviada por el cliente sea válida, si es valida, log contendra los datos de logs enviados por el cliente
    token_payload: dict = Depends(validate_token), # valida el token JWT llamando a la funcion de dependencia validate_token
    db: Session = Depends(get_db)  # abre una nueva sesión de base de datos llamando a la funcion get_db importada de database.py
):
    """Crea una entrada de log en la base de datos."""
    try:
        new_log = log_entry(
            timestamp=log.timestamp,
            level=log.level,
            message=log.message,
            service_name=log.service_name
        )

        db.add(new_log)
        db.commit()
        db.refresh(new_log)  # Refresca el objeto para obtener el ID asignado por la DB
        return {"message": "Log creado exitosamente", "log_id": new_log.id}
        
    except Exception as e:
        db.rollback()  # Deshacer cambios en caso de error
        raise HTTPException(status_code=500, detail={"Error": f"Error del servidor: {e}"})
        
@app.get("/logs")
def get_logs(db: Session = Depends(get_db), token_payload: dict = Depends(validate_token)):

    logs = db.query(log_entry).all()
    # logs = db.query(log_entry).filter(log_entry.id.in_([3,9])).all()
    # logs = db.query(log_entry).filter(log_entry.timestamp >= '2023-01-01').all()
    if not logs:
         raise HTTPException(status_code=404, detail="No se encontraron logs")   
    return logs   

    


