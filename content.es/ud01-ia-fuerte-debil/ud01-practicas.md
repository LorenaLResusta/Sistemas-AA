---
title: "UD01 · Prácticas"
weight: 2
bookToc: true
---

# UD01 · Prácticas

{{< ra "RA1:a,b,c,d,e,f" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [1.1 Una IA débil fuera de su terreno](#práctica-11--una-ia-débil-fuera-de-su-terreno) | Guiada | ●○○ | 2 | RA1: a, d |
| [1.2 ¿Existe la IA fuerte?](#práctica-12--existe-la-ia-fuerte) | Cooperativa | ●●○ | 1,5 | RA1: a, e |
| [1.3 ¿IA, aprendizaje automático o profundo?](#práctica-13--ia-aprendizaje-automático-o-profundo) | Análisis | ●○○ | 1,5 | RA1: b |
| [1.4 Un tipo de IA para cada problema](#práctica-14--un-tipo-de-ia-para-cada-problema) | Análisis | ●●○ | 1 | RA1: c, d, e, f |
| [Tarea del proyecto · Ficha de IA de BiciTuria](#tarea-del-proyecto--ficha-de-ia-de-bicituria) | Proyecto | ●●○ | 1 | RA1: a, b, c, d, e, f |
| **Total** | | | **7 h** | |

---

## Práctica 1.1 · Una IA débil fuera de su terreno

{{< practica num="1.1" tipo="Guiada" duracion="2 h" nivel="1" ra="RA1: a, d" teo="1.1" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p1_1-ia-debil.ipynb" >}}

{{< teoria "1.1" >}}

#### Objetivo

Determinar las características de la IA débil comprobando su rendimiento dentro y fuera de los datos con los que aprendió.

#### Desarrollo

{{% steps %}}

1. **Datos.** Genera los datos con `python3 bicituria.py --limpio`, copia `demanda.py` y carga la tabla con `d = demanda()`. Dibuja los viajes medios por mes. ¿Qué mes es distinto?
2. **Un modelo.** Entrena un `RandomForestRegressor(300, min_samples_leaf=3)` con los meses 1 a 7 y las variables hora, día, temperatura, lluvia y viento.
3. **Dentro y fuera.** Calcula el error absoluto medio en septiembre y en agosto, y la media real y predicha de cada mes. En el aula salieron 2,9 viajes de error en septiembre y una predicción de 11 viajes por hora en agosto frente a 5,7 reales.
4. **Otra prueba.** Predice qué pasaría con 45 °C a las 8 de la mañana de un lunes. ¿Es creíble? ¿Puede saber el modelo que ese valor no lo ha visto nunca?
5. **Características.** Relaciona lo que has visto con cada característica de la tabla de la teoría: tarea específica, sin comprensión, frágil fuera de su terreno y medible.

{{% /steps %}}

#### Lista de comprobación

- [ ] Viajes por mes dibujados.
- [ ] Modelo entrenado con enero-julio.
- [ ] Errores en septiembre y agosto explicados.
- [ ] Prueba con un valor nunca visto.
- [ ] Características de la IA débil relacionadas con el experimento.

---

## Práctica 1.2 · ¿Existe la IA fuerte?

{{< practica num="1.2" tipo="Cooperativa" duracion="1,5 h" nivel="2" ra="RA1: a, e" teo="1.2" entorno="Navegador · Markdown" entrega="informes/p1_2-ia-fuerte.md" >}}

{{< teoria "1.2" >}}

#### Objetivo

Determinar qué haría falta para hablar de IA fuerte y qué problemas podría resolver, contrastando argumentos.

#### Desarrollo

{{% steps %}}

1. **Lecturas.** Lee el artículo de Turing de 1950 (resumen en la Wikipedia o en la Stanford Encyclopedia of Philosophy) y la explicación de la habitación china. Resume cada argumento en cinco líneas.
2. **Prueba.** En grupos, diseñad cinco preguntas o tareas que, según vosotros, distinguirían una IA fuerte de una débil (razonar algo nuevo, sentido común físico, aprender de un solo ejemplo…).
3. **Asistente.** Si el aula tiene acceso a un asistente conversacional, pasadle vuestras cinco pruebas y anotad las respuestas. Si no, buscad ejemplos publicados de fallos y aciertos.
4. **Debate.** Mitad de la clase defiende que los grandes modelos de lenguaje se acercan a la IA fuerte y la otra mitad, que no. Cada grupo prepara tres argumentos con fuentes.
5. **Conclusión.** Escribe tu postura con los argumentos que más te han convencido y qué problemas podría resolver una IA fuerte que hoy no resuelve ninguna.

{{% /steps %}}

#### Lista de comprobación

- [ ] Resumen de los dos argumentos clásicos.
- [ ] Cinco pruebas de IA fuerte diseñadas.
- [ ] Respuestas o ejemplos documentados.
- [ ] Tres argumentos con fuentes para el debate.
- [ ] Postura personal razonada.

---

## Práctica 1.3 · ¿IA, aprendizaje automático o profundo?

{{< practica num="1.3" tipo="Análisis" duracion="1,5 h" nivel="1" ra="RA1: b" teo="1.3" entorno="Markdown" entrega="informes/p1_3-fronteras.md" >}}

{{< teoria "1.3" >}}

#### Objetivo

Establecer las barreras entre la IA y el aprendizaje automático clasificando sistemas reales.

#### Desarrollo

{{% steps %}}

1. **Sistemas.** Toma estos doce sistemas: el calculador de rutas de un navegador, el filtro de spam, el termostato inteligente, el desbloqueo facial del móvil, un sistema experto de diagnóstico, el traductor automático, un controlador difuso, la recomendación de series, el corrector ortográfico, el detector de fraude bancario, un programa de ajedrez clásico y un generador de imágenes.
2. **Clasificar.** Para cada uno, decide si es IA sin aprendizaje, aprendizaje automático o aprendizaje profundo. Indica de dónde sale su conocimiento.
3. **Casos dudosos.** Señala los que podrían estar en dos sitios (por ejemplo, un ajedrez que combina búsqueda con una red neuronal) y explica por qué.
4. **BiciTuria.** Clasifica igual los sistemas de BiciTuria que conoces: alertas por reglas, planificador con A*, analizador de quejas, predictor de demanda.

{{% /steps %}}

#### Lista de comprobación

- [ ] Doce sistemas clasificados con el origen de su conocimiento.
- [ ] Casos dudosos explicados.
- [ ] Sistemas de BiciTuria clasificados.

---

## Práctica 1.4 · Un tipo de IA para cada problema

{{< practica num="1.4" tipo="Análisis" duracion="1 h" nivel="2" ra="RA1: c, d, e, f" teo="1.4 1.5" entorno="Markdown" entrega="informes/p1_4-problemas.md" >}}

{{< teoria "1.4" >}}

#### Objetivo

Diferenciar los ámbitos de aplicación de cada tipo de IA y reconocer sus ventajas en problemas concretos.

#### Desarrollo

{{% steps %}}

1. **Lista.** Escribe diez problemas de empresas de distintos sectores (banca, salud, comercio, movilidad, industria, administración).
2. **¿Resoluble?** Para cada uno, decide si la IA débil puede resolverlo hoy con las condiciones de la teoría (tarea definida, datos, entorno estable, coste del error). Si no, explica qué le falta.
3. **Ventajas.** Para los que sí, anota la ventaja principal que aportaría y el riesgo principal.
4. **Abiertos.** Elige dos problemas que solo resolvería una IA fuerte y explica por qué.

{{% /steps %}}

#### Lista de comprobación

- [ ] Diez problemas de sectores distintos.
- [ ] Decisión razonada para cada uno.
- [ ] Ventaja y riesgo de los resolubles.
- [ ] Dos problemas abiertos justificados.

---

## Tarea del proyecto · Ficha de IA de BiciTuria

{{< practica etiqueta="Proyecto" num="UD01" tipo="Proyecto" duracion="1 h" nivel="2" ra="RA1: a, b, c, d, e, f" teo="1.5" entorno="Markdown" entrega="informes/ficha-ia.md" >}}

{{< teoria "1.P" >}}

#### Objetivo

Dejar escrito qué puede esperar BiciTuria de la IA y qué no.

#### Desarrollo

{{% steps %}}

1. **Problemas.** Elige cuatro problemas de BiciTuria (por ejemplo: demanda, averías, reparto de furgonetas, atención a usuarios).
2. **Ficha.** Para cada uno, rellena: tipo de IA, si aprende o no de datos, datos necesarios, métrica de éxito, qué pasa si se equivoca y quién revisa.
3. **Límites.** Termina con una sección «Lo que la IA no hará por BiciTuria» con al menos tres ejemplos y el experimento de agosto de la práctica 1.1.

{{% /steps %}}

#### Lista de comprobación

- [ ] Cuatro problemas con su ficha completa.
- [ ] Sección de límites con el experimento de agosto.
