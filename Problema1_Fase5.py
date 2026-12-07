def clasificar_compromiso(duracion, clics):
    """
    Evalúa el nivel de compromiso de una sesión según su duración (segundos)
    y número de clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_sesiones(matriz_sesiones):
    """
    Recorre la matriz de sesiones y muestra el informe con el ID del cliente
    y su clasificación final de compromiso.
    """
    print("=" * 52)
    print("   INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 52)
    print(f"{'ID Cliente':<15} | {'Duración (s)':<13} | {'Clics':<7} | {'Compromiso'}")
    print("-" * 52)

    # Estructura repetitiva para recorrer cada fila de la matriz
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {duracion:<13} | {clics:<7} | {nivel}")

    print("=" * 52)


def main():
    # Matriz inicial: [ID del Cliente, Duración de la sesión (segundos), Número de clics]
    # Contiene 6 sesiones (supera el mínimo requerido de 5) y cubre todos los casos posibles.
    sesiones_clientes = [
        ["CLI-101", 240, 12],   # Alto: duración > 180 y clics > 8
        ["CLI-102", 45, 5],     # Bajo: duración < 60
        ["CLI-103", 150, 2],    # Bajo: clics < 3
        ["CLI-104", 120, 6],    # Medio: caso intermedio
        ["CLI-105", 180, 9],    # Medio: duración es exactamente 180 (no > 180)
        ["CLI-106", 310, 15]    # Alto: duración > 180 y clics > 8
    ]

    generar_informe_sesiones(sesiones_clientes)


if __name__ == "__main__":
    main()
