from database import engine
from models import Base
from controller import ejecutar_sistema
def main():
 """
 Inicializa la base de datos y ejecuta el sistema principal.
 """
 Base.metadata.create_all(engine)
 ejecutar_sistema()
if __name__ == "__main__":
     main()