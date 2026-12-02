
import telnetlib
import time
import getpass

HOST = "192.168.157.10"
PORT = 23

telnet_password = getpass.getpass("Contraseña Telnet: ")
enable_password = getpass.getpass("Contraseña enable: ")

try:
    print("\nConectando con R1...")

    tn = telnetlib.Telnet(HOST, PORT, timeout=10)

    tn.read_until(b"Password:", timeout=5)
    tn.write(telnet_password.encode("ascii") + b"\n")

    tn.write(b"enable\n")
    tn.read_until(b"Password:", timeout=5)
    tn.write(enable_password.encode("ascii") + b"\n")

    tn.read_until(b"#", timeout=5)
    tn.write(b"terminal length 0\n")
    time.sleep(1)

    comandos = [
        "configure terminal",
        "interface GigabitEthernet0/0",
        "ip address 192.168.30.1 255.255.255.0",
        "no shutdown",
        "exit",
        "interface GigabitEthernet0/2",
        "ip address 192.168.40.1 255.255.255.0",
        "no shutdown",
        "end",
        "show ip interface brief",
        "show ip route"
    ]

    for comando in comandos:
        print(f"\nEjecutando: {comando}")

        tn.write(comando.encode("ascii") + b"\n")
        time.sleep(2)

        respuesta = tn.read_very_eager().decode(
            "ascii", errors="ignore"
        )

        if respuesta.strip():
            print(respuesta)

    tn.write(b"exit\n")
    tn.close()

    print("\nConexion Telnet finalizada.")

except Exception as error:
    print(f"\nError: {error}")
