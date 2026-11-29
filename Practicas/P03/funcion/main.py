import json
from datetime import datetime, timedelta, timezone

import functions_framework
TZ_MX = timezone(timedelta(hours=-6))
HEADERS = {"Content-Type": "application/json; charset=utf-8"}

@functions_framework.http
def bienvenida(request):
    cuerpo = request.get_json(silent=True) or {}
    nombre = request.args.get("nombre") or cuerpo.get("nombre")

    if not nombre:
        error = {"error": "Falta el parámetro 'nombre'. Ejemplo: ?nombre=Diego"}
        return (json.dumps(error, ensure_ascii=False), 400, HEADERS)

    nombre = str(nombre).strip()[:60]  
    respuesta = {
        "nombre": nombre,
        "fecha_hora": datetime.now(TZ_MX).isoformat(timespec="seconds"),
        "proveedor": "Google Cloud (Cloud Run functions)",
        "mensaje": f"Hola {nombre}, bienvenido al Acortador de URLs con "
                   "estadísticas de uso (Equipo 2, 7CV1).",
    }
    return (json.dumps(respuesta, ensure_ascii=False), 200, HEADERS)
