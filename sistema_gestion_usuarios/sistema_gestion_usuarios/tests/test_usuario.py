import tempfile
import unittest
from pathlib import Path

from app.application.procesar_archivo_service import ProcesarArchivoService
from app.application.usuario_service import UsuarioService
from app.domain.usuario import Usuario, UsuarioInvalidoError
from app.infrastructure.usuario_repository import UsuarioRepository


class UsuarioTest(unittest.TestCase):
    def test_usuario_valido_genera_id(self):
        usuario = Usuario.crear("Carlos", "25")
        self.assertEqual(usuario.nombre, "Carlos")
        self.assertEqual(usuario.edad, 25)
        self.assertTrue(usuario.id)

    def test_nombre_vacio_es_invalido(self):
        with self.assertRaises(UsuarioInvalidoError):
            Usuario.crear("", "25")

    def test_edad_no_numerica_es_invalida(self):
        with self.assertRaises(UsuarioInvalidoError):
            Usuario.crear("Ana", "treinta")

    def test_no_permite_duplicados(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp) / "usuarios.txt"
            repository = UsuarioRepository(ruta)
            service = UsuarioService(repository)
            service.registrar_usuario("Carlos", "25")
            with self.assertRaises(UsuarioInvalidoError):
                service.registrar_usuario("carlos", "30")

    def test_procesa_validos_e_invalidos(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            entrada = tmp_path / "entrada.txt"
            validos = tmp_path / "usuarios_validos.txt"
            errores = tmp_path / "errores.txt"
            entrada.write_text("Carlos,25\nAna,treinta\n,40\n", encoding="utf-8")
            service = ProcesarArchivoService(validos, errores)
            total_validos, total_invalidos = service.procesar(entrada)
            self.assertEqual(total_validos, 1)
            self.assertEqual(total_invalidos, 2)
            self.assertIn("Carlos", validos.read_text(encoding="utf-8"))
            self.assertIn("edad no numérica", errores.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
