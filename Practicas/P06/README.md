# Práctica 6 — Gestión de Máquinas Virtuales en la Nube

**Sistemas Distribuidos · ESCOM-IPN · Grupo 7CV1 · Semestre 27/1 · Equipo 2**
**Profesor:** Rodrigo Ojeda Santillán
**Proveedor usado:** Google Cloud (el PDF indica Oracle Cloud; el profesor autorizó usar la nube que el equipo pudiera)

| Integrante | Boleta | GitHub |
|---|---|---|
| Mendieta Gonzalez Diego | 2024630077 | [DiegxMG](https://github.com/DiegxMG) |
| Mirón Xochipa Juan Antonio | 2020630680 | [Johnny06spider](https://github.com/Johnny06spider) |

Repositorio: <https://github.com/DiegxMG/SD-Equipo2> · Enunciado: `Practicas/P06/Practica6_GestionVMs_Nube.pdf`

---

## 1. Avance

| Parte | Responsable | Puntos | Estado |
|---|---|---|---|
| Preparación y verificación de condiciones de GCP (cuenta, presupuesto) | Diego | — | ☑ |
| Act. 1 — VM en la nube | Diego | 20 | ☑ |
| Act. 2 — Redes y comunicación entre VMs | Diego | 25 | ☑ |
| Act. 3 — Respaldos y recuperación | Juan | 20 | ☑ |
| Act. 4 — Análisis comparativo | Juan | 20 | ☑ |
| Act. 5 — Ensayo integrador | Juan | 15 | ☑ |
| Integración: README, reporte Word, evidencias, referencias, Uso de IA, limpieza | Diego | — | ☑ |

## 2. Introducción y alcance

Esta práctica pide crear y administrar máquinas virtuales en una nube pública: aprovisionar VMs, configurar una red virtual con subred pública y privada, comunicar las VMs entre sí, respaldar y comparar proveedores. El PDF está redactado para Oracle Cloud Infrastructure (OCI). Aquí se hace el equivalente en **Google Cloud (GCP)**, usando Compute Engine, VPC, reglas de firewall y Cloud Storage.

No se despliega el acortador de URLs del proyecto final en esta práctica. Solo se usa como referencia en el análisis cuando aporte a una respuesta concreta.

## 3. Decisiones y desviaciones respecto al PDF

| # | PDF (OCI) | Esta práctica (GCP) | Motivo |
|---|---|---|---|
| 1 | Oracle Cloud, tier Always Free | Google Cloud: crédito de bienvenida + Free Tier | Autorizado por el profesor |
| 2 | VM ARM Ampere A1 + VM x86 Micro | Dos VMs `e2-micro` (x86) | El Free Tier de GCP no incluye ARM; no se hizo prueba con VM ARM |
| 3 | VCN `vcn-practica4` | VPC `vpc-practica6` | El PDF dice "practica4" en una práctica 6; se nombró según la práctica actual (ver sección 5) |
| 4 | Subred pública/privada con Internet Gateway y NAT Gateway | Subred `subnet-publica` (VM con IP externa) y `subnet-privada` (VM sin IP externa) | En GCP "pública/privada" depende de la IP externa y de las reglas, no de un tipo de subred |
| 5 | Security Lists / NSG | Reglas de firewall de VPC con etiquetas de red (`web`, `backend`) | Equivalente en GCP |
| 6 | Copiar la llave privada a la VM para hacer SSH entre VMs | Reenvío de agente SSH (`ssh -A`) desde Cloud Shell | La llave privada nunca sale de Cloud Shell |
| 7 | OCI CLI + Object Storage | `gcloud storage` + Cloud Storage | Equivalente en GCP |
| 8 | Backup de boot volume con política Silver | Snapshot de disco + programación de snapshots | Equivalente en GCP |
| 9 | Región cercana (Querétaro si existe) | `us-central1` (zona `us-central1-a`) | El Free Tier de VM y de Cloud Storage solo aplica en regiones de EE. UU. y coincide con la guía `docs/DESPLIEGUE_GCP.md` del proyecto final (ver sección 4.3) |

## 4. Verificación de condiciones (consultado el 29/nov/2026)

Las cifras del PDF **no** se tomaron como correctas. Lo siguiente viene de documentación oficial de Google Cloud, consultada el 29 de noviembre de 2026 antes de crear recursos. Google puede cambiar el Free Tier con 30 días de aviso.

### 4.1 Prueba gratuita y Free Tier

- La prueba gratuita da **$300 USD de crédito válidos por 90 días**. Al terminar el plazo o gastar el crédito, la cuenta de facturación de prueba se cierra, los recursos se detienen y, tras 30 días de gracia, se eliminan si no se pasa a cuenta de pago (Google Cloud, 2026a).
- Es elegible quien nunca ha sido usuario de pago de Google Cloud, Maps Platform o Firebase y no ha usado antes la prueba (Google Cloud, 2026a).
- Se pide un medio de pago para verificar identidad; Google hace una retención temporal que no es un cargo (Google Cloud, 2026a).
- Durante la prueba hay restricciones: sin GPUs, sin solicitar aumento de cuota y sin VMs con imágenes de Windows Server (Google Cloud, 2026a).
- **Compute Engine Free Tier:** 1 VM `e2-micro` no interrumpible por mes, **solo en `us-west1`, `us-central1` o `us-east1`**, más 30 GB-mes de disco persistente estándar y 1 GB de salida de datos desde Norteamérica. El límite es por horas del mes, no por número de instancias, y se suma entre regiones (Google Cloud, 2026a). Dos `e2-micro` encendidas a la vez consumen horas al doble de ritmo.
- **Cloud Storage Free Tier:** 5 GB-mes de almacenamiento regional **solo en regiones de EE. UU.** (`us-east1`, `us-west1`, `us-central1`) (Google Cloud, 2026a). Un bucket en Querétaro no entra en ese beneficio.
- Cloud Shell es gratuito e incluye 5 GB de disco persistente (Google Cloud, 2026a).
- Los límites del Free Tier no se acumulan de un mes a otro y no tienen fecha de fin, pero Google puede cambiarlos con 30 días de aviso (Google Cloud, 2026a).
- Pasar a cuenta de pago ("Activate") termina la prueba y habilita el cobro de lo que exceda el crédito y el Free Tier (Google Cloud, 2026a). El equipo no activó la cuenta de pago.

### 4.2 Costos considerados

- **Cloud NAT** se cobra por hora de puerta de enlace por VM, por hora de IP externa y por GiB procesado (Google Cloud, 2026b). **Esta práctica no lo usa**: la VM privada no necesita internet porque el servicio de base de datos usa solo Python estándar.
- Disco, snapshots, imágenes y buckets fuera del Free Tier se cobran. No se calculó una tarifa exacta por recurso: el consumo se cubrió con el crédito de la prueba y se vigiló con el presupuesto descrito en la sección 4.4.
- El documento del Free Tier aclara que la `e2-micro` gratuita no paga IP externa (Google Cloud, 2026c). En esta práctica solo `vm-web-01` tiene IP externa efímera; `vm-backend-01` se creó sin IP externa.
- **No se garantiza costo cero.** La protección real fue: cuenta de facturación de tipo *Free trial* (no se cobra), alerta de presupuesto, VMs apagadas cuando no se usan y limpieza al final.

### 4.3 Región

- Querétaro (`northamerica-south1`) existe y tiene tres zonas (Google Cloud, 2026d). No tiene GPUs disponibles (Google Cloud, 2026e).
- El beneficio gratuito de VM y de Cloud Storage solo aplica en regiones de EE. UU. (Google Cloud, 2026a).
- **Opciones evaluadas:**
  - **A: `us-central1`.** Entra en el Free Tier y coincide con la guía `docs/DESPLIEGUE_GCP.md` del proyecto final. Querétaro se menciona solo en el análisis de las Act. 4 y 5.
  - **B: `northamerica-south1`.** Coincide con lo trabajado en la P04 y con el contexto de México, pero consume crédito.
- **Región elegida: opción A, `us-central1` (zona `us-central1-a`).** Todos los recursos de la práctica se crearon ahí.

### 4.4 Cuenta de facturación y presupuesto

Antes de crear recursos se revisó *Billing → Overview*:

| Dato | Valor observado |
|---|---|
| Tipo de cuenta | *Free trial account* |
| Crédito de bienvenida | MXN 5,344 |
| Días restantes | 35 al momento de la captura (vence el 4 de enero de 2027) |
| Gasto neto | $0.00 ($0.13 cubiertos por el crédito) |

Además se creó un presupuesto mensual llamado `P06` de **$5.00** en la cuenta de facturación, con alertas al 50 %, 90 % y 100 % del monto. Al momento de la captura el uso era de $0.00 de $5.00. Las alertas avisan; no detienen los recursos.

Evidencias: `evidencias/P06/P06_G_01_tipo_cuenta_facturacion.png` y `evidencias/P06/P06_G_02_presupuesto_alerta.png`.

## 5. Observaciones al PDF (señaladas, **no** modificadas)

1. **Nombre de la red:** Act. 1, Paso 1 pide `vcn-practica4` en la práctica 6.
2. **Práctica de VirtualBox:** la Act. 1 (pregunta c) y los requisitos previos mencionan la Práctica 3 como la de VM locales con VirtualBox. En nuestro repo la práctica de virtualización es la **P05** y la P03 trata modelos de servicio y despliegue. **Confirmado:** además de Docker y Kind (Actividades 2 y 3), en la Actividad 1 de la **P05** sí se creó una VM local (`ubuntu-p05`, Ubuntu Server 24.04.5 LTS, 2 vCPU, 2 GB de RAM, disco dinámico de 20 GB y red NAT) utilizando **Oracle VirtualBox 7.2.16**, por lo que la comparación de la Act. 1 (pregunta c) debe referirse a esa actividad de la P05.
3. **Fechas desactualizadas:** el encabezado dice "Marzo 2026" y el marco teórico dice estar actualizado a marzo de 2026, pero la portada dice "Octubre 2026". Hoy es noviembre de 2026. Las cifras de mercado y los datos de proveedores pueden estar viejos.
4. **Paginación:** todas las páginas dicen "Página 6 de 11" aunque el PDF tiene 14.
5. **Cifras no verificadas del PDF:** límites Always Free de OCI, porcentajes de mercado, "4 VMs ARM / 24 GB", "$300 por 30 días" en OCI, y "160 OCPUs / 1 TB" en Ampere A1. Como se usa GCP, solo importan para la Act. 4. **Verificado (7/dic/2026):** en agosto de 2026 OCI redujo el límite *Always Free* de `VM.Standard.A1.Flex` para cuentas puramente gratuitas de 4 OCPUs / 24 GB RAM a **2 OCPUs / 12 GB RAM** (1,500 OCPU-h/mes), manteniendo las 2 `E2.1.Micro`, los $300 USD por 30 días de crédito inicial y el tope de 160 OCPUs / 1 TB en instancias *bare-metal* Ampere A1 (`BM.Standard.A1.160`). En cuota de mercado (Synergy Research Group, cierre 2025): AWS ~29–30 %, Azure ~20–21 %, Google Cloud ~13–14 % y OCI ~3 % (ver Sección 10.1).
6. **Tabla 3.2, fila "Procesador ARM" de Google:** dice "Axion (T2A)". T2A es otra serie de Google distinta de Axion. **Verificado (7/dic/2026):** la serie **Tau T2A** utiliza procesadores **Ampere Altra**, mientras que **Google Axion** (Arm Neoverse V2, lanzado en 2024) impulsa la serie **`C4A`** (ver Sección 10.1).
7. **Tabla 3.2, fila "Imagen de SO" de Google:** dice "Machine Image". En GCP una *image* y una *machine image* son recursos distintos. **Verificado (7/dic/2026):** el equivalente directo a una AMI / imagen de SO es una **Custom Image** (o *OS Image*); una **Machine Image** captura la VM completa (todos sus discos, metadatos y configuración de instancia) (ver Sección 10.1).
8. **Fechas de regiones en México (sección 3.7.5):** conviene verificar la fecha de AWS ("mayo de 2025") y de Azure ("2023"). **Verificado (7/dic/2026):** las fechas oficiales de disponibilidad general (*GA*) son **mayo de 2024** para Azure `Mexico Central` (no 2023) y **14 de enero de 2025** para AWS `mx-central-1` (no mayo de 2025); además, OCI Querétaro abrió en julio de 2022, OCI Monterrey en octubre de 2023 y GCP Querétaro (`northamerica-south1`) el 5 de diciembre de 2024 (ver Sección 10.1).
9. **Act. 3, Paso 3:** dice "Detalla la VM" (probable error por "Detén"). Se interpreta como detenerla.
10. **Act. 3, Paso 4:** sube `/var/log/syslog`, que puede no existir en la imagen elegida. Se usa un archivo de prueba propio. **Aplicado:** en la Sección 9.5 se generó y subió `prueba_p06.log` (74 bytes) a Cloud Storage verificando su integridad mediante `md5_hash` y `crc32c_hash`.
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
| Respaldo de disco | Volume backup (política Silver) | Snapshot + Snapshot schedule (`politica-silver-semanal`) |
| Imagen propia | Custom image | Custom image (`img-vm-web-01`) |
| Almacenamiento de objetos | Object Storage | Cloud Storage (bucket regional en `us-central1`) |
| Terminal en el navegador | Cloud Shell | Cloud Shell |

### 6.2 Nombres y rangos

| Recurso | Nombre | Valor |
|---|---|---|
| VPC | `vpc-practica6` | modo personalizado, enrutamiento regional |
| Subred pública | `subnet-publica` | `10.0.0.0/24` (`us-central1`) |
| Subred privada | `subnet-privada` | `10.0.1.0/24` (`us-central1`) |
| VM web | `vm-web-01` | `e2-micro`, zona `us-central1-a`, etiqueta `web`, IP externa efímera |
| VM backend | `vm-backend-01` | `e2-micro`, zona `us-central1-a`, etiqueta `backend`, **sin** IP externa |
| IP privada web | — | `10.0.0.2` |
| IP privada backend | — | `10.0.1.2` |

### 6.3 Diagrama de arquitectura (versión en texto)

```mermaid
flowchart LR
  I([Internet]) -->|HTTP 80| FW1{{fw-allow-http<br/>etiqueta web}}
  subgraph VPC["vpc-practica6"]
    subgraph PUB["subnet-publica 10.0.0.0/24"]
      W["vm-web-01<br/>nginx<br/>IP privada 10.0.0.2"]
    end
    subgraph PRIV["subnet-privada 10.0.1.0/24"]
      B["vm-backend-01<br/>servicio SQLite :8080<br/>sin IP externa<br/>IP privada 10.0.1.2"]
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

Abrir Cloud Shell desde la consola. Todo lo siguiente se ejecuta ahí. **No se incluyen en este documento el ID del proyecto ni la IP pública real.**

```bash
gcloud config set project TU_ID_DE_PROYECTO
export REGION=us-central1
export ZONE=${REGION}-a            # zona usada para todas las VMs
gcloud services enable compute.googleapis.com iap.googleapis.com
gcloud compute images list --filter="family~'^debian-1[0-9]$'" --format="value(family)" | sort -u
export IMG_FAMILY=debian-12        # familia usada (Debian 12)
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

**Resultado:** `vpc-practica6` quedó en modo de subredes personalizado y con enrutamiento regional. `subnet-publica` (`10.0.0.0/24`) y `subnet-privada` (`10.0.1.0/24`) se crearon en `us-central1`.

Evidencia: `evidencias/P06/P06_A1_01_vpc_subredes.png`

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

**Resultado:**

| VM | Tipo | Zona | Etiqueta | IP privada | IP externa |
|---|---|---|---|---|---|
| `vm-web-01` | `e2-micro` | `us-central1-a` | `web` | `10.0.0.2` | Efímera |
| `vm-backend-01` | `e2-micro` | `us-central1-a` | `backend` | `10.0.1.2` | Ninguna |

Ambas VMs quedaron en ejecución.

Evidencias: `evidencias/P06/P06_A1_02_vms_running.png` y `evidencias/P06/P06_A1_07_backend_sin_ip_publica.png`

### 7.4 Conexión SSH y hardware (Paso 3)

```bash
gcloud compute ssh vm-web-01 --zone=$ZONE
# dentro de la VM:
lscpu
free -h
df -h
uname -m
```

**Resultado en `vm-web-01`:**

| Dato | Valor |
|---|---|
| Arquitectura (`uname -m`) | `x86_64` |
| CPU | 2 vCPU, `Intel(R) Xeon(R) CPU @ 2.20GHz`, hipervisor `KVM` |
| RAM (`free -h`) | `969Mi` totales, `616Mi` disponibles |
| Disco (`df -h`) | `/dev/sda1` de `9.7G`: `2.1G` usados, `7.1G` disponibles |
| Sistema | Debian 12 con kernel `6.1.192-2` (familia `debian-12`) |

Evidencia: `evidencias/P06/P06_A1_03_ssh_lscpu_free.png`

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
curl -sS -m 5 -o /dev/null -w "%{http_code}\n" http://$WEB_IP   # timeout sin regla

gcloud compute firewall-rules create fw-allow-http \
  --network=vpc-practica6 --direction=INGRESS --action=allow --rules=tcp:80 \
  --source-ranges=0.0.0.0/0 --target-tags=web

curl -sS -m 5 -o /dev/null -w "%{http_code}\n" http://$WEB_IP   # 200
```

**Resultados:**

| Prueba | Resultado observado |
|---|---|
| HTTP a `vm-web-01` sin regla | Timeout: `Connection timed out after 5002 milliseconds`, código `000` |
| HTTP tras crear `fw-allow-http` (TCP 80 desde `0.0.0.0/0` hacia la etiqueta `web`) | HTTP `200` |
| Navegador a la IP externa | Se mostró la página de bienvenida de nginx |

Evidencias: `evidencias/P06/P06_A1_04_nginx_sin_regla_timeout.png`, `evidencias/P06/P06_A1_05_firewall_http.png` y `evidencias/P06/P06_A1_06_nginx_navegador.png`

### 7.6 Preguntas de reflexión

**a) ARM vs x86 y por qué Oracle regala más ARM**

La VM creada en GCP es x86: `lscpu` reportó 2 vCPU `Intel(R) Xeon(R) CPU @ 2.20GHz` sobre KVM, con `969Mi` de RAM total. Según la tabla comparativa de la Act. 4 (sección 10.2), la `e2-micro` usa vCPU compartidas. En esta práctica no se creó una VM ARM, así que no hay una medición propia de rendimiento ARM y la comparación se apoya en los datos verificados de la sección 10.1: OCI ofrece capacidad ARM (`VM.Standard.A1.Flex`, Ampere Altra) dentro de Always Free. Esa cuota era de 4 OCPUs / 24 GB en el PDF y, según la verificación de la Act. 4, se redujo en agosto de 2026 a 2 OCPUs / 12 GB (Wiggers, 2026). Aun así, es bastante más capacidad que la única `e2-micro` de 1 GB que da el Free Tier de GCP. Sobre el motivo, el equipo solo puede plantear una hipótesis, porque no se encontró una fuente oficial que lo declare: ofrecer ARM gratis atrae desarrolladores y fomenta que el software se compile para esa arquitectura, lo que favorece la adopción de la plataforma. La ventaja técnica que la Act. 4 atribuye a ARM es una mejor relación precio-rendimiento y menor consumo energético (sección 10.4b).

**b) Acceso a nginx sin la regla**

Sin la regla, la petición expiró con timeout (código `000`) aunque nginx estaba activo en la VM. La VPC aplica reglas implícitas que **deniegan todo el tráfico de entrada** y permiten el de salida, por lo que el puerto 80 permaneció cerrado hasta crear `fw-allow-http`, dirigida solo a las VMs con la etiqueta `web`. Tras crearla, la misma petición devolvió `200`. Este modelo de "denegar todo por defecto" reduce la superficie de ataque porque solo se expone lo que se abre de forma explícita, que es el principio de mínimo privilegio. En la práctica, además, el SSH se limitó al rango de IAP en lugar de abrir el puerto 22 a internet.

**c) Crear una VM en la nube vs. VirtualBox**

En la P05 se creó `ubuntu-p05` en VirtualBox 7.2.16 con un asistente local, 2 vCPU, 2 GB de RAM, disco dinámico de 20 GB y red NAT. En GCP se creó `vm-web-01` con un comando `gcloud`, con 2 vCPU compartidas, `969Mi` de RAM visibles y un disco de 10 GB.

*Diferencias:*
- El hardware es del proveedor y no del equipo del estudiante, y la VM corre sobre KVM en lugar de un hipervisor Tipo 2 en Windows.
- La red es definida por software: la VM recibió una IP privada de una subred de la VPC (`10.0.0.2`) y una IP externa efímera, y el acceso desde internet dependió de reglas de firewall, mientras que en VirtualBox se usó NAT local.
- El acceso es remoto por SSH (con `gcloud compute ssh`) y no por la consola de la ventana del hipervisor.
- Los recursos se facturan por uso o se descuentan del crédito (en esta práctica, gasto neto $0.00), mientras que VirtualBox no genera cobro.

*Similitudes:* ambas VMs parten de una imagen de Ubuntu o Debian, se administran por línea de comandos y se instalan paquetes con `apt` (nginx se instaló igual en las dos).

---

## 8. Actividad 2 — Redes y comunicación entre VMs (25 pts) · Diego

### 8.1 Analizar la topología (Paso 1)

```bash
gcloud compute networks describe vpc-practica6
gcloud compute networks subnets list --network=vpc-practica6
gcloud compute firewall-rules list --filter="network:vpc-practica6"
gcloud compute routes list --filter="network:vpc-practica6"
```

**Resultado:**

| Elemento | Observado |
|---|---|
| VPC | `vpc-practica6`, modo personalizado, enrutamiento regional |
| Subredes | `subnet-publica` `10.0.0.0/24` y `subnet-privada` `10.0.1.0/24`, ambas en `us-central1` |
| Reglas de ingreso al iniciar la Act. 2 | `fw-allow-ssh-iap` (TCP 22 desde `35.235.240.0/20`) y `fw-allow-http` (TCP 80 hacia la etiqueta `web`), más las reglas implícitas de la VPC |
| Ruta por defecto | `0.0.0.0/0` hacia `default-internet-gateway`, prioridad 1000 |
| Rutas locales | `10.0.0.0/24` y `10.0.1.0/24`, prioridad 0 |

En GCP la ruta por defecto hacia internet pertenece a la VPC completa, no a una subred. Lo que hace "privada" a `subnet-privada` es que su VM no tiene IP externa y no hay NAT. Esto difiere de OCI, donde cada subred tiene su propia tabla de rutas.

Evidencia: `evidencias/P06/P06_A2_01_topologia_cli.png`

### 8.2 Ping entre VMs (Paso 2)

```bash
BACK_IP=$(gcloud compute instances describe vm-backend-01 --zone=$ZONE \
  --format='get(networkInterfaces[0].networkIP)')
echo $BACK_IP    # IP privada: 10.0.1.2
gcloud compute ssh vm-web-01 --zone=$ZONE
# dentro de vm-web-01:
ping -c 4 10.0.1.2       # falla: aún no hay regla ICMP
exit
```

```bash
gcloud compute firewall-rules create fw-allow-icmp-internal \
  --network=vpc-practica6 --direction=INGRESS --action=allow --rules=icmp \
  --source-ranges=10.0.0.0/16
gcloud compute ssh vm-web-01 --zone=$ZONE --command="ping -c 4 10.0.1.2"
```

**Resultados:**

| Prueba | Resultado observado |
|---|---|
| Ping a `10.0.1.2` sin regla ICMP | `100% packet loss` |
| Ping tras crear `fw-allow-icmp-internal` | `0% packet loss`; RTT mín/prom/máx: `0.254 / 0.705 / 1.924 ms` |

Evidencias: `evidencias/P06/P06_A2_02_ping_sin_regla.png` y `evidencias/P06/P06_A2_03_ping_ok.png`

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
ssh 10.0.1.2 "hostname; hostname -I"
```

**Resultado:** con la regla `fw-allow-ssh-web-to-backend` (TCP 22 desde `10.0.0.0/24` hacia la etiqueta `backend`) y el reenvío de agente (`ssh -A`), la conexión desde `vm-web-01` a `10.0.1.2` funcionó y devolvió `vm-backend-01` y `10.0.1.2`.

Notas de seguridad:
- No se copió `~/.ssh/google_compute_engine` a ninguna VM.
- Mientras la sesión con `-A` esté abierta, un administrador de `vm-web-01` podría usar el agente. Es aceptable en un laboratorio; la sesión se cerró al terminar.
- Respaldo previsto: acceso a `vm-backend-01` con `gcloud compute ssh vm-backend-01 --zone=$ZONE --tunnel-through-iap`. No fue necesario usarlo porque el reenvío de agente funcionó.

Evidencia: `evidencias/P06/P06_A2_04_ssh_web_a_backend.png`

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
gcloud compute ssh vm-web-01 --zone=$ZONE --command="curl -sS -m 5 http://10.0.1.2:8080"   # falla por timeout

gcloud compute firewall-rules create fw-allow-db-web-to-backend \
  --network=vpc-practica6 --direction=INGRESS --action=allow --rules=tcp:8080 \
  --source-ranges=10.0.0.0/24 --target-tags=backend

gcloud compute ssh vm-web-01 --zone=$ZONE --command="curl -sS -m 5 http://10.0.1.2:8080"   # JSON con el contador
```

**Resultados:**

| Prueba | Resultado observado |
|---|---|
| `curl` a `http://10.0.1.2:8080` sin regla | Timeout (`5001 ms`) |
| `curl` tras crear `fw-allow-db-web-to-backend` (TCP 8080 desde `10.0.0.0/24` hacia `backend`) | `{"servicio": "sqlite-backend", "visitas": 1}` en la primera consulta y, en consultas posteriores, `visitas` con valores `3` y `4` |

El contador crece entre peticiones porque cada solicitud inserta una fila en SQLite y devuelve el total de filas.

Evidencias: `evidencias/P06/P06_A2_05_servicio_sin_regla.png` y `evidencias/P06/P06_A2_06_servicio_ok.png`

### 8.5 Diagrama de arquitectura (Paso 4)

Diagrama final con la VPC `vpc-practica6`, sus dos subredes y CIDR, las VMs con IP privada (sin mostrar la IP pública), las reglas de firewall principales, la ruta por defecto hacia internet y el flujo Internet → nginx → servicio SQLite.

![Diagrama de arquitectura de vpc-practica6](evidencias/P06/P06_A2_07_diagrama_arquitectura.jpg)

Archivo: `evidencias/P06/P06_A2_07_diagrama_arquitectura.jpg`

### 8.6 Preguntas de reflexión

**a) Base de datos en subred privada**

En la práctica, `vm-backend-01` no tiene IP externa y solo recibe tráfico de la subred pública (`10.0.0.0/24`) por el puerto 8080, abierto de forma explícita con `fw-allow-db-web-to-backend`. Sin esa regla, la prueba con `curl` expiró, lo que muestra que el servicio no era alcanzable desde `vm-web-01`. Con IP pública, la VM quedaría expuesta a escaneos y ataques de fuerza bruta y dependería de una sola regla de firewall bien escrita. Mantenerla en la subred privada aplica defensa en profundidad: aunque la capa web se comprometa, el atacante todavía debe pasar por reglas que limitan origen, puerto y etiqueta. También tiene un costo operativo: sin NAT, la VM privada no puede descargar paquetes de internet, por eso el servicio usó solo la biblioteca estándar de Python y el acceso de administración se hizo por el túnel IAP.

**b) Security List vs. NSG**

Según el enunciado de la práctica (Instituto Politécnico Nacional, Escuela Superior de Cómputo, 2026), en OCI las Security Lists actúan a nivel de subred y los NSG a nivel de instancia o grupo de recursos. En OCI conviene usar NSG para microsegmentar por rol de carga (por ejemplo, web y base de datos) y dejar las Security Lists para reglas generales de toda la subred. En GCP no existe ese nivel de subred: las reglas de firewall pertenecen a la VPC y se dirigen a las VMs mediante etiquetas de red o cuentas de servicio. En esta práctica se usaron las etiquetas `web` y `backend` para que `fw-allow-http` solo afecte a la VM web y `fw-allow-db-web-to-backend` y `fw-allow-ssh-web-to-backend` solo a la VM backend, que es el equivalente funcional de un NSG por rol.

**c) VPC global (GCP) vs. VPC/VCN regional**

Una VPC de GCP es un recurso global con subredes regionales, mientras que, según el enunciado, AWS, Azure y OCI usan redes regionales. Esta práctica solo utilizó una región (`us-central1`), por lo que no se probó la comunicación entre regiones y lo siguiente es un análisis, no una medición.
- **Ventajas de la VPC global:** una sola red y un solo conjunto de reglas pueden abarcar varias regiones, y las VMs de distintas regiones se comunican por IP privada sin configurar interconexiones entre redes. Esto simplifica las arquitecturas multirregión y la recuperación ante desastres.
- **Desventajas:** una regla mal escrita puede afectar a recursos de todas las regiones, y el aislamiento entre regiones debe diseñarse con etiquetas, reglas o VPC separadas. Con redes regionales, la separación entre regiones es el comportamiento por defecto y comunicarlas exige una conexión explícita, lo cual añade trabajo pero también reduce el alcance de un error.

---

## 9. Actividad 3 — Respaldos y recuperación (20 pts) · Juan

Todas las operaciones se ejecutaron en **Google Cloud (GCP)** en la región `us-central1` y zona `us-central1-a` (dentro del Free Tier), partiendo del disco de arranque de `vm-web-01` (previamente detenida para garantizar consistencia del respaldo) y de la red `vpc-practica6`.

### 9.1 Configuración inicial en Cloud Shell

```bash
gcloud config set project TU_ID_DE_PROYECTO
export REGION=us-central1
export ZONE=us-central1-a
```

### 9.2 Snapshot manual del disco de arranque (Paso 1)

Equivalente en GCP al *Boot Volume Backup* manual de OCI. En GCP las instantáneas de discos persistentes son **incrementales por diseño** (la primera copia todos los bloques usados y las posteriores solo almacenan los cambios).

```bash
gcloud compute snapshots create snap-vm-web-01-manual \
  --source-disk=vm-web-01 \
  --source-disk-zone=$ZONE \
  --storage-location=$REGION
```

- **Resultado observado:** Se creó `snap-vm-web-01-manual` en estado listo (*Ready*) en la ubicación regional `us-central1`, con un tamaño de **704.02 MB** (6 de diciembre de 2026).
- **Evidencia:** `evidencias/P06/P06_A3_01_snapshot_manual.png`

### 9.3 Programación de snapshots — Equivalente a política Silver (Paso 2)

Para replicar la política *Silver* de OCI (respaldo semanal con retención de 4 semanas), se creó una política de programación de instantáneas (`snapshot-schedule`) en `us-central1` cada domingo a las 03:00 UTC con retención de 28 días y se vinculó al disco de `vm-web-01`.

```bash
gcloud compute resource-policies create snapshot-schedule politica-silver-semanal \
  --region=$REGION \
  --max-retention-days=28 \
  --on-source-disk-delete=keep-auto-snapshots \
  --start-time=03:00 \
  --weekly-schedule=sunday \
  --storage-location=$REGION

gcloud compute disks add-resource-policies vm-web-01 \
  --zone=$ZONE \
  --resource-policies=politica-silver-semanal
```

- **Resultado observado:** Política `politica-silver-semanal` activa en `us-central1 (Iowa)` con frecuencia semanal (domingos entre 3:00 a.m. y 4:00 a.m. UTC) y asignada correctamente al disco `vm-web-01`.
- **Evidencia:** `evidencias/P06/P06_A3_02_snapshot_programado.png`

### 9.4 Custom Image y despliegue de `vm-web-02` (Paso 3)

Se generó una imagen personalizada (*Custom Image*) a partir de `snap-vm-web-01-manual` y se aprovisionó una nueva instancia `vm-web-02` en `subnet-publica` con la etiqueta `web` para heredar las reglas de firewall de `vpc-practica6`.

```bash
gcloud compute images create img-vm-web-01 \
  --source-snapshot=snap-vm-web-01-manual \
  --storage-location=$REGION

gcloud compute instances create vm-web-02 \
  --zone=$ZONE \
  --machine-type=e2-micro \
  --network=vpc-practica6 \
  --subnet=subnet-publica \
  --tags=web \
  --image=img-vm-web-01 \
  --no-service-account --no-scopes
```

- **Resultado observado:** La imagen `img-vm-web-01` (arquitectura `x86-64`, ubicación `us-central1 (Iowa)`) quedó lista y permitió crear `vm-web-02`. Al acceder por HTTP a la IP externa de `vm-web-02`, **nginx respondió de inmediato con la página de bienvenida** sin requerir ninguna instalación ni configuración adicional.
- **Evidencias:** `evidencias/P06/P06_A3_03_custom_image.png` y `evidencias/P06/P06_A3_04_vm_web_02_nginx.png`

### 9.5 Cloud Storage e integridad de archivo (Paso 4)

Siguiendo la observación 10 de la sección 5, en lugar de `/var/log/syslog` se generó un archivo de prueba propio (`prueba_p06.log`), se subió a un bucket regional en `us-central1` y se verificó su integridad comparando los hashes locales contra los metadatos del objeto en GCP.

```bash
export BUCKET="p06-respaldos-juan-$(date +%s)"
gcloud storage buckets create gs://$BUCKET --location=$REGION

echo "Archivo de prueba Practica 6 - Equipo 2 - $(date)" > prueba_p06.log
gcloud storage cp prueba_p06.log gs://$BUCKET/logs/prueba_p06.log

md5sum prueba_p06.log
gcloud storage hash prueba_p06.log
gcloud storage objects describe gs://$BUCKET/logs/prueba_p06.log \
  --format="yaml(name,size,md5_hash,crc32c_hash)"
```

- **Resultado observado:** El bucket `p06-respaldos-juan-1796563630` (`us-central1`, clase *Standard*, acceso no público) almacenó `logs/prueba_p06.log` (**74 bytes**). Los hashes locales (`crc32c_hash: HVqfrQ==` y `md5_hash: F1Rtz8J+x/Zq0mfQuivGgQ==`, equivalente en hexadecimal a `17546dcfc27ec7f66ad267d0ba2bc681`) coincidieron carácter por carácter con los metadatos reportados por GCP, comprobando la integridad del archivo. Al finalizar las capturas se eliminó el bucket (`gcloud storage rm -r gs://$BUCKET`).
- **Evidencias:** `evidencias/P06/P06_A3_05_bucket_archivo.png` y `evidencias/P06/P06_A3_06_integridad_hash.png`

### 9.6 Preguntas de reflexión

**a) Boot Volume Backup (Snapshot) vs. Custom Image:**  
Un **Snapshot** (o *Boot Volume Backup* en OCI) es una copia puntual e incremental del estado de un disco en un momento específico, optimizada para **respaldo y recuperación ante fallas** (corrupción de datos, errores de actualización o borrado accidental) y para automatizarse mediante políticas periódicas. Una **Custom Image** (imagen personalizada) es una plantilla completa e inmutable del sistema operativo junto con el software y configuraciones preinstaladas (como `nginx` en esta práctica), diseñada para **aprovisionar múltiples instancias idénticas** de forma rápida y repetible (por ejemplo, en despliegues de autoescalado o ambientes de pruebas). En resumen: los snapshots protegen datos e historial de un disco; las imágenes estandarizan y replican servidores nuevos.

**b) Estrategia de Disaster Recovery (DR) considerando RPO y RTO:**  
El **RPO** (*Recovery Point Objective*) define la pérdida máxima de datos tolerable (hacia atrás en el tiempo), mientras que el **RTO** (*Recovery Time Objective*) define el tiempo máximo aceptable para restablecer el servicio tras una caída. Para una aplicación crítica en la nube, una estrategia robusta combina varias capas:
- **Imágenes personalizadas (Custom Images)** actualizadas con la configuración base del servidor para reducir el **RTO** a minutos al recrear VMs sin reinstalar software.
- **Snapshots automatizados frecuentes** (diarios o cada pocas horas) con **replicación entre regiones** (*Cross-Region Replication* en OCI o snapshots multirregionales/replicación asíncrona de discos en GCP) para protegerse ante la caída completa de una región y acotar el **RPO**.
- **Respaldos continuos de base de datos** (*Point-in-Time Recovery* / réplicas de lectura en otra región) y almacenamiento de volcados/logs en **Object Storage** con versionado, logrando RPO cercanos a segundos/minutos en los datos transaccionales.

**c) Object Storage vs. Block Storage para almacenar respaldos:**  

| Criterio | Object Storage (Cloud Storage / OCI Object Storage) | Block Storage (Persistent Disk / Block Volume) |
|---|---|---|
| **Costo** | Muy bajo por GB-mes, con clases frías (*Nearline*, *Coldline*, *Archive*) para retención a largo plazo. | Más costoso por GB-mes, especialmente en volúmenes SSD de alto rendimiento. |
| **Durabilidad y escalabilidad** | Altísima durabilidad (diseñado para 11 nueves, 99.999999999 %) y capacidad prácticamente ilimitada sin aprovisionar tamaño previo. | Durabilidad ligada al disco/región; requiere definir capacidad y depende de snapshots para copias externas. |
| **Accesibilidad** | Accesible vía HTTP/HTTPS, API REST y CLI desde cualquier ubicación o servicio (no requiere estar montado en una VM). | Debe adjuntarse a una VM específica (usualmente dentro de la misma zona) para leer o escribir datos. |
| **Escenarios de uso** | Respaldos, archivos estáticos, logs, auditoría, *data lakes* y retención histórica. | Discos de arranque de SO, bases de datos transaccionales y cargas que exigen baja latencia y altos IOPS. |

## 10. Actividad 4 — Análisis comparativo (20 pts) · Juan

*Fecha de consulta y verificación de fuentes oficiales: 6 de diciembre de 2026.*

### 10.1 Verificación de observaciones del PDF (Sección 5, puntos 5 a 8)

Antes de completar las tablas se contrastaron contra documentación oficial las imprecisiones detectadas en el enunciado:

- **Obs. 5 (OCI Always Free y participación de mercado):** A mediados de 2026 (anunciado en junio/julio y aplicado desde agosto de 2026), Oracle redujo el límite *Always Free* de `VM.Standard.A1.Flex` (Ampere A1) para cuentas puramente gratuitas de 4 OCPUs / 24 GB RAM a **2 OCPUs / 12 GB RAM** (1,500 OCPU-horas/mes), manteniendo las dos instancias `VM.Standard.E2.1.Micro` (cuentas *Pay-As-You-Go* conservaron los 3,000 OCPU-h). En participación de mercado global (Synergy Research Group, cierre 2025), los «Big Three» concentran ~63 % (AWS ~29–30 %, Azure ~20–21 %, Google Cloud ~13–14 %) mientras Oracle ronda ~3 % con fuerte crecimiento en IA.
- **Obs. 6 (Procesador ARM de Google):** La tabla 3.2 del PDF dice erróneamente «Axion (T2A)». En Google Cloud, la serie **Tau T2A** utiliza procesadores **Ampere Altra**, mientras que **Google Axion** (procesador ARM propio basado en Arm Neoverse V2, lanzado en 2024) impulsa la serie de máquinas **C4A**.
- **Obs. 7 (Imagen de SO en Google Cloud):** La tabla 3.2 del PDF lista *Machine Image* como equivalente de AMI. En GCP, el equivalente directo de una imagen de sistema operativo/disco de arranque (AMI) es una **Custom Image** (o *OS Image*); una **Machine Image** es un recurso distinto que captura la VM completa (disco de arranque, discos adicionales, metadatos y configuración de red/instancia).
- **Obs. 8 (Fechas reales de regiones en México):** El PDF cita fechas imprecisas. Las fechas oficiales de disponibilidad general (*GA*) son: **OCI Querétaro** (`mx-queretaro-1`, julio de 2022) y **OCI Monterrey** (`mx-monterrey-1`, octubre de 2023); **Azure Mexico Central** en Querétaro (**mayo de 2024**, no 2023); **Google Cloud Querétaro** (`northamerica-south1`, **5 de diciembre de 2024**); y **AWS Mexico (Central)** en Querétaro (`mx-central-1`, **14 de enero de 2025**, no mayo de 2025).

---

### 10.2 Tabla 1 — Comparativa de servicios de VMs entre proveedores

| Criterio | AWS EC2 | Azure VMs | GCP Compute Engine | OCI Compute |
|---|---|---|---|---|
| **Market share 2025** *(Synergy Research, cierre 2025)* | ~29–30 % (líder global) | ~20–21 % (segundo lugar) | ~13–14 % (mayor tasa de crecimiento del Top 3) | ~3 % (retador en expansión por IA y bases de datos) |
| **Procesador ARM propio** | **AWS Graviton4** (series `C8g`, `M8g`, `R8g`) | **Azure Cobalt 100** (series `Dpsv6`, `Epsv6`) | **Google Axion** (serie `C4A`; nota: `T2A` usa Ampere Altra, no Axion) | Sin silicio propio; usa **Ampere Altra** (`VM.Standard.A1.Flex`) y **AmpereOne** (`A2`) |
| **VM más pequeña (Always Free)** | Sin VM *Always Free* permanente (plan gratuito temporal / créditos iniciales; antes `t2.micro`/`t3.micro` 12 meses) | Sin VM *Always Free* permanente (750 h/mes de `B1s`/`B2pts v2` solo los primeros 12 meses) | 1 × `e2-micro` (2 vCPU compartidas, 1 GB RAM, 30 GB disco estándar) solo en `us-west1`, `us-central1`, `us-east1` | 2 × `VM.Standard.E2.1.Micro` (1/8 OCPU, 1 GB RAM) + `A1.Flex` ARM hasta **2 OCPUs / 12 GB RAM** (límite ajustado en 2026 para cuentas *Always Free*) |
| **SLA de disponibilidad** | **99.99 %** (≥ 2 AZs en la misma región) / **99.5 %** (instancia individual) | **99.99 %** (Zonas de disponibilidad) / **99.95 %** (Availability Set) / **99.9 %** (VM individual con Premium SSD/Ultra) | **99.99 %** (múltiples zonas en una región; 99.95 % en algunas regiones) / **99.5 %** (instancia individual) | **99.99 %** (≥ 2 dominios de disponibilidad/falla) / **99.95 %** (instancia única) + SLAs de rendimiento y gestionabilidad |
| **Costo VM propósito gral. 2 vCPU / 8 GB (mensual, on-demand, Linux, 730 h)** | ~$70–$81 USD/mes (`m6i.large`: ~$70.08 en `us-east-1`; $81.43 con disco 50 GB en `mx-central-1` según P04) | ~$70–$77 USD/mes (`D2s v5`: ~$70.08 en `East US`; $77.38 solo VM en `Mexico Central` según P04) | ~$49–$59 USD/mes (`e2-standard-2`: ~$48.92 en `us-central1`; ~$58.77 con disco en `northamerica-south1` según P04) | ~$40–$55 USD/mes (`VM.Standard.E4.Flex` / `E5.Flex` 1 OCPU = 2 vCPU + 8 GB RAM; tarifa uniforme global) |
| **Región en México** | **1 región:** Mexico (Central) en Querétaro (`mx-central-1`, abierta ene. 2025, 3 AZs) | **1 región:** Mexico Central en Querétaro (abierta may. 2024, 3 AZs) | **1 región:** Querétaro (`northamerica-south1`, abierta dic. 2024, 3 zonas) | **2 regiones:** Querétaro (`mx-queretaro-1`, jul. 2022) y Monterrey (`mx-monterrey-1`, oct. 2023) |
| **Herramienta IaC nativa** | AWS CloudFormation (y AWS CDK) | Azure Resource Manager (ARM templates) y **Bicep** | Infrastructure Manager (basado en Terraform; reemplazo de Deployment Manager) | OCI Resource Manager (basado en Terraform) |
| **VMs confidenciales** | AWS Nitro Enclaves y EC2 con **AMD SEV-SNP** | Azure Confidential VMs (**AMD SEV-SNP** e **Intel TDX**) | Confidential VMs (**AMD SEV**, **AMD SEV-SNP** e **Intel TDX**) | OCI Confidential Computing (**AMD SEV**) |
| **Instancias GPU (IA)** | Familias `P5` / `P5e` (NVIDIA H100/H200), `P6` (Blackwell), `G6` (L4), más chips propios Trainium2/Inferentia2 | Series `ND H100 v5`, `ND H200 v5`, `ND GB200 v6`, `NC` (A100/H100) | Series `A3` (H100/H200), `A4` (Blackwell), `G2` (L4), además de **Cloud TPUs** | `BM.GPU.H100`, `BM.GPU.H200`, `BM.GPU.B200` (clústeres RDMA de baja latencia) |
| **Kubernetes gestionado** | Amazon EKS | Azure Kubernetes Service (AKS) | Google Kubernetes Engine (GKE Standard y Autopilot) | OCI Kubernetes Engine (OKE) |

---

### 10.3 Tabla 2 — Tendencias emergentes en gestión de VMs cloud

| Pregunta | Respuesta investigada (fuentes 2024–2026) |
|---|---|
| **¿Qué procesador ARM propio lanzó Google para Compute Engine en 2024 y cómo se llama?** | En abril de 2024 Google anunció **Google Axion** (disponibilidad general en octubre de 2024), su primer procesador ARM personalizado para centros de datos basado en la arquitectura **Arm Neoverse V2**. Impulsa las instancias de la serie **C4A** (no T2A, que usa Ampere Altra) y ofrece hasta 50 % mejor rendimiento y 60 % mayor eficiencia energética frente a instancias x86 comparables. |
| **¿Qué ventaja ofrece AMD SEV-SNP sobre el cifrado de datos en reposo tradicional?** | El cifrado en reposo solo protege los datos almacenados en disco; al cargarse en RAM para procesarse, quedan en texto plano y expuestos a un hipervisor comprometido o a ataques físicos de memoria. **AMD SEV-SNP** (*Secure Encrypted Virtualization – Secure Nested Paging*) cifra los **datos en uso** directamente en la memoria RAM con llaves gestionadas por el procesador y añade protección de integridad de memoria (evitando ataques de repetición o remapeo de páginas por parte del hipervisor), además de atestación criptográfica por hardware. |
| **¿Qué es CoreWeave y por qué su crecimiento ha sido extraordinario en 2025–2026?** | **CoreWeave** es un *neocloud* (proveedor especializado exclusivamente en infraestructura GPU para IA, originalmente minero de criptomonedas en 2017) que opera clústeres masivos de GPUs NVIDIA con interconexión InfiniBand de ultra baja latencia. Tras salir a bolsa en Nasdaq en marzo de 2025 (`CRWV`), sus ingresos saltaron de $1.92 mil millones USD (2024) a $5.13 mil millones USD (2025, +168 %), con guía de $13.0–$13.3 mil millones USD para 2026 y una cartera de contratos superior a $130 mil millones USD impulsada por la demanda de hiperescaladores y laboratorios de IA (como Microsoft, Meta y OpenAI). |
| **¿Qué es OpenTofu y por qué surgió como alternativa a Terraform?** | **OpenTofu** es un *fork* 100 % *open-source* y neutral de Terraform gobernado bajo la **Linux Foundation** (con licencia MPL 2.0). Surgió en agosto de 2023 como respuesta de la comunidad y empresas del ecosistema DevOps cuando HashiCorp cambió la licencia de Terraform de MPL 2.0 a **BSL (Business Source License 1.1)**, restringiendo su uso comercial competitivo. Mantiene compatibilidad con HCL, proveedores y archivos de estado de Terraform, añadiendo funciones propias como cifrado nativo del archivo de estado. |
| **¿Cuántas regiones cloud de los «Big 4» existen en México a marzo de 2026?** | Existen **5 regiones** operativas en territorio mexicano de los cuatro grandes proveedores: **4 en Querétaro** —OCI (`mx-queretaro-1`, 2022), Azure (`Mexico Central`, mayo 2024), Google Cloud (`northamerica-south1`, dic. 2024) y AWS (`mx-central-1`, ene. 2025)— más **1 en Monterrey** —OCI (`mx-monterrey-1`, oct. 2023)—. |
| **Como arquitecto cloud de una fintech mexicana que procesa datos bancarios, ¿qué proveedor y región elegirías? (latencia, cumplimiento y costo)** | Elegiría **AWS en la región `mx-central-1` (Querétaro)** como nube primaria, o **Azure en `Mexico Central` (Querétaro)** si la fintech prioriza menor costo inicial y entorno Microsoft. **Justificación:** **(1) Latencia:** en nuestras mediciones de la Práctica 4 desde CDMX, AWS `mx-central-1` logró **27 ms** frente a 113 ms en Virginia (−76.1 %), clave para pasarelas de pago y SPEI; **(2) Cumplimiento regulatorio:** tanto `mx-central-1` como `Mexico Central` cuentan con **3 zonas de disponibilidad**, residencia de datos en México (facilitando el cumplimiento de la LFPDPPP, la Ley Fintech y lineamientos de la CNBV/Banxico) y certificaciones **PCI-DSS** e ISO 27001; **(3) Costo:** en nuestra cotización de la P04 en Querétaro, **Azure** resultó el más económico ($207.42 USD/mes) frente a GCP ($241.30 USD/mes, nota: cotización no estrictamente comparable en todos los rubros) y AWS ($250.55 USD/mes, con precio de S3 pendiente de verificación exacta), brecha que AWS compensa mediante *Savings Plans* y madurez de su ecosistema financiero en México (donde ya operan bancos y casas de bolsa locales). Como estrategia de DR nacional se evaluaría una réplica secundaria en `OCI Monterrey` o una región de respaldo en EE. UU. bajo cifrado con llaves propias (KMS/BYOK). |

---

### 10.4 Preguntas de análisis

**a) Estrategia multi-cloud (87 % de adopción): ventajas, desventajas y herramientas**  
Según los reportes *State of the Cloud* de Flexera (87 %–89 % en 2024–2026, considerando tanto combinaciones de múltiples nubes públicas como nube híbrida), las organizaciones adoptan multi-cloud principalmente por:
- **Ventajas:** reducción del *vendor lock-in* (dependencia de un solo proveedor), capacidad de elegir el mejor servicio de cada nube (*best-of-breed*, por ejemplo BigQuery/GKE en GCP y servicios corporativos en Azure), mayor resiliencia geográfica/regulatoria y mejor poder de negociación comercial.
- **Desventajas:** incremento notable en la **complejidad operativa y de red**, fragmentación de identidad y seguridad (IAM distinto en cada nube), costos elevados de transferencia de datos entre proveedores (*egress*) y necesidad de talento con certificaciones en múltiples plataformas.
- **Herramientas para gestionar infraestructura multi-cloud:**
  1. **Terraform / OpenTofu:** herramientas de Infraestructura como Código (IaC) declarativa basadas en lenguaje HCL. Funcionan mediante *providers* (plugins oficiales que traducen la configuración declarativa a llamadas API de AWS, Azure, GCP u OCI) y un archivo de estado (*state*) que rastrea los recursos desplegados, permitiendo versionar, planificar (`plan`) y aplicar (`apply`) cambios uniformes en varias nubes desde un mismo flujo CI/CD.
  2. **Crossplane (o Kubernetes + Argo CD / Anthos):** Crossplane extiende el plano de control de Kubernetes mediante *Custom Resource Definitions* (CRDs) para aprovisionar y reconciliar continuamente infraestructura cloud (VMs, VPCs, bases de datos) en AWS, Azure y GCP. A diferencia de herramientas basadas en ejecuciones puntuales, opera con un bucle de control continuo que corrige desviaciones (*drift*) automáticamente.

**b) Procesadores ARM vs. x86 en la nube**  
Los procesadores ARM modernos (Graviton4, Cobalt 100, Axion, Ampere) ofrecen entre **20 % y 40 % mejor relación precio-rendimiento** y menor consumo energético gracias a su arquitectura RISC sin *hyper-threading* tradicional (cada vCPU corresponde a un núcleo físico completo).
- **Cargas que más se benefician de ARM:** microservicios nativos de la nube, servidores web y proxies (Nginx, Envoy), APIs en lenguajes interpretados o con JIT/compilación multiplataforma (Go, Python, Node.js, Java, Rust, .NET moderno), bases de datos open-source (PostgreSQL, MySQL, Redis), contenedores Kubernetes y *pipelines* de CI/CD.
- **Cargas que aún requieren x86:** software propietario o legado compilado exclusivamente para `x86_64` sin código fuente disponible, aplicaciones que dependen de instrucciones vectoriales específicas de Intel/AMD (como AVX-512), ciertos sistemas Windows empresariales heredados y algunos motores/drivers especializados de bases de datos comerciales.
- **Factores clave antes de migrar de x86 a ARM:** auditar dependencias nativas y binarios compilados (librerías C/C++), habilitar compilación multiarquitectura de imágenes de contenedores (`docker buildx` para `linux/amd64` y `linux/arm64`), ejecutar pruebas de rendimiento (*benchmarks*) reales bajo carga representativa, verificar agentes de monitoreo/seguridad compatibles con ARM y confirmar disponibilidad de la familia de instancias ARM en la región destino (por ejemplo, verificar disponibilidad de Graviton o Axion en Querétaro).

**c) Modelo de precios: GCP vs. AWS para una startup y para una empresa grande**  
- **GCP** combina **Sustained Use Discounts (SUDs)** —descuentos automáticos de hasta **20 %–30 %** sin contrato al mantener encendidas instancias elegibles (`N1`, `N2`, `N2D`, `C2`) gran parte del mes—, **Custom Machine Types** (permiten elegir exactamente vCPUs y RAM sin pagar el salto a la siguiente talla fija, con un pequeño recargo del ~5 % sobre tipos predefinidos) y **Committed Use Discounts (CUDs)** de 1 o 3 años (hasta 55 % en cómputo general y 70 % en memoria optimizada). *Nota:* las familias más nuevas de GCP (`E2`, `C3`, `C4`, `C4A`) ya no reciben SUD automático y se optimizan vía CUDs o VMs *Spot*.
- **AWS** ofrece **On-Demand** sin descuentos automáticos por uso sostenido, pero compensa con compromisos más profundos: **Compute Savings Plans** (hasta **66 %** de ahorro con flexibilidad entre familias, tamaños y regiones), **EC2 Instance Savings Plans / Standard Reserved Instances** (hasta **72 %** a 3 años ligados a familia/región) y **Spot Instances** (hasta **90 %** de descuento para cargas tolerantes a interrupciones).
- **¿Cuál conviene más a cada perfil?**
  - **Para una startup** con demanda impredecible y sin capital para comprometerse a 1–3 años, **GCP** suele resultar más económico y simple en operación diaria: sus tarifas *on-demand* base suelen ser ~10 %–15 % menores, los *Custom Machine Types* evitan desperdicio de RAM/vCPU y los SUDs (en familias elegibles) o CUDs flexibles por gasto ofrecen ahorro sin rigidez contractual.
  - **Para una empresa grande con cargas predecibles y estables**, **AWS** ofrece el mayor potencial de ahorro total al combinar **Savings Plans / Reserved Instances a 3 años (hasta 72 %)** con migración a **Graviton4** (hasta 40 % mejor precio-rendimiento) y **Spot Instances** para procesamiento por lotes, superando la profundidad de descuento de GCP cuando existe madurez de FinOps para proyectar la capacidad a largo plazo.

## 11. Actividad 5 — Ensayo integrador (15 pts) · Juan

### De la consola web a la infraestructura autónoma: cómo la IA está transformando la gestión de VMs en la nube

La administración de servidores ha atravesado una transformación silenciosa pero irreversible durante las últimas dos décadas. Lo que comenzó como una tarea artesanal de ensamblar hardware y configurar sistemas operativos uno por uno se ha convertido en una disciplina gobernada por APIs, código declarativo y, más recientemente, sistemas impulsados por inteligencia artificial (IA). En este escenario, las máquinas virtuales (VMs) en la nube lejos de desaparecer frente a los contenedores, siguen constituyendo la base de aislamiento sobre la cual opera gran parte del cómputo empresarial y de los propios clústeres de Kubernetes. Comprender cómo la IA y la soberanía de datos están redefiniendo la gestión de VMs resulta indispensable para cualquier ingeniero en sistemas computacionales en México.

#### 1. El patrón de abstracción progresiva en la gestión de infraestructura

Al observar la historia operativa de los centros de datos destaca un patrón claro de **abstracción progresiva**, donde cada etapa delega tareas repetitivas a una capa de software superior para reducir errores humanos y acelerar la entrega de valor. En la primera etapa, basada en **servidores físicos manuales**, aprovisionar capacidad exigía comprar equipo, cablear redes y esperar semanas antes de desplegar una aplicación. La llegada de la **virtualización con hipervisores Tipo 1 y consolas web** —tanto en centros de datos locales como en los primeros servicios IaaS de la nube pública— redujo ese plazo a minutos, permitiendo crear instancias, discos y reglas de firewall con unos cuantos clics. Sin embargo, este enfoque manual (*ClickOps*) mostró rápidamente sus límites: dificultaba la reproducibilidad entre entornos, favorecía configuraciones inconsistentes y complicaba las auditorías de seguridad.

La tercera etapa respondió a ese problema mediante la **Infraestructura como Código (IaC)**. Herramientas declarativas como Terraform, OpenTofu, Bicep o CloudFormation permitieron describir VPCs, subredes, políticas de respaldo y VMs en archivos versionados dentro de Git, integrando el aprovisionamiento en flujos de integración y entrega continua (CI/CD). Hoy transitamos hacia una cuarta etapa: la **infraestructura autónoma asistida por IA**, donde convergen **AIOps** (operaciones de TI impulsadas por IA) y **FinOps** (gestión financiera de la nube). En este nivel de abstracción, el ingeniero ya no solo declara el estado deseado de una VM, sino que define objetivos de disponibilidad, latencia y presupuesto para que agentes inteligentes observen la telemetría, detecten anomalías y ajusten recursos de forma continua (FinOps Foundation, 2026).

#### 2. El doble impacto de la IA generativa: demanda de cómputo y oferta de automatización

La irrupción de la IA generativa transforma la gestión de VMs desde dos frentes simultáneos. Del lado de la **demanda**, el entrenamiento y la inferencia de modelos fundacionales han detonado una expansión sin precedentes en el mercado global de infraestructura en la nube, que superó los $330 mil millones USD en 2024 y aceleró su ritmo de crecimiento interanual hacia finales de 2025 (Synergy Research Group, 2025). Esta presión obligó a los hiperescaladores —AWS, Microsoft Azure, Google Cloud y Oracle— a desplegar flotas masivas de instancias con aceleradores NVIDIA (series H100, H200 y Blackwell) y silicio propio, al tiempo que abrió espacio para *neoclouds* especializadas como CoreWeave. Administrar manualmente clústeres de cientos o miles de VMs con GPU resulta inviable: cualquier nodo degradado detiene trabajos de entrenamiento que cuestan miles de dólares por hora.

Del lado de la **oferta**, la propia IA se ha integrado en los planos de control de la nube para resolver la complejidad operativa y financiera. Los motores de recomendación y automatización actuales analizan series temporales de uso de CPU, memoria y red para ejecutar *rightsizing* automático —reduciendo instancias sobredimensionadas o apagando VMs ociosas—, predecir fallas de hardware antes de que afecten el SLA y coordinar políticas de autoescalado predictivo. En paralelo, las prácticas modernas de FinOps combinan modelos predictivos con arquitecturas más eficientes, como la migración de cargas compatibles hacia procesadores ARM personalizados (AWS Graviton4, Azure Cobalt 100 o Google Axion en la serie C4A), logrando reducciones de entre 20 % y 40 % en costo y consumo energético sin sacrificar desempeño (Google Cloud, 2026; AWS, 2025).

#### 3. Nube soberana y la consolidación de México como nodo regional

Conforme crece la automatización, también se intensifica la preocupación por quién controla los datos y bajo qué leyes se procesan. El concepto de **nube soberana** busca garantizar que la información de ciudadanos, instituciones públicas y sectores regulados resida, se procese y sea gobernada dentro de una jurisdicción nacional específica, reduciendo la exposición a legislaciones extranjeras. En el plano técnico, esta soberanía se complementa con cifrado mediante llaves gestionadas por el cliente y tecnologías de **Confidential Computing** como AMD SEV-SNP e Intel TDX, que protegen los datos incluso mientras se encuentran en uso en la memoria RAM (Confidential Computing Consortium, 2025).

Para México, el panorama dio un salto histórico entre 2022 y 2025 con la apertura de cinco regiones de los principales proveedores: cuatro concentradas en Querétaro (OCI, Azure, Google Cloud y AWS) y una en Monterrey (OCI) (AWS, 2025; Microsoft Azure, 2026). Que los datos bancarios, fiscales o clínicos de millones de mexicanos puedan alojarse y respaldarse dentro del territorio nacional facilita el cumplimiento de la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP), la Ley Fintech y los lineamientos de la CNBV y el Banco de México. Además, el beneficio técnico es tangible: alojar VMs en Querétaro reduce la latencia desde la Ciudad de México por debajo de los 30 milisegundos frente a más de 100 milisegundos hacia el este de Estados Unidos, habilitando sistemas financieros en tiempo real, telemedicina y servicios de gobierno digital con esquemas de recuperación ante desastres (DR) dentro del país.

#### 4. El ingeniero en sistemas computacionales del IPN en los próximos cinco años

Este ecosistema redefine el perfil profesional que se espera de los egresados de la Escuela Superior de Cómputo (ESCOM) y del Instituto Politécnico Nacional en el horizonte 2026–2031. El administrador de sistemas tradicional que configura servidores uno a uno mediante consolas gráficas perderá relevancia frente al **arquitecto de plataformas**, el **ingeniero de confiabilidad (SRE)** y el especialista en **AIOps/FinOps**. Con la expansión de los centros de datos en Querétaro y la digitalización acelerada de la banca, el comercio y la industria manufacturera mexicana, el talento politécnico tiene una oportunidad directa de liderar migraciones complejas y arquitecturas multi-cloud.

Para capitalizar esta demanda, el ingeniero del IPN deberá dominar cinco competencias clave: (1) automatización mediante IaC (Terraform/OpenTofu) y orquestación nativa de la nube (Kubernetes y contenedores) (CNCF, 2025; OpenTofu, 2025); (2) ingeniería de confiabilidad basada en SLIs, SLOs, presupuestos de error y estrategias de DR con RPO y RTO medibles; (3) seguridad por diseño, redes definidas por software, *zero-trust* y cómputo confidencial; (4) cultura **FinOps** para diseñar arquitecturas económicamente sostenibles; y (5) criterio crítico para supervisar, auditar y gobernar herramientas de IA aplicadas a infraestructura, entendiendo los fundamentos de sistemas operativos y redes que operan debajo de cada abstracción.

#### Conclusión

El recorrido desde la consola web hasta la infraestructura autónoma confirma que la gestión de VMs en la nube dejó de ser un ejercicio operativo aislado para convertirse en una disciplina de ingeniería guiada por datos, automatización y cumplimiento regulatorio. La IA generativa impulsa tanto la escala del cómputo requerido como las herramientas capaces de optimizarlo, mientras que las regiones cloud en Querétaro y Monterrey abren la puerta a una nube soberana viable en México. Frente a este panorama, el diferencial del ingeniero en sistemas computacionales del IPN no será saber dónde hacer clic, sino diseñar sistemas distribuidos resilientes, seguros, eficientes en costos y alineados con las necesidades tecnológicas del país.

---

## 12. Seguridad, costos y limpieza

### 12.1 Antes de crear recursos

1. Se revisó el tipo de cuenta de facturación (sección 4.4): *Free trial account*, con crédito y días disponibles.
2. Se creó la alerta de presupuesto `P06`: $5.00 mensuales, con umbrales al 50 %, 90 % y 100 % (uso de $0.00 de $5.00 al momento de la captura). Las alertas avisan; no detienen los recursos.
3. No se pasó a cuenta de pago ("Activate").
4. La cuenta de Diego es *Free trial* con crédito vigente, por lo que no fue necesario recurrir a un plan alterno.

### 12.2 Durante el trabajo

- Apagar las VMs entre sesiones: `gcloud compute instances stop vm-web-01 vm-backend-01 --zone=$ZONE`. Con VMs detenidas los discos siguen generando cargo si exceden el Free Tier.
- No subir llaves, IDs de proyecto, OCIDs/IDs de cuenta, correos ni IPs públicas.
- No abrir `0.0.0.0/0` para SSH; el SSH entra solo por IAP.

### 12.3 Limpieza final (en este orden)

```bash
gcloud compute instances delete vm-web-01 vm-backend-01 vm-web-02 --zone=$ZONE
gcloud compute firewall-rules delete fw-allow-http fw-allow-icmp-internal \
  fw-allow-ssh-iap fw-allow-ssh-web-to-backend fw-allow-db-web-to-backend
gcloud compute networks subnets delete subnet-publica subnet-privada --region=$REGION
gcloud compute networks delete vpc-practica6
gcloud compute images delete img-vm-web-01
gcloud compute snapshots delete snap-vm-web-01-manual
gcloud compute resource-policies delete politica-silver-semanal --region=$REGION
# El bucket gs://p06-respaldos-juan-1796563630 se eliminó al terminar la Act. 3
gcloud compute instances list;
gcloud compute disks list; gcloud compute snapshots list;
gcloud compute images list --no-standard-images;
gcloud compute resource-policies list;
gcloud compute networks list;
gcloud storage buckets list
```

## 13. Conclusiones

**Aporte de Diego (Preparación y Actividades 1 y 2):**  
Antes de crear recursos se confirmó que la cuenta era *Free trial* (crédito de MXN 5,344 vigente hasta el 4 de enero de 2027) y se configuró el presupuesto `P06` de $5.00; al momento de esa captura el gasto neto era de $0.00 ($0.13 cubiertos por el crédito). Se eligió `us-central1` porque el Free Tier de VM y de Cloud Storage solo aplica en regiones de EE. UU., a costa de no usar la región de Querétaro. En la Act. 1 se creó la VPC `vpc-practica6` con `subnet-publica` (`10.0.0.0/24`) y `subnet-privada` (`10.0.1.0/24`) y dos VMs `e2-micro` x86_64 (2 vCPU Xeon a 2.20 GHz, `969Mi` de RAM). El modelo de "denegar todo por defecto" se comprobó con nginx: aunque el servicio estaba activo, la petición expiró (`000`) hasta crear `fw-allow-http` y entonces respondió `200`. En la Act. 2 se repitió esa lógica en la red interna: el ping a `10.0.1.2` pasó de 100 % de pérdida a 0 % (RTT promedio de 0.705 ms) tras abrir ICMP, y el servicio SQLite del backend privado solo respondió después de abrir el puerto 8080 para `10.0.0.0/24`. El SSH entre VMs funcionó con reenvío de agente, sin copiar la llave privada a ninguna VM, y la VM backend, sin IP externa, nunca quedó expuesta a internet. La principal diferencia con OCI es que en GCP las reglas pertenecen a la VPC y se dirigen por etiquetas, y que la "privacidad" de una subred depende de la ausencia de IP externa y de NAT.

**Aporte de Juan (Actividades 3, 4 y 5):**  
En la Actividad 3 se comprobó de forma práctica cómo las herramientas nativas de Google Cloud permiten construir una estrategia integral de respaldo y recuperación: el snapshot manual de `vm-web-01` (704.02 MB en `us-central1`) y la programación semanal `politica-silver-semanal` automatizan la protección de discos incrementales, mientras que la creación de la Custom Image `img-vm-web-01` permitió aprovisionar `vm-web-02` con `nginx` operativo desde el primer arranque, reduciendo drásticamente el RTO. Asimismo, la carga de `prueba_p06.log` a Cloud Storage y la coincidencia exacta de los hashes locales (`md5_hash` y `crc32c_hash`) contra los metadatos del objeto demostraron cómo verificar la integridad de respaldos externos en Object Storage.

En las Actividades 4 y 5, el contraste con documentación oficial vigente (2024–2026) permitió corregir imprecisiones del enunciado —como la distinción entre Google Axion (`C4A`) y `T2A`, la diferencia entre *Custom Image* y *Machine Image* en GCP, el ajuste de 2026 a la capa gratuita de OCI y las fechas reales de las cinco regiones cloud en México— y fundamentar decisiones de arquitectura bajo criterios de latencia, cumplimiento regulatorio y costos (FinOps). En conjunto, la práctica evidencia que la gestión moderna de VMs exige combinar automatización por CLI/IaC, esquemas de DR medibles (RPO/RTO) y criterio crítico ante el avance de la IA y la nube soberana en México.

## 14. Uso de IA

Se usó **Claude (Anthropic)** como asistente de apoyo para: revisar el PDF de la práctica y señalar posibles errores, consultar documentación oficial de Google Cloud, proponer el reparto y la estructura del README, redactar comandos y redactar los resultados, las respuestas de reflexión y las conclusiones de Diego (preparación y Actividades 1 y 2) a partir de los datos que Diego observó en sus propias capturas. Los comandos se ejecutaron y las capturas se tomaron directamente por el equipo en sus cuentas, y las respuestas se contrastaron con lo observado y con las fuentes citadas. La IA no ejecutó recursos en la nube, no accedió a cuentas del equipo y no generó evidencias.

Se utilizó **Gemini (Google)** como asistente de apoyo para estructurar y depurar los comandos `gcloud` de la Actividad 3 en Cloud Shell (snapshots, programación semanal, Custom Image y verificación de hashes en Cloud Storage), contrastar las observaciones técnicas de la Actividad 4, y apoyar en la redacción y revisión de estilo del ensayo integrador de la Actividad 5. Todas las acciones en Google Cloud, capturas de pantalla, verificación de integridad y eliminación del bucket fueron ejecutadas directamente por Juan en su cuenta.

## 15. Referencias (APA 7)

Amazon Web Services. (2025a). *Amazon EC2 Instance Types*. https://aws.amazon.com/ec2/instance-types/

Amazon Web Services. (2025b, 14 de enero). *Now open — AWS Mexico (Central) Region*. AWS News Blog. https://aws.amazon.com/blogs/aws/now-open-aws-mexico-central-region/

Cloud Native Computing Foundation. (2025). *CNCF Annual Survey 2024*. https://www.cncf.io/reports/cncf-annual-survey-2024/

Confidential Computing Consortium. (2025). *Confidential Computing: Hardware-Based Trusted Execution for Applications and Data*. https://confidentialcomputing.io/

FinOps Foundation. (2026). *FinOps Framework*. https://www.finops.org/framework/

Flexera. (2025). *2025 State of the Cloud Report*. https://www.flexera.com/blog/cloud/cloud-computing-trends-flexera-2025-state-of-the-cloud-report/

Google Cloud. (2024, 5 de diciembre). *Introducing our new cloud region in Mexico*. Google Cloud Blog. https://cloud.google.com/blog/products/infrastructure/introducing-our-new-cloud-region-in-mexico

Google Cloud. (2026a, 13 de noviembre). *Free Google Cloud features and trial offer*. Google Cloud Documentation. https://docs.cloud.google.com/free/docs/free-cloud-features

Google Cloud. (2026b). *Cloud NAT pricing*. https://cloud.google.com/nat/pricing

Google Cloud. (2026c). *Compute Engine free tier and free trial*. https://cloud.google.com/free/docs/compute-getting-started

Google Cloud. (2026d). *Bucket locations*. Cloud Storage documentation. https://docs.cloud.google.com/storage/docs/locations

Google Cloud. (2026e). *GPU regions and zones*. Compute Engine documentation. https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones

Google Cloud. (2026f). *Use IAP for TCP forwarding*. Identity-Aware Proxy documentation. https://docs.cloud.google.com/iap/docs/using-tcp-forwarding

Google Cloud. (2026g). *Compute Engine documentation: Disk snapshots, custom images, and Axion C4A machine series*. https://cloud.google.com/compute/docs

Instituto Politécnico Nacional, Escuela Superior de Cómputo. (2026). *Práctica 6: Gestión de máquinas virtuales en la nube* [Guía de práctica]. Sistemas Distribuidos.

Microsoft Azure. (2026). *Virtual Machines documentation & Mexico Central region overview*. Microsoft Learn. https://learn.microsoft.com/azure/virtual-machines/

OpenTofu. (2025). *OpenTofu — The open source infrastructure as code tool*. Linux Foundation. https://opentofu.org/

Oracle Cloud Infrastructure. (2026). *Block Volume Backups and Compute Shapes documentation*. Oracle Help Center. https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm

Synergy Research Group. (2025). *Worldwide Cloud Infrastructure Market — Q3/Q4 2025*. https://www.srgresearch.com/

Wiggers, S. (2026, 3 de julio). *Oracle quietly halves Free Tier Ampere A1 compute limits with no public announcement*. InfoQ. https://www.infoq.com/news/2026/07/oracle-cloud-free-tier-limits/