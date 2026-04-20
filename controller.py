from crud import (
crear_usuario ,
obtener_usuarios ,
buscar_usuario_por_nombre ,
actualizar_usuario ,
eliminar_usuario
)
from view import (
mostrar_menu ,
pedir_datos_usuario ,
pedir_nombre_busqueda ,
pedir_id_usuario ,
pedir_datos_actualizacion ,
mostrar_mensaje ,
mostrar_usuario ,
mostrar_lista_usuarios
)
def ejecutar_sistema():
 """
 Ejecuta el ciclo principal del sistema y coordina las acciones
 entre la vista y las operaciones CRUD.
 """
while True:
 mostrar_menu()
 opcion = input("Seleccione una opción: ")
 if opcion == "1":
     nombre , correo = pedir_datos_usuario()
     crear_usuario(nombre , correo)
     mostrar_mensaje("Usuario creado correctamente.")
 elif opcion == "2":
     usuarios = obtener_usuarios()
     mostrar_lista_usuarios(usuarios)
 elif opcion == "3":
     nombre = pedir_nombre_busqueda()
     usuario = buscar_usuario_por_nombre(nombre)
     if usuario:
         mostrar_usuario(usuario)
     else:
         mostrar_mensaje("No se encontró un usuario con ese nombre.")
 elif opcion == "4":
     id_usuario = pedir_id_usuario()
     nuevo_nombre , nuevo_correo = pedir_datos_actualizacion()
     actualizado = actualizar_usuario(
     id_usuario ,
     nuevo_nombre ,
     nuevo_correo
     )
     if actualizado:
         mostrar_mensaje("Usuario actualizado correctamente.")
     else:
         mostrar_mensaje("No se encontró el usuario a actualizar.")
 elif opcion == "5":
     id_usuario = pedir_id_usuario()
     eliminado = eliminar_usuario(id_usuario)
     if eliminado:
         mostrar_mensaje("Usuario eliminado correctamente.")
     else:
         mostrar_mensaje("No se encontró el usuario a eliminar.")
 elif opcion == "6":
     mostrar_mensaje("Saliendo del sistema.")
     break
 else:
     mostrar_mensaje("Opción no válida. Intente nuevamente.")

