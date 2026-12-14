---
schema_version: 1
title: "Cómo un sistema del MIT mejoró la precisión de una IA al elegir qué herramienta usar"
date: "2026-12-14T00:00:00-03:00"
description: "En una serie de pruebas de programación y planificación, AlgoPilot elevó la precisión promedio del modelo Qwen3-8B del 38,4% al 72,9%."
image: "/images/stock/como-un-sistema-del-mit-mejoro-la-precision-de-una-ia-al-elegir-que-herramienta-usar.jpg"
image_alt: "Foto de archivo del edificio 10 y la Gran Cúpula del MIT en Cambridge, Massachusetts"
tags:
  - "ia"
  - "investigacion"
  - "automatizacion"
  - "planificacion"
pillar: "automatizacion-practica"
learning_level: "inicial"
sources:
  - "https://news.mit.edu/2026/reasoning-system-guides-llms-choose-best-problem-solving-strategy-1210"
  - "https://arxiv.org/abs/2611.04079"
  - "https://www.infobae.com/tecno/2026/12/13/el-copiloto-de-la-ia-el-mit-desarrollo-un-sistema-que-decide-como-deben-pensar-los-modelos-de-lenguaje/"
automation_id: "blog:2026-12-14:como-un-sistema-del-mit-mejoro-la-precision-de-una-ia-al-elegir-que-herramienta-usar"
slug: "como-un-sistema-del-mit-mejoro-la-precision-de-una-ia-al-elegir-que-herramienta-usar"
draft: false
aliases: []
news: true
image_credit: {"source_url": "https://commons.wikimedia.org/wiki/File:MIT_Building_10_and_the_Great_Dome,_Cambridge_MA.jpg", "creator": "John Phelan, Wikimedia Commons", "license_url": "https://creativecommons.org/licenses/by/3.0/"}
---

Un equipo del Instituto Tecnológico de Massachusetts (MIT), Harvard y el laboratorio de investigación del MIT e IBM probó una forma de mejorar cómo resuelve problemas un modelo de inteligencia artificial. El sistema, llamado AlgoPilot, elige entre responder en lenguaje natural, escribir código o recurrir a un programa especializado. En las pruebas del equipo, la precisión promedio del modelo Qwen3-8B pasó del 38,4% con instrucciones directas al 72,9% con AlgoPilot. El MIT difundió los resultados el 10 de diciembre. El trabajo original se publicó en arXiv en noviembre. [Informe del MIT](https://news.mit.edu/2026/reasoning-system-guides-llms-choose-best-problem-solving-strategy-1210) · [Trabajo original](https://arxiv.org/abs/2611.04079)

## Qué hace el modelo y qué hace la herramienta

Supongamos que una pyme tiene dos vehículos, varios pedidos y horarios de entrega que cumplir. El modelo puede traducir esa descripción a una lista de paradas, capacidades y restricciones. Un programa de optimización puede entonces comparar recorridos de acuerdo con un objetivo, por ejemplo, reducir la distancia total. Si el modelo interpreta mal un horario, el programa trabajará con esa restricción equivocada. Por eso, elegir la herramienta y formular bien el problema son dos pasos distintos. [Trabajo original](https://arxiv.org/abs/2611.04079) · [Cobertura de Infobae](https://www.infobae.com/tecno/2026/12/13/el-copiloto-de-la-ia-el-mit-desarrollo-un-sistema-que-decide-como-deben-pensar-los-modelos-de-lenguaje/)

AlgoPilot tiene un componente que elige la estrategia, otro que da instrucciones para formular el problema cuando hace falta y un tercero que ejecuta la estrategia elegida. Los autores lo evaluaron en 13 conjuntos de pruebas con 66 tipos de problemas, desde ejercicios de programación hasta tareas de planificación. También encontraron que su sistema seguía mejorando el desempeño al reformular las consignas y al probarlo en tipos de problemas nuevos. [Resultados del estudio](https://arxiv.org/abs/2611.04079) · [Informe del MIT](https://news.mit.edu/2026/reasoning-system-guides-llms-choose-best-problem-solving-strategy-1210)

La mejora corresponde a esas pruebas. Para trasladarla a un proceso de trabajo hay que comprobar que el modelo interpreta bien las restricciones propias de ese proceso y que sus resultados sirven para tomar decisiones. Los autores también señalan que entrenar el sistema para incorporar nuevos métodos puede consumir muchos recursos y que el rendimiento puede cambiar al integrarlo con otro modelo. El próximo paso que plantean es combinar varias herramientas en un mismo problema. [Límites del estudio](https://arxiv.org/abs/2611.04079) · [Próximos pasos del equipo](https://news.mit.edu/2026/reasoning-system-guides-llms-choose-best-problem-solving-strategy-1210)
