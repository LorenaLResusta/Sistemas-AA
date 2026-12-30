---
title: "UD05 · Teoría"
weight: 1
bookToc: true
---

# UD05 · Redes neuronales y aprendizaje profundo

## Resumen del tema

Cada bici de BiciTuria lleva pintado un código, como B0115, y los técnicos lo apuntan a mano en los partes. BiciTuria quiere leerlos automáticamente desde una foto. Para imágenes, la técnica más potente son las **redes neuronales**, y en especial las **convolucionales**. En esta unidad comparas el aprendizaje automático clásico con el **aprendizaje profundo**, programas una red desde cero para ver **cómo aprende**, entrenas con PyTorch una red convolucional que lee dígitos manuscritos, la comparas con otros métodos y reconoces qué ha aprendido una red ya entrenada.

{{< ra "RA5:a,b,c,d" >}}

> [!TIP]
> **Desde cero.** Una neurona artificial es una suma con pesos seguida de una función que decide cuánto «se activa». Sola no hace casi nada, pero miles de neuronas en capas pueden aprender a reconocer un 7 escrito a mano. Aprender es ajustar los pesos: se mira cuánto se equivoca la red, se calcula hacia dónde hay que mover cada peso para equivocarse menos y se mueve un poquito. Millones de veces.

### Objetivos de aprendizaje

- Evaluar los modelos neuronales para elegir el adecuado a cada problema.
- Aplicar técnicas de aprendizaje profundo para entrenar redes.
- Comparar las redes neuronales con otros métodos de IA.
- Reconocer qué ha aprendido una red entrenada con un conjunto de datos.

---

## 1. Aprendizaje automático frente a aprendizaje profundo

| | Aprendizaje automático clásico | **{{< g "aprendizaje_profundo" "Aprendizaje profundo" >}}** |
|---|---|---|
| Características | Las diseña una persona (lags, festivo, media24) | La red las aprende de los datos en bruto |
| Datos ideales | Tablas con decenas de columnas | Imágenes, audio, texto, series largas |
| Cantidad de datos | Funciona con cientos o miles de ejemplos | Necesita muchos ejemplos (o un modelo preentrenado) |
| Cálculo | Un portátil | A menudo GPU |
| Interpretabilidad | Árboles y modelos lineales se explican bien | Difícil de explicar |
| En BiciTuria | Predicción de la demanda (unidad 3) | Leer códigos en fotos, entender audios de quejas |

Con datos tabulares como los de la demanda, los bosques y el potenciado de árboles suelen igualar o superar a las redes, con menos esfuerzo. Las redes destacan cuando los datos son **percepción**: píxeles, sonidos, palabras.

{{< practicas "5.1" >}}

## 2. Cómo aprende una red neuronal

Una **neurona artificial** calcula una suma ponderada de sus entradas más un sesgo y le aplica una **{{< g "activacion" "función de activación" >}}**:

*salida = f(w₁·x₁ + w₂·x₂ + … + b)*

{{< ilustra id="ud05-descenso" alt="Descenso del gradiente: el error es un valle y la red está en una ladera. En cada paso baja un poco hacia el fondo. Si los pasos son demasiado grandes, salta de un lado a otro." pie="Cada paso baja un poco; con pasos demasiado grandes no llega." >}}

| Activación | Fórmula | Uso |
|---|---|---|
| ReLU | máx(0, z) | Capas ocultas: simple y rápida |
| Sigmoide | 1 / (1 + e⁻ᶻ) | Salida de clasificación binaria (probabilidad) |
| tanh | entre −1 y 1 | Capas ocultas en redes pequeñas |
| Softmax | reparte probabilidades entre clases | Salida de clasificación con varias clases |

Una **{{< g "red_neuronal" "red neuronal" >}}** organiza las neuronas en capas: entrada, una o varias capas ocultas y salida. Sin activaciones no lineales, una red de diez capas sería equivalente a una regresión lineal.

El entrenamiento repite cuatro pasos:

1. **Hacia delante**: con los pesos actuales, la red calcula su predicción.
2. **Pérdida**: se mide el error con una función (entropía cruzada para clasificar, error cuadrático para regresión).
3. **{{< g "retropropagacion" "Retropropagación" >}}**: se calcula, con la regla de la cadena, cuánto contribuye cada peso al error, desde la salida hacia atrás.
4. **{{< g "descenso_gradiente" "Descenso de gradiente" >}}**: se mueve cada peso un poco en sentido contrario a su gradiente. El tamaño del paso es la **tasa de aprendizaje**.

{{< animacion titulo="Un paso de entrenamiento" alto="250" >}}
nodos:
  - {id: x, x: 70, y: 110, t: "Entrada", forma: caja, w: 90, h: 44, c: 3}
  - {id: h, x: 220, y: 110, t: "Capa oculta", forma: caja, w: 110, h: 60, c: 1}
  - {id: o, x: 370, y: 110, t: "Salida", forma: caja, w: 90, h: 44, c: 1}
  - {id: l, x: 510, y: 110, t: "Pérdida", forma: caja, w: 90, h: 44, c: 2}
  - {id: m, x: 290, y: 220, t: "", forma: texto, w: 540, h: 20}
flechas:
  - {id: f1, de: x, a: h}
  - {id: f2, de: h, a: o}
  - {id: f3, de: o, a: l}
pasos:
  - texto: "**Hacia delante.** Los píxeles entran, cada capa multiplica por sus pesos y aplica la activación."
    mostrar: [x, h, o, f1, f2, m]
    viaje: [{de: x, a: o, t: "píxeles", c: 3}]
    cambiar: {m: "1. Predicción"}
  - texto: "**Pérdida.** Se compara la predicción con la etiqueta. La red dijo «1» con un 60 % y era un 7: pérdida alta."
    mostrar: [l, f3]
    resaltar: [l]
    cambiar: {m: "2. Medir el error"}
  - texto: "**Retropropagación.** El error viaja hacia atrás y cada peso recibe su gradiente: cuánto y en qué sentido empeora el error."
    viaje: [{de: l, a: h, t: "gradientes", c: 2}]
    cambiar: {m: "3. Repartir la culpa"}
  - texto: "**Descenso de gradiente.** Cada peso se mueve un paso pequeño en sentido contrario. Se repite con el siguiente lote de ejemplos."
    resaltar: [h, o]
    cambiar: {m: "4. Corregir los pesos"}
{{< /animacion >}}

Una red de una sola neurona no puede aprender el XOR (salida 1 si exactamente una entrada es 1), porque sus dos clases no se separan con una línea. Con una capa oculta de 4 neuronas, sí. Esta red está programada solo con NumPy ({{< descarga "recursos/red_xor.py" >}}):

```python
for epoca in range(5000):
    h = np.tanh(X @ W1 + b1)                                     # 1. hacia delante
    p = sigmoide(h @ W2 + b2)
    perdida = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))  # 2. pérdida
    dz2 = (p - y) / len(X)                                       # 3. retropropagación
    dW2, db2 = h.T @ dz2, dz2.sum(0)
    dh = dz2 @ W2.T * (1 - h ** 2)
    dW1, db1 = X.T @ dh, dh.sum(0)
    for P, G in ((W1, dW1), (b1, db1), (W2, dW2), (b2, db2)):    # 4. descenso de gradiente
        P -= 0.5 * G
```

La pérdida baja de 0,67 a 0,12 en 100 épocas y a 0,0009 en 5 000, y las salidas acaban en 0,000 · 0,999 · 0,999 · 0,002. Con otra semilla y una tasa de aprendizaje de 1,0, la misma red se queda atascada en una pérdida de 0,35 dando 0,5 en dos de los casos: ha caído en un **mínimo local**. Entrenar redes tiene algo de prueba y error.

### Sobreajuste y regularización

Las redes tienen muchos parámetros y pueden memorizar. Las defensas habituales son: separar validación y vigilarla (**parada temprana**), **regularización L2** (penalizar pesos grandes), **dropout** (apagar neuronas al azar durante el entrenamiento) y **aumento de datos** (girar o desplazar un poco las imágenes).

{{< ilustra id="ud05-epocas" alt="Error según las épocas. El de entrenamiento baja siempre. El de validación baja y a partir de un punto vuelve a subir: ahí empieza el sobreajuste y ahí conviene parar." pie="Donde la línea naranja empieza a subir, la red ya está memorizando." >}}

{{< practicas "5.2" >}}

## 3. Redes convolucionales

Una red normal trata cada píxel por separado: si el 7 se desplaza un píxel, para ella es otra imagen. Una **{{< g "cnn" "red convolucional" >}}** (CNN) usa **filtros** pequeños (por ejemplo, de 3 × 3) que recorren la imagen buscando un patrón (un borde, una esquina) en cualquier posición. Se apilan:

- **Capas de convolución**: cada filtro produce un mapa que dice dónde aparece su patrón.
- **Capas de agrupación** (*pooling*): reducen el tamaño quedándose con el valor máximo de cada zona, lo que da tolerancia a pequeños desplazamientos.
- **Capas densas finales**: combinan los patrones encontrados para decidir la clase.

{{< ilustra id="ud05-cnn" alt="Red convolucional: de la foto, los primeros filtros sacan bordes, los siguientes formas como círculos, los siguientes partes como ruedas, y al final se decide que es una bici." pie="De los bordes a las formas y de las formas al objeto." >}}

Las primeras capas aprenden bordes; las siguientes, trazos y curvas; las últimas, formas completas.

```python
import torch.nn as nn
class LectorCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.extractor = nn.Sequential(
            nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),    # 8×8 → 16 mapas de 4×4
            nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2))   # → 32 mapas de 2×2
        self.clasificador = nn.Sequential(
            nn.Flatten(), nn.Linear(32 * 2 * 2, 64), nn.ReLU(), nn.Linear(64, 10))
    def forward(self, x):
        return self.clasificador(self.extractor(x))
```

Para entrenar se usan los 1 797 dígitos manuscritos de 8 × 8 píxeles que trae scikit-learn (`load_digits`), un 75 % para entrenar y un 25 % para probar. Con el optimizador **Adam**, lotes de 64 y 30 épocas, el entrenamiento tarda unos segundos en un portátil sin GPU:

| Época | Acierto en test |
|---|---|
| 10 | 91,6 % |
| 20 | 96,4 % |
| 30 | **97,8 %** (440 de 450) |

La red tiene 13 706 parámetros. El script completo está en {{< descarga "recursos/cnn_digitos.py" >}}.

{{< practicas "5.3" >}}

## 4. Elegir el modelo neuronal

| Tipo de red | Datos | Ejemplo |
|---|---|---|
| Perceptrón multicapa (MLP) | Tablas, vectores | Demanda, riesgo |
| Convolucional (CNN) | Imágenes, también audio como espectrograma | Leer códigos, detectar daños en bicis |
| Recurrente (LSTM, GRU) | Secuencias y series | Series de sensores |
| Transformer | Texto, y cada vez más imagen y audio | Clasificar quejas, asistentes |
| Autocodificador | Cualquiera, sin etiquetas | Reducir dimensión, anomalías |

Antes de entrenar desde cero conviene buscar un **modelo preentrenado** y ajustarlo a la tarea (*transfer learning*): necesita muchos menos datos y cálculo.

{{< practicas "5.4" >}}

## 5. Comparar con otros métodos

Con los mismos dígitos y la misma división:

| Método | Acierto en test | Entrenamiento | Se explica |
|---|---|---|---|
| Regresión logística (píxeles como 64 columnas) | 96,9 % | 0,1 s | Bastante (un peso por píxel y clase) |
| Bosque aleatorio (300 árboles) | 98,4 % | 0,8 s | Importancia de los píxeles |
| Perceptrón multicapa (64 neuronas) | 97,3 % | 1,2 s | Poco |
| Red convolucional | 97,8 % | unos 4 s | Poco (se pueden ver los filtros) |

Con imágenes tan pequeñas y limpias, el bosque aleatorio gana. Las CNN se imponen cuando las imágenes son grandes y variadas (fotos reales de bicis con luz, ángulos y suciedad distintos), porque reconocen el patrón esté donde esté y aprenden sus propias características. Y frente a la IA sin aprendizaje (reglas, búsqueda), las redes no necesitan que nadie escriba cómo es un 7, pero sí miles de ejemplos etiquetados, y no explican sus decisiones.

{{< practicas "5.5" >}}

## 6. Reconocer una red entrenada

Una red guardada (`torch.save(red.state_dict(), "lector.pt")`) son solo sus pesos. Para usarla hay que volver a crear la misma arquitectura y cargarlos. Para entender qué ha aprendido:

- **Pruebas con ejemplos**: pasarle dígitos nuevos y ver su confianza (`softmax` de la salida).
- **Matriz de confusión**: los 10 fallos se reparten entre varias parejas parecidas, como un 8 que lee como 1.
- **Filtros de la primera capa**: dibujar sus 16 filtros de 3 × 3 muestra patrones simples de claro y oscuro, parecidos a detectores de bordes.
- **Mapas de activación**: qué zonas de la imagen activan cada filtro.
- **Sensibilidad**: tapar partes de la imagen y ver cuánto cambia la predicción revela en qué píxeles se fija.
- **Fuera de su terreno**: una imagen de ruido o una letra también reciben un dígito. De 20 imágenes de ruido aleatorio, 3 recibieron una confianza de más del 80 % y una, del 98 %. La red no sabe decir «esto no es un número».

Se cargan solo pesos de origen propio y, con versiones recientes de PyTorch, con `torch.load(..., weights_only=True)`, que no ejecuta código.

{{< practicas "5.6" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Cuándo suele merecer la pena el aprendizaje profundo frente a un bosque aleatorio?"
  options: ["Con tablas pequeñas", "Con imágenes, audio o texto en bruto y muchos datos", "Siempre", "Nunca"]
  answer: 1
  explain: "Con datos tabulares los árboles suelen igualar o ganar con menos esfuerzo."
- q: "¿Qué hace la retropropagación?"
  options: ["Predice la salida", "Calcula el gradiente del error respecto a cada peso, de la salida hacia atrás", "Elige la arquitectura", "Normaliza los datos"]
  answer: 1
  explain: "Después el descenso de gradiente usa esos gradientes para mover los pesos."
- q: "¿Por qué una neurona sola no aprende el XOR?"
  options: ["Porque es lenta", "Porque sus clases no se separan con una línea", "Porque faltan datos", "Porque usa tanh"]
  answer: 1
  explain: "Hace falta al menos una capa oculta."
- q: "¿Qué ventaja da la convolución en imágenes?"
  options: ["Usa menos memoria siempre", "Detecta un patrón en cualquier posición de la imagen", "No necesita entrenamiento", "Funciona sin etiquetas"]
  answer: 1
  explain: "Los mismos filtros recorren toda la imagen."
- q: "Con dígitos de 8×8 el bosque aleatorio acierta un 98,4 % y la CNN un 97,8 %. ¿Qué concluyes?"
  options: ["Las CNN no sirven", "Con imágenes pequeñas y limpias un método clásico basta; las CNN destacan con imágenes grandes y variadas", "Hay un error", "Hay que usar más épocas siempre"]
  answer: 1
  explain: "El mejor modelo depende de los datos del problema."
- q: "Le pasas a la red una imagen de ruido y dice «4» con un 90 %. ¿Qué indica?"
  options: ["Que la imagen era un 4", "Que la red no sabe reconocer lo que está fuera de su terreno", "Que está bien entrenada", "Que hay que bajar la tasa de aprendizaje"]
  answer: 1
  explain: "Siempre elige uno de los diez dígitos; hay que añadir controles."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud05-redes-neuronales/ud05-juego/): quiz, parejas y caza de errores.
