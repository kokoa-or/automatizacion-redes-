# Prácticas 11-12. Pruebas, validación y presentación del sistema de automatización

## 1. Nombre del proyecto
**Proyecto Integrador - Automatización de Redes**

## 2. Descripción del proyecto
El proyecto consiste en desarrollar un sistema de automatización de infraestructura de redes mediante Python y Flask. Permite administrar información de dispositivos de red utilizando una API REST y archivos JSON como almacenamiento de datos.

## 3. Objetivo
Comprobar el funcionamiento del sistema mediante pruebas de consulta, registro, actualización y eliminación de dispositivos, así como validar el manejo de errores y las respuestas HTTP.

## 4. Herramientas utilizadas
- Python.
- Flask.
- Postman.
- Visual Studio Code.
- JSON.
- Git y GitHub.
- GNS3.

## 5. Funcionamiento de la API
La API permite realizar las siguientes operaciones:

| Método | Función | Endpoint |
|---|---|---|
| GET | Consultar todos los dispositivos | `/api/dispositivos` |
| GET | Consultar un dispositivo por ID | `/api/dispositivos/1` |
| POST | Registrar un dispositivo | `/api/dispositivos` |
| PUT | Actualizar un dispositivo | `/api/dispositivos/1` |
| DELETE | Eliminar un dispositivo | `/api/dispositivos/1` |

## 6. Pruebas realizadas en Postman
Se creó una colección llamada **Proyecto Integrador - Automatización de Redes**, en la cual se realizaron pruebas para comprobar las operaciones CRUD y el manejo de errores.

### Resultados de las pruebas

| N.º | Prueba | Código HTTP | Resultado |
|---|---|---|---|
| 1 | Consultar todos los dispositivos | 200 OK | Exitoso |
| 2 | Consultar dispositivo por ID | 200 OK | Exitoso |
| 3 | Registrar dispositivo | 201 Created | Exitoso |
| 4 | Actualizar dispositivo | 200 OK | Exitoso |
| 5 | Eliminar dispositivo | 200 OK | Exitoso |
| 6 | Consultar dispositivo inexistente | 404 Not Found | Exitoso |
| 7 | Registrar datos incompletos | 400 Bad Request | Exitoso |
| 8 | Enviar JSON inválido | 400 Bad Request | Exitoso |
| 9 | Utilizar un método no permitido | 405 Method Not Allowed | Exitoso |

## 7. Manejo de errores
Se comprobó que la API puede identificar diferentes situaciones incorrectas y responder con códigos HTTP adecuados:

- **400 Bad Request:** cuando los datos están incompletos o el JSON no tiene un formato válido.
- **404 Not Found:** cuando se consulta un dispositivo que no existe.
- **405 Method Not Allowed:** cuando se utiliza un método HTTP no permitido.

## 8. Resultados obtenidos
Las nueve pruebas realizadas en Postman fueron exitosas. Se comprobó que la API permite administrar los dispositivos y validar la información recibida antes de almacenarla.

## 9. Evidencias
Se guardaron capturas de pantalla de las solicitudes realizadas en Postman, mostrando los métodos HTTP, las direcciones de los endpoints, las respuestas y los códigos de estado.

## 10. Conclusión
Durante estas prácticas se comprobó el funcionamiento del sistema de automatización de redes mediante pruebas realizadas en Postman. Se aprendió a validar las operaciones GET, POST, PUT y DELETE, así como a identificar errores mediante los códigos de estado HTTP. También se reforzó el uso de Flask y JSON para desarrollar y administrar una API. Las pruebas permitieron verificar que el sistema responde correctamente ante solicitudes válidas e inválidas.