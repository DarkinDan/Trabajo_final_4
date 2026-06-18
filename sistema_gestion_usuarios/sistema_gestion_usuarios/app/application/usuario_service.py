from statistics import mean

from app.domain.usuario import Usuario, UsuarioInvalidoError
from app.infrastructure.usuario_repository import UsuarioRepository


class UsuarioService:
    def __init__(self, repository: UsuarioRepository):
        self.repository = repository

    def registrar_usuario(self, nombre: str, edad: str) -> Usuario:
        usuario = Usuario.crear(nombre=nombre, edad=edad)
        usuarios, _ = self.repository.obtener_todos_si_existe()

        if self._existe_nombre(usuario.nombre, usuarios):
            raise UsuarioInvalidoError("ya existe un usuario con ese nombre")

        self.repository.guardar(usuario)
        return usuario

    def listar_usuarios(self) -> tuple[list[Usuario], list[str]]:
        return self.repository.obtener_todos_si_existe()

    def buscar_por_nombre(self, nombre: str) -> Usuario | None:
        nombre_buscado = nombre.strip().lower()
        usuarios, _ = self.repository.obtener_todos_si_existe()

        for usuario in usuarios:
            if usuario.nombre_normalizado == nombre_buscado:
                return usuario
        return None

    def eliminar_por_nombre(self, nombre: str) -> bool:
        nombre_buscado = nombre.strip().lower()
        usuarios, _ = self.repository.obtener_todos_si_existe()
        usuarios_restantes = [usuario for usuario in usuarios if usuario.nombre_normalizado != nombre_buscado]

        if len(usuarios_restantes) == len(usuarios):
            return False

        self.repository.sobrescribir(usuarios_restantes)
        return True

    def contar_usuarios(self) -> int:
        usuarios, _ = self.repository.obtener_todos_si_existe()
        return len(usuarios)

    def calcular_edad_promedio(self) -> float | None:
        usuarios, _ = self.repository.obtener_todos_si_existe()
        if not usuarios:
            return None
        return mean(usuario.edad for usuario in usuarios)

    def listar_ordenados(self, criterio: str) -> list[Usuario]:
        usuarios, _ = self.repository.obtener_todos_si_existe()
        if criterio == "edad":
            return sorted(usuarios, key=lambda usuario: usuario.edad)
        return sorted(usuarios, key=lambda usuario: usuario.nombre_normalizado)

    @staticmethod
    def _existe_nombre(nombre: str, usuarios: list[Usuario]) -> bool:
        nombre_normalizado = nombre.strip().lower()
        return any(usuario.nombre_normalizado == nombre_normalizado for usuario in usuarios)

