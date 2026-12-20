---
title: "UD02 · Prácticas"
weight: 2
bookToc: true
---

# UD02 · Prácticas

{{< ra "RA2:a,b,c,d,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [2.1 Un árbol que aprende reglas](#práctica-21--un-árbol-que-aprende-reglas) | Guiada | ●○○ | 1,5 | RA2: a, c |
| [2.2 Razonar por casos](#práctica-22--razonar-por-casos) | Guiada | ●●○ | 1,5 | RA2: c, e |
| [2.3 Un agente que aprende por refuerzo](#práctica-23--un-agente-que-aprende-por-refuerzo) | Guiada | ●●● | 2 | RA2: b, c, d |
| [2.4 Comparar tipos y técnicas](#práctica-24--comparar-tipos-y-técnicas) | Análisis | ●●○ | 1 | RA2: b, d |
| [2.5 Herramientas y plataformas](#práctica-25--herramientas-y-plataformas) | Investigación | ●○○ | 1 | RA2: e |
| [Tarea del proyecto · El catálogo de técnicas](#tarea-del-proyecto--el-catálogo-de-técnicas) | Proyecto | ●●○ | 1 | RA2: a, b, c, d, e |
| **Total** | | | **8 h** | |

---

## Práctica 2.1 · Un árbol que aprende reglas

{{< practica num="2.1" tipo="Guiada" duracion="1,5 h" nivel="1" ra="RA2: a, c" teo="2.1 2.4" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p2_1-arbol.ipynb" >}}

{{< teoria "2.1" >}}

#### Objetivo

Identificar los principios del aprendizaje automático (datos, patrones, decisiones) induciendo reglas con un árbol de decisión.

#### Desarrollo

{{% steps %}}

1. **Tabla de días.** A partir de `viajes.csv` y `tiempo.json`, construye una tabla con una fila por día: viajes, temperatura media, lluvia total, si es fin de semana y si es agosto.
2. **Etiqueta.** Crea la etiqueta `tipo`: «normal» si hubo 230 viajes o más y «flojo» si no. ¿Qué proporción hay de cada una?
3. **T, P y E.** Escribe la tarea, la medida de rendimiento y la experiencia de este problema según la definición de Mitchell.
4. **Inducir.** Entrena un `DecisionTreeClassifier(max_depth=2)` con enero-septiembre e imprime las reglas con `export_text`. Compara con las de la teoría.
5. **Decidir.** Calcula la exactitud en octubre-diciembre y lista los días mal clasificados. ¿Qué tienen en común? Mira si son festivos.
6. **Más profundo.** Repite con profundidad 4 y 10. ¿Mejoran las reglas en el test o solo en el entrenamiento?

{{% /steps %}}

#### Lista de comprobación

- [ ] Tabla de días construida.
- [ ] Etiqueta y proporciones.
- [ ] T, P y E del problema.
- [ ] Reglas inducidas y comparadas.
- [ ] Errores del test analizados.
- [ ] Efecto de la profundidad.

---

## Práctica 2.2 · Razonar por casos

{{< practica num="2.2" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA2: c, e" teo="2.4" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p2_2-casos.ipynb" >}}

{{< teoria "2.2" >}}

#### Objetivo

Determinar cómo funciona el razonamiento basado en casos y qué herramientas lo implementan.

#### Desarrollo

{{% steps %}}

1. **Sin escalar.** Con la tabla de días de la práctica 2.1, entrena `KNeighborsRegressor(5)` sin escalar las variables y calcula el error en octubre-diciembre.
2. **Escalando.** Repite con `make_pipeline(StandardScaler(), KNeighborsRegressor(5))`. Explica la diferencia.
3. **Explicar.** Para un sábado de 22 °C sin lluvia, muestra los cinco días en los que se basa la predicción con `kneighbors`. ¿Te fiarías de esa predicción?
4. **Elegir k.** Prueba k = 1, 3, 5, 10, 20 y 50 y dibuja el error en validación (octubre). ¿Qué pasa con k = 1? ¿Y con k = 50?
5. **Comparar.** Compara el error con dos líneas base: la media de todos los días y la media de los días con el mismo valor de fin de semana.

{{% /steps %}}

#### Lista de comprobación

- [ ] Error sin escalar y escalando.
- [ ] Cinco casos vecinos mostrados y valorados.
- [ ] Curva de error según k.
- [ ] Comparación con dos líneas base.

---

## Práctica 2.3 · Un agente que aprende por refuerzo

{{< practica num="2.3" tipo="Guiada" duracion="2 h" nivel="3" ra="RA2: b, c, d" teo="2.5" entorno="JupyterLab · NumPy" entrega="cuadernos/p2_3-refuerzo.ipynb" >}}

{{< teoria "2.3" >}}

#### Objetivo

Determinar las diferencias del aprendizaje por refuerzo programando un agente con Q-learning.

#### Desarrollo

{{% steps %}}

1. **Entorno.** Descarga `refuerzo.py` y explica el estado, las acciones, la dinámica y la recompensa.
2. **Entrenar.** Ejecuta el entrenamiento y muestra la tabla Q como un mapa de calor (estados en filas y acciones en columnas). Comprueba la política aprendida.
3. **Parámetros.** Repite con ε = 0 (sin exploración), ε = 0,5, γ = 0 (solo importa ahora) y γ = 0,99. Para cada caso, anota la política y su recompensa media.
4. **Cambiar el problema.** Sube el coste de la furgoneta a −6. ¿Cambia la política? ¿Por qué?
5. **Curva de aprendizaje.** Evalúa la política cada 100 episodios y dibuja cómo mejora la recompensa media.
6. **Diferencias.** Escribe qué tiene este aprendizaje de distinto respecto al de las prácticas 2.1 y 2.2: de dónde salen los datos, qué señal recibe y cuándo.

{{% /steps %}}

#### Lista de comprobación

- [ ] Entorno explicado.
- [ ] Tabla Q en mapa de calor y política.
- [ ] Cuatro combinaciones de parámetros comparadas.
- [ ] Efecto del coste de la furgoneta.
- [ ] Curva de aprendizaje.
- [ ] Diferencias con el supervisado explicadas.

---

## Práctica 2.4 · Comparar tipos y técnicas

{{< practica num="2.4" tipo="Análisis" duracion="1 h" nivel="2" ra="RA2: b, d" teo="2.2 2.3" entorno="Markdown" entrega="informes/p2_4-tipos.md" >}}

{{< teoria "2.4" >}}

#### Objetivo

Determinar los tipos y usos del aprendizaje automático y encontrar sus diferencias.

#### Desarrollo

{{% steps %}}

1. **Problemas.** Para cada uno de estos problemas, indica el tipo de aprendizaje y la familia de algoritmos: predecir la nota de un examen, agrupar clientes, detectar transacciones fraudulentas sin ejemplos de fraude, un robot que aprende a andar, decidir si un correo es spam, resumir 300 variables de sensores en 5.
2. **Etiquetas.** Para los supervisados, ¿quién pondría las etiquetas y cuánto costaría?
3. **Cambiar de tipo.** Elige un problema y explica cómo se resolvería con otro tipo de aprendizaje (por ejemplo, el fraude con etiquetas o sin ellas).
4. **Tabla.** Haz una tabla propia con las diferencias entre los tres tipos con un ejemplo de BiciTuria para cada uno.

{{% /steps %}}

#### Lista de comprobación

- [ ] Seis problemas clasificados.
- [ ] Coste de las etiquetas.
- [ ] Un problema resuelto con dos tipos.
- [ ] Tabla de diferencias con ejemplos.

---

## Práctica 2.5 · Herramientas y plataformas

{{< practica num="2.5" tipo="Investigación" duracion="1 h" nivel="1" ra="RA2: e" teo="2.6" entorno="Navegador · Python" entrega="informes/p2_5-herramientas.md" >}}

{{< teoria "2.5" >}}

#### Objetivo

Asociar técnicas y herramientas a cada tipo de aprendizaje automático.

#### Desarrollo

{{% steps %}}

1. **Fichas.** Elige cuatro herramientas de la tabla de la teoría de tipos distintos (una biblioteca, una aplicación visual, una de AutoML y una plataforma en la nube). Para cada una anota: licencia, coste, tipos de aprendizaje que cubre, lenguaje y para qué perfil está pensada.
2. **Probar una visual.** Instala Orange (`uv add orange3`) y reproduce con sus bloques el árbol de la práctica 2.1. Compara el esfuerzo con hacerlo en Python.
3. **Asociar.** Haz una matriz de herramientas frente a tipos (supervisado, no supervisado, refuerzo, profundo) y marca cuáles cubre cada una.
4. **Recomendación.** ¿Qué herramientas recomendarías a BiciTuria para empezar y por qué?

{{% /steps %}}

#### Lista de comprobación

- [ ] Cuatro fichas de herramientas.
- [ ] Árbol reproducido en una herramienta visual.
- [ ] Matriz de herramientas y tipos.
- [ ] Recomendación razonada.

---

## Tarea del proyecto · El catálogo de técnicas

{{< practica etiqueta="Proyecto" num="UD02" tipo="Proyecto" duracion="1 h" nivel="2" ra="RA2: a, b, c, d, e" teo="2.1 2.6" entorno="Markdown" entrega="informes/catalogo-tecnicas.md" >}}

{{< teoria "2.P" >}}

#### Objetivo

Preparar el catálogo de técnicas que usará BiciTuria en el resto del módulo.

#### Desarrollo

{{% steps %}}

1. **Problemas.** Toma los cuatro problemas de tu ficha de la UD01 y añade dos más: zonas de reparto y días raros.
2. **Catálogo.** Para cada uno indica tipo de aprendizaje, familia, dos técnicas candidatas, herramienta, datos necesarios y métrica.
3. **Experimentos.** Resume en una tabla los resultados de tus prácticas 2.1, 2.2 y 2.3 frente a sus líneas base.

{{% /steps %}}

#### Lista de comprobación

- [ ] Seis problemas en el catálogo.
- [ ] Técnicas, herramienta, datos y métrica para cada uno.
- [ ] Tabla de resultados frente a líneas base.
