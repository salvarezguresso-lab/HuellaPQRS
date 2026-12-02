from datetime import datetime

FORMATO_FECHA = "%Y-%m-%d %H:%M"
NUMEROS = "0123456789"


def solo_permitidos(texto, extras):
    # True si cada caracter es una letra o está en extras
    for caracter in texto:
        if not caracter.isalpha() and caracter not in extras:
            return False
    return True


def solo_numeros(texto):
    for caracter in texto:
        if caracter not in NUMEROS:
            return False
    return True


def nombre_valido(texto):
    return len(texto) >= 3 and len(texto) <= 100 and solo_permitidos(texto, " '-")


def documento_valido(texto):
    return len(texto) >= 3 and len(texto) <= 15 and solo_numeros(texto)


def telefono_valido(texto):
    return len(texto) == 10 and solo_numeros(texto)


def correo_valido(texto):
    if len(texto) > 254 or " " in texto or texto.count("@") != 1:
        return False
    usuario, dominio = texto.split("@")
    partes = dominio.split(".")
    if usuario == "" or len(partes) < 2:
        return False
    for parte in partes:
        if parte == "" or not solo_permitidos(parte, NUMEROS + "-"):
            return False
    return True


def direccion_valida(texto):
    if texto == "":
        return True
    return len(texto) >= 5 and len(texto) <= 200 and solo_permitidos(texto, NUMEROS + " #-./")


def asunto_valido(texto):
    signos = NUMEROS + " .,;:¿?¡!()-\"'"
    return len(texto) >= 5 and len(texto) <= 150 and solo_permitidos(texto, signos)


def descripcion_valida(texto):
    cantidad = len(texto.strip())
    return cantidad >= 20 and cantidad <= 2000


def fecha_valida(texto):
    try:
        fecha = datetime.strptime(texto, FORMATO_FECHA)
    except ValueError:
        return False
    return fecha <= datetime.now()


def fecha_radicacion_valida(texto):
    # Enter vacío significa "usar la fecha y hora actuales"
    return texto == "" or fecha_valida(texto)
