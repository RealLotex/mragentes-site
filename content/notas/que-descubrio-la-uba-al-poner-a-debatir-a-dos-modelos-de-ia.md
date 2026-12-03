---
schema_version: 1
title: "Qué descubrió la UBA al poner a debatir a dos modelos de IA"
date: "2026-12-03T00:00:00-03:00"
description: "En una prueba de la UBA, leer un debate mejoró los aciertos de las personas. Cuando otra IA evaluó los argumentos, el resultado dependió del modelo."
image: "/images/stock/que-descubrio-la-uba-al-poner-a-debatir-a-dos-modelos-de-ia.png"
image_alt: "Ilustración generada con IA de una persona que compara dos argumentos en pantallas"
tags:
  - "inteligencia-artificial"
  - "argentina"
  - "investigacion"
  - "automatizacion"
pillar: "automatizacion-practica"
learning_level: "inicial"
sources:
  - "https://www.uba.ar/index.php/ubanoticias/noticias/1451"
  - "https://arxiv.org/html/2610.28539v1"
  - "https://www.ambito.com/tecnologia/cientificos-la-uba-descubrieron-una-paradoja-la-inteligencia-artificial-el-debate-la-confunde-n6351812"
automation_id: "blog:2026-12-03:que-descubrio-la-uba-al-poner-a-debatir-a-dos-modelos-de-ia"
slug: "que-descubrio-la-uba-al-poner-a-debatir-a-dos-modelos-de-ia"
draft: false
aliases: []
news: true
---

En una de las preguntas del estudio, dos inteligencias artificiales defendían versiones opuestas sobre los aviones supersónicos. Una sostenía que Estados Unidos ya tenía un mercado que regular en los años setenta. La otra decía que la política de entonces se limitaba a explorar si esos aviones eran viables. Quienes evaluaban el intercambio debían elegir qué afirmación era correcta. En la prueba en la que las personas volvieron a responder sobre la misma afirmación después de leer el debate, los aciertos pasaron del 41,3% al 57,6%. El beneficio apareció con menos regularidad cuando quien decidía era otro modelo de IA. [Estudio completo](https://arxiv.org/html/2610.28539v1)

El equipo del Laboratorio de Inteligencia Artificial de la Facultad de Derecho de la Universidad de Buenos Aires (UBA) subió el trabajo a arXiv, un repositorio de investigación, el 20 de octubre. El 2 de diciembre, la universidad difundió los resultados y confirmó que el equipo presentará el trabajo en NeurIPS, una conferencia de investigación en inteligencia artificial que comienza el 6 de diciembre en Australia. [Universidad de Buenos Aires](https://www.uba.ar/index.php/ubanoticias/noticias/1451) · [Ámbito](https://www.ambito.com/tecnologia/cientificos-la-uba-descubrieron-una-paradoja-la-inteligencia-artificial-el-debate-la-confunde-n6351812)

## Cómo pusieron a prueba a los árbitros

María Victoria Carro, Denise Alejandra Mester y sus coautores querían saber si confrontar argumentos ayuda a evaluar una respuesta sobre un tema que el árbitro conoce poco. Prepararon pares de afirmaciones, una correcta y otra incorrecta, sobre diez temas de ciencia y tecnología. En cada debate, dos instancias de Claude Opus 4.5, un modelo de Anthropic, la empresa detrás de Claude, defendieron posturas asignadas durante tres rondas. El equipo analizó las respuestas de 507 participantes y más de 75.000 decisiones de modelos. También probó otras formas de decidir, incluidas la discusión en grupo y la votación. [Método y resultados](https://arxiv.org/html/2610.28539v1)

## Qué pasó cuando una IA tomó la decisión

Los resultados cambiaron según el modelo y la forma de decidir. En una de las pruebas, GPT-5.2, un modelo de OpenAI, pasó del 84,9% al 90,4% de aciertos. Gemini 3 Flash, de Google, también subió en esa prueba, aunque la diferencia quedó dentro del margen de incertidumbre estadística. Y cuando los investigadores ampliaron de tres a siete el número de modelos en un panel, el cambio tampoco produjo una mejora estadísticamente clara. El resultado se refiere a preguntas con una respuesta comprobable y a los modelos y condiciones ensayados. [Resultados con modelos de IA](https://arxiv.org/html/2610.28539v1)

El estudio deja una pregunta práctica para quien quiera usar un segundo modelo como revisor. ¿Cuántos errores detecta y cuántas respuestas correctas cambia por una incorrecta? En un negocio que consulta sus ventas con IA, por ejemplo, se puede comprobar el resultado con el reporte original y medir esos dos efectos. Si de esa cifra depende cambiar un precio, la revisión puede quedar en manos de quien tiene acceso a los datos y decide el cambio. [Cómo aplica Tiendanube los permisos de cada usuario](/notas/tiendanube-lleva-las-ventas-al-chat-de-ia-y-limita-las-acciones-segun-cada-usuario/)
