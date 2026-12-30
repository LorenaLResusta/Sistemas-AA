---
title: "UD02 · Teoría"
weight: 1
bookToc: true
---

# UD02 · Tipos, técnicas y herramientas de aprendizaje automático

## Resumen del tema

¿Qué significa que una máquina «aprende»? En esta unidad identificas los **principios** del aprendizaje automático, distingues sus **tipos** (supervisado, no supervisado y por refuerzo), conoces las familias de **algoritmos** y las **técnicas** principales (aprendizaje inductivo, razonamiento basado en casos y redes neuronales) y asocias a cada una sus **herramientas**. Lo compruebas con tres experimentos pequeños con los datos de BiciTuria: un árbol que descubre reglas, un razonador que busca días parecidos y un agente que aprende solo a reequilibrar una estación.

{{< ra "RA2:a,b,c,d,e" >}}

> [!TIP]
> **Desde cero.** Hay tres maneras de aprender a cocinar. Con una profesora que te dice si cada plato está bien o mal (supervisado). Mirando muchas recetas y descubriendo tú que hay guisos, postres y ensaladas (no supervisado). O probando en tu cocina, quemando algún plato y repitiendo lo que sale bien (refuerzo). El aprendizaje automático usa las tres.

### Objetivos de aprendizaje

- Identificar los principios de los sistemas de aprendizaje automático.
- Determinar los tipos de aprendizaje automático y sus usos.
- Determinar las técnicas y herramientas principales.
- Encontrar las diferencias entre los tipos de aprendizaje.
- Asociar técnicas y herramientas a cada tipo.

---

## 1. Principios del aprendizaje automático

Tom Mitchell lo definió en 1997 así: un programa **aprende** de la experiencia **E** respecto a una tarea **T** y una medida de rendimiento **P** si su rendimiento en T, medido con P, mejora con E. Para el predictor de demanda de BiciTuria:

- **T**: predecir los viajes de la próxima hora.
- **P**: el error medio, en viajes por hora.
- **E**: los viajes de los meses anteriores.

Todo sistema de aprendizaje automático sigue el mismo **procedimiento**:

1. **Datos.** Se reúnen y preparan ejemplos. Cada ejemplo tiene **{{< g "caracteristica" "características" >}}** (hora, temperatura, viajes de ayer) y, a veces, una **{{< g "etiqueta" "etiqueta" >}}** (los viajes que hubo).
2. **Identificar patrones.** Un algoritmo ajusta un **modelo** (un árbol, unos pesos, unos centros) minimizando una función de error.
3. **Tomar decisiones.** El modelo se aplica a datos nuevos para predecir, agrupar o actuar.

Y todo sistema depende de cuatro principios:

| Principio | Qué significa |
|---|---|
| Representación | Cómo se describen los datos y qué forma tiene el modelo |
| Evaluación | Con qué medida se decide si un modelo es mejor que otro |
| Optimización | Cómo se buscan los parámetros que mejoran esa medida |
| Generalización | Lo que importa es acertar con datos **nuevos**, no con los de entrenamiento |

{{< practicas "2.1" >}}

## 2. Tipos de aprendizaje automático

| | **{{< g "supervisado" "Supervisado" >}}** | **{{< g "no_supervisado" "No supervisado" >}}** | **{{< g "refuerzo" "Por refuerzo" >}}** |
|---|---|---|---|
| Datos | Ejemplos con etiqueta | Ejemplos sin etiqueta | Un entorno con el que interactuar |
| Objetivo | Predecir la etiqueta de ejemplos nuevos | Descubrir estructura | Aprender qué acción tomar en cada situación |
| Señal de aprendizaje | El error frente a la etiqueta | Similitud, densidad, varianza | Recompensas, a menudo retrasadas |
| Tareas | Clasificación y regresión | Agrupamiento, reducción de dimensión, anomalías | Control, juegos, planificación |
| En BiciTuria | Viajes de la próxima hora | Zonas de reparto, días raros | Cuándo mandar la furgoneta |

Entre medias hay variantes: el **semisupervisado** usa pocas etiquetas y muchos datos sin etiquetar, y el **autosupervisado** fabrica sus propias etiquetas a partir de los datos (por ejemplo, tapar una palabra y predecirla), que es como se entrenan los grandes modelos de lenguaje.

La diferencia práctica más importante es **cuánto cuesta conseguir la señal**: las etiquetas suelen ser caras (alguien tiene que ponerlas), los datos sin etiqueta son baratos y el refuerzo necesita un entorno donde equivocarse sin consecuencias, normalmente un simulador.

{{< ilustra id="ud05-clasificar-predecir" alt="Regresión: predecir un número, la recta que pasa entre los puntos. Clasificación: predecir una clase, la línea que separa dos grupos." pie="¿La respuesta es un número o una categoría?" >}}

{{< practicas "2.2" >}}

## 3. Familias de algoritmos

| Familia | Pregunta que responde | Algoritmos típicos | Tipo |
|---|---|---|---|
| **{{< g "clasificacion" "Clasificación" >}}** | ¿A qué categoría pertenece? | Regresión logística, árboles, bosques, SVM, vecinos, redes | Supervisado |
| **{{< g "regresion" "Regresión" >}}** | ¿Qué número saldrá? | Regresión lineal, árboles, bosques, potenciado, redes | Supervisado |
| **{{< g "anomalia" "Detección de anomalías" >}}** | ¿Qué es raro? | Isolation Forest, LOF, autocodificadores | No supervisado (a veces supervisado) |
| **{{< g "clustering" "Agrupamiento" >}}** | ¿Qué se parece a qué? | k-medias, jerárquico, DBSCAN, mezclas gaussianas | No supervisado |
| Reducción de dimensión | ¿Cómo resumir muchas variables? | PCA, t-SNE, autocodificadores | No supervisado |
| Refuerzo | ¿Qué hago ahora para ganar a la larga? | Q-learning, gradiente de políticas | Refuerzo |
| **{{< g "arbol_decision" "Árboles y reglas" >}}** | ¿Qué reglas explican los datos? | CART, C4.5, bosques, reglas de asociación | Supervisado y no supervisado |

{{< practicas "2.3" >}}

## 4. Técnicas principales

### Aprendizaje inductivo: árboles y reglas

El **{{< g "inductivo" "aprendizaje inductivo" >}}** saca reglas generales de ejemplos concretos. Un árbol de decisión pregunta, en cada paso, por la variable que mejor separa los ejemplos. Con los días de enero a septiembre etiquetados como «normal» (230 viajes o más) o «flojo», un árbol de profundidad 2 descubre solo esta regla:

```python
from sklearn.tree import DecisionTreeClassifier, export_text
X = ["finde", "agosto", "temp", "lluvia"]
arbol = DecisionTreeClassifier(max_depth=2, random_state=0).fit(entreno[X], entreno.tipo)
print(export_text(arbol, feature_names=X))
# |--- agosto <= 0.50
# |   |--- finde <= 0.50  → normal
# |   |--- finde >  0.50  → flojo
# |--- agosto >  0.50     → flojo
```

Nadie le ha dicho que los fines de semana y agosto hay menos viajes: lo ha **inducido** de los datos. Acierta el 81,5 % de los días de octubre a diciembre; los fallos son sobre todo festivos que no conoce.

{{< ilustra id="ud02-arbol" alt="Árbol de decisión para saber si habrá bicis libres. Primero pregunta si llueve: si sí, habrá bicis. Si no, pregunta si es hora punta: si sí, no habrá; si no, habrá." pie="Se empieza arriba y cada respuesta lleva a una rama." >}}

### Razonamiento basado en casos

El **{{< g "rbc" "razonamiento basado en casos" >}}** resuelve un problema nuevo buscando los casos pasados más parecidos y adaptando su solución, como hace un técnico con experiencia. Su forma más sencilla es el algoritmo de los **k vecinos más cercanos**:

```python
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
casos = make_pipeline(StandardScaler(), KNeighborsRegressor(5)).fit(entreno[X], entreno.viajes)
nuevo = pd.DataFrame([{"finde": 1, "agosto": 0, "temp": 22.0, "lluvia": 0.0}])
casos.predict(nuevo)          # 228 viajes: la media de los 5 sábados y domingos más parecidos
```

Hay que **escalar** las variables antes, porque si no la temperatura (de 0 a 35) pesaría mucho más que el fin de semana (0 o 1) al medir distancias. Con este método, el error en octubre-diciembre es de 41,5 viajes por día, frente a 53,9 si se predice siempre la media. Su gran ventaja es que **explica** la predicción enseñando los casos en los que se basa.

{{< ilustra id="ud02-vecinos" alt="k vecinos: para clasificar el punto nuevo se miran los cinco casos más cercanos. Tres son azules y dos naranjas, así que se decide azul." pie="Los cinco más parecidos votan: 3 a 2, azul." >}}

### Redes neuronales

Las redes neuronales aprenden ajustando los pesos de muchas neuronas artificiales conectadas en capas. Son la técnica más potente con imágenes, sonido y texto, y la base del aprendizaje profundo. Las estudiarás a fondo en la unidad 5.

> [!TIP]
> **Explica el algoritmo con una comparación.** Vecinos: «dime con quién andas». Árbol: «quién es quién». Bosque: «pregunta a cien personas». Si puedes explicarlo así, lo has entendido.

{{< practicas "2.4" >}}

## 5. Aprendizaje por refuerzo

En el aprendizaje por refuerzo un **agente** observa un **estado**, elige una **acción**, recibe una **recompensa** y pasa a otro estado. No le dicen qué acción era la correcta: tiene que descubrirlo probando.

**{{< g "q_learning" "Q-learning" >}}** aprende una tabla **Q[estado, acción]** con lo que espera ganar a la larga. Tras cada paso la corrige un poco:

*Q[s, a] ← Q[s, a] + α · (recompensa + γ · máx Q[s', ·] − Q[s, a])*

donde α es la velocidad de aprendizaje y γ cuánto importa el futuro. Para no quedarse siempre con lo primero que funcionó, a veces elige una acción al azar (**exploración**, con probabilidad ε).

{{< animacion titulo="Un agente que aprende por refuerzo" alto="250" >}}
nodos:
  - {id: ag, x: 120, y: 110, t: "Agente (tabla Q)", forma: caja, w: 140, h: 50, c: 1}
  - {id: en, x: 450, y: 110, t: "Estación (10 anclajes)", forma: caja, w: 170, h: 50, c: 3}
  - {id: m, x: 290, y: 225, t: "", forma: texto, w: 540, h: 20}
flechas:
  - {id: f1, de: ag, a: en}
  - {id: f2, de: en, a: ag}
pasos:
  - texto: "El agente ve el **estado**: la estación tiene 2 bicis."
    mostrar: [ag, en, m]
    viaje: [{de: en, a: ag, t: "estado: 2 bicis", c: 3}]
    cambiar: {m: "Observar"}
  - texto: "Elige una **acción** según su tabla Q (o al azar, para explorar): traer 3 bicis con la furgoneta."
    mostrar: [f1]
    viaje: [{de: ag, a: en, t: "traer 3", c: 1}]
    cambiar: {m: "Actuar"}
  - texto: "El entorno cambia (salen y llegan bicis) y devuelve una **recompensa**: −2 por usar la furgoneta, pero se evita el −10 de quedarse vacía."
    mostrar: [f2]
    viaje: [{de: en, a: ag, t: "recompensa −2", c: 2}]
    cambiar: {m: "Recibir la recompensa"}
  - texto: "El agente **corrige** el valor de Q[2 bicis, traer]. Tras miles de días simulados, la tabla dice qué hacer en cada estado."
    resaltar: [ag]
    cambiar: {m: "Aprender: actualizar Q"}
{{< /animacion >}}

Con una estación simulada de 10 anclajes en la que salen algo más de bicis de las que llegan, una penalización de −10 si se vacía o se llena y −2 cada vez que se mueve la furgoneta:

```python
Q = np.zeros((CAP + 1, 3)); alfa, gamma, eps = 0.1, 0.9, 0.1
for episodio in range(3000):                 # 3000 días simulados de 24 horas
    s = 5
    for hora in range(24):
        a = rng.integers(3) if rng.random() < eps else Q[s].argmax()
        s2, r = paso(s, a)
        Q[s, a] += alfa * (r + gamma * Q[s2].max() - Q[s, a])
        s = s2
```

| Política | Recompensa media por día |
|---|---|
| No mover nunca la furgoneta | −54,2 |
| La aprendida por Q-learning | −8,5 |
| Una regla escrita a mano (traer si hay 2 o menos, llevarse si hay 8 o más) | −8,7 |

El agente ha descubierto él solo una política tan buena como la que escribiría una persona: traer bicis con 0, 1 o 2 y llevárselas con 8, 9 o 10. El código completo está en {{< descarga "recursos/refuerzo.py" >}}.

{{< practicas "2.5" >}}

## 6. Herramientas, plataformas y aplicaciones

| Herramienta | Tipo | Para qué |
|---|---|---|
| **scikit-learn** | Biblioteca Python | Casi todo el aprendizaje clásico supervisado y no supervisado |
| **XGBoost**, **LightGBM** | Bibliotecas | Potenciado de árboles, muy usado con datos tabulares |
| **PyTorch**, **TensorFlow/Keras** | Bibliotecas | Redes neuronales y aprendizaje profundo |
| **Gymnasium**, **Stable-Baselines3** | Bibliotecas | Entornos y algoritmos de refuerzo |
| **Hugging Face** | Plataforma y bibliotecas | Modelos preentrenados de lenguaje, visión y audio |
| **Spark MLlib** | Motor distribuido | Aprendizaje con datos que no caben en una máquina |
| **Weka**, **KNIME**, **Orange** | Aplicaciones visuales | Aprender y prototipar sin programar |
| **FLAML**, **AutoGluon** | AutoML | Probar modelos e hiperparámetros automáticamente |
| **MLflow** | Plataforma | Registrar experimentos, versiones y despliegues |
| **Vertex AI**, **SageMaker**, **Azure ML** | Plataformas en la nube | Entrenar y desplegar a escala con servicios gestionados |

**Aplicaciones del aprendizaje automático** en las empresas: previsión de la demanda y del inventario, mantenimiento predictivo, detección de fraude, segmentación de clientes, recomendaciones, control de calidad por visión, análisis de textos y voz, precios dinámicos y optimización de rutas.

{{< practicas "2.6" >}}

## Autoevaluación

{{< quiz >}}
- q: "En la definición de Mitchell, ¿qué es P para el predictor de demanda?"
  options: ["Los viajes pasados", "Predecir la próxima hora", "El error medio en viajes por hora", "El bosque aleatorio"]
  answer: 2
  explain: "P es la medida de rendimiento; E, la experiencia; T, la tarea."
- q: "Agrupar las estaciones en zonas sin decir cuáles hay es aprendizaje…"
  options: ["Supervisado", "No supervisado", "Por refuerzo", "Inductivo supervisado"]
  answer: 1
  explain: "No hay etiquetas: el algoritmo descubre la estructura."
- q: "¿Por qué hay que escalar las variables antes de usar vecinos más cercanos?"
  options: ["Para que vaya más rápido", "Para que una variable con valores grandes no domine la distancia", "Porque lo exige Python", "No hace falta"]
  answer: 1
  explain: "La temperatura (0-35) pesaría mucho más que el fin de semana (0-1)."
- q: "¿Qué ventaja tiene el razonamiento basado en casos?"
  options: ["No necesita datos", "Explica la predicción mostrando los casos parecidos", "Siempre acierta", "No hay que elegir k"]
  answer: 1
  explain: "Se puede enseñar en qué casos pasados se basa."
- q: "En Q-learning, ¿para qué sirve elegir a veces una acción al azar?"
  options: ["Para ir más rápido", "Para explorar acciones que quizá sean mejores", "Para tener menos recompensa", "Para olvidar lo aprendido"]
  answer: 1
  explain: "Equilibra exploración y explotación."
- q: "¿Qué herramienta asociarías a redes neuronales profundas?"
  options: ["Weka", "PyTorch", "MLflow", "KNIME"]
  answer: 1
  explain: "PyTorch y TensorFlow son las bibliotecas de aprendizaje profundo más usadas."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud02-sistemas-aa/ud02-juego/): quiz, parejas y caza de errores.
