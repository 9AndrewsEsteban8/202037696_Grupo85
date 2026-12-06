"""Fase 3 - Escenario 5: Registros del controlador Phocos MPPT.

Autor: Andrés Esteban Andrews Castillo
Dispositivo: Controlador de carga solar fotovoltaica Phocos MPPT
"""

MAX_INTENTOS = 5

MPPT_PHOCOS = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def consultar_mppt():
    """Consulta registros del controlador solar Phocos MPPT."""
    intento = 0

    while intento < MAX_INTENTOS:
        consulta = input(
            "\nEscribe la dirección (0x10) o el nombre del registro "
            "(PV_ARRAY). Escribe 'salir' para terminar: "
        ).strip()

        if consulta.casefold() == "salir":
            print("Consulta finalizada.")
            break

        intento += 1
        direccion = consulta.lower()
        parametros = MPPT_PHOCOS.get(direccion)

        if parametros is None:
            for direccion_actual, datos in MPPT_PHOCOS.items():
                nombre = datos.get("hardware_source", "")
                if nombre.casefold() == consulta.casefold():
                    direccion = direccion_actual
                    parametros = datos
                    break

        if parametros is None:
            print(
                f"No se encontró el registro. "
                f"Intento {intento} de {MAX_INTENTOS}. "
                "Intenta nuevamente."
            )
            continue

        print(f"\n¡Registro encontrado: {direccion}!")
        print(f"  Origen: {parametros.get('hardware_source')}")
        print(f"  Límite seguro: {parametros.get('max_safe_value')}")
        print(f"  Bandera del sistema: {parametros.get('system_flag')}")
        break
    else:
        print(f"\nSe alcanzó el máximo de {MAX_INTENTOS} intentos.")


if __name__ == "__main__":
    consultar_mppt()
