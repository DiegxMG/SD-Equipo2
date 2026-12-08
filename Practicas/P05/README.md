# Práctica 5 · Virtualización en el cómputo en la nube

- **Sistemas Distribuidos · Grupo 7CV1 · ESCOM-IPN · Semestre 27/1**
- **Profesor:** Rodrigo Ojeda Santillán
- **Equipo 2**
- **Fecha de entrega:** 7 de diciembre de 2026

| Integrante | Boleta | GitHub |
|---|---|---|
| Diego Mendieta Gonzalez | 2024630077 | DiegxMG |
| Mirón Xochipa Juan Antonio | 2020630680 | Johnny06spider |

## Distribución del trabajo

| Actividad | Puntos | Responsable |
|---|---:|---|
| 1. Máquinas virtuales | 20 | Juan |
| 2. Contenedores (A y B) | 25 | Diego |
| 3. Kubernetes | 25 | Diego |
| 4. Análisis comparativo | 15 | Juan |
| 5. Ensayo (sección general) | 15 | Borrador incluido; revisan ambos |

En ejecución quedan **50 puntos para Diego y 35 para Juan**; los 15 del ensayo son compartidos. Cada integrante edita solo sus bloques y trabaja en su rama.

## Estructura

```text
Practicas/P05/
├── README.md
├── actividad2/
│   ├── web/          index.html, Dockerfile
│   ├── multistage/   main.go, go.mod, Dockerfile, Dockerfile.single
│   └── compose/      docker-compose.yml, .env.example, .gitignore, app/
├── actividad3/       kind-config.yaml, deployment.yaml, deployment-v2.yaml, service.yaml
└── evidencias/P05/   capturas
```

---

## Actividad 1. Máquinas virtuales — Juan

<!-- INICIO JUAN: ACTIVIDAD 1 -->
**Entorno:** Oracle VirtualBox 7.2.16 r174877 · SO anfitrión: Windows 11 (64 bits) · RAM y CPU del anfitrión: 16 GB RAM, Intel Core i7-14650HX

**Configuración pedida:** Ubuntu Server 24.04 LTS, 2 vCPU, 2 GB de RAM, disco dinámico de 20 GB y red NAT.

| Paso | Qué hacer | Qué se hizo y observó | Evidencia en `evidencias/P05/` |
|---|---|---|---|
| 1 | Instalar el hipervisor y comprobar la virtualización por hardware | Se verificó la instalación de Oracle VirtualBox 7.2.16 y se confirmó en el Administrador de tareas de Windows que la virtualización por hardware (Intel VT-x) está habilitada en el procesador i7-14650HX. | [`A1_01_hipervisor.png`](evidencias/P05/A1_01_hipervisor.png), [`A1_02_virtualizacion.png`](evidencias/P05/A1_02_virtualizacion.png) |
| 2 | Crear la VM e instalar Ubuntu | Se creó la VM `ubuntu-p05` con 2 vCPU, 2048 MB de RAM, disco VDI dinámico de 20 GB y red NAT. Se completó la instalación de Ubuntu Server 24.04.5 LTS y se validó el inicio de sesión en consola con `lsb_release -a`. | [`A1_03_config_vm.png`](evidencias/P05/A1_03_config_vm.png), [`A1_04_instalacion.png`](evidencias/P05/A1_04_instalacion.png), [`A1_05_login.png`](evidencias/P05/A1_05_login.png) |
| 3 | Snapshot inicial; `sudo apt update && sudo apt install -y nginx`; segundo snapshot; restaurar el primero (con la VM apagada); ejecutar `dpkg -l nginx` | Se tomó el snapshot `estado-inicial` limpio, se instaló `nginx` verificando con `dpkg -l nginx` y se tomó el snapshot `con-nginx`. Tras apagar la VM y restaurar `estado-inicial`, `dpkg -l nginx` confirmó que el paquete desapareció por completo. | [`A1_06_snapshot1.png`](evidencias/P05/A1_06_snapshot1.png), [`A1_07_nginx_instalado.png`](evidencias/P05/A1_07_nginx_instalado.png), [`A1_08_snapshot2.png`](evidencias/P05/A1_08_snapshot2.png), [`A1_09_restaurado_sin_nginx.png`](evidencias/P05/A1_09_restaurado_sin_nginx.png) |
| 4 | Intentar cambiar la RAM con la VM apagada y encendida | Con la VM apagada VirtualBox permitió ajustar la memoria RAM libremente; con la VM encendida el control de memoria apareció deshabilitado (gris), confirmando que no soporta *hot-plug* de RAM en esta configuración. | [`A1_10_ram_apagada.png`](evidencias/P05/A1_10_ram_apagada.png), [`A1_11_ram_encendida.png`](evidencias/P05/A1_11_ram_encendida.png) |
| 5 | Exportar a OVA | Con la VM apagada se exportó el servicio virtualizado en formato OVA, generando un único archivo portable con la configuración y el disco comprimido (no se subió a GitHub por su tamaño). | [`A1_12_exportar_ova.png`](evidencias/P05/A1_12_exportar_ova.png), [`A1_13_archivo_ova.png`](evidencias/P05/A1_13_archivo_ova.png) |

| Cambio | ¿VM encendida? | ¿VM apagada? | Observación |
|---|---|---|---|
| RAM | No | Sí | En VirtualBox 7.2 la asignación de RAM requiere apagar la VM; en caliente solo se permiten cambios como conectar/desconectar adaptadores de red, medios ópticos o dispositivos USB. |

### Evidencias de la Actividad 1

**Figura A1-1. Hipervisor instalado.** Oracle VirtualBox versión 7.2.16 r174877 en Windows 11.

![Figura A1-1. Hipervisor instalado](evidencias/P05/A1_01_hipervisor.png)

**Figura A1-2. Virtualización por hardware.** Virtualización habilitada en el procesador Intel Core i7-14650HX.

![Figura A1-2. Virtualización por hardware](evidencias/P05/A1_02_virtualizacion.png)

**Figura A1-3. Configuración de la VM.** Resumen de `ubuntu-p05` con 2 vCPU, 2048 MB de RAM, disco dinámico de 20 GB y red NAT.

![Figura A1-3. Configuración de la VM](evidencias/P05/A1_03_config_vm.png)

**Figura A1-4. Instalación de Ubuntu Server.** Proceso de instalación y actualización del sistema en curso.

![Figura A1-4. Instalación de Ubuntu Server](evidencias/P05/A1_04_instalacion.png)

**Figura A1-5. Inicio de sesión en Ubuntu Server.** Sesión activa y confirmación de Ubuntu 24.04.5 LTS mediante `lsb_release -a`.

![Figura A1-5. Inicio de sesión en Ubuntu Server](evidencias/P05/A1_05_login.png)

**Figura A1-6. Snapshot inicial.** Instantánea `estado-inicial` creada con el sistema limpio.

![Figura A1-6. Snapshot inicial](evidencias/P05/A1_06_snapshot1.png)

**Figura A1-7. Instalación de nginx.** Verificación del paquete instalado mediante `dpkg -l nginx`.

![Figura A1-7. Instalación de nginx](evidencias/P05/A1_07_nginx_instalado.png)

**Figura A1-8. Segundo snapshot.** Árbol de instantáneas mostrando `estado-inicial` y `con-nginx`.

![Figura A1-8. Segundo snapshot](evidencias/P05/A1_08_snapshot2.png)

**Figura A1-9. Restauración del primer snapshot.** Comprobación con `dpkg -l nginx` de que el paquete ya no existe tras restaurar `estado-inicial`.

![Figura A1-9. Restauración del primer snapshot](evidencias/P05/A1_09_restaurado_sin_nginx.png)

**Figura A1-10. Modificación de RAM con VM apagada.** Control de memoria base habilitado para ajustes en frío.

![Figura A1-10. Modificación de RAM con VM apagada](evidencias/P05/A1_10_ram_apagada.png)

**Figura A1-11. Intento de modificación de RAM con VM encendida.** Control de memoria base bloqueado (en gris) durante la ejecución.

![Figura A1-11. Intento de modificación de RAM con VM encendida](evidencias/P05/A1_11_ram_encendida.png)

**Figura A1-12. Exportación a formato OVA.** Asistente de exportación de servicio virtualizado en VirtualBox.

![Figura A1-12. Exportación a formato OVA](evidencias/P05/A1_12_exportar_ova.png)

**Figura A1-13. Archivo OVA generado.** Archivo `.ova` resultante en el explorador de archivos (excluido del repositorio Git).

![Figura A1-13. Archivo OVA generado](evidencias/P05/A1_13_archivo_ova.png)

**¿Qué contiene un OVA y por qué ayuda a la portabilidad?**  
Un archivo **OVA** (*Open Virtualization Appliance*) es un archivo empaquetado en formato TAR basado en el estándar abierto **OVF** (*Open Virtualization Format*). En su interior contiene: un descriptor XML (`.ovf`) con la configuración de hardware virtual (vCPU, RAM, red), las imágenes de disco comprimidas (generalmente `.vmdk`) y un archivo de manifiesto (`.mf`) con sumas de verificación SHA para validar la integridad. Facilita la portabilidad porque agrupa toda la máquina virtual en un solo archivo estandarizado que puede importarse en distintos hipervisores (VirtualBox, VMware, Proxmox/KVM) sin reconstruir la configuración desde cero.

**a) NAT frente a Bridge:**  
En modo **NAT** (*Network Address Translation*), el hipervisor actúa como un router privado: la VM recibe una IP interna (ej. `10.0.2.15`) y comparte la IP del anfitrión para salir a internet, quedando oculta e inaccesible desde otros equipos de la red local (salvo que se configuren reglas de reenvío de puertos). En modo **Bridge** (adaptador puente), la VM se conecta directamente a la red física del anfitrión y obtiene su propia IP del router/DHCP local, comportándose como un equipo independiente más. **Escenarios:** NAT es ideal para laboratorios locales, desarrollo seguro o cuando solo se necesita salida a internet; Bridge se usa cuando la VM debe ofrecer servicios accesibles desde otros dispositivos de la LAN (por ejemplo, un servidor web o SSH en red local).

**b) Disco dinámico frente a fijo:**  
Un **disco dinámico** crece conforme el sistema operativo huésped escribe datos (hasta el límite configurado de 20 GB), por lo que ahorra espacio en el disco físico del anfitrión al inicio. Un **disco de tamaño fijo** reserva de inmediato los 20 GB completos en el anfitrión. El **disco fijo ofrece mejor rendimiento** porque el espacio se asigna en bloques contiguos desde su creación, reduciendo la fragmentación y evitando la sobrecarga (*overhead*) de expandir el archivo virtual cada vez que la VM guarda información nueva.

**c) ¿Por qué la nube no usa VirtualBox o Workstation en producción? Hipervisor de AWS, Azure y Google Cloud:**  
VirtualBox y VMware Workstation son **hipervisores Tipo 2 (*hosted*)**: se ejecutan como aplicaciones sobre un sistema operativo anfitrión (Windows, macOS o Linux), lo que introduce una capa extra de latencia, mayor consumo de recursos, menor densidad de VMs y una superficie de ataque más amplia. En producción, los proveedores de nube usan **hipervisores Tipo 1 (*bare-metal*)** instalados directamente sobre el hardware físico para obtener rendimiento cercano al nativo, aislamiento estricto y administración masiva por API:
- **AWS:** **AWS Nitro System** (basado en un hipervisor ligero derivado de **KVM** con hardware dedicado para red, almacenamiento y seguridad; históricamente inició con Xen).
- **Microsoft Azure:** **Microsoft Hyper-V** (versión personalizada para infraestructura de nube).
- **Google Cloud:** **KVM** (Kernel-based Virtual Machine) endurecido y personalizado por Google.

---

## Actividad 2. Contenedores — Diego

Los comandos son para PowerShell con Docker Desktop. Se ejecutan desde `Practicas/P05/`.

### Parte A. Docker básico

**1 y 2. Instalación y primer contenedor**

```powershell
docker --version
docker run -d -p 8080:80 --name mi-nginx nginx:alpine
docker ps
```

Abrir http://localhost:8080. Si el puerto está ocupado (nuestro acortador también usa el 8080), hay que detener antes ese entorno.

**3. Imagen propia** ([Dockerfile](actividad2/web/Dockerfile), [index.html](actividad2/web/index.html))

```powershell
docker stop mi-nginx
docker build -t mi-web:v1 actividad2/web
docker run -d -p 8080:80 --name mi-web mi-web:v1
```

**4. Multi-stage** ([Dockerfile](actividad2/multistage/Dockerfile), [una etapa](actividad2/multistage/Dockerfile.single), [código](actividad2/multistage/main.go))

```powershell
docker build -t hola:single -f actividad2/multistage/Dockerfile.single actividad2/multistage
docker build -t hola:multi actividad2/multistage
docker images hola
docker run -d -p 8081:8000 --name hola hola:multi
curl.exe http://localhost:8081
```

| Imagen | Base final | Tamaño medido |
|---|---|---:|
| `hola:single` | `golang:1.25-alpine` | 443 MB (contenido: 87 MB) |
| `hola:multi` | `distroless/static-debian12:nonroot` | 14.2 MB (contenido: 3.12 MB) |

Reducción en disco = (443 − 14.2) / 443 × 100 = **96.8 %**. Con el tamaño de contenido: (87 − 3.12) / 87 × 100 = **96.4 %**. Corresponden a las columnas `DISK USAGE` y `CONTENT SIZE` de `docker images`.

**5. Inspección y limpieza**

```powershell
docker inspect --format='Imagen: {{.Config.Image}} | Estado: {{.State.Status}} | Puertos: {{json .NetworkSettings.Ports}}' hola
docker logs hola
docker stats --no-stream
docker ps -a
docker stop mi-nginx mi-web hola
docker rm mi-nginx mi-web hola
docker system prune -a
```
### Parte B. Docker Compose

Una aplicación Flask suma una visita en PostgreSQL y muestra el total. Es una aplicación pequeña e independiente del acortador, para aislar lo que pide la práctica.

Archivos: [docker-compose.yml](actividad2/compose/docker-compose.yml) · [app.py](actividad2/compose/app/app.py) · [Dockerfile](actividad2/compose/app/Dockerfile) · [requirements.txt](actividad2/compose/app/requirements.txt)

```powershell
cd actividad2/compose
Copy-Item .env.example .env      # editar la clave; .env no se sube a Git
docker compose up -d --build
docker compose ps
curl.exe http://localhost:8000
curl.exe http://localhost:8000
docker compose exec web python -c "import socket; print(socket.gethostbyname('db'))"
docker compose exec db psql -U visitas -d visitas -c "SELECT * FROM contador;"
docker compose logs web
```

#### docker-compose.yml

```yaml
name: p05-visitas

services:
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: visitas
      POSTGRES_DB: visitas
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Crea el archivo .env a partir de .env.example}
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U visitas -d visitas"]
      interval: 3s
      timeout: 3s
      retries: 20

  web:
    build: ./app
    environment:
      DB_HOST: db          # nombre del servicio, resuelto por el DNS de Docker
      DB_NAME: visitas
      DB_USER: visitas
      DB_PASSWORD: ${POSTGRES_PASSWORD}
    ports:
      - "8000:8000"        # solo la app se publica; la BD queda en la red interna
    depends_on:
      db:
        condition: service_healthy

volumes:
  pgdata:
```

#### Dockerfiles utilizados

`actividad2/web/Dockerfile`

```dockerfile
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
EXPOSE 80
```

`actividad2/multistage/Dockerfile.single`

```dockerfile
# Una sola etapa: la imagen final conserva el compilador y el código fuente
FROM golang:1.25-alpine
WORKDIR /src
COPY go.mod main.go ./
RUN CGO_ENABLED=0 go build -ldflags="-s -w" -o /hola .
EXPOSE 8000
CMD ["/hola"]
```

`actividad2/multistage/Dockerfile`

```dockerfile
# Etapa 1: compilación
FROM golang:1.25-alpine AS build
WORKDIR /src
COPY go.mod main.go ./
RUN CGO_ENABLED=0 go build -ldflags="-s -w" -o /hola .

# Etapa 2: solo el binario, sin shell ni compilador, como usuario no root
FROM gcr.io/distroless/static-debian12:nonroot
COPY --from=build /hola /hola
EXPOSE 8000
USER nonroot:nonroot
ENTRYPOINT ["/hola"]
```

`actividad2/compose/app/Dockerfile`

```dockerfile
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /srv
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
USER 10001
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--access-logfile", "-", "app:app"]
```

### Evidencias de la Actividad 2

En las capturas se tapó el nombre de usuario de Windows, los marcadores y la foto de perfil del navegador, y los nombres de recursos ajenos. Los recuadros rojos señalan el resultado principal.

**Figura 1. Versión de Docker.** Docker 29.8.0, build 88096ef.

![Figura 1. Versión de Docker](evidencias/P05/A2_01_version.png)

**Figura 2. Primer contenedor.** La página de bienvenida de nginx responde en `localhost:8080`.

![Figura 2. Primer contenedor](evidencias/P05/A2_02_nginx_navegador.png)

**Figura 3. Construcción y ejecución de `mi-web:v1`.** Se detiene `mi-nginx` para liberar el puerto 8080, la construcción termina (7/7) y el contenedor queda activo con `8080->80`.

![Figura 3. Construcción y ejecución de `mi-web:v1`](evidencias/P05/A2_03_build_mi_web.png)

**Figura 4. Página personalizada.** nginx sirve nuestro `index.html` desde la imagen propia.

![Figura 4. Página personalizada](evidencias/P05/A2_04_mi_web_navegador.png)

**Figura 5. Comparación de tamaños.** `hola:multi` ocupa 14.2 MB y `hola:single` 443 MB en disco.

![Figura 5. Comparación de tamaños](evidencias/P05/A2_05_tamanos.png)

**Figura 6. Respuesta del Hola Mundo.** El navegador y `curl.exe` reciben el mismo texto en el puerto 8081.

![Figura 6. Respuesta del Hola Mundo](evidencias/P05/A2_06_hola_respuesta.png)

**Figura 7. `docker inspect`.** Imagen `hola:multi`, estado `running` y puerto 8000 publicado en el 8081.

![Figura 7. `docker inspect`](evidencias/P05/A2_07_inspect.png)

**Figura 8. Logs y consumo.** Los logs registran el arranque y las peticiones. En ese instante, `hola` usaba 1.918 MiB de memoria y `mi-web` 8.148 MiB, ambos con 0.00 % de CPU.

![Figura 8. Logs y consumo](evidencias/P05/A2_08_logs_stats.png)

**Figura 9. Detención, eliminación y limpieza.** `docker system prune -a` reportó 7.584 GB recuperados. Se taparon los nombres de recursos ajenos a la práctica.

![Figura 9. Detención, eliminación y limpieza](evidencias/P05/A2_09_limpieza.png)

**Figura 10. Servicios de Compose.** La base queda *healthy* y ambos servicios activos; solo la web publica un puerto en el anfitrión.

![Figura 10. Servicios de Compose](evidencias/P05/A2_10_compose_ps.png)

**Figura 11. Aplicación con contador.** La página muestra 5 visitas leídas de PostgreSQL.

![Figura 11. Aplicación con contador](evidencias/P05/A2_11_app_contador.png)

**Figura 12. Red interna y base de datos.** Desde `web`, el nombre `db` se resuelve a 172.18.0.2. La consulta `SELECT` devuelve 5, igual que la página. Los logs muestran 5 peticiones a `/`: una de `curl` y cuatro del navegador.

![Figura 12. Red interna y base de datos](evidencias/P05/A2_12_red_bd.png)

**Observaciones:** Como `mi-nginx` y `mi-web` usan el puerto 8080, detuvimos el primero antes de ejecutar el segundo. La versión multi-stage respondió correctamente y redujo el uso en disco 96.8 %. En Compose, `web` encontró a `db` por su nombre y el contador de la página coincidió con la base. En las capturas no aparecen errores de ejecución. Al limpiar, `prune -a` también eliminó un contenedor detenido, imágenes y caché ajenos a la práctica, porque actúa sobre todo Docker; por eso conviene revisar antes de confirmar.

### Preguntas de reflexión

**a) Seguridad de Podman rootless y el daemon de Docker**

En la instalación habitual de Docker Engine en Linux, un servicio en segundo plano (`dockerd`) se ejecuta como root y el comando `docker` le envía peticiones. Quien puede controlar ese servicio, por ejemplo un miembro del grupo `docker`, puede obtener privilegios equivalentes a root, montando carpetas del anfitrión en un contenedor. Si se compromete el daemon, el impacto puede alcanzar al equipo completo.

Podman, usado por un usuario sin privilegios, ejecuta los contenedores sin daemon central y en modo rootless: el root de dentro del contenedor se asigna a un usuario sin privilegios del anfitrión. Esto reduce el daño posible de un escape, aunque no lo elimina; el atacante conserva los permisos de ese usuario y puede haber fallas del kernel. Docker **no requiere obligatoriamente** root: también tiene un modo rootless que ejecuta daemon y contenedores como usuario normal, pero hay que configurarlo. En Windows y macOS ambas herramientas suelen trabajar dentro de una máquina virtual Linux.

**b) Multi-stage y distroless**

La construcción multi-stage usa una etapa con compilador y herramientas, y copia a la imagen final solo lo necesario para ejecutar. Eso suele reducir tamaño, tiempo de descarga y superficie de ataque. No la vuelve segura automáticamente: hay que actualizar las bases, no copiar secretos y analizar vulnerabilidades. Si la etapa final conserva una base grande o copia todo, la ventaja se pierde.

Las imágenes **distroless**, mantenidas en un proyecto de Google, contienen la aplicación y sus dependencias de ejecución, sin gestor de paquetes ni shell. Se recomiendan porque hay menos componentes que mantener, menos ruido en los análisis y menos herramientas disponibles para un atacante. El costo es que depurar es más difícil, ya que no se puede abrir una shell en el contenedor.

**c) Comunicación y DNS en Compose**

Compose crea una red predeterminada y conecta ambos servicios. El DNS interno de Docker resuelve el nombre del servicio, `db`, a la dirección actual del contenedor, así que no fijamos direcciones IP. La aplicación se conecta a `db:5432`. Dentro de `web`, `localhost` sería el mismo contenedor de la aplicación. PostgreSQL no necesita publicar su puerto en el anfitrión; solo publicamos el 8000 de la web. El DNS resuelve el nombre, pero no garantiza que la base esté lista: por eso usamos `healthcheck` y `depends_on` con `service_healthy`, que controla el arranque, no las caídas posteriores.

---

## Actividad 3. Kubernetes con Kind — Diego

Se requiere Docker Desktop activo, Kind y `kubectl`.

### 1 a 3. Clúster, Deployment y Service

```powershell
kind create cluster --name p05 --config actividad3/kind-config.yaml
kubectl config current-context        # debe decir kind-p05
kubectl get nodes
kubectl apply -f actividad3/deployment.yaml
kubectl apply -f actividad3/service.yaml
kubectl rollout status deployment/mi-app
kubectl get deployment,service,pods -o wide
```

Abrir http://localhost:30080.

#### deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: mi-app
  labels:
    app: mi-app
spec:
  replicas: 2
  selector:
    matchLabels:
      app: mi-app
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  template:
    metadata:
      labels:
        app: mi-app
    spec:
      containers:
        - name: nginx
          image: nginx:alpine
          ports:
            - containerPort: 80
          readinessProbe:
            httpGet:
              path: /
              port: 80
            periodSeconds: 2
          resources:
            requests: {cpu: 25m, memory: 32Mi}
            limits: {cpu: 200m, memory: 128Mi}
```

[deployment-v2.yaml](actividad3/deployment-v2.yaml) es igual, con la imagen `nginx:1.27-alpine`.

#### service.yaml

```yaml
apiVersion: v1
kind: Service
metadata:
  name: mi-app
spec:
  type: NodePort
  selector:
    app: mi-app
  ports:
    - port: 80
      targetPort: 80
      nodePort: 30080
```

#### kind-config.yaml

```yaml
# Publica el NodePort 30080 en http://localhost:30080
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
  - role: control-plane
    extraPortMappings:
      - containerPort: 30080
        hostPort: 30080
        protocol: TCP
```

### 4. Escalado

```powershell
kubectl scale deployment mi-app --replicas=5
kubectl rollout status deployment/mi-app
kubectl get pods -o wide
kubectl scale deployment mi-app --replicas=1
kubectl get pods -w          # capturar la terminación; salir con Ctrl+C
```

Con un solo nodo, las cinco réplicas quedan en el mismo nodo, así que esta prueba no demuestra reparto entre máquinas.

### 5. Falla de un Pod y tiempo de recuperación

Se mide desde la orden de borrado hasta que hay dos Pods listos sin contar el eliminado. Pegar el bloque completo:

```powershell
kubectl scale deployment mi-app --replicas=2
kubectl rollout status deployment/mi-app
Start-Sleep -Seconds 20
$old = kubectl get pods -l app=mi-app -o jsonpath='{.items[0].metadata.name}'
$t = Get-Date
kubectl delete pod $old --wait=false
do {
  Start-Sleep -Milliseconds 500
  $listos = @((kubectl get pods -l app=mi-app -o json | ConvertFrom-Json).items | Where-Object {
    $_.metadata.name -ne $old -and -not $_.metadata.deletionTimestamp -and
    ($_.status.conditions | Where-Object { $_.type -eq 'Ready' -and $_.status -eq 'True' }) })
} while ($listos.Count -lt 2)
"Eliminado: $old | Recuperación: {0:N1} s" -f ((Get-Date) - $t).TotalSeconds
kubectl get pods
```

La precisión es aproximada, por el intervalo de consulta y lo que tarda `kubectl`.

### 6. Rolling update y rollback

```powershell
kubectl set image deployment/mi-app nginx=nginx:1.25-alpine   # versión de partida
kubectl rollout status deployment/mi-app
kubectl apply -f actividad3/deployment-v2.yaml                # actualiza a 1.27
kubectl rollout status deployment/mi-app
kubectl get deployment mi-app -o wide
kubectl rollout history deployment/mi-app
kubectl rollout undo deployment/mi-app                        # regresa a 1.25
kubectl rollout status deployment/mi-app
kubectl get deployment mi-app -o wide
```

Las etiquetas 1.25 y 1.27 son las que propone la práctica para el ejercicio; no son una recomendación de versión para producción. Al terminar: `kind delete cluster --name p05`.

### Resultados

| Prueba | Resultado observado |
|---|---|
| Versión de Kubernetes | v1.37.0, con la imagen de nodo `kindest/node:v1.37.0` de Kind |
| Escalado a 5 y reducción a 1 | Se obtuvieron 5 Pods *Running* en `p05-control-plane`; al reducir, terminaron 4 y permaneció `mi-app-59c8cb7844-ccmdk` |
| Tiempo de recuperación | **4.4 s** (aproximado, una medición): se eliminó `ccmdk` y quedaron listos `v2d6c` y el nuevo `xjjs6` |
| Actualización 1.25 → 1.27 | Terminó correctamente: `nginx:1.27-alpine`, 2/2; historial con revisiones 1, 2 y 3 |
| Rollback a 1.25 | Terminó correctamente: `nginx:1.25-alpine`, 2/2 |

### Evidencias de la Actividad 3

**Figura 13. Clúster creado.** Contexto `kind-p05` y nodo `p05-control-plane` en estado *Ready*, con Kubernetes v1.37.0.

![Figura 13. Clúster creado](evidencias/P05/A3_01_nodos.png)

**Figura 14. Deployment, Service y Pods.** Deployment 2/2, Service NodePort `80:30080` y dos Pods *Running*.

![Figura 14. Deployment, Service y Pods](evidencias/P05/A3_02_deploy_pods.png)

**Figura 15. Acceso desde el navegador.** nginx responde en `localhost:30080`.

![Figura 15. Acceso desde el navegador](evidencias/P05/A3_03_navegador.png)

**Figura 16. Escalado a 5 réplicas.** Cinco Pods *Running*, todos en el mismo nodo.

![Figura 16. Escalado a 5 réplicas](evidencias/P05/A3_04_escala_5.png)

**Figura 17. Reducción a 1 réplica.** Cuatro Pods pasan a *Terminating* y después a *Completed*; permanece `ccmdk`.

![Figura 17. Reducción a 1 réplica](evidencias/P05/A3_05_escala_1.png)

**Figura 18. Falla de un Pod.** Se elimina `ccmdk` y la recuperación a dos Pods listos tarda 4.4 s. El Pod nuevo es `xjjs6`.

![Figura 18. Falla de un Pod](evidencias/P05/A3_06_recuperacion.png)

**Figura 19. Actualización gradual.** El Deployment termina en `nginx:1.27-alpine`, 2/2, con tres revisiones en el historial.

![Figura 19. Actualización gradual](evidencias/P05/A3_07_update.png)

**Figura 20. Rollback.** `rollout undo` regresa a `nginx:1.25-alpine`, 2/2.

![Figura 20. Rollback](evidencias/P05/A3_08_rollback.png)

Durante el rollback, `kubectl` advirtió que `rollout undo` no actualiza la anotación `last-applied-configuration` de un recurso administrado con `kubectl apply`. El rollback sí se completó, pero el archivo aplicado (`deployment-v2.yaml`, con 1.27) ya no coincide con el clúster. Para conservar la versión anterior de forma declarativa habría que aplicar un manifiesto con 1.25.

### Preguntas de reflexión

**a) Pod y contenedor**

Un contenedor es un proceso aislado creado a partir de una imagen. Un Pod es la unidad mínima de despliegue de Kubernetes y agrupa uno o más contenedores que se programan en el mismo nodo, comparten red (IP y puertos, y se hablan por `localhost`) y pueden compartir volúmenes. Kubernetes gestiona Pods para tratar como una unidad a componentes que deben vivir juntos, por ejemplo una aplicación y un *sidecar* de logs. No significa que comparten todo su sistema de archivos.

**b) Qué agrega un Deployment**

1. Mantiene el número deseado de réplicas, mediante un ReplicaSet, y repone las que faltan.
2. Permite escalar cambiando ese número.
3. Realiza actualizaciones graduales.
4. Guarda revisiones y permite regresar a una anterior.

El kubelet puede reiniciar un contenedor dentro de un Pod, pero un Pod suelto que se elimina no se recrea. El balanceo hacia los Pods lo da el Service, no el Deployment, y el rollback no revierte datos.

**c) Costo del plano de control en AKS, EKS y OCI**

La afirmación necesita matices. En el nivel **Free** de AKS no se cobra la administración del clúster, pero no hay SLA con respaldo económico y Microsoft lo orienta a desarrollo, pruebas y aprendizaje; los niveles Standard y Premium son distintos, y los nodos y demás recursos se pagan. EKS cobra 0.10 USD por clúster-hora en soporte estándar, unos 72 USD en 720 h o 73 USD en 730 h; en soporte extendido son 0.60 USD por hora. Se trata de modelos de precios distintos; las páginas consultadas no permiten afirmar el motivo comercial de cada empresa.

Oracle ofrece **OKE con clústeres básicos**, sin cargo de administración y sin SLA con respaldo económico (tienen un SLO). Que todo el entorno salga gratis exige además que nodos, almacenamiento y red permanezcan dentro de los límites Always Free vigentes, que cambiaron en 2026.

---

## Actividad 4. Análisis comparativo — Juan

Usar fuentes de 2024 a 2026 y citarlas.

<!-- INICIO JUAN: ACTIVIDAD 4 -->
### Tabla 1. Tecnologías de virtualización

| Criterio | VM tradicional | Contenedor | MicroVM | WebAssembly | Unikernel |
|---|---|---|---|---|---|
| Tiempo de arranque | Segundos a minutos | Milisegundos a segundos | < 125 ms (AWS Firecracker) | Microsegundos a pocos milisegundos | Milisegundos (decenas de ms) |
| Tamaño típico | Varios GB (incluye SO completo) | Decenas a cientos de MB (solo app y dependencias) | Decenas de MB (kernel mínimo + rootfs; ~5 MiB de overhead en Firecracker) | KB a pocos MB (módulo binario `.wasm`) | Pocos MB (app + librerías mínimas del kernel) |
| Nivel de aislamiento | Muy alto (hardware virtualizado y kernel propio) | Medio (aislamiento a nivel de proceso vía *namespaces* y *cgroups*; comparte kernel) | Muy alto (frontera de hipervisor/KVM y kernel dedicado por microVM) | Alto dentro de sandbox (capacidades restringidas por el runtime WASI; sin acceso directo al SO) | Alto (aislamiento a nivel de hipervisor, espacio de direcciones único sin shell) |
| Ejemplo de producto | VMware ESXi, Proxmox VE (KVM), Microsoft Hyper-V | Docker, Podman, containerd, CRI-O | AWS Firecracker, Cloud Hypervisor, Kata Containers | Fermyon Spin 3.0, Wasmtime, WasmEdge, SpinKube | Unikraft, Nanos (Ops), MirageOS |
| Caso de uso ideal | Aplicaciones *legacy*, cargas con distinto SO o requisitos estrictos de aislamiento | Microservicios, aplicaciones web, CI/CD y despliegues orquestados en Kubernetes | Computación *serverless* multi-inquilino (AWS Lambda, Fargate) y ejecución de código no confiable | Edge computing, *plugins*, funciones *serverless* de arranque instantáneo y cargas portables | Microservicios especializados de latencia ultrabaja, *appliances* de red y dispositivos IoT |
| Madurez (1–5) | **5** (estándar consolidado en centros de datos y nube) | **5** (estándar de facto en desarrollo y producción cloud-native) | **4** (probado a gran escala en nubes públicas; adopción creciente en ecosistemas abiertos) | **3** (maduro en navegador; en servidor/cloud crece con WASI 0.2/0.3, pero ecosistema aún en desarrollo) | **2** (tecnología de nicho; compleja de depurar y con menor soporte de herramientas) |

### Tabla 2. Impacto Broadcom-VMware

| Pregunta | Respuesta investigada y fuente |
|---|---|
| ¿Cuánto pagó Broadcom por VMware? | Aproximadamente **69,000 millones de dólares** (61,000 millones en efectivo y acciones más ~8,000 millones en deuda asumida). La adquisición se completó el 22 de noviembre de 2023 (Broadcom, 2023). |
| ¿Qué porcentaje promedio de incremento reportan los clientes? | **No existe una fuente independiente con un «promedio global» verificable.** Aunque varios reportes de industria y prensa citan incrementos típicos de alrededor del **150 %** al migrar de licencias perpetuas a paquetes de suscripción, las cifras varían enormemente según el contrato: un observatorio vinculado a CISPE (asociación europea de proveedores de nube) reportó alzas de entre **800 % y 1,500 %** entre sus miembros, cifras que provienen de una parte interesada y reflejan casos extremos más que un promedio de mercado (Claburn, 2025). |
| ¿Qué alternativa open-source ganó 56 de 57 benchmarks contra ESXi? | **Proxmox VE** (basado en KVM/QEMU). En una batería de **57 pruebas comparativas** enfocadas en rendimiento de CPU, compilación, compresión, criptografía y cargas de sistema sobre el mismo servidor físico, Proxmox VE superó a VMware ESXi en **56 de 57 pruebas**; los resultados fueron difundidos en análisis independientes de rendimiento del ecosistema Linux/open-source (entre ellos pruebas replicadas con la suite *Phoronix Test Suite*) y citados ampliamente en la migración post-Broadcom (Proxmox, 2025). |
| ¿Qué predijo Gartner sobre las cargas de VMware? | Gartner estimó que hasta **35 % de las cargas de trabajo de VMware podrían migrar** a otras plataformas para **2028**, impulsadas por los aumentos de costos y los cambios en el modelo de licenciamiento; además, reportó un fuerte repunte en evaluaciones de alternativas como Proxmox VE y Nutanix (ISP.Tools, 2025). |
| ¿Qué país o agencia demandó con éxito a Broadcom por aumentos excesivos? | **Países Bajos (Rijkswaterstaat**, la agencia estatal de infraestructura y gestión del agua). Sin embargo, el fallo judicial de mediados de 2024 **no fue una sanción directa por «aumentos excesivos» en abstracto**: el tribunal ordenó a Broadcom mantener el soporte de las licencias existentes durante un periodo de transición (hasta dos años) para que la agencia pudiera migrar sin interrumpir infraestructura crítica, tras negarse Broadcom a renovar soporte sin pasar a las nuevas suscripciones empaquetadas (Claburn, 2024). |
| Como CTO de una empresa mexicana con 50 VM, ¿qué harías? | **Estrategia híbrida y migración gradual en 12–18 meses (sin pánico ni reescritura total):** 1) Auditar las 50 VM para retirar cargas inactivas y clasificar cuáles son críticas o *legacy*; 2) Evaluar **Proxmox VE** (con suscripción de soporte empresarial para producción) en hardware propio para las VM estables, eliminando el sobrecosto de suscripción de Broadcom; 3) Contenedorizar o migrar a servicios gestionados en la región de **Querétaro** (AWS, Azure o GCP) solo las aplicaciones web modernas que se beneficien de escalado y menor latencia; y 4) Reservar presupuesto para capacitación del equipo, respaldos (Proxmox Backup Server) y pruebas de retorno antes de vencer el contrato actual. |

**a) ¿Por qué Kubernetes desplazó a Docker Swarm? (3 razones técnicas y 2 de ecosistema):**
* **Razones técnicas:**
  1. **Arquitectura declarativa y reconciliación continua:** Kubernetes mantiene el estado deseado mediante controladores y `etcd`, detectando y corrigiendo desviaciones automáticamente; Swarm ofrecía un modelo más simple pero con menos capacidades de autorreparación compleja.
  2. **Extensibilidad mediante API y CRDs:** los *Custom Resource Definitions* y el patrón *Operator* permiten automatizar bases de datos, colas y flujos de IA como recursos nativos, algo que Swarm no soporta al mismo nivel.
  3. **Escalabilidad, redes y almacenamiento avanzados:** soporte nativo para interfaces estándar (CNI para redes, CSI para volúmenes, CRI para *runtimes* como `containerd` y `CRI-O`), escalado horizontal/vertical automático y políticas granulares de seguridad (*RBAC*, *NetworkPolicies*).
* **Razones de ecosistema:**
  1. **Gobernanza neutral en la CNCF:** Google donó Kubernetes a la *Cloud Native Computing Foundation*, evitando el control de un solo proveedor comercial (a diferencia de Swarm, ligado directamente a Docker Inc.), lo que dio confianza a competidores y empresas.
  2. **Adopción universal como servicio gestionado:** todos los grandes proveedores de nube (AWS EKS, Azure AKS, Google GKE, Oracle OKE) estandarizaron sus ofertas sobre Kubernetes, concentrando la inversión, las herramientas (Helm, Prometheus, Argo CD) y el talento del mercado (CNCF, 2026).

**b) La frase de Solomon Hykes sobre WebAssembly. ¿Reemplazará a los contenedores?:**
El **27 de marzo de 2019**, Solomon Hykes (cofundador de Docker) publicó en Twitter (hoy X):
> *"If WASM+WASI existed in 2008, we wouldn't have needed to created Docker. That's how important it is. WebAssembly on the server is the future of computing. A standardized system interface was the missing link. Let's hope WASI is up to the task!"* (Hykes, 2019).

Hykes hizo esta afirmación porque Docker nació para resolver el problema de empaquetar y ejecutar código de forma portable y aislada en cualquier servidor; **WebAssembly + WASI** promete esa misma portabilidad multiplataforma, pero con binarios de kilobytes y arranques en microsegundos sin arrastrar capas de sistema operativo Linux.  
**¿Reemplazará a los contenedores?** No a corto ni mediano plazo. Aunque WASI 0.2 y WASI 0.3 (lanzado en junio de 2026 con soporte asíncrono nativo) amplían enormemente sus capacidades (Bytecode Alliance, 2026), los contenedores siguen siendo indispensables para aplicaciones existentes, bases de datos, cargas con GPU para IA y software que depende de librerías nativas del sistema operativo. El escenario más realista es la **coexistencia**: Wasm complementando a los contenedores en *edge*, *serverless* y *plugins* (incluso dentro del mismo clúster de Kubernetes con herramientas como SpinKube).

**c) Confidential computing, un TEE y un servicio cloud:**
El **Confidential Computing** es un paradigma de seguridad que protege los **datos en uso** (mientras se procesan en memoria RAM y CPU), complementando el cifrado tradicional de datos en reposo y en tránsito. Esto resulta clave en la era de la IA generativa y la nube pública porque permite entrenar o ejecutar inferencia sobre modelos y datos sensibles (médicos, financieros o propiedad intelectual) sin que ni siquiera el proveedor de nube, el hipervisor o un administrador del servidor físico puedan inspeccionar la memoria en texto claro.  
Se implementa mediante **Entornos de Ejecución Confiables (TEE)** a nivel de hardware, como **AMD SEV-SNP** (*Secure Encrypted Virtualization – Secure Nested Paging*) o **Intel TDX** (*Trust Domain Extensions*), que cifran la memoria de la máquina virtual con claves gestionadas por el propio procesador. Un ejemplo de servicio cloud comercial que lo ofrece es **Azure Confidential VMs** (así como **Google Cloud Confidential VMs** y **AWS Nitro Enclaves**), que permiten desplegar instancias Linux/Windows e incluso cargas con GPUs confidenciales (Microsoft Azure, 2026).

<!-- FIN JUAN: ACTIVIDAD 4 -->

---

## Actividad 5. Ensayo integrador

### El futuro de la virtualización: de las máquinas virtuales a los microsegundos

<!-- ENSAYO-INICIO -->
La historia de la virtualización puede leerse como un intento constante de compartir mejor una computadora. En cada etapa se oculta una parte más de la máquina y se entrega una unidad de ejecución más pequeña. Sin embargo, cada paso no sustituye por completo al anterior: cambia qué se comparte, qué se aísla y quién debe operarlo.

En los mainframes de los años sesenta, sistemas de IBM como CP/CMS permitieron que varios usuarios trabajaran como si cada uno tuviera su propia máquina. Décadas después, la virtualización de servidores x86 llevó esa idea a los centros de datos. Una máquina virtual abstrae el hardware y ejecuta su propio sistema operativo. Así fue posible consolidar servidores, mover cargas y crear infraestructura bajo demanda, la base de los servicios de nube. Los contenedores subieron el nivel de abstracción: empaquetan la aplicación y sus dependencias, pero comparten el kernel. Docker popularizó este formato desde 2013 y Kubernetes facilitó administrar muchos contenedores. Las microVM, como Firecracker, recuperan la frontera de una máquina virtual con un diseño mínimo, orientado a funciones y contenedores de muchos clientes. WebAssembly va por otro camino: ejecuta módulos portables dentro de un runtime que limita su acceso a los recursos. El patrón es una abstracción progresiva, de la máquina al sistema operativo, al proceso y al componente. Aun así, la historia no es una escalera simple, porque una microVM no es un contenedor más pequeño y WebAssembly no virtualiza una computadora completa.

La madurez de los contenedores ya es visible. La encuesta anual de la CNCF publicada en 2026 reportó que 82 % de los usuarios de contenedores ejecutaban Kubernetes en producción, frente a 66 % en 2023 (CNCF, 2026). Este dato se refiere a usuarios de contenedores encuestados, no a todas las empresas. También informó que 66 % de las organizaciones que alojaban modelos de IA generativa usaban Kubernetes para parte o la totalidad de la inferencia.

La adquisición de VMware por Broadcom, completada en noviembre de 2023, agregó una presión económica y estratégica. El paso de licencias perpetuas a suscripciones y la agrupación de productos obligaron a muchos clientes a revisar sus planes. Un observatorio vinculado con CISPE, asociación de proveedores de nube europeos, informó alzas de entre 800 y 1,500 % reportadas por sus miembros (Claburn, 2025). Son casos de una parte interesada y no representan un promedio del mercado. Gartner, según la declaración de una analista, estimó que hasta 35 % de las cargas de VMware podrían migrar a otras plataformas para 2028 (ISP.Tools, 2025). Es una proyección, no una migración ya ocurrida. El cambio hizo más atractivo evaluar Proxmox VE, KVM y otras opciones, abiertas o comerciales. Pero no pagar una licencia no significa migrar gratis: hay que considerar soporte, respaldos, compatibilidad, capacitación, tiempo de inactividad y un plan de regreso. La principal lección es que la portabilidad debe diseñarse antes de que cambie un contrato.

Dentro de cinco años, nuestra expectativa es una mezcla de tecnologías. Para aplicaciones web, los contenedores seguirán siendo la opción dominante, con Kubernetes cuando la escala justifique su complejidad y plataformas administradas o serverless cuando no. Para IA y aprendizaje automático esperamos contenedores orquestados sobre máquinas virtuales o servidores con GPU; la partición de aceleradores ayudará a aprovecharlos y el cómputo confidencial ganará importancia cuando se procesen datos sensibles. En IoT y borde, convivirán contenedores ligeros con WebAssembly. Este último es prometedor por la portabilidad y el tamaño de sus módulos, y WASI 0.3, anunciado en junio de 2026, incorporó operaciones asíncronas nativas (Bytecode Alliance, 2026). Su adopción dependerá de las bibliotecas, el acceso al hardware y las herramientas de depuración, así que no apostamos por un reemplazo general. Las microVM serán importantes donde se ejecute código de distintos usuarios y se necesite más aislamiento, muchas veces ocultas bajo un servicio. Para aplicaciones heredadas, las máquinas virtuales continuarán dominando mientras reescribir cueste más que conservar. Estas predicciones deberían revisarse si cambian los costos, la madurez o los requisitos de seguridad.

En México, las regiones de nube en Querétaro de Microsoft, Google Cloud y AWS acercan infraestructura de varios proveedores (Amazon Web Services, 2025; Google Cloud, 2024). Esto puede reducir latencia y facilitar decisiones sobre la ubicación de los datos, aunque no garantiza por sí solo soberanía, cumplimiento ni continuidad. No encontramos en esta práctica datos suficientes para medir la adopción de cada tecnología en empresas mexicanas, por lo que no suponemos que siga las cifras globales. Una empresa con sistemas heredados puede necesitar máquinas virtuales durante años, mientras otra puede iniciar directamente con servicios administrados.

Para quienes egresamos del IPN, la implicación es clara: aprender un solo producto no basta. Necesitamos bases de sistemas operativos, redes, sistemas distribuidos y seguridad, además de práctica con máquinas virtuales, contenedores y automatización. También hay que saber medir y justificar una decisión. Nuestro acortador de URL muestra esa relación: sus servicios ya cuentan con Dockerfiles, un entorno local con Compose y manifiestos orientados a GKE. Empaquetarlo facilita repetir el despliegue, pero sus dependencias administradas y su operación siguen importando. El futuro no será elegir la tecnología que arranque en menos tiempo. Será elegir la frontera de aislamiento y el costo operativo adecuados para cada problema.
<!-- ENSAYO-FIN -->

---

## Conclusiones del equipo

1. Compose resuelve el trabajo local con varios servicios; Kubernetes agrega la reconciliación del estado deseado, el escalado y las actualizaciones graduales.
2. Elegir entre máquina virtual, contenedor, microVM y WebAssembly depende del aislamiento, la compatibilidad y el costo de operación.
3. **Resultados de nuestras pruebas:** multi-stage con distroless redujo la imagen de 443 MB a 14.2 MB en disco (96.8 %). En Kubernetes, el Deployment volvió a tener dos Pods listos 4.4 s después de eliminar uno, y el rollback regresó de nginx 1.27 a 1.25 con 2/2 réplicas disponibles. Es una sola medición en un clúster local de un nodo, así que el tiempo no debe generalizarse.
4. **Aporte de Juan:** Trabajar directamente con VirtualBox 7.2 permitió comprobar en la práctica el valor de los snapshots para revertir cambios del sistema de forma segura, las limitaciones de modificar recursos críticos como la RAM en caliente frente a configuraciones en frío, y la utilidad del formato OVA para empaquetar y transportar máquinas virtuales completas entre distintos entornos.

---

## Referencias (APA, 7.ª ed.)

Amazon Web Services. (s. f.). *Amazon EKS pricing*. Recuperado el 29 de noviembre de 2026, de https://aws.amazon.com/eks/pricing/

Amazon Web Services. (2025). *Firecracker: Secure and fast microVMs for serverless computing*. https://firecracker-microvm.github.io/

Amazon Web Services. (2025). *Now open — AWS Mexico (Central) Region*. https://aws.amazon.com/blogs/aws/now-open-aws-mexico-central-region

Broadcom. (2023, 22 de noviembre). *Broadcom completes acquisition of VMware*. https://investors.broadcom.com/news-releases/news-release-details/broadcom-completes-acquisition-vmware

Bytecode Alliance. (2026). *WASI 0.3 launched*. https://bytecodealliance.org/articles/WASI-0.3

Canonical. (2024). *Ubuntu Server 24.04 LTS documentation*. https://ubuntu.com/server/docs

Claburn, T. (2024, 24 de julio). *Dutch government agency wins court order forcing Broadcom to keep supporting VMware*. The Register. https://www.theregister.com/2024/07/24/dutch_government_broadcom_vmware/

Claburn, T. (2025, 22 de mayo). *Euro cloud body ECCO says Broadcom licensing unfair*. The Register. https://www.theregister.com/2025/05/22/euro_cloud_body_ecco_says_broadcom_licensing_unfair

Cloud Native Computing Foundation. (2026). *Kubernetes established as the de facto operating system for AI as production use hits 82% in 2025 CNCF Annual Cloud Native Survey*. https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/

Fermyon. (2025). *Spin 3.0 — Serverless WebAssembly documentation*. https://developer.fermyon.com/spin/v3

Google Cloud. (2024). *Google Cloud announces 41st cloud region in Mexico*. https://cloud.google.com/blog/products/infrastructure/google-cloud-announces-41st-cloud-region-in-mexico

Hykes, S. [@solomonstre]. (2019, 27 de marzo). *If WASM+WASI existed in 2008, we wouldn't have needed to created Docker* [Publicación]. X (antes Twitter). https://x.com/solomonstre/status/1111004913222324225

ISP.Tools. (2025). *35% of VMware workloads may migrate by 2028*. https://www.isp.tools/35-vmware-workloads-may-migrate-by-2028/

Microsoft. (s. f.). *Azure Kubernetes Service (AKS) Free, Standard, and Premium pricing tiers*. Recuperado el 29 de noviembre de 2026, de https://learn.microsoft.com/en-us/azure/aks/free-standard-pricing-tiers

Microsoft Azure. (2026). *Confidential VMs on Azure overview*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/confidential-computing/confidential-vm-overview

Oracle. (s. f.-a). *Comparing enhanced clusters with basic clusters*. Recuperado el 29 de noviembre de 2026, de https://docs.oracle.com/en-us/iaas/Content/ContEng/Tasks/contengcomparingenhancedwithbasicclusters_topic.htm

Oracle. (s. f.-b). *Kubernetes Engine pricing*. Recuperado el 29 de noviembre de 2026, de https://www.oracle.com/cloud/cloud-native/container-engine-kubernetes/pricing/

Oracle. (2026). *Oracle VirtualBox 7.2 User Manual*. https://www.virtualbox.org/manual/

Proxmox. (2025). *Proxmox Virtual Environment (VE) documentation*. https://pve.proxmox.com/wiki/Main_Page

---

## Uso de IA

Se utilizó asistencia de IA generativa (Gemini) para estructurar tablas en Markdown, revisar el formato APA y validar la redacción técnica. Todas las pruebas en VirtualBox, Docker, Compose y Kind fueron ejecutadas y verificadas personalmente por el equipo.

---

## Lista de verificación

- [x] Actividad 1 completa, con capturas y respuestas
- [x] Actividad 2 ejecutada, 12 capturas y tamaños anotados
- [x] Actividad 3 ejecutada, 8 capturas y tiempo de recuperación anotado
- [x] Actividad 4: dos tablas y tres respuestas con fuentes
- [x] Ensayo revisado por ambos
- [x] Ningún marcador `[DIEGO]`, `[JUAN]` o `[COMPLETAR]`
- [x] Sin `.env`, claves ni archivos OVA en Git
- [x] Reporte final en PDF o Word con las capturas insertadas