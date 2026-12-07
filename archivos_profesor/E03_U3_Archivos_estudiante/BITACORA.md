# Bitácora

## Fecha

06/12/2026

## Predicción / decisión

Se decidió trabajar mediante GitHub Codespaces debido al espacio de almacenamiento disponible en el computador.

Antes de realizar las simulaciones en ANSYS, se decidió desarrollar una referencia analítica utilizando la teoría de Euler-Bernoulli, con el objetivo de contar con resultados teóricos para comparar posteriormente con el modelo numérico.

Se esperaba obtener reacciones iguales en ambos apoyos, tracción en el centroide de la madera y compresión en el centroide del hormigón.


## Cambio

Se configuró un entorno virtual de Python y se instalaron las bibliotecas requeridas.

Se desarrollaron las funciones del archivo `src/referencia.py` para calcular el eje neutro, la rigidez a flexión, las reacciones, la flecha central y las tensiones longitudinales.

Se creó el archivo `tests/test_referencia.py` con cinco pruebas adicionales para verificar los cálculos analíticos.

Se generó el archivo `requirements-lock.txt` para registrar las versiones de las bibliotecas utilizadas.

## Prueba y evidencia

Las cinco pruebas originales del profesor se ejecutaron correctamente. Después de incorporar las pruebas analíticas, se obtuvo el resultado `10 passed in 0.19s`.

Los resultados analíticos del caso base fueron:

- Eje neutro: 250 mm.
- Rigidez a flexión: 1,7 × 10¹³ N·mm².
- Reacción en cada apoyo: 20.000 N.
- Magnitud de la flecha central: 3,829657 mm.
- Tensión en la madera: +1,470588 MPa.
- Tensión en el hormigón: −4,411765 MPa.

Los resultados coinciden con los cálculos teóricos. Queda pendiente la comparación con las simulaciones de ANSYS.



## Desarrollo del modelo PyMAPDL y verificaciones numéricas

### Predicción / decisión

Se decidió mantener la geometría y la automatización entregadas por el profesor, completando las funciones pendientes del modelo estructural. Además, se separaron las verificaciones matemáticas en un archivo independiente para facilitar su comprobación.

### Cambio

- Se completó el archivo `src/modelo.py`.
- Se creó `src/verificaciones.py`.
- Se creó `tests/test_verificaciones.py`.
- Se incorporaron funciones para comprobar el equilibrio vertical y la convergencia de mallas.

### Prueba y evidencia

Se ejecutó el comando `python -m pytest -q`, obteniendo 16 pruebas aprobadas en 1,76 segundos.

Las pruebas permitieron comprobar las funciones matemáticas mediante valores conocidos. Queda pendiente validar el modelo con el solver de ANSYS y analizar los resultados numéricos reales.

## Postproceso y comprobación de carga nodal

### Predicción / decisión

Se esperaba que la resultante de las fuerzas nodales se mantuviera constante al aumentar la cantidad de elementos de la malla.

### Cambio

Se creó el archivo `src/postproceso.py` para organizar y verificar los resultados según el contrato de entrega.

### Prueba y evidencia

Se ejecutó el postproceso preliminar y se obtuvo una resultante de −40.000 N para las tres mallas, sin diferencias respecto al valor teórico esperado.

Las tres comprobaciones fueron satisfactorias y quedaron registradas en `salidas/verificacion_previa.csv`.

Esta comprobación corresponde a la distribución matemática de las cargas. Queda pendiente verificar su aplicación efectiva en ANSYS.

## Pruebas del postproceso

### Predicción / decisión

Se decidió comprobar las funciones de comparación analítica y escalamiento lineal mediante datos sintéticos antes de utilizar el motor de ANSYS.

### Cambio

Se creó el archivo `tests/test_postproceso.py`, incorporando pruebas con resultados correctos, diferencias conocidas y ausencia de casos de referencia.

### Prueba y evidencia

Se ejecutó el comando `python -m pytest -q`, obteniendo 22 pruebas aprobadas en 0,20 segundos.

Los resultados permiten comprobar el funcionamiento de las funciones de postproceso en los escenarios evaluados. Queda pendiente su aplicación a los resultados reales de las simulaciones.

## Comparación entre APDL y PyMAPDL

### Predicción / decisión

Se espera que ambos modelos entreguen resultados similares al utilizar las mismas propiedades, condiciones de borde, cargas y discretización. Se adoptó una tolerancia porcentual del 0,1 % como criterio propio para evaluar las diferencias numéricas.

### Cambio

Se incorporó una función de comparación entre APDL y PyMAPDL, junto con tres pruebas unitarias para comprobar su funcionamiento.

### Prueba y evidencia

Se ejecutó el comando `python -m pytest -q`, obteniendo 25 pruebas aprobadas en 0,31 segundos.

Las pruebas se realizaron mediante datos sintéticos. La comparación definitiva queda pendiente de la ejecución de los modelos en ANSYS.

## Automatización de gráficos

### Predicción / decisión

Se decidió utilizar Matplotlib para generar automáticamente los gráficos de convergencia y sensibilidad, evitando la transcripción manual de los resultados.

### Cambio

Se creó el archivo `src/graficos.py`, considerando los desplazamientos verticales y las tensiones longitudinales de ambos materiales.

Se seleccionaron los formatos PNG y PDF para facilitar la incorporación de las figuras al informe desarrollado en LaTeX.

### Prueba y evidencia

Queda pendiente comprobar la ejecución completa del programa y generar las figuras definitivas a partir de los resultados reales de ANSYS.

## Pruebas de generación de gráficos

### Predicción / decisión

Se decidió comprobar la generación automática de gráficos antes de disponer de los resultados de ANSYS.

### Cambio

Se creó el archivo `tests/test_graficos.py`, incorporando dos pruebas unitarias con datos sintéticos y utilizando carpetas temporales para no alterar los resultados definitivos.

### Prueba y evidencia

Se comprobó la creación de archivos PNG y PDF para los gráficos de convergencia y sensibilidad. Los datos utilizados fueron exclusivamente de prueba y no representan resultados de la simulación estructural.




## Ejecución real de ANSYS, validación y cierre del estudio

### Fecha

06/12/2026.

### Predicción / decisión

Se decidió ejecutar el proyecto en un entorno local de Windows con Python 3.12 y ANSYS Mechanical APDL Student 2026 R1, con el objetivo de obtener resultados numéricos reales, completar las verificaciones pendientes y comprobar la reproducibilidad del flujo APDL--PyMAPDL.

Se esperaba que las reacciones equilibraran la carga aplicada, que los resultados se estabilizaran al refinar la malla y que el aumento de rigidez del hormigón redujera la magnitud del desplazamiento vertical.

### Cambio: instalación y configuración

Se creó y activó un entorno virtual local con Python 3.12.10. Se instalaron las dependencias desde `requirements-lock.txt` y se verificó la conexión entre PyMAPDL y el motor de ANSYS Student.

Se ejecutó `python -m pytest -v`, obteniendo **27 pruebas unitarias aprobadas**.

El script `src/verificar_instalacion.py` permitió iniciar y cerrar una sesión de ANSYS. Los registros se conservaron dentro de `salidas/instalacion_*`.

### Incidencia durante la primera ejecución

Al ejecutar inicialmente `python src/ejecutar_apdl_base.py`, ANSYS dejó de responder. El archivo `file0.err` registró un mensaje relacionado con la capacidad `SOLUTION` y la selección del producto de ANSYS.

Se revisaron los archivos `src/ejecutar_apdl_base.py`, `src/sesion.py` y `apdl/modelo_base.mac`. La primera ejecución fue interrumpida y sus registros se conservaron en:

`salidas/apdl_20261206_214341_121444/`

Como prueba de diagnóstico, se modificó el argumento de inicio de ANSYS en `src/sesion.py`, cambiando `nproc=2` por `nproc=1`.

Con esta configuración, la ejecución posterior terminó correctamente. **No se determinó de manera concluyente la causa del bloqueo inicial**, por lo que el cambio se registra como una solución práctica observada y no como demostración de su causa.

### Prueba y evidencia: modelo APDL base

Se ejecutó:

`python src/ejecutar_apdl_base.py`

Los resultados se conservaron en:

`salidas/apdl_20261206_221121_430485/`

El archivo `resultados_apdl.json` registró:

| Magnitud | Resultado |
|---|---:|
| Desplazamiento central UY | -3.930829 mm |
| Reacción vertical A | 19999.999999 N |
| Reacción vertical B | 19999.999999 N |
| Tensión SX en madera | +1.463936 MPa |
| Tensión SX en hormigón | -4.401307 MPa |

La suma de las reacciones fue prácticamente igual a la carga total aplicada de 40000 N. Los signos de las tensiones fueron coherentes con la predicción analítica en los puntos evaluados.

### Prueba y evidencia: convergencia de malla

Se ejecutó:

`python src/estudio.py --fase convergencia`

Los resultados y registros quedaron en:

`salidas/convergencia_20261206_222047_840011/`

| Malla | Elementos | Nodos | UY [mm] | SX madera [MPa] | SX hormigón [MPa] |
|---|---:|---:|---:|---:|---:|
| M1 | 320 | 369 | -3.930829 | 1.463936 | -4.401307 |
| M2 | 1280 | 1377 | -3.948547 | 1.465507 | -4.405954 |
| M3 | 5120 | 5313 | -3.964161 | 1.465900 | -4.407117 |

Al comparar M2 con M3, utilizando M3 como referencia, se obtuvieron variaciones aproximadas de:

- UY central: 0.3939 %, inferior al límite de 2 %.
- SX madera: 0.0268 %, inferior al límite de 5 %.
- SX hormigón: 0.0264 %, inferior al límite de 5 %.

Las tres mallas cumplieron el criterio de equilibrio de fuerzas.

### Decisión: selección de la malla M2

Se seleccionó **M2**, con 1280 elementos y 1377 nodos, porque cumplió los criterios de convergencia establecidos y utiliza un 75 % menos de elementos que M3.

La comparación con Euler--Bernoulli se mantuvo como referencia analítica independiente, distinguiéndola de los criterios de convergencia entre mallas.

### Prueba y evidencia: estudio paramétrico

Se ejecutó:

`python src/estudio.py --fase parametrico --malla M2`

Los resultados se conservaron en:

`salidas/parametrico_20261206_222615_543898/`

Se resolvieron satisfactoriamente nueve combinaciones de carga distribuida (6.4, 8.0 y 9.6 N/mm) y módulo elástico del hormigón (24000, 30000 y 36000 MPa).

Los nueve casos registraron estado `ok`, utilizaron 1280 elementos y 1377 nodos y cumplieron el equilibrio de fuerzas.

Se comprobó que, manteniendo constante el módulo elástico, la magnitud del desplazamiento aumenta proporcionalmente con la carga. Para una carga fija, el aumento del módulo elástico del hormigón reduce la magnitud del desplazamiento.

El caso P22 coincidió con los resultados de M2 del estudio de convergencia, proporcionando una comprobación adicional de reproducibilidad.

### Prueba y evidencia: postprocesamiento

Se ejecutó `src/postproceso.py`, indicando las rutas de los archivos de resultados de APDL, convergencia y estudio paramétrico.

El programa generó `salidas/verificacion.csv` y comunicó:

- 113 verificaciones registradas.
- 53 aprobadas.
- 0 no aprobadas.
- 60 informativas.

Estos resultados corresponden a las comprobaciones implementadas en el proyecto y no constituyen, por sí solos, una validación experimental del modelo.

### Prueba y evidencia: generación de gráficos

Se ejecutó `src/graficos.py` con los resultados de convergencia y sensibilidad.

Se generaron los archivos:

- `informe/figures/convergencia.pdf`
- `informe/figures/convergencia.png`
- `informe/figures/sensibilidad.pdf`
- `informe/figures/sensibilidad.png`

Se revisaron visualmente los gráficos y se incorporaron las versiones PDF al informe LaTeX.

### Informe y comunicación de resultados

Se completó el borrador del informe preparado previamente, incorporando los resultados reales, las verificaciones, los gráficos, la selección de M2, la interpretación del estudio paramétrico y las limitaciones del modelo.

El informe se compiló mediante Overleaf, conservando formato A4, letra de 11 puntos y márgenes de 2.4 cm.

Se comprobó que el PDF final tiene **tres páginas**.

### Uso de inteligencia artificial

Durante esta etapa se utilizó ChatGPT como apoyo para revisar código, interpretar mensajes de error, proponer una prueba de diagnóstico, analizar resultados, comprobar criterios de convergencia y revisar el documento LaTeX.

Las simulaciones y verificaciones reportadas se ejecutaron mediante los programas del proyecto y el motor ANSYS disponible localmente. El uso de IA debe quedar documentado con mayor detalle en `USO_IA.md`.

### Limitaciones y tareas de entrega pendientes

La verificación de equilibrio, la convergencia entre mallas y la comparación con la referencia analítica no sustituyen una validación experimental.

Se debe completar la revisión de `USO_IA.md`, `README.md`, `entrega.json`, la versión del repositorio y el contenido final del ZIP.

El identificador del commit definitivo se incorporará únicamente después de obtenerlo desde Git. No se registra un identificador supuesto.

## Cierre y revisión cruzada · 7 de diciembre de 2026

El producto previo a esta revisión quedó registrado en el commit 8b57513a34d536c942f9d01faa600b425140460b.

| Integrante | Aporte | Revisión cruzada |
|---|---|---|
| Violeta Ormazábal Leiva | Trabajo en ANSYS y Python, ejecución de los modelos e incorporación de los resultados al informe. | Revisó los archivos enviados por Florencia, principalmente el informe. |
| Florencia Vargas Garrido | Redacción de la mayor parte del informe entregable. | Revisó los resultados obtenidos por Violeta con ANSYS y Python. |
