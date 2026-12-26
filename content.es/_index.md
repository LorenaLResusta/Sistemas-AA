---
title: "Sistemas de aprendizaje automático"
weight: 1
bookToc: true
---

# Sistemas de aprendizaje automático

> [!NOTE]
> **Este módulo pertenece al curso de especialización** **Inteligencia artificial y big data** ([RD 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686)). No confundir con los otros dos cursos de IA: los tienes [más abajo](#los-cursos-de-especialización).

Apuntes y prácticas del módulo **5072 · Sistemas de aprendizaje automático**, del curso de especialización de grado superior **Inteligencia artificial y big data** (familia profesional Informática y Comunicaciones), establecido por el [Real Decreto 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686). 90 horas en la Comunitat Valenciana (Decreto 95/2026), 5 ECTS. Curso **2026/27**.

En este módulo los programas aprenden de los datos. Caracterizas la IA débil y la fuerte, conoces los tipos y técnicas de aprendizaje automático, recorres todas las fases del aprendizaje supervisado, agrupas y detectas anomalías sin etiquetas, entrenas redes neuronales y aprendes a valorar la calidad de lo que sale. Todo con Python y con los datos de BiciTuria.

| Característica | Valor |
|---|---|
| **Duración** | **90 horas** · 36 h de teoría y 54 h de prácticas (50 h en el BOE) |
| **Resultados de aprendizaje** | 6 (RA1 a RA6). Consulta la [guía](/guia/ra-ce/) |
| **Acceso al curso** | Técnico Superior en ASIR, DAM, DAW y otros títulos de la familia |
| **Profesorado** | Informática |
| **Lenguaje y herramientas** | Python 3.12 · uv · JupyterLab · pandas · scikit-learn · PyTorch (CPU) |
| **Proyecto común** | [BiciTuria](/guia/proyecto/), un servicio ficticio de bicicleta compartida con datos sintéticos |

> [!NOTE]
> Se da por sabido programar en Python y manejar pandas a nivel básico. El [entorno](/guia/entorno/) incluye un repaso exprés. El [portal de FP](https://lorenalresusta.github.io/FP/) reúne todas las asignaturas y cursos.

## El hilo del módulo

```mermaid
flowchart LR
    A[IA fuerte y débil · UD01] --> B[Tipos, técnicas<br/>y herramientas · UD02]
    B --> C[Supervisado<br/>de principio a fin · UD03]
    B --> D[No supervisado<br/>grupos y anomalías · UD04]
    C --> E[Redes neuronales<br/>y CNN · UD05]
    C --> F[Calidad de<br/>los resultados · UD06]
    D --> F
    E --> F
```

## Unidades didácticas

<div class="sad-cards">
  <div class="sad-card"><span class="sad-card-ra">RA1 · 12 h</span><h3>UD01 · Inteligencia artificial fuerte y débil</h3><p>Qué distingue la IA débil de la fuerte, dónde está la frontera entre IA y aprendizaje automático, qué problemas resuelve cada una hoy y qué ventajas aporta en la empresa.</p><div class="sad-card-links"><a href="ud01-ia-fuerte-debil/ud01-teoria/">Teoría</a> · <a href="ud01-ia-fuerte-debil/ud01-practicas/">Prácticas</a> · <a href="ud01-ia-fuerte-debil/ud01-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA2 · 14 h</span><h3>UD02 · Tipos, técnicas y herramientas de aprendizaje automático</h3><p>Los principios del aprendizaje automático, sus tipos (supervisado, no supervisado y por refuerzo), las técnicas principales (inductivo, basado en casos, redes neuronales) y las herramientas para cada uno.</p><div class="sad-card-links"><a href="ud02-sistemas-aa/ud02-teoria/">Teoría</a> · <a href="ud02-sistemas-aa/ud02-practicas/">Prácticas</a> · <a href="ud02-sistemas-aa/ud02-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA3 · 20 h</span><h3>UD03 · Aprendizaje supervisado de principio a fin</h3><p>Las fases del aprendizaje supervisado con un caso real: datos etiquetados, selección de datos, construcción, validación, ajuste de hiperparámetros, implementación, verificación con el test, riesgos y optimización.</p><div class="sad-card-links"><a href="ud03-supervisado/ud03-teoria/">Teoría</a> · <a href="ud03-supervisado/ud03-practicas/">Prácticas</a> · <a href="ud03-supervisado/ud03-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA4 · 15 h</span><h3>UD04 · Aprendizaje no supervisado</h3><p>Problemas sin etiquetas (agrupar, reducir dimensiones, detectar anomalías), las técnicas que los resuelven (k-medias, jerárquico, DBSCAN, PCA, Isolation Forest) y cómo validar y optimizar un modelo no supervisado.</p><div class="sad-card-links"><a href="ud04-no-supervisado/ud04-teoria/">Teoría</a> · <a href="ud04-no-supervisado/ud04-practicas/">Prácticas</a> · <a href="ud04-no-supervisado/ud04-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA5 · 15 h</span><h3>UD05 · Redes neuronales y aprendizaje profundo</h3><p>Aprendizaje automático frente a profundo, cómo aprende una red (neurona, activación, pérdida, descenso de gradiente y retropropagación), redes convolucionales y comparación con otros métodos.</p><div class="sad-card-links"><a href="ud05-redes-neuronales/ud05-teoria/">Teoría</a> · <a href="ud05-redes-neuronales/ud05-practicas/">Prácticas</a> · <a href="ud05-redes-neuronales/ud05-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA6 · 14 h</span><h3>UD06 · Calidad de los resultados</h3><p>Generalización, test y validación, matriz de confusión y métricas, curvas de aprendizaje, conveniencia de cada algoritmo, principios de computación (coste, memoria, escalado) y extracción de información de grandes volúmenes.</p><div class="sad-card-links"><a href="ud06-calidad/ud06-teoria/">Teoría</a> · <a href="ud06-calidad/ud06-practicas/">Prácticas</a> · <a href="ud06-calidad/ud06-juego/">Juego</a></div></div>
</div>

## Tu progreso

Cada unidad tiene un **juego** con tres retos: quiz, parejas y caza de errores. Complétalos para ganar su medalla y subir de nivel. Las marcas se guardan solo en este navegador.

{{< progreso >}}

## Relación entre unidades y resultados de aprendizaje

| Unidad | RA1 | RA2 | RA3 | RA4 | RA5 | RA6 | Horas |
|---|:-:|:-:|:-:|:-:|:-:|:-:|--:|
| UD01 · Inteligencia artificial fuerte y débil | ● |  |  |  |  |  | 12 |
| UD02 · Tipos, técnicas y herramientas de aprendizaje automático |  | ● |  |  |  |  | 14 |
| UD03 · Aprendizaje supervisado de principio a fin |  |  | ● |  |  |  | 20 |
| UD04 · Aprendizaje no supervisado |  |  |  | ● |  |  | 15 |
| UD05 · Redes neuronales y aprendizaje profundo |  |  |  |  | ● |  | 15 |
| UD06 · Calidad de los resultados |  |  |  |  |  | ● | 14 |

## Los cursos de especialización

Este módulo es el centro del curso de **Inteligencia artificial y big data**: aquí los modelos aprenden de los datos. En [Modelos de inteligencia artificial](https://lorenalresusta.github.io/Modelos-IA/) viste la IA que no aprende (búsqueda, reglas, control) y en [Programación de inteligencia artificial](https://lorenalresusta.github.io/Programacion-IA/) convertirás estos modelos en aplicaciones.

Hay **tres cursos de especialización** relacionados con la inteligencia artificial. Son títulos distintos, cada uno con su real decreto, y se pueden cursar por separado. Este sitio forma parte de una serie de apuntes que cubre **solo los módulos que imparte el profesorado de Informática**.

| Curso de especialización | Real decreto | Familia profesional | Horas | ¿Incluye este módulo? |
|---|---|---|--:|:-:|
| Aprendizaje automático: gestión de datos y entrenamiento | [RD 183/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5869) | Inteligencia Artificial y Data | 800 | No |
| Aprendizaje automático: instalación, despliegue y explotación de sistemas | [RD 184/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5870) | Inteligencia Artificial y Data | 540 | No |
| Inteligencia artificial y big data | [RD 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686) | Informática y Comunicaciones | 600 | **Sí** |

Las horas son las del real decreto, con la formación en empresa incluida.

### Aprendizaje automático: gestión de datos y entrenamiento

[RD 183/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5869), 800 h en total.

| Código | Módulo | Horas | Apuntes |
|---|---|--:|---|
| 5144 | Inteligencia artificial y aprendizaje automático | 45 | [abrir](https://lorenalresusta.github.io/IA-Aprendizaje-Automatico/) |
| 5104 | Extracción, transformación y carga de datos desde fuentes múltiples | 115 | [abrir](https://lorenalresusta.github.io/ETL-Datos/) |
| 5109 | Depuración, limpieza y clasificación de datos | 75 | [abrir](https://lorenalresusta.github.io/Depuracion-Datos/) |
| 5134 | Diseño y evaluación de modelos basados en aprendizaje automático | 75 | [abrir](https://lorenalresusta.github.io/Modelos-AA/) |
| 5149 | Desarrollo de componentes software para sistemas de aprendizaje automático | 90 | [abrir](https://lorenalresusta.github.io/Componentes-AA/) |

### Aprendizaje automático: instalación, despliegue y explotación de sistemas

[RD 184/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5870), 540 h en total.

| Código | Módulo | Horas | Apuntes |
|---|---|--:|---|
| 5144 | Inteligencia artificial y aprendizaje automático | 45 | [abrir](https://lorenalresusta.github.io/IA-Aprendizaje-Automatico/) |
| 5170 | Instalación y mantenimiento de sistemas de aprendizaje automático | 65 | sin apuntes (Sistemas y Aplicaciones Informáticas) |
| 5171 | Despliegue de sistemas de aprendizaje automático | 70 | sin apuntes (Sistemas y Aplicaciones Informáticas) |
| 5172 | Explotación de servicios de procesamiento y analítica de datos | 90 | [abrir](https://lorenalresusta.github.io/Analitica-Datos/) |

### Inteligencia artificial y big data

[RD 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686), 600 h en total (en la Comunitat Valenciana, el Decreto 95/2026 amplía los módulos a 90, 90, 210, 90 y 120 horas).

| Código | Módulo | Horas | Apuntes |
|---|---|--:|---|
| 5071 | Modelos de inteligencia artificial | 40 | [abrir](https://lorenalresusta.github.io/Modelos-IA/) |
| 5072 | Sistemas de aprendizaje automático | 50 | **estás aquí** |
| 5073 | Programación de inteligencia artificial | 110 | [abrir](https://lorenalresusta.github.io/Programacion-IA/) |
| 5074 | Sistemas de big data | 55 | sin apuntes (Sistemas y Aplicaciones Informáticas) |
| 5075 | Big data aplicado | 75 | sin apuntes (Sistemas y Aplicaciones Informáticas) |

