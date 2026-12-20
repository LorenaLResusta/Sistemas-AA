---
title: "UD03 · Prácticas"
weight: 2
bookToc: true
---

# UD03 · Prácticas

{{< ra "RA3:a,b,c,d,e,f,g,h" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [3.1 Preparar los datos etiquetados](#práctica-31--preparar-los-datos-etiquetados) | Guiada | ●○○ | 1,5 | RA3: a |
| [3.2 Dividir sin mirar el futuro](#práctica-32--dividir-sin-mirar-el-futuro) | Guiada | ●●○ | 1,5 | RA3: b |
| [3.3 Regresión de la demanda](#práctica-33--regresión-de-la-demanda) | Guiada | ●●○ | 2 | RA3: c, d |
| [3.4 Clasificar la demanda alta](#práctica-34--clasificar-la-demanda-alta) | Guiada | ●●○ | 2 | RA3: c, d |
| [3.5 Ajustar hiperparámetros y características](#práctica-35--ajustar-hiperparámetros-y-características) | Guiada | ●●● | 2 | RA3: e, h |
| [3.6 Predecir datos nuevos](#práctica-36--predecir-datos-nuevos) | Guiada | ●●○ | 1 | RA3: f |
| [3.7 Riesgos del modelo](#práctica-37--riesgos-del-modelo) | Análisis | ●●● | 1 | RA3: g |
| [Tarea del proyecto · El predictor de demanda](#tarea-del-proyecto--el-predictor-de-demanda) | Proyecto | ●●● | 1 | RA3: a, b, c, d, e, f, g, h |
| **Total** | | | **12 h** | |

---

## Práctica 3.1 · Preparar los datos etiquetados

{{< practica num="3.1" tipo="Guiada" duracion="1,5 h" nivel="1" ra="RA3: a" teo="3.1" entorno="JupyterLab · pandas" entrega="cuadernos/p3_1-datos.ipynb" >}}

{{< teoria "3.1" >}}

#### Objetivo

Proporcionar al modelo datos etiquetados construyendo la tabla de demanda por horas con sus variables de entrada.

#### Desarrollo

{{% steps %}}

1. **Paso a paso.** Sin usar `demanda.py`, reproduce la tabla: cuenta los viajes por hora con `resample("h")`, únela con `tiempo.json` y añade hora, día de la semana y mes.
2. **Retardos.** Añade `lag1`, `lag24` y `lag168` con `shift`. Explica por qué las primeras 168 horas quedan con valores vacíos y qué haces con ellas.
3. **Comprobar.** Compara tu tabla con la de `demanda()`: mismo número de filas y mismos valores.
4. **Etiquetas.** Añade la etiqueta de clasificación `alta` (18 viajes o más). ¿Qué porcentaje de horas son de demanda alta? ¿Cambia por meses?
5. **Explorar.** Dibuja los viajes medios por hora para laborables y fines de semana, y la relación entre `lag24` y `viajes`.
6. **Momento de predecir.** Para cada variable, escribe si se conocería a las 8:55 para predecir la hora de las 9. ¿Y la temperatura? ¿De dónde saldría?

{{% /steps %}}

#### Lista de comprobación

- [ ] Tabla construida sin la función auxiliar.
- [ ] Retardos y filas vacías explicados.
- [ ] Tabla comprobada con `demanda()`.
- [ ] Etiqueta de clasificación y proporciones.
- [ ] Dos gráficas de exploración.
- [ ] Análisis de qué se conoce al predecir.

---

## Práctica 3.2 · Dividir sin mirar el futuro

{{< practica num="3.2" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA3: b" teo="3.2" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p3_2-division.ipynb" >}}

{{< teoria "3.2" >}}

#### Objetivo

Seleccionar los datos de entrenamiento, validación y test de forma correcta para una serie temporal.

#### Desarrollo

{{% steps %}}

1. **Cronológica.** Divide con `dividir(d)` y dibuja los tres conjuntos en una línea de tiempo de colores.
2. **Al azar.** Divide también con `train_test_split(d, test_size=0.17, random_state=0)`. Entrena el mismo bosque aleatorio con las dos divisiones y compara el error en sus respectivos tests.
3. **¿Por qué?** Explica por qué la división al azar da un resultado más optimista. Pista: con `lag1` y la hora siguiente en conjuntos distintos, ¿qué sabe el modelo?
4. **Validación cruzada temporal.** Usa `TimeSeriesSplit(4)` sobre el entrenamiento e imprime, para cada pliegue, las fechas de entrenamiento y de validación.
5. **Representatividad.** ¿Hay meses que solo aparecen en un conjunto? ¿Qué problema puede causar que el test sea noviembre y diciembre?

{{% /steps %}}

#### Lista de comprobación

- [ ] Línea de tiempo de los conjuntos.
- [ ] Comparación entre división cronológica y al azar.
- [ ] Explicación del optimismo de la división al azar.
- [ ] Pliegues temporales impresos.
- [ ] Análisis de representatividad.

---

## Práctica 3.3 · Regresión de la demanda

{{< practica num="3.3" tipo="Guiada" duracion="2 h" nivel="2" ra="RA3: c, d" teo="3.3 3.4" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p3_3-regresion.ipynb" >}}

{{< teoria "3.3" >}}

#### Objetivo

Construir modelos de regresión con los datos de entrenamiento y evaluarlos con la validación.

#### Desarrollo

{{% steps %}}

1. **Línea base.** Calcula la media de viajes por hora y día de la semana en el entrenamiento y su error en validación.
2. **Modelos.** Entrena regresión lineal, árbol, vecinos, bosque y potenciado. Haz la tabla de la teoría con el error en entrenamiento y en validación.
3. **Lineal con ayuda.** Convierte `hora` y `dia` en variables binarias con `OneHotEncoder` dentro de una canalización y repite la regresión lineal. ¿Mejora? ¿Por qué?
4. **Métricas.** Añade a la tabla el RMSE. ¿Cambia el orden de los modelos?
5. **Gráfica.** Dibuja una semana de octubre con los viajes reales, la línea base y tu mejor modelo.
6. **Conclusión.** ¿Qué modelo eliges y por qué? Ten en cuenta el error, la diferencia entre entrenamiento y validación y el tiempo de entrenamiento.

{{% /steps %}}

#### Lista de comprobación

- [ ] Línea base calculada.
- [ ] Tabla de cinco modelos con error en entrenamiento y validación.
- [ ] Regresión lineal con variables binarias.
- [ ] RMSE añadido.
- [ ] Semana de octubre dibujada.
- [ ] Elección razonada.

---

## Práctica 3.4 · Clasificar la demanda alta

{{< practica num="3.4" tipo="Guiada" duracion="2 h" nivel="2" ra="RA3: c, d" teo="3.4" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p3_4-clasificacion.ipynb" >}}

{{< teoria "3.4" >}}

#### Objetivo

Construir y validar un clasificador de horas de demanda alta y elegir su umbral de decisión.

#### Desarrollo

{{% steps %}}

1. **Línea base.** ¿Qué exactitud tiene un modelo que diga siempre «normal»? ¿Y su exhaustividad para la clase «alta»?
2. **Modelos.** Entrena regresión logística, árbol y bosque aleatorio. Para cada uno, muestra la matriz de confusión y el informe de clasificación en validación.
3. **Umbral.** Con el bosque, calcula precisión y exhaustividad para umbrales de 0,1 a 0,9 y dibuja la curva. Reproduce los dos puntos de la teoría (0,5 y 0,3).
4. **Coste.** Supón que una falsa alarma cuesta 10 € (una furgoneta que sale sin necesidad) y una hora alta no avisada, 40 € (usuarios sin bici). Calcula el coste total para cada umbral y elige el más barato.
5. **Regresión o clasificación.** ¿Podrías obtener el aviso a partir del modelo de regresión de la práctica 3.3 (avisar si predice 18 o más)? Compara su matriz de confusión con la del clasificador.

{{% /steps %}}

#### Lista de comprobación

- [ ] Línea base de clasificación.
- [ ] Tres modelos con matriz de confusión.
- [ ] Curva de precisión y exhaustividad según el umbral.
- [ ] Umbral elegido por coste.
- [ ] Comparación con el aviso a partir de la regresión.

---

## Práctica 3.5 · Ajustar hiperparámetros y características

{{< practica num="3.5" tipo="Guiada" duracion="2 h" nivel="3" ra="RA3: e, h" teo="3.5 3.8" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p3_5-ajuste.ipynb" >}}

{{< teoria "3.5" >}}

#### Objetivo

Ajustar los parámetros y las características del modelo para mejorar su rendimiento, y verificarlo con el test.

#### Desarrollo

{{% steps %}}

1. **Rejilla.** Busca los hiperparámetros del potenciado con `GridSearchCV` y `TimeSeriesSplit(4)` como en la teoría. Muestra los resultados de todas las combinaciones ordenados.
2. **Búsqueda aleatoria.** Repite con `RandomizedSearchCV` y 20 combinaciones de un espacio más grande. ¿Encuentra algo mejor? ¿Cuánto tarda cada búsqueda?
3. **Importancia.** Calcula la importancia por permutación en validación y dibújala.
4. **Nuevas variables.** Añade `festivo` y `media24`. Comprueba en validación si mejoran.
5. **Verificación.** Reentrena el modelo final con entrenamiento y validación y evalúalo **una sola vez** en el test. Compara con la línea base en el mismo periodo.
6. **Límite.** Estima el error mínimo posible simulando viajes con `np.random.poisson` a partir de la predicción del modelo y calculando el error contra la propia predicción. ¿Cuánto margen de mejora queda?

{{% /steps %}}

#### Lista de comprobación

- [ ] Búsqueda en rejilla con validación temporal.
- [ ] Búsqueda aleatoria y comparación de tiempos.
- [ ] Importancia de las variables.
- [ ] Efecto de las nuevas variables en validación.
- [ ] Verificación única con el test frente a la línea base.
- [ ] Estimación del error mínimo.

---

## Práctica 3.6 · Predecir datos nuevos

{{< practica num="3.6" tipo="Guiada" duracion="1 h" nivel="2" ra="RA3: f" teo="3.6" entorno="Python · terminal" entrega="proyecto/demanda/predecir.py" >}}

{{< teoria "3.6" >}}

#### Objetivo

Implementar el modelo para que haga predicciones sobre datos nuevos fuera del cuaderno.

#### Desarrollo

{{% steps %}}

1. **Guardar.** Guarda con `joblib` un diccionario con el modelo final, la lista de columnas, la fecha de corte de los datos y el error en el test.
2. **Script.** Escribe `predecir.py` que reciba una fecha y hora (`python predecir.py 2026-12-31T08:00`), construya la fila con los datos disponibles hasta la hora anterior y muestre la predicción.
3. **Comprobaciones.** Haz que el script se niegue a predecir si falta algún retardo, si la versión del modelo no coincide con la de las columnas o si la fecha es anterior a la fecha de corte.
4. **Prueba.** Ejecútalo para cinco horas del test y compara con los viajes reales.

{{% /steps %}}

#### Lista de comprobación

- [ ] Paquete del modelo guardado con sus metadatos.
- [ ] `predecir.py` funciona desde la terminal.
- [ ] Tres comprobaciones de seguridad.
- [ ] Cinco predicciones comparadas con la realidad.

---

## Práctica 3.7 · Riesgos del modelo

{{< practica num="3.7" tipo="Análisis" duracion="1 h" nivel="3" ra="RA3: g" teo="3.7" entorno="JupyterLab" entrega="cuadernos/p3_7-riesgos.ipynb" >}}

{{< teoria "3.7" >}}

#### Objetivo

Detectar y minimizar los riesgos asociados al modelo de demanda.

#### Desarrollo

{{% steps %}}

1. **Fuga.** Añade a propósito la variable de la teoría (viajes de la hora actual con ruido) y comprueba cómo baja el error. Después busca otra fuga más sutil: ¿qué pasa si calculas `media24` sin el `shift(1)`?
2. **Por franjas.** Calcula el error del modelo final por hora del día y por día de la semana. ¿Dónde falla más?
3. **Días excepcionales.** Lista los cinco días del test con más error y explica la causa.
4. **Deriva.** Simula una deriva multiplicando por 0,6 los viajes de diciembre (una obra en el centro) y comprueba cuánto empeora el error. Propón una regla para avisar de que hay que reentrenar.
5. **Tabla de riesgos.** Completa la tabla de la teoría con las medidas concretas que aplicarías en BiciTuria.

{{% /steps %}}

#### Lista de comprobación

- [ ] Dos fugas comprobadas.
- [ ] Error por franjas y días.
- [ ] Cinco días con más error explicados.
- [ ] Deriva simulada y regla de reentrenamiento.
- [ ] Tabla de riesgos completada.

---

## Tarea del proyecto · El predictor de demanda

{{< practica etiqueta="Proyecto" num="UD03" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA3: a, b, c, d, e, f, g, h" teo="3.1 3.8" entorno="Python · Markdown" entrega="proyecto/demanda/" >}}

{{< teoria "3.P" >}}

#### Objetivo

Entregar a BiciTuria el predictor de demanda listo para usar y documentado.

#### Desarrollo

{{% steps %}}

1. **Código.** Deja en `proyecto/demanda/` el script de entrenamiento (`entrenar.py`), el de predicción (`predecir.py`) y el modelo guardado.
2. **Ficha del modelo.** Escribe `ficha.md` con: datos y periodo, variables, división, línea base, modelo y hiperparámetros, error en validación y en test, error por franjas, riesgos y cuándo reentrenar.
3. **Clasificador.** Incluye el aviso de demanda alta con su umbral y el coste que minimiza.

{{% /steps %}}

#### Lista de comprobación

- [ ] Scripts de entrenamiento y predicción.
- [ ] Ficha del modelo completa.
- [ ] Aviso de demanda alta con su umbral justificado.
