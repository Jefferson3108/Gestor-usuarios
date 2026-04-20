def mostrar_menu():
 """
 Muestra en pantalla el menú principal del sistema.
 """
 print("\n--- Sistema de gestión de usuarios ---")
 print("1. Crear usuario")
 print("2. Listar usuarios")
 print("3. Buscar usuario por nombre")
 print("4. Actualizar usuario")
 print("5. Eliminar usuario")
 print("6. Salir")

def pedir_datos_usuario():
 """
 Solicita al usuario los datos básicos para registrar un nuevo usuario.
 Returns:
 tuple: nombre y correo ingresados.
 """
 nombre = input("Ingrese el nombre: ")
 correo = input("Ingrese el correo: ")
 return nombre , correo

def pedir_nombre_busqueda():
 """
 Solicita el nombre que se desea buscar.
 Returns:
 str: nombre ingresado por el usuario.
 """
 return input("Ingrese el nombre a buscar: ")

def pedir_id_usuario():
 """
 Solicita el identificador de un usuario.
 Returns:
 int: identificador ingresado.
 """
 return int(input("Ingrese el ID del usuario: "))

def pedir_datos_actualizacion():
 """
 Solicita los nuevos datos para actualizar un usuario.
 Returns:
 tuple: nuevo nombre y nuevo correo.
 """
 nuevo_nombre = input("Ingrese el nuevo nombre: ")
 nuevo_correo = input("Ingrese el nuevo correo: ")
 return nuevo_nombre , nuevo_correo

def mostrar_mensaje(mensaje):
 """
 Muestra un mensaje simple en pantalla.
Args:
 mensaje (str): texto que se desea mostrar.
 """
 print(mensaje)

def mostrar_usuario(usuario):
 """
 Muestra en pantalla la información de un usuario.
 Args:
 usuario (Usuario): objeto usuario a mostrar.
 """
 print(f"ID: {usuario.id} | Nombre: {usuario.nombre} | Correo: {usuario.
 correo}")

def mostrar_lista_usuarios(usuarios):
 """
 Muestra en pantalla una lista de usuarios.
 Args:
 usuarios (list): lista de objetos Usuario.
 """
 if not usuarios:
     print("No hay usuarios registrados.")
     return
 for usuario in usuarios:
     mostrar_usuario(usuario)