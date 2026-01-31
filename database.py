import sqlalchemy as sq
from sqlalchemy.orm import sessionmaker 
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv
from models import Base

load_dotenv()
# configuracion del motor de la base de datos
databease_url = (
    f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)
# crea una instancia del motor de la base de datos
engine = create_engine(databease_url)  # se comunica con la base de datos

# crea una clase de sesión para crear sesiones individuales mas tarde con las siguientes reglas
# Los cambios no se guardan automáticamente (autocommit=False)
# Los cambios se almacenan en la memoria hasta que los confirmas (autoflush=False)
# Todas las sesiones creadas con esta plantilla usarán el engine que le pasaste para hablar con la base de datos

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # crea una clase de sesión llamada SessionLocal

# Crea todas las tablas definidas en el archivo models.py
Base.metadata.create_all(bind=engine)
    
def get_db():
        """Crea una sesión de base de datos.Esta es la sesión de trabajo que usarás 
        para realizar consultas, agregar, modificar o eliminar datos."""

        db = SessionLocal() # creo una instancia de la sesión
        try:
            yield db  # yield permite que la funcion se pause y devuelva el valor que contiene, linea por linea.
                      # al ejecutarse linea por linea se libera la memoria y pasa a la siguiente y asi sucesivamente.
        finally:
                db.close()

'''la función get_db() devuelve la sesión de la base de datos (db) para que sea usada por la aplicación que la llamo (un endpoint). 
Cuando la aplicación termina de usar la sesión, el flujo de ejecución regresa a la función generadora, 
y el bloque finally se ejecuta para cerrar la sesión (db.close()), 
garantizando que la conexión se libere correctamente. Probando Github Desktop'''

