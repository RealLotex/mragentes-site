---
schema_version: 1
title: "HSBC restringe las operaciones de agentes de IA en las cuentas de sus clientes"
date: "2026-12-18T00:00:00-03:00"
description: "El banco británico restringe las transacciones con agentes externos y propone reglas para los permisos. Cómo funciona un caso argentino."
image: "/images/stock/hsbc-restringe-las-operaciones-de-agentes-de-ia-en-las-cuentas-de-sus-clientes.jpg"
image_alt: "Foto de archivo de una sucursal de HSBC en un edificio de piedra en Porthmadog, Gales."
tags:
  - "ia"
  - "agentes"
  - "banca"
  - "fintech"
  - "privacidad"
pillar: "automatizacion-practica"
learning_level: "inicial"
sources:
  - "https://www.hsbc.com/news-and-views/views/hsbc-views/ai-agents-are-coming-safety-must-come-first"
  - "https://www.theguardian.com/business/2026/dec/17/hsbc-prevents-ai-agents-from-accessing-customer-accounts"
  - "https://www.fca.org.uk/consumers/using-personal-ai-agents"
  - "https://www.belo.app/agentic"
automation_id: "blog:2026-12-18:hsbc-restringe-las-operaciones-de-agentes-de-ia-en-las-cuentas-de-sus-clientes"
slug: "hsbc-restringe-las-operaciones-de-agentes-de-ia-en-las-cuentas-de-sus-clientes"
draft: false
aliases: []
news: true
image_credit: {"source_url": "https://commons.wikimedia.org/wiki/File:HSBC_Bank.jpg", "creator": "Peter_Glyn", "license_url": "https://creativecommons.org/publicdomain/zero/1.0/"}
---

HSBC, el grupo bancario británico, está impidiendo que agentes de inteligencia artificial de terceros operen en sus sistemas. David Rice, su director de IA, comunicó el 16 de diciembre que el banco mantendrá restringidas esas transacciones mientras evalúa cómo proteger a sus clientes y quién debe responder por los errores. Un agente puede encadenar tareas y actuar en nombre de una persona si tiene acceso a las herramientas necesarias. En una cuenta, eso puede convertir una instrucción mal entendida en una transferencia real. [HSBC](https://www.hsbc.com/news-and-views/views/hsbc-views/ai-agents-are-coming-safety-must-come-first) · [The Guardian](https://www.theguardian.com/business/2026/dec/17/hsbc-prevents-ai-agents-from-accessing-customer-accounts).

## Qué tendría que cambiar para que un agente pueda operar

Rice propone que el banco pueda identificar al agente y a quién lo opera, comprobar que el cliente lo autorizó y registrar lo que hizo. El permiso tendría que indicar qué acciones habilita, a qué cuentas alcanza, qué límites tiene y cuándo vence. Por ejemplo, autorizar a un asistente a preparar un pago a un proveedor le daría menos facultades que permitirle transferir dinero a cualquier destinatario. La posición es del banco, que también desarrolla sus propios agentes. [Propuesta de HSBC](https://www.hsbc.com/news-and-views/views/hsbc-views/ai-agents-are-coming-safety-must-come-first).

La Autoridad de Conducta Financiera, que supervisa los servicios financieros en el Reino Unido, advirtió en noviembre que usar un agente puede afectar la posibilidad de reclamar o recibir una compensación si algo sale mal. Entre los factores que importan están las condiciones de la cuenta y el acceso que se le dio al asistente. El regulador también señala que hay servicios de banca abierta que permiten compartir datos con autorización sin entregar la contraseña. [Guía de la autoridad británica](https://www.fca.org.uk/consumers/using-personal-ai-agents).

## Cómo se ve esa diferencia en Argentina

La fintech argentina belo documenta una conexión que permite consultar saldos y preparar transferencias o conversiones desde un asistente. Según la empresa, para mover dinero la persona tiene que aprobar la operación en la aplicación de belo, donde puede revisar el destino, el monto y la comisión. Es un ejemplo local de cómo se puede delegar la preparación y dejar el envío del dinero sujeto a una autorización aparte. [Documentación de belo](https://www.belo.app/agentic) · [Cobertura de MR Agentes](https://mragentes.com.ar/notas/belo-conecta-agentes-de-ia-con-cuentas-financieras-que-pueden-hacer-y-quien-aprueba-las-operaciones/).

Cada paso concede una facultad distinta. Consultar un saldo da acceso a datos privados, preparar un pago arma una operación que todavía se puede revisar y ejecutarlo mueve dinero. La decisión de HSBC pone el foco en quién autoriza ese último paso y quién responde cuando sale mal.
