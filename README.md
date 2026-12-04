# programa-python
# Fase 5 – Evaluación Final POA: Horas semanales y jornada laboral

Solución en Python del **Problema 5** del Anexo 4 del curso **Fundamentos de Programación (213022)**, UNAD.

- **Estudiante:** Jonathan Alfredo Parra Ocampo
- **Grupo:** 213022_498
- **Programa:** Ingeniería de Sistemas
- **Tutor:** Julián Andrés Ruiz Ayala

## Descripción

El programa recorre una matriz con las horas trabajadas de lunes a viernes por 4 recursos, calcula el total semanal de cada uno y clasifica su jornada:

- **Sobretiempo**, si el total es mayor a 40 horas.
- **Horario estándar**, si el total es de 40 horas o menos.

## Estructura del código

| Elemento | Qué hace |
|---|---|
| `UMBRAL` | Constante con el límite de 40 horas semanales |
| `matriz` | Datos: nombre y horas de lunes a viernes de cada recurso |
| `sumar_horas(horas)` | Suma las horas de un recurso con un ciclo `while` |
| `clasificar_jornada(total_horas)` | Devuelve «Sobretiempo» u «Horario estándar» |
| `procesar_recurso(fila)` | Devuelve nombre, total y clasificación de un recurso |
| `principal()` | Recorre la matriz con un ciclo `for` y muestra el informe |

## Cómo ejecutarlo

Requiere Python 3. Desde la carpeta del archivo:

```
python problema5_horas_semanales.py
```

## Salida esperada

```
Ana: 43 horas - Sobretiempo
Luis: 40 horas - Horario estándar
Marta: 48 horas - Sobretiempo
Pedro: 34 horas - Horario estándar
```

## Sustentación

Video en YouTube: https://youtu.be/sEZlDfwtk8g
