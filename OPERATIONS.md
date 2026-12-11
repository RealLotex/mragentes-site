# Operación editorial

## Servicio esperado

La tarea activa está programada todos los días a las 05:00 de `America/Argentina/Cordoba`.
Publica una nota cada día y prefiere hechos de las últimas 48 horas. La calidad editorial no bloquea la
publicación diaria. El propietario administra su estándar mediante el prompt de la tarea.
`skipped_valid` sólo corresponde a una nota del día ya registrada en main. Si hay un error
técnico o un estado remoto incierto, informa `needs_review`. Una nota integrada genera una publicación en Facebook,
una publicación en Instagram y un push luego de que la web esté disponible.

La tarea activa corre en Codex Cloud. Parte de un checkout limpio de `origin/main` y comprueba
el permiso con `gh api repos/RealLotex/mragentes-site --jq .permissions.push`. El archivo
`.automation/schedules/editorial.json` conserva los datos del registro histórico, que configuraba
una conversación nueva, la zona `America/Cordoba` y el modelo `gpt-6-luna`. El entorno de la
corrida lo determina la tarea activa en Codex.

## Qué hace cada corrida

1. El modelo investiga una noticia de IA y sus antecedentes. Puede cubrir avances científicos,
   legislación, fallos, seguridad, robótica o cambios en el trabajo y la economía. Abre la
   fuente original; medios como iProUP ayudan a encontrar hechos, no sustituyen la verificación.
2. Redacta una sola nota que ubique pronto al lector y reconstruya la historia, sus antecedentes
   y su importancia, con fuentes y una foto acreditada. Guarda JSON e imagen fuera del
   repositorio. El ejemplo de formato está en
   `.agents/skills/mragentes-editorial-publisher/assets/note-template.md`.
3. Ejecuta `python3 scripts/automation/editorial_release.py --input /var/tmp/nota.json --image /var/tmp/portada.jpg`.
   El comando controla idempotencia, validación, worktree, seis artefactos, commit, push y PR.
   Espera hasta que termine el despliegue y los envíos externos. Sólo `published:` confirma
   publicación; una URL de PR por sí sola no es el resultado final.
4. GitHub ejecuta CI, merge protegido y `deploy.yml`. Pages publica la nota. Después del health
   gate, los jobs `publish_meta` y `notify_push` hacen los efectos externos.

El modelo no abre ni modifica ramas a mano. No hay segundo intento programado ni otra tarea
social independiente. El script no llama directamente a Meta o Cloudflare.

## Estilo editorial

Escribí para un público argentino. Cubrí las noticias de inteligencia artificial más importantes del mundo y de Argentina. Priorizá avances científicos y técnicos comprobables, resultados de investigación, legislación, fallos, políticas públicas y cambios que afecten el trabajo, los derechos, la economía o el uso de la tecnología. La relevancia de una noticia depende del hecho y de sus consecuencias. Explicá los sistemas e instituciones extranjeras para lectores de Argentina y mencioná los efectos locales cuando estén documentados.

Compará al menos cinco candidatos por impacto, novedad, alcance, utilidad y evidencia. Buscá en medios argentinos, incluidos iProUP, El Cronista/Infotechnology, Ámbito, La Nación Tecnología e ITSitio, y en medios internacionales y especializados. Leé fuentes originales y fuentes independientes. Para ciencia, verificá el artículo o prueba, la evaluación independiente y qué sigue abierto. Para legislación y fallos, abrí el texto oficial y distinguí el proyecto, la aprobación, la entrada en vigor y las apelaciones cuando corresponda.

Cubrí un lanzamiento, producto, inversión o evento institucional sólo si hay una consecuencia importante demostrable para lectores, trabajadores o empresas. Tratá los comunicados y los casos del proveedor como afirmaciones interesadas. Descartá notas que dependan de material promocional, promesas de venta o invitaciones a contratar. Usá un tono periodístico y evitá los enlaces comerciales con seguimiento. Incluí los enlaces que el lector necesita para verificar la información.

Preferí las noticias de las últimas 48 horas y ampliá la ventana cuando haya un avance importante aún sin cubrir o una novedad verificable que lo aclare. Separá la fecha del hecho de la fecha de publicación. Consultá las notas recientes para evitar repetir temas. Registrá los cinco candidatos con enlace, ambas fechas, consecuencia y motivo de selección o descarte. Elegí la mejor historia verificable y publicá.

Una edición adicional sólo se prepara por pedido explícito del propietario con
`--edition <identificador>` (por ejemplo, `--edition iol-mcp`). Conserva la fecha real,
la nota diaria y el límite de seis rutas; usa una rama y un informe propios con el sufijo
del identificador. Repetir el mismo identificador no crea otra entrega; si pertenece a otra
nota, devuelve `needs_review`. No uses --edition en la corrida diaria ni para eludir un
resultado remoto incierto. No se agrega otra tarea programada.

Usá fotografías reales del hecho, de archivo o de una biblioteca con licencia verificable, como Wikimedia Commons, Pexels o Unsplash. Priorizá fotos del hecho o del protagonista. Cuando uses una foto de contexto, identificala como tal. Toda portada debe incluir image_credit con creator, source_url y license_url, además de un texto alternativo fiel. Registrá el autor tal como aparece en la fuente, o como desconocido si el archivo así lo indica. Nunca uses una imagen generada con IA.

La nota se escribe para una persona que no conoce el tema. Debe permitir reconstruir qué pasó,
quiénes participaron, cómo se llegó a la noticia y qué cambia. El interés se sostiene con
información nueva, ejemplos y explicaciones, con libertad de tono, extensión y estructura.
Se adaptan recursos de los guiones de YouTube: cumplir la promesa del título desde la apertura,
desarrollar una pregunta central, avanzar mediante causas y consecuencias y resolver al cierre.
Los hechos conocidos se cuentan pronto; las escenas y los giros se apoyan en las fuentes.

El reconocimiento de MR Agentes se construye con análisis práctico útil y enlaces internos
pertinentes. Los títulos descriptivos, las entidades claras y las respuestas integradas en el
relato ayudan a lectores y buscadores a comprender el contenido. Son objetivos editoriales,
sin cuotas ni validadores de calidad. La referencia completa está en
`references/editorial-contract.md` de la skill. El prompt de la tarea nativa y su copia en
`.automation/schedules/editorial.json` contienen las mismas instrucciones.

Estas pautas orientan la redacción y no autorizan omitir el día. El publicador admite una
fuente anterior o reutilizada, un cuerpo sin la URL primaria y una portada pequeña válida.
El resumen se adapta automáticamente al límite de 160 caracteres de los metadatos; el cuerpo
y el título publicado conservan su extensión. Los controles de JSON, URLs públicas, archivos
válidos, secretos, idempotencia y confirmación de entrega siguen siendo técnicos.

## Verificación y recuperación

Si la terminal de la corrida programada no responde, verificá si la instancia terminó de iniciar.
Cuando la instancia figure conectada, volvé a comprobar el acceso a la terminal. Consultá el
informe, la rama y el PR en modo lectura antes de deducir el estado de la edición. La lectura
desde el conector y la verificación de escritura con `gh` son comprobaciones distintas. Si la
búsqueda integrada falta y el shell funciona, consultá por HTTPS medios y fuentes originales.

- `python3 scripts/automation/editorial_release.py --input ... --image ... --dry-run` prepara y
  valida los seis archivos en un worktree temporal; muestra su ruta y no crea PR.
- `python3 -m pytest -q` y `npm test` ejecutan las suites locales. CI vuelve a ejecutarlas antes
  del merge. El build de Hugo ocurre en el pipeline de Pages.
- Si el script informa que la rama de la fecha existe con un PR abierto, usar ese PR. Si existe
  sin PR, revisar la rama; no crear otra publicación para el mismo día.
- Un error de CI deja el PR abierto para corregirlo. El intake sólo integra el SHA que aprobó CI.
- Si Pages o el health gate fallan, reejecutar el mismo `deploy.yml` después de corregir la causa.
- Si Meta o push informan un resultado incierto, reconciliar los IDs y logs antes de reintentar.

El environment de GitHub `meta-testing` limita las credenciales de Facebook e Instagram. La aplicación de
Meta sigue en modo testing; no es producción abierta. `meta-preflight.yml` ejecuta
`scripts.social.meta_preflight` con Graph `v26.0` y sólo operaciones GET-only. Tras un despliegue,
verificar los checkpoints de Facebook e Instagram y el resultado de `notify_push`.

Para Cloudflare, confirmar la versión activa informada por Cloudflare y los bindings
`PUSH_SUBS` y `NOTIFICATION_COORDINATOR`. Las 8 suscripciones históricas pueden incluir claves
`https://` legacy; conservarlas mientras se migran a `sub:v1:<sha256>`.

Los registros `mr-agentes-blog`, `mr-agentes-social-diario` y
`mr-agentes-recuperaci-n-social` permanecen pausados. No agregar otro cron para compensar una
falla de esta tarea: corregir el comando o el PR identificado por fecha.

Las notas nuevas llevan la fecha local a las 00:00 para que Hugo no las oculte como futuras
durante la publicación de las 05:00. Las notas anteriores fechadas al mediodía siguen siendo
válidas. Si un despliegue se interrumpe después del merge, identificar el rango exacto y
repetir `deploy.yml` sólo después de verificar que los efectos externos aún no se enviaron.
