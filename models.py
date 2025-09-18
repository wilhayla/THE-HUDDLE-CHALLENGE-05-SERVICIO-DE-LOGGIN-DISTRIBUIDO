import sqlalchemy as sq
from sqlalchemy.orm import sessionmaker 
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from datetime import datetime

# crea una clase base para los modelos
# Esta clase base contendrá la configuración común para todos los modelos
# Forma en que sqlalchemy gestiona los modelos de cada clase
# la clase base es un catalogo maestro de las tablas de la base de datos

Base = declarative_base() # permite mapear las clases a las tablas de la base de datos
                          # y getiona y guarda todas las tabablas creadas

''' la herencia de Base es una formalidad técnica que le indica a 
SQLAlchemy cómo y dónde registrar tus modelos para que pueda gestionarlos 
de forma centralizada y crear las tablas correspondientes de manera automática y separada'''

class log_entry(Base): 
    __tablename__ = 'logs_events'

    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, default=datetime.now(), nullable=False)
    level = Column(String(50), nullable=False)
    message = Column(String(255), nullable=False)
    service_name = Column(String(100), nullable=True)
    
    
