# Estadísticas: el promedio obligatorio y cinco adicionales
from datetime import datetime
import archivos
import validaciones

DIAS_ALERTA = 5


def a_fecha(texto):
    return datetime.strptime(texto, validaciones.FORMATO_FECHA)


def contar(registros, campo, valor):
    cantidad = 0
    for registro in registros:
        if registro[campo] == valor:
            cantidad += 1
    return cantidad


def generar_reporte():
    registros = archivos.todos_los_registros()
    if len(registros) == 0:
        return ["No hay PQRS registradas."]

    activos = []
    solucionados = []
    for registro in registros:
        if registro["estado_peticion"] == "Solucionada":
            solucionados.append(registro)
        else:
            activos.append(registro)

    lineas = ["ESTADÍSTICAS DE HUELLAPQRS", "Total de registros: " + str(len(registros))]

    # Obligatoria: promedio de días que tarda la respuesta (número entero)
    lineas.append("")
    lineas.append("PROMEDIO DE DÍAS DE RESPUESTA")
    if len(solucionados) == 0:
        lineas.append("   Aún no hay PQRS solucionadas.")
    else:
        total_dias = 0
        for r in solucionados:
            total_dias += (a_fecha(r["fecha_solucion"]) - a_fecha(r["fecha_registro"])).days
        lineas.append("   " + str(round(total_dias / len(solucionados))) + " días")

    # 1. Cantidad por tipo
    lineas.append("")
    lineas.append("1. CANTIDAD POR TIPO DE PQRS")
    for tipo in archivos.TIPOS:
        lineas.append("   " + tipo + ": " + str(contar(registros, "tipo_solicitud", tipo)))

    # 2. Cantidad por mascota
    lineas.append("")
    lineas.append("2. CANTIDAD POR MASCOTA")
    for mascota in ["Perro", "Gato"]:
        lineas.append("   " + mascota + ": " + str(contar(registros, "tipo_mascota", mascota)))

    # 3. PQRS activas más antiguas
    lineas.append("")
    lineas.append("3. PQRS ACTIVAS MÁS ANTIGUAS")
    if len(activos) == 0:
        lineas.append("   No hay PQRS activas.")
    else:
        menor = activos[0]["fecha_radicacion"]
        for r in activos:
            if a_fecha(r["fecha_radicacion"]) < a_fecha(menor):
                menor = r["fecha_radicacion"]
        for r in activos:
            if r["fecha_radicacion"] == menor:
                lineas.append("   " + r["tipo_solicitud"] + " " + r["id"] + " - radicada el " + menor)

    # 4. Vencidas y por vencer
    lineas.append("")
    lineas.append("4. VENCIDAS O POR VENCER (" + str(DIAS_ALERTA) + " DÍAS O MENOS)")
    hay_alertas = False
    for r in activos:
        restan = (a_fecha(r["fecha_maxima_respuesta"]).date() - datetime.now().date()).days
        if restan < 0:
            lineas.append("   " + r["tipo_solicitud"] + " " + r["id"] + ": VENCIDA hace " + str(-restan) + " días")
            hay_alertas = True
        elif restan <= DIAS_ALERTA:
            lineas.append("   " + r["tipo_solicitud"] + " " + r["id"] + ": vence en " + str(restan) + " días")
            hay_alertas = True
    if not hay_alertas:
        lineas.append("   Ninguna.")

    # 5. Porcentaje de PQRS solucionadas dentro del plazo
    lineas.append("")
    lineas.append("5. SOLUCIONADAS A TIEMPO")
    if len(solucionados) == 0:
        lineas.append("   Aún no hay PQRS solucionadas.")
    else:
        a_tiempo = 0
        for r in solucionados:
            if a_fecha(r["fecha_solucion"]).date() <= a_fecha(r["fecha_maxima_respuesta"]).date():
                a_tiempo += 1
        lineas.append("   " + str(round(100 * a_tiempo / len(solucionados))) + "% (" + str(a_tiempo) + " de " + str(len(solucionados)) + ")")

    return lineas


def exportar_reporte(lineas):
    with open(archivos.ruta_archivo("Reporte.txt"), "w", encoding="utf-8") as archivo:
        for linea in lineas:
            archivo.write(linea + "\n")
