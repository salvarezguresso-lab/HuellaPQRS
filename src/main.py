# Menú principal de HuellaPQRS
from datetime import datetime, timedelta
import validaciones
import archivos
import radicado
import reportes

DOCUMENTOS = ["CC", "TI", "CE", "PP", "NIT"]
TELEFONOS = ["Celular", "Fijo", "Corporativo", "Otro"]
CANALES = ["Presencial", "Correo electrónico", "Página web", "Teléfono", "Redes sociales", "Otro"]
MASCOTAS = ["Perro", "Gato"]
CAMPUS = [
    "Campus Medellín - Ciudad Universitaria",
    "Campus Medellín - Ciudadela Robledo",
    "Campus en el Área de la salud",
    "Campus Medellín - Sede de Posgrado",
    "Campus Medellín - Edificio San Ignacio",
    "Campus Medellín - Antigua Escuela de Derecho",
    "Campus Medellín - Edificio Antioquia",
    "Campus Medellín - Casas Patrimoniales",
    "Campus Medellín - Edificio de Extensión"
]


def elegir(titulo, opciones):
    # Muestra una lista numerada y devuelve la posición elegida (empieza en 0)
    while True:
        print("\n" + titulo)
        for i in range(len(opciones)):
            print(str(i + 1) + ". " + opciones[i])
        respuesta = input("Opción: ").strip()
        if respuesta.isdigit() and 1 <= int(respuesta) <= len(opciones):
            return int(respuesta) - 1
        print("Opción no válida.")


def pedir(pregunta, validar, ayuda):
    # Repite la pregunta hasta que el dato pase la validación
    while True:
        dato = input(pregunta).strip()
        if validar(dato):
            return dato
        print("Dato no válido:", ayuda)


def registrar_pqrs():
    tipo = archivos.TIPOS[elegir("TIPO DE PQRS", archivos.TIPOS)]
    registros = archivos.leer_registros(tipo)
    ahora = datetime.now()
    formato = validaciones.FORMATO_FECHA

    r = {}
    r["id"] = str(archivos.siguiente_id(registros))
    r["nombre_completo"] = pedir("Nombre completo: ", validaciones.nombre_valido,
                                 "3 a 100 caracteres; solo letras, espacios, ' o -.")
    r["tipo_documento"] = DOCUMENTOS[elegir("TIPO DE DOCUMENTO", DOCUMENTOS)]
    r["numero_documento"] = pedir("Número de documento: ", validaciones.documento_valido,
                                  "3 a 15 dígitos.")
    r["tipo_telefono"] = TELEFONOS[elegir("TIPO DE TELÉFONO", TELEFONOS)]
    r["telefono_contacto"] = pedir("Teléfono (10 dígitos): ", validaciones.telefono_valido,
                                   "exactamente 10 dígitos.")
    r["correo_electronico"] = pedir("Correo electrónico: ", validaciones.correo_valido,
                                    "ejemplo usuario@correo.com")
    r["direccion"] = pedir("Dirección (Enter para omitir): ", validaciones.direccion_valida,
                           "5 a 200 caracteres.")
    r["tipo_solicitud"] = tipo
    fecha = pedir("Fecha de radicación AAAA-MM-DD HH:MM (Enter = ahora): ",
                  validaciones.fecha_radicacion_valida, "formato incorrecto o fecha futura.")
    if fecha == "":
        fecha = ahora.strftime(formato)
    r["fecha_radicacion"] = fecha
    r["canal_recepcion"] = CANALES[elegir("CANAL DE RECEPCIÓN", CANALES)]
    r["asunto_titulo"] = pedir("Asunto: ", validaciones.asunto_valido, "5 a 150 caracteres.")
    r["descripcion_detallada"] = pedir("Descripción: ", validaciones.descripcion_valida,
                                       "20 a 2000 caracteres.")
    r["tipo_mascota"] = MASCOTAS[elegir("TIPO DE MASCOTA", MASCOTAS)]
    r["campus_relacionado"] = CAMPUS[elegir("CAMPUS RELACIONADO", CAMPUS)]
    r["fecha_registro"] = ahora.strftime(formato)
    r["fecha_maxima_respuesta"] = (ahora + timedelta(days=30)).strftime(formato)
    r["estado_peticion"] = "Registrada"
    r["fecha_solucion"] = ""

    registros.append(r)
    archivos.guardar_registros(tipo, registros)
    nombre = radicado.guardar_radicado(r)
    print("\nPQRS registrada correctamente.")
    print(radicado.generar_radicado(r))
    print("Comprobante guardado en data/" + nombre)


def pedir_radicado():
    # Devuelve el tipo, la lista de registros y el registro buscado (o None)
    tipo = archivos.TIPOS[elegir("TIPO DE PQRS", archivos.TIPOS)]
    numero = pedir("Número de radicado: ", validaciones.solo_numeros, "escriba un número entero.")
    registros = archivos.leer_registros(tipo)
    return tipo, registros, archivos.buscar_registro(registros, int(numero))


def consultar_pqrs():
    opcion = elegir("CONSULTAR PQRS", ["Ver PQRS activas", "Ver un radicado", "Volver"])
    if opcion == 0:
        hay = False
        for r in archivos.todos_los_registros():
            if r["estado_peticion"] != "Solucionada":
                print(r["tipo_solicitud"], r["id"], "|", r["estado_peticion"], "|", r["asunto_titulo"])
                hay = True
        if not hay:
            print("No hay PQRS activas.")
    elif opcion == 1:
        tipo, registros, r = pedir_radicado()
        if r is None:
            print("No existe ese radicado.")
        else:
            print(radicado.generar_radicado(r))


def cambiar_estado():
    tipo, registros, r = pedir_radicado()
    if r is None:
        print("No existe ese radicado.")
        return
    if r["estado_peticion"] == "Registrada":
        nuevo = "En proceso"
    elif r["estado_peticion"] == "En proceso":
        nuevo = "Solucionada"
    else:
        print("Esta PQRS ya está solucionada.")
        return
    if elegir("¿Pasar de " + r["estado_peticion"] + " a " + nuevo + "?", ["Sí", "No"]) == 0:
        r["estado_peticion"] = nuevo
        if nuevo == "Solucionada":
            r["fecha_solucion"] = datetime.now().strftime(validaciones.FORMATO_FECHA)
        archivos.guardar_registros(tipo, registros)
        radicado.guardar_radicado(r)
        print("Estado actualizado a", nuevo)


def ver_estadisticas():
    lineas = reportes.generar_reporte()
    print()
    for linea in lineas:
        print(linea)
    reportes.exportar_reporte(lineas)
    print("\nReporte exportado a data/Reporte.txt")


def principal():
    while True:
        opcion = elegir("=^.^=  HUELLAPQRS - Gestor de PQRS  U・ᴥ・U",
                        ["Registrar PQRS", "Consultar PQRS", "Registrar cambio en PQRS",
                         "Estadísticas", "Salir"])
        if opcion == 0:
            registrar_pqrs()
        elif opcion == 1:
            consultar_pqrs()
        elif opcion == 2:
            cambiar_estado()
        elif opcion == 3:
            ver_estadisticas()
        else:
            print("Hasta pronto.")
            break


principal()
