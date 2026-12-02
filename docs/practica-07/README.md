# Práctica 7-8: Gestión de datos, API REST y pruebas unitarias

## 1. Objetivo

Desarrollar un sistema de gestión de datos para almacenar, consultar y validar información de dispositivos de red, utilizando archivos JSON, funciones en Python y pruebas unitarias. También se realizó el diseño de una API REST para administrar los dispositivos.

## 2. Desarrollo de la práctica

### 2.1 Inventario de dispositivos

Se recopiló información de los dispositivos utilizados en las cinco topologías desarrolladas en las prácticas anteriores de GNS3. Se identificaron routers, switches y computadoras, registrando su nombre, tipo, dirección IP, estado e identificación de la topología correspondiente.

### 2.2 Archivo JSON

Se creó el archivo `dispositivos.json` para almacenar la información de los dispositivos mediante una estructura organizada de objetos y atributos. Cada dispositivo cuenta con un identificador único.

### 2.3 Funciones de gestión de datos

Se desarrolló el archivo `gestion_datos.py`, que contiene funciones para cargar los datos desde un archivo JSON, buscar dispositivos mediante su ID y validar que la información cumpla con los campos obligatorios.

### 2.4 Pruebas unitarias

Se creó el archivo `test_gestion_datos.py` utilizando la biblioteca `unittest` de Python. Se realizaron ocho pruebas para comprobar la carga, búsqueda y validación de los dispositivos.

**Resultado:** Las ocho pruebas se ejecutaron correctamente, obteniendo el resultado `OK`.

### 2.5 Comparación de formatos

Se representó un dispositivo utilizando JSON, YAML y XML. Se compararon sus características, ventajas y estructura. Se determinó que JSON es el formato más conveniente para el proyecto por su compatibilidad con Python y las API REST.

### 2.6 Diseño de API REST

Se diseñaron cuatro endpoints para administrar los dispositivos:

- GET: consultar los dispositivos registrados.
- POST: agregar un nuevo dispositivo.
- PUT: modificar la información de un dispositivo.
- DELETE: eliminar un dispositivo mediante su identificador.

La API quedó diseñada para su implementación en una práctica posterior.

## 3. Herramientas utilizadas

- Python.
- Visual Studio Code.
- GNS3.
- Archivos JSON, YAML y XML.
- Biblioteca unittest.
- Git y GitHub.


## 4. Conclusión

Durante esta práctica se aprendió a organizar y administrar información de dispositivos de red mediante archivos JSON y funciones desarrolladas en Python. También se comprendió la importancia de las pruebas unitarias para verificar el funcionamiento del código y se identificó la utilidad de las API REST para facilitar la administración de dispositivos. Estas actividades permiten establecer una base para desarrollar sistemas de gestión de infraestructura de red más organizados y automatizados.