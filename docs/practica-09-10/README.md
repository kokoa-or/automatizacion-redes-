# Prácticas 9-10: Desarrollo de una API REST con Flask para la gestión de dispositivos de red

## 1. Objetivo

Desarrollar una API REST utilizando Flask y Python para gestionar dispositivos de red mediante operaciones CRUD (Crear, Consultar, Actualizar y Eliminar), almacenando la información en un archivo JSON.

## 2. Tecnologías utilizadas

- Python.
- Flask.
- JSON.
- Visual Studio Code.
- PowerShell.
- Git y GitHub.

## 3. Estructura del proyecto

```text
automatizacion-redes/
├── data/
│   └── dispositivos.json
├── docs/
│   └── practica-08/
│       └── README.md
├── src/
│   ├── api/
│   │   └── app.py
│   └── gestion_datos.py
├── tests/
│   └── test_gestion_datos.py
└── requirements.txt
```

## 4. Instalación y ejecución

1. Activar el entorno virtual.
2. Instalar las dependencias del proyecto:

```bash
pip install -r requirements.txt
```

3. Ejecutar la API:

```bash
python src/api/app.py
```

4. Acceder a la dirección:

```text
http://127.0.0.1:5000/
```

## 5. Endpoints de la API

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api/dispositivos` | Consultar todos los dispositivos. |
| GET | `/api/dispositivos/<id>` | Consultar un dispositivo por ID. |
| POST | `/api/dispositivos` | Registrar un dispositivo nuevo. |
| PUT | `/api/dispositivos/<id>` | Actualizar un dispositivo. |
| DELETE | `/api/dispositivos/<id>` | Eliminar un dispositivo. |

## 6. Operaciones CRUD

**GET:** permite consultar la información de todos los dispositivos o buscar uno mediante su identificador.

**POST:** permite registrar un nuevo dispositivo, validando que incluya nombre, tipo, dirección IP y estado. El sistema asigna automáticamente un identificador.

**PUT:** permite modificar los datos de un dispositivo existente mediante su ID.

**DELETE:** permite eliminar un dispositivo registrado mediante su identificador.

## 7. Validaciones y respuestas

La API utiliza códigos de estado HTTP para indicar el resultado de las solicitudes:

- 200: solicitud procesada correctamente.
- 201: dispositivo registrado correctamente.
- 400: datos incorrectos o incompletos.
- 404: dispositivo no encontrado.

## 8. Almacenamiento de información

Los dispositivos se almacenan en `data/dispositivos.json`. La API utiliza funciones para leer y guardar la información, permitiendo que los cambios realizados mediante POST, PUT y DELETE permanezcan almacenados después de finalizar las solicitudes.

## 9. Pruebas realizadas

Se probaron los diferentes endpoints para comprobar el funcionamiento de las operaciones CRUD.

También se ejecutaron las pruebas unitarias existentes mediante el siguiente comando:

```bash
python -m unittest discover -s tests -v
```

**Resultado:** todas las pruebas unitarias finalizaron correctamente (`OK`).

## 10. Conclusión

Durante esta práctica se desarrolló una API REST con Flask para administrar dispositivos de red. Se implementaron las operaciones GET, POST, PUT y DELETE, permitiendo consultar, registrar, modificar y eliminar información.

Además, se comprobó el almacenamiento persistente mediante un archivo JSON y se ejecutaron las pruebas unitarias del proyecto, obteniendo resultados satisfactorios. Esta actividad permitió comprender cómo una API facilita la comunicación y gestión de información mediante solicitudes HTTP.