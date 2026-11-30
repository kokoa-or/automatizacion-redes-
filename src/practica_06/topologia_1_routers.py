
import telnetlib
import time
from getpass import getpass

HOST = "192.168.157.10"
PORT = 23

PASSWORD = getpass("Contraseña Telnet: ")
ENABLE_PASSWORD = getpass("Contraseña enable: ")

def main():
    tn = telnetlib.Telnet(HOST, PORT, timeout=10)

    try:
        print(f"\nConectando con el router {HOST}...")

        # Acceso por Telnet
        tn.read_until(b"Password:", timeout=10)
        tn.write(PASSWORD.encode("ascii") + b"\n")
        time.sleep(1)

        # Entrar al modo privilegiado
        tn.write(b"enable\n")
        tn.read_until(b"Password:", timeout=5)
        tn.write(ENABLE_PASSWORD.encode("ascii") + b"\n")
        tn.read_until(b"#", timeout=5)

        print("Conexion Telnet establecida correctamente.")

        # Desactivar paginacion
        tn.write(b"terminal length 0\n")
        tn.read_until(b"#", timeout=5)

        # Configuracion router
        comandos = [
            "configure terminal",
            "hostname R1",
            "interface GigabitEthernet0/0",
            "ip address 192.168.12.1 255.255.255.0",
            "no shutdown",
            "exit",
            "end"
        ]

        print("\nAplicando configuracion...")

        for comando in comandos:
            tn.write(comando.encode("ascii") + b"\n")
            tn.read_until(b"#", timeout=5)
            print(f"Comando ejecutado: {comando}")

        # Consultar interfaces
        print("\nConsultando estado de interfaces...")
        tn.write(b"show ip interface brief\n")
        time.sleep(1)
        respuesta = tn.read_very_eager().decode(
            "ascii", errors="ignore"
        )
        print(respuesta)

    except EOFError:
        print("La conexion Telnet fue cerrada.")

    except Exception as error:
        print(f"Error: {error}")

    finally:
        tn.close()
        print("\nConexion Telnet cerrada.")

if __name__ == "__main__":
    main()
