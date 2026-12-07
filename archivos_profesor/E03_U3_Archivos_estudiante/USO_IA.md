# Declaración de uso de IA

**Herramienta utilizada:** ChatGPT.

**Finalidad del uso:** Apoyo en la configuración del entorno de trabajo online, desarrollo del código de referencia analítica y elaboración de pruebas automatizadas. Ayudar a crear el código para realizar los gráficos

**Archivos involucrados:**

- `src/referencia.py`
- `tests/test_referencia.py`
- `BITACORA.md`

**Verificación realizada:** Se ejecutó el código en GitHub Codespaces y se compararon los resultados obtenidos con los valores teóricos del caso base. Además, se ejecutaron las pruebas automatizadas, obteniendo diez pruebas aprobadas.

**Limitaciones:** Los resultados obtenidos hasta esta etapa corresponden a cálculos analíticos y no sustituyen las simulaciones de elementos finitos en ANSYS. La comparación con el modelo numérico se encuentra pendiente.

### Desarrollo de verificaciones, postproceso e informe

**Herramienta:** ChatGPT.

**Propósito:** Apoyo en la implementación de las verificaciones numéricas, procesamiento de resultados, generación de gráficos.

**Contenido incorporado:** Propuestas de código Python, pruebas unitarias, explicaciones de los criterios de convergencia y equilibrio, y borrador de la redacción del informe.

**Comprobación:** Se ejecutaron las pruebas unitarias en GitHub Codespaces, obteniendo 27 pruebas aprobadas. Se verificó la resultante de las cargas nodales y se compiló el informe en Overleaf.

**Limitaciones:** La ejecución de los modelos APDL y PyMAPDL todavía está pendiente. No se consideran los datos de prueba como resultados reales del análisis estructural.


## Uso de IA durante la ejecución, verificación y finalización del proyecto

**Fecha:** 06/12/2026.

**Herramienta utilizada:** ChatGPT.

### Finalidad del uso

Se utilizó ChatGPT como herramienta de apoyo durante la configuración del entorno local, la ejecución y revisión de los modelos, la interpretación de resultados y la preparación de la documentación final.

Las principales actividades de apoyo fueron:

- Orientación para configurar Python 3.12, crear el entorno virtual e instalar las dependencias.
- Asistencia para revisar los mensajes de error producidos durante el inicio de ANSYS.
- Revisión de los archivos `src/sesion.py`, `src/ejecutar_apdl_base.py` y `apdl/modelo_base.mac`.
- Propuesta de una prueba de diagnóstico consistente en ejecutar ANSYS con un procesador en lugar de dos.
- Orientación para ejecutar el modelo base, el estudio de convergencia y los nueve casos paramétricos.
- Apoyo para interpretar el equilibrio de fuerzas, las diferencias entre mallas y la referencia analítica de Euler--Bernoulli.
- Revisión de los resultados del postprocesamiento y de los gráficos generados mediante Python.
- Apoyo para completar, revisar y sintetizar el informe LaTeX, respetando las restricciones de formato y extensión.
- Asistencia para actualizar la bitácora, la declaración de uso de IA y la documentación de entrega.

### Archivos involucrados

El apoyo de ChatGPT estuvo relacionado con la revisión, ejecución, interpretación o documentación de los siguientes archivos:

- `src/sesion.py`
- `src/ejecutar_apdl_base.py`
- `src/estudio.py`
- `src/postproceso.py`
- `src/graficos.py`
- `apdl/modelo_base.mac`
- `informe/main.tex`
- `informe/referencias.bib`
- `BITACORA.md`
- `USO_IA.md`

El código del proyecto fue desarrollado y preparado previamente. Durante esta etapa se modificó en `src/sesion.py` el parámetro de ejecución `nproc=2` a `nproc=1`, como prueba de diagnóstico ante un bloqueo del motor ANSYS.

### Verificación independiente y evidencia

Las respuestas y recomendaciones de ChatGPT no se consideraron suficientes por sí solas para acreditar resultados numéricos.

Se realizaron las siguientes comprobaciones mediante las herramientas del proyecto:

1. Ejecución local de 27 pruebas unitarias con `pytest`, todas aprobadas.
2. Verificación de conexión entre PyMAPDL y ANSYS Mechanical APDL Student 2026 R1.
3. Ejecución real del modelo base APDL y obtención de sus resultados numéricos.
4. Ejecución de las mallas M1, M2 y M3 y verificación de sus resultados de convergencia.
5. Ejecución de nueve casos paramétricos con la malla M2.
6. Postprocesamiento de los resultados, con 53 verificaciones aprobadas, ninguna reprobada y 60 registros informativos.
7. Generación automática y revisión visual de los gráficos de convergencia y sensibilidad.
8. Compilación del informe en Overleaf y comprobación de su extensión de tres páginas.

Los archivos de resultados, los registros de ejecución y las figuras se conservaron dentro de `salidas/` e `informe/`.

### Alcance y limitaciones

ChatGPT fue utilizado como herramienta de asistencia y no como sustituto de la ejecución de los modelos, la comprobación de los resultados o la toma de decisiones académicas.

Los valores numéricos incluidos en el informe provienen de los archivos generados por ANSYS y PyMAPDL, no de datos simulados por la herramienta de IA.

La selección de la malla M2 se sustentó en los resultados obtenidos y en los criterios de convergencia establecidos en la evaluación.

El cambio de `nproc=2` a `nproc=1` permitió ejecutar posteriormente el modelo de forma satisfactoria. Sin embargo, no se estableció de manera concluyente que el número de procesadores fuera la causa del bloqueo inicial.

Las verificaciones computacionales y la comparación con Euler--Bernoulli no constituyen una validación experimental del comportamiento de la viga.

La redacción final del informe y las conclusiones deben ser revisadas y comprendidas por ambas integrantes antes de la entrega.

### Responsabilidad académica

El uso de ChatGPT se declara de manera explícita para transparentar su participación en el desarrollo, la revisión técnica y la preparación de la documentación.

Las simulaciones, archivos de salida, pruebas y registros permiten comprobar los resultados reportados. La responsabilidad sobre el contenido presentado y las decisiones finales corresponde a las integrantes del equipo.

## 7 de diciembre de 2026 · Revisión del producto grupal

Se solicitó a ChatGPT corregir la trazabilidad del informe y automatizar sus cuadros desde los CSV. Se incorporaron cambios en el postproceso, el informe y la documentación. Violeta proporcionó la descripción de aportes y revisión cruzada. Se regeneraron las tablas con los CSV conservados y se cotejaron las verificaciones con el archivo original.
