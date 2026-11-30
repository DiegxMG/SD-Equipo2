# Práctica 6 — Gestión de Máquinas Virtuales en la Nube

**Sistemas Distribuidos · ESCOM-IPN · Grupo 7CV1 · Semestre 27/1 · Equipo 2**
**Profesor:** Rodrigo Ojeda Santillán
**Proveedor usado:** Google Cloud (el PDF indica Oracle Cloud; el profesor autorizó usar la nube que el equipo pudiera) — `[CONFIRMAR: guardar evidencia del aviso del profesor]`

| Integrante | Boleta | GitHub |
|---|---|---|
| Mendieta Gonzalez Diego | 2024630077 | [DiegxMG](https://github.com/DiegxMG) |
| Mirón Xochipa Juan Antonio | 2020630680 | [Johnny06spider](https://github.com/Johnny06spider) |

Repositorio: <https://github.com/DiegxMG/SD-Equipo2> · Enunciado: `Practicas/P06/Practica6_GestionVMs_Nube.pdf`

> **Estado:** primera versión. Todo lo marcado `[PENDIENTE]` aún no se ejecuta o no se verifica. Lo marcado `[JUAN]` es de Juan y no se ha resuelto aquí. No hay resultados, IPs ni mediciones inventados: las secciones de resultados se llenarán solo con evidencia real.

---

## 1. Avance

| Parte | Responsable | Puntos | Estado |
|---|---|---|---|
| Preparación y verificación de condiciones de GCP | Diego | — | ☐ |
| Act. 1 — VM en la nube | Diego | 20 | ☐ |
| Act. 2 — Redes y comunicación entre VMs | Diego | 25 | ☐ |
| Act. 3 — Respaldos y recuperación | Juan | 20 | ☐ `[JUAN]` |
| Act. 4 — Análisis comparativo | Juan | 20 | ☐ `[JUAN]` |
| Act. 5 — Ensayo integrador | Juan | 15 | ☐ `[JUAN]` |
| Integración: README, reporte Word, evidencias, referencias, Uso de IA, limpieza | Diego | — | ☐ |

## 2. Introducción y alcance

Esta práctica pide crear y administrar máquinas virtuales en una nube pública: aprovisionar VMs, configurar una red virtual con subred pública y privada, comunicar las VMs entre sí, respaldar y comparar proveedores. El PDF está redactado para Oracle Cloud Infrastructure (OCI). Aquí se hace el equivalente en **Google Cloud (GCP)**, usando Compute Engine, VPC, reglas de firewall y Cloud Storage.

No se despliega el acortador de URLs del proyecto final en esta práctica. Solo se usa como referencia en el análisis cuando aporte a una respuesta concreta.

## 3. Decisiones y desviaciones respecto al PDF

| # | PDF (OCI) | Esta práctica (GCP) | Motivo |
|---|---|---|---|
| 1 | Oracle Cloud, tier Always Free | Google Cloud: crédito de bienvenida + Free Tier | Autorizado por el profesor |
| 2 | VM ARM Ampere A1 + VM x86 Micro | Dos VMs `e2-micro` (x86) | El Free Tier de GCP no incluye ARM `[PENDIENTE: verificar si se hace una prueba ARM corta]` |
| 3 | VCN `vcn-practica4` | VPC `vpc-practica6` | El PDF dice "practica4" en una práctica 6; ver sección 5 `[CONFIRMAR con Diego antes de entregar]` |
| 4 | Subred pública/privada con Internet Gateway y NAT Gateway | Subred `subnet-publica` (VM con IP externa) y `subnet-privada` (VM sin IP externa) | En GCP "pública/privada" depende de la IP externa y de las reglas, no de un tipo de subred |
| 5 | Security Lists / NSG | Reglas de firewall de VPC con etiquetas de red (`web`, `backend`) | Equivalente en GCP |
| 6 | Copiar la llave privada a la VM para hacer SSH entre VMs | Reenvío de agente SSH (`ssh -A`) desde Cloud Shell | La llave privada nunca sale de Cloud Shell |
| 7 | OCI CLI + Object Storage | `gcloud storage` + Cloud Storage | Equivalente en GCP |
| 8 | Backup de boot volume con política Silver | Snapshot de disco + programación de snapshots | Equivalente en GCP `[JUAN]` |
| 9 | Región cercana (Querétaro si existe) | Región a decidir: ver sección 4.3 | Costo y Free Tier |

## 4. Verificación de condiciones (consultado el 29/nov/2026)

Las cifras del PDF **no** se tomaron como correctas. Lo siguiente viene de documentación oficial de Google Cloud. Vuelve a revisarlo el día que crees recursos: Google puede cambiar el Free Tier con 30 días de aviso.

### 4.1 Prueba gratuita y Free Tier

- La prueba gratuita da **$300 USD de crédito válidos por 90 días**. Al terminar el plazo o gastar el crédito, la cuenta de facturación de prueba se cierra, los recursos se detienen y, tras 30 días de gracia, se eliminan si no se pasa a cuenta de pago (Google Cloud, 2026a).
- Es elegible quien nunca ha sido usuario de pago de Google Cloud, Maps Platform o Firebase y no ha usado antes la prueba (Google Cloud, 2026a).
- Se pide un medio de pago para verificar identidad; Google hace una retención temporal que no es un cargo (Google Cloud, 2026a).
- Durante la prueba hay restricciones: sin GPUs, sin solicitar aumento de cuota y sin VMs con imágenes de Windows Server (Google Cloud, 2026a).
- **Compute Engine Free Tier:** 1 VM `e2-micro` no interrumpible por mes, **solo en `us-west1`, `us-central1` o `us-east1`**, más 30 GB-mes de disco persistente estándar y 1 GB de salida de datos desde Norteamérica. El límite es por horas del mes, no por número de instancias, y se suma entre regiones (Google Cloud, 2026a). Dos `e2-micro` encendidas a la vez consumen horas al doble de ritmo.
- **Cloud Storage Free Tier:** 5 GB-mes de almacenamiento regional **solo en regiones de EE. UU.** (`us-east1`, `us-west1`, `us-central1`) (Google Cloud, 2026a). Un bucket en Querétaro no entra en ese beneficio.
- Cloud Shell es gratuito e incluye 5 GB de disco persistente (Google Cloud, 2026a).
- Los límites del Free Tier no se acumulan de un mes a otro y no tienen fecha de fin, pero Google puede cambiarlos con 30 días de aviso (Google Cloud, 2026a).
- Pasar a cuenta de pago ("Activate") termina la prueba y habilita el cobro de lo que exceda el crédito y el Free Tier (Google Cloud, 2026a). **No lo hagas** salvo que decidan asumir costos.

### 4.2 Costos que hay que vigilar

- **Cloud NAT** se cobra por hora de puerta de enlace por VM, por hora de IP externa y por GiB procesado (Google Cloud, 2026b). **Esta práctica no lo usa**: la VM privada no necesita internet porque el servicio de base de datos usa solo Python estándar.
- Disco, snapshots, imágenes y buckets fuera del Free Tier se cobran. `[PENDIENTE: confirmar tarifas en la página de precios de Compute Engine y Cloud Storage el día de la ejecución]`
- Una IP externa fuera del Free Tier puede cobrarse. El documento del Free Tier solo aclara que la `e2-micro` gratuita no paga IP externa (Google Cloud, 2026c). `[PENDIENTE: verificar tarifa de IPv4 externa para la segunda VM]`
- **No se garantiza costo cero.** La protección real es: cuenta de facturación de tipo *Free trial* (no se cobra), alerta de presupuesto, VMs apagadas cuando no se usan y limpieza al final.

### 4.3 Región

- Querétaro (`northamerica-south1`) existe y tiene tres zonas (Google Cloud, 2026d). No tiene GPUs disponibles (Google Cloud, 2026e).
- El beneficio gratuito de VM y de Cloud Storage solo aplica en regiones de EE. UU. (Google Cloud, 2026a).
- **Opciones:**
  - **A (propuesta): `us-central1`.** Entra en el Free Tier y coincide con la guía `docs/DESPLIEGUE_GCP.md` del proyecto final. Se menciona Querétaro solo en el análisis de la Act. 4/5.
  - **B: `northamerica-south1`.** Coincide con lo trabajado en la P04 y con el contexto de México, pero consume crédito. Solo conviene con cuenta *Free trial* activa. `[PENDIENTE: verificar precios de `e2-micro` en esa región]`
- **Región elegida:** `[PENDIENTE: Diego decide A o B]`

### 4.4 Tipo de cuenta de facturación (obligatorio antes de empezar)

Revisar en *Billing → Overview*: debe decir **Free trial account**, con crédito y días restantes. Si dice **Paid account** o la prueba ya cerró, ver el plan en la sección 12. Resultado: `[PENDIENTE: capturar y registrar]`

## 5. Observaciones al PDF (señaladas, **no** modificadas)

1. **Nombre de la red:** Act. 1, Paso 1 pide `vcn-practica4` en la práctica 6.
2. **Práctica de VirtualBox:** la Act. 1 (pregunta c) y los requisitos previos mencionan la Práctica 3 como la de VM locales con VirtualBox. En nuestro repo la práctica de virtualización es la **P05** y la P03 trata modelos de servicio y despliegue. Además, la P05 que hicimos usa Docker y Kind. `[PENDIENTE: confirmar si el equipo creó alguna VM en VirtualBox y en qué práctica]`
3. **Fechas desactualizadas:** el encabezado dice "Marzo 2026" y el marco teórico dice estar actualizado a marzo de 2026, pero la portada dice "Octubre 2026". Hoy es noviembre de 2026. Las cifras de mercado y los datos de proveedores pueden estar viejos.
4. **Paginación:** todas las páginas dicen "Página 6 de 11" aunque el PDF tiene 14.
5. **Cifras no verificadas del PDF:** límites Always Free de OCI, porcentajes de mercado, "4 VMs ARM / 24 GB", "$300 por 30 días" en OCI, y "160 OCPUs / 1 TB" en Ampere A1. Como se usa GCP, solo importan para la Act. 4. `[JUAN: verificar contra fuentes oficiales antes de citarlas]`
6. **Tabla 3.2, fila "Procesador ARM" de Google:** dice "Axion (T2A)". T2A es otra serie de Google distinta de Axion. `[JUAN: verificar en la documentación de Compute Engine]`
7. **Tabla 3.2, fila "Imagen de SO" de Google:** dice "Machine Image". En GCP una *image* y una *machine image* son recursos distintos. `[JUAN: verificar]`
8. **Fechas de regiones en México (sección 3.7.5):** conviene verificar la fecha de AWS ("mayo de 2025") y de Azure ("2023"). `[JUAN: verificar en anuncios oficiales]`
9. **Act. 3, Paso 3:** dice "Detalla la VM" (probable error por "Detén"). Se interpreta como detenerla.
10. **Act. 3, Paso 4:** sube `/var/log/syslog`, que puede no existir en la imagen elegida. Se usa un archivo de prueba propio. `[JUAN]`
11. **Entregables:** el PDF pide capturas del "OCI console"; aquí corresponden a la consola de GCP.

## 6. Arquitectura y convenciones

### 6.1 Equivalencias OCI → GCP usadas

| Concepto | OCI | GCP |
|---|---|---|
| Servicio de VMs | OCI Compute | Compute Engine |
| Tipo de instancia | Shape | Machine type (`e2-micro`) |
| Red virtual | VCN (regional) | VPC (global, subredes regionales) |
| Firewall | Security List / NSG | Reglas de firewall de VPC (con etiquetas) |
| Disco de arranque | Boot volume | Boot disk (Persistent Disk) |
| Respaldo de disco | Volume backup | Snapshot `[JUAN]` |
| Imagen propia | Custom image | Custom image `[JUAN]` |
| Almacenamiento de objetos | Object Storage | Cloud Storage `[JUAN]` |
| Terminal en el navegador | Cloud Shell | Cloud Shell |

### 6.2 Nombres y rangos

| Recurso | Nombre | Valor |
|---|---|---|
| VPC | `vpc-practica6` | modo personalizado |
| Subred pública | `subnet-publica` | `10.0.0.0/24` |
| Subred privada | `subnet-privada` | `10.0.1.0/24` |
| VM web | `vm-web-01` | `e2-micro`, etiqueta `web`, IP externa efímera |
| VM backend | `vm-backend-01` | `e2-micro`, etiqueta `backend`, **sin** IP externa |
| IP privada web | — | `10.0.0.X` `[PENDIENTE]` |
| IP privada backend | — | `10.0.1.X` `[PENDIENTE]` |

### 6.3 Diagrama preliminar (se reemplaza por el diagrama final con IPs reales)

```mermaid
flowchart LR
  I([Internet]) -->|HTTP 80| FW1{{fw-allow-http<br/>etiqueta web}}
  subgraph VPC["vpc-practica6"]
    subgraph PUB["subnet-publica 10.0.0.0/24"]
      W["vm-web-01<br/>nginx<br/>IP privada 10.0.0.X"]
    end
    subgraph PRIV["subnet-privada 10.0.1.0/24"]
      B["vm-backend-01<br/>servicio SQLite :8080<br/>sin IP externa<br/>IP privada 10.0.1.X"]
    end
    FW1 --> W
    W -->|"TCP 8080 (fw-allow-db-web-to-backend)"| B
  end
  CS(["Cloud Shell / IAP<br/>35.235.240.0/20"]) -->|"SSH 22 (fw-allow-ssh-iap)"| W
  CS -->|"SSH 22 por túnel IAP"| B
```

---

## 7. Actividad 1 — VM en la nube (20 pts) · Diego

### 7.1 Preparación (Cloud Shell, sin llaves locales)

Abrir Cloud Shell desde la consola. Todo lo siguiente se ejecuta ahí. **No pegues el ID del proyecto ni IPs reales en el README.**

```bash
gcloud config set project TU_ID_DE_PROYECTO
export REGION=us-central1          # o northamerica-south1 si se elige la opción B
export ZONE=${REGION}-a            # [PENDIENTE: confirmar que la zona acepta e2-micro]
gcloud services enable compute.googleapis.com iap.googleapis.com
gcloud compute images list --filter="family~'^debian-1[0-9]$'" --format="value(family)" | sort -u
export IMG_FAMILY=debian-12        # [PENDIENTE: usar la familia vigente que muestre el comando anterior]
```

### 7.2 Red (Paso 1 del PDF, adaptado)

```bash
gcloud compute networks create vpc-practica6 --subnet-mode=custom
gcloud compute networks subnets create subnet-publica  --network=vpc-practica6 --region=$REGION --range=10.0.0.0/24
gcloud compute networks subnets create subnet-privada  --network=vpc-practica6 --region=$REGION --range=10.0.1.0/24
# Acceso SSH solo desde el rango de IAP (Cloud Shell / consola)
gcloud compute firewall-rules create fw-allow-ssh-iap \
  --network=vpc-practica6 --direction=INGRESS --action=allow --rules=tcp:22 \
  --source-ranges=35.235.240.0/20
```

El rango `35.235.240.0/20` es el que usa IAP para reenviar TCP (Google Cloud, 2026f).

### 7.3 Crear las VMs (Pasos 2 y 5 del PDF, adaptados)

```bash
gcloud compute instances create vm-web-01 \
  --zone=$ZONE --machine-type=e2-micro \
  --network=vpc-practica6 --subnet=subnet-publica --tags=web \
  --image-family=$IMG_FAMILY --image-project=debian-cloud \
  --boot-disk-size=10GB --boot-disk-type=pd-standard \
  --no-service-account --no-scopes

gcloud compute instances create vm-backend-01 \
  --zone=$ZONE --machine-type=e2-micro \
  --network=vpc-practica6 --subnet=subnet-privada --tags=backend --no-address \
  --image-family=$IMG_FAMILY --image-project=debian-cloud \
  --boot-disk-size=10GB --boot-disk-type=pd-standard \
  --no-service-account --no-scopes

gcloud compute instances list
```

### 7.4 Conexión SSH y hardware (Paso 3)

```bash
gcloud compute ssh vm-web-01 --zone=$ZONE
# dentro de la VM:
lscpu
free -h
df -h
uname -m
```

Resultado: `[PENDIENTE: pegar salida real, sin usuario ni IPs]`. En una `e2-micro` se espera arquitectura x86_64; confirmar con la salida real.

### 7.5 nginx y regla de firewall (Paso 4)

Primero se instala nginx y se prueba **sin** regla, para evidenciar el "denegar todo" por defecto:

```bash
# dentro de vm-web-01
sudo apt update && sudo apt install -y nginx
sudo systemctl enable --now nginx
systemctl status nginx --no-pager
exit
```

```bash
# en Cloud Shell: la IP queda en una variable para no mostrarla
WEB_IP=$(gcloud compute instances describe vm-web-01 --zone=$ZONE \
  --format='get(networkInterfaces[0].accessConfigs[0].natIP)')
curl -sS -m 5 -o /dev/null -w "%{http_code}\n" http://$WEB_IP   # se espera timeout sin regla

gcloud compute firewall-rules create fw-allow-http \
  --network=vpc-practica6 --direction=INGRESS --action=allow --rules=tcp:80 \
  --source-ranges=0.0.0.0/0 --target-tags=web

curl -sS -m 5 -o /dev/null -w "%{http_code}\n" http://$WEB_IP   # se espera 200
```

Abrir `http://<IP_EXTERNA>` en el navegador y capturar la página de nginx.

Resultados: `[PENDIENTE: registrar lo observado en ambas pruebas]`

### 7.6 Preguntas de reflexión (borradores; ajustar con lo observado)

**a) ARM vs x86 y por qué Oracle regala más ARM.** `[PENDIENTE]` No se crea VM ARM en GCP, así que no hay medición propia de ARM. Con la salida real de `lscpu` y `free -h` de la `e2-micro` se describe su capacidad. La comparación con Ampere A1 se apoya en cifras del PDF que no están verificadas `[JUAN: verificar fuente oficial de OCI]`. Sobre el motivo de la oferta, solo se puede plantear como hipótesis (incentivar la adopción de ARM y atraer desarrolladores) hasta citar una fuente.

**b) Acceso a nginx sin la regla.** `[PENDIENTE: confirmar con la captura]` Sin una regla de ingreso que lo permita, el firewall de la VPC descarta el tráfico entrante al puerto 80 y la petición expira, aunque nginx esté activo en la VM. El modelo "denegar todo por defecto" reduce la superficie de ataque: solo se expone lo que se abre de forma explícita (principio de mínimo privilegio).

**c) Crear una VM en la nube vs. VirtualBox.** `[PENDIENTE: depende de la nota 2 de la sección 5]` Diferencias candidatas: el hardware es de un proveedor y no de tu equipo; se aprovisiona por consola, CLI o API y no con un asistente local; la red es definida por software y regional, y el cobro es por uso. Similitudes candidatas: ambas parten de una imagen de SO y se administran por SSH. Requiere que Diego confirme qué hizo realmente en VirtualBox.

---

## 8. Actividad 2 — Redes y comunicación entre VMs (25 pts) · Diego

### 8.1 Analizar la topología (Paso 1)

```bash
gcloud compute networks describe vpc-practica6
gcloud compute networks subnets list --network=vpc-practica6
gcloud compute firewall-rules list --filter="network:vpc-practica6"
gcloud compute routes list --filter="network:vpc-practica6"
```

Nota para el análisis: en GCP la ruta por defecto hacia internet pertenece a la VPC completa, no a una subred. Lo que hace "privada" a `subnet-privada` es que su VM no tiene IP externa y no hay NAT. Esto difiere de OCI, donde cada subred tiene su propia tabla de rutas. Documentar: CIDR de la VPC/subredes `[PENDIENTE]`, reglas `[PENDIENTE]`, rutas `[PENDIENTE]`.

### 8.2 Ping entre VMs (Paso 2)

```bash
BACK_IP=$(gcloud compute instances describe vm-backend-01 --zone=$ZONE \
  --format='get(networkInterfaces[0].networkIP)')
echo $BACK_IP    # IP privada: sí se muestra en la evidencia
gcloud compute ssh vm-web-01 --zone=$ZONE
# dentro de vm-web-01 (sustituir por la IP privada real):
ping -c 4 10.0.1.X       # se espera fallo: aún no hay regla ICMP
exit
```

```bash
gcloud compute firewall-rules create fw-allow-icmp-internal \
  --network=vpc-practica6 --direction=INGRESS --action=allow --rules=icmp \
  --source-ranges=10.0.0.0/16
gcloud compute ssh vm-web-01 --zone=$ZONE --command="ping -c 4 10.0.1.X"
```

Si `ping` no existe en la imagen, instalar `iputils-ping` en `vm-web-01` (tiene salida a internet). Resultados: `[PENDIENTE]`

### 8.3 SSH entre VMs sin copiar la llave privada (Paso 2)

Alternativa segura al paso del PDF: la llave privada se queda en Cloud Shell y solo se reenvía el agente SSH durante la sesión.

```bash
gcloud compute ssh vm-web-01 --zone=$ZONE --command="true"   # crea la llave si no existe
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/google_compute_engine
gcloud compute firewall-rules create fw-allow-ssh-web-to-backend \
  --network=vpc-practica6 --direction=INGRESS --action=allow --rules=tcp:22 \
  --source-ranges=10.0.0.0/24 --target-tags=backend
gcloud compute ssh vm-web-01 --zone=$ZONE --ssh-flag="-A"
# dentro de vm-web-01:
ssh 10.0.1.X "hostname; hostname -I"
```

Notas de seguridad:
- No copies `~/.ssh/google_compute_engine` a ninguna VM.
- Mientras la sesión con `-A` esté abierta, un administrador de `vm-web-01` podría usar tu agente. Es aceptable en un laboratorio; cierra la sesión al terminar.
- Respaldo si el reenvío falla: acceso a `vm-backend-01` con `gcloud compute ssh vm-backend-01 --zone=$ZONE --tunnel-through-iap` y documentar la falla. `[PENDIENTE: solo si ocurre]`

Resultados: `[PENDIENTE]`

### 8.4 Servicio en la subred privada (Paso 3)

Se usa SQLite con Python estándar, sin instalar paquetes (así `vm-backend-01` no necesita internet ni NAT).

```bash
gcloud compute ssh vm-backend-01 --zone=$ZONE --tunnel-through-iap
python3 --version
mkdir -p ~/p06 && cd ~/p06
cat > db_service.py <<'EOF'
import sqlite3, json
from http.server import BaseHTTPRequestHandler, HTTPServer

DB = "p06.db"
con = sqlite3.connect(DB)
con.execute("CREATE TABLE IF NOT EXISTS visitas (id INTEGER PRIMARY KEY AUTOINCREMENT, origen TEXT, ts TEXT DEFAULT CURRENT_TIMESTAMP)")
con.commit()
con.close()

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        con = sqlite3.connect(DB)
        con.execute("INSERT INTO visitas (origen) VALUES (?)", (self.client_address[0],))
        con.commit()
        n = con.execute("SELECT COUNT(*) FROM visitas").fetchone()[0]
        con.close()
        body = json.dumps({"servicio": "sqlite-backend", "visitas": n}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *args):
        pass

HTTPServer(("0.0.0.0", 8080), H).serve_forever()
EOF
nohup python3 db_service.py > /dev/null 2>&1 &
exit
```

Primero se prueba desde `vm-web-01` **sin** regla (debe fallar), luego se abre solo el puerto 8080 desde la subred pública:

```bash
gcloud compute ssh vm-web-01 --zone=$ZONE --command="curl -sS -m 5 http://10.0.1.X:8080"   # falla por timeout

gcloud compute firewall-rules create fw-allow-db-web-to-backend \
  --network=vpc-practica6 --direction=INGRESS --action=allow --rules=tcp:8080 \
  --source-ranges=10.0.0.0/24 --target-tags=backend

gcloud compute ssh vm-web-01 --zone=$ZONE --command="curl -sS -m 5 http://10.0.1.X:8080"   # JSON con el contador
```

Opcional: confirmar el dato guardado con `sqlite3` o con otra consulta del contador. Resultados: `[PENDIENTE]`

### 8.5 Diagrama de arquitectura (Paso 4)

Entregable: diagrama final (draw.io o a mano) con la VPC y su CIDR, las dos subredes, las VMs con IP privada (y la IP pública **tapada o genérica**), las reglas de firewall principales, la ruta por defecto hacia internet y el flujo Internet → nginx → servicio SQLite. Archivo: `evidencias/P06/P06_A2_07_diagrama_arquitectura.png`. Estado: `[PENDIENTE]`

### 8.6 Preguntas de reflexión (borradores)

**a) Base de datos en subred privada.** `[PENDIENTE: ajustar con lo observado]` Sin IP externa, la VM del backend no es alcanzable desde internet; solo recibe tráfico de la subred pública por el puerto permitido. Con IP pública, quedaría expuesta a escaneos y ataques de fuerza bruta y dependería de una sola regla de firewall bien escrita. Es defensa en profundidad.

**b) Security List vs. NSG.** Según el PDF, las Security Lists actúan a nivel de subred y los NSG a nivel de instancia. En OCI se prefiere NSG para microsegmentar por rol de carga; la Security List sirve para reglas generales de toda la subred. En GCP no existe el nivel de subred: las reglas son de VPC y se dirigen a VMs con etiquetas, como hicimos con `web` y `backend`. `[PENDIENTE: respaldar con documentación oficial de OCI y de VPC de GCP]`

**c) VPC global (GCP) vs. VPC/VCN regional.** `[PENDIENTE: redactar con fuente]` Puntos a desarrollar: una VPC de GCP abarca regiones y tiene subredes regionales; el PDF afirma que AWS, Azure y OCI usan redes regionales. Ventajas y desventajas: simplicidad multirregión frente a mayor alcance de una mala regla y diferencias de aislamiento.

---

## 9. Actividad 3 — Respaldos y recuperación (20 pts) · `[JUAN]`

<!-- [JUAN] INICIO: Actividad 3 -->
> **[JUAN]** Sección sin resolver.
>
> Equivalencias sugeridas (a verificar por Juan en la documentación de Google Cloud): backup manual → snapshot del disco de `vm-web-01`; política Silver → programación de snapshots semanal; Custom Image → imagen creada desde el disco y nueva VM `vm-web-02` con nginx ya instalado; Object Storage → bucket de Cloud Storage con un archivo de prueba y verificación de integridad (hash).
>
> Pendientes: pasos y comandos, resultados, evidencias `P06_A3_*`, respuestas a las preguntas a, b y c (Boot Volume Backup vs Custom Image; DR con RPO/RTO; Object Storage vs Block Storage).
>
> Recordar: el Free Tier de Cloud Storage solo cubre regiones de EE. UU. (ver 4.1). Eliminar snapshots, imágenes y buckets al terminar.
<!-- [JUAN] FIN: Actividad 3 -->

## 10. Actividad 4 — Análisis comparativo (20 pts) · `[JUAN]`

<!-- [JUAN] INICIO: Actividad 4 -->
> **[JUAN]** Sección sin resolver.
>
> Pendientes: Tabla 1 (comparativa de VMs), Tabla 2 (tendencias) y preguntas a, b y c, con fuentes 2024–2026 y fecha de consulta. Considerar las observaciones 5 a 8 de la sección 5 antes de usar datos del PDF.
>
> Para la pregunta del arquitecto de la fintech, Diego puede aportar los datos de la P04 (GCP `northamerica-south1` y AWS `mx-central-1`), recordando que la cotización de GCP de la P04 no era comparable con lo descrito y que el precio de S3 en México (0.0239) quedó sin verificar.
<!-- [JUAN] FIN: Actividad 4 -->

## 11. Actividad 5 — Ensayo integrador (15 pts) · `[JUAN]`

<!-- [JUAN] INICIO: Actividad 5 -->
> **[JUAN]** Sección sin resolver.
>
> Pendientes: ensayo "De la consola web a la infraestructura autónoma: cómo la IA está transformando la gestión de VMs en la nube" de 800 a 1200 palabras, con al menos 5 referencias de 2024 a 2026, contexto mexicano y perfil del ingeniero IPN. Archivo sugerido: `Practicas/P06/ensayo_P06.md` o integrarlo al reporte Word.
<!-- [JUAN] FIN: Actividad 5 -->

---

## 12. Seguridad, costos y limpieza

### 12.1 Antes de crear recursos

1. Revisar el tipo de cuenta de facturación (4.4). Debe ser *Free trial* con crédito y días disponibles.
2. Crear una **alerta de presupuesto** (Billing → Budgets & alerts) con un monto bajo. Las alertas avisan; no detienen los recursos. `[PENDIENTE: registrar monto elegido]`
3. No pasar a cuenta de pago ("Activate") sin acordarlo.
4. Si la cuenta de Diego es de pago o la prueba ya cerró: usar solo una `e2-micro` en una región gratuita de EE. UU. y detener la otra VM, o que Juan cree la prueba si es elegible, o aceptar un costo pequeño con presupuesto. `[PENDIENTE: decisión del equipo]`

### 12.2 Durante el trabajo

- Apagar las VMs entre sesiones: `gcloud compute instances stop vm-web-01 vm-backend-01 --zone=$ZONE`. Con VMs detenidas los discos siguen generando cargo si exceden el Free Tier.
- No subir llaves, IDs de proyecto, OCIDs/IDs de cuenta, correos ni IPs públicas.
- No abrir `0.0.0.0/0` para SSH; el SSH entra solo por IAP.

### 12.3 Limpieza final (en este orden)

```bash
gcloud compute instances delete vm-web-01 vm-backend-01 --zone=$ZONE
gcloud compute firewall-rules delete fw-allow-http fw-allow-icmp-internal \
  fw-allow-ssh-iap fw-allow-ssh-web-to-backend fw-allow-db-web-to-backend
gcloud compute networks subnets delete subnet-publica subnet-privada --region=$REGION
gcloud compute networks delete vpc-practica6
# [JUAN] además: snapshots, imágenes personalizadas, vm-web-02 y buckets de la Act. 3
gcloud compute instances list; gcloud compute disks list; gcloud compute networks list
```

Capturar el resultado vacío y, al día siguiente, el reporte de facturación. Si se creó un proyecto exclusivo para la práctica, también se puede eliminar el proyecto completo. `[PENDIENTE]`

## 13. Evidencias

Carpeta: `Practicas/P06/evidencias/P06/`. Solo se suben capturas **ya editadas** (datos sensibles tapados). Los originales se guardan fuera del repositorio.

| Archivo | Qué debe verse | Estado |
|---|---|---|
| `P06_G_01_tipo_cuenta_facturacion.png` | Billing → Overview con *Free trial account*, crédito y días restantes | ☐ |
| `P06_G_02_presupuesto_alerta.png` | Alerta de presupuesto configurada | ☐ |
| `P06_A1_01_vpc_subredes.png` | `vpc-practica6` con `subnet-publica` y `subnet-privada` y sus CIDR | ☐ |
| `P06_A1_02_vms_running.png` | Ambas VMs en estado en ejecución, tipo `e2-micro` y zona | ☐ |
| `P06_A1_03_ssh_lscpu_free.png` | Salida de `lscpu`, `free -h`, `df -h` y `uname -m` en `vm-web-01` | ☐ |
| `P06_A1_04_nginx_sin_regla_timeout.png` | `curl` con timeout antes de crear la regla | ☐ |
| `P06_A1_05_firewall_http.png` | Detalle de `fw-allow-http` (puerto 80, etiqueta `web`) | ☐ |
| `P06_A1_06_nginx_navegador.png` | Página de nginx en el navegador | ☐ |
| `P06_A1_07_backend_sin_ip_publica.png` | `vm-backend-01` sin IP externa | ☐ |
| `P06_A2_01_topologia_cli.png` | Salida de VPC, subredes, reglas y rutas | ☐ |
| `P06_A2_02_ping_sin_regla.png` | Ping con 100 % de pérdida antes de la regla ICMP | ☐ |
| `P06_A2_03_ping_ok.png` | Ping exitoso a la IP privada del backend | ☐ |
| `P06_A2_04_ssh_web_a_backend.png` | SSH de `vm-web-01` a `vm-backend-01` con `hostname` del backend | ☐ |
| `P06_A2_05_servicio_sin_regla.png` | `curl` al puerto 8080 con timeout antes de la regla | ☐ |
| `P06_A2_06_servicio_ok.png` | `curl` con el JSON del contador | ☐ |
| `P06_A2_07_diagrama_arquitectura.png` | Diagrama final | ☐ |
| `P06_A3_*.png` | Snapshot, programación, imagen, `vm-web-02`, bucket | ☐ `[JUAN]` |
| `P06_G_03_recursos_eliminados.png` | Listas vacías tras la limpieza | ☐ |
| `P06_G_04_facturacion_final.png` | Reporte de facturación sin cargos inesperados | ☐ |

## 14. Conclusiones

`[PENDIENTE: se redactan al terminar, solo con lo realmente observado. Parte de Diego: Act. 1 y 2. Parte de Juan: Act. 3 a 5.]` `[JUAN]`

## 15. Uso de IA

Se usó **Claude (Anthropic)** como asistente de apoyo para: revisar el PDF de la práctica y señalar posibles errores, consultar documentación oficial de Google Cloud, proponer el reparto y la estructura del README y redactar comandos y borradores de respuestas. Las respuestas de reflexión son **borradores** que el equipo debe contrastar con lo observado y con las fuentes. Los comandos, resultados y capturas deben ser ejecutados y comprobados por el equipo. La IA no ejecutó recursos en la nube, no accedió a cuentas del equipo y no generó evidencias. `[CONFIRMAR: Diego y Juan revisan y ajustan esta declaración; Juan agrega cómo usó IA en sus secciones]`

## 16. Referencias (APA 7)

Google Cloud. (2026a, 13 de noviembre). *Free Google Cloud features and trial offer*. Google Cloud Documentation. https://docs.cloud.google.com/free/docs/free-cloud-features

Google Cloud. (2026b). *Cloud NAT pricing*. https://cloud.google.com/nat/pricing

Google Cloud. (2026c). *Compute Engine free tier and free trial*. https://cloud.google.com/free/docs/compute-getting-started

Google Cloud. (2026d). *Bucket locations*. Cloud Storage documentation. https://docs.cloud.google.com/storage/docs/locations

Google Cloud. (2026e). *GPU regions and zones*. Compute Engine documentation. https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones

Google Cloud. (2026f). *Use IAP for TCP forwarding*. Identity-Aware Proxy documentation. https://docs.cloud.google.com/iap/docs/using-tcp-forwarding

Instituto Politécnico Nacional, Escuela Superior de Cómputo. (2026). *Práctica 6: Gestión de máquinas virtuales en la nube* [Guía de práctica]. Sistemas Distribuidos.

> Nota: las páginas de Google Cloud se consultaron el 29 de noviembre de 2026; en el reporte Word se añadirá "Recuperado el 29 de noviembre de 2026" donde la fuente no tenga fecha de publicación. `[PENDIENTE: confirmar año y fecha de cada página al citar; agregar las fuentes de Juan para las Act. 3 a 5]`