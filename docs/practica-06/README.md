# Práctica 6. Más scripts en Python para la automatización de redes

## 1. Nombre y objetivo de la práctica

**Nombre:** Práctica 6. Más scripts en Python para la automatización de redes.

**Objetivo:**

Desarrollar scripts en Python que permitan automatizar tareas de configuración y consulta de dispositivos de red mediante conexiones Telnet. Se busca facilitar la administración de routers, reducir la intervención manual y comprobar el funcionamiento de las configuraciones realizadas en diferentes topologías utilizando GNS3.

## 2. Descripción de las tres topologías

### Topología 1. Dos routers conectados

Esta topología está compuesta por dos routers Cisco IOSv (R1 y R2), conectados mediante sus interfaces GigabitEthernet0/0. También se agregó un nodo Cloud para permitir la comunicación entre el equipo Windows y R1 mediante una interfaz de administración.

**Direccionamiento IP:**

| Dispositivo | Interfaz | Dirección IP |
|---|---|---|
| R1 | G0/0 | 192.168.12.1/24 |
| R2 | G0/0 | 192.168.12.2/24 |
| R1 | G0/1 | 192.168.157.10/24 |

**Actividades realizadas:**

- Configuración del nombre de los routers.
- Asignación de direcciones IP a las interfaces.
- Activación de las interfaces mediante el comando `no shutdown`.
- Configuración del acceso remoto mediante Telnet.
- Comprobación de conectividad entre los routers mediante ping.
- Consulta del estado de las interfaces utilizando Python.

### Topología 2. Router, switch y PC

Esta topología está formada por un router Cisco IOSv, un switch Ethernet y una computadora virtual (VPCS). El switch permite conectar la computadora con el router para establecer una red LAN.

**Direccionamiento IP:**

| Dispositivo | Interfaz | Dirección IP |
|---|---|---|
| R1 | G0/0 | 192.168.20.1/24 |
| PC1 | Ethernet0 | 192.168.20.2/24 |
| R1 | G0/1 | 192.168.157.10/24 |

**Actividades realizadas:**

- Configuración de la interfaz LAN del router.
- Asignación de una dirección IP a la computadora.
- Configuración de la puerta de enlace.
- Comprobación de conectividad entre la PC y el router.
- Consulta del estado de las interfaces.
- Consulta de la tabla de enrutamiento.
- Obtención de información de la configuración de las interfaces mediante Python y Telnet.

### Topología 3. Router con dos segmentos LAN

Esta topología está integrada por un router Cisco IOSv, dos switches Ethernet y dos computadoras virtuales. Se crearon dos segmentos LAN independientes, cada uno conectado a una interfaz diferente del router.

**Direccionamiento IP:**

| Dispositivo | Interfaz | Dirección IP |
|---|---|---|
| R1 | G0/0 | 192.168.30.1/24 |
| PC1 | Ethernet0 | 192.168.30.2/24 |
| R1 | G0/2 | 192.168.40.1/24 |
| PC2 | Ethernet0 | 192.168.40.2/24 |
| R1 | G0/1 | 192.168.157.10/24 |

**Actividades realizadas:**

- Configuración de las dos interfaces LAN del router.
- Asignación de direcciones IP a las computadoras.
- Configuración de las puertas de enlace correspondientes.
- Comprobación de conectividad entre las computadoras y el router.
- Verificación de la comunicación entre los dos segmentos LAN.
- Consulta del estado de las interfaces y de la tabla de enrutamiento mediante Python.

## 3. Explicación de la función de cada script

Para automatizar las actividades de las tres topologías se desarrollaron tres scripts independientes en Python, utilizando la biblioteca `telnetlib` para establecer conexiones remotas con los routers.

### Script 1: topologia_1_routers.py

Este script permite establecer una conexión Telnet con el router R1 utilizando su dirección IP de administración.

Sus principales funciones son:

- Solicitar las contraseñas de acceso Telnet y del modo privilegiado.
- Establecer una conexión remota con R1.
- Acceder al modo privilegiado mediante el comando `enable`.
- Enviar comandos para configurar el nombre del dispositivo y su interfaz.
- Consultar el estado de las interfaces mediante `show ip interface brief`.
- Mostrar en pantalla las respuestas obtenidas del router.
- Cerrar la conexión Telnet al finalizar.

### Script 2: topologia_2_router_switch_pc.py

Este script permite conectarse remotamente al router R1 para consultar información sobre la configuración de la red LAN.

Sus principales funciones son:

- Solicitar las credenciales de acceso.
- Establecer una conexión Telnet con el router.
- Acceder al modo privilegiado.
- Consultar el estado de las interfaces mediante `show ip interface brief`.
- Consultar la tabla de enrutamiento mediante `show ip route`.
- Consultar la configuración de las interfaces mediante `show running-config | section interface`.
- Mostrar los resultados en la terminal de Python.
- Finalizar la conexión Telnet.

### Script 3: topologia_3_dos_lan.py

Este script permite automatizar la configuración de las dos interfaces LAN del router y consultar la información de las redes.

Sus principales funciones son:

- Solicitar las credenciales de acceso Telnet.
- Establecer una conexión con R1.
- Acceder al modo privilegiado.
- Configurar la dirección IP de la interfaz GigabitEthernet0/0.
- Configurar la dirección IP de la interfaz GigabitEthernet0/2.
- Activar ambas interfaces mediante `no shutdown`.
- Consultar el estado de las interfaces mediante `show ip interface brief`.
- Consultar la tabla de enrutamiento mediante `show ip route`.
- Mostrar las respuestas del dispositivo y cerrar la conexión.

## 4. Procedimiento de ejecución

Para ejecutar los scripts es necesario contar con Python instalado, Visual Studio Code, GNS3 con la máquina virtual configurada y las topologías previamente construidas.

### 4.1 Preparación del entorno

1. Iniciar VMware Workstation y encender la máquina virtual GNS3.
2. Abrir GNS3 y cargar la topología correspondiente.
3. Encender los dispositivos de red.
4. Comprobar que las interfaces estén activas y que exista conectividad entre los dispositivos.
5. Verificar que el acceso Telnet esté configurado en el router.
6. Abrir el proyecto en Visual Studio Code.


### 4.2 Autenticación y ejecución

Al iniciar cualquiera de los scripts, el programa solicita las credenciales necesarias para establecer la conexión con el router.

Se deben proporcionar:

- Contraseña de acceso Telnet.
- Contraseña del modo privilegiado (enable).

Después de ingresar las credenciales, el programa establece la conexión y ejecuta los comandos correspondientes a cada topología.

Las respuestas obtenidas se muestran en la terminal de Python, permitiendo observar la configuración y el estado de los dispositivos.

### 4.3 Verificación de resultados

Para comprobar que la automatización se realizó correctamente, se llevaron a cabo las siguientes pruebas:

- Comprobación de conectividad mediante comandos ping.
- Verificación del acceso Telnet desde Windows.
- Consulta del estado de las interfaces con `show ip interface brief`.
- Consulta de las rutas con `show ip route`.
- Verificación de las configuraciones directamente desde la consola de los routers.
- Comprobación de que los cambios enviados mediante Python se aplicaran correctamente.

Las tres topologías fueron ejecutadas, obteniendo las respuestas esperadas de los dispositivos de red.