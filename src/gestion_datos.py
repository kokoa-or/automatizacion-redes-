
import json
from pathlib import Path


# FUNCION 1: Cargar dispositivos desde un archivo JSON
def cargar_dispositivos(ruta):
    """Lee y devuelve la información de los dispositivos."""
    ruta = Path(ruta)

    with ruta.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


# FUNCION 2: Buscar un dispositivo mediante su ID
def buscar_dispositivo(dispositivos, identificador):
    """Busca un dispositivo por su identificador."""
    for dispositivo in dispositivos:
        if dispositivo["id"] == identificador:
            return dispositivo

    return None


# FUNCION 3: Validar la información de un dispositivo
def validar_dispositivo(dispositivo):
    """Comprueba que los campos obligatorios existan y sean correctos."""

    campos = ["id", "nombre", "tipo", "ip", "estado"]

    # Comprobar que existan todos los campos
    for campo in campos:
        if campo not in dispositivo:
            return False

    # Comprobar que los campos tengan información
    for campo in campos:
        if dispositivo[campo] is None:
            return False

        if campo != "id" and (
            not isinstance(dispositivo[campo], str)
            or not dispositivo[campo].strip()
        ):
            return False

    # El identificador debe ser un número entero positivo
    if type(dispositivo["id"]) is not int or dispositivo["id"] <= 0:
        return False

    return True
