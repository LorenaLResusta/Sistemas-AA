---
title: "UD04 · Teoría"
weight: 1
bookToc: true
---

# UD04 · Aprendizaje no supervisado

## Resumen del tema

BiciTuria tiene cuatro furgonetas y 60 estaciones. ¿Qué estaciones atiende cada una? Nadie ha etiquetado las zonas: hay que **descubrirlas**. Tampoco nadie ha marcado qué días fueron raros. En esta unidad caracterizas los problemas que resuelve el **aprendizaje no supervisado** (agrupar, reducir dimensiones y detectar anomalías), aplicas sus algoritmos principales (k-medias, jerárquico, DBSCAN, PCA e Isolation Forest) y aprendes a validarlos y optimizarlos aunque no haya una respuesta correcta con la que comparar.

{{< ra "RA4:a,b,c,d" >}}

> [!TIP]
> **Desde cero.** Si vuelcas una caja de piezas de Lego sobre la mesa, puedes separarlas por color, por tamaño o por forma sin que nadie te diga cómo. Cada criterio da grupos distintos y todos son «correctos». El aprendizaje no supervisado funciona así: encuentra estructura, pero eres tú quien decide qué criterio sirve para el problema.

### Objetivos de aprendizaje

- Caracterizar los tipos de problemas que resuelve el aprendizaje no supervisado.
- Caracterizar las técnicas que los resuelven.
- Aplicar algoritmos de aprendizaje no supervisado.
- Optimizar un modelo no supervisado validándolo con datos de prueba.

---

## 1. Problemas sin etiquetas

| Problema | Pregunta | Ejemplo en BiciTuria | Técnicas |
|---|---|---|---|
| **Agrupamiento** | ¿Qué datos se parecen? | Zonas de reparto, perfiles de usuarios | k-medias, jerárquico, DBSCAN, mezclas gaussianas |
| **Reducción de dimensión** | ¿Cómo resumir muchas variables en pocas? | Resumir las 24 horas de un día en 1 o 2 números | PCA, t-SNE, autocodificadores |
| **Detección de anomalías** | ¿Qué es raro? | Días festivos, sensores rotos, viajes imposibles | Isolation Forest, LOF, distancia a los grupos |
| **Asociación** | ¿Qué aparece junto? | Estaciones que se usan en el mismo viaje | Apriori, reglas de asociación |

Sin etiquetas no hay un «acierto» que medir. Por eso el resultado de un modelo no supervisado se valora con **medidas internas** (lo compactos y separados que son los grupos), con su **estabilidad** (si sale lo mismo con otros datos) y, sobre todo, con su **utilidad**: si las zonas sirven para repartir el trabajo de las furgonetas.

{{< ilustra id="ud05-grupos" alt="Los mismos puntos antes y después. Antes no llevan etiqueta. Después el algoritmo ha encontrado tres grupos, pero el nombre de cada grupo lo pone una persona." pie="El algoritmo hace los grupos; el nombre lo pone una persona." >}}

{{< practicas "4.1" >}}

## 2. k-medias: zonas de reparto

**{{< g "kmeans" "k-medias" >}}** reparte los datos en *k* grupos:

1. Coloca *k* centros al azar.
2. Asigna cada punto al centro más cercano.
3. Mueve cada centro a la media de sus puntos.
4. Repite 2 y 3 hasta que los centros no se muevan.

{{< ilustra id="ud04-kmedias" alt="k-medias en tres pasos. Uno, se ponen centros al azar. Dos, cada punto se va con el centro más cercano. Tres, el centro se mueve a la media de sus puntos. Se repite hasta que no cambia nada." pie="Asignar y mover, asignar y mover, hasta que nada cambia." >}}

{{< animacion titulo="Cómo trabaja k-medias" alto="260" >}}
nodos:
  - {id: p1, x: 90, y: 70, t: "", forma: circulo, r: 9, c: 3}
  - {id: p2, x: 130, y: 110, t: "", forma: circulo, r: 9, c: 3}
  - {id: p3, x: 80, y: 140, t: "", forma: circulo, r: 9, c: 3}
  - {id: p4, x: 400, y: 80, t: "", forma: circulo, r: 9, c: 3}
  - {id: p5, x: 450, y: 130, t: "", forma: circulo, r: 9, c: 3}
  - {id: p6, x: 410, y: 160, t: "", forma: circulo, r: 9, c: 3}
  - {id: p7, x: 250, y: 120, t: "", forma: circulo, r: 9, c: 3}
  - {id: ca, x: 230, y: 60, t: "A", forma: circulo, r: 16, c: 1}
  - {id: cb, x: 300, y: 180, t: "B", forma: circulo, r: 16, c: 2}
  - {id: m, x: 270, y: 235, t: "", forma: texto, w: 520, h: 20}
pasos:
  - texto: "Siete estaciones en el mapa. Queremos dos zonas."
    mostrar: [p1, p2, p3, p4, p5, p6, p7, m]
    cambiar: {m: "Datos sin etiquetas"}
  - texto: "Se colocan dos centros, A y B, en posiciones al azar."
    mostrar: [ca, cb]
    cambiar: {m: "1. Centros iniciales"}
  - texto: "Cada estación se asigna al centro más cercano. Las de la izquierda y la del medio quedan con A; las de la derecha, con B."
    resaltar: [p1, p2, p3, p7]
    cambiar: {m: "2. Asignar al centro más cercano"}
  - texto: "Cada centro se mueve a la media de sus estaciones."
    mover: {ca: [138, 110], cb: [420, 123]}
    cambiar: {m: "3. Mover los centros"}
  - texto: "Se reasigna. Ya nadie cambia de grupo y los centros no se mueven: el algoritmo ha terminado. La estación del medio queda en la zona A porque está algo más cerca."
    resaltar: [p1, p2, p3, p7]
    cambiar: {m: "4. Convergencia"}
{{< /animacion >}}

Con las coordenadas de las 60 estaciones, pasadas a kilómetros para que las distancias tengan sentido:

```python
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
e = pd.read_csv("datos/estaciones.csv")
XY = np.c_[(e.lat - e.lat.mean()) * 111, (e.lon - e.lon.mean()) * 85.4]   # km norte-sur y este-oeste
for k in range(2, 8):
    km = KMeans(k, n_init=10, random_state=0).fit(XY)
    print(k, round(km.inertia_, 1), round(silhouette_score(XY, km.labels_), 3))
```

| k | Inercia (suma de distancias²) | **{{< g "silueta" "Silueta" >}}** |
|---|---|---|
| 2 | 212,2 | 0,417 |
| 3 | 127,9 | 0,421 |
| 4 | 90,7 | 0,436 |
| 5 | 68,6 | 0,419 |
| 6 | 52,2 | 0,452 |
| 7 | 40,7 | 0,479 |

La inercia siempre baja al aumentar *k* (con 60 grupos sería cero), así que se busca el **codo**, donde deja de bajar tanto. La silueta mide de −1 a 1 lo bien separado que está cada punto. Aquí ninguna de las dos marca un *k* claro, y el número lo fija el negocio: **cuatro furgonetas, cuatro zonas**. Con *k* = 4 salen grupos de 19, 12, 21 y 8 estaciones. Los barrios quedan casi siempre enteros en una zona, aunque nadie le ha dicho al algoritmo qué barrio es cada estación.

k-medias tiene límites: hay que dar *k*, supone grupos redondos y de tamaño parecido, depende de dónde empiecen los centros (por eso `n_init=10` lo repite diez veces) y es sensible a la escala de las variables.

{{< practicas "4.2" >}}

## 3. Agrupamiento jerárquico y DBSCAN

El **agrupamiento jerárquico aglomerativo** empieza con cada punto en su grupo y va uniendo los dos grupos más cercanos hasta que solo queda uno. El resultado es un árbol (**dendrograma**) que se corta a la altura que se quiera. Es útil para ver la estructura a distintas escalas: barrios, distritos, ciudad.

**{{< g "dbscan" "DBSCAN" >}}** agrupa por **densidad**: un grupo es una zona con al menos `min_samples` puntos a menos de `eps` de distancia entre sí. Los puntos aislados quedan como **ruido** (etiqueta −1). No hay que dar el número de grupos y encuentra formas irregulares, pero hay que elegir bien `eps`:

| `eps` (km) | Grupos | Estaciones como ruido |
|---|---|---|
| 0,5 | 6 | 27 |
| 0,8 | 7 | 3 |
| 1,0 | 6 | 0 |

Con `eps = 1,0` aparece una estructura muy clara: un gran grupo de 35 estaciones en el centro (siete barrios unidos) y cinco barrios periféricos de 5 estaciones cada uno (Algirós, Benimaclet, Cabanyal, Natzaret y Patraix). Es un resultado distinto al de k-medias e igual de válido: dice que el centro es una mancha continua y que la periferia son islas.

{{< practicas "4.3" >}}

## 4. Reducir la dimensión con PCA

Cada día de BiciTuria se puede describir con 24 números: los viajes de cada hora. El **{{< g "pca" "análisis de componentes principales" >}}** busca nuevas variables, combinaciones de las originales, que concentren la mayor parte de la variación:

```python
from sklearn.decomposition import PCA
dias = v.assign(dia=v.inicio.dt.date, h=v.inicio.dt.hour).pivot_table(
    index="dia", columns="h", values="id", aggfunc="count", fill_value=0)     # 365 días × 24 horas
pca = PCA(5).fit(dias)
pca.explained_variance_ratio_      # 0,508 · 0,056 · 0,050 · 0,044 · 0,039
```

{{< ilustra id="ud04-pca" alt="Nube de puntos alargada. El primer componente es la dirección en la que los puntos más se separan; el segundo, perpendicular, apenas aporta. Guardando solo el primero se pierde poco." pie="La flecha larga guarda casi toda la información." >}}

La primera componente recoge el **50,8 %** de la variación y su correlación con el total de viajes del día es de 0,995: es el **volumen del día**. Sus pesos siguen la forma de la demanda, con máximos a las 8 y a las 19. Las demás componentes explican un 5 % cada una y son prácticamente ruido. Conclusión: en estos datos los días se diferencian en **cuánta** gente viaja, no en **cuándo**. Con un solo número se resume casi todo lo que distingue a un día de otro.

PCA sirve para visualizar datos de muchas dimensiones en 2D, para quitar ruido y para reducir las variables antes de entrenar otro modelo. Hay que **escalar** antes las variables si tienen unidades distintas.

{{< practicas "4.4" >}}

## 5. Detectar anomalías

**{{< g "isolation_forest" "Isolation Forest" >}}** corta los datos con divisiones al azar y mide cuántos cortes hacen falta para aislar cada punto: los raros se aíslan enseguida. **LOF** (*Local Outlier Factor*) compara la densidad de cada punto con la de sus vecinos.

Aplicados directamente a una tabla de días (viajes, kilómetros, duración, temperatura, lluvia, fin de semana y agosto), marcan sobre todo días de agosto y algún día de lluvia: lo «raro» para el algoritmo es lo que se aleja de la mayoría, y agosto es distinto pero no es un error.

Funciona mucho mejor detectar anomalías en el **residuo**: primero se quita lo que ya se sabe explicar y luego se busca lo que sobra. Si se divide cada día entre la mediana de los días de su mismo tipo (laborable o fin de semana, agosto o no):

```python
dias["esperado"] = dias.groupby(["finde", "agosto"]).viajes.transform("median")
dias["ratio"] = dias.viajes / dias.esperado
dias.nsmallest(5, "ratio")
```

| Día | Viajes | Esperados | Ratio | ¿Qué pasó? |
|---|---|---|---|---|
| 19 de marzo | 82 | 291 | 0,28 | San José, festivo local (Fallas) |
| 25 de diciembre | 82 | 291 | 0,28 | Navidad |
| 9 de octubre | 106 | 291 | 0,36 | Día de la Comunitat Valenciana |
| 1 de mayo | 136 | 291 | 0,47 | Día del Trabajo |
| 22 de noviembre | 112 | 218 | 0,51 | Domingo con 27,5 mm de lluvia |

Sin decirle cuáles son festivos, el método los encuentra todos. Esos días se pueden etiquetar después y convertirse en una variable para el modelo supervisado de la unidad 3.

{{< practicas "4.5" >}}

## 6. Validar y optimizar un modelo no supervisado

Aunque no haya etiquetas, un modelo no supervisado se valida:

- **Medidas internas**: silueta, inercia, índice de Davies-Bouldin. Sirven para comparar configuraciones, no para decir si el resultado es útil.
- **Estabilidad**: se entrena con una parte de los datos (por ejemplo, enero-septiembre) y se aplica a **datos de prueba** (octubre-diciembre). Si los grupos o las anomalías cambian por completo, el modelo no es fiable.
- **Validación externa**, cuando hay alguna etiqueta parcial: ¿coinciden las zonas con los barrios? ¿Encuentra el detector los festivos conocidos?
- **Utilidad**: ¿cada furgoneta puede atender su zona en una mañana? ¿Las anomalías detectadas son útiles para el equipo?

Para **optimizar** se ajustan los hiperparámetros (*k*, `eps`, `contamination`), las variables (qué se mide y cómo se escala) y la preparación (residuos en vez de valores en bruto). Las fases son las mismas que en el supervisado, sin la etiqueta: preparar los datos, elegir el algoritmo, ajustarlo, validarlo con datos de prueba e implementarlo.

Las **herramientas** son las mismas: scikit-learn para todo lo visto aquí, PyOD para detección de anomalías avanzada, Spark MLlib para grandes volúmenes y plataformas como KNIME u Orange para explorar grupos de forma visual.

> [!TIP]
> **Ponles nombre a los grupos.** Si no encuentras un nombre claro, como «estaciones de oficina», quizá el grupo no significa nada.

{{< practicas "4.6" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué problema no supervisado es agrupar las estaciones en zonas?"
  options: ["Reducción de dimensión", "Agrupamiento", "Anomalías", "Regresión"]
  answer: 1
  explain: "Se reúnen datos parecidos sin etiquetas previas."
- q: "¿Por qué la inercia no sirve sola para elegir k?"
  options: ["Porque siempre baja al aumentar k", "Porque es negativa", "Porque no se puede calcular", "Porque depende de la semilla"]
  answer: 0
  explain: "Con tantos grupos como puntos sería cero; se busca el codo."
- q: "¿Qué ventaja tiene DBSCAN frente a k-medias?"
  options: ["Es más rápido siempre", "No hay que dar el número de grupos y marca los puntos aislados como ruido", "No tiene hiperparámetros", "Solo funciona con dos variables"]
  answer: 1
  explain: "A cambio, hay que elegir bien eps y min_samples."
- q: "La primera componente de PCA de los días explica el 50,8 % y está muy correlada con el total de viajes. ¿Qué significa?"
  options: ["Que PCA falla", "Que los días se diferencian sobre todo en cuánta gente viaja", "Que hay 24 grupos", "Que la hora no importa nunca"]
  answer: 1
  explain: "La forma del día es casi igual; cambia el volumen."
- q: "¿Por qué funciona mejor buscar anomalías en el residuo?"
  options: ["Porque hay menos datos", "Porque se quita antes lo que ya se sabe explicar, como agosto o los fines de semana", "Porque Isolation Forest no funciona", "Porque es más rápido"]
  answer: 1
  explain: "Así lo raro de verdad (los festivos) destaca."
- q: "¿Cómo se valida un agrupamiento sin etiquetas?"
  options: ["No se puede", "Con medidas internas, estabilidad con datos de prueba y utilidad para el problema", "Con la exactitud", "Con la matriz de confusión"]
  answer: 1
  explain: "Y con validación externa si hay alguna etiqueta parcial."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud04-no-supervisado/ud04-juego/): quiz, parejas y caza de errores.
