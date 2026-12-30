---
title: "UD03 · Teoría"
weight: 1
bookToc: true
---

# UD03 · Aprendizaje supervisado de principio a fin

## Resumen del tema

BiciTuria quiere saber cuántos viajes habrá en la próxima hora para colocar las furgonetas y quiere un aviso cuando se espere **demanda alta**. Son dos problemas de **aprendizaje supervisado**: uno de regresión y otro de clasificación. En esta unidad recorres todas sus fases con datos reales del proyecto: preparar los datos etiquetados, dividirlos sin mirar el futuro, construir y validar modelos, ajustar sus hiperparámetros, ponerlos a predecir datos nuevos, detectar sus riesgos y verificar el resultado con el test.

{{< ra "RA3:a,b,c,d,e,f,g,h" >}}

> [!TIP]
> **Desde cero.** Para aprender a predecir hace falta un examen que no hayas visto. Si estudias con las preguntas del examen, sacarás un diez y no habrás aprendido nada. En aprendizaje automático pasa igual: el modelo se entrena con unos datos, se elige con otros (validación) y se pone la nota final con otros que no ha visto nunca (test). Y con datos que dependen del tiempo, el examen siempre tiene que ser del **futuro**.

### Objetivos de aprendizaje

- Proporcionar al modelo datos etiquetados con sus variables de entrada.
- Seleccionar los datos de entrenamiento, validación y test.
- Construir el modelo con características relevantes.
- Evaluar el modelo con los datos de validación y ajustar sus parámetros.
- Implementar el modelo para predecir datos nuevos.
- Detectar y minimizar sus riesgos.
- Optimizar el modelo y verificarlo con los datos de prueba.

---

## 1. Datos etiquetados

Un problema supervisado necesita ejemplos con **variables de entrada** (*input data*) y una **etiqueta de salida**. Para el predictor de demanda cada ejemplo es una hora:

| Variable | Significado | Tipo |
|---|---|---|
| `hora`, `dia`, `mes` | Cuándo es | Entrada |
| `temp`, `lluvia_mm`, `viento_kmh` | El tiempo en esa hora | Entrada |
| `lag1`, `lag24`, `lag168` | Viajes hace 1 hora, ayer a la misma hora y hace una semana | Entrada |
| `viajes` | Viajes que empezaron en esa hora | **Etiqueta** (regresión) |
| `alta` | 1 si hubo 18 viajes o más | **Etiqueta** (clasificación) |

Aquí las etiquetas salen solas de los registros: no hay que pagar a nadie para ponerlas. En otros problemas (quejas, imágenes) hay que anotarlas a mano, como viste en el módulo de Modelos de IA.

La función `demanda()` de {{< descarga "recursos/demanda.py" >}} construye esta tabla a partir de `viajes.csv` y `tiempo.json`: 8 592 horas de 2026, con una media de 10,3 viajes por hora y un 19,6 % de horas de demanda alta.

Las **variables de retardo** (*lags*) son las más útiles, pero tienen una condición: solo se puede usar lo que se sabría **en el momento de predecir**. Para predecir la hora de las 9, sirven los viajes de las 8, no los de las 9.

{{< practicas "3.1" >}}

## 2. Seleccionar los datos: entrenamiento, validación y test

Los datos se dividen en tres partes con funciones distintas:

| Conjunto | Para qué | En BiciTuria |
|---|---|---|
| Entrenamiento | Ajustar los parámetros del modelo | Enero a septiembre (6 384 horas) |
| **{{< g "validacion" "Validación" >}}** | Comparar modelos y elegir hiperparámetros | Octubre (744 horas) |
| **{{< g "test" "Test" >}}** | Estimar el rendimiento real, una sola vez, al final | Noviembre y diciembre (1 464 horas) |

{{< ilustra id="ud03-particion" alt="Los datos se reparten en tres: el 70 por ciento para entrenar, el 15 para validar, que sirve para elegir, y el 15 para el test, que se usa una sola vez al final." pie="El test se guarda y se abre una sola vez, al final." >}}

En datos que no dependen del tiempo se reparte al azar (`train_test_split`). Pero con series temporales, mezclar es hacer trampa: el modelo vería el martes para predecir el lunes. La división tiene que ser **cronológica**, y la validación cruzada también (`TimeSeriesSplit`, que entrena siempre con el pasado y valida con el bloque siguiente).

{{< animacion titulo="Las fases del aprendizaje supervisado" alto="230" >}}
nodos:
  - {id: d, x: 75, y: 60, t: "Datos", forma: cilindro, w: 100, h: 60, c: 3}
  - {id: s, x: 210, y: 60, t: "Dividir", forma: caja, w: 100, h: 44, c: 3}
  - {id: c, x: 345, y: 60, t: "Construir", forma: caja, w: 100, h: 44, c: 1}
  - {id: v, x: 480, y: 60, t: "Validar", forma: caja, w: 100, h: 44, c: 1}
  - {id: a, x: 480, y: 160, t: "Ajustar", forma: caja, w: 100, h: 44, c: 1}
  - {id: t, x: 345, y: 160, t: "Verificar (test)", forma: caja, w: 120, h: 44, c: 2}
  - {id: i, x: 190, y: 160, t: "Implementar", forma: caja, w: 110, h: 44, c: 2}
  - {id: m, x: 290, y: 215, t: "", forma: texto, w: 540, h: 18}
flechas:
  - {id: f1, de: d, a: s}
  - {id: f2, de: s, a: c}
  - {id: f3, de: c, a: v}
  - {id: f4, de: v, a: a}
  - {id: f5, de: a, a: c}
  - {id: f6, de: a, a: t}
  - {id: f7, de: t, a: i}
pasos:
  - texto: "Se reúnen los **datos etiquetados** y se dividen en entrenamiento, validación y test, en orden cronológico."
    mostrar: [d, s, f1, m]
    cambiar: {m: "Datos y división"}
  - texto: "Se elige un algoritmo y se **construye** el modelo con el entrenamiento. Se **valida** con octubre."
    mostrar: [c, v, f2, f3]
    resaltar: [c, v]
    cambiar: {m: "Construir y validar"}
  - texto: "Se **ajustan** los hiperparámetros y las variables y se vuelve a construir. Este bucle se repite muchas veces, siempre mirando solo la validación."
    mostrar: [a, f4, f5]
    resaltar: [a]
    cambiar: {m: "El bucle de ajuste"}
  - texto: "Con el modelo elegido se **verifica** una sola vez con el test. Si convence, se **implementa** para predecir datos nuevos."
    mostrar: [t, i, f6, f7]
    resaltar: [t, i]
    cambiar: {m: "Verificar e implementar"}
{{< /animacion >}}

{{< practicas "3.2" >}}

## 3. Línea base y construcción del modelo

Antes de entrenar nada se calcula una **{{< g "linea_base" "línea base" >}}**: la predicción más tonta razonable. Aquí, la media de viajes de cada combinación de hora y día de la semana en el entrenamiento. Cualquier modelo tiene que ganarle; si no, sobra.

Después se prueban algoritmos de distintas familias con las mismas variables:

```python
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error as mae
from demanda import demanda, dividir, VARIABLES
d = demanda(); entreno, valid, test = dividir(d)
bosque = RandomForestRegressor(300, min_samples_leaf=3, random_state=0).fit(entreno[VARIABLES], entreno.viajes)
mae(valid.viajes, bosque.predict(valid[VARIABLES]))       # 2,68 viajes por hora
```

| Modelo | Error en entrenamiento | Error en validación |
|---|---|---|
| Línea base (media por hora y día) | — | 2,76 |
| Regresión lineal | 3,19 | 3,17 |
| Árbol (profundidad 8) | 2,64 | 3,00 |
| 10 vecinos | 2,82 | 3,14 |
| Bosque aleatorio | **1,53** | **2,68** |
| Potenciado (HistGradientBoosting) | 2,09 | 2,73 |

La regresión lineal no puede representar que la demanda sube y baja a lo largo del día: le falta capacidad. El bosque acierta mucho mejor en el entrenamiento que en la validación: ha memorizado parte del ruido, una señal de **{{< g "sobreajuste" "sobreajuste" >}}**. Y solo los dos modelos de conjunto ganan, por poco, a la línea base.

{{< practicas "3.3" >}}

## 4. Validar el modelo

Para **regresión** se usan el error absoluto medio (MAE, en las mismas unidades que la etiqueta: viajes) y la raíz del error cuadrático medio (RMSE, que castiga más los errores grandes).

Para **clasificación** la exactitud engaña cuando las clases están desequilibradas: un modelo que diga siempre «normal» acertaría el 80 % de las horas. Hay que mirar la **matriz de confusión**. Con un bosque aleatorio que predice la demanda alta en octubre:

| | Predice normal | Predice alta |
|---|---|---|
| **Era normal** | 573 | 19 |
| **Era alta** | 54 | **98** |

De 152 horas de demanda alta, avisa de 98 (exhaustividad del 64,5 %) y, cuando avisa, acierta el 83,8 % de las veces (precisión). Si BiciTuria prefiere no perderse ninguna hora punta aunque haya falsas alarmas, se baja el **umbral de decisión**: avisando cuando la probabilidad supera 0,3 en vez de 0,5, detecta 132 de 152 (86,8 %) a cambio de 66 falsas alarmas. El umbral es una decisión de negocio, no técnica.

{{< practicas "3.4" >}}

## 5. Ajustar hiperparámetros y características

Los **{{< g "hiperparametro" "hiperparámetros" >}}** son decisiones que se toman antes de entrenar: el número de árboles, la profundidad, la velocidad de aprendizaje. Se buscan probando combinaciones con **{{< g "validacion_cruzada" "validación cruzada" >}}** sobre el entrenamiento:

```python
from sklearn.model_selection import GridSearchCV, TimeSeriesSplit
rejilla = {"learning_rate": [0.03, 0.1], "max_leaf_nodes": [15, 31], "min_samples_leaf": [20, 50]}
busqueda = GridSearchCV(HistGradientBoostingRegressor(random_state=0), rejilla,
                        cv=TimeSeriesSplit(4), scoring="neg_mean_absolute_error")
busqueda.fit(entreno[VARIABLES], entreno.viajes)
busqueda.best_params_     # {'learning_rate': 0.03, 'max_leaf_nodes': 15, 'min_samples_leaf': 50}
```

La mejor combinación es la más **conservadora**: aprende despacio y con hojas grandes, lo que reduce el sobreajuste.

Ajustar las **características** suele dar más que ajustar hiperparámetros. La importancia por permutación dice qué variables usa el modelo: los retardos y la hora explican casi todo; la temperatura y la lluvia, casi nada. Añadir dos variables pensadas con conocimiento del negocio sí ayuda:

- `festivo`: los festivos locales (1 de enero, 19 de marzo, 1 de mayo, 9 de octubre, 25 de diciembre).
- `media24`: la media de viajes de las 24 horas anteriores, que resume si es un día flojo o fuerte.

> [!TIP]
> **Pon precio a cada error.** ¿Qué cuesta más, una falsa alarma o un caso perdido? La respuesta te dice qué métrica mirar y qué umbral poner.

{{< practicas "3.5" >}}

## 6. Implementar el modelo

Un modelo implementado es una pieza que recibe datos nuevos y devuelve predicciones. Para que en producción se apliquen exactamente las mismas transformaciones que en el entrenamiento, se empaqueta todo en una **{{< g "pipeline" "canalización" >}}** y se guarda en un fichero:

```python
import joblib
modelo = HistGradientBoostingRegressor(random_state=0, **busqueda.best_params_)
modelo.fit(entreno_y_valid[COLUMNAS], entreno_y_valid.viajes)     # se reentrena con todo lo anterior al test
joblib.dump({"modelo": modelo, "columnas": COLUMNAS, "version": "2026-11-01"}, "demanda.joblib")

# en el servidor de BiciTuria, cada hora:
paquete = joblib.load("demanda.joblib")
fila = construir_fila(ahora)                  # hora, tiempo previsto y viajes recientes
paquete["modelo"].predict(fila[paquete["columnas"]])
```

El fichero ocupa unos 190 kB. Se guarda con él la lista de columnas y la versión, para saber siempre qué modelo hizo cada predicción. Solo se cargan ficheros `joblib` de origen propio: cargar uno ajeno puede ejecutar código.

{{< practicas "3.6" >}}

## 7. Riesgos del modelo

| Riesgo | Cómo aparece | Cómo se minimiza |
|---|---|---|
| **{{< g "fuga_datos" "Fuga de datos" >}}** | Una variable contiene información del futuro | Revisar qué se sabe en el momento de predecir |
| Deriva | El mundo cambia (agosto, una obra, una huelga) | Vigilar el error en producción y reentrenar |
| Errores caros en horas clave | El error medio esconde que falla más en hora punta | Medir el error por franjas |
| Días excepcionales | Festivos o eventos que el modelo no conoce | Variables de calendario y revisión humana |
| Sesgos | Peor servicio en barrios con menos datos | Medir por grupos y barrios |

Un ejemplo de fuga: si por error se añade una variable que es casi la etiqueta (los viajes de la hora actual con un poco de ruido), el error en validación baja de 2,7 a **0,75**. Parece un modelo extraordinario, pero en producción esa variable no existe y el modelo se derrumba. Cuando un resultado es demasiado bueno, hay que sospechar.

El error también cambia mucho según la hora: de madrugada es de 1 viaje, y a las 7 y a las 19, de más de 5. Y el día de Navidad el modelo predijo 198 viajes cuando hubo 82, porque nunca había visto ese día.

{{< practicas "3.7" >}}

## 8. Verificar y optimizar con el test

Con el modelo y las variables elegidos en validación, se reentrena con entrenamiento y validación juntos y se evalúa **una sola vez** con el test (noviembre y diciembre):

| Modelo | Error en el test |
|---|---|
| Línea base (media por hora y día) | 2,98 |
| Potenciado ajustado | 3,02 |
| Potenciado ajustado + `festivo` + `media24` | **2,90** |

El modelo final gana a la línea base, pero por poco. No es un fracaso: la demanda de una hora tiene mucho **azar**. Aunque se conociera exactamente la demanda esperada, el error no bajaría de unos 2,3 viajes, porque las personas no se ponen de acuerdo para coger la bici. Saber dónde está ese límite evita gastar semanas en mejoras imposibles y ayuda a decidir: quizá a BiciTuria le sirva más predecir la demanda **del día** o de **la próxima franja de tres horas**, que es más estable.

Si el resultado del test no convence, **no** se vuelve a ajustar mirando el test: se vuelve a la validación con ideas nuevas y, al final, se necesitaría un test nuevo (por ejemplo, los datos de enero).

{{< practicas "3.8" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Por qué no se reparten al azar las horas entre entrenamiento y test?"
  options: ["Porque es más lento", "Porque el modelo vería el futuro para predecir el pasado", "Porque scikit-learn no lo permite", "Porque hay pocas horas"]
  answer: 1
  explain: "Con series temporales la división debe ser cronológica."
- q: "Un modelo tiene 1,53 de error en entrenamiento y 2,68 en validación. ¿Qué indica?"
  options: ["Subajuste", "Sobreajuste: ha memorizado parte del ruido", "Fuga de datos", "Que es perfecto"]
  answer: 1
  explain: "La diferencia entre entrenamiento y validación es la señal."
- q: "¿Para qué sirve el conjunto de validación?"
  options: ["Para entrenar", "Para comparar modelos y elegir hiperparámetros", "Para la nota final", "Para nada"]
  answer: 1
  explain: "La nota final la da el test, que se usa una sola vez."
- q: "BiciTuria no quiere perderse ninguna hora de demanda alta. ¿Qué haces con el umbral?"
  options: ["Subirlo a 0,8", "Bajarlo, aceptando más falsas alarmas", "Dejarlo en 0,5", "Quitarlo"]
  answer: 1
  explain: "Bajar el umbral aumenta la exhaustividad y baja la precisión."
- q: "Al añadir una variable el error baja de 2,7 a 0,75. ¿Qué sospechas?"
  options: ["Que es un gran modelo", "Una fuga de datos", "Que hay que añadir más variables", "Que el test está mal"]
  answer: 1
  explain: "Un resultado demasiado bueno suele esconder información del futuro."
- q: "El test no te convence. ¿Qué haces?"
  options: ["Ajustar los hiperparámetros mirando el test", "Volver a la validación y, al final, evaluar con datos nuevos", "Cambiar de test hasta que salga bien", "Publicar igualmente"]
  answer: 1
  explain: "Ajustar con el test lo convierte en validación y la nota deja de ser fiable."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud03-supervisado/ud03-juego/): quiz, parejas y caza de errores.
