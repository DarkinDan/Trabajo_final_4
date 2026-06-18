from app.application.procesar_archivo_service import ProcesarArchivoService
from app.application.usuario_service import UsuarioService
from app.infrastructure.paths import ARCHIVO_ERRORES, ARCHIVO_USUARIOS, ARCHIVO_VALIDOS
from app.infrastructure.usuario_repository import UsuarioRepository
from app.presentation.menu import MenuUsuarios


def main() -> None:
    repository = UsuarioRepository(ARCHIVO_USUARIOS)
    usuario_service = UsuarioService(repository)
    procesar_archivo_service = ProcesarArchivoService(ARCHIVO_VALIDOS, ARCHIVO_ERRORES)
    menu = MenuUsuarios(usuario_service, procesar_archivo_service)
    menu.ejecutar()


if __name__ == "__main__":
    main()
