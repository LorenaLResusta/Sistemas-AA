---
title: "UD05 · Prácticas"
weight: 2
bookToc: true
---

# UD05 · Prácticas

{{< ra "RA5:a,b,c,d" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [5.1 Una red desde cero](#práctica-51--una-red-desde-cero) | Guiada | ●●○ | 2 | RA5: b |
| [5.2 La primera red en PyTorch](#práctica-52--la-primera-red-en-pytorch) | Guiada | ●●○ | 1,5 | RA5: b, c |
| [5.3 Una red convolucional para leer dígitos](#práctica-53--una-red-convolucional-para-leer-dígitos) | Guiada | ●●● | 2 | RA5: a, b |
| [5.4 Comparar con otros métodos](#práctica-54--comparar-con-otros-métodos) | Análisis | ●●○ | 1,5 | RA5: a, c |
| [5.5 Reconocer una red entrenada](#práctica-55--reconocer-una-red-entrenada) | Guiada | ●●● | 1 | RA5: d |
| [Tarea del proyecto · El lector de códigos de bici](#tarea-del-proyecto--el-lector-de-códigos-de-bici) | Proyecto | ●●● | 1 | RA5: a, b, c, d |
| **Total** | | | **9 h** | |

---

## Práctica 5.1 · Una red desde cero

{{< practica num="5.1" tipo="Guiada" duracion="2 h" nivel="2" ra="RA5: b" teo="5.2" entorno="JupyterLab · NumPy" entrega="cuadernos/p5_1-red-numpy.ipynb" >}}

{{< teoria "5.1" >}}

#### Objetivo

Entender cómo aprende una red neuronal programando el entrenamiento completo solo con NumPy.

#### Desarrollo

{{% steps %}}

1. **Una neurona.** Entrena una sola neurona con sigmoide (sin capa oculta) para el AND, el OR y el XOR. Comprueba que aprende los dos primeros y no el tercero. Dibuja la frontera de decisión.
2. **Capa oculta.** Descarga `red_xor.py`, ejecútalo y reproduce la evolución de la pérdida de la teoría. Dibuja la curva de pérdida por época.
3. **Comprobar el gradiente.** Para un peso de `W1`, calcula el gradiente numérico (cambia el peso en ±0,0001 y mira cuánto cambia la pérdida) y compáralo con el de la retropropagación.
4. **Tasa de aprendizaje.** Entrena con tasas 0,01, 0,1, 0,5, 1 y 5 y cinco semillas cada una. ¿Cuántas veces converge? ¿Cuántas se atasca?
5. **Neuronas.** Repite con 2, 4 y 16 neuronas ocultas. ¿Cambia la facilidad para converger?

{{% /steps %}}

#### Lista de comprobación

- [ ] Neurona sola con AND, OR y XOR.
- [ ] Curva de pérdida de la red con capa oculta.
- [ ] Gradiente numérico comparado.
- [ ] Tabla de convergencia por tasa y semilla.
- [ ] Efecto del número de neuronas.

---

## Práctica 5.2 · La primera red en PyTorch

{{< practica num="5.2" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA5: b, c" teo="5.2" entorno="JupyterLab · PyTorch" entrega="cuadernos/p5_2-pytorch.ipynb" >}}

{{< teoria "5.2" >}}

#### Objetivo

Aplicar PyTorch para entrenar una red con datos tabulares y compararla con un modelo clásico.

#### Desarrollo

{{% steps %}}

1. **XOR en PyTorch.** Reescribe la red de la práctica 5.1 con `nn.Sequential`, `nn.BCELoss` y `torch.optim.SGD`. Comprueba que `loss.backward()` calcula los mismos gradientes que tu código.
2. **Datos de demanda.** Con la tabla de la UD03, escala las variables con `StandardScaler` (ajustado solo con el entrenamiento) y conviértelas en tensores.
3. **Clasificador.** Entrena un perceptrón multicapa (dos capas ocultas de 32 neuronas con ReLU) para predecir la demanda alta. Usa la validación para decidir cuántas épocas entrenar (parada temprana).
4. **Comparar.** Compara su matriz de confusión con la del bosque aleatorio de la práctica 3.4 con el mismo umbral. ¿Merece la pena la red con estos datos?

{{% /steps %}}

#### Lista de comprobación

- [ ] XOR en PyTorch con gradientes comprobados.
- [ ] Datos escalados sin fuga.
- [ ] Red entrenada con parada temprana.
- [ ] Comparación con el bosque aleatorio.

---

## Práctica 5.3 · Una red convolucional para leer dígitos

{{< practica num="5.3" tipo="Guiada" duracion="2 h" nivel="3" ra="RA5: a, b" teo="5.3 5.4" entorno="JupyterLab · PyTorch" entrega="cuadernos/p5_3-cnn.ipynb" >}}

{{< teoria "5.3" >}}

#### Objetivo

Aplicar técnicas de aprendizaje profundo entrenando una red convolucional y evaluando variantes para elegir la adecuada.

#### Desarrollo

{{% steps %}}

1. **Datos.** Carga `load_digits` y dibuja 20 dígitos con su etiqueta. Divide en entrenamiento (75 %) y test (25 %) estratificando, y aparta un 15 % del entrenamiento como validación.
2. **Entrenar.** Usa la clase `LectorCNN` de `cnn_digitos.py` y dibuja la pérdida de entrenamiento y el acierto en validación por época.
3. **Tamaños.** Calcula a mano el tamaño de la salida de cada capa para una imagen de 8 × 8 y comprueba con `print` de las formas de los tensores.
4. **Variantes.** Prueba al menos tres variantes: sin la segunda convolución, con el doble de filtros y con `nn.Dropout(0.3)` antes de la última capa. Anota parámetros, acierto en validación y tiempo.
5. **Aumento de datos.** Desplaza al azar cada imagen un píxel en el entrenamiento (`torch.roll`). ¿Mejora la validación?
6. **Elegir y verificar.** Elige la mejor variante por validación y evalúala una sola vez en el test.

{{% /steps %}}

#### Lista de comprobación

- [ ] Dígitos dibujados y datos divididos en tres.
- [ ] Curvas de entrenamiento.
- [ ] Tamaños de cada capa calculados y comprobados.
- [ ] Tres variantes comparadas.
- [ ] Prueba de aumento de datos.
- [ ] Variante elegida y verificada en el test.

---

## Práctica 5.4 · Comparar con otros métodos

{{< practica num="5.4" tipo="Análisis" duracion="1,5 h" nivel="2" ra="RA5: a, c" teo="5.1 5.5" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p5_4-comparar.ipynb" >}}

{{< teoria "5.4" >}}

#### Objetivo

Comparar las redes neuronales con otros métodos de inteligencia artificial en el mismo problema.

#### Desarrollo

{{% steps %}}

1. **Tabla.** Reproduce la tabla de la teoría (logística, bosque, MLP, CNN) con la misma división y añade los 5 vecinos más cercanos.
2. **Menos datos.** Repite entrenando con solo el 10 % y el 30 % de los ejemplos. ¿Qué método aguanta mejor con pocos datos?
3. **Más difícil.** Añade ruido gaussiano a las imágenes de test y desplázalas un píxel. ¿Qué método pierde menos acierto?
4. **Reglas.** Intenta escribir a mano reglas para distinguir el 0 del 1 (por ejemplo, con los píxeles del centro). ¿Qué acierto consigues? ¿Cuánto tardarías en hacerlo para los diez dígitos?
5. **Conclusión.** Escribe en qué casos elegirías cada método.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tabla con cinco métodos.
- [ ] Prueba con pocos datos.
- [ ] Prueba con imágenes alteradas.
- [ ] Reglas a mano para 0 y 1.
- [ ] Conclusión razonada.

---

## Práctica 5.5 · Reconocer una red entrenada

{{< practica num="5.5" tipo="Guiada" duracion="1 h" nivel="3" ra="RA5: d" teo="5.6" entorno="JupyterLab · PyTorch" entrega="cuadernos/p5_5-reconocer.ipynb" >}}

{{< teoria "5.5" >}}

#### Objetivo

Reconocer qué ha aprendido una red de neuronas entrenada a partir de un conjunto de datos.

#### Desarrollo

{{% steps %}}

1. **Cargar.** Ejecuta `cnn_digitos.py` para obtener `lector.pt`. En un cuaderno nuevo, crea la arquitectura y carga los pesos con `torch.load("lector.pt", weights_only=True)`.
2. **Errores.** Muestra la matriz de confusión y dibuja los dígitos mal clasificados con la predicción y la confianza. ¿Los habrías leído tú bien?
3. **Filtros.** Dibuja los 16 filtros de la primera capa y los 16 mapas de activación de un dígito.
4. **Sensibilidad.** Tapa cada píxel de un dígito (ponlo a 0) y dibuja cuánto baja la probabilidad de la clase correcta. ¿En qué zonas se fija la red?
5. **Fuera de su terreno.** Pasa 20 imágenes de ruido y 5 letras dibujadas por ti en 8 × 8. Propón una regla para que el lector responda «no lo sé».

{{% /steps %}}

#### Lista de comprobación

- [ ] Red cargada sin ejecutar código ajeno.
- [ ] Errores dibujados con su confianza.
- [ ] Filtros y mapas de activación.
- [ ] Mapa de sensibilidad.
- [ ] Regla de «no lo sé» propuesta.

---

## Tarea del proyecto · El lector de códigos de bici

{{< practica etiqueta="Proyecto" num="UD05" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA5: a, b, c, d" teo="5.1 5.6" entorno="Python · PyTorch" entrega="proyecto/lector/" >}}

{{< teoria "5.P" >}}

#### Objetivo

Entregar a BiciTuria un lector de los cuatro dígitos del código de las bicis.

#### Desarrollo

{{% steps %}}

1. **Códigos.** Simula fotos de códigos uniendo en horizontal cuatro dígitos del test (una imagen de 8 × 32). Genera 200 códigos.
2. **Lector.** Crea `lector.py` que parta la imagen en cuatro, lea cada dígito con tu red y devuelva el código (por ejemplo, `B0115`) o «revisar» si algún dígito tiene una confianza menor que tu umbral.
3. **Evaluar.** Calcula qué porcentaje de códigos lee entero bien, cuántos manda a revisar y cuántos lee mal sin avisar. Explica por qué el acierto por código es menor que por dígito.
4. **Ficha.** Escribe `lector.md` con la arquitectura, los datos, el acierto, los límites (imágenes reales mucho más variadas) y la comparación con otros métodos.

{{% /steps %}}

#### Lista de comprobación

- [ ] 200 códigos simulados.
- [ ] `lector.py` con la opción «revisar».
- [ ] Aciertos, revisiones y errores silenciosos medidos.
- [ ] Ficha del lector.
