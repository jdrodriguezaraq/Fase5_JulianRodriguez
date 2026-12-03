"""Fase 5 - Evaluación Final POA (UNAD - Fundamentos de Programación 213022).

Problema 1: Evaluación del nivel de compromiso de sesiones de clientes.
Estudiante: Julian David Rodriguez Araque
Grupo: 445
"""
# ============================================================================
# 1. CONSTANTES (Reglas de negocio del Problema 1)
# ============================================================================
# Alto: duración > 180 segundos Y clics > 8
# Bajo: duración < 60 segundos O clics < 3
# Medio: cualquier otro caso
UMBRAL_DURACION_ALTO = 180
UMBRAL_CLICS_ALTO = 8
UMBRAL_DURACION_BAJO = 60
UMBRAL_CLICS_BAJO = 3

# ============================================================================
# 2. FUNCIÓN DE CLASIFICACIÓN (Estructura de control if / elif / else)
# ============================================================================
def clasificar_compromiso(duracion, clics):
    """Calcula el nivel de compromiso de una sesión a partir de duración y clics."""
    # Se usa 'and' porque para ser Alto debe superar ambos umbrales
    if duracion > UMBRAL_DURACION_ALTO and clics > UMBRAL_CLICS_ALTO:
        return "Alto"
    # Se usa 'or' porque basta con incumplir cualquiera de los dos mínimos
    elif duracion < UMBRAL_DURACION_BAJO or clics < UMBRAL_CLICS_BAJO:
        return "Bajo"
    # Cualquier caso intermedio (incluyendo límites exactos como 60, 3, 180, 8)
    else:
        return "Medio"

# ============================================================================
# 3. FUNCIÓN PARA MOSTRAR EL INFORME (Estructura de repetición for)
# ============================================================================
def mostrar_informe(sesiones):
    """Recorre la matriz de sesiones e imprime el ID y clasificación de cada cliente."""
    # Contadores para mostrar el resumen final por cada nivel
    total_alto = 0
    total_medio = 0
    total_bajo = 0

    print("\n=============================================")
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=============================================")
    print(f"{'ID del Cliente':<20} | {'Compromiso':<15}")
    print("---------------------------------------------")

    # Ciclo for: recorre cada fila [ID, duración, clics] de la matriz
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        # Se invoca la función que clasifica la sesión actual
        nivel = clasificar_compromiso(duracion, clics)

        # Se actualiza el contador correspondiente
        if nivel == "Alto":
            total_alto += 1
        elif nivel == "Medio":
            total_medio += 1
        else:
            total_bajo += 1

        # Se imprime la fila del informe con el ID y la clasificación final
        print(f"{id_cliente:<20} | {nivel:<15}")

    print("---------------------------------------------")
    print(f"Total de sesiones: {len(sesiones)}")
    print(f"Alto: {total_alto} | Medio: {total_medio} | Bajo: {total_bajo}")
    print("=============================================\n")

# ============================================================================
# 4. ENTRADA OPCIONAL POR TECLADO (Estructura de repetición while)
# ============================================================================
def pedir_entero_no_negativo(mensaje):
    """Solicita un número entero >= 0 por teclado hasta que la entrada sea válida."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            print("Error: el valor no puede ser negativo.")
        except ValueError:
            print("Error: debe ingresar un número entero válido.")


def agregar_sesiones(sesiones):
    """Permite agregar sesiones adicionales sin modificar la matriz original."""
    # Se crea una copia de la matriz para conservar los datos iniciales intactos
    sesiones_actualizadas = [list(fila) for fila in sesiones]

    try:
        # Ciclo while: se repite mientras el usuario desee ingresar más sesiones
        while True:
            opcion = input("¿Desea agregar otra sesión? (s/n): ").strip().lower()
            if opcion == "n":
                break
            if opcion != "s":
                print("Opción inválida. Escriba 's' para sí o 'n' para no.")
                continue

            # Validar que el ID del cliente no quede vacío
            id_cliente = ""
            while not id_cliente:
                id_cliente = input("ID del cliente (ej. CLI-007): ").strip()
                if not id_cliente:
                    print("Error: el ID del cliente no puede estar vacío.")

            duracion = pedir_entero_no_negativo("Duración de la sesión (segundos): ")
            clics = pedir_entero_no_negativo("Número de clics: ")

            sesiones_actualizadas.append([id_cliente, duracion, clics])
            print(f"Sesión de {id_cliente} agregada correctamente.\n")
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada finalizada.")

    return sesiones_actualizadas

# ============================================================================
# 5. FUNCIÓN PRINCIPAL (Flujo secuencial del programa)
# ============================================================================
def main():
    """Define la matriz inicial, muestra el informe y permite agregar sesiones."""
    # Matriz inicial con 6 sesiones: [ID del Cliente, Duración (s), Clics]
    sesiones_iniciales = [
        ["CLI-001", 240, 12],  # Alto (240 > 180 y 12 > 8)
        ["CLI-002", 180, 10],  # Medio (180 no es mayor que 180)
        ["CLI-003", 120, 5],   # Medio (caso intermedio)
        ["CLI-004", 60, 3],    # Medio (límites exactos de Medio)
        ["CLI-005", 55, 10],   # Bajo (duración < 60)
        ["CLI-006", 200, 2],   # Bajo (clics < 3)
    ]

    # Paso 1: mostrar el informe de las sesiones iniciales
    mostrar_informe(sesiones_iniciales)

    # Paso 2: dar la opción de registrar nuevas sesiones por teclado
    sesiones_finales = agregar_sesiones(sesiones_iniciales)

    # Paso 3: si se agregaron sesiones, mostrar el informe actualizado
    if len(sesiones_finales) > len(sesiones_iniciales):
        mostrar_informe(sesiones_finales)

# Punto de entrada al ejecutar el archivo directamente
if __name__ == "__main__":
    main()
