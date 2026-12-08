# Práctica 2: Acuerdo de nivel de servicio (SLA) y diseño de SLOs del proyecto

* **Proyecto:** Acortador de URLs con estadísticas de uso (Equipo 2 — Grupo 7CV1)
* **Proveedor principal:** Google Cloud Platform (GCP)
* **Profesor:** Rodrigo Ojeda Santillán
* **Sesión:** 15 de septiembre de 2026
* **Integrantes:**
  * Diego Mendieta González (`DiegxMG`)
  * Juan Antonio Mirón Xochipa (`Johnny06spider`)

---

## 1. Anatomía de los SLAs reales (Tabla 1)

| Integrante | Servicio y URL (fecha) | Compromiso por configuración | Definición de inactividad | Exclusiones | Créditos | Reclamación | Min/mes permitidos |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Diego Mendieta (`DiegxMG`) | **GKE** ([cloud.google.com/kubernetes-engine/sla](https://cloud.google.com/kubernetes-engine/sla), 26/11/2026) | **Clúster Zonal (control plane):** ≥ 99.5%<br>**Clúster Regional / Autopilot (control plane):** ≥ 99.95%<br>**Autopilot Pods en múltiples zonas:** ≥ 99.9%<br>*(Querétaro `northamerica-south1` incluido en el estándar global sin penalización)* | Pérdida de conectividad del plano de control hacia todos los Pods aplicables (Autopilot) o pérdida de acceso externo/API de Kubernetes durante **≥ 5 minutos consecutivos**. | 1. Mantenimiento programado (*Scheduled Downtime*).<br>2. Fallas en instancias VM/red subyacentes (cubiertas por Compute SLA).<br>3. Falla de nodos o Pods de usuario.<br>4. Versiones fuera de canales *Stable*/*Regular*. | **Autopilot Pods / Control Plane:**<br>99.0%–<99.9% (o <99.95%): **10%**<br>95.0%–<99.0%: **25%**<br><95.0%: **50%** (tope).<br>*Con 99.0% sobre $100 USD:* **$10 USD (10%)**. | Notificar a soporte técnico en **≤ 30 días** con *server log files* (fechas y horas). Crédito a facturas futuras. **Sí es remedio único**. | **Zonal:** 216 min<br>**Regional/Autopilot CP:** 21.6 min<br>**Autopilot Pods:** 43.2 min |
| Diego Mendieta (`DiegxMG`) | **Cloud Load Balancing** ([cloud.google.com/compute/sla](https://cloud.google.com/compute/sla), 26/11/2026) | **Nivel Premium:** ≥ 99.99%<br>**Nivel Estándar:** ≥ 99.9%<br>*(Querétaro `northamerica-south1` incluido en Nivel Premium sin penalización)* | Pérdida de conectividad externa en las IPs de reenvío hacia backends saludables por falla de Google durante **≥ 1 minuto consecutivo**. | 1. Funciones en vista previa (*Preview*).<br>2. Funciones excluidas en documentación.<br>3. Fuerza mayor (fuera del control de Google).<br>4. Software/hardware del cliente o terceros, abusos o límites de cuotas. | **Nivel Premium:**<br>99.00%–<99.99%: **10%**<br>95.00%–<99.00%: **25%**<br><95.00%: **100%**.<br>*Con 99.0% sobre $100 USD:* **$10 USD (10%)**. | Notificar a soporte técnico en **≤ 60 días** con logs de fechas y horas de corte. Crédito a facturas futuras. **Sí es remedio único**. | **Premium:** 4.32 min<br>**Estándar:** 43.2 min |
| Juan Antonio Mirón (`Johnny06spider`) | **Cloud SQL** ([cloud.google.com/sql/sla](https://cloud.google.com/sql/sla), 30/11/2026) | **Instancia única (sin HA):** Sin cobertura de SLA<br>**Enterprise Edition HA:** ≥ 99.95%<br>**Enterprise Plus (HA o grupo de lectura ≥ 2 nodos):** ≥ 99.99%<br>*(Querétaro `northamerica-south1` incluido en el estándar global sin penalización)* | Pérdida de conectividad externa o imposibilidad de establecer conexión con una instancia HA por falla de Google durante **≥ 1 minuto consecutivo** (excluye *failover* estándar). | 1. Instancias sin Alta Disponibilidad (HA) o en *Preview*.<br>2. Mantenimiento programado (*Scheduled Downtime*).<br>3. Fuerza mayor (fuera del control de Google).<br>4. Fallas por software, consultas, configuración del cliente o límites de cuotas. | **HA Enterprise (99.95%):**<br>99.0%–<99.95%: **10%**<br>95.0%–<99.0%: **25%**<br><95.0%: **50%**.<br>*Con 99.0% sobre $100 USD:* **$10 USD (10%)**. | Notificar a soporte técnico en **≤ 30 días** con *server log files* (fechas y horas). Crédito a facturas futuras. **Sí es remedio único**. | **Sin HA:** Sin SLA<br>**HA Enterprise:** 21.6 min<br>**HA Enterprise Plus:** 4.32 min |
| Juan Antonio Mirón (`Johnny06spider`) | **Cloud Storage** ([cloud.google.com/storage/sla](https://cloud.google.com/storage/sla), 30/11/2026) | **Regional (Standard):** ≥ 99.9%<br>**Multi-regional / Dual-region (Standard):** ≥ 99.95%<br>**Nearline / Coldline / Archive (Regional):** ≥ 99.0%<br>*(Aplica a todas las regiones excepto Estocolmo; Querétaro `northamerica-south1` entra en Regional Standard ≥ 99.9%)* | Periodo de **≥ 1 minuto consecutivo** con una tasa de error (*Error Rate*) superior al **5%** en peticiones válidas por falla interna de Google. | 1. Funciones en vista previa (*Preview*) o excluidas en documentación.<br>2. Fuerza mayor (fuera del control de Google).<br>3. Fallas causadas por software, hardware o red del cliente o terceros.<br>4. Abusos, incumplimiento de políticas de uso o exceso de cuotas. | **Regional Standard (99.9%):**<br>99.0%–<99.9%: **10%**<br>95.0%–<99.0%: **25%**<br><95.0%: **50%**.<br>*Con 99.0% sobre $100 USD:* **$10 USD (10%)**. | Notificar a soporte técnico en **≤ 30 días** con registros (*log files*) de fechas, horas y errores. Crédito a facturas futuras. **Sí es remedio único**. | **Regional Standard:** 43.2 min<br>**Multi/Dual-region:** 21.6 min<br>**Regional Archive/Coldline:** 432 min |

---

## 2. Cadena de dependencias y disponibilidad compuesta (Tabla 2)

Diagrama de arquitectura de dependencias: [docs/arquitectura/cadena_dependencias.png](../../docs/arquitectura/cadena_dependencias.png)

| Componente | SLA individual | SLA redundante | En serie o paralelo | Costo extra de la redundancia (USD/mes) |
| :--- | :--- | :--- | :--- | :--- |
| **DNS (Cloud DNS)** | 100.00% | 100.00% | Serie | $0 (incluido) |
| **Balanceador (Cloud Load Balancing)** | 99.90% (Estándar) | 99.99% (Premium) | Serie | ~$0–$5 (diferencia de tráfico Premium Tier) |
| **Cómputo (GKE Autopilot)** | 99.50% (Zonal CP) | 99.90% (Pods multizona) | Paralelo (réplicas entre zonas) | Incluido en Autopilot ($30–$60 base) |
| **Base de datos (Cloud SQL)** | Sin SLA* *(99.50% ref. operativa)* | 99.95% (HA multizona) | Paralelo (primaria + standby) | ~$10–$25 extra (duplica instancia mínima) |
| **Objetos (Cloud Storage)** | 99.90% (Regional Standard) | 99.95% (Multi/Dual-region) | Fuera de ruta crítica | ~$0–$2 |
| **Compuesto sin / con redundancia** | **98.9035%** *(con ref. SQL)* | **99.8401%** | — | — |
| **Minutos al mes sin / con redundancia** | **473.7 min/mes** | **69.1 min/mes** | — | — |

*\*Nota: Cloud SQL sin Alta Disponibilidad (HA) no cuenta con cobertura contractual de SLA; se toma 99.50 % como referencia operativa para estimar la disponibilidad compuesta sin redundancia.*

---

## 3. SLOs y presupuesto de error del proyecto (Tabla 3)

Especificación completa y políticas de presupuesto de error en: [docs/slo.md](../../docs/slo.md) (enlazado desde [docs/fase2.md](../../docs/fase2.md)).

| SLO | SLI (buenos ÷ válidos) | Punto de medición | Ventana | Objetivo | Presupuesto (min) | Alertas (50% / 100%) | Herramienta |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Disponibilidad** | Peticiones HTTP válidas sin error `5xx` ÷ peticiones válidas totales (excluye health checks y `4xx`) | Cloud Load Balancing | 30 d | ≥ 99.5% | 216 min | 108 min / 216 min | Cloud Monitoring + UptimeRobot |
| **Latencia p95** | Redirecciones válidas (`301`/`302`) respondidas en ≤ 150 ms ÷ redirecciones válidas totales | Cloud Load Balancing | 30 d | ≥ 95.0% | 2,160 min-eq | 1,080 min-eq / 2,160 min-eq | Cloud Monitoring + Managed Prometheus |
| **De dominio (Frescura)** | Minutos con antigüedad máxima sin confirmar (oldest_unacked_message_age) ≤ 2 s ÷ minutos válidos totales | Suscripción de Pub/Sub | 30 d | ≥ 99.0% | 432 min-eq | 216 min-eq / 432 min-eq | Cloud Monitoring (Pub/Sub metrics) |

---

## 4. Cláusula de SLA del equipo

**Acuerdo de Nivel de Servicio (SLA) — Servicio de Redirección de URLs:**
El equipo garantiza una disponibilidad mensual del endpoint público de redirección de al menos **99.0%** por mes calendario. Se considera **indisponibilidad** cualquier periodo de 1 minuto consecutivo o más en el que el balanceador de carga responda con errores de servidor (`5xx`) o ausencia total de respuesta ante peticiones válidas de redirección. **Exclusiones:** este acuerdo no aplica durante ventanas de mantenimiento programado notificadas con 48 horas de anticipación (máximo 2 horas semanales), fallas originadas por el cliente (errores `4xx` o enlaces malformados), eventos de fuerza mayor ni interrupciones atribuibles a la infraestructura base de Google Cloud fuera de nuestro control. **Créditos de servicio:** si la disponibilidad mensual es de 95.0% a menos de 99.0%, el cliente recibirá un crédito del **10%** sobre su cuota mensual; si es menor a 95.0%, recibirá un crédito del **25%**. **Reclamación:** el cliente deberá solicitar el crédito dentro de los 30 días naturales posteriores al cierre del mes adjuntando marcas de tiempo y registros de las peticiones fallidas.

Nuestro SLO interno (99.5%) es más estricto que este SLA contractual (99.0%) para contar con un margen de seguridad de 216 minutos mensuales que nos permita detectar degradaciones y congelar despliegues antes de incumplir la promesa económica con el cliente.

---

## 5. Preguntas de análisis

1. **Falla fuera del SLA del proveedor:** Un escenario realista ocurre al desplegar una nueva imagen de contenedor de `redireccion-service` con un error de configuración o una dependencia rota, lo que provoca que los Pods de **GKE Autopilot** entren en estado `CrashLoopBackOff` y el servicio deje de responder. Esta caída **no está cubierta por el SLA de Google Cloud**, ya que cae dentro de la **exclusión #3 del SLA de GKE** (fallas originadas en los Pods, contenedores o código del usuario): la infraestructura de Google funciona correctamente y el fallo es responsabilidad del equipo, por lo que no procede ningún crédito de servicio. Quien la detecta de inmediato es nuestro **SLI de disponibilidad** (errores `5xx` en Cloud Load Balancing), junto con el monitor sintético externo de **UptimeRobot**, lo que activa la alerta de consumo de presupuesto de error y, de ser necesario, el congelamiento de despliegues y un *rollback* a la versión estable anterior.
2. **Caída de 8 horas vs. factura mensual:** Una caída de **8 horas** equivale a 480 minutos de indisponibilidad en un mes estándar de 43,200 minutos (30 días), es decir, 480 ÷ 43,200 = **1.11 % de indisponibilidad** y una **disponibilidad mensual de 98.89 %**. Al quedar por debajo del umbral de 99.0 % (dentro del rango **95.0 %–<99.0 %** de los contratos de GKE, Cloud Load Balancing, Cloud SQL y Cloud Storage de nuestra Tabla 1), corresponde un **crédito de servicio del 25 %**, que es el remedio único y se aplica a facturas futuras. Sobre una factura mensual estimada de **$60 a $120 USD** del servicio específico afectado, el crédito ascendería a **$15 a $30 USD**. Cabe aclarar que Google Cloud aplica el porcentaje únicamente sobre el costo mensual del producto que incumplió su SLA y no sobre el total de la cuenta.
3. **99.99% y residencia de datos en México:** Aunque Google Cloud ya equiparó los compromisos de Querétaro (`northamerica-south1`) con el estándar global en Compute Engine (99.99% balanceo) y GKE (99.9% Autopilot Pods), solo existe **una región** de Google Cloud en México. Para alcanzar una disponibilidad compuesta de 99.99% eliminando el riesgo regional sin salir de territorio mexicano se requeriría una arquitectura híbrida o multi-nube activo-activo dentro del país (por ejemplo, combinando GCP Querétaro con AWS `mx-central-1` en Querétaro), lo que duplicaría el costo base de infraestructura (~$120–$240 USD/mes) más sincronización de datos entre nubes.
4. **Por qué el SLO no puede superar al compuesto:** Un sistema distribuido en serie no puede ser más confiable que la multiplicación de las disponibilidades de los servicios de los que depende. En nuestra Tabla 2, la disponibilidad compuesta con redundancia es de **99.8401%** (69.1 min/mes de caída permitida por el proveedor), lo que hace viable nuestro SLO interno de **99.5%** (216 min/mes) y deja un margen de **146.9 min/mes** para fallas propias de código o despliegues; en contraste, sin redundancia el techo cae a **98.9035%** (473.7 min/mes, usando 99.50% como referencia operativa porque Cloud SQL individual no tiene SLA contractual), haciendo imposible cumplir el 99.5%. Dos cambios concretos para elevar ese techo serían: (1) actualizar Cloud SQL de Enterprise HA (99.95%) a **Enterprise Plus HA (99.99%)**, subiendo el compuesto a **99.88%** (~51.8 min/mes) por ~$15–$35 USD/mes adicionales, y (2) implementar una arquitectura **activo-activo multi-región** en GKE Autopilot con réplicas de lectura, superando el eslabón débil de GKE (99.90%) para rebasar el 99.95% compuesto, con un costo extra aproximado de ~$40–$80 USD/mes al duplicar el cómputo base.
5. **Incidente público (Cloudflare, 18 de noviembre de 2025):** El 18 de noviembre de 2025 Cloudflare sufrió una caída global cuando un cambio de permisos en su base de datos duplicó el archivo de configuración de *Bot Management*, superando el límite de memoria del proxy y devolviendo errores HTTP `5xx` masivos. Según su informe oficial, el impacto principal duró **190 minutos** (de 11:20 a 14:30 UTC; 182 min desde los primeros errores en clientes a las 11:28) y la recuperación total de todos los servicios tardó **346 minutos** (5 h 46 min, hasta las 17:06 UTC). **¿El SLA cubrió la caída?** Solo para clientes en planes **Business** y **Enterprise** (que ofrecen SLA de 100 % con créditos proporcionales a facturas futuras como remedio único); los planes **Free** y **Pro** no tienen SLA financiero. **¿Qué SLI la habría detectado primero?** Nuestro **SLI de disponibilidad** (`5xx` en el balanceador / monitor sintético externo de **UptimeRobot**), que registraría de inmediato la caída en las redirecciones. **Comparación en minutos contra nuestro presupuesto de error (216 min/mes):** solo los **190 minutos** del impacto principal de Cloudflare habrían consumido el **88.0 %** de nuestros **216 minutos** mensuales (rebasando el umbral de alerta del 50 % a los 108 min y dejándonos apenas **26 minutos** de margen para todo el mes); y si se considera la duración total del incidente (**346 minutos**), habría consumido el **160.2 %** de nuestro presupuesto —superando los 216 min por **130 minutos extra**—, lo que violaría nuestro SLO de 99.5 %, activaría el congelamiento inmediato de despliegues según nuestra política y consumiría el **80.1 %** del límite de nuestro SLA externo con clientes (432 min para 99.0 %).
6. **Consumo del 80% del presupuesto en la primera semana:** Si en la primera semana se consume el 80% del presupuesto (172.8 minutos de los 216 disponibles), el viernes **se cancela/congela el despliegue de la función nueva** aunque aún quede un 20% restante. De acuerdo con nuestra política de presupuesto de error, consumir más del 50% activa alerta preventiva y desplegar código nuevo con solo 43.2 minutos de margen para los 23 días restantes del mes pondría en riesgo crítico el SLO de 99.5% y el SLA externo de 99.0%; el equipo debe enfocarse en estabilizar el servicio antes de liberar cambios.

---

## 6. Lista de verificación, conclusiones y referencias

### Lista de verificación
* [x] Capturas oficiales de SLA de GKE y Cloud Load Balancing guardadas en `evidencias/P02/` (`DiegxMG`).
* [x] Capturas oficiales de SLA de Cloud SQL y Cloud Storage guardadas en `evidencias/P02/` (`Johnny06spider`).
* [x] Especificación de SLOs completa en `docs/slo.md` y enlazada en `docs/fase2.md`.
* [x] Bitácora registrada en `bitacora/2026-09-15.md`.
* [x] Diagrama de cadena de dependencias guardado en `docs/arquitectura/`.
* [x] Commits individuales de todos los integrantes en el historial de Git.

### Conclusiones

El análisis directo de los contratos oficiales de Google Cloud (GKE, Cloud Load Balancing, Cloud SQL y Cloud Storage) demostró que un SLA de proveedor no garantiza continuidad operativa por sí solo: excluye fallas de aplicación o configuración del cliente, limita la compensación a créditos en facturas futuras (10 %–50 % como remedio único) y exige reclamación con registros en un plazo de 30 a 60 días. Además, comprobamos que la región de Querétaro (`northamerica-south1`) cuenta con los mismos compromisos que el estándar global en los cuatro servicios evaluados, aunque operar en una sola región mexicana mantiene un riesgo de falla regional.

Al calcular la disponibilidad compuesta de la ruta crítica del acortador de URLs (`Cloud DNS → Cloud Load Balancing → GKE Autopilot → Cloud SQL`), verificamos cuantitativamente por qué la redundancia es indispensable: sin alta disponibilidad, Cloud SQL carece de SLA contractual y el compuesto cae a **98.9035 %** (473.7 min/mes con referencia operativa), haciendo inviable nuestro objetivo; en cambio, al activar HA multizona y nivel Premium el techo sube a **99.8401 %** (69.1 min/mes), desplazando el eslabón débil hacia GKE Autopilot Pods (99.90 %). Con esa base técnica definimos en `docs/slo.md` tres SLIs medibles (disponibilidad ≥ 99.5 %, latencia p95 ≤ 150 ms y frescura ≤ 2 s) con un presupuesto de error de **216 min/mes** y una política de congelamiento de despliegues, estableciendo un margen de seguridad de 216 minutos frente a nuestro SLA externo de **99.0 %** que validaremos con métricas reales en las Prácticas 7 y 11.

### Referencias
* Google Cloud. (2026). *Google Kubernetes Engine Service Level Agreement (SLA)*. https://cloud.google.com/kubernetes-engine/sla (Consultado el 26/11/2026).
* Google Cloud. (2026). *Compute Engine Service Level Agreement (SLA)*. https://cloud.google.com/compute/sla (Consultado el 26/11/2026).
* Beyer, B., Jones, C., Petoff, J., & Murphy, N. (2016). *Site Reliability Engineering*. O'Reilly Media.
* Google Cloud. (2026). *Cloud SQL Service Level Agreement (SLA)*. https://cloud.google.com/sql/sla (Consultado el 30/11/2026).
* Google Cloud. (2026). *Cloud Storage Service Level Agreement (SLA)*. https://cloud.google.com/storage/sla (Consultado el 30/11/2026).
* Cloudflare. (2025, 18 de noviembre). *Cloudflare outage on November 18, 2025*. The Cloudflare Blog. https://blog.cloudflare.com/18-november-2025-outage/

### Uso de IA
Se utilizó asistencia de IA generativa (Gemini) para estructurar las tablas en formato Markdown, verificar las fórmulas de disponibilidad compuesta y presupuesto de error, y redactar el borrador inicial de `docs/slo.md` y la cláusula de SLA. Todos los porcentajes, exclusiones y plazos contractuales fueron verificados directamente en las páginas oficiales de Google Cloud por los integrantes del equipo.

### Tabla de contribución
| Integrante | Contribución |
| :--- | :--- |
| Diego Mendieta (`DiegxMG`) | Análisis de SLA de GKE y Cloud Load Balancing, redacción de `docs/slo.md`, `docs/fase2.md`, bitácora y estructura del reporte. |
| Juan Antonio Mirón (`Johnny06spider`) | Análisis de SLA de Cloud SQL y Cloud Storage, cálculo de disponibilidad compuesta y diagrama de arquitectura. |