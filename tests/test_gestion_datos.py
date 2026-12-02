
import json
import tempfile
import unittest
from pathlib import Path

from src.gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo
)


class TestGestionDatos(unittest.TestCase):

    # Datos de prueba
    dispositivo_valido = {
        "id": 1,
        "nombre": "R1",
        "tipo": "Router",
        "ip": "10.1.1.1",
        "estado": "Activo"
    }

    # PRUEBA 1: Cargar dispositivos desde JSON
    def test_cargar_dispositivos(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "dispositivos.json"

            datos = [self.dispositivo_valido]

            with ruta.open("w", encoding="utf-8") as archivo:
                json.dump(datos, archivo)

            resultado = cargar_dispositivos(ruta)

            self.assertEqual(resultado, datos)

    # PRUEBA 2: Buscar un dispositivo existente
    def test_buscar_dispositivo_existente(self):
        dispositivos = [self.dispositivo_valido]

        resultado = buscar_dispositivo(dispositivos, 1)

        self.assertEqual(resultado["nombre"], "R1")

    # PRUEBA 3: Buscar un dispositivo inexistente
    def test_buscar_dispositivo_inexistente(self):
        dispositivos = [self.dispositivo_valido]

        resultado = buscar_dispositivo(dispositivos, 5)

        self.assertIsNone(resultado)

    # PRUEBA 4: Validar un dispositivo correcto
    def test_validar_dispositivo_correcto(self):
        resultado = validar_dispositivo(self.dispositivo_valido)

        self.assertTrue(resultado)

    # PRUEBA 5: Rechazar un dispositivo incompleto
    def test_validar_dispositivo_incompleto(self):
        dispositivo = {
            "id": 2,
            "nombre": "R2",
            "tipo": "Router"
        }

        resultado = validar_dispositivo(dispositivo)

        self.assertFalse(resultado)

    # PRUEBA 6: Rechazar un nombre vacío
    def test_nombre_vacio(self):
        dispositivo = self.dispositivo_valido.copy()
        dispositivo["nombre"] = ""

        resultado = validar_dispositivo(dispositivo)

        self.assertFalse(resultado)

    # PRUEBA 7: Rechazar una dirección IP vacía
    def test_ip_vacia(self):
        dispositivo = self.dispositivo_valido.copy()
        dispositivo["ip"] = ""

        resultado = validar_dispositivo(dispositivo)

        self.assertFalse(resultado)

    # PRUEBA 8: Rechazar un campo con tipo incorrecto
    def test_campo_tipo_incorrecto(self):
        dispositivo = self.dispositivo_valido.copy()
        dispositivo["nombre"] = 123

        resultado = validar_dispositivo(dispositivo)

        self.assertFalse(resultado)


if __name__ == "__main__":
    unittest.main()
