# ASI:One demo script (3–5 minutes)

This is the sponsor demo: show the live hosted agent working inside an ASI:One conversation. The separate browser prototype walkthrough is in `DEMO-SCRIPT.md`.

Agent profile: https://agentverse.ai/agents/details/agent1q297a4fxscs4ssmpw24zwj0nsfjlqvpwqnmhljs7dd99u3tndlrcgmldvlp/profile

Search for **PactoRastro Scope Agent** in ASI:One. If it is not discoverable or the conversation cannot complete the task, do not present this script as a completed demo; first fix the discovery/runtime blocker.

## English narration and prompt

**0:00–0:30 — The job**  
“PactoRastro helps freelancers review whether a new client request changes an agreed written scope. It identifies exact matches, possible revisions, and possible additions. The person makes the final decision.” Show the agent name and profile, without opening account settings.

**0:30–1:00 — Start the task**  
Send this sample in one ASI:One message:

```text
AGREED SCOPE:
- Build a landing page
- Add a contact form
- Include two revision rounds

NEW REQUEST:
- Include two revision rounds
- Build an English version
- Change the contact form
- Add an analytics dashboard

HOURS: 4
RATE: 25 USD/h
QUOTE IN: COP
```

**1:00–2:15 — Review the result**  
Point out the exact text match, the possible form revision (shared words are only a review hint), and the two possible additions. Show the estimate from user-supplied hours and rate. If the dated Frankfurter currency reference returns, say it is a reference conversion, not a payment quote; the request sends only the three-letter currency pair. If that lookup fails, note that the USD estimate remains available.

**2:15–2:50 — Turn it into a client conversation**  
Show the neutral draft note and explain that it asks both parties to confirm the extra work, time, price, and date before work starts. Do not call it a contract or legal decision.

**2:50–3:35 — Spanish input**  
Send a second short sample with `ALCANCE ACORDADO`, `SOLICITUD NUEVA`, `HORAS`, `TARIFA`, and `COTIZAR EN`; point out that the reply follows the Spanish marker. Use only the fictional example below:

```text
ALCANCE ACORDADO:
- Diseñar una página de inicio
- Añadir un formulario de contacto

SOLICITUD NUEVA:
- Añadir una versión en inglés
- Cambiar el formulario de contacto

HORAS: 4
TARIFA: 25 USD/h
COTIZAR EN: COP
```

**3:35–4:15 — Privacy and limits**  
“The comparison code does not retain the scope text or write it to logs. Agentverse and ASI:One still process conversations under their own terms, so do not send confidential client material. The comparison is deterministic and cannot understand synonyms or interpret contract obligations. Confirm the original agreement with the client.”

## Recording checklist

- Record the real ASI:One conversation and keep the full video between 3 and 5 minutes.
- Use only these fictional sample scopes and rates; do not show real client information.
- Keep browser tabs, email addresses, authentication screens, account menus, credentials, and one-time codes out of frame.
- Show the agent's response in ASI:One, not a mockup or the separate browser prototype.
- Do not imply that a currency reference is a guaranteed quote or that the agent gives legal advice.
- Save the final video beside this repository as `demo.mp4` and add its public link to the final submission after review.


## Narración en español

**0:00–0:30 — El problema**  
«PactoRastro ayuda a freelancers a revisar si una solicitud nueva de un cliente cambia el alcance que ya habían acordado por escrito. Señala coincidencias exactas, posibles revisiones y posibles añadidos. La persona decide qué hacer.»

**0:30–1:00 — Iniciar la revisión**  
Envía este ejemplo ficticio en un solo mensaje de ASI:One:

AGREED SCOPE:
- Build a landing page
- Add a contact form
- Include two revision rounds

NEW REQUEST:
- Include two revision rounds
- Build an English version
- Change the contact form
- Add an analytics dashboard

HOURS: 4
RATE: 25 USD/h
QUOTE IN: COP

**1:00–2:15 — Leer el resultado**  
Señala la coincidencia exacta, la posible revisión del formulario y los dos posibles añadidos. Explica que las palabras compartidas solo sirven como pista para revisar. Muestra que la estimación usa las horas y la tarifa escritas por quien consulta. Si aparece la conversión fechada de Frankfurter, aclara que es una referencia y no un precio de pago; el agente solo envía el par de monedas. Si la consulta falla, sigue disponible el cálculo en USD.

**2:15–2:50 — Preparar la conversación con el cliente**  
Muestra el borrador neutral y explica que propone confirmar el trabajo extra, el tiempo, el precio y la fecha antes de empezar. No lo presentes como contrato ni como decisión jurídica.

**2:50–3:35 — Entrada en español**  
Envía un ejemplo breve en español. Señala que la respuesta usa el idioma indicado:

ALCANCE ACORDADO:
- Diseñar una página de inicio
- Añadir un formulario de contacto

SOLICITUD NUEVA:
- Añadir una versión en inglés
- Cambiar el formulario de contacto

HORAS: 4
TARIFA: 25 USD/h
COTIZAR EN: COP

**3:35–4:15 — Privacidad y límites**  
«El código del agente no guarda la solicitud en una base de datos aparte ni incluye su texto en los registros propios de la aplicación. ASI:One y Agentverse procesan la conversación según sus propios términos. Usa ejemplos ficticios o elimina datos identificables y evita compartir información confidencial de clientes. La comparación es determinista, no entiende sinónimos y no interpreta obligaciones contractuales. Confirma el alcance original con el cliente.»

**Subtítulos en inglés**  
La sección anterior “English narration and prompt” sirve como traducción para subtítulos. Conserva los límites del agente y no afirmes que es asesoría legal ni que la conversión garantiza una cotización.
