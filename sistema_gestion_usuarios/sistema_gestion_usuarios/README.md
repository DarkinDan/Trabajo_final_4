# Sistema de gestión de usuarios

Proyecto de consola en Python 3 para registrar, listar, buscar, eliminar, ordenar y procesar usuarios almacenados en archivos de texto.

## Cómo ejecutar

Desde la carpeta del proyecto:

```bash
python main.py
```

No requiere instalar librerías externas.

## Estructura del proyecto

```text
sistema_gestion_usuarios/
├── app/
│   ├── domain/
│   │   └── usuario.py
│   ├── application/
│   │   ├── usuario_service.py
│   │   └── procesar_archivo_service.py
│   ├── infrastructure/
│   │   ├── paths.py
│   │   └── usuario_repository.py
│   └── presentation/
│       └── menu.py
├── data/
│   └── usuarios.txt
├── outputs/
├── main.py
└── README.md
```

## Arquitectura usada

El proyecto usa una arquitectura simple por capas:

### 1. Dominio

Archivo principal: `app/domain/usuario.py`.

Aquí está la entidad `Usuario`. Esta entidad concentra las reglas de negocio:

- El nombre no puede estar vacío.
- La edad debe ser numérica.
- La edad no puede ser negativa.
- La edad no puede ser mayor a 120.
- Cada usuario tiene un `id` generado con `uuid4`.
- Cada usuario tiene fecha y hora de creación.

La intención es que las reglas importantes no queden mezcladas en el menú ni en el código de archivos.

### 2. Aplicación

Archivos principales:

- `app/application/usuario_service.py`
- `app/application/procesar_archivo_service.py`

Esta capa contiene los casos de uso del programa:

- Registrar usuario.
- Listar usuarios.
- Buscar usuario por nombre.
- Evitar usuarios duplicados.
- Eliminar usuario.
- Contar usuarios.
- Calcular edad promedio.
- Ordenar usuarios.
- Procesar un archivo con registros buenos y malos.

### 3. Infraestructura

Archivos principales:

- `app/infrastructure/usuario_repository.py`
- `app/infrastructure/paths.py`

Esta capa se encarga de trabajar con archivos `.txt` usando `with open(...)`.

El repositorio soporta tres formatos de lectura:

```text
nombre,edad
nombre,edad,fecha_creacion
id,nombre,edad,fecha_creacion
```

Los registros nuevos se guardan en formato completo:

```text
id,nombre,edad,fecha_creacion
```

### 4. Presentación

Archivo principal: `app/presentation/menu.py`.

Contiene el menú de consola y los mensajes mostrados al usuario. También captura errores como:

- `ValueError`
- `FileNotFoundError`
- `PermissionError`
- errores de validación del dominio
- errores inesperados

## Archivos de datos

El archivo inicial está en:

```text
data/usuarios.txt
```

La carpeta `outputs/` guarda los archivos generados:

```text
outputs/usuarios_validos.txt
outputs/errores.txt
```

## Opciones del menú

```text
1. Registrar usuario
2. Mostrar usuarios
3. Buscar usuario
4. Procesar archivo con errores
5. Contar usuarios
6. Eliminar usuario
7. Calcular edad promedio
8. Mostrar usuarios ordenados
9. Salir
```

## Sustentación rápida

Este proyecto no está hecho como un único script porque se aplicó separación de responsabilidades.

La entidad `Usuario` representa el concepto principal del dominio y contiene las reglas de negocio. El repositorio se encarga solamente de leer y escribir archivos. Los servicios de aplicación coordinan las acciones del sistema. El menú solo interactúa con el usuario.

Gracias a esta separación, el código es más fácil de mantener, probar y ampliar.

## Validaciones implementadas

- Nombre vacío.
- Edad no numérica.
- Edad negativa.
- Edad mayor a 120.
- Usuario duplicado por nombre.
- Línea vacía.
- Línea con formato incorrecto.

## Requisitos cumplidos

- Uso de archivos `.txt`.
- Uso de `with open(...)`.
- Uso de `try / except`.
- Mensajes amigables.
- Validación de datos.
- Búsqueda de usuarios.
- Prevención de duplicados.
- Separación de registros válidos e inválidos.
- Registro de fecha y hora.
- ID único con `uuid4`.
- Carpeta `outputs` para archivos generados.
- Retos opcionales: contar, eliminar, promedio y ordenar.

## Cómo ejecutar pruebas

```bash
python -m unittest discover tests
```
