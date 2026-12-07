"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Estudiante: Leandro de Jesus Pérez Palomino
Problema 1: Evaluación del nivel de compromiso de sesiones de clientes.
"""


def clasificar_compromiso(duracion_segundos: int, numero_clics: int) -> str:
    """Calcula la clasificación de compromiso de una sesión según duración y clics."""
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_sesiones(matriz_sesiones: list) -> None:
    """Recorre la matriz de sesiones y muestra el ID del cliente y su clasificación."""
    print("============================================================")
    print("      INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("============================================================")
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion_segundos = sesion[1]
        numero_clics = sesion[2]
        clasificacion = clasificar_compromiso(duracion_segundos, numero_clics)
        print(f"ID del Cliente: {id_cliente} | Clasificación de compromiso: {clasificacion}")
    print("============================================================")


def main() -> None:
    """Ejecuta el flujo principal con la matriz de sesiones de ejemplo."""
    # Formato por fila: [ID del Cliente, Duración en segundos, Número de clics]
    sesiones = [
        ["CLI-01", 240, 12],  # Alto (Duración > 180 y Clics > 8)
        ["CLI-02", 45, 6],    # Bajo (Duración < 60)
        ["CLI-03", 120, 2],   # Bajo (Clics < 3)
        ["CLI-04", 150, 5],   # Medio (Cumple duración >= 60 y clics >= 3, pero no ambos altos)
        ["CLI-05", 310, 9],   # Alto (Duración > 180 y Clics > 8)
        ["CLI-06", 190, 4],   # Medio (Duración > 180, pero clics no supera 8)
    ]
    generar_informe_sesiones(sesiones)


if __name__ == "__main__":
    main()