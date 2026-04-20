from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

DATABASE_URL = "sqlite:///sistema.db"
engine= create_engine(DATABASE_URL)
Session= sessionmaker(bind=engine)
Base.metadata.create_all(engine)

def get_session():
     """
     Crea y retorna una nueva sesión de trabajo con la base de datos.
     Returns:
     Session: objeto de sesión asociado al motor de conexión.
     """
     return Session()
