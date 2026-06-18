from dataclasses import dataclass
from datetime import datetime
from uuid import uuid4


class UsuarioInvalidoError(ValueError):
    pass


@dataclass(frozen=True)
class Usuario:
    id: str
    nombre: str
    edad: int
    fecha_creacion: str

    EDAD_MAXIMA = 120

    @classmethod
    def crear(cls, nombre: str, edad: str | int, fecha_creacion: str | None = None, id_usuario: str | None = None) -> "Usuario":
        nombre_validado = cls._validar_nombre(nombre)
        edad_validada = cls._validar_edad(edad)
        fecha = fecha_creacion or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return cls(
            id=id_usuario or str(uuid4()),
            nombre=nombre_validado,
            edad=edad_validada,
            fecha_creacion=fecha,
        )

    @staticmethod
    def _validar_nombre(nombre: str) -> str:
        nombre = str(nombre).strip()
        if not nombre:
            raise UsuarioInvalidoError("nombre vacío")
        return nombre

    @classmethod
    def _validar_edad(cls, edad: str | int) -> int:
        try:
            edad_entera = int(str(edad).strip())
        except ValueError as error:
            raise UsuarioInvalidoError("edad no numérica") from error

        if edad_entera < 0:
            raise UsuarioInvalidoError("edad negativa")
        if edad_entera > cls.EDAD_MAXIMA:
            raise UsuarioInvalidoError(f"edad mayor a {cls.EDAD_MAXIMA}")
        return edad_entera

    def a_linea_archivo(self) -> str:
        return f"{self.id},{self.nombre},{self.edad},{self.fecha_creacion}"

    @property
    def nombre_normalizado(self) -> str:
        return self.nombre.lower()
