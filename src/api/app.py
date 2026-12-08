
import json
from pathlib import Path
from flask import Flask, jsonify, request

# Inicializar Flask
app = Flask(__name__)

# Localizar el archivo dispositivos.json
RUTA_DATOS = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "dispositivos.json"
)


# Leer los dispositivos del archivo JSON
def cargar_dispositivos():
    with RUTA_DATOS.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


# Guardar los cambios en el archivo JSON
def guardar_dispositivos(dispositivos):
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(
            dispositivos,
            archivo,
            indent=4,
            ensure_ascii=False
        )


# Ruta principal
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "API de automatizacion de redes",
        "estado": "Funcionando"
    })


# Consultar todos los dispositivos
@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    dispositivos = cargar_dispositivos()
    return jsonify(dispositivos), 200


# Consultar un dispositivo por su ID
@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):

    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:

        if dispositivo["id"] == id:
            return jsonify(dispositivo), 200

    return jsonify({
        "error": "Dispositivo no encontrado"
    }), 404


# Registrar un nuevo dispositivo
@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():

    nuevo = request.get_json(silent=True)

    # Comprobar que se recibió un objeto JSON
    if not isinstance(nuevo, dict):
        return jsonify({
            "error": "Se requiere un objeto JSON válido"
        }), 400

    # Validar los campos obligatorios
    campos = ["nombre", "tipo", "ip", "estado"]

    for campo in campos:

        if campo not in nuevo:
            return jsonify({
                "error": f"Falta el campo obligatorio: {campo}"
            }), 400

        if not isinstance(nuevo[campo], str) or not nuevo[campo].strip():
            return jsonify({
                "error": f"El campo {campo} no puede estar vacío"
            }), 400

    # Cargar los dispositivos existentes
    dispositivos = cargar_dispositivos()

    # Generar un nuevo identificador
    nuevo["id"] = max(
        [d["id"] for d in dispositivos],
        default=0
    ) + 1

    # Agregar el dispositivo
    dispositivos.append(nuevo)

    # Guardar los cambios
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo registrado correctamente",
        "dispositivo": nuevo
    }), 201

# Actualizar un dispositivo existente
@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({"error": "Se requiere un objeto JSON válido"}), 400

    campos = ["nombre", "tipo", "ip", "estado"]

    for campo in campos:
        if campo not in datos:
            return jsonify({"error": f"Falta el campo obligatorio: {campo}"}), 400

        if not isinstance(datos[campo], str) or not datos[campo].strip():
            return jsonify({"error": f"El campo {campo} no puede estar vacío"}), 400

    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivo["nombre"] = datos["nombre"]
            dispositivo["tipo"] = datos["tipo"]
            dispositivo["ip"] = datos["ip"]
            dispositivo["estado"] = datos["estado"]

            guardar_dispositivos(dispositivos)

            return jsonify({
                "mensaje": "Dispositivo actualizado correctamente",
                "dispositivo": dispositivo
            }), 200

    return jsonify({"error": "Dispositivo no encontrado"}), 404

# Eliminar un dispositivo existente
@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivos.remove(dispositivo)
            guardar_dispositivos(dispositivos)

            return jsonify({
                "mensaje": "Dispositivo eliminado correctamente"
            }), 200

    return jsonify({"error": "Dispositivo no encontrado"}), 404

# Ejecutar servidor
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
