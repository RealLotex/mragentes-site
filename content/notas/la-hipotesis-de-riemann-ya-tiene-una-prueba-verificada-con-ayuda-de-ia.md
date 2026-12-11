---
schema_version: 1
title: "La hipótesis de Riemann ya tiene una prueba verificada con ayuda de IA"
date: "2026-12-10T00:00:00-03:00"
description: "Levent Alpöge desarrolló la demostración con Claude. El Instituto Clay reconoció el avance y explicó qué queda por evaluar."
image: "/images/stock/la-hipotesis-de-riemann-ya-tiene-una-prueba-verificada-con-ayuda-de-ia.jpg"
image_alt: "Fotografía histórica en blanco y negro del matemático Bernhard Riemann"
tags:
  - "inteligencia-artificial"
  - "investigacion"
  - "matematicas"
  - "ciencia"
pillar: "automatizacion-practica"
learning_level: "inicial"
sources:
  - "https://www.claymath.org/news/millennium-prize-problems-update/"
  - "https://alpo.ge/remark.pdf"
  - "https://www.sciencenews.org/article/riemann-hypothesis-solved-math-ai"
  - "https://github.com/leanprover-community/riemann-hypothesis"
  - "https://www.claymath.org/millennium/riemann-hypothesis/"
  - "https://www.claymath.org/millennium-problems/rules/"
automation_id: "blog:2026-12-10:la-hipotesis-de-riemann-ya-tiene-una-prueba-verificada-con-ayuda-de-ia"
slug: "la-hipotesis-de-riemann-ya-tiene-una-prueba-verificada-con-ayuda-de-ia"
draft: false
aliases: []
news: true
image_credit: {"source_url": "https://commons.wikimedia.org/wiki/File:Georg_Friedrich_Bernhard_Riemann.jpeg", "creator": "Autor desconocido, Wikimedia Commons", "license_url": "https://creativecommons.org/publicdomain/mark/1.0/"}
---

El 20 de noviembre, el matemático Levent Alpöge publicó una demostración de la hipótesis de Riemann, uno de los problemas que más tiempo llevaba abierto en matemáticas. La desarrolló con ayuda de Claude, el asistente de inteligencia artificial de Anthropic. Equipos independientes confirmaron la corrección de la prueba mediante un verificador matemático. El 4 de diciembre, el Instituto Clay, que ofrece un millón de dólares por resolver el problema, reconoció la importancia histórica del resultado y dijo que seguirá de cerca el trabajo para entender la demostración. [Anuncio de Alpöge](https://alpo.ge/remark.pdf) · [Science News](https://www.sciencenews.org/article/riemann-hypothesis-solved-math-ai) · [Instituto Clay](https://www.claymath.org/news/millennium-prize-problems-update/)

## Qué tiene que ver con los números primos

Los números primos, como 2, 3, 5 o 7, sólo se pueden dividir exactamente por 1 y por sí mismos. Aparecen cada vez más separados a medida que se avanza entre los números, aunque a veces se agrupan y a veces dejan tramos largos sin ninguno. Los matemáticos saben estimar cuántos primos hay por debajo de un número dado. En 1859, Bernhard Riemann encontró que la distancia entre esa estimación y el conteo real estaba ligada a los puntos donde una función, la zeta, vale cero. Su hipótesis dice que todos los ceros que interesan para esa pregunta se alinean en una misma recta. Demostrarlo da un control mucho más preciso sobre cuánto puede desviarse el conteo de primos de la estimación. [El problema, explicado por el Instituto Clay](https://www.claymath.org/millennium/riemann-hypothesis/) · [Manuscrito de 1859](https://www.claymath.org/collections/riemanns-1859-manuscript/)

## Cómo se pudo verificar una prueba tan larga

Alpöge contó que guio a Claude hacia una combinación de ideas matemáticas a partir de un caso más sencillo. El asistente propuso pasos del argumento y trabajó con Lean, un programa que comprueba demostraciones escritas en un lenguaje formal. Una afirmación sólo pasa esa comprobación si se deduce de las premisas y los resultados anteriores mediante reglas precisas. Eso permite que otro equipo compruebe si la cadena completa llega al enunciado correcto. La comunidad de Lean publicó el código y analiza también qué supuestos se usaron para verificarlo. [Relato de Alpöge](https://alpo.ge/remark.pdf) · [Proyecto de verificación y revisión](https://github.com/leanprover-community/riemann-hypothesis)

Queda un segundo trabajo. Una demostración formal puede ser correcta y aun así resultar demasiado extensa para que un lector vea qué idea resolvió el problema. Los matemáticos están reorganizando el material, conectándolo con trabajos previos y buscando una explicación que otros puedan enseñar y reutilizar. [Trabajo de la comunidad de Lean](https://github.com/leanprover-community/riemann-hypothesis) · [Science News](https://www.sciencenews.org/article/riemann-hypothesis-solved-math-ai)

El premio tiene su propio trámite. Las reglas de Clay exigen que la solución se publique en un medio científico que cumpla sus criterios, que pasen al menos dos años desde esa publicación y que el resultado tenga aceptación general en la comunidad matemática. La novedad de Riemann es que la comprobación formal ya se pudo hacer. El trabajo que sigue puede revelar cuáles de las ideas que permitieron llegar hasta ahí sirven para resolver otros problemas. [Reglas del premio](https://www.claymath.org/millennium-problems/rules/) · [Actualización del Instituto Clay](https://www.claymath.org/news/millennium-prize-problems-update/)
