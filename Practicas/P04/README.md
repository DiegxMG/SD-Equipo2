# Práctica 4 · Proveedores de servicio en la nube

- **Sistemas Distribuidos · Grupo 7CV1 · ESCOM-IPN · Semestre 27/1**
- **Profesor:** Rodrigo Ojeda Santillán
- **Equipo:** Equipo 2
- **Proveedores de trabajo:** Google Cloud (GCP) y Amazon Web Services (AWS). Azure se usa como tercera calculadora y OCI en la comparación documental.
- **Regiones de México (Querétaro):** GCP `northamerica-south1` · AWS `mx-central-1`
- **Fecha de entrega:** 25 de noviembre de 2026

| Integrante | Boleta | GitHub |
|---|---|---|
| Diego Mendieta Gonzalez | 2024630077 | DiegxMG |
| Mirón Xochipa Juan Antonio | 2020630680 | Johnny06spider |

---

## Distribución del trabajo

| Actividad (puntos) | Diego | Juan |
|---|---|---|
| 1. Equivalencias (15) | Columnas GCP y AWS, preguntas y comparación preliminar | Columnas Azure y OCI, decisión final de «Mejor opción» |
| 2. Costos (25) | Calculadoras GCP y AWS | Calculadora Azure, total comparativo y análisis de ahorro |
| 3. SLA (15), individual | Sus respuestas | Sus respuestas |
| 4. Regiones (15) | Mediciones GCP y AWS, análisis | Medición Azure (OCI opcional) y revisión del análisis |
| 5. Migración y ensayo (20) | Parte B: ensayo | Parte A: plan de migración |
| Formato (10) | Conclusiones y referencias | Revisión ortográfica y conversión final a Word/PDF |

---

## Actividad 1. Tabla de equivalencia de servicios

### 1A. GCP y AWS — Diego

| Categoría | Google Cloud: servicio, precio básico y diferenciador | AWS: servicio, precio básico y diferenciador |
|---|---|---|
| VMs de propósito general | **Compute Engine** (`e2-standard-2`): 0.0670/h en `us-central1` y 0.0730/h en `northamerica-south1` (Google Cloud Pricing Calculator). Admite tipos de máquina personalizados. | **EC2** (`m6i.large`): 0.1008/h en `mx-central-1`, Linux bajo demanda (AWS Pricing Calculator). Gran variedad de familias, incluida Graviton (ARM). |
| Funciones serverless | **Cloud Run functions** (tarifa de 1.ª gen.): 2 M de invocaciones gratis al mes; después 0.40/M más cómputo. Integrada con el ecosistema de Cloud Run. | **Lambda**: 0.20/M de solicitudes más duración; 1 M y 400,000 GB-s gratis al mes. Integración con eventos de AWS. |
| Almacenamiento de objetos | **Cloud Storage** Standard: ≈0.020/GiB-mes en `us-central1`. Opciones regionales, birregionales y multirregionales. | **S3** Standard: 0.023/GB-mes en `us-east-1` y 0.0239/GB-mes en `mx-central-1` (AWS Pricing Calculator). Diseñado para 11 nueves de durabilidad y con amplio ecosistema compatible. |
| BD relacional gestionada | **Cloud SQL**: cobro por vCPU/RAM, almacenamiento y red. MySQL, PostgreSQL y SQL Server. | **RDS**: cobro por instancia-hora, almacenamiento y extras. Más motores disponibles; Aurora es una opción relacionada. |
| BD NoSQL | **Firestore**: cobro por operaciones y almacenamiento; 1 GB gratis. Base documental con sincronización en tiempo real desde sus SDK. | **DynamoDB**: cobro por capacidad o solicitudes y almacenamiento. Clave-valor y documentos con escalado gestionado. |
| Kubernetes gestionado | **GKE**: 0.10/clúster-hora más recursos; crédito de 74.40/mes por cuenta de facturación para clústeres zonales o Autopilot. Autopilot reduce la administración de nodos. | **EKS**: 0.10/clúster-hora en soporte estándar (0.60 en extendido), más recursos. Integración con IAM y servicios de AWS. |
| CDN | **Cloud CDN**: transferencia desde caché desde 0.08/GiB (Norteamérica, primeros 10 TiB), según destino, más solicitudes. Se integra con Cloud Load Balancing. | **CloudFront**: cobro por transferencia y solicitudes o por plan; capa gratuita permanente de 1 TB/mes y 10 M de solicitudes. Funciones en el borde. |
| DNS gestionado | **Cloud DNS**: 0.20/zona-mes (primeras 25) y 0.40/M de consultas estándar. DNS anycast integrado con IAM. | **Route 53**: 0.50/zona-mes (primeras 25) y 0.40/M de consultas estándar. Enrutamiento por latencia, geolocalización y comprobaciones de estado. |
| API de IA generativa | **Vertex AI** (los precios aparecen bajo *Gemini Enterprise Agent Platform*): según modelo y tokens. Modelos Gemini y catálogo de terceros. | **Amazon Bedrock**: según modelo, tokens y modalidad. Una API para modelos de varios fabricantes. |
| Monitoreo y observabilidad | **Cloud Monitoring y Logging**: según volumen y tipo de telemetría, con asignación gratuita mensual de 50 GiB de logs y 150 MiB de métricas. Métricas compatibles con Prometheus y PromQL. | **CloudWatch**: según métricas, logs, alarmas y paneles, con capa gratuita mensual de 10 métricas personalizadas, 10 alarmas y 5 GB de logs. Integración con los servicios de AWS. |

### 1B. Azure y OCI — Juan

<!-- INICIO JUAN: ACTIVIDAD 1 -->
| Categoría | Azure: servicio, precio y diferenciador | OCI: servicio, precio y diferenciador |
|---|---|---|
| VMs de propósito general | [JUAN] | [JUAN] |
| Funciones serverless | [JUAN] | [JUAN] |
| Almacenamiento de objetos | [JUAN] | [JUAN] |
| BD relacional gestionada | [JUAN] | [JUAN] |
| BD NoSQL | [JUAN] | [JUAN] |
| Kubernetes gestionado | [JUAN] | [JUAN] |
| CDN | [JUAN] | [JUAN] |
| DNS gestionado | [JUAN] | [JUAN] |
| API de IA generativa | [JUAN] | [JUAN] |
| Monitoreo y observabilidad | [JUAN] | [JUAN] |
<!-- FIN JUAN: ACTIVIDAD 1 -->

### 1C. Mejor opción

La columna preliminar compara solo GCP y AWS según las necesidades del equipo. La decisión final debe considerar los cuatro proveedores.

| Categoría | Preliminar (GCP/AWS) | Criterio | Final entre los 4 (Juan) |
|---|---|---|---|
| VMs | GCP | Menor precio de referencia; confirmar con la misma región y configuración | [JUAN] |
| Serverless | AWS | Menor tarifa por solicitud; GCP incluye más invocaciones gratis y falta comparar el cómputo | [JUAN] |
| Objetos | GCP | Menor tarifa de referencia por capacidad | [JUAN] |
| BD relacional | AWS | Más opciones de motores | [JUAN] |
| BD NoSQL | GCP | Firestore ya forma parte del diseño del acortador | [JUAN] |
| Kubernetes | GCP | Autopilot y crédito mensual de GKE; el equipo ya tiene sus manifiestos para GKE | [JUAN] |
| CDN | AWS | Capa gratuita y funciones en el borde | [JUAN] |
| DNS | GCP | Menor precio por zona | [JUAN] |
| IA generativa | GCP | Acceso a Gemini; la elección depende del modelo requerido | [JUAN] |
| Monitoreo | GCP | El diseño del acortador ya contempla Cloud Monitoring y PromQL | [JUAN] |

### Preguntas

**¿Qué proveedor tiene el catálogo más amplio?** Consideramos a AWS como la referencia por la amplitud de su catálogo; la guía reporta más de 240 servicios. El número de servicios no es una comparación exacta, porque cada proveedor los agrupa de forma distinta, ni demuestra que uno sea mejor para un caso concreto.

**¿Cuál ofrece la mejor integración con las herramientas que usamos?** Si se piensa en el ecosistema GitHub y Office, Azure tiene una ventaja natural porque los tres son de Microsoft. Para nuestro proyecto final preferimos GCP: GitHub conserva el código y el diseño del acortador ya usa GKE, Cloud SQL, Pub/Sub y Firestore. GitHub también puede integrarse con AWS.

**¿Cuál tiene la capa gratuita más generosa?** La guía señala a OCI. Sin embargo, InfoQ reportó en 2026 una reducción del cómputo Ampere A1 gratuito, por lo que las cifras de la guía ya no deben darse por vigentes. Entre GCP y AWS, para uso prolongado preferimos GCP porque su Always Free incluye asignaciones mensuales como una `e2-micro` (con restricciones de región; el equipo registró en la P01 que no cubre México), 5 GB-mes de Cloud Storage y 2 M de invocaciones. La prueba de GCP ofrece 300 USD de crédito. AWS anunció en 2025 hasta 200 USD para clientes nuevos y un plan gratuito que termina a los 6 meses o al agotar el crédito.

---

## Actividad 2. Estimación de costos

### Escenario común y supuestos

730 h/mes, Linux, precios bajo demanda, USD sin impuestos y sin descontar créditos. Los puntos marcados como supuesto no vienen en la guía. Se deben aplicar igual a las tres nubes.

| Componente | Google Cloud | AWS | Azure |
|---|---|---|---|
| Región | `northamerica-south1` | `mx-central-1` | `Mexico Central` |
| VM, 2 vCPU y 8 GB | `e2-standard-2` | `m6i.large` | `D2s v5` + 1 IPv4 pública `Standard (ARM)` |
| Disco SSD, 50 GB | Persistent Disk balanceado | EBS gp3 | Managed Disk `Standard SSD` LRS, `E6: 64 GiB` |
| Objetos, 100 GB | Cloud Storage Standard regional | S3 Standard | Storage Accounts (Block Blob, GPv2, Hot, LRS) |
| BD PostgreSQL, 2 vCPU, 4 GB, 20 GB SSD | Cloud SQL Enterprise, 2 vCPU/4 GB, una zona | RDS `db.t4g.medium`, Single-AZ, gp3 | PostgreSQL Flexible Server `B2afsv2` (Burstable), una zona, 20 GiB Premium SSD |
| Salida a internet | 500 GB en total | 500 GB en total | 500 GB en total (Bandwidth, Internet Egress) |
| Balanceador | Application Load Balancer externo, 1 regla de reenvío | 1 Application Load Balancer | Application Gateway `Basic V2` |
| Supuestos | 500 GB procesados; 100,000 solicitudes a objetos | LCU calculadas para 500 GB/mes; 100,000 solicitudes a objetos | 1 Capacity Unit (cubre 500 GB/mes); 100,000 solicitudes (50k escritura, 50k lectura); disco de 64 GiB por escalón mínimo en Azure |

- No sumen dos veces los 500 GB de salida: el procesamiento del balanceador y la transferencia a internet pueden ser cargos distintos.
- Incluyan los cargos de IPv4 pública cuando correspondan y anótenlos junto a la VM o el balanceador.
- `db.t4g.medium` es de rendimiento ampliable y usa ARM; indíquenlo al comparar.
- Si una opción no aparece en México, anoten la región alternativa y el motivo.

### Resultados

### Resultados

| Componente (USD/mes) | GCP (Diego) | AWS (Diego) | Azure (Juan) |
|---|---:|---:|---:|
| VM, disco incluido | 58.77 | 81.43 | 86.31 |
| Almacenamiento de objetos | 5.08 | 2.70 | 2.58 |
| BD gestionada | 97.74 | 93.67 | 60.35 |
| Salida de 500 GB | 55.76 | 45.00 | 34.80 |
| Balanceador | 23.95 | 27.75 | 23.38 |
| **TOTAL MENSUAL** | **241.30** | **250.55** | **207.42** |
| **TOTAL ANUAL (×12)** | **2,895.60** | **3,006.60** | **2,489.04** |

**Notas sobre las cotizaciones (730 h/mes, bajo demanda):**

- **IPv4 y disco en AWS:** 81.43 = EC2 73.58 + EBS gp3 de 50 GB 4.20 + una IPv4 pública 3.65 (renglón de VPC).
- **Salida en AWS:** el renglón de S3 (47.70) se separa en 2.70 de almacenamiento y solicitudes y 45.00 de transferencia a internet (500 GB × 0.09; no se observa descuento por transferencia gratuita).
- **VM en GCP:** la captura desglosa máquina y disco de 50 GB (58.77); no muestra un renglón de IPv4 pública.
- **Salida en GCP:** se cotizó con origen `us-central1` y destino Norteamérica, porque el selector de Data Transfer no ofrecía `northamerica-south1`. No se confirmó que la tarifa desde Querétaro sea la misma.
- **Base de datos en GCP:** la captura muestra Cloud SQL en `us-central1` con **100 GiB**, no en Querétaro con 20 GB. Cifra provisional, pendiente de recotizar.
- **Operaciones de objetos:** la captura de GCP corresponde a **500,000** operaciones Class A y 500,000 Class B; AWS se cotizó con 50,000 de cada grupo. Falta igualarlas.
- **Anualización:** los totales son mensual × 12. La calculadora de GCP muestra 2,895.57 por redondeo.
- Mientras no se igualen las configuraciones de GCP, la diferencia entre proveedores es **preliminar**.
- - **IPv4 y disco en Azure:** 86.31 = VM `D2s v5` 77.38 + Managed Disk `Standard SSD E6` (64 GiB, tamaño mínimo superior a 50 GB) 5.28 + una IPv4 pública `Standard (ARM)` 3.65.
- **Base de datos y objetos en Azure:** `B2afsv2` es de rendimiento ampliable (*Burstable*), equivalente a `db.t4g.medium` en AWS; el almacenamiento de objetos (2.58) incluye 100 GB en nivel Hot LRS (2.29) más 50,000 operaciones de escritura y 50,000 de lectura.
- **Anualización en Azure:** 207.42 × 12 = 2,489.04 (la calculadora muestra 2,489.03 por redondeo).

### Evidencias

| Calculadora | Captura del resumen (con región y total visibles) | Responsable |
|---|---|---|
| [Google Cloud](https://cloud.google.com/products/calculator) | [Cotización GCP](evidencias/P04/A2_gcp.png) | Diego |
| [AWS](https://calculator.aws/) | [Cotización AWS](evidencias/P04/A2_aws.png) | Diego |
| [Azure](https://azure.microsoft.com/pricing/calculator/) | [Cotización Azure](evidencias/P04/A2_azure.png) | Juan |

### Ahorro y compromiso a 1 año — Juan, con los datos de ambos

<!-- INICIO JUAN: ACTIVIDAD 2 -->
- **Más barato:** [proveedor y total]
- **Más caro:** [proveedor y total]
- **Ahorro anual** = (mensual más caro − mensual más barato) × 12 = **[USD]**
- **Ahorro porcentual** = (caro − barato) / caro × 100 = **[%]**

| Proveedor más caro | Anual bajo demanda | Anual con reserva o compromiso a 1 año | Ahorro | Modalidad de pago | Captura |
|---|---:|---:|---:|---|---|
| [JUAN] | [USD] | [USD] | [USD y %] | [sin anticipo / parcial / total] | [ruta] |

El descuento se aplica solo a los componentes elegibles (reservas, Savings Plans o descuentos por compromiso de uso, según el proveedor). Si el más caro es GCP o AWS, Diego aporta la captura.

**¿Justifica cambiar de proveedor?** [Comparar el ahorro anual con el costo de migración: horas de trabajo, pruebas, transferencia de datos, tiempo de inactividad, capacitación y dependencia de servicios. Recuperación en meses = costo de migración / ahorro mensual.]
<!-- FIN JUAN: ACTIVIDAD 2 -->

---

## Actividad 3. Análisis de SLA y disponibilidad (individual)

## 3.1 Diego Mendieta Gonzalez

### SLA oficiales de VM consultados

| Alcance | Google Cloud (Compute Engine, red Premium, regiones salvo Estocolmo) | AWS (EC2) |
|---|---|---|
| Una instancia | 99.9 % (99.95 % en familias optimizadas para memoria) | 99.5 % |
| Varias zonas | 99.99 % | 99.99 % (SLA regional, dos o más AZ) |

### Inactividad permitida

Se usa un año de 365 días (525,600 min) y un mes de 30 días (43,200 min). Fórmula: inactividad = (1 − SLA/100) × minutos del periodo.

| SLA | Disponibilidad anual mínima | Inactividad máx./año | Inactividad máx./mes |
|---|---:|---:|---:|
| 99 % | 8,672.40 h | 5,256.00 min (87.60 h) | 432.00 min |
| 99.9 % | 8,751.24 h | 525.60 min (8.76 h) | 43.20 min |
| 99.95 % | 8,755.62 h | 262.80 min (4.38 h) | 21.60 min |
| 99.99 % | 8,759.12 h | 52.56 min | 4.32 min |
| 99.999 % | 8,759.91 h | 5.26 min | 0.43 min |

Son equivalencias matemáticas. En el contrato, el cumplimiento se mide según la definición de caída, las exclusiones y el periodo de cada proveedor (en estas VM, mensual).

### a) ¿Por qué Azure ofrece 95 % para una VM con HDD y 99.99 % en varias zonas?

Son garantías para arquitecturas distintas. Según la guía, una sola VM con disco HDD estándar tiene un SLA de 95 %. Esa VM depende de un único equipo de cómputo y de un disco con menor nivel de servicio, así que sigue siendo un punto único de falla. El 99.99 % exige **al menos dos VM en dos o más zonas de disponibilidad de la misma región**; usar HDD o SSD en una sola máquina no basta para llegar a él.

Para aprovechar esa arquitectura usaría instancias en al menos dos zonas, un balanceador redundante entre zonas con comprobaciones de salud, una base de datos con alta disponibilidad, estado fuera de las VM, capacidad suficiente para operar si cae una zona, respaldos y pruebas de conmutación. El SLA de las VM no garantiza que la aplicación completa tenga 99.99 %: las dependencias en serie reducen la disponibilidad conjunta y multizona no protege contra la caída de toda la región.

### b) Pérdida potencial con 10,000 USD por hora

- Con 99.9 %: 8.76 h × 10,000 = **87,600 USD al año**.
- Con 99.99 %: 0.876 h × 10,000 = **8,760 USD al año**.
- Pérdida potencial evitada: **78,840 USD al año**.

Pagar más se justifica si el costo anual **adicional** (infraestructura, operación y pruebas) es menor que la pérdida que realmente se evita, hasta 78,840 USD en este escenario. Es un cálculo del peor caso permitido y supone que cada hora caída pierde todos sus ingresos. No es una predicción, y los créditos del SLA no compensan necesariamente esa pérdida.

### c) Incidente de CrowdStrike de julio de 2024

La causa no fue una falla de la infraestructura de Azure. El 19 de julio de 2024 (fecha del informe de CrowdStrike), una actualización de contenido del sensor Falcon, en el archivo de canal 291, afectó equipos con Windows. El sensor esperaba 20 campos de entrada y recibió 21; esto provocó una lectura de memoria fuera de límites y el bloqueo del sistema (CrowdStrike, 2024). Microsoft estimó 8.5 millones de dispositivos afectados, menos del 1 % de los equipos Windows (Microsoft, 2024). La guía cita pérdidas de 5,400 millones de USD para empresas Fortune 500, una cifra estimada que no verifiqué en una fuente primaria.

Hubo además una interrupción de Azure en la región Central US, entre el 18 y el 19 de julio, relacionada con un cambio de configuración. Fue un evento independiente (ThousandEyes, 2024).

**Lección:** la redundancia no basta si todas las réplicas comparten el mismo software y reciben a la vez la misma actualización defectuosa. Una arquitectura resiliente necesita despliegues graduales por anillos, validación de entradas y límites, control del cliente sobre las actualizaciones, un mecanismo de reversión y procedimientos de recuperación probados que funcionen aunque el equipo no arranque.

### d) SLA de rendimiento en OCI

Además de que el servicio esté disponible, Oracle ofrece compromisos de capacidad de administración y de rendimiento en servicios que lo especifican. Un SLA de rendimiento reconoce como incumplimiento que un recurso funcione, pero por debajo del nivel comprometido, según las condiciones y métricas de cada servicio. No significa que toda la aplicación tenga latencia garantizada, y si hay incumplimiento el remedio son créditos de servicio.

**Ejemplo:** una base de datos de pagos en hora pico sobre volúmenes de bloque. Si el disco responde con muchas menos IOPS de las esperadas, la base sigue «en línea», pero las transacciones se acumulan y expiran. No afirmo que OCI sea el único proveedor con compromisos de rendimiento, como dice la guía, porque no lo verifiqué contra los demás.

## 3.2 Mirón Xochipa Juan Antonio

<!-- INICIO JUAN: ACTIVIDAD 3 (respuestas propias) -->
### SLA oficiales de VM (dos proveedores)

| Alcance | Proveedor 1: [JUAN] | Proveedor 2: [JUAN] |
|---|---|---|
| Una instancia | [JUAN] | [JUAN] |
| Varias zonas | [JUAN] | [JUAN] |

### Cálculos

| SLA | Disponibilidad anual | Inactividad máx./año | Inactividad máx./mes |
|---|---|---|---|
| 99 % | [JUAN] | [JUAN] | [JUAN] |
| 99.9 % | [JUAN] | [JUAN] | [JUAN] |
| 99.95 % | [JUAN] | [JUAN] | [JUAN] |
| 99.99 % | [JUAN] | [JUAN] | [JUAN] |
| 99.999 % | [JUAN] | [JUAN] | [JUAN] |

**a)** [Respuesta de Juan; verificar el SLA de Azure por tipo de disco en el documento oficial vigente]

**b)** [Respuesta de Juan]

**c)** [Respuesta de Juan]

**d)** [Respuesta de Juan]
<!-- FIN JUAN: ACTIVIDAD 3 -->

### Verificación de la tabla de SLA de la guía

| Dato de la guía | Lo que muestra la fuente oficial consultada |
|---|---|
| GCP, VM individual: 99.5 % | 99.9 % en familias no optimizadas para memoria, con red Premium |
| GCP, crédito máximo: 50 % | Hay un tramo de crédito de 100 %; el total no excede lo facturado por el servicio afectado |
| AWS, crédito máximo: 30 % | La tabla de EC2 llega a 100 % cuando la disponibilidad es menor de 95 % |

---

## Actividad 4. Regiones de México

### Evidencias de regiones

| Proveedor | Región | Captura | Responsable |
|---|---|---|---|
| GCP | `northamerica-south1`, Querétaro | [Cotización GCP](evidencias/P04/A2_gcp.png) y [curl](evidencias/P04/A4_gcp_region.png) | Diego |
| AWS | `mx-central-1`, Querétaro | [Cotización AWS](evidencias/P04/A2_aws.png) y [CloudPing](evidencias/P04/A4_aws_region.png) | Diego |
| Azure | Mexico Central, Querétaro | [Portal Azure](evidencias/P04/A4_azure_disponibilidad.png) y [AzureSpeed](evidencias/P04/A4_azure_region.png) | Juan |

### Condiciones y método

- Herramientas: AWS con [CloudPing](https://www.cloudping.info); GCP y OCI con `curl.exe` (HTTPS, `time_starttransfer`) desde PowerShell contra `run.<region>.rep.googleapis.com` y `objectstorage.<region>.oraclecloud.com`; Azure con [AzureSpeed](https://www.azurespeed.com) (Juan).
- En GCP se registró `time_starttransfer`: tiempo hasta el primer byte, que incluye DNS, conexión TCP, negociación TLS y respuesta del servidor. Se descartó una primera solicitud y se usaron las tres siguientes. No es un ping.
- Comparar contra la misma zona de EE. UU.: Virginia del Norte (`us-east4` en GCP, `us-east-1` en AWS, East US en Azure).
- Hacer 3 mediciones por región desde la misma red, sin VPN, y registrar la mediana.
- **Diego:** Ciudad de México · Totalplay, Wi-Fi, sin VPN · 29 de noviembre de 2026, 00:45 h
- **Juan:** Estado de México · Infinitum, Wi-Fi, sin VPN · 3 de diciembre de 2026, 10:20 h

### Resultados

Reducción (%) = (latencia EE. UU. − latencia México) / latencia EE. UU. × 100. Un valor negativo significa que México tuvo más latencia.

| Proveedor | México (ms) | EE. UU. (ms) | Reducción (%) | Captura | Responsable |
|---|---:|---:|---:|---|---|
| AWS | 27 | 113 | 76.1 | [CloudPing](evidencias/P04/A4_aws_region.png) | Diego |
| GCP | 112.9 | 287.7 | 60.8 | [curl](evidencias/P04/A4_gcp_region.png) | Diego |
| Azure | 21 | 80 | 73.8 | [AzureSpeed](evidencias/P04/A4_azure_region.png) | Juan |
| OCI (opcional) | 51.4 | 281.0 | 81.7 | [curl](evidencias/P04/A4_oci_region.png) | Juan |

| Corridas de Diego (ms) | México | EE. UU. |
|---|---|---|
| AWS | 36, 27, 16 | 111, 135, 113 |
| GCP | 112.9, 134.1, 98.2 | 263.7, 287.7, 2551.7 |

| Corridas de Juan (ms) | México | EE. UU. |
|---|---|---|
| Azure | 20, 21, 23 | 78, 80, 80 |
| OCI | 60.5, 47.2, 51.4 | 276.9, 587.6, 281.0 |

La captura de CloudPing muestra una sola corrida (16 ms y 113 ms); las demás son registro del integrante.

**Interpretación de nuestras mediciones:** desde la red de Diego, la región de Querétaro tuvo una mediana menor que Virginia del Norte en ambos proveedores: **76.1 % menos en AWS** (27 frente a 113 ms) y **60.8 % menos en GCP** (112.9 frente a 287.7 ms). La mediana de AWS está por debajo de la referencia de 50 ms del acortador, pero esto **no demuestra que el sistema cumpla esa meta**: se midió el acceso a un endpoint de la región, no una redirección de nuestra aplicación desplegada. Los milisegundos de AWS y GCP no deben compararse entre sí porque se usaron métodos distintos. En GCP, una corrida de 2551.7 ms hacia EE. UU. fue un valor atípico; la mediana limita su efecto. Son solo tres mediciones, desde una red y en un momento, así que no representan el desempeño general.
    Desde la red de Juan en el Estado de México (Infinitum, Wi-Fi), tanto Azure como OCI confirmaron la ventaja de usar Querétaro: en Azure (`AzureSpeed`), `Mexico Central` registró una mediana de **21 ms** frente a **80 ms** en `East US` (**73.8 %** menos); en OCI (`curl.exe`, `time_starttransfer`), `mx-queretaro-1` obtuvo **51.4 ms** frente a **281.0 ms** en `us-ashburn-1` (**81.7 %** menos, acotando un valor atípico de 587.6 ms). Al igual que entre AWS y GCP, los milisegundos de Azure y OCI no son comparables entre sí por usar métodos distintos.

### Análisis

**¿Por qué importa la latencia?** Es el tiempo que tarda la comunicación, y se acumula cuando una acción requiere varios viajes de ida y vuelta o llamadas encadenadas entre servicios. Una región cercana puede reducirla, aunque la ruta de red, el proveedor de internet, la caché y el tiempo de procesamiento también influyen.

**Dos casos donde 40–60 ms adicionales pueden ser inaceptables:**

1. **Videojuegos competitivos en línea:** afectan la sincronización y la rapidez de respuesta entre jugadores.
2. **Transacciones financieras de alta frecuencia:** decenas de milisegundos cambian el orden de ejecución de una operación.

En nuestro acortador, la distancia también cuenta para la redirección. El README del proyecto menciona una meta de 50 ms y el documento de SLO fija un p95 de 150 ms; conviene aclarar qué alcance tiene cada cifra antes de evaluarlas.

**¿Qué implica para la soberanía de datos que los hiperescaladores tengan región en Querétaro?** Permite elegir almacenar y procesar datos en México, pero no lo garantiza. Hay que revisar dónde quedan respaldos, réplicas, logs y telemetría, qué servicios son globales, quién tiene acceso, quién administra las llaves de cifrado y a qué jurisdicciones está sujeto el proveedor. La LFPDPPP publicada el 20 de marzo de 2025 regula las transferencias dentro y fuera de México, y en el texto consultado no encontramos una obligación general de residencia local. La guía afirma que la CNBV exige residencia productiva de datos para instituciones financieras; no lo verificamos, así que no lo damos por confirmado.

---

## Actividad 5. Migración y ensayo

## 5A. Plan de migración — Juan

Empresa mexicana de retail con 200 empleados.

<!-- INICIO JUAN: ACTIVIDAD 5A -->
### Asignación de las 7 R

Se asigna una R a cada componente. No es obligatorio usar las siete.

| Componente | R elegida | Destino propuesto | Herramienta | Justificación |
|---|---|---|---|---|
| Apache con PHP/Laravel (50,000 visitas/día) | [JUAN] | [JUAN] | [JUAN] | [JUAN] |
| MySQL 5.7, 100 GB | [JUAN] | [JUAN] | [JUAN] | [JUAN; revisar el fin de soporte de la versión] |
| Archivos, 2 TB | [JUAN] | [JUAN] | [JUAN] | [JUAN] |
| Exchange Server | [JUAN] | [JUAN] | [JUAN] | [JUAN] |
| Inventario en Visual Basic 6 | [JUAN] | [JUAN] | [JUAN] | [JUAN] |

Referencia de las 7 R: Rehost, Replatform, Refactor, Repurchase, Retire, Retain y Relocate.

### Proveedor recomendado

**Proveedor:** [JUAN]

| Criterio (mínimo 3) | Argumento y fuente |
|---|---|
| [JUAN] | [JUAN] |
| [JUAN] | [JUAN] |
| [JUAN] | [JUAN] |

### Costo mensual aproximado

Declarar supuestos: transferencia, tamaño del cómputo, respaldos, alta disponibilidad, licencias y soporte.

| Concepto | Configuración y supuestos | USD/mes |
|---|---|---:|
| [JUAN] | [JUAN] | [JUAN] |
| **Total** | | **[JUAN]** |

Captura: `evidencias/A5_calculadora.png` [PENDIENTE]

### Riesgos

| Riesgo | Impacto | Mitigación |
|---|---|---|
| [JUAN] | [JUAN] | [JUAN] |
| [JUAN] | [JUAN] | [JUAN] |
<!-- FIN JUAN: ACTIVIDAD 5A -->

## 5B. Ensayo integrador

### La nube desde nuestro proyecto: Google Cloud y las oportunidades en México

<!-- ENSAYO-INICIO -->
No contamos todavía con un proyecto de titulación, así que tomamos como referencia nuestro proyecto final de Sistemas Distribuidos: un acortador de URL con estadísticas de uso. Si hoy tuviéramos que elegir un proveedor para llevarlo adelante, elegiríamos Google Cloud. Nuestra experiencia ha sido buena, rápida y positiva, y es la plataforma que más hemos consultado. Esa familiaridad no demuestra que sea la mejor para cualquier sistema, pero sí reduce el esfuerzo con el que empezamos.

También pesa el diseño del proyecto. Sus tres microservicios en Python están pensados para GKE Autopilot, con Cloud SQL para los enlaces, Pub/Sub para los eventos de clic y Firestore para la analítica. En local utilizamos contenedores y emuladores de Pub/Sub y Firestore. Cambiar de proveedor implicaría adaptar integraciones, permisos y despliegue. La capa gratuita y el crédito de prueba ayudan a aprender, pero no significan que toda la arquitectura sea gratis: la base de datos, el balanceador y otros recursos pueden generar cargos. Por eso, antes de desplegar, necesitamos presupuestos, alertas y una rutina de limpieza. En la curva de aprendizaje, GKE exige comprender redes, identidades y Kubernetes. Las certificaciones Associate Cloud Engineer de Google y las de nivel inicial o asociado de AWS pueden servir como rutas ordenadas de estudio, siempre acompañadas de práctica. En cuanto a la demanda laboral, no tenemos datos suficientes para afirmar qué certificación abre más puertas en México; conviene revisar vacantes reales y no aprender una sola marca.

La apertura de regiones cloud en Querétaro amplía el panorama para quienes egresen de Ingeniería en Sistemas Computacionales. Google proyectó que su región contribuiría a generar más de 100,000 empleos y más de 11,000 millones de dólares al PIB mexicano hacia 2030. Son proyecciones del propio proveedor, no empleos garantizados ni exclusivos para ingenieros. Aun así, vemos oportunidades en desarrollo de aplicaciones, operación de plataformas, redes, seguridad, datos y control de costos. Para aprovecharlas no basta con conocer una consola: necesitamos entender sistemas distribuidos, automatización, disponibilidad y protección de datos.

Respecto a la estrategia multicloud, consideramos que puede ser viable para una PyME mexicana, pero no debe ser su punto de partida por obligación. Usar un proveedor para la aplicación principal y otro para respaldos o para un servicio específico puede responder a una necesidad concreta. En cambio, ejecutar toda la operación de forma redundante en dos nubes duplica parte del trabajo: permisos, monitoreo, facturación, capacitación y pruebas de recuperación. Además, mover datos entre proveedores puede añadir costo y latencia. Dos proveedores tampoco garantizan continuidad si ambos dependen de la misma identidad, software o procedimiento de despliegue.

Nuestra recomendación para una PyME sería comenzar con una nube, usar varias zonas cuando el impacto de una caída lo justifique y mantener respaldos recuperables. Contenedores, infraestructura como código y formatos de datos exportables facilitan una posible salida, aunque no eliminan la dependencia. La multicloud tiene sentido cuando existe un requisito medible, presupuesto y personal capaz de operarla. En nuestro caso, concentraríamos primero el aprendizaje en Google Cloud, sin dejar de comparar con AWS. Así decidiríamos con costos, mediciones y necesidades del sistema, además de nuestra buena experiencia.
<!-- ENSAYO-FIN -->

---

## Conclusiones del equipo

1. GCP y AWS ofrecen servicios equivalentes para las diez categorías, pero equivalente no significa idéntico: cambian las unidades de cobro, los límites, las garantías y la forma de operarlos.
2. Un SLA se lee junto con su alcance. Una sola VM y un despliegue en varias zonas tienen garantías distintas, y el SLA de un componente no es la disponibilidad de toda la aplicación. Los créditos no cubren necesariamente las pérdidas del negocio.
3. Los datos de un material de referencia deben contrastarse con fuentes oficiales vigentes. Encontramos diferencias en los SLA de VM y en los créditos máximos, y el incidente de CrowdStrike no debe atribuirse a una falla de Azure.
4. Para el acortador de URL preferimos Google Cloud por nuestra experiencia positiva y porque su diseño ya está orientado a esos servicios. La decisión de región debe apoyarse además en costos y latencia medidos.
5. **Costos y latencia:** [COMPLETAR después de las Actividades 2 y 4: proveedor más económico, diferencia anual y efecto de usar la región de México]

<!-- INICIO JUAN: CONCLUSIÓN -->
**Aporte de Juan:** [Conclusión sobre Azure o el plan de migración]
<!-- FIN JUAN: CONCLUSIÓN -->

---

## Referencias (APA, 7.ª ed.)

Amazon Web Services. (s. f.-a). *Amazon Compute Service Level Agreement*. Recuperado el 29 de noviembre de 2026, de https://aws.amazon.com/compute/sla/

Amazon Web Services. (s. f.-b). *AWS Lambda pricing*. Recuperado el 29 de noviembre de 2026, de https://aws.amazon.com/lambda/pricing/

Amazon Web Services. (s. f.-c). *Amazon EKS pricing*. Recuperado el 29 de noviembre de 2026, de https://aws.amazon.com/eks/pricing/

Amazon Web Services. (s. f.-d). *Amazon Route 53 pricing*. Recuperado el 29 de noviembre de 2026, de https://aws.amazon.com/route53/pricing/

Amazon Web Services. (s. f.-e). *AWS Pricing Calculator*. Recuperado el 29 de noviembre de 2026, de https://calculator.aws/

Amazon Web Services. (2025a). *Now open — AWS Mexico (Central) Region*. https://aws.amazon.com/blogs/aws/now-open-aws-mexico-central-region

Amazon Web Services. (2025b). *AWS Free Tier now offers $200 in credits and 6-month free plan*. https://aws.amazon.com/about-aws/whats-new/2025/07/aws-free-tier-credits-month-free-plan

Cámara de Diputados del H. Congreso de la Unión. (2025). *Ley Federal de Protección de Datos Personales en Posesión de los Particulares*. https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf

CrowdStrike. (2024). *Executive summary: Root cause analysis, Channel File 291*. https://crowdstrike.com/wp-content/uploads/2024/08/Executive-Summary_Root-Cause-Analysis_Channel-File-291.pdf

Google Cloud. (s. f.-a). *Compute Engine Service Level Agreement (SLA)*. Recuperado el 29 de noviembre de 2026, de https://cloud.google.com/compute/sla

Google Cloud. (s. f.-b). *Google Kubernetes Engine pricing*. Recuperado el 29 de noviembre de 2026, de https://cloud.google.com/kubernetes-engine/pricing

Google Cloud. (s. f.-c). *Free Google Cloud features and trial offer*. Recuperado el 29 de noviembre de 2026, de https://cloud.google.com/free

Google Cloud. (s. f.-d). *Cloud Run functions (1st gen) pricing*. Recuperado el 29 de noviembre de 2026, de https://cloud.google.com/functions/pricing-1stgen

Google Cloud. (s. f.-e). *Storage pricing*. Recuperado el 29 de noviembre de 2026, de https://cloud.google.com/storage/pricing

Google Cloud. (s. f.-f). *Cloud DNS pricing*. Recuperado el 29 de noviembre de 2026, de https://cloud.google.com/dns/pricing

Google Cloud. (s. f.-g). *Cloud CDN pricing*. Recuperado el 29 de noviembre de 2026, de https://cloud.google.com/cdn/pricing

Google Cloud. (2024). *Google Cloud announces 41st cloud region in Mexico*. https://cloud.google.com/blog/products/infrastructure/google-cloud-announces-41st-cloud-region-in-mexico

Microsoft. (2024, 20 de julio). *Helping our customers through the CrowdStrike outage*. https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/

Oracle. (s. f.). *Oracle Cloud Infrastructure Service Level Agreement (SLA)*. Recuperado el 29 de noviembre de 2026, de https://www.oracle.com/es/cloud/sla/

ThousandEyes. (2024). *Internet report: CrowdStrike update and Azure outage*. https://thousandeyes.com/blog/internet-report-crowdstrike-update-azure-outage

Wiggers, S. (2026, 3 de julio). *Oracle quietly halves free tier Ampere A1 compute limits with no public announcement*. InfoQ. https://www.infoq.com/news/2026/07/oracle-cloud-free-tier-limits/

<!-- JUAN: agregar las fuentes oficiales de Azure y las que use en 3.2 y 5A -->

---

## Lista de verificación antes de entregar

- [ ] Actividad 1: diez categorías con cuatro proveedores y «Mejor opción» final
- [x] Datos marcados con † verificados o corregidos
- [ ] Actividad 2: tres capturas, desglose, ahorro y reserva a 1 año
- [ ] Actividad 3: respuestas de ambos
- [ ] Actividad 4: capturas de regiones y mediciones reales en al menos 2 proveedores
- [ ] Actividad 5A completa y ensayo revisado por ambos
- [ ] Conclusión 5 y aporte de Juan completos
- [ ] Ningún marcador `[JUAN]`, `[DIEGO]`, `[COMPLETAR]` o `[PENDIENTE]`
- [ ] Capturas sin llaves, contraseñas ni datos de pago
- [ ] Nombre del archivo final: `P4_Equipo02_7CV1.pdf`
