from pathlib import Path

from app.infrastructure.usuario_repository import UsuarioRepository
from app.domain.usuario import UsuarioInvalidoError


class ProcesarArchivoService:
    def __init__(self, ruta_validos: Path, ruta_errores: Path):
        self.ruta_validos = ruta_validos
        self.ruta_errores = ruta_errores
        self.ruta_validos.parent.mkdir(parents=True, exist_ok=True)
        self.ruta_errores.parent.mkdir(parents=True, exist_ok=True)

    def procesar(self, ruta_entrada: Path) -> tuple[int, int]:
        validos = 0
        invalidos = 0

        with open(ruta_entrada, "r", encoding="utf-8") as entrada, \
             open(self.ruta_validos, "w", encoding="utf-8") as archivo_validos, \
             open(self.ruta_errores, "w", encoding="utf-8") as archivo_errores:

            for numero_linea, linea in enumerate(entrada, start=1):
                linea_original = linea.strip()
                try:
                    usuario = UsuarioRepository.convertir_linea_en_usuario(linea)
                    archivo_validos.write(usuario.a_linea_archivo() + "\n")
                    validos += 1
                except UsuarioInvalidoError as error:
                    archivo_errores.write(f"Línea {numero_linea}: {linea_original} -> {error}\n")
                    invalidos += 1

        return validos, invalidos
