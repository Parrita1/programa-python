# Nombre del estudiante: Jonathan Alfredo Parra Ocampo
# Grupo: 213022_498
# Programa: Ingeniería de Sistemas
# Código fuente: autoría propia
#
# Fase 5 - Evaluación Final POA - Problema 5
# Calcula el total de horas semanales de cada recurso a partir de una matriz
# y clasifica su jornada laboral como «Sobretiempo» u «Horario estándar».

# ---------------------------------------------------------------------------
# Constantes y datos
# ---------------------------------------------------------------------------
UMBRAL = 40  # Horas semanales a partir de las cuales hay sobretiempo

# Cada fila: [nombre, lunes, martes, miércoles, jueves, viernes]
matriz = [["Ana", 8, 9, 8, 10, 8],
          ["Luis", 8, 8, 8, 8, 8],
          ["Marta", 10, 10, 9, 10, 9],
          ["Pedro", 6, 7, 8, 6, 7]]


# ---------------------------------------------------------------------------
# Funciones
# ---------------------------------------------------------------------------
def sumar_horas(horas):
    """Suma las horas de un recurso.

    Parámetros:
        horas (list): lista de horas trabajadas por un recurso
        en los días de la semana.

    Retorna:
        int: suma total de horas trabajadas por un recurso.
    """
    total_horas = 0
    i = len(horas)

    while i > 0:
        i -= 1
        total_horas += horas[i]
    return total_horas


def clasificar_jornada(total_horas):
    """Clasifica la jornada de un recurso según el total de horas trabajadas.

    Parámetros:
        total_horas (int): suma total de horas trabajadas por un recurso.

    Retorna:
        str: "Sobretiempo" si las horas son mayores a 40,
        o "Horario estándar" si son menores o iguales a 40.
    """
    if total_horas > UMBRAL:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def procesar_recurso(fila):
    """Procesa la información de un recurso y determina su clasificación.

    Parámetros:
        fila (list): lista con el nombre del recurso y sus horas trabajadas.

    Retorna:
        tuple: (nombre, total, clasificación), donde nombre es str,
        total es int (horas semanales) y clasificación es str.
    """
    nombre = fila[0]
    horas = fila[1:]

    total = sumar_horas(horas)
    clasificacion = clasificar_jornada(total)

    return nombre, total, clasificacion


def principal():
    """Recorre la matriz y muestra el informe de cada recurso."""
    for fila in matriz:
        nombre, total, clasificacion = procesar_recurso(fila)
        print(f"{nombre}: {total} horas - {clasificacion}")


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    principal()
