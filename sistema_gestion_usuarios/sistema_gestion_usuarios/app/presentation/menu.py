from pathlib import Path

from app.application.procesar_archivo_service import ProcesarArchivoService
from app.application.usuario_service import UsuarioService
from app.domain.usuario import Usuario, UsuarioInvalidoError
from app.infrastructure.paths import ARCHIVO_ERRORES, ARCHIVO_USUARIOS, ARCHIVO_VALIDOS


class MenuUsuarios:
    def __init__(self, usuario_service: UsuarioService, procesar_archivo_service: ProcesarArchivoService):
        self.usuario_service = usuario_service
        self.procesar_archivo_service = procesar_archivo_service

    def ejecutar(self) -> None:
        opcion = ""
        while opcion != "9":
            self._mostrar_menu()
            opcion = input("Seleccione una opción: ").strip()
            self._ejecutar_opcion(opcion)

    def _mostrar_menu(self) -> None:
        print("\n==== SISTEMA DE GESTIÓN DE USUARIOS ====")
        print("1. Registrar usuario")
        print("2. Mostrar usuarios")
        print("3. Buscar usuario")
        print("4. Procesar archivo con errores")
        print("5. Contar usuarios")
        print("6. Eliminar usuario")
        print("7. Calcular edad promedio")
        print("8. Mostrar usuarios ordenados")
        print("9. Salir")

    def _ejecutar_opcion(self, opcion: str) -> None:
        try:
            if opcion == "1":
                self._registrar_usuario()
            elif opcion == "2":
                self._mostrar_usuarios()
            elif opcion == "3":
                self._buscar_usuario()
            elif opcion == "4":
                self._procesar_archivo()
            elif opcion == "5":
                self._contar_usuarios()
            elif opcion == "6":
                self._eliminar_usuario()
            elif opcion == "7":
                self._calcular_edad_promedio()
            elif opcion == "8":
                self._mostrar_usuarios_ordenados()
            elif opcion == "9":
                print("Programa finalizado.")
            else:
                print("Opción no válida. Intente nuevamente.")
        except UsuarioInvalidoError as error:
            print(f"No se pudo completar la operación: {error}.")
        except ValueError:
            print("La edad debe ser numérica.")
        except FileNotFoundError:
            print("No se encontró el archivo indicado.")
        except PermissionError:
            print("No se tienen permisos para leer o escribir el archivo.")
        except Exception:
            print("Ocurrió un error inesperado. Intente nuevamente.")

    def _registrar_usuario(self) -> None:
        nombre = input("Ingrese el nombre del usuario: ")
        edad = input("Ingrese la edad del usuario: ")
        usuario = self.usuario_service.registrar_usuario(nombre, edad)
        print(f"Usuario registrado exitosamente. ID: {usuario.id}")

    def _mostrar_usuarios(self) -> None:
        usuarios, errores = self.usuario_service.listar_usuarios()
        if not usuarios:
            print("No hay usuarios registrados válidos.")
        else:
            print("\nUsuarios registrados:")
            for usuario in usuarios:
                self._imprimir_usuario(usuario)

        if errores:
            print("\nLíneas con problemas encontradas:")
            for error in errores:
                print(f"- {error}")

    def _buscar_usuario(self) -> None:
        nombre = input("Ingrese el nombre a buscar: ")
        usuario = self.usuario_service.buscar_por_nombre(nombre)
        if usuario is None:
            print("No se encontró un usuario con ese nombre.")
            return
        self._imprimir_usuario(usuario)

    def _procesar_archivo(self) -> None:
        ruta = input(f"Ruta del archivo a procesar [Enter para usar {ARCHIVO_USUARIOS}]: ").strip()
        ruta_entrada = Path(ruta) if ruta else ARCHIVO_USUARIOS
        validos, invalidos = self.procesar_archivo_service.procesar(ruta_entrada)
        print(f"Archivo procesado. Válidos: {validos}. Inválidos: {invalidos}.")
        print(f"Registros válidos: {ARCHIVO_VALIDOS}")
        print(f"Errores: {ARCHIVO_ERRORES}")

    def _contar_usuarios(self) -> None:
        total = self.usuario_service.contar_usuarios()
        print(f"Total de usuarios válidos registrados: {total}")

    def _eliminar_usuario(self) -> None:
        nombre = input("Ingrese el nombre del usuario a eliminar: ")
        eliminado = self.usuario_service.eliminar_por_nombre(nombre)
        if eliminado:
            print("Usuario eliminado correctamente.")
        else:
            print("No se encontró un usuario con ese nombre.")

    def _calcular_edad_promedio(self) -> None:
        promedio = self.usuario_service.calcular_edad_promedio()
        if promedio is None:
            print("No hay usuarios válidos para calcular el promedio.")
            return
        print(f"Edad promedio: {promedio:.2f}")

    def _mostrar_usuarios_ordenados(self) -> None:
        criterio = input("Ordenar por nombre o edad [nombre/edad]: ").strip().lower()
        if criterio not in {"nombre", "edad"}:
            print("Criterio no válido. Se ordenará por nombre.")
            criterio = "nombre"
        usuarios = self.usuario_service.listar_ordenados(criterio)
        if not usuarios:
            print("No hay usuarios válidos registrados.")
            return
        for usuario in usuarios:
            self._imprimir_usuario(usuario)

    @staticmethod
    def _imprimir_usuario(usuario: Usuario) -> None:
        print(f"ID: {usuario.id} | Nombre: {usuario.nombre} | Edad: {usuario.edad} | Creado: {usuario.fecha_creacion}")
