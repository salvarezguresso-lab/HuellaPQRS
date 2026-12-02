# Comprobante de radicación: texto con marco y 120 caracteres de ancho
import archivos

ANCHO = 120
INTERIOR = ANCHO - 4  # espacio útil entre "| " y " |"
BORDE = "+" + "-" * (ANCHO - 2) + "+"


def linea(texto):
    return "| " + texto.ljust(INTERIOR) + " |"


def titulo(texto):
    return linea(texto.center(INTERIOR))


def campo(nombre, valor):
    # Si el texto es más largo que el espacio, se parte en varias líneas
    texto = nombre + ": " + str(valor)
    lineas = []
    while len(texto) > INTERIOR:
        lineas.append(linea(texto[:INTERIOR]))
        texto = texto[INTERIOR:]
    lineas.append(linea(texto))
    return lineas


def generar_radicado(r):
    if r["direccion"] == "":
        direccion = "N/A"
    else:
        direccion = r["direccion"]

    lineas = [BORDE, titulo("HUELLAPQRS - MEPEGA - UNIVERSIDAD DE ANTIOQUIA"),
              titulo("COMPROBANTE DE RADICACIÓN"), BORDE]
    lineas += [titulo("DATOS DEL RADICADO"), BORDE]
    lineas += campo("Radicado No.", r["id"].zfill(6))
    lineas += campo("Fecha y hora de radicación", r["fecha_radicacion"])
    lineas += campo("Estado", r["estado_peticion"])
    lineas += campo("Fecha máxima de respuesta", r["fecha_maxima_respuesta"])
    lineas += [BORDE, titulo("DATOS DEL SOLICITANTE"), BORDE]
    lineas += campo("Nombre completo", r["nombre_completo"])
    lineas += campo("Documento", r["tipo_documento"] + " " + r["numero_documento"])
    lineas += campo("Teléfono", r["telefono_contacto"] + " (" + r["tipo_telefono"] + ")")
    lineas += campo("Correo electrónico", r["correo_electronico"])
    lineas += campo("Dirección", direccion)
    lineas += [BORDE, titulo("CLASIFICACIÓN"), BORDE]
    lineas += campo("Tipo de solicitud", r["tipo_solicitud"])
    lineas += campo("Canal de recepción", r["canal_recepcion"])
    lineas += campo("Mascota", r["tipo_mascota"])
    lineas += campo("Campus", r["campus_relacionado"])
    lineas += [BORDE, titulo("RESUMEN"), BORDE]
    lineas += campo("Asunto", r["asunto_titulo"])
    lineas.append(BORDE)
    return "\n".join(lineas)


def guardar_radicado(r):
    nombre = "Radicado_" + archivos.NOMBRES_ARCHIVO[r["tipo_solicitud"]][:-4] + "_" + r["id"].zfill(6) + ".txt"
    with open(archivos.ruta_archivo(nombre), "w", encoding="utf-8") as archivo:
        archivo.write(generar_radicado(r) + "\n")
    return nombre
