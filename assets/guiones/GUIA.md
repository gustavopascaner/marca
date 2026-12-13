# Guía de los 20 guiones para reels (paso 5c de /marca)

10 de **venta** y 10 **orgánicos**, sacados de la propuesta de valor del cliente. Los graba el cliente a cámara o en audio (para /motion o /edicion). El archivo final lo lee el cliente: **solo títulos y guiones**.

## Fuentes (en este orden)
1. `<work>/web.json`: `dolor`, `promesa`, `metodo`, `para_quien`, `sobre`, `faq`, `cierre`, `contacto`.
2. La propuesta de valor original y `IDENTIDAD.md` (tono y adjetivos).
   Si la marca no tiene landing (no hay `web.json`): usar `<work>/textos.json` (rubro, frase, pilares) y los guiones de sus videos anteriores (`*/.work/script.json`), que muestran su tono y sus temas.
3. Si existe la carpeta del cliente: los videos y guiones que ya tiene (nombres de carpetas, `.srt`, `LEEME.md`, otros `guiones_*.md`), para **no repetir temas**.

## Voz
- Primera persona del profesional, voseo, frases cortas que se dicen de corrido (nada de frases de folleto).
- Le habla a **una** persona del público (`para_quien`), con su género si la propuesta lo deja claro.
- 35 a 50 s cada uno: 90 a 130 palabras.
- La presentación usa el nombre y el título **tal cual** aparecen en el material («Soy <Nombre Apellido>, <título>»). Si no hay título, solo el nombre y qué hace.

## Venta (10)
Estructura (la que trae consultas):
1. **Escena concreta del dolor**, en una línea: algo que la persona vive tal cual («Son las dos de la mañana y…», «Llamaste a su trabajo para decir que…»). Nunca arrancar con el nombre ni con «Hola».
2. Dos o tres frases con detalles cotidianos de esa escena.
3. Un reencuadre o normalización («No fracasaste: …», «Es muy común que…»).
4. Presentación: nombre, título y la oferta de la propuesta (el servicio, grupo, programa o consulta que figura en el material).
5. Lo que diferencia al profesional, si la propuesta lo dice (p. ej. «no te voy a decir si dejarlo o quedarte»).
6. Cierre con pedido concreto y en tono humano: «Si te sentiste identificada, escribime», «Escribime y te cuento cómo empezar».

Variedad obligatoria entre los 10:
- Cada uno ataca un dolor o escena distinta (sacar de `dolor`, `para_quien` y lo que se deduzca de ellos).
- 2 responden objeciones de la `faq` («¿Tengo que…?», «¿Qué pasa en la primera sesión?»).
- 1 de fecha, si en las próximas 6 semanas hay alguna que toque al público (fiestas, vacaciones, vuelta a clases, Día de la Madre…).
- 1 que le hable a un público vecino, solo si la propuesta lo menciona (p. ej. «familias» además de «parejas»).

## Orgánicos (10)
Estructura:
1. Gancho que frena el scroll, cambiando de tipo: pregunta («¿Te pasa que…?»), escena, frase que la persona piensa entre comillas, mito, error común.
2. La explicación de por qué pasa, simple.
3. Una herramienta, un primer paso o un reencuadre que se pueda aplicar hoy.
4. Cierre suave, de una línea («Si querés trabajarlo, escribime»). Sin presentación completa.

Que cubran los pilares del `metodo` y lo que se ve en `dolor`, sin repetir el tema de un guion de venta.

## Nunca
- Inventar cifras, porcentajes, años de experiencia, títulos, precios, resultados ni testimonios (tampoco «lo que más me dicen mis pacientes es…» si no está en el material: usar «mi idea es que…»).
- Prometer resultados de salud, curas o plazos; diagnosticar.
- Nombrar redes, @usuarios, teléfonos o links (el contacto lo pone la pauta o la bio).
- Usar datos de otros clientes o de otra marca.

## Formato del archivo (`<carpeta>/<slug>_MARCA/guiones_<slug>.md`)
```markdown
# Guiones para reels

## Para venta

### 1. <Título corto>

<guion en párrafos cortos, uno por idea>

---

### 2. …

## Orgánicos

### 11. …
```
- **Solo títulos y guiones.** Sin etiquetas («Gancho», «CTA», «Venta/Valor»), sin ideas visuales, sin indicaciones de grabación, sin notas ni dudas para revisar, sin introducción.
- Las dudas (algo que el cliente tiene que confirmar, un público nuevo, la fecha) van a Gus en el chat al entregar, nunca en el archivo.
- Antes de entregar: `grep -nE 'CTA|Gancho|Ojo|Nota|Idea visual|^>' guiones_<slug>.md` no tiene que devolver nada.
