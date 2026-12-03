# Fase 5 — Evaluación Final POA | Problema 1

Solución en Python al **Problema 1** del curso **Fundamentos de Programación (Código 213022)** — Ingeniería de Electronica y Telecomunicaciones, UNAD.

- **Estudiante:** Julian David Rodriguez Araque
- **Grupo:** 445

## Descripción

El programa almacena sesiones de clientes en una matriz con el formato `[ID del Cliente, Duración en segundos, Número de clics]` y clasifica el nivel de compromiso de cada sesión:

- **Alto:** `Duración > 180` segundos **y** `Clics > 8`
- **Bajo:** `Duración < 60` segundos **o** `Clics < 3`
- **Medio:** cualquier otro caso

## Ejecución

Requiere Python 3 instalado (no necesita librerías externas):

```bash
python Problema1.py
```

Al ejecutarlo:
1. Muestra el informe inicial con las 6 sesiones precargadas (ID del cliente, nivel de compromiso y resumen total).
2. Pregunta si deseas agregar sesiones adicionales por teclado (`s/n`) y, si agregas nuevas, muestra el informe actualizado.

