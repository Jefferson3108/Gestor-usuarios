from database import get_session
from models import Usuario

def crear_usuario(nombre , correo):
     """
     Crea un nuevo usuario y lo almacena en la base de datos.
     Args:
     nombre (str): nombre del usuario.
     correo (str): correo electrónico del usuario.
     """
     session = get_session()
     usuario = Usuario(nombre=nombre , correo=correo)
     session.add(usuario)
     session.commit()
     session.close()
def obtener_usuarios():
     """
     Recupera todos los usuarios registrados en la base de datos.
     Returns:
     list: lista de objetos Usuario.
     """
     session = get_session()
     usuarios = session.query(Usuario).all()
     session.close()
     return usuarios
def buscar_usuario_por_nombre(nombre):
     """
     Busca un usuario por su nombre.
     Args:
     nombre (str): nombre a buscar.
     Returns:
     Usuario | None: objeto encontrado o None si no existe."""
     session = get_session()
     usuario = session.query(Usuario).filter(Usuario.nombre == nombre).first()
     session.close()
     return usuario

def actualizar_usuario(id_usuario , nuevo_nombre , nuevo_correo):
     """
     Actualiza el nombre y el correo de un usuario existente.
     Args:
     id_usuario (int): identificador del usuario a modificar.
     nuevo_nombre (str): nuevo nombre del usuario.
     nuevo_correo (str): nuevo correo del usuario.
     Returns:
     bool: True si el usuario fue actualizado , False en caso contrario."""
     session = get_session()
     usuario = session.query(Usuario).filter_by(id=id_usuario).first()
     if usuario:
         usuario.nombre = nuevo_nombre
         usuario.correo = nuevo_correo
         session.commit()
         session.close()
         return True
     session.close()
     return False
def eliminar_usuario(id_usuario):
     """
     Elimina un usuario de la base de datos a partir de su identificador.
     Args:
     id_usuario (int): identificador del usuario a eliminar.
     Returns:
     bool: True si el usuario fue eliminado , False en caso contrario."""
     session = get_session()
     usuario = session.query(Usuario).filter_by(id=id_usuario).first()
     if usuario:
         session.delete(usuario)
         session.commit()
         session.close()
         return True
     session.close()
     return False

