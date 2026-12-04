"""
Paso 4 - Script de consulta segura al mapa de registros del SDM630.

Permite consultar por direccion hexadecimal (0x00, 0x0006, 46...) o por nombre
de registro (voltaje L1, corriente L1, frecuencia) y muestra sus
especificaciones ordenadas en la terminal.
"""

import unicodedata

# ---------------------------------------------------------------------------
# 1. Diccionario anidado corregido (Paso 3)
# ---------------------------------------------------------------------------
power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

# ---------------------------------------------------------------------------
# 2. Datos auxiliares (no modifican el diccionario original)
# ---------------------------------------------------------------------------
# Nombres de registro (en minusculas y sin tilde) -> direccion en power_sdm
NOMBRES_REGISTROS = {
    "voltaje l1": "0x00",
    "voltage l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia": "0x46",
    "frecuencia de red": "0x46",
}

# Unidad fisica de cada registro, segun el datasheet
UNIDADES = {"0x00": "V", "0x06": "A", "0x46": "Hz"}

# Orden fijo en el que se imprimen los parametros: (sub-clave, etiqueta)
CAMPOS = (
    ("phase", "Fase"),
    ("data_format", "Formato de datos"),
    ("alarm_threshold", "Umbral de alarma"),
)

# ---------------------------------------------------------------------------
# 3. Controles numericos
# ---------------------------------------------------------------------------
MAX_CONSULTAS = 10          # tope de iteraciones del ciclo de busqueda
MAX_LONGITUD_ENTRADA = 30   # tope de caracteres aceptados por consulta


def normalizar_texto(texto):
    """Pasa a minusculas, quita tildes y espacios repetidos."""
    texto = unicodedata.normalize("NFD", texto.strip().lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return " ".join(texto.split())


def resolver_clave(entrada):
    """
    Convierte lo que escribe el usuario en una clave de power_sdm.
    Acepta nombres ('frecuencia') o hexadecimal ('0x46', '0x0046', '46').
    Devuelve None si no se puede interpretar.
    """
    texto = normalizar_texto(entrada)

    clave = NOMBRES_REGISTROS.get(texto)
    if clave is not None:
        return clave

    try:
        valor = int(texto, 16)
    except ValueError:
        return None

    if valor < 0:
        return None
    return f"0x{valor:02X}"


def mostrar_registro(clave, especificaciones):
    """Imprime las especificaciones de un registro de forma ordenada."""
    unidad = UNIDADES.get(clave, "")
    print()
    print(f"  Registro {clave}")
    print("  " + "-" * 34)
    for subclave, etiqueta in CAMPOS:
        valor = especificaciones.get(subclave, "No definido")
        if subclave == "alarm_threshold" and unidad and valor != "No definido":
            valor = f"{valor} {unidad}"
        print(f"  {etiqueta:<18}: {valor}")
    print()


def mostrar_menu():
    print("=" * 50)
    print(" CONSULTA DE REGISTROS - ANALIZADOR SDM630")
    print("=" * 50)
    print(" Registros disponibles:")
    for direccion in power_sdm:
        nombres = [n for n, d in NOMBRES_REGISTROS.items() if d == direccion]
        print(f"   {direccion}  ->  {nombres[0]}")
    print(f" Escribe 'salir' para terminar (maximo {MAX_CONSULTAS} consultas).")
    print("=" * 50)


def main():
    mostrar_menu()

    # Ciclo acotado: nunca excede MAX_CONSULTAS iteraciones
    for numero in range(1, MAX_CONSULTAS + 1):
        try:
            entrada = input(f"\n[{numero}/{MAX_CONSULTAS}] Direccion o nombre: ")
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada interrumpida. Programa finalizado.")
            return

        if len(entrada) > MAX_LONGITUD_ENTRADA:
            print(f"  Entrada demasiado larga (maximo {MAX_LONGITUD_ENTRADA} caracteres).")
            continue

        if normalizar_texto(entrada) in ("salir", "exit", "q"):
            print("Programa finalizado.")
            return

        clave = resolver_clave(entrada)
        especificaciones = power_sdm.get(clave) if clave else None

        if especificaciones is None:
            print("  Registro no encontrado. Prueba con 0x00, 0x06, 0x46 o un nombre de la lista.")
        else:
            mostrar_registro(clave, especificaciones)

    print(f"\nSe alcanzo el limite de {MAX_CONSULTAS} consultas. Programa finalizado.")


if __name__ == "__main__":
    main()
