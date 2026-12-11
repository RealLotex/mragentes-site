# Arquitectura editorial

## Objetivo

Escribí para un público argentino. Cubrí las noticias de inteligencia artificial más importantes del mundo y de Argentina. Priorizá avances científicos y técnicos comprobables, resultados de investigación, legislación, fallos, políticas públicas y cambios que afecten el trabajo, los derechos, la economía o el uso de la tecnología. La relevancia de una noticia depende del hecho y de sus consecuencias. Explicá los sistemas e instituciones extranjeras para lectores de Argentina y mencioná los efectos locales cuando estén documentados.

Compará al menos cinco candidatos por impacto, novedad, alcance, utilidad y evidencia. Buscá en medios argentinos, incluidos iProUP, El Cronista/Infotechnology, Ámbito, La Nación Tecnología e ITSitio, y en medios internacionales y especializados. Leé fuentes originales y fuentes independientes. Para ciencia, verificá el artículo o prueba, la evaluación independiente y qué sigue abierto. Para legislación y fallos, abrí el texto oficial y distinguí el proyecto, la aprobación, la entrada en vigor y las apelaciones cuando corresponda.

Cubrí un lanzamiento, producto, inversión o evento institucional sólo si hay una consecuencia importante demostrable para lectores, trabajadores o empresas. Tratá los comunicados y los casos del proveedor como afirmaciones interesadas. Descartá notas que dependan de material promocional, promesas de venta o invitaciones a contratar. Usá un tono periodístico y evitá los enlaces comerciales con seguimiento. Incluí los enlaces que el lector necesita para verificar la información.

Preferí las noticias de las últimas 48 horas y ampliá la ventana cuando haya un avance importante aún sin cubrir o una novedad verificable que lo aclare. Separá la fecha del hecho de la fecha de publicación. Consultá las notas recientes para evitar repetir temas. Registrá los cinco candidatos con enlace, ambas fechas, consecuencia y motivo de selección o descarte. Elegí la mejor historia verificable y publicá.

MR Agentes publica una noticia de IA por día para atraer lectores a la web y a sus perfiles de
Facebook e Instagram. La publicación parte de un hecho verificable y cuenta su historia: los
protagonistas, los antecedentes, cómo se llegó a la noticia y qué cambia. El tono es natural,
profesional y accesible. El contenido aporta contexto y explicación para ganar lectores,
favorecer el descubrimiento en buscadores y dar a conocer la mirada práctica de MR Agentes.

La calidad editorial no bloquea la publicación diaria. Actualidad, citas dentro del cuerpo,
estilo y extensión son recomendaciones del prompt que administra el propietario.

Usá fotografías reales del hecho, de archivo o de una biblioteca con licencia verificable, como Wikimedia Commons, Pexels o Unsplash. Priorizá fotos del hecho o del protagonista. Cuando uses una foto de contexto, identificala como tal. Toda portada debe incluir image_credit con creator, source_url y license_url, además de un texto alternativo fiel. Registrá el autor tal como aparece en la fuente, o como desconocido si el archivo así lo indica. Nunca uses una imagen generada con IA.

## Un modelo, un comando, un pipeline

```mermaid
flowchart LR
    A[Codex a las 05:00: investiga y redacta] -->|JSON + JPG/PNG| B[editorial_release.py]
    B -->|un commit y PR| C[CI + merge protegido]
    C --> D[deploy.yml]
    D --> E[GitHub Pages]
    E --> F[health gate]
    F --> G[Facebook + Instagram]
    F --> H[Web Push]
```

La automatización editorial corre en Codex Cloud una vez por día a las 05:00 de `America/Cordoba`.
La skill
`mragentes-editorial-publisher` sólo define investigación, estilo y el formato de entrada. El
modelo entrega un JSON y una imagen; no decide los pasos Git.

`scripts/automation/editorial_release.py` es la única autoridad de entrega. Desde el
checkout de la corrida hace `git fetch`, crea un worktree temporal en `/var/tmp` desde
`origin/main`, valida la entrada, agrega un único hecho a la cola, crea la nota y la portada,
renderiza el anuncio vertical y escribe el manifiesto y el informe. Escanea secretos, prepara
sólo esas seis rutas, crea un commit, envía `automation/editorial/YYYY-MM-DD` y abre un PR a
`main`. Usa la sesión `gh` del sistema operativo; ningún token entra al repositorio o al JSON.

El script acepta fuentes de cualquier fecha y ya consumidas, cuerpos sin la URL primaria y
fotografías de cualquier resolución. Conserva el texto y adapta un resumen largo a los 160
caracteres del front matter; también limita los títulos derivados para la cola y el PR sin
recortar el título publicado. La fuente primaria queda registrada en los metadatos. El crédito fotográfico aparece en el pie de foto y en el manifiesto.
Los enlaces repetidos se deduplican y las etiquetas se adaptan al formato de Hugo. Rechaza
JSON inválido, URLs inseguras, archivos dañados o demasiado grandes y artefactos duplicados.
Una rama existente sin PR o un efecto remoto incierto
produce `needs_review`. Una nota completa de la fecha produce `skipped_valid`. El comando no
informa `published:` hasta que el PR se haya integrado y el despliegue y sus jobs externos hayan
terminado. La fecha local de las notas nuevas se fija a las 00:00 para que Hugo las incluya en
la publicación de las 05:00.

## Datos y responsables

| Dato | Autoridad |
|---|---|
| Hecho, redacción y elección de imagen | Codex, según la skill editorial |
| Cola, nota, portada, anuncio, manifiesto e informe | `editorial_release.py` |
| CI, merge protegido y Pages | GitHub Actions |
| Publicación en Facebook e Instagram | `deploy.yml`, job `publish_meta` |
| Notificación Web Push | `deploy.yml`, job `notify_push`, y Cloudflare Worker |

`.automation/schedules/editorial.json` documenta la tarea nativa. `.automation/github/editorial-egress.json`
documenta el límite de entrega del script. No hay otro cron, servicio permanente ni workflow de
ingesta editorial. Los registros nativos antiguos de blog, social y recuperación están pausados.

## Después del PR

`.github/workflows/ci.yml` prueba contratos Python y JavaScript.
`.github/workflows/automation-intake.yml` sólo admite `automation/editorial/**` y compara el SHA
aprobado por CI con el PR antes de integrarlo. Tras el merge, despacha `deploy.yml` para ese rango
exacto. GitHub Pages publica la web. El health gate espera la URL y la imagen públicas antes de
autorizar Meta o push.

Meta permanece en el environment `meta-testing`. Su entrega reconcilia publicaciones previas y
conserva checkpoints por plataforma. Cloudflare usa un `eventId` estable para deduplicar push.
Si Facebook está confirmado e Instagram falla, sólo se recupera Instagram; un resultado incierto
se investiga antes de repetir. El frontend y la autoridad de Pages no cambian.

## Web Push

- `assets/js/push.js`: suscripción y baja iniciadas por la persona.
- `static/sw.js`: recepción y apertura segura de la notificación.
- `cf_worker.js`: validación, persistencia y envío idempotente.

`PUSH_SUBS` admite claves `sub:v1:<sha256>` y claves HTTPS legacy hasta completar su migración
perezosa. Los suscriptores no viven en Git.

## Reacciones y lectura de notas

El script de lectura de cada nota consulta el Worker de métricas en
`/api/metrics/v1/reactions/<slug>`. D1 conserva una reacción revocable por nota e
identificador del navegador. La migración `0002_note_reactions.sql` actualiza el
total en la misma operación que guarda o quita una reacción. La interfaz muestra
el puntaje de base de la nota más ese total.

La lectura en voz alta usa una voz en español instalada en el dispositivo. El
reproductor calcula la duración y la posición de la barra a partir del texto.
Los saltos de 15 segundos reanudan en la palabra correspondiente al tiempo estimado.

Para desplegar el contador, aplicá la migración a la base existente
`mragentes_metrics` y después actualizá `mragentes-metrics` mediante el conector
de Cloudflare.
