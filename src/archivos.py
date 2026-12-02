# Lectura y escritura de los cuatro archivos planos (uno por tipo de PQRS)
import os

TIPOS = ["Petición", "Queja", "Reclamo", "Sugerencia"]

NOMBRES_ARCHIVO = {
    "Petición": "Peticion.txt",
    "Queja": "Queja.txt",
    "Reclamo": "Reclamo.txt",
    "Sugerencia": "Sugerencia.txt"
}

CAMPOS = [
    "id", "nombre_completo", "tipo_documento", "numero_documento",
    "tipo_telefono", "telefono_contacto", "correo_electronico", "direccion",
    "tipo_solicitud", "fecha_radicacion", "canal_recepcion", "asunto_titulo",
    "descripcion_detallada", "tipo_mascota", "campus_relacionado",
    "fecha_registro", "fecha_maxima_respuesta", "estado_peticion", "fecha_solucion"
]

# Carpeta data, que está al lado de src
CARPETA_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


def ruta_archivo(nombre):
    return os.path.join(CARPETA_DATA, nombre)


def leer_registros(tipo):
    # Cada línea del archivo es un registro con los campos separados por |
    registros = []
    try:
        with open(ruta_archivo(NOMBRES_ARCHIVO[tipo]), "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.rstrip("\n")
                if linea != "":
                    valores = linea.split("|")
                    registro = {}
                    for i in range(len(CAMPOS)):
                        registro[CAMPOS[i]] = valores[i]
                    registros.append(registro)
    except FileNotFoundError:
        pass
    return registros


def guardar_registros(tipo, registros):
    with open(ruta_archivo(NOMBRES_ARCHIVO[tipo]), "w", encoding="utf-8") as archivo:
        for registro in registros:
            valores = []
            for campo in CAMPOS:
                # El | separa campos, así que no puede ir dentro de un dato
                valores.append(str(registro[campo]).replace("|", "/"))
            archivo.write("|".join(valores) + "\n")


def todos_los_registros():
    todos = []
    for tipo in TIPOS:
        for registro in leer_registros(tipo):
            todos.append(registro)
    return todos


def siguiente_id(registros):
    # Cada archivo lleva su propia cuenta: el mayor ID + 1
    mayor = 0
    for registro in registros:
        if int(registro["id"]) > mayor:
            mayor = int(registro["id"])
    return mayor + 1


def buscar_registro(registros, numero):
    for registro in registros:
        if int(registro["id"]) == numero:
            return registro
    return None
