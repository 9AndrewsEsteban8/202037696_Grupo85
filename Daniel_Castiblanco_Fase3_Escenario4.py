"""Analizador de Redes Eléctricas Trifásicas SDM630.

Autor: Daniel Castiblanco
"""

import unicodedata

POWER_SDM = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}

NOMBRES_REGISTROS = {
    "voltaje l1": "0x00",
    "voltage l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia": "0x46",
    "frecuencia de red": "0x46",
}

UNIDADES = {
    "0x00": "V",
    "0x06": "A",
    "0x46": "Hz",
}

CAMPOS = (
    ("phase", "Fase"),
    ("data_format", "Formato de datos"),
    ("alarm_threshold", "Umbral de alarma"),
)

MAX_CONSULTAS = 5
MAX_LONGITUD_ENTRADA = 30


def normalizar_texto(texto):
    """Pasa a minúsculas, quita tildes y espacios repetidos."""
    texto = unicodedata.normalize("NFD", texto.strip().lower())
    texto = "".join(
        caracter for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )
    return " ".join(texto.split())


def resolver_clave(entrada):
    """Convierte la entrada del usuario en una clave válida de POWER_SDM."""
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

        if (
            subclave == "alarm_threshold"
            and unidad
            and valor != "No definido"
        ):
            valor = f"{valor} {unidad}"

        print(f"  {etiqueta:<18}: {valor}")

    print()


def mostrar_menu():
    """Muestra el encabezado y los registros disponibles en el menú."""
    print("=" * 50)
    print(" CONSULTA DE REGISTROS - ANALIZADOR SDM630")
    print("=" * 50)
    print(" Registros disponibles:")

    for direccion in POWER_SDM:
        nombres = [
            nombre
            for nombre, registro in NOMBRES_REGISTROS.items()
            if registro == direccion
        ]
        print(f"   {direccion}  ->  {nombres[0]}")

    print(
        f" Escribe 'salir' para terminar "
        f"(máximo {MAX_CONSULTAS} consultas)."
    )
    print("=" * 50)


def main():
    """Ejecuta el ciclo principal de consulta interactiva."""
    mostrar_menu()

    for numero in range(1, MAX_CONSULTAS + 1):
        try:
            entrada = input(
                f"\n[{numero}/{MAX_CONSULTAS}] Dirección o nombre: "
            )
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada interrumpida. Programa finalizado.")
            return

        if len(entrada) > MAX_LONGITUD_ENTRADA:
            print(
                f"  Entrada demasiado larga "
                f"(máximo {MAX_LONGITUD_ENTRADA} caracteres)."
            )
            continue

        if normalizar_texto(entrada) in ("salir", "exit", "q"):
            print("Programa finalizado.")
            return

        clave = resolver_clave(entrada)
        especificaciones = POWER_SDM.get(clave) if clave else None

        if especificaciones is None:
            print(
                "  Registro no encontrado. Prueba con "
                "0x00, 0x06, 0x46 o un nombre de la lista."
            )
        else:
            mostrar_registro(clave, especificaciones)

    print(
        f"\nSe alcanzó el límite de {MAX_CONSULTAS} consultas. "
        "Programa finalizado."
    )


if __name__ == "__main__":
    main()
