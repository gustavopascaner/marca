---
name: marca
description: Crea la identidad visual de la marca de un cliente (paleta, tipografías, estilo, subtítulos, voz) a partir de su PROPUESTA DE VALOR, la guarda como brand.json para las skills /motion y /edicion entrega un video de presentación de la marca para el cliente (locución y música fijas que piden feedback, placas con sus textos, su paleta y sus tipografías), una landing page estática con la propuesta de valor, que sube a Hostinger por FTP, un PDF de presentación con la misma propuesta (CTA a WhatsApp con QR) y 20 guiones para reels (10 de venta y 10 orgánicos) listos para mandarle al cliente. Usar cuando el usuario escribe /marca con un texto o archivo, o pide "armá la marca de este cliente", "identidad visual para…", "marca nueva desde la propuesta de valor", "la landing / el sitio de <cliente>" (`/marca web <slug>`), "el PDF de <cliente>" (`/marca pdf <slug>`), "guiones para <cliente>" (`/marca guiones <slug>`) o "subí la web de <cliente>" (`/marca subir <slug>`, todas en landing.misterrobot.net/<slug>/).
---

# /marca — propuesta de valor → identidad visual + video de muestra + landing + PDF + guiones + publicación

Hablarle a Gus en español rioplatense, corto. **Una sola propuesta, directo** (no ofrecer alternativas): decidir y ejecutar; Gus ajusta después.
`MSK` = `~/.claude/skills/motion` (motor y `brand.py`). `PY` = `$MSK/.venv/bin/python -I` (si no existe, `python3 -I`). `MK` = `~/.claude/skills/marca`.
Las marcas viven en `~/.config/motion/brands/<slug>/` y las leen **/motion** (`render.js`, `look.js`) y **/edicion** (`brand.js`): el formato tiene que ser exactamente el de abajo.
**Repo compartido:** esa carpeta es el repo privado `gustavopascaner/marcas-clientes` (Gus y su editor). Solo viaja la definición de la marca (brand.json, IDENTIDAD.md, logo, fuentes); la web, el PDF, los videos y los guiones quedan en `<slug>_MARCA/` y **nunca** van al repo. Mandarina queda fuera (`.gitignore`). Antes de crear o tocar una marca: `bash $MK/scripts/repo_marcas.sh bajar`. Cada vez que se guarda o cambia una marca: `bash $MK/scripts/repo_marcas.sh subir <slug>` (sube solo esa carpeta). Si avisa conflicto o falta de conexión, decírselo a Gus en una línea y seguir con el resto: la marca queda guardada local.

## 0 · Entrada
- Primero `bash $MK/scripts/repo_marcas.sh bajar` (así `brand.py list` ve también las marcas que creó el editor).
- La propuesta de valor (texto o archivo). Opcional: logo, colores, tipografías existentes, carpeta del cliente, **audio con la voz del cliente** (para clonarla: ver *Voz del cliente*).
- **Nombre** del profesional/marca: sacarlo del texto. Si no está, es lo único que se pregunta (una sola vez). `slug` = **siempre `nombre-apellido`** del profesional (primer nombre + primer apellido), en minúsculas, sin tildes ni ñ (`n`), sin títulos (Dr., Dra., Lic.) ni nombre de consultorio/marca: "Dra. María Laura Gómez Pérez" → `maria-gomez`. Es también la carpeta y la URL (`landing.misterrobot.net/<slug>/`). Si el texto no trae apellido, preguntarlo. Si `brand.py list` ya tiene ese slug, avisar y preguntar si se pisa o se crea `<slug>-v2`.
- **Si trae logo o colores: respetarlos.** Logo → `$PY $MSK/scripts/brand.py colors <logo>` y mirarlo (estilo, peso, serif o no); la paleta parte de ahí y solo se completa lo que falte. Tipografías dadas → usarlas (Google Fonts por nombre).
- **Logo: solo para la landing y el PDF, nunca en los videos** (ni en la presentación, ni en /motion ni en /edicion: no poner `logo_video` en brand.json ni `"logo": true` en config.json). En los videos sirve solo de referencia para colores y estilo.
- **Logo con fondo de color (no transparente):** nunca como un cuadrado chico sobre el fondo claro. Recortarlo al contenido y poner en brand.json `"logo_fondo": "#hex"`, con el color exacto de su borde (mirar los píxeles: `brand.py colors` puede dar un tono apenas distinto y se nota la unión). Así la barra de la landing y la franja de la portada del PDF van de ese color y el logo sale más grande, sin que se note el recorte.
- Carpeta de trabajo = la del archivo o el directorio actual. Salida: `<carpeta>/<slug>_MARCA/`.

## 1 · Leer la propuesta (en la cabeza, sin escribirlo largo)
Extraer: a quién le habla, qué dolor resuelve, la promesa, el método o los pilares, qué lo diferencia, el tono (cercano / experto / enérgico / sereno / premium) y 3 adjetivos de personalidad. De ahí sale todo; anotarlos en IDENTIDAD.md.

## 2 · Diseñar
Criterio: que se vea **de ese cliente y no de otro**. Correr `$PY $MSK/scripts/brand.py list` y no repetir la combinación de color de acento + tipografía display de una marca existente.
- **Colores** (hex): `dark` (fondo oscuro, texto sobre claro; se usa solo de vez en cuando), `light` (fondo claro, nunca blanco puro; es el fondo principal de los videos), `accent` (el color de la marca, resalta), `accent2` (secundario, contrasta con accent), `mute` (gris del tono de la paleta, textos secundarios). El color tiene que salir del sector y del tono, no del default (evitar azul genérico de salud si el tono es cálido, naranja si es sereno, etc.). Contraste: `light` sobre `dark` ≥ 7; `accent` usable como fondo con texto `dark` o `light` ≥ 3.
- **Tipografías** (Google Fonts): `display` (títulos: personalidad), `body` (lectura), `mono` (datos/kicks). **Solo 3 tipografías: no hay tipografía de acento** (ni itálica ni manuscrita; nunca agregar `accent` en `fonts`). Referencia de pares: `$PY $MSK/scripts/brand.py fonts`. Display en mayúsculas (`upper: true`, `leading` 0.9–0.95) para tonos enérgicos/directos; en minúsculas (`upper: false`, `leading` 1.0) para cálidos/serenos/premium.
- **Estilo**: `shapes` = `blobs` (orgánico) · `rings` · `dots` · `clean`; `grid` true para técnico/datos; `radius` 10–48 (más redondo = más amable); `grain` true.
- **Subtítulos**: `on: true`, `upper` como el display si es enérgico, `size` 62–68.
- **Voz**: según quién es la persona de la marca (del texto: "soy psicóloga" → mujer; "soy kinesiólogo" → hombre; si es una empresa o no se sabe, mujer). Guardarla en brand.json como `"voice": {"id": "mujer"}` o `{"id": "hombre"}` (así /motion la usa sin preguntar). **Si Gus pasó audio del cliente**, después del paso 3 se clona (ver *Voz del cliente*) y esa voz reemplaza a mujer/hombre.
- **Motor de los videos** (lo usa /motion en todos los videos de la marca, salvo pedido puntual): elegir uno según el tono y el rubro y guardarlo en brand.json como `"motion": {"modo": "<placas|libre|bang|dibujo>", "estilo": "<slug>"}` (`dibujo`: slug de los 83 estilos; `bang`: una de las direcciones de `$MK/assets/presentacion/bang/`). `placas` = catálogo de placas con datos y tipografía (institucional, directo); `bang` y `dibujo` llevan siempre `estilo`. **Si el cliente eligió el estilo en IDEAS** (viene en el `motion` del brand.json), es ese y no se cambia. `libre` = protagonista ilustrado dibujado en canvas (cálido, metáforas); `bang` = motion gráfico de producto, cámara y tipografía cinética (tecnología, clínicas, enérgico); `dibujo` = ilustración con textura de papel, pintada en uno de 83 estilos (cálido, humano, premium; elegir el estilo en `$MSK/reference/dibujo-estilos.md` mirando 2–3 miniaturas de `$MSK/vendor/claude-drawing/docs/thumbs/` y que respete la paleta). Si no hay un motivo claro, no poner `motion` (queda el default de Gus). Decirle a Gus en una línea cuál se eligió y por qué; cambiarlo después: `$PY $MSK/scripts/brand.py modo <slug> <modo> [estilo]`.

## 3 · Guardar
1. `~/.config/motion/brands/<slug>/brand.json` (si hay logo, copiarlo ahí como `logo.png`/`logo.svg` y poner `"logo": "logo.png"`; si no, `null`):
```json
{"name":"<Nombre visible>",
 "colors":{"dark":"#","light":"#","accent":"#","accent2":"#","mute":"#"},
 "fonts":{"display":{"family":"…","weight":800,"upper":true,"stretch":"100%","tracking":"-0.02em","leading":0.95},
          "body":{"family":"…","weight":700},"mono":{"family":"…"}},
 "logo":null,
 "style":{"grain":true,"grid":false,"shapes":"blobs","radius":36,"progress":false},
 "captions":{"on":true,"upper":false,"size":64},
 "motion":{"modo":"dibujo","estilo":"editorial"},
 "notes":"<1 línea de uso: qué color manda, qué evitar>"}
```
2. `$PY $MSK/scripts/brand.py setup <slug>` → baja las fuentes y chequea contraste. Corregir todos los ⚠️ (ajustar el hex, no ignorarlos) y repetir.
3. `IDENTIDAD.md` en la carpeta de la marca (≤ 15 líneas): idea de la marca en una frase, los 3 adjetivos, cada color con su rol, las tipografías y por qué, qué evitar. **Sin usuario de redes, sin títulos, credenciales ni resultados que no estén en el texto.**
4. Si hay carpeta del cliente: `$PY $MSK/scripts/brand.py remember "<carpeta>" <slug>` (así /motion y /edicion la detectan solas).
5. `bash $MK/scripts/repo_marcas.sh subir <slug> "marca nueva: <slug>"` → la marca queda en el repo compartido.

**Fondos de los videos:** predominan los claros (`light`), con `accent` y el `dark` solo eventualmente; los videos nunca van todos oscuros ni con el mismo fondo repetido. Elegir una paleta que funcione bien sobre `light`.

## 4 · Video de presentación de la marca (audio fijo, textos del cliente)
**Sale en el estilo que eligió el cliente** (`brand.json → motion`): `scripts/presentacion.py` toma la plantilla de `$MK/assets/presentacion/<dibujo|bang>/<estilo>` (28 estilos, los mismos que muestra la galería de IDEAS), la tiñe con su paleta y le pone sus tipografías y textos. Sin estilo, o con uno sin plantilla, salen las placas de siempre (`--placas` las fuerza; `--tono` y `--estilo` son solo de las placas).
**Voz:** usa la de la marca. Hay 12 ya grabadas en `assets/locucion/voces/<id de ElevenLabs>/` (Argentina, México y Colombia, mujer y hombre; las de México y Colombia dicen el texto de «tú», `script_tu.json`) y no gastan. Los textos que se escriben para el cliente siguen ese trato (`voz.json → trato`). Sumar una voz: generar la locución con `tts.py` y guardar `voice.mp3`, `words.json` y `voz.json`; para ofrecerla en IDEAS, también en `src/lib/looks.ts`.
**Si la marca tiene la voz del cliente clonada** (`brand.json → voice.clone`), `muestra.py` genera la locución con esa voz (mismo texto fijo, ≈ 700 caracteres de ElevenLabs): la presentación es la prueba del clon. Sin clon, usa el audio grabado y no gasta.
Todo lo fijo vive en `$MK/assets/` y **no se toca por cliente**: `locucion/` (voz Agustina, ElevenLabs eleven_v4, 45 s; la anterior en v2 quedó en `locucion_v2_respaldo/`: saluda, dice que es la propuesta de identidad visual, pide mirar colores, tipografías y movimiento, y pide feedback; sin nombre del cliente), `musica/` (tema fijo licenciado), `story.js` (8 placas sincronizadas con la locución) y `scenes.js` (placas a medida `paleta` y `tipos`, que muestran los colores con su hex y las tipografías de títulos y lectura con su nombre).
Por cliente solo se escribe `<carpeta>/<slug>_MARCA/.work/textos.json`, con textos **sacados de la propuesta de valor** (cortos; nunca cifras, testimonios ni @usuarios inventados):
```json
{"rubro":"<qué hace, 1–3 palabras>", "nombre":["<Nombre>","<Apellido o resto>"],
 "frase":["<idea central>","<en 2–3 líneas>","<la última se resalta>"],
 "titulo":"<frase corta del cliente para mostrar la tipografía de títulos>",
 "cuerpo":"<frase del cliente de 1–2 líneas para la de lectura>",
 "pilares":["<pilar 1>","<pilar 2>","<pilar 3>"]}
```
Correr: `python3 -I $MK/scripts/muestra.py "<work>" <slug> --tono=<energico|calido|institucional|humor|sobrio> --out="<carpeta>/<slug>_MARCA/presentacion_<slug>.mp4"` (≈ 1 min: copia lo fijo, look nuevo, hoja, render y mezcla con `mix.py` de motion). `--estilo=<slug>` fija el estilo de /motion (`papel`, `liquido`… en `$MSK/scripts/estilos.js`) cuando el automático no se parece a la referencia del cliente (p. ej. sale oscuro; por defecto tienen que predominar los fondos claros). El ✗ de "concept" de la dirección de motion **se ignora acá**; el resto se corrige. Con `--solo-hoja` corta antes del video.
Mirar `<work>/sheet.jpg`: textos que no entran, colores que se pierden contra el fondo, contraste flojo → corregir textos.json o brand.json y volver a correr. La hoja queda copiada al lado del video (`hoja_<slug>.jpg`).
Cambiar la locución (solo si Gus lo pide): editar `assets/locucion/script.json`, `$PY $MSK/scripts/tts.py $MK/assets/locucion` y revisar que las palabras que usa `story.js` en `w('…')` sigan estando.

## Voz del cliente (clon en ElevenLabs)
Se usa al crear la marca (si Gus pasó audio) o sola sobre una marca existente: `/marca voz <slug>` + audio (o "cloná la voz de <cliente>").
1. Antes de subir nada, una sola línea a Gus: confirmar que el cliente autorizó clonar su voz (lo exigen las reglas de ElevenLabs). Es la única pregunta.
2. Audio: idealmente 1–3 min de la persona sola, sin música ni otras voces (sirven notas de WhatsApp, mp3/wav/m4a o un video). Si hay dudas del material: `python3 -I $MK/scripts/voz.py <slug> <audios…> --solo-preparar` (no gasta) muestra los segundos útiles.
3. `python3 -I $MK/scripts/voz.py <slug> <audio1> [audio2 …]` → crea el clon (Instant Voice Clone) y lo guarda en `brand.json → voice` con los ajustes de clon (similitud y fuerza del clon 1.0, estabilidad 0, sin `language_code`); el anterior queda en `voice_prev`. Después, `repo_marcas.sh subir <slug> "voz clonada: <slug>"`. Si ya había clon frena: `--reemplazar` crea uno nuevo (el viejo **no** se borra en ElevenLabs; borrarlo solo si Gus lo pide). 401 = la clave necesita el permiso *Voices: Write* (Gus lo agrega en elevenlabs.io → Developers → API Keys).
4. Re-render de la presentación con la voz nueva: `muestra.py` con el mismo `<work>` y `--out` de antes (si el work ya tenía otro clon, agregar `--cambiar-voz`). Si la marca no tiene work todavía, escribir `textos.json` como en el paso 4. Mandar el MP4 y decir el voice_id.
5. Desde ahí /motion usa esa voz sola en todos los videos de la marca.
**/podcast no se toca nunca**: usa siempre la voz de Gus, fija en su propio script; nada de esta sección la cambia.

## 5 · Landing page (después del video)
Una sola página estática que vende la propuesta de valor, con la marca recién creada. También sola sobre una marca existente: `/marca web <slug>` (+ propuesta o material del cliente).
Plantilla fija (`$MK/assets/web/base.css` + `scripts/landing.py`): colores, tipografías (autoalojadas, sin Google), forma (`shapes`, `radius`, `grid`, `grain`) y mayúsculas salen de brand.json; el script ajusta solo el contraste del resaltado, botones y textos secundarios. Por cliente solo se escribe `<carpeta>/<slug>_MARCA/.work/web.json` (formato completo en el docstring de `landing.py`):
- **Textos sacados de la propuesta**, voseo y en la voz del cliente (1.ª persona si es un profesional). Recorrido: `hero` (promesa + 1 palabra resaltada con `*así*`) → `dolor` (3 cosas que vive su cliente) → `promesa` → `metodo` (pilares/pasos) → `para_quien` → `sobre` → `faq` → `cierre` (CTA). Todo es opcional menos `hero` y `cierre`: omitir el bloque si la propuesta no lo sostiene antes que rellenar.
- **Nunca inventar**: cifras, años de experiencia, títulos, testimonios, precios, @usuarios, teléfonos ni direcciones. `contacto` solo con datos que estén en el material; sin WhatsApp ni email los botones van a `#contacto` y el script avisa → pedírselo a Gus en una línea al entregar.
- Una palabra resaltada por título como mucho; CTA concreto ("Agendá una entrevista", no "Saber más").
Correr: `python3 -I $MK/scripts/landing.py "<work>/web.json" <slug> --out="<carpeta>/<slug>_MARCA/web" [--foto=<foto del profesional>]`. Si la marca tiene logo va en la barra (con `logo_fondo`, barra de ese color y logo más grande); con `--foto` aparece en "sobre".
Mirar `web_desktop.png` y `web_mobile.png` (quedan al lado de `web/`): títulos que se cortan feo, bloques vacíos o muy largos, scroll horizontal (avisa) → corregir web.json y volver a correr.
La carpeta `web/` (index.html, styles.css, fonts/, img/, favicon.svg) se sube tal cual a cualquier hosting.

## 5b · PDF de presentación (después de la landing)
La misma propuesta que la web, en placas **verticales 9:16 (1080×1920)** porque se lee en el celular, para mandar por WhatsApp o email (**no es una guía**: mismos textos, otro formato). **Sin texturas** (ni grano ni nada que la landing no tenga): se ve igual que la web. También solo: `/marca pdf <slug>`.
Usa **el mismo `web.json`** (una placa por bloque; las preguntas, de a 4 por placa) y los mismos colores y tipografías que la landing (`landing.tema`), con la plantilla `$MK/assets/web/pdf.css`. Lo único que se suma al web.json, en `contacto`:
- `"mensaje_pdf"`: el texto precargado del WhatsApp que sale del PDF, distinto del de la web para que el cliente sepa de dónde le llegó (p. ej. "Hola Sofía, vi tu presentación y quiero info sobre el próximo taller."). Sin él usa `mensaje` y avisa.
**CTA** (lo arma el script, en la última placa): botón con el link `wa.me/<número>?text=<mensaje_pdf>` (sin WhatsApp, email), **QR del mismo link** (`scripts/qr.py`, sin dependencias) y el número escrito; en el pie de las placas del medio, el WhatsApp con link; en el pie de la última, la URL de la landing (`landing.misterrobot.net/<slug>/`, `--como=<carpeta>` si se publicó con otro nombre, `--url=` para otra web, `--sin-url` para no ponerla). Sin WhatsApp ni email sale sin botón ni QR y avisa → pedírselo a Gus.
Correr: `python3 -I $MK/scripts/pdf.py "<work>/web.json" <slug> --out="<carpeta>/<slug>_MARCA/propuesta_<slug>.pdf" [--foto=<foto>]` (≈ 3 s; arma `<work>/pdf/` y renderiza con Chrome). Verifica solo que el link del CTA quede clickeable y avisa si algún texto se sale de su placa.
Mirar `propuesta_<slug>.jpg` (todas las placas en grilla, de a 4 por fila): títulos que se pisan con la forma de la portada, placas sobrecargadas o que no entran a lo alto → acortar en web.json (sin cambiar la web, o volver a correr las dos). Si el PDF lleva la URL de la landing y todavía no está publicada, avisarle a Gus antes de que lo mande.

## 5c · 20 guiones para reels (después del PDF)
10 de venta y 10 orgánicos, adaptados a la propuesta de valor, para que el cliente los grabe (cámara o audio para /motion y /edicion). También solo sobre una marca existente: `/marca guiones <slug>` (+ carpeta del cliente si la hay).
Leer y seguir **`$MK/assets/guiones/GUIA.md`** (estructura de venta y de orgánicos, voz, qué no inventar, formato). Lo escribe Claude, sin script: sale de `<work>/web.json`, la propuesta e `IDENTIDAD.md`, y no repite temas de videos o guiones que el cliente ya tenga en su carpeta.
Salida: `<carpeta>/<slug>_MARCA/guiones_<slug>.md`, **versión para el cliente: solo títulos y guiones** (sin «Gancho», «CTA», notas, ideas visuales ni dudas). Las dudas para confirmar van a Gus en el chat.

## 6 · Publicar en Hostinger (FTP)
Todas las landings viven en **un solo subdominio compartido**, cada cliente en su carpeta: `https://landing.misterrobot.net/<slug>/`. Solo cuando Gus lo pide (`/marca subir <slug>`, "subí la web de…"): publicar es hacia afuera, así que **antes de cada subida o baja decir la URL y esperar el sí**.
- **Hosting** (común a todos, en el repo): `$MK/assets/hosting.json` (host, usuario FTP, dominio; sin contraseña), así quien hace pull de la skill ya lo tiene. Para cambiarlo solo en una compu: `subir.py config --host=… --user=… --dominio=…` (escribe `~/.config/motion/hosting.json`, que pisa al del repo); para cambiarlo para todos, editar el del repo y commitear. `dir` = `.` porque la cuenta FTP ya entra en la carpeta del subdominio.
- **Contraseña** (una vez por compu; todos usan la misma cuenta FTP): nunca por el chat ni en archivos. La carga **la persona en su terminal** (bloque `bash` para que lo corra): `python3 -I $MK/scripts/subir.py clave` → Llavero de macOS, servicio `marca-ftp`; la pide el Llavero dos veces (si zsh dice `event not found`, se escribió en la terminal y no en esa pregunta: Ctrl+C y de nuevo). Si la pegan en el chat, no usarla: pedir que la cambien en hPanel y la carguen con `clave`. Cada uno sube desde su compu sin pisarse: el registro de lo publicado vive en el servidor.
- **Publicar / actualizar**: `python3 -I $MK/scripts/subir.py <slug> "<carpeta>/<slug>_MARCA/web"` (la primera vez antes `--prueba`: conecta y muestra qué haría sin tocar nada). Va por FTPS y **sincroniza**: sube solo lo nuevo o cambiado, borra lo que ese cliente ya no usa y nunca toca la carpeta de otro. Las tipografías van a `_fonts/` (una sola copia aunque las usen varios clientes; se borran solas cuando nadie las usa). El registro de qué subió cada cliente está en el servidor (`.landings.json`), así que funciona igual desde cualquier compu. Al final abre la URL y confirma que se ve.
- `subir.py lista` → clientes publicados con fecha y URL. `subir.py bajar <slug>` → despublica (borra solo lo que subió el script; primero `--prueba` y el OK de Gus).
- Otra URL que el slug: `--como=<carpeta>`. Si la carpeta ya existe y no la subió el script, o es de otro cliente, frena: `--forzar` solo con el OK de Gus.
- Errores: "no acepta FTPS" → `--sin-tls` solo si Gus lo autoriza (la contraseña viaja sin cifrar). "Rechazó usuario o contraseña" → revisar la cuenta FTP en hPanel o volver a cargar la clave. "No muestra la versión nueva" → caché: esperar o purgar en hPanel. Sin SSL → hPanel → Seguridad → SSL. **Error 525** = misterrobot.net pasa por Cloudflare y Hostinger no tiene certificado para ese subdominio: instalarlo en hPanel → Seguridad → SSL (si falla, poner el registro en Cloudflare como "DNS only", emitir y volver a activar el proxy).

## 7 · Entregar
Mandar el MP4 de presentación, `web_desktop.png`, el PDF (`propuesta_<slug>.pdf`) y los guiones (`guiones_<slug>.md`) con `SendUserFile` y responder corto: nombre y slug, voz (por defecto o clon + voice_id), paleta (hex + rol en una línea), tipografías, la idea de la marca en una frase, dónde quedó (`~/.config/motion/brands/<slug>`, la landing en `<slug>_MARCA/web/`, el PDF y los guiones al lado), las dudas de los guiones si las hay, qué falta para publicarla (contacto, foto; si ya se subió, la URL) y que la marca ya la usan `/motion` y `/edicion`. Si Gus pide cambios: `repo_marcas.sh bajar`, editar brand.json, `brand.py setup`, `repo_marcas.sh subir <slug> "ajuste: <slug>"` y re-render de la muestra, la landing y el PDF (no hace falta reescribir story.js).
