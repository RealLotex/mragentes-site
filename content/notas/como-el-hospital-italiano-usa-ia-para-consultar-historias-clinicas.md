---
schema_version: 1
title: "Cómo el Hospital Italiano usa IA para consultar historias clínicas"
date: "2026-12-02T00:00:00-03:00"
description: "TANA GPT busca datos en la historia clínica e indica su origen cuando puede. Qué vieron los médicos que lo probaron en una guardia porteña."
image: "/images/stock/como-el-hospital-italiano-usa-ia-para-consultar-historias-clinicas.png"
image_alt: "Ilustración generada con IA de una médica que consulta registros clínicos en una computadora"
tags:
  - "inteligencia-artificial"
  - "argentina"
  - "salud"
  - "automatizacion"
pillar: "automatizacion-practica"
learning_level: "inicial"
sources:
  - "https://www.itsitio.com/ar/eventos/de-la-salud-a-la-robotica-los-casos-argentinos-que-aws-destaco-en-reinvent-2026/"
  - "https://www1.hospitalitaliano.org.ar/hiba/es/news/tana-gpt-inteligencia-artificial-al-servicio-de-nuestra-historia-clinica-electronica"
  - "https://journals.sagepub.com/doi/10.3233/SHTI250813"
  - "https://pubmed.ncbi.nlm.nih.gov/40775831/"
automation_id: "blog:2026-12-02:como-el-hospital-italiano-usa-ia-para-consultar-historias-clinicas"
slug: "como-el-hospital-italiano-usa-ia-para-consultar-historias-clinicas"
draft: false
aliases: []
news: true
---

En una guardia, el dato que busca un médico puede estar en un análisis reciente, en el informe de una cirugía o en una nota escrita durante otra consulta. El Hospital Italiano de Buenos Aires incorporó TANA GPT, un asistente de inteligencia artificial que permite hacerle una pregunta a la historia clínica electrónica y, cuando está disponible, ver el registro que respalda la respuesta. Amazon Web Services, la división de servicios en la nube de Amazon, destacó el caso en su conferencia re:Invent, según informó ITSitio el 30 de noviembre. El proyecto venía de antes y ya se había probado en la guardia de adultos. [Hospital Italiano de Buenos Aires](https://www1.hospitalitaliano.org.ar/hiba/es/news/tana-gpt-inteligencia-artificial-al-servicio-de-nuestra-historia-clinica-electronica) · [ITSitio](https://www.itsitio.com/ar/eventos/de-la-salud-a-la-robotica-los-casos-argentinos-que-aws-destaco-en-reinvent-2026/)

## De abrir varias pantallas a hacer una pregunta

El equipo de Informática en Salud del hospital partió de un problema cotidiano. Una alergia puede figurar en un campo propio de la historia clínica, mientras que otros antecedentes están escritos en párrafos dentro de los informes. Para reunir ambos datos, el profesional tenía que recorrer distintas partes del expediente. El asistente se abre como una ventana de conversación dentro de la historia clínica del paciente, en la misma pantalla donde ya trabaja el médico.

Una pregunta posible es «¿Qué medicamentos figuran en el registro y dónde quedaron asentados?». El programa interpreta la consulta, elige dónde buscar y redacta una respuesta con lo que encuentra. Según el hospital, puede consultar listados de problemas, alergias, medicamentos, resultados de laboratorio y partes quirúrgicos. Si la respuesta identifica el documento de origen, el médico puede abrirlo y comprobar si el resumen recoge el contexto completo. [Cómo funciona TANA GPT](https://www1.hospitalitaliano.org.ar/hiba/es/news/tana-gpt-inteligencia-artificial-al-servicio-de-nuestra-historia-clinica-electronica)

## Qué pasó en la guardia

Cinco médicos usaron el asistente durante dos semanas de noviembre de 2024. Agustín Segalini y sus colegas del Hospital Italiano informaron 58 interacciones para 54 pacientes en un estudio publicado en agosto de 2025. En las entrevistas, los participantes contaron que buscar así les resultaba, en general, más rápido que revisar el expediente a mano. También señalaron demoras en algunas respuestas y el tiempo que seguía llevando corroborarlas. La prueba observó cómo encajaba el asistente en la rutina. Medir el ahorro de tiempo o el efecto sobre las decisiones clínicas quedó fuera de su alcance. [Estudio del Hospital Italiano](https://journals.sagepub.com/doi/10.3233/SHTI250813) · [Fecha y ficha en PubMed](https://pubmed.ncbi.nlm.nih.gov/40775831/)

Si un equipo quiere comprobar si un asistente le ahorra trabajo, la unidad de medida es la consulta completa. En ese tiempo entran la espera, la lectura del resumen y la comprobación del registro. La misma pregunta aparece al automatizar la lectura de facturas. Encontrar un importe lleva poco cuando está bien marcado. Resolver una discrepancia lleva más si hay que rastrear de qué comprobante salió. [El caso de Xtract y MODO](/notas/xtract-y-modo-como-una-empresa-argentina-automatiza-la-lectura-de-facturas/)
