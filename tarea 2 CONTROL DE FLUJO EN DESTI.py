# ESCENARIO 4: CONTROL DE FLUJO EN DESTILADORA DE BIOETANOL 
# Flujómetro electromagnético 
# Daniel Castiblanco  
 


# 1. PARAMETROS DE CONTROL Y SEGURIDAD

CAUDAL_MINIMO = 12.0          # L/min
CAUDAL_OPTIMO = 18.0          # L/min
CAUDAL_CRITICO = 25.0         # L/min
MAX_ITERACIONES = 50          # Limite de mediciones
MEDICIONES_SOSTENIDAS = 3     # Mediciones criticas consecutivas


# 2. FUNCION PRINCIPAL DE CONTROL

def controlar_flujo(caudales):

    contador_alto = 0
    lote_descartado = False

    print("=" * 55)
    print(" SISTEMA DE CONTROL DE FLUJO - BIOETANOL")
    print("=" * 55)

    # Limitar el proceso a 50 iteraciones
    for ciclo, caudal in enumerate(caudales[:MAX_ITERACIONES], start=1):

        print(f"\nMedicion {ciclo}: {caudal:.2f} L/min")

        # 3. VALIDACION DEL LIMITE CRITICO

        if caudal > CAUDAL_CRITICO:

            contador_alto += 1

            print("ALERTA: Caudal superior al limite critico.")
            print(f"Mediciones criticas consecutivas: {contador_alto}")

            if contador_alto >= MEDICIONES_SOSTENIDAS:

                print("PELIGRO: Turbulencia destructiva sostenida.")
                print("ACCION: Lote descartado por seguridad.")

                lote_descartado = True
                break

            else:
                print("ADVERTENCIA: Supervisando caudal critico.")

        # 4. CONTROL DE CAUDAL BAJO

        elif caudal < CAUDAL_MINIMO:

            contador_alto = 0

            print("AJUSTE: Abriendo electroválvula de entrada.")
            print("ACCION: Incrementar el caudal.")

        # 5. CONTROL DE ZONA OPTIMA

        elif caudal <= CAUDAL_OPTIMO:

            contador_alto = 0

            print("ESTADO: Caudal dentro de la zona optima.")
            print("ACCION: Mantener condiciones de operacion.")

        # 6. CONTROL DE CAUDAL ELEVADO

        else:

            contador_alto = 0

            print("AJUSTE: Cerrando parcialmente la compuerta.")
            print("ACCION: Reducir el caudal de entrada.")

    # 7. RESULTADO FINAL DEL PROCESO

    print("\n" + "=" * 55)

    if lote_descartado:
        print("RESULTADO: LOTE DESCARTADO.")

    else:
        print("RESULTADO: Ciclo de control finalizado.")
        print("No se activo la condicion de descarte.")

    print("=" * 55)

    return lote_descartado


# 8. DATOS DE PRUEBA DEL SISTEMA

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
    15.0
]


# 9. EJECUCION DEL SISTEMA

if __name__ == "__main__":

    resultado = controlar_flujo(caudales)
