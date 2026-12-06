"""Escenario 4: Control de Flujo en Destiladora de Bioetanol.

Dispositivo: Flujómetro electromagnético
Autor: Daniel Castiblanco
"""

CAUDAL_MINIMO = 12.0
CAUDAL_OPTIMO = 18.0
CAUDAL_CRITICO = 25.0
MAX_ITERACIONES = 50
MEDICIONES_SOSTENIDAS = 3


def controlar_flujo(caudales):
    """Evalúa las mediciones de caudal y ejecuta acciones de control."""
    contador_alto = 0
    lote_descartado = False

    print("=" * 55)
    print(" SISTEMA DE CONTROL DE FLUJO - BIOETANOL")
    print("=" * 55)

    for ciclo, caudal in enumerate(caudales[:MAX_ITERACIONES], start=1):
        print(f"\nMedición {ciclo}: {caudal:.2f} L/min")

        if caudal > CAUDAL_CRITICO:
            contador_alto += 1
            print("ALERTA: Caudal superior al límite crítico.")
            print(f"Mediciones críticas consecutivas: {contador_alto}")

            if contador_alto >= MEDICIONES_SOSTENIDAS:
                print("PELIGRO: Turbulencia destructiva sostenida.")
                print("ACCION: Lote descartado por seguridad.")
                lote_descartado = True
                break

            print("ADVERTENCIA: Supervisando caudal crítico.")
        elif caudal < CAUDAL_MINIMO:
            contador_alto = 0
            print("AJUSTE: Abriendo electroválvula de entrada.")
            print("ACCION: Incrementar el caudal.")
        elif caudal <= CAUDAL_OPTIMO:
            contador_alto = 0
            print("ESTADO: Caudal dentro de la zona óptima.")
            print("ACCION: Mantener condiciones de operación.")
        else:
            contador_alto = 0
            print("AJUSTE: Cerrando parcialmente la compuerta.")
            print("ACCION: Reducir el caudal de entrada.")

    print("\n" + "=" * 55)
    if lote_descartado:
        print("RESULTADO: LOTE DESCARTADO.")
    else:
        print("RESULTADO: Ciclo de control finalizado.")
        print("No se activó la condición de descarte.")
    print("=" * 55)

    return lote_descartado


def main():
    """Ejecuta la simulación con el conjunto de mediciones de prueba."""
    caudales = [
        10.5,
        14.0,
        17.5,
        20.0,
        26.0,
        24.0,
        27.0,
        28.0,
        29.0,
        15.0,
    ]
    controlar_flujo(caudales)


if __name__ == "__main__":
    main()
