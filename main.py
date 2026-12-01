
from autenticacion import Autenticacion

# Punto de entrada del programa.

def mostrar_menu():
    # Muestra las opciones disponibles

    print("=============================")
    print("   SISTEMA DE AUTENTICACION ")
    print("=============================")
    print("1 - Registrar un Usuario")
    print("2 - Iniciar Sesion")
    print("3 - Mostrar Datos del Usuario")
    print("4 - Cambiar Contraseña")
    print("5 - Cerrar Sesion")
    print("6 - SALIR")


def main():
    # Se crea el objeto que administra la autenticacion
    sistema = Autenticacion()
    usuario_actual = None

    while True:
        mostrar_menu()
        opcion = input("Seleccione una Opcion: ").strip()

        if opcion == "1":
            print("\n--- REGISTRO ---")
            nombre = input("Nombre: ").strip()
            correo = input("Correo: ").strip()
            password = input("Contraseña (minimo 8 caracteres): ")

            sistema.registrar_usuario(nombre, correo, password)

        elif opcion == "2":
            if usuario_actual is not None:
                print("Ya existe una sesion activa")
                continue

            print("\n--- INICIO DE SESION ---")
            correo = input("Correo: ").strip()
            password = input("Contraseña: ")

            usuario_actual = sistema.iniciar_sesion(correo, password)

        elif opcion == "3":
            if usuario_actual is not None:
                usuario_actual.mostrar_datos()
            else:
                print("Debes iniciar sesion primero")

        elif opcion == "4":
            if usuario_actual is None:
                print("Debes iniciar sesion primero")
                continue

            print("\n--- CAMBIAR PASSWORD ---")
            actual = input("Contraseña actual: ")
            nueva = input("Nueva Contraseña (minimo 8 caracteres): ")

            sistema.cambiar_password(usuario_actual, actual, nueva)

        elif opcion == "5":
            if usuario_actual is not None:
                usuario_actual = None
                print("Sesion cerrada correctamente")
            else:
                print("No existe una sesion activa")

        elif opcion == "6":
            print("Saliendo del sistema...")
            break

        else:
            print("Opcion invalida. Intente nuevamente")


if __name__ == "__main__":
    main()
