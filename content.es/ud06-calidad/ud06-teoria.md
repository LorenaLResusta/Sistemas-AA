---
title: "UD06 · Teoría"
weight: 1
bookToc: true
---

# UD06 · Calidad de los resultados

## Resumen del tema

A lo largo del módulo has entrenado árboles, bosques, vecinos, redes y agrupamientos. ¿Cuáles son buenos de verdad? ¿Funcionarán con los datos de mañana? ¿Cuánto cuestan de entrenar, de guardar y de ejecutar? ¿Qué pasa cuando los datos no caben en memoria? En esta unidad valoras la **calidad** de los resultados: la **capacidad de generalización**, el uso correcto de **test** y **validación**, la **matriz de confusión** y sus métricas, la conveniencia de cada algoritmo según los **principios de la computación** y las técnicas para extraer información de **grandes volúmenes de datos**.

{{< ra "RA6:a,b,c,d,e" >}}

> [!TIP]
> **Desde cero.** Un modelo que acierta el 100 % de los ejemplos con los que ha aprendido puede ser inútil, igual que quien se aprende de memoria las respuestas del libro y suspende el examen. La única prueba que vale es con datos nuevos. Y un modelo que acierta mucho pero tarda una hora en responder o pesa 66 MB tampoco sirve si BiciTuria necesita la predicción cada minuto en un servidor pequeño.

### Objetivos de aprendizaje

- Valorar la conveniencia de los algoritmos para cada problema.
- Evaluar la aplicación práctica de los principios y técnicas de los sistemas inteligentes.
- Integrar los principios fundamentales de la computación para seleccionar y valorar desarrollos.
- Desarrollar sistemas que usan técnicas de sistemas inteligentes.
- Extraer información de forma automática de grandes volúmenes de datos.

---

## 1. Capacidad de generalización

La **{{< g "generalizacion" "capacidad de generalización" >}}** es lo bien que funciona un modelo con datos que no ha visto. Se estropea de dos maneras:

- **Subajuste**: el modelo es demasiado simple y falla incluso en el entrenamiento.
- **Sobreajuste**: el modelo es tan flexible que memoriza el ruido; acierta mucho en el entrenamiento y falla con datos nuevos.

Con un árbol de regresión que predice la demanda, al aumentar la profundidad:

| Profundidad | Error en entrenamiento | Error en validación |
|---|---|---|
| 1 | 4,61 | 4,72 |
| 2 | 3,85 | 3,81 |
| 4 | 3,31 | 3,18 |
| 6 | 2,98 | **2,94** |
| 8 | 2,64 | 3,00 |
| 12 | 1,60 | 3,51 |
| 16 | 0,68 | 3,86 |
| Sin límite | **0,00** | 3,96 |

Con poca profundidad falla en los dos conjuntos (subajuste). A partir de 8, el error de entrenamiento sigue bajando hasta cero y el de validación sube (sobreajuste). El punto bueno está en medio.

La **{{< g "curva_aprendizaje" "curva de aprendizaje" >}}** mira la otra dimensión: qué pasa al añadir datos. Con el potenciado de árboles entrenado con las últimas 500, 1 000, 2 000, 4 000 y 6 384 horas, el error en validación baja de 3,26 a 3,08, 2,93, 2,81 y 2,73. Sigue bajando al final: **más datos** (otro año) probablemente ayudarían. Si la curva se hubiera aplanado, solo ayudarían mejores variables o un modelo distinto.

{{< ilustra id="ud06-ajuste" alt="Los mismos puntos con tres modelos. Una recta se queda corta, subajuste. Una curva suave sigue la tendencia. Una línea que pasa por todos los puntos ha memorizado el ruido, sobreajuste." pie="El del medio falla un poco aquí, pero acierta con datos nuevos." >}}

{{< practicas "6.1" >}}

## 2. Test y validación

Repaso de las reglas que protegen la estimación de calidad:

- El **test** se usa una sola vez, al final. Si se ajusta mirándolo, deja de medir la generalización.
- La **validación** (o la validación cruzada) es para comparar y ajustar.
- Las divisiones tienen que imitar cómo se usará el modelo: en orden cronológico si se va a predecir el futuro, por usuario si se va a aplicar a usuarios nuevos, por estación si se va a aplicar a estaciones nuevas.
- Hay que vigilar la **fuga de datos**: cualquier información que el modelo no tendría al predecir.

La validación cruzada da además una idea de la **estabilidad**. Con cinco pliegues temporales sobre el entrenamiento, el error del potenciado es 3,25 · 2,80 · 2,84 · 3,10 · 3,40: media de 3,08 y desviación de 0,23. Una diferencia de 0,05 entre dos modelos está dentro del ruido; una de 0,5, no.

{{< practicas "6.2" >}}

## 3. Matriz de confusión y métricas

En clasificación, la **{{< g "matriz_confusion" "matriz de confusión" >}}** cruza lo real con lo predicho:

| | Predice no | Predice sí |
|---|---|---|
| **Es no** | Verdaderos negativos (VN) | Falsos positivos (FP) |
| **Es sí** | Falsos negativos (FN) | Verdaderos positivos (VP) |

De ella salen todas las métricas:

| Métrica | Fórmula | Pregunta |
|---|---|---|
| Exactitud | (VP + VN) / total | ¿Qué parte acierta? Engaña con clases desequilibradas |
| **{{< g "precision_exhaustividad" "Precisión" >}}** | VP / (VP + FP) | Cuando avisa, ¿acierta? |
| Exhaustividad (*recall*) | VP / (VP + FN) | De los casos reales, ¿cuántos detecta? |
| F1 | 2 · P · E / (P + E) | Equilibrio entre las dos |
| AUC ROC | Área bajo la curva de verdaderos frente a falsos positivos | ¿Ordena bien los casos por probabilidad, sea cual sea el umbral? |

Para el aviso de demanda alta de la unidad 3 (bosque aleatorio, octubre): precisión 0,84, exhaustividad 0,65, F1 0,73 y AUC 0,948. El AUC alto dice que el modelo ordena muy bien las horas; la exhaustividad baja, que el umbral de 0,5 es demasiado exigente para lo que BiciTuria quiere.

En la práctica, la métrica debe reflejar el **coste real de cada error**. Si no avisar de una hora punta cuesta cuatro veces más que una falsa alarma, la mejor configuración no es la de mayor exactitud ni la de mayor F1, sino la de menor coste total.

> [!WARNING]
> **Error típico:** presumir de exactitud con clases desequilibradas. Si solo falla el 5 %, decir siempre «todo bien» acierta el 95 %.

{{< ilustra id="ud06-confusion" alt="Matriz de confusión de 100 avisos. 40 averías reales detectadas, 10 averías que se escaparon, 5 falsas alarmas y 45 sin avería bien descartadas. Precisión, 40 de 45. Exhaustividad, 40 de 50." pie="Lo verde son aciertos. Precisión mira la columna; exhaustividad, la fila." >}}

{{< practicas "6.3" >}}

## 4. Conveniencia de los algoritmos y principios de la computación

Elegir un algoritmo no es solo mirar el error. Los principios de la computación (coste en tiempo, en memoria y cómo escala con los datos) deciden si un modelo se puede usar. Midiendo los modelos de la demanda con las 6 384 horas de entrenamiento:

| Modelo | Error en validación | Entrenar | Predecir 744 horas | Tamaño guardado |
|---|---|---|---|---|
| Regresión lineal | 3,17 | 0,004 s | 0,9 ms | < 1 kB |
| 10 vecinos | 3,14 | 0,007 s | 10 ms | 594 kB |
| Árbol (profundidad 8) | 3,00 | 0,014 s | 0,9 ms | 46 kB |
| Potenciado (HistGradientBoosting) | 2,73 | 0,17 s | 2,8 ms | 354 kB |
| Bosque aleatorio (300 árboles) | 2,68 | 3,9 s | 49 ms | **66 MB** |

El bosque es un 2 % mejor que el potenciado, pero pesa casi 200 veces más y tarda 17 veces más en predecir. Para un servicio que predice cada hora en un servidor modesto, el potenciado es más conveniente.

Cada algoritmo tiene un coste que crece de forma distinta con el número de ejemplos *n* y de variables *p*:

| Algoritmo | Entrenamiento | Predicción | Memoria |
|---|---|---|---|
| Regresión lineal y logística | Proporcional a *n · p* | Muy rápida | Solo los coeficientes |
| Vecinos más cercanos | Casi nada (guarda los datos) | Lenta: compara con todo | Todos los datos |
| Árboles y potenciado | Aproximadamente *n · p · log n* | Rápida | Moderada |
| Bosque aleatorio | Como un árbol por cada árbol | Proporcional al número de árboles | Puede ser enorme |
| k-medias | *n · k · p* por iteración | Rápida | Los centros |
| Redes neuronales | Muchas pasadas sobre los datos, mejor con GPU | Rápida en lotes | Los pesos |

Otros criterios de conveniencia: si hace falta **explicar** las decisiones, si los datos **cambian** a menudo y hay que reentrenar, si el modelo puede **aprender de forma incremental** y cuánto cuesta **mantenerlo**.

{{< practicas "6.4" >}}

## 5. Grandes volúmenes de datos

Cuando los datos no caben en memoria o tardan demasiado, hay cuatro estrategias que se combinan:

1. **Procesar por partes.** Leer el fichero en trozos y acumular resultados. Contar los viajes por hora leyendo `viajes.csv` de 10 000 en 10 000 filas usa un pico de 1 MB de memoria, frente a 23 MB al leerlo entero. Con 90 000 viajes da igual; con 900 millones, es la diferencia entre funcionar o no.

    ```python
    total = None
    for trozo in pd.read_csv("viajes.csv", usecols=["inicio"], parse_dates=["inicio"], chunksize=10_000):
        c = trozo.inicio.dt.floor("h").value_counts()
        total = c if total is None else total.add(c, fill_value=0)
    ```

2. **Aprender de forma incremental.** Algunos modelos se entrenan lote a lote con `partial_fit`: `SGDRegressor`, `SGDClassifier`, `MiniBatchKMeans`, `IncrementalPCA` y las redes neuronales. Una regresión lineal con SGD entrenada en lotes de 500 horas obtiene un error de 2,92, frente a 2,74 entrenándola de golpe. Pierde algo de calidad, pero nunca necesita todos los datos en memoria.
3. **Formatos y herramientas eficientes.** Guardar en **Parquet** (columnar y comprimido) en vez de CSV, leer solo las columnas necesarias, y usar motores como DuckDB o Polars, que procesan datos más grandes que la memoria.
4. **Distribuir.** Repartir el trabajo entre varias máquinas con **Spark** (y su biblioteca MLlib) cuando una sola no basta.

La **extracción automática de información** de grandes volúmenes combina todo lo del módulo: agregaciones (viajes por hora y estación), modelos supervisados entrenados de forma incremental, agrupamientos sobre muestras y detectores de anomalías que vigilan los datos según llegan.

{{< practicas "6.5" >}}

## Autoevaluación

{{< quiz >}}
- q: "Un árbol sin límite de profundidad tiene error 0 en entrenamiento y 3,96 en validación. ¿Qué le pasa?"
  options: ["Subajuste", "Sobreajuste", "Fuga de datos", "Nada"]
  answer: 1
  explain: "Ha memorizado el entrenamiento, ruido incluido."
- q: "La curva de aprendizaje sigue bajando al usar todos los datos. ¿Qué sugiere?"
  options: ["Que más datos probablemente ayudarían", "Que hay que reducir los datos", "Que el modelo está mal", "Que hay fuga"]
  answer: 0
  explain: "Si se hubiera aplanado, solo ayudarían otras variables o modelos."
- q: "¿Qué mide la exhaustividad (recall)?"
  options: ["Cuando el modelo avisa, cuántas veces acierta", "De los casos reales, cuántos detecta", "La exactitud total", "El área bajo la curva"]
  answer: 1
  explain: "VP / (VP + FN)."
- q: "Dos modelos difieren en 0,05 de error y la validación cruzada tiene desviación 0,23. ¿Qué concluyes?"
  options: ["El mejor es claramente mejor", "La diferencia está dentro del ruido", "Hay que usar el test para decidir", "Hay fuga de datos"]
  answer: 1
  explain: "Elige por otros criterios: coste, tamaño, explicabilidad."
- q: "El bosque aleatorio es un 2 % mejor que el potenciado pero pesa 66 MB y tarda 17 veces más en predecir. ¿Qué eliges para un servidor modesto?"
  options: ["El bosque, siempre gana el más preciso", "El potenciado, por coste y tiempo", "Ninguno", "Los dos"]
  answer: 1
  explain: "La conveniencia incluye los costes de computación."
- q: "¿Qué modelo NO se puede entrenar de forma incremental con partial_fit en scikit-learn?"
  options: ["SGDRegressor", "MiniBatchKMeans", "RandomForestRegressor", "IncrementalPCA"]
  answer: 2
  explain: "El bosque necesita todos los datos en cada árbol."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud06-calidad/ud06-juego/): quiz, parejas y caza de errores.
