---
title: "UD04 · Prácticas"
weight: 2
bookToc: true
---

# UD04 · Prácticas

{{< ra "RA4:a,b,c,d" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [4.1 Zonas de reparto con k-medias](#práctica-41--zonas-de-reparto-con-k-medias) | Guiada | ●●○ | 2 | RA4: a, b, c |
| [4.2 Jerárquico y DBSCAN](#práctica-42--jerárquico-y-dbscan) | Guiada | ●●○ | 1,5 | RA4: b, c |
| [4.3 Reducir la dimensión con PCA](#práctica-43--reducir-la-dimensión-con-pca) | Guiada | ●●○ | 1,5 | RA4: b, c |
| [4.4 Días raros](#práctica-44--días-raros) | Guiada | ●●● | 1,5 | RA4: c |
| [4.5 Validar y optimizar sin etiquetas](#práctica-45--validar-y-optimizar-sin-etiquetas) | Guiada | ●●● | 1,5 | RA4: d |
| [Tarea del proyecto · Zonas de reparto y días raros](#tarea-del-proyecto--zonas-de-reparto-y-días-raros) | Proyecto | ●●● | 1 | RA4: a, b, c, d |
| **Total** | | | **9 h** | |

---

## Práctica 4.1 · Zonas de reparto con k-medias

{{< practica num="4.1" tipo="Guiada" duracion="2 h" nivel="2" ra="RA4: a, b, c" teo="4.1 4.2" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p4_1-kmedias.ipynb" >}}

{{< teoria "4.1" >}}

#### Objetivo

Caracterizar un problema de agrupamiento y resolverlo con k-medias para repartir las estaciones entre las furgonetas.

#### Desarrollo

{{% steps %}}

1. **Coordenadas.** Carga `estaciones.csv` y convierte latitud y longitud a kilómetros respecto al centro (1° de latitud ≈ 111 km; 1° de longitud ≈ 85,4 km en Valencia). Dibuja las estaciones coloreadas por barrio.
2. **Sin convertir.** Agrupa con k-medias (*k* = 4) usando los grados directamente y después los kilómetros. ¿Salen los mismos grupos? ¿Por qué?
3. **Elegir k.** Calcula la inercia y la silueta para *k* de 2 a 10 y dibuja las dos curvas. ¿Hay un codo claro?
4. **Cuatro zonas.** Con *k* = 4, dibuja las zonas y sus centros, cuenta las estaciones de cada una y cruza la zona con el barrio (`pd.crosstab`).
5. **Equilibrio.** Calcula para cada zona la suma de la `capacidad` de sus estaciones. ¿Están equilibradas las cargas de trabajo? Propón cómo mejorarlo.
6. **Semillas.** Repite con `n_init=1` y cinco `random_state` distintos. ¿Cambian las zonas?

{{% /steps %}}

#### Lista de comprobación

- [ ] Estaciones en kilómetros y mapa por barrios.
- [ ] Comparación grados frente a kilómetros.
- [ ] Curvas de inercia y silueta.
- [ ] Cuatro zonas dibujadas y cruzadas con los barrios.
- [ ] Carga de trabajo por zona.
- [ ] Efecto de la inicialización.

---

## Práctica 4.2 · Jerárquico y DBSCAN

{{< practica num="4.2" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA4: b, c" teo="4.3" entorno="JupyterLab · scikit-learn · SciPy" entrega="cuadernos/p4_2-jerarquico-dbscan.ipynb" >}}

{{< teoria "4.2" >}}

#### Objetivo

Aplicar algoritmos de agrupamiento jerárquico y por densidad y compararlos con k-medias.

#### Desarrollo

{{% steps %}}

1. **Dendrograma.** Calcula el agrupamiento jerárquico de las estaciones con `scipy.cluster.hierarchy.linkage(XY, "ward")` y dibuja el dendrograma. ¿A qué altura cortarías para tener 4 grupos?
2. **Enlaces.** Compara los enlaces `ward`, `complete`, `average` y `single` con `AgglomerativeClustering(4, linkage=...)`. ¿Cuál da grupos más raros? ¿Por qué?
3. **DBSCAN.** Reproduce la tabla de `eps` de la teoría y añade 0,6, 0,7 y 1,5. Dibuja el resultado con `eps = 1,0` y con `eps = 0,5`.
4. **Comparar.** Calcula el índice de Rand ajustado (`adjusted_rand_score`) entre k-medias, jerárquico y DBSCAN, y de cada uno con los barrios.
5. **Elegir.** ¿Qué método usarías para las zonas de reparto y cuál para entender la forma de la ciudad? Justifícalo.

{{% /steps %}}

#### Lista de comprobación

- [ ] Dendrograma y altura de corte.
- [ ] Cuatro enlaces comparados.
- [ ] DBSCAN con varios `eps` dibujado.
- [ ] Índices de Rand entre métodos y con los barrios.
- [ ] Elección razonada.

---

## Práctica 4.3 · Reducir la dimensión con PCA

{{< practica num="4.3" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA4: b, c" teo="4.4" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p4_3-pca.ipynb" >}}

{{< teoria "4.3" >}}

#### Objetivo

Aplicar PCA para resumir los perfiles horarios de los días y entender qué los distingue.

#### Desarrollo

{{% steps %}}

1. **Matriz.** Construye la tabla de 365 días por 24 horas con los viajes de cada hora.
2. **Componentes.** Ajusta `PCA(10)`, dibuja la varianza explicada acumulada y la gráfica de pesos de la primera componente.
3. **Interpretar.** Calcula la correlación de la primera componente con el total de viajes del día. Dibuja los días en el plano de las dos primeras componentes coloreados por fin de semana y por agosto.
4. **Normalizar.** Repite dividiendo cada fila entre su total (perfil en proporciones). ¿Qué varianza explica ahora la primera componente? ¿Qué conclusión sacas sobre la forma de los días?
5. **Reconstruir.** Reconstruye los días con 1, 3 y 10 componentes (`inverse_transform`) y calcula el error. ¿Cuántas necesitas para que el error sea parecido al ruido?

{{% /steps %}}

#### Lista de comprobación

- [ ] Matriz de días por horas.
- [ ] Varianza explicada y pesos de la primera componente.
- [ ] Interpretación con la correlación y el gráfico en 2D.
- [ ] Comparación con los perfiles normalizados.
- [ ] Error de reconstrucción según componentes.

---

## Práctica 4.4 · Días raros

{{< practica num="4.4" tipo="Guiada" duracion="1,5 h" nivel="3" ra="RA4: c" teo="4.5" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p4_4-anomalias.ipynb" >}}

{{< teoria "4.4" >}}

#### Objetivo

Aplicar algoritmos de detección de anomalías para encontrar los días excepcionales sin conocer el calendario.

#### Desarrollo

{{% steps %}}

1. **Tabla.** Construye la tabla de días con viajes, kilómetros medios, duración media, temperatura media, lluvia total, fin de semana y agosto. Escálala.
2. **Directo.** Aplica `IsolationForest(contamination=0.03)` y `LocalOutlierFactor(20, contamination=0.03)`. Lista los días marcados por cada uno y explica qué tienen en común.
3. **Residuo.** Calcula el ratio de la teoría y lista los diez días más bajos. ¿Cuáles son festivos y cuáles de lluvia?
4. **Combinar.** Aplica Isolation Forest al ratio junto con la lluvia. ¿Separa los festivos de los días de lluvia?
5. **Viajes raros.** Busca también anomalías entre los 90 000 viajes con la velocidad media (km/h) y la duración. ¿Qué encuentra? ¿Lo usarías para detectar bicis averiadas?

{{% /steps %}}

#### Lista de comprobación

- [ ] Tabla de días escalada.
- [ ] Anomalías directas con dos algoritmos explicadas.
- [ ] Ranking por residuo con causas.
- [ ] Separación entre festivos y lluvia.
- [ ] Anomalías en viajes analizadas.

---

## Práctica 4.5 · Validar y optimizar sin etiquetas

{{< practica num="4.5" tipo="Guiada" duracion="1,5 h" nivel="3" ra="RA4: d" teo="4.6" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p4_5-validar.ipynb" >}}

{{< teoria "4.5" >}}

#### Objetivo

Optimizar los modelos no supervisados y validarlos con datos de prueba.

#### Desarrollo

{{% steps %}}

1. **Estabilidad de las zonas.** Repite 50 veces k-medias (*k* = 4) con un 80 % de las estaciones elegidas al azar y calcula cuántas veces cada pareja de estaciones queda junta. ¿Hay estaciones «frontera»?
2. **Detector con datos de prueba.** Calcula el ratio de los días con las medianas de enero a septiembre y aplícalo a octubre-diciembre. ¿Encuentra el 9 de octubre y la Navidad?
3. **Optimizar el umbral.** Elige un umbral de ratio que marque los cinco festivos conocidos del año con el menor número de falsos avisos. Usa enero-septiembre para elegirlo y octubre-diciembre para comprobarlo.
4. **Comparar medidas.** Para las zonas de reparto, calcula silueta y Davies-Bouldin con *k* = 3, 4 y 5, y la distancia media de cada estación a su centro. ¿Qué medida usarías para decidir y por qué?
5. **Fases.** Escribe las fases que has seguido en esta unidad y la herramienta usada en cada una.

{{% /steps %}}

#### Lista de comprobación

- [ ] Estabilidad de las zonas y estaciones frontera.
- [ ] Detector validado con datos de prueba.
- [ ] Umbral optimizado y comprobado.
- [ ] Medidas comparadas y elección razonada.
- [ ] Fases y herramientas.

---

## Tarea del proyecto · Zonas de reparto y días raros

{{< practica etiqueta="Proyecto" num="UD04" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA4: a, b, c, d" teo="4.1 4.6" entorno="Python · Markdown" entrega="proyecto/zonas/" >}}

{{< teoria "4.P" >}}

#### Objetivo

Entregar a BiciTuria las zonas de las furgonetas y un detector de días anómalos.

#### Desarrollo

{{% steps %}}

1. **Zonas.** Guarda `zonas.csv` con cada estación y su zona, y un mapa en PNG. Incluye las estaciones frontera de la práctica 4.5.
2. **Detector.** Crea `dias_raros.py` que, dado un mes de viajes, liste los días anómalos con su ratio y la lluvia.
3. **Informe.** Escribe `zonas.md` con el método elegido, por qué, cómo lo has validado y una propuesta: añadir `festivo` al predictor de demanda de la UD03 con los días que ha descubierto el detector.

{{% /steps %}}

#### Lista de comprobación

- [ ] Zonas en CSV y mapa.
- [ ] Detector de días raros funcionando.
- [ ] Informe con método, validación y propuesta.
