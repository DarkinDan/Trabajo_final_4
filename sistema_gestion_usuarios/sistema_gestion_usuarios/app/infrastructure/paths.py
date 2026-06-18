from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
OUTPUTS_DIR = BASE_DIR / "outputs"
ARCHIVO_USUARIOS = DATA_DIR / "usuarios.txt"
ARCHIVO_VALIDOS = OUTPUTS_DIR / "usuarios_validos.txt"
ARCHIVO_ERRORES = OUTPUTS_DIR / "errores.txt"
