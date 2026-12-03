# Informe de horas semanales (Problema 5)

Programa en Python que calcula el total de horas semanales de cada recurso de un equipo y clasifica su jornada laboral como **Sobretiempo** u **Horario estándar**.

> **Curso:** Fundamentos de Programación (213022) · **Fase 5:** Evaluación Final POA
> **Universidad Nacional Abierta y a Distancia (UNAD)** · Programa de Ingeniería de Sistemas
> **Autor:** Brayhan Mas y rubi

---

## Descripción del problema

Una matriz registra las horas trabajadas por un equipo durante la semana con el formato:

```
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
```

El programa debe calcular el total de horas semanales por persona y clasificar su jornada.

## Lógica de negocio

| Condición | Clasificación |
|---|---|
| Total de horas semanales **> 40** | Sobretiempo |
| Total de horas semanales **<= 40** | Horario estándar |

## Estructura del programa

| Elemento | Descripción |
|---|---|
| `UMBRAL_HORAS` | Constante con el límite de horas semanales (40). |
| `horas_equipo` | Matriz (lista de listas) con 4 recursos y sus horas de lunes a viernes. |
| `calcular_jornada(horas_diarias)` | Suma las horas con un ciclo `for` y devuelve el total y la clasificación. |
| `mostrar_informe(matriz)` | Recorre la matriz y muestra el nombre, el total y la clasificación de cada recurso. |

**Estructuras de programación utilizadas:** constantes, matriz, funciones, ciclo `for`, condicional `if/else`.

## Cómo ejecutarlo

Requisitos: tener [Python 3](https://www.python.org/downloads/) instalado. No se necesitan librerías externas.

```bash
python problema5_horas_trabajadas.py
```

## Ejemplo de salida

```
====================================================
INFORME DE HORAS SEMANALES
====================================================
Recurso     Total horas   Clasificación
----------------------------------------------------
Ana         42            Sobretiempo
Carlos      40            Horario estándar
Laura       36            Horario estándar
Mateo       45            Sobretiempo
====================================================
```

Nota: Carlos suma exactamente 40 horas. Como la regla exige un total **mayor** a 40, queda como "Horario estándar".

## Archivos del repositorio

```
programa-python/
├── problema5_horas_trabajadas.py   # Código fuente de la solución
└── README.md                       # Este archivo
```

## Autor

**[Nombre Apellido]**
Estudiante de Ingeniería de Sistemas, UNAD
Grupo [número de grupo] · Centro [nombre del centro]

---

*Proyecto académico desarrollado como evaluación final del curso Fundamentos de Programación.*
