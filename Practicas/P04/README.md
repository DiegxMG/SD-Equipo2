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
| VMs de propósito general | **Virtual Machines** (`D2s v5`): 0.106/h en `Mexico Central`, Linux bajo demanda (Azure Pricing Calculator). Integración nativa con ecosistemas Microsoft y ahorro de licencias con *Azure Hybrid Benefit*. | **Compute** (`VM.Standard.E4.Flex` / `E5.Flex`): cobro modular por OCPU (≈0.025–0.030/OCPU-h en x86) y RAM (≈0.0015/GB-h). Formas flexibles (*Flexible Shapes*) con precios uniformes en todas las regiones. |
| Funciones serverless | **Azure Functions** (plan Consumption): 1 M de ejecuciones y 400,000 GB-s gratis al mes; después 0.20/M de ejecuciones más cómputo. Integración directa con eventos de Azure, GitHub y .NET. | **OCI Functions**: 2 M de invocaciones y 400,000 GB-s gratis al mes; después 0.20/M de invocaciones más cómputo. Basado en el proyecto abierto *Fn Project* (contenedores Docker, menor dependencia del proveedor). |
| Almacenamiento de objetos | **Blob Storage** (Hot, LRS): ≈0.0229/GB-mes en `Mexico Central` (Azure Pricing Calculator) más operaciones. Niveles de acceso (Hot, Cool, Cold, Archive) e integración directa con Azure Data Lake Gen2. | **Object Storage** Standard: ≈0.0255/GB-mes (tarifa global uniforme) más solicitudes. Incluye **10 TB/mes de salida gratuita a internet** y *Auto-Tiering* automático. |
| BD relacional gestionada | **Azure Database for PostgreSQL** (Flexible Server) / **Azure SQL**: cobro por vCore, disco y respaldos (ej. `B2afsv2` desde 57.82/mes en `Mexico Central`). Fuerte integración con SQL Server y Microsoft Entra ID. | **Autonomous Database** / **HeatWave MySQL**: cobro por ECPU/OCPU y almacenamiento. Base de datos autónoma con parcheo, escalado y optimización de consultas automatizados. |
| BD NoSQL | **Azure Cosmos DB**: cobro por Unidades de Solicitud (RU/s) o modo serverless y almacenamiento; nivel gratuito de 1,000 RU/s y 25 GB. Multimodelo (NoSQL, MongoDB, Cassandra) con replicación global llave en mano. | **OCI NoSQL Database Cloud Service**: cobro por unidades de lectura/escritura (o bajo demanda) y almacenamiento (0.25/GB-mes). Latencia predecible de milisegundos con modelos clave-valor, documental y columnar. |
| Kubernetes gestionado | **AKS (Azure Kubernetes Service)**: plano de control gratuito en nivel *Free* (0.10/clúster-hora en *Standard* con SLA respaldado) más nodos. Integración nativa con Entra ID y GitHub Actions. | **OKE (Container Engine for Kubernetes)**: plano de control gratuito en clústeres básicos (0.10/clúster-hora en *Enhanced*) más nodos. Soporta nodos virtuales (*serverless*) y formas de cómputo flexibles. |
| CDN | **Azure Front Door** (Standard/Premium): tarifa base mensual (desde ≈35/mes en Standard) más transferencia y solicitudes. Combina CDN, balanceo global de capa 7 y WAF en un mismo servicio. | **OCI Edge Services** (integración con Cloudflare/Akamai): no opera una CDN tradicional propia, sino integraciones directas con socios y WAF/DNS perimetral; sus 10 TB/mes de egress gratuito abaratan conectar una CDN externa. |
| DNS gestionado | **Azure DNS**: 0.50/zona-mes (primeras 25) y 0.40/M de consultas (primeros 1,000 M). Red anycast global integrada con zonas privadas de VNet y Azure Traffic Manager. | **OCI DNS**: cobro por volumen de consultas (≈0.85/M) con gestión avanzada de tráfico (*Traffic Management Steering*). Respaldado por la red global anycast heredada de Dyn. |
| API de IA generativa | **Microsoft Foundry / Azure OpenAI Service**: cobro por millón de tokens (entrada/salida) o capacidad aprovisionada según modelo. Acceso empresarial con cumplimiento corporativo a modelos de OpenAI y catálogo de terceros. | **OCI Generative AI**: cobro por tokens bajo demanda o clústeres dedicados por hora. Modelos de Cohere y Meta Llama con opción de clústeres dedicados sin compartir infraestructura. |
| Monitoreo y observabilidad | **Azure Monitor y Log Analytics**: cobro por GB de logs ingeridos (primeros 5 GB/mes gratis), métricas y alertas. Correlación de aplicaciones con Application Insights y soporte para Prometheus gestionado. | **OCI Monitoring y Logging**: asignación gratuita mensual de 500 M de puntos de métricas y 10 GB de logs; cobro por excedente. Integrado de forma nativa en toda la tenencia con bajo costo de ingesta. |
<!-- FIN JUAN: ACTIVIDAD 1 -->

### 1C. Mejor opción

La columna preliminar compara solo GCP y AWS según las necesidades del equipo. La decisión final debe considerar los cuatro proveedores.

| Categoría | Preliminar (GCP/AWS) | Criterio | Final entre los 4 (Juan) |
|---|---|---|---|
| VMs | GCP | Menor precio de referencia; confirmar con la misma región y configuración | **OCI** por precio modular y formas flexibles (**GCP** entre los tres cotizados en Querétaro por menor costo de instancia) |
| Serverless | AWS | Menor tarifa por solicitud; GCP incluye más invocaciones gratis y falta comparar el cómputo | **OCI** (combina 2 M de invocaciones gratis con 0.20/M y base abierta; **GCP** si se prioriza integración con nuestro proyecto) |
| Objetos | GCP | Menor tarifa de referencia por capacidad | **OCI** cuando hay tráfico saliente alto (10 TB/mes gratis); **Azure / GCP** por menor tarifa base por GB en almacenamiento regional |
| BD relacional | AWS | Más opciones de motores | **AWS** por mayor variedad de motores (**Azure** como alternativa más económica en nuestra cotización de PostgreSQL en Querétaro) |
| BD NoSQL | GCP | Firestore ya forma parte del diseño del acortador | **GCP** (se mantiene Firestore por sincronización en tiempo real e integración con el acortador; Cosmos DB destaca solo si se requiere escala multimodelo global) |
| Kubernetes | GCP | Autopilot y crédito mensual de GKE; el equipo ya tiene sus manifiestos para GKE | **GCP** (se mantiene GKE por Autopilot y el crédito mensual; AKS y OKE son fuertes alternativas si se busca plano de control gratuito básico) |
| CDN | AWS | Capa gratuita y funciones en el borde | **AWS** (se mantiene CloudFront por su capa gratuita permanente de 1 TB/mes, frente al costo fijo base de Azure Front Door y la ausencia de CDN propia en OCI) |
| DNS | GCP | Menor precio por zona | **GCP** (se mantiene Cloud DNS por menor tarifa por zona de 0.20/mes frente a 0.50/mes en AWS y Azure) |
| IA generativa | GCP | Acceso a Gemini; la elección depende del modelo requerido | **GCP / Azure** según el modelo (GCP para Gemini y nuestro proyecto; Azure si se requieren modelos OpenAI con respaldo empresarial) |
| Monitoreo | GCP | El diseño del acortador ya contempla Cloud Monitoring y PromQL | **GCP** (se mantiene por los 50 GiB de logs gratis y compatibilidad PromQL ya prevista en el proyecto, seguido de OCI por su cuota de métricas) |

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
| [AWS (Compromiso 1 año)](https://calculator.aws/) | [Reserva AWS 1 año](evidencias/P04/A2_aws_reserva.png) | Diego |
| [Azure](https://azure.microsoft.com/pricing/calculator/) | [Cotización Azure](evidencias/P04/A2_azure.png) | Juan |

### Ahorro y compromiso a 1 año — Juan, con los datos de ambos

<!-- INICIO JUAN: ACTIVIDAD 2 -->
- **Más barato:** Azure (`Mexico Central`) — **207.42 USD/mes** (**2,489.04 USD/año**)
- **Más caro:** AWS (`mx-central-1`) — **250.55 USD/mes** (**3,006.60 USD/año**)
- **Ahorro anual** = (250.55 − 207.42) × 12 = **517.56 USD/año** (43.13 USD/mes)
- **Ahorro porcentual** = (250.55 − 207.42) / 250.55 × 100 = **17.21 %**

| Proveedor más caro | Anual bajo demanda | Anual con reserva o compromiso a 1 año | Ahorro | Modalidad de pago | Captura |
|---|---:|---:|---:|---|---|
| AWS (`mx-central-1`) | 3,006.60 USD | 2,278.92 USD | 727.68 USD (24.20 %) | Sin anticipo (*1-Yr No Upfront*) | [Reserva AWS 1 año](evidencias/P04/A2_aws_reserva.png) |

**Desglose del escenario comprometido en AWS (189.91 USD/mes):** el descuento a 1 año sin anticipo aplica sobre los componentes elegibles de cómputo —**Compute Savings Plans** en EC2 (`m6i.large` + 50 GB EBS `gp3` baja de 77.78 a **58.26 USD/mes**) e **Instancia Reservada** en RDS (`db.t4g.medium` + 20 GB `gp3` baja de 93.67 a **58.85 USD/mes**)—, mientras que S3 con 500 GB de salida (**47.70 USD/mes**) e IPv4 pública (**3.65 USD/mes**) mantienen su tarifa base. *(Nota: el Application Load Balancer registra **21.45 USD/mes** al modelar exclusivamente los 500 GB/mes de bytes procesados, frente a los 27.75 USD/mes de la cotización bajo demanda que incluía conexiones adicionales).*

**¿Justifica cambiar de proveedor?** No para una infraestructura ya desplegada en producción. Aunque bajo demanda Azure ahorra **43.13 USD/mes** (**517.56 USD/año**) frente a AWS, el costo de migración —estimado conservadoramente entre **1,200 y 2,000 USD** al contemplar de 40 a 60 horas de ingeniería, reconfiguración de redes e IAM, pruebas de carga, transferencia de datos, ventana de corte y capacitación— tardaría entre **28 y 46 meses** en recuperarse ($\text{recuperación} = 1,500 / 43.13 \approx 34.8\text{ meses}$). Además, si el equipo ya opera en AWS, aplicar compromisos a 1 año sin anticipo reduce el gasto anual a **2,278.92 USD/año** (ahorrando **727.68 USD/año** sin riesgo de caída ni retrabajo), por lo que solo convendría elegir Azure desde el inicio en un despliegue nuevo.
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

| Alcance | Proveedor 1: Azure (Virtual Machines) | Proveedor 2: OCI (Compute) |
|---|---|---|
| Una instancia | **95 %** (Standard HDD), **99.5 %** (Standard SSD) y **99.9 %** (Premium SSD o Ultra Disk en todos los discos) | **99.95 %** (conectividad de instancia individual) |
| Varias zonas | **99.99 %** (al menos dos VM en dos o más Zonas de Disponibilidad de la misma región; 99.95 % en Availability Set) | **99.99 %** (al menos dos instancias distribuidas en distintos Dominios de Disponibilidad o de Fallo) |

### Cálculos

Base de cálculo: año de 365 días (8,760 h = 525,600 min) y mes de 30 días (720 h = 43,200 min). Fórmula: $\text{inactividad} = (1 - \text{SLA}/100) \times \text{minutos del periodo}$.

| SLA | Disponibilidad anual | Inactividad máx./año | Inactividad máx./mes |
|---|---:|---:|---:|
| 99 % | 8,672.40 h | 5,256.00 min (87.60 h) | 432.00 min (7.20 h) |
| 99.9 % | 8,751.24 h | 525.60 min (8.76 h) | 43.20 min |
| 99.95 % | 8,755.62 h | 262.80 min (4.38 h) | 21.60 min |
| 99.99 % | 8,759.12 h | 52.56 min (0.876 h) | 4.32 min |
| 99.999 % | 8,759.91 h | 5.26 min | 0.43 min (25.92 s) |

**a) ¿Por qué Azure ofrece 95 % para una VM con HDD y 99.99 % en varias zonas?**  
En el SLA oficial vigente de *Azure Virtual Machines*, el nivel garantizado para una **instancia única** depende directamente de la clase de disco utilizada para el sistema operativo y los datos: **95 %** con *Standard HDD*, **99.5 %** con *Standard SSD* y **99.9 %** con *Premium SSD* o *Ultra Disk*. El 95 % refleja un doble riesgo: el disco mecánico tiene mayor tasa de fallo/latencia y una sola VM constituye un punto único de fallo frente a mantenimiento o caída del servidor físico. En contraste, el **99.99 %** exige eliminar ese punto único desplegando **al menos dos VM en dos o más Zonas de Disponibilidad** (centros de datos independientes en energía, red y enfriamiento dentro de la misma región). Para que la aplicación realmente alcance ese nivel, además de las VM multizona se requiere un balanceador con redundancia de zona (*Azure Load Balancer Standard* o *Application Gateway v2*), aplicaciones sin estado (*stateless*), una base de datos con alta disponibilidad multizona y pruebas periódicas de conmutación (*failover*), recordando que cualquier componente en serie reduce la disponibilidad compuesta total.

**b) Pérdida potencial con 10,000 USD por hora**  
- Con **99.9 %**: $8.76\text{ h/año} \times 10,000\text{ USD/h} =$ **87,600 USD/año** en el peor caso permitido.
- Con **99.99 %**: $0.876\text{ h/año} \times 10,000\text{ USD/h} =$ **8,760 USD/año**.
- **Pérdida potencial evitada:** $87,600 - 8,760 =$ **78,840 USD/año**.

Invertir en una arquitectura de 99.99 % se justifica financieramente cuando el **costo anual incremental** (instancias adicionales, balanceo redundante, base de datos HA y operación) es menor que los **78,840 USD** de exposición anual, considerando además el daño reputacional. Conviene recordar que el SLA no funciona como un seguro: los créditos otorgados por incumplimiento se limitan a un porcentaje de la factura del recurso afectado y no compensan las pérdidas comerciales del negocio.

**c) Incidente de CrowdStrike de julio de 2024**  
La interrupción global del 19 de julio de 2024 **no fue causada por una falla en la infraestructura de Microsoft Azure**. Su origen fue una actualización defectuosa de contenido (*Channel File 291*) del sensor de seguridad *CrowdStrike Falcon*, que al recibir un campo inesperado provocó una lectura de memoria fuera de límites a nivel de kernel y bloqueó millones de equipos Windows con pantalla azul (BSOD). Microsoft estimó alrededor de **8.5 millones de dispositivos afectados** (menos del 1 % del parque de Windows); aunque entre el 18 y 19 de julio también ocurrió una incidencia en la región *Central US* de Azure por un cambio de configuración, fue un evento independiente.  
**Lecciones de arquitectura resiliente:** tener múltiples zonas o incluso varias nubes no evita una caída masiva si todos los servidores ejecutan el mismo agente y reciben la misma actualización simultáneamente (falla correlacionada). Es indispensable aplicar despliegues graduales por anillos (*canary* y anillos escalonados), validar actualizaciones en entornos de prueba, aislar agentes críticos y contar con procedimientos probados de recuperación cuando el sistema operativo no logra arrancar.

**d) SLA de rendimiento en OCI**  
A diferencia de los contratos enfocados únicamente en conectividad, Oracle Cloud Infrastructure estructura garantías de **disponibilidad**, **capacidad de administración** (control plane/API) y **rendimiento** en servicios específicos como *Block Volume* y redes. Un SLA de rendimiento implica que el servicio puede incumplir el contrato aunque siga «en línea» si opera de forma sostenida por debajo de las métricas comprometidas (por ejemplo, IOPS o ancho de banda), otorgando créditos de servicio ante esa degradación.  
**Ejemplo práctico:** una cadena de tiendas minoristas durante el Buen Fin cuya base de datos de inventario y punto de venta corre sobre volúmenes de bloque. Si los discos siguen respondiendo (100 % disponibles) pero sus IOPS caen a una fracción de lo contratado, cada consulta de precio o cobro en caja tarda decenas de segundos, generando filas y pérdida de ventas; bajo un SLA solo de disponibilidad no habría reclamo posible, mientras que un SLA de rendimiento reconoce esa degradación operativa.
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
| Apache con PHP/Laravel (50,000 visitas/día) | **Replatform** | **Azure App Service** (Linux, 2 instancias con autoescalado) | Azure App Service Migration Assistant / GitHub Actions | Permite ejecutar PHP/Laravel sin administrar el servidor web ni el sistema operativo, absorbiendo picos de tráfico (~50,000 visitas/día) con escalado automático y sin reescribir el código. |
| MySQL 5.7, 100 GB | **Replatform** | **Azure Database for MySQL – Flexible Server** (MySQL 8.0/8.4, HA) | Azure Database Migration Service (DMS) / `mysqldump` | MySQL 5.7 alcanzó su **fin de soporte (EOL) en octubre de 2023** y ya no recibe parches de seguridad. Migrar a servicio gestionado en versión 8.x resuelve la obsolescencia, automatiza respaldos y aporta alta disponibilidad. |
| Archivos, 2 TB | **Replatform** | **Azure Files** (Standard, nivel Hot, LRS/ZRS) | AzCopy / Azure File Sync | Mantiene el acceso mediante protocolo SMB (carpetas compartidas familiares para los 200 empleados) con durabilidad gestionada en la nube y sin administrar discos ni servidores de archivos físicos. |
| Exchange Server | **Repurchase** | **Microsoft 365 / Exchange Online** (Plan 1 o Business Basic) | Exchange Hybrid / Herramientas nativas de migración de Microsoft 365 | Operar Exchange local implica alta carga de parcheo y riesgo de seguridad. Sustituirlo por SaaS elimina la administración de servidores de correo y ofrece integración directa con identidades de la empresa. |
| Inventario en Visual Basic 6 | **Retain** | Mantener temporalmente en servidor local aislado (*on-premises*) | N/A (aislamiento en VLAN y respaldo diario mientras se planifica reemplazo) | Visual Basic 6 carece de soporte oficial desde 2008 y presenta fuertes dependencias del entorno Windows heredado. Migrarlo tal cual a la nube trasladaría deuda técnica y riesgos de seguridad; conviene retenerlo aislado a corto plazo mientras se evalúa su reemplazo (*Repurchase*) por un ERP moderno. |

Referencia de las 7 R: Rehost, Replatform, Refactor, Repurchase, Retire, Retain y Relocate.

### Proveedor recomendado

**Proveedor:** Microsoft Azure (`Mexico Central`, Querétaro)

| Criterio (mínimo 3) | Argumento y fuente |
|---|---|
| **Integración nativa con el ecosistema Microsoft** | La empresa ya opera Exchange Server y aplicaciones Windows; Azure ofrece identidad unificada con Microsoft Entra ID y migración directa hacia Microsoft 365 / Exchange Online sin conectores de terceros (Microsoft Learn, 2026). |
| **Baja latencia y presencia local en México** | La región `Mexico Central` en Querétaro ofrece Zonas de Disponibilidad y redujo la latencia en nuestras mediciones a **21 ms** (73.8 % menos frente a `East US`), clave para el portal de retail y el acceso diario de los 200 empleados a archivos y correo (Microsoft Azure, 2026). |
| **Costo competitivo en servicios gestionados** | En nuestra cotización de la Actividad 2 en Querétaro, Azure resultó el proveedor más económico (**207.42 USD/mes**, 17.21 % menos que AWS), destacando especialmente en bases de datos gestionadas y transferencia de salida (Azure Pricing Calculator, 2026). |
| **Facilidad de migración por fases** | Herramientas nativas como *Azure Migrate*, *Azure Database Migration Service* y *Azure File Sync* permiten migrar la base de datos y los 2 TB de archivos con mínima interrupción operativa (Microsoft Learn, 2026). |


### Costo mensual aproximado

Declarar supuestos: transferencia, tamaño del cómputo, respaldos, alta disponibilidad, licencias y soporte.

Estimación bajo demanda (*Pay-as-you-go*, 730 h/mes, USD sin impuestos) en la región **`Mexico Central`** (Querétaro).

| Componente | Servicio / Configuración | Costo mensual (USD) | Costo anual (USD) |
|---|---|---:|---:|
| Portal web (PHP/Laravel) | **Azure App Service** (Linux, Standard `S1`, 2 instancias) | 152.57 | 1,830.84 |
| Base de datos (MySQL 8.x, 100 GB) | **Azure Database for MySQL – Flexible Server** (`D2ds v4`, 2 vCore, 100 GiB, Alta Disponibilidad) | 299.92 | 3,599.04 |
| Archivos compartidos (2 TB) | **Azure Files** (Standard HDD, LRS, Pay-as-you-go, 2,048 GiB + transacciones básicas) | 64.82 | 777.84 |
| Transferencia de salida | **Bandwidth** (Internet Egress, `Microsoft Global Network`, 1,000 GB/mes) | 78.30 | 939.60 |
| **Subtotal infraestructura Azure** | **Cotización en Azure Pricing Calculator** | **595.61** | **7,147.32*** |
| Correo corporativo (200 empleados) | **Exchange Online Plan 1** (SaaS, 200 licencias × 4.00 USD/usuario/mes) | 800.00 | 9,600.00 |
| Inventario en Visual Basic 6 | **Retain** (*on-premises* aislado; sin cargo nuevo en nube) | 0.00 | 0.00 |
| **TOTAL ESTIMADO** | **Infraestructura Azure + Licenciamiento SaaS** | **1,395.61** | **16,747.32** |

*\*Nota: La calculadora de Azure muestra 7,147.27 USD/año por redondeo interno de tarifas por hora. Evidencia: [Cotización Plan de Migración Azure](evidencias/P04/A5_calculadora.png).*

### Riesgos

| Riesgo | Impacto | Mitigación |
|---|---|---|
| **Incompatibilidad al actualizar MySQL 5.7 a 8.x** (consultas obsoletas, modos SQL o codificación en Laravel) | Alto — caída del sitio web o errores en pedidos durante la salida a producción. | Ejecutar una migración de prueba en un entorno *staging*, validar compatibilidad con *MySQL Shell Upgrade Checker* y correr pruebas funcionales antes del corte. |
| **Interrupción del correo y acceso a los 2 TB de archivos durante la transferencia** | Alto — pérdida de productividad de los 200 empleados y retrasos en atención a clientes. | Migrar buzones por lotes con configuración híbrida en Exchange y usar *Azure File Sync* para sincronizar los 2 TB en segundo plano antes del cambio final en horario nocturno. |
| **Obsolescencia y fallo del sistema de inventario en Visual Basic 6** | Crítico — paro en el control de existencias al no existir soporte del fabricante. | Mantener el servidor aislado sin exposición a internet, automatizar respaldos diarios en la nube (Azure Backup) y definir un plan a 6–12 meses para sustituirlo por un sistema moderno. |
| **Desviación de costos por tráfico inesperado o licenciamiento** | Medio — exceso en el presupuesto mensual de TI. | Configurar presupuestos y alertas en *Azure Cost Management* (50 %, 80 % y 100 %), activar reglas con tope de autoescalado en App Service y evaluar reservas a 1 año tras 3 meses de operación estable. |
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
5. **Costos y latencia:** En la comparativa bajo demanda en Querétaro, **Azure (`Mexico Central`)** fue el proveedor más económico (**207.42 USD/mes**; **2,489.04 USD/año**), logrando un ahorro anual de **517.56 USD (17.21 %)** frente a **AWS (`mx-central-1`)**, que resultó el más costoso (**250.55 USD/mes**; **3,006.60 USD/año**), mientras que **GCP** quedó en una posición intermedia preliminar (**241.30 USD/mes**). No obstante, comprometer los recursos elegibles de AWS a 1 año sin anticipo reduce su costo a **189.91 USD/mes** (**2,278.92 USD/año**, un ahorro de **727.68 USD/año**, 24.20 %), cifra que no es comparable directamente con las cotizaciones bajo demanda de los demás proveedores. En latencia, usar la región de Querétaro redujo la mediana frente a Virginia del Norte en **76.1 %** (AWS), **60.8 %** (GCP), **73.8 %** (Azure) y **81.7 %** (OCI); son tres mediciones por región desde una sola red y con métodos distintos, por lo que los milisegundos no deben compararse entre proveedores.

<!-- INICIO JUAN: CONCLUSIÓN -->
### Conclusiones — Juan Antonio Mirón Xochipa

El análisis comparativo entre AWS, Azure, Google Cloud y Oracle Cloud demostró que no existe un proveedor «mejor» en abstracto, sino opciones más adecuadas según el perfil de la carga de trabajo y la arquitectura. En nuestra cotización en Querétaro (Actividad 2), **Azure (`Mexico Central`) resultó la alternativa más económica bajo demanda con 207.42 USD/mes**, logrando un ahorro del **17.21 %** frente a AWS (250.55 USD/mes), impulsado por menores costos en base de datos gestionada y salida a internet; sin embargo, también comprobamos que ese ahorro no justificaría por sí solo migrar un sistema ya en producción debido al costo y tiempo de retorno de la ingeniería de migración.

En el plano técnico, las pruebas de red desde el Estado de México confirmaron el impacto directo de contar con regiones locales en Querétaro: **Azure redujo la latencia en 73.8 % (21 ms frente a 80 ms en Virginia)** y **OCI en 81.7 % (51.4 ms frente a 281.0 ms)**, haciendo viable operar aplicaciones sensibles a latencia y con requisitos de residencia de datos en México. Finalmente, el análisis de SLAs y el plan de migración con las 7 R evidenciaron que la confiabilidad depende del diseño (alta disponibilidad multizona, despliegues graduales y reemplazo de software obsoleto como MySQL 5.7 o aislamiento temporal de VB6) y no únicamente del contrato del proveedor.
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

AzureSpeed. (2026). *Azure Latency Test*. https://www.azurespeed.com/Azure/Latency

CrowdStrike. (2024, 6 de agosto). *External technical root cause analysis — Channel File 291*. https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/

Microsoft. (2024, 20 de julio). *Helping our customers through the CrowdStrike outage*. The Official Microsoft Blog. https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/

Microsoft. (2026). *Compare Exchange Online plans*. https://www.microsoft.com/microsoft-365/exchange/compare-microsoft-exchange-online-plans
- 
- Microsoft Azure. (2026). *Azure global infrastructure: Mexico Central region*. https://azure.microsoft.com/explore/global-infrastructure/geographies/
  
Microsoft Azure. (2026). *Azure Pricing Calculator*. https://azure.microsoft.com/pricing/calculator/
  
Microsoft Learn. (2026). *Cloud Adoption Framework for Azure: Migrate*. https://learn.microsoft.com/azure/cloud-adoption-framework/migrate/
  
Microsoft Licensing. (2026). *Service Level Agreements (SLA) for Online Services — Virtual Machines*. https://www.microsoft.com/licensing/docs/view/Service-Level-Agreements-SLA-for-Online-Services

Oracle. (2023). *MySQL 5.7 End of Life (EOL) — Oracle Lifetime Support Policy*. https://www.mysql.com/support/eol-notice.html
  
Oracle Cloud Infrastructure. (2026). *OCI Cloud Pricing & Cost Estimator*.
https://www.oracle.com/cloud/price-list/
  
Oracle Cloud Infrastructure. (2026). *Oracle Cloud Infrastructure Service Level Agreements (Pillar Document)*. https://www.oracle.com/cloud/sla/

- Microsoft Azure. (2026). *Azure Cosmos DB pricing*. https://azure.microsoft.com/en-us/pricing/details/cosmos-db/
  
- Microsoft Azure. (2026). *Azure Database for PostgreSQL – Flexible Server pricing*. https://azure.microsoft.com/en-us/pricing/details/postgresql/flexible-server/
  
- Microsoft Azure. (2026). *Azure DNS pricing*. https://azure.microsoft.com/en-us/pricing/details/dns/
  
- Microsoft Azure. (2026). *Azure Front Door pricing*. https://azure.microsoft.com/en-us/pricing/details/frontdoor/
  
- Microsoft Azure. (2026). *Azure Functions pricing*. https://azure.microsoft.com/en-us/pricing/details/functions/
  
- Microsoft Azure. (2026). *Azure Kubernetes Service (AKS) pricing*. https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/
  
- Microsoft Azure. (2026). *Azure Monitor pricing*. https://azure.microsoft.com/en-us/pricing/details/monitor/
  
- Microsoft Azure. (2026). *Blob Storage pricing*. https://azure.microsoft.com/en-us/pricing/details/storage/blobs/
  
- Microsoft Azure. (2026). *Linux Virtual Machines pricing*. https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/
  
- Microsoft Azure. (2026). *Microsoft Foundry (Azure AI) pricing*. https://azure.microsoft.com/en-us/pricing/details/microsoft-foundry/
  
- Oracle Cloud Infrastructure. (2026). *Calculating cost in OCI Generative AI*. Oracle Help Center. https://docs.oracle.com/en-us/iaas/Content/generative-ai/calculate-cost.htm
  
- Oracle Cloud Infrastructure. (2026). *DNS and Traffic Management documentation*. Oracle Help Center. https://docs.oracle.com/en-us/iaas/Content/DNS/home.htm
  
- Oracle Cloud Infrastructure. (2026). *OCI Functions concepts*. Oracle Help Center. https://docs.oracle.com/en-us/iaas/Content/Functions/Concepts/functionsconcepts.htm
  
- Oracle Cloud Infrastructure. (2026). *OCI IaaS and PaaS services highlights*. https://www.oracle.com/cloud/iaas-paas/
  
- Oracle Cloud Infrastructure. (2026). *Oracle Cloud Infrastructure (OCI) services overview*. https://www.oracle.com/cloud/

---

## Lista de verificación antes de entregar

- [x] Actividad 1: diez categorías con cuatro proveedores y «Mejor opción» final
- [x] Datos marcados con † verificados o corregidos
- [x] Actividad 2: tres capturas, desglose, ahorro y reserva a 1 año
- [x] Actividad 3: respuestas de ambos
- [x] Actividad 4: capturas de regiones y mediciones reales en al menos 2 proveedores
- [x] Actividad 5A completa y ensayo revisado por ambos
- [x] Conclusión 5 y aporte de Juan completos
- [x] Ningún marcador `[JUAN]`, `[DIEGO]`, `[COMPLETAR]` o `[PENDIENTE]`
- [x] Capturas sin llaves, contraseñas ni datos de pago
- [x] Nombre del archivo final: `P4_Equipo02_7CV1.pdf`