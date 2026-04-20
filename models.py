from sqlalchemy import Column, Integer, String 
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Usuario(Base):
     """
     Modelo que representa la tabla usuarios dentro de la base de datos.
     Attributes:
     id (int): identificador único del usuario.
     nombre (str): nombre del usuario.
     correo (str): correo electrónico del usuario.
     """
     __tablename__ = "usuarios"

     id = Column(Integer, primary_key=True)
     nombre = Column(String)
     correo = Column(String)
     