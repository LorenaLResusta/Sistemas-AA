---
title: "UD01 · Teoría"
weight: 1
bookToc: true
---

# UD01 · Inteligencia artificial fuerte y débil

## Resumen del tema

Un modelo que predice los viajes de BiciTuria con un error de tres viajes por hora no sabe qué es una bicicleta, ni que en agosto la ciudad se vacía. Es una **IA débil**: muy buena en su tarea y ciega fuera de ella. En esta unidad distingues la IA débil de la **fuerte**, separas la IA del **aprendizaje automático** y del **aprendizaje profundo**, identificas qué problemas resuelve hoy cada una y qué ventajas tiene usarlas en una empresa.

{{< ra "RA1:a,b,c,d,e,f" >}}

> [!TIP]
> **Desde cero.** Una calculadora multiplica mejor que cualquier persona, y nadie diría que es inteligente. Un traductor automático traduce mejor que la mayoría, y tampoco entiende lo que traduce. Toda la IA que existe hoy es así: resuelve tareas concretas, a veces muy amplias, sin entender el mundo como lo entiende una persona. La IA que entendería y aprendería cualquier cosa, la de las películas, se llama IA fuerte y todavía no existe.

### Objetivos de aprendizaje

- Determinar las características de la IA fuerte y de la débil.
- Establecer la frontera entre la IA y el aprendizaje automático.
- Diferenciar los ámbitos de aplicación de cada tipo.
- Identificar los problemas a los que pueden hacer frente la IA débil y la fuerte.
- Reconocer las ventajas de cada tipo para resolver problemas.

---

## 1. La IA débil

La **{{< g "ia_debil" "IA débil" >}}** (o estrecha) es la que se diseña para **una tarea o un conjunto acotado de tareas**: reconocer caras, recomendar series, traducir, conducir en ciertas condiciones o predecir la demanda de bicis. Es la única IA que existe.

| Característica | Qué significa |
|---|---|
| Tarea específica | Hace una cosa, o una familia de cosas parecidas |
| Rendimiento alto en su tarea | Puede superar a las personas (ajedrez, clasificar imágenes, plegar proteínas) |
| Sin comprensión | Encuentra patrones en datos o sigue reglas; no sabe qué significan |
| Frágil fuera de su terreno | Si los datos cambian, falla sin avisar |
| Medible | Se puede evaluar con métricas claras sobre datos de prueba |

**Usos y posibilidades.** Está en el correo (filtro de spam), el móvil (desbloqueo facial, teclado predictivo), la banca (fraude, riesgo), la salud (lectura de imágenes médicas), la industria (mantenimiento predictivo, control de calidad), la movilidad (rutas, demanda) y la atención al cliente (asistentes conversacionales).

| Ventajas | Inconvenientes |
|---|---|
| Automatiza tareas repetitivas a gran escala | Necesita muchos datos de calidad |
| Rápida, disponible siempre, sin cansancio | No se adapta sola a situaciones nuevas |
| Rendimiento medible y mejorable | Puede reproducir sesgos de los datos |
| Coste bajo por decisión una vez construida | Difícil de explicar en algunos modelos |

Un ejemplo de fragilidad con los datos de BiciTuria: un bosque aleatorio entrenado con los viajes de enero a julio predice septiembre con un error medio de 2,9 viajes por hora. En **agosto**, que no ha visto nunca, predice 11 viajes por hora de media cuando en realidad hubo 5,7: casi el doble. El modelo no sabe que en agosto la gente se va de vacaciones.

{{< practicas "1.1" >}}

## 2. La IA fuerte

La **{{< g "ia_fuerte" "IA fuerte" >}}** sería una inteligencia artificial con capacidades cognitivas **generales**, comparables a las humanas: razonar en cualquier dominio, aprender de pocos ejemplos, transferir lo aprendido, tener sentido común y, según algunos autores, comprensión real o incluso conciencia. Se relaciona con la **{{< g "agi" "IA general" >}}** (AGI), que pone el acento en la capacidad de hacer cualquier tarea intelectual humana.

Dos ideas clásicas marcan el debate:

- El **{{< g "test_turing" "test de Turing" >}}** (1950): si al conversar por escrito no distinguimos la máquina de una persona, deberíamos considerarla inteligente. Mide el comportamiento, no la comprensión.
- La **habitación china** de John Searle (1980): seguir reglas para manipular símbolos no es entenderlos. Una máquina podría superar el test de Turing sin comprender nada.

Los grandes modelos de lenguaje actuales conversan de forma muy convincente y resuelven tareas muy variadas, lo que ha reabierto el debate. Pero siguen fallando en razonamientos que una persona hace sin esfuerzo, inventan datos con seguridad y no aprenden de forma continua de su experiencia. La mayoría de la comunidad científica los considera IA débil muy amplia, no IA fuerte.

| Característica de la IA fuerte | ¿Lo tiene la IA actual? |
|---|---|
| Resolver cualquier tarea intelectual | No: cada sistema tiene su terreno, aunque sea amplio |
| Aprender de pocos ejemplos y transferir | Parcialmente, dentro de lo visto en el entrenamiento |
| Sentido común y comprensión del mundo físico | No de forma fiable |
| Conciencia y emociones | No hay ninguna prueba |

**Ventajas e inconvenientes que se le atribuyen.** Podría acelerar la ciencia, resolver problemas que hoy no sabemos plantear y automatizar casi cualquier trabajo. También plantea riesgos que se discuten en serio: pérdida de control, concentración de poder, impacto en el empleo y cuestiones morales sobre una máquina con conciencia.

{{< practicas "1.2" >}}

## 3. IA, aprendizaje automático y aprendizaje profundo

Los tres términos se usan a menudo como sinónimos, pero no lo son:

{{< animacion titulo="De la IA al aprendizaje profundo" alto="270" >}}
nodos:
  - {id: ia, x: 290, y: 130, t: "", forma: caja, w: 540, h: 230, c: 3}
  - {id: tia, x: 120, y: 35, t: "Inteligencia artificial", forma: texto, w: 200, h: 20}
  - {id: aa, x: 360, y: 145, t: "", forma: caja, w: 360, h: 170, c: 1}
  - {id: taa, x: 300, y: 80, t: "Aprendizaje automático", forma: texto, w: 200, h: 20}
  - {id: ap, x: 445, y: 170, t: "Aprendizaje profundo", forma: caja, w: 170, h: 80, c: 2}
  - {id: ex1, x: 98, y: 150, t: "A*, reglas, difusa", forma: texto, w: 120, h: 40}
  - {id: ex2, x: 268, y: 175, t: "Árboles, k-medias", forma: texto, w: 120, h: 40}
  - {id: m, x: 290, y: 262, t: "", forma: texto, w: 540, h: 18}
pasos:
  - texto: "La **inteligencia artificial** es el campo entero: cualquier técnica que haga que una máquina resuelva tareas que asociamos a la inteligencia. Incluye la búsqueda, las reglas o la lógica difusa, que **no aprenden de datos**."
    mostrar: [ia, tia, ex1, m]
    cambiar: {m: "La IA no siempre aprende"}
  - texto: "El **aprendizaje automático** es la parte de la IA en la que el sistema **mejora con los datos** en vez de seguir reglas escritas a mano."
    mostrar: [aa, taa, ex2]
    resaltar: [aa]
    cambiar: {m: "Aprender de los datos"}
  - texto: "El **aprendizaje profundo** usa redes neuronales de muchas capas que aprenden solas las características de datos en bruto: imágenes, sonido o texto."
    mostrar: [ap]
    resaltar: [ap]
    cambiar: {m: "Redes de muchas capas"}
{{< /animacion >}}

La **barrera** entre la IA en general y el **{{< g "aprendizaje_automatico" "aprendizaje automático" >}}** está en **de dónde sale el conocimiento**:

| | IA sin aprendizaje | Aprendizaje automático |
|---|---|---|
| El conocimiento viene de | Personas que lo escriben (reglas, heurísticas) | Los datos |
| Para cambiarlo | Se reescribe el programa | Se reentrena con datos nuevos |
| Explicación | Normalmente clara | Desde clara (árbol) hasta opaca (red profunda) |
| Necesita | Expertos y tiempo para escribir reglas | Datos etiquetados o abundantes |
| Ejemplo en BiciTuria | Alerta «si quedan menos de 2 bicis, avisar» | Predicción de la demanda de la próxima hora |

Muchos sistemas reales combinan las dos cosas: un modelo aprendido predice y unas reglas escritas por personas deciden qué hacer con la predicción o lo frenan si propone algo absurdo.

{{< ilustra id="ud04-clasico-profundo" alt="En el aprendizaje clásico una persona elige qué medir, por ejemplo el número de ruedas, y el algoritmo decide con eso. En el profundo la red recibe la imagen entera y aprende sola qué mirar." pie="La diferencia: quién decide en qué fijarse." >}}

{{< practicas "1.3" >}}

## 4. Qué problemas resuelve cada tipo

**La IA débil** hace frente a problemas en los que:

- la tarea está bien definida y se puede medir si sale bien;
- hay datos suficientes y representativos, o el conocimiento se puede escribir en reglas;
- el entorno no cambia demasiado respecto a los datos de entrenamiento;
- un error tiene un coste asumible o hay una persona que revisa.

| Ámbito | Problemas típicos de IA débil |
|---|---|
| Predicción | Demanda, ventas, averías, consumo |
| Clasificación | Spam, fraude, diagnóstico por imagen, quejas |
| Percepción | Reconocer objetos, caras, voz, matrículas |
| Lenguaje | Traducir, resumir, responder preguntas, redactar borradores |
| Decisión y control | Rutas, recomendaciones, robots en tareas concretas |
| Generación | Imágenes, texto, código, voz |

**La IA fuerte**, si llegara a existir, haría frente a problemas que hoy no tienen solución automática: investigar de forma autónoma en cualquier campo, entender situaciones totalmente nuevas, aprender continuamente sin reentrenar, combinar sentido común y conocimiento experto, o hacer cualquier trabajo intelectual sin adaptación previa. Son problemas **abiertos**: sin una definición cerrada de la tarea ni una métrica clara.

{{< practicas "1.4" >}}

## 5. Ventajas de cada tipo y ámbitos de aplicación

| | IA débil | IA fuerte (hipotética) |
|---|---|---|
| Ámbito | Tareas concretas en empresas y servicios | Cualquier tarea intelectual |
| Ventaja principal | Fiable y medible en su tarea; disponible ya | Generalidad y adaptación |
| Coste | Bajo o medio, conocido | Desconocido |
| Riesgos | Sesgos, errores fuera de su terreno, privacidad | Además, control y efectos sociales a gran escala |
| Qué hace una empresa hoy | Elegir bien la tarea, los datos y la métrica | Seguir el debate y no comprar promesas |

Para BiciTuria, la pregunta útil no es «¿tenemos IA?», sino **qué problema concreto** queremos resolver, **qué datos** tenemos, **cómo mediremos** si funciona y **qué pasa** cuando se equivoque. Esa ficha es la tarea del proyecto de esta unidad.

{{< practicas "1.5" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué tipo de IA es un modelo que predice la demanda de bicis?"
  options: ["IA fuerte", "IA débil", "IA general", "No es IA"]
  answer: 1
  explain: "Resuelve una tarea concreta y no entiende nada fuera de ella."
- q: "¿Qué critica el argumento de la habitación china?"
  options: ["Que las máquinas son lentas", "Que manipular símbolos siguiendo reglas no equivale a entenderlos", "Que el chino es difícil", "Que el test de Turing es demasiado difícil"]
  answer: 1
  explain: "Searle lo propuso contra la idea de IA fuerte."
- q: "¿Dónde está la frontera entre la IA en general y el aprendizaje automático?"
  options: ["En la velocidad", "En que el conocimiento sale de los datos en vez de escribirse a mano", "En el lenguaje de programación", "En el uso de GPU"]
  answer: 1
  explain: "Las reglas y la búsqueda son IA, pero no aprenden de datos."
- q: "Un modelo entrenado de enero a julio predice el doble de viajes de los reales en agosto. ¿Por qué?"
  options: ["Porque el bosque aleatorio es malo", "Porque agosto se comporta de forma distinta a todo lo que vio", "Porque faltan árboles", "Porque llueve"]
  answer: 1
  explain: "La IA débil es frágil fuera de los datos de su entrenamiento."
- q: "¿Qué relación hay entre aprendizaje profundo y aprendizaje automático?"
  options: ["Son lo mismo", "El profundo es una parte del automático que usa redes de muchas capas", "El automático es una parte del profundo", "No tienen relación"]
  answer: 1
  explain: "IA ⊃ aprendizaje automático ⊃ aprendizaje profundo."
- q: "¿Cuál de estos problemas es propio de la IA fuerte?"
  options: ["Clasificar quejas", "Predecir la demanda", "Entender una situación totalmente nueva y actuar con sentido común en cualquier dominio", "Reconocer dígitos"]
  answer: 2
  explain: "Los demás son tareas concretas que ya resuelve la IA débil."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud01-ia-fuerte-debil/ud01-juego/): quiz, parejas y caza de errores.
