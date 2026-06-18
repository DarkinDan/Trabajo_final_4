from pathlib import Path

from app.domain.usuario import Usuario, UsuarioInvalidoError


class UsuarioRepository:
    def __init__(self, ruta_archivo: Path):
        self.ruta_archivo = ruta_archivo
        self.ruta_archivo.parent.mkdir(parents=True, exist_ok=True)

    def guardar(self, usuario: Usuario) -> None:
        with open(self.ruta_archivo, "a", encoding="utf-8") as archivo:
            archivo.write(usuario.a_linea_archivo() + "\n")

    def obtener_todos(self) -> tuple[list[Usuario], list[str]]:
        usuarios: list[Usuario] = []
        errores: list[str] = []

        with open(self.ruta_archivo, "r", encoding="utf-8") as archivo:
            for numero_linea, linea in enumerate(archivo, start=1):
                try:
                    usuarios.append(self.convertir_linea_en_usuario(linea))
                except UsuarioInvalidoError as error:
                    errores.append(f"Línea {numero_linea}: {linea.strip()} -> {error}")

        return usuarios, errores

    def sobrescribir(self, usuarios: list[Usuario]) -> None:
        with open(self.ruta_archivo, "w", encoding="utf-8") as archivo:
            for usuario in usuarios:
                archivo.write(usuario.a_linea_archivo() + "\n")

    def obtener_todos_si_existe(self) -> tuple[list[Usuario], list[str]]:
        try:
            return self.obtener_todos()
        except FileNotFoundError:
            return [], []

    @staticmethod
    def convertir_linea_en_usuario(linea: str) -> Usuario:
        linea_limpia = linea.strip()
        if not linea_limpia:
            raise UsuarioInvalidoError("línea vacía")

        partes = [parte.strip() for parte in linea_limpia.split(",")]

        if len(partes) == 2:
            nombre, edad = partes
            return Usuario.crear(nombre=nombre, edad=edad)

        if len(partes) == 3:
            nombre, edad, fecha_creacion = partes
            return Usuario.crear(nombre=nombre, edad=edad, fecha_creacion=fecha_creacion)

        if len(partes) == 4:
            id_usuario, nombre, edad, fecha_creacion = partes
            return Usuario.crear(nombre=nombre, edad=edad, fecha_creacion=fecha_creacion, id_usuario=id_usuario)

        raise UsuarioInvalidoError("formato incorrecto")
