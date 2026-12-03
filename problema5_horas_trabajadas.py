# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas por semana

# Constante: umbral de horas semanales
UMBRAL_HORAS = 40

# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_equipo = [
    ["Ana",    8, 9, 8, 8, 9],
    ["Carlos", 8, 8, 8, 8, 8],
    ["Laura",  7, 8, 6, 8, 7],
    ["Mateo",  9, 10, 9, 8, 9],
]


def calcular_jornada(horas_diarias):
    """Recibe la lista de horas de lunes a viernes y devuelve
    el total semanal y la clasificación de la jornada."""
    total = 0
    for horas in horas_diarias:
        total += horas

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print("=" * 52)
    print("INFORME DE HORAS SEMANALES")
    print("=" * 52)
    print(f"{'Recurso':<12}{'Total horas':<14}{'Clasificación'}")
    print("-" * 52)

    for fila in matriz:
        nombre = fila[0]
        horas_diarias = fila[1:]
        total, clasificacion = calcular_jornada(horas_diarias)
        print(f"{nombre:<12}{total:<14}{clasificacion}")

    print("=" * 52)


# Programa principal
mostrar_informe(horas_equipo)
