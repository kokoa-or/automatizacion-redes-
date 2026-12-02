# Mi estacion de automatizacion de redes

3IRI1V
Miembros del equipo:
Karyme De La O Rodriguez
Ximena Contreras Perez
Mariana Hernandez Martinez
Joseline Martinez Marin

Propósito de la práctica
Preparar una computadora instalando las diversas herramientas que componen un entorno de desarrollo de software para la automatización.

Herramientas instaladas
Python	
VS Code	
Python en VS Code	
Git
Postman	
OpenConnect
Docker
GNS3 GUI	
GNS3 VM	
VMware Workstation	


Configuración realizada
Python en VS Code	
Entorno virtual	 creado
Identidad Git	creado
GNS3 VM en VMware	
GNS3 GUI + GNS3 VM	
Documentación	 publicada en GitHub


Verificación del entorno
Python  	☐ Funciona
VS Code 	☐ Funciona
Python en VS Code	☐ Configurado
Entorno virtual 	☐ Creado y funcional
“Hola Mundo”	 ☐ Ejecutado
Git	  ☐ Funciona
Identidad Git	 ☐ Configurada
GitHub  	☐ Repositorio creado
Postman 	☐ Funciona
OpenConnect 	☐ Instalado
Docker	 ☐ Funciona
GNS3 GUI 	☐ Funciona
GNS3 VM	 ☐ Disponible
VMware Workstation	 ☐ Funciona
GNS3 VM en VMware   	☐ Importada
GNS3 GUI + GNS3 VM	 ☐ Integradas
Documentación	  ☐ Publicada en GitHub

Estructura del proyecto
automatizacion-redes/
│
├── README.md
│
├── requirements.txt
│
├── src/
│   └── hola_mundo.py
│
├── tests/
│
├── data/
│
└── docs/
    │
    └── practica-01/
        │
        ├── evidencias/
        │   ├── 01-python.png
        │   ├── 02-vscode.png
        │   ├── 03-python-vscode.png
        │   ├── 04-entorno-virtual.png
        │   ├── 05-hola-mundo.png
        │   ├── 06-git.png
        │   ├── 07-git-identidad.png
        │   ├── 08-github.png
        │   ├── 09-postman.png
        │   ├── 10-openconnect.png
        │   ├── 11-docker.png
        │   ├── 12-gns3.png
        │   ├── 13-gns3-vm.png
        │   ├── 14-vmware.png
        │   ├── 15-importacion-gns3-vm.png
        │   └── 16-integracion-gns3.png
        │
        ├── instalacion.md
        ├── configuracion.md
        └── verificacion.md
        practica-02/
        │
        │   ├── topologia-01/
        │        ├── evidencias/
        │        │   ├── 01-servidores-gns3.png
        │        │   ├── 02-topologia-01.png
        │        │   ├── 03-configuracion-pc1.png
        │        │   ├── 04-configuracion-pc2.png
        │        │   ├── 05-ping-pc1-pc2.png
        │        │   ├── 06-ping-pc2-pc1.png
        │        │
        │        ├── configuracion.md
        │        └── topologia-01.png
        │   ├── topologia-02/
        │        ├── evidencias/
        │        │   ├── 01-topologia-02.png
        │        │   ├── 02-configuracion-r1.png
        │        │   ├── 03-configuracion-r2.png
        │        │   ├── 04-configuracion-s1.png
        │        │   ├── 05-ping-r1-r2.png
        │        │   ├── 06-ping-r2-r1.png
        │        │   ├── 07-ospf-neighbor.png
        │        │   ├── 08-routing-table.png
        │        │
        │        ├── configuracion.md
        │        └── topologia-02.png
                 └── README.md
        └── practica-03/
        │
        ├── evidencias/
        │   ├── 01-Evidencia1.png
        │   ├── 02-Evidencia2.png
        │   ├── 03-Evidencia3.png
        │   ├── 04-Evidencia4.png
        │   ├── 05-Evidencia5.png
        │   ├── 06-Evidencia6.png
        │   ├── 07-Evidencia7.png
        │   ├── 08-RetoFinal.png
            └── README.md
        └── practica-04/
        │
        ├── evidencias/
        │   ├── 01-repositorio.jpeg
        │   ├── 02-documentacion_python.png
        │   ├── 03-recurso_tutorial_python.png
        │   ├── 04-recurso_biblioteca_pyhton.png
        │   ├── 05-documentacion_gns3.png
        │   ├── 06-recurso_documentacion_netmiko.png
        │   ├── 07-recurso-repositorio_netmiko.png
        ├── comunidades-colaboracion.md
        ├── recursos-python.md
        ├── recursos-redes.md
        └── README.md        
        └── practica-05/
        │
        ├── evidencias/
        │   ├── 01-topologia.png
        │   ├── 02-direccion_nac.png
        │   ├── 03-conectividad_r1.png
        │   ├── 04-acceso_telnet.png
        │   ├── 05-verificacion_loopback_r1.png
        │   ├── 06-verificacion_loopback_nac.png
        │   ├── 07-verificacion_ospf_nac.png
        │   ├── 08-verificacion_ospf_r1.png
        └── practica-06/
        ├── evidencias/
        │        ├── topologia1/
        │        │   ├── 01-topologia-02.png
        │        │   ├── 02-configuracion-r1.png
        │        │   ├── 03-configuracion-r2.png
        │        ├── topologia2/
        │        │   ├── 01-topologia-02.png
        │        │   ├── 02-configuracion-r1.png
        │        │   ├── 03-configuracion-r2.png
        │        ├── topologia3/
        │        │   ├── 01-topologia-02.png
        │        │   ├── 02-configuracion-r1.png
        │        │   ├── 03-configuracion-r2.png
        │   
        └── README.md        


Problemas encontrados y soluciones
La mayoría de de los programas presentaron problemas para abrirse en el equipo de trabajo. 
Esto se debia a los permisos de firewall que estaban siendo administrados por el programa de antivirus.
Para descargar VM Workstation debes hacerte una cuenta en Broadcom. Nuestra recomendación es que se utilice un correo personal, ya sea hotmail, gmail u outlook. Ya que existe la posibilidad de que al momento de utilizar un correo empresarial o institucional la cuenta quede bloqueada o que el acceso no funcione.

Conclusiones
Durante esta práctica, el equipo instaló y configuró herramientas fundamentales para la automatización de redes, como Python, Visual Studio Code, Git, GitHub, Postman, OpenConnect, Docker, GNS3, GNS3 VM y VMware Workstation, verificando su correcto funcionamiento y preparación para futuras prácticas. Durante el proceso se presentaron algunas dificultades relacionadas con la configuración del intérprete de Python, la activación del entorno virtual y la integración de GNS3 con VMware; sin embargo, estos problemas fueron resueltos mediante la revisión de configuraciones, la validación de versiones compatibles y el seguimiento de la documentación correspondiente. 
Asimismo, comprendimos que todas las herramientas están estrechamente relacionadas, ya que Python y VS Code permiten desarrollar scripts, Git y GitHub facilitan el control de versiones y el trabajo colaborativo, Postman ayuda a probar APIs, Docker permite ejecutar servicios en contenedores y GNS3 junto con VMware proporcionan un entorno virtual para la simulación de redes. La correcta preparación del entorno de trabajo es esencial porque garantiza compatibilidad, organización y estabilidad durante el desarrollo, reduce errores y permite crear soluciones de automatización de manera más eficiente y segura.

Avance del proyecto integrador

Práctica 1
Preparación de la estación de automatización de redes.
Estado: Completada.

Práctica 2
Construcción de la red simulada en GNS3.
Estado: 

Infraestructura construida:
- Topología básica PC-Switch-PC.
- Topología con dos routers y un switch multicapa.
- Direccionamiento IP.
- Conectividad entre dispositivos.
- Protocolo OSPF.
- Verificación de tablas 

Práctica 3
Primer programa de Python para representar informacion de dispositivos
Estado: Completada

Resultados obtenidos
- Implementación de estructuras de datos para almacenar información de red.
- Uso de funciones para modularizar el código.
- Aplicación de ciclos y condiciones para el procesamiento de datos.
- Visualización organizada de los dispositivos registrados.
- Integración de un sistema básico de búsqueda de dispositivos.

Práctica 4
Exploración de comunidades, documentación y recursos de colaboración.
Estado: Completada.

Durante esta práctica se identificaron y analizaron diferentes recursos de documentación y comunidades relacionados con Python, GNS3 y la automatización de redes.
Se organizó la información obtenida en una base de conocimiento dentro del repositorio, con el propósito de facilitar la consulta y reutilización de recursos durante las siguientes etapas del proyecto integrador.

Próximo paso:
Continuar con el desarrollo de programas en Python y utilizar los recursos técnicos investigados para resolver problemas durante su implementación.

Practica 5
Mi primer Script
Estado: Completada.

Se creara una topología de red en GNS3 y se configurara un script de automatización utilizando Python para aplicar configuraciones vía Telnet a un router. Esta práctica da continuidad al proyecto integrador “Sistema de automatización y gestión de infraestructura de red”: parte de la topología construida en prácticas previas, aprovecha los conocimientos de Python y los recursos investigados, y agrega la primera interacción automatizada con un dispositivo. Los pasos numerados y las imágenes del procedimiento se presentan más adelante en este documento.

En las prácticas 1 a 4 se preparó el entorno de trabajo, se construyó una infraestructura simulada en GNS3, se representó información de dispositivos con Python y se exploraron recursos técnicos. En esta Práctica 5, el programa comenzará a interactuar con un router de laboratorio para enviar configuraciones y comprobar sus resultados.

Practica 6
Más scripts en Python para la automatización de redes.
Estado: Completada.

Desarrollar scripts en Python que permitan automatizar tareas de configuración y consulta de dispositivos de red mediante conexiones Telnet. Se busca facilitar la administración de routers, reducir la intervención manual y comprobar el funcionamiento de las configuraciones realizadas en diferentes topologías utilizando GNS3.

Practica 7-8
Gestión de datos, API REST y pruebas unitarias
Estado: Completada.

En esta práctica se realizó la gestión y organización de datos de los dispositivos de red pertenecientes a cinco topologías desarrolladas en GNS3. Se creó un archivo JSON para almacenar la información de los dispositivos y se desarrollaron funciones en Python para cargar, buscar y validar los registros.

También se representó la información de un dispositivo en los formatos JSON, YAML y XML, comparando sus características y ventajas. Además, se diseñó una API REST con los métodos GET, POST, PUT y DELETE para administrar los dispositivos.

Finalmente, se implementaron ocho pruebas unitarias utilizando la biblioteca `unittest`, las cuales se ejecutaron correctamente. Con estas actividades se reforzaron los conocimientos sobre gestión de datos, intercambio de información, diseño de API y validación de código en Python.