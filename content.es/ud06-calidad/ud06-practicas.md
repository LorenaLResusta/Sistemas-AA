---
title: "UD06 · Prácticas"
weight: 2
bookToc: true
---

# UD06 · Prácticas

{{< ra "RA6:a,b,c,d,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [6.1 Generalización y curvas de aprendizaje](#práctica-61--generalización-y-curvas-de-aprendizaje) | Guiada | ●●○ | 2 | RA6: a, b |
| [6.2 Matriz de confusión y coste de los errores](#práctica-62--matriz-de-confusión-y-coste-de-los-errores) | Guiada | ●●○ | 1,5 | RA6: b |
| [6.3 Buscar fugas de datos](#práctica-63--buscar-fugas-de-datos) | Reto | ●●● | 1 | RA6: b |
| [6.4 Coste computacional](#práctica-64--coste-computacional) | Guiada | ●●○ | 1,5 | RA6: a, c |
| [6.5 Grandes volúmenes por partes](#práctica-65--grandes-volúmenes-por-partes) | Guiada | ●●● | 2 | RA6: d, e |
| [Tarea del proyecto · El informe de calidad](#tarea-del-proyecto--el-informe-de-calidad) | Proyecto | ●●● | 1 | RA6: a, b, c, d, e |
| **Total** | | | **9 h** | |

---

## Práctica 6.1 · Generalización y curvas de aprendizaje

{{< practica num="6.1" tipo="Guiada" duracion="2 h" nivel="2" ra="RA6: a, b" teo="6.1 6.2" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p6_1-generalizacion.ipynb" >}}

{{< teoria "6.1" >}}

#### Objetivo

Valorar la capacidad de generalización de los modelos con curvas de complejidad y de aprendizaje.

#### Desarrollo

{{% steps %}}

1. **Complejidad.** Reproduce la tabla de profundidades de la teoría y dibuja las dos curvas de error. Marca las zonas de subajuste y sobreajuste.
2. **Otro hiperparámetro.** Haz la misma curva para los vecinos más cercanos variando *k* de 1 a 100. ¿Qué *k* sobreajusta y cuál subajusta?
3. **Curva de aprendizaje.** Entrena el potenciado con las últimas 500, 1 000, 2 000, 4 000 y 6 384 horas y dibuja el error en entrenamiento y validación. ¿Ayudarían más datos?
4. **Estabilidad.** Calcula la validación cruzada temporal con 5 pliegues para tres modelos y muestra media y desviación. ¿Qué diferencias entre modelos son significativas?
5. **Diagnóstico.** Para cada modelo de la UD03, di si está en subajuste, sobreajuste o en un buen punto, y qué harías para mejorarlo.

{{% /steps %}}

#### Lista de comprobación

- [ ] Curva de complejidad del árbol con zonas marcadas.
- [ ] Curva de complejidad de vecinos.
- [ ] Curva de aprendizaje interpretada.
- [ ] Estabilidad con validación cruzada.
- [ ] Diagnóstico de los modelos de la UD03.

---

## Práctica 6.2 · Matriz de confusión y coste de los errores

{{< practica num="6.2" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA6: b" teo="6.3" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p6_2-confusion.ipynb" >}}

{{< teoria "6.2" >}}

#### Objetivo

Evaluar la calidad de los clasificadores con la matriz de confusión, sus métricas y el coste real de cada error.

#### Desarrollo

{{% steps %}}

1. **A mano.** Con la matriz de confusión del aviso de demanda alta, calcula a mano exactitud, precisión, exhaustividad y F1, y compáralos con `classification_report`.
2. **Curvas.** Dibuja la curva ROC y la curva de precisión y exhaustividad del bosque aleatorio. Calcula el AUC.
3. **Comparar.** Calcula AUC y F1 para la regresión logística, el árbol y el bosque. ¿Ordenan igual los modelos las dos métricas?
4. **Varias clases.** Muestra la matriz de confusión del lector de dígitos de la UD05 normalizada por filas. ¿Qué dígitos se confunden más?
5. **Coste.** Con los costes de la práctica 3.4, dibuja el coste total frente al umbral para los tres modelos. ¿El modelo con más AUC es también el más barato?

{{% /steps %}}

#### Lista de comprobación

- [ ] Métricas calculadas a mano y comprobadas.
- [ ] Curvas ROC y de precisión-exhaustividad.
- [ ] Tres modelos comparados con dos métricas.
- [ ] Matriz de confusión de varias clases interpretada.
- [ ] Curva de coste y elección.

---

## Práctica 6.3 · Buscar fugas de datos

{{< practica num="6.3" tipo="Reto" duracion="1 h" nivel="3" ra="RA6: b" teo="6.2" entorno="JupyterLab" entrega="cuadernos/p6_3-fugas.ipynb" >}}

{{< teoria "6.3" >}}

#### Objetivo

Valorar si un resultado es fiable detectando errores de validación que inflan la calidad.

#### Desarrollo

{{% steps %}}

1. **Tres trampas.** Programa tres versiones de un modelo de demanda con un error escondido cada una: (a) escalar con `StandardScaler` ajustado con todos los datos antes de dividir; (b) una variable `media_dia` con la media de viajes del día completo; (c) división al azar en vez de cronológica.
2. **Medir.** Calcula el error en el test de cada versión y compáralo con el de la versión correcta.
3. **Intercambio.** Pasa tus tres cuadernos a otra persona sin decirle dónde está el error. Busca tú los suyos.
4. **Lista.** Escribe una lista de comprobación de diez puntos para revisar cualquier cuaderno de aprendizaje automático antes de creerse sus resultados.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tres versiones con fuga programadas.
- [ ] Efecto de cada fuga medido.
- [ ] Fugas de otra persona encontradas.
- [ ] Lista de comprobación de diez puntos.

---

## Práctica 6.4 · Coste computacional

{{< practica num="6.4" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA6: a, c" teo="6.4" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p6_4-coste.ipynb" >}}

{{< teoria "6.4" >}}

#### Objetivo

Integrar los principios de la computación (tiempo, memoria y escalado) para seleccionar el algoritmo más conveniente.

#### Desarrollo

{{% steps %}}

1. **Medir.** Reproduce la tabla de la teoría con `time.perf_counter` y el tamaño de `pickle.dumps(modelo)`. Tus tiempos serán distintos: anota tu procesador.
2. **Escalado.** Repite el entrenamiento duplicando los datos varias veces (concatenando la tabla consigo misma 1, 2, 4 y 8 veces) y dibuja el tiempo frente al número de filas para cada modelo. ¿Cuál crece más deprisa?
3. **Vecinos.** Mide el tiempo de predicción de los vecinos con 1, 2, 4 y 8 veces los datos. Explica por qué crece.
4. **Bosque más ligero.** Busca una configuración del bosque (menos árboles, más `min_samples_leaf`, `max_depth`) que pese menos de 5 MB perdiendo menos de 0,05 de error.
5. **Decisión.** Elige el modelo para BiciTuria con una tabla que pondere error, tiempo de predicción, tamaño y explicabilidad.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tabla de tiempos y tamaños con tu equipo.
- [ ] Curvas de escalado.
- [ ] Predicción de vecinos explicada.
- [ ] Bosque ligero.
- [ ] Decisión ponderada.

---

## Práctica 6.5 · Grandes volúmenes por partes

{{< practica num="6.5" tipo="Guiada" duracion="2 h" nivel="3" ra="RA6: d, e" teo="6.5" entorno="JupyterLab · pandas · scikit-learn · DuckDB" entrega="cuadernos/p6_5-volumen.ipynb" >}}

{{< teoria "6.5" >}}

#### Objetivo

Desarrollar técnicas de aprendizaje que extraen información de forma automática de un volumen de datos grande.

#### Desarrollo

{{% steps %}}

1. **Más datos.** Genera un año con un millón de viajes en otra carpeta: `python3 bicituria.py --limpio --viajes 1000000 --salida grande`. Puede tardar unos minutos. ¿Cuánto ocupa `viajes.csv`?
2. **Por partes.** Cuenta los viajes por hora y por estación de origen leyendo por trozos de 50 000 filas. Mide el pico de memoria con `tracemalloc` y compáralo con la lectura completa.
3. **Parquet y DuckDB.** Convierte el CSV a Parquet y compara tamaño y tiempo de lectura. Haz la misma agregación con una consulta SQL de DuckDB sobre el fichero Parquet.
4. **Incremental.** Construye la tabla de demanda a partir de la agregación y entrena un `SGDRegressor` con `partial_fit` en lotes. Compara su error con el entrenamiento de golpe.
5. **Agrupar en lotes.** Agrupa los viajes por coordenadas de origen y destino con `MiniBatchKMeans` y compara tiempo y resultado con `KMeans` sobre una muestra del 10 %.

{{% /steps %}}

#### Lista de comprobación

- [ ] Fichero de un millón de viajes generado.
- [ ] Agregación por partes con medida de memoria.
- [ ] Comparación CSV frente a Parquet y consulta en DuckDB.
- [ ] Modelo incremental comparado.
- [ ] Agrupamiento por lotes comparado.

---

## Tarea del proyecto · El informe de calidad

{{< practica etiqueta="Proyecto" num="UD06" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA6: a, b, c, d, e" teo="6.1 6.5" entorno="Python · Markdown" entrega="proyecto/calidad/" >}}

{{< teoria "6.P" >}}

#### Objetivo

Cerrar el proyecto con un informe de calidad de todos los sistemas de aprendizaje que has desarrollado para BiciTuria.

#### Desarrollo

{{% steps %}}

1. **Informe.** Escribe `calidad.md` con una ficha por sistema (predictor de demanda, aviso de demanda alta, zonas, detector de días raros, lector de códigos): datos, validación, métricas, generalización, coste computacional y riesgos.
2. **Comprobación automática.** Crea `comprobar.py` que cargue el predictor de demanda, lo evalúe con los datos del último mes disponible y avise si el error supera en más de un 20 % el de la ficha.
3. **Recomendación.** Termina con qué sistemas pondrías en producción ya, cuáles necesitan más datos y cuáles no compensan.

{{% /steps %}}

#### Lista de comprobación

- [ ] Ficha de calidad de los cinco sistemas.
- [ ] Comprobación automática del predictor.
- [ ] Recomendación final razonada.
