# PactoRastro Scope Agent

![tag:innovationlab](https://img.shields.io/badge/innovationlab-3D8BD3)
![tag:hackathon](https://img.shields.io/badge/hackathon-5F43F1)

PactoRastro ayuda a comparar el alcance escrito y acordado con una solicitud nueva del cliente. Separa coincidencias exactas, posibles revisiones por palabras compartidas y posibles puntos nuevos. Puede estimar horas × tarifa indicada por la persona y, si se solicita, consultar una tasa de referencia fechada. La persona revisa cada resultado; el agente no decide si un trabajo está incluido en el contrato o se puede cobrar.

El flujo principal está pensado para una conversación de ASI:One mediante Agent Chat Protocol (ACP). El sitio público es un prototipo independiente y local-first para testers: https://pactorastro.ardent-kid-9099.chatgpt.site

## Cómo probarlo en ASI:One

Envía ambos bloques en un solo mensaje y escribe un entregable por línea:

```text
ALCANCE ACORDADO:
- Diseñar una página de inicio
- Añadir un formulario de contacto
- Incluir dos rondas de revisión

SOLICITUD NUEVA:
- Añadir una versión en inglés
- Cambiar el formulario de contacto

HORAS: 4
TARIFA: 25 USD/h
COTIZAR EN: COP
```

También acepta los encabezados en inglés (`AGREED SCOPE`, `NEW REQUEST`, `HOURS`, `RATE`, `QUOTE IN`). Incluye un encabezado o marcador en español para recibir la respuesta en español; si hay empate, responde en inglés. Las horas, la tarifa y la moneda de destino son opcionales.

## Qué hace

- Normaliza mayúsculas, tildes y puntuación para buscar coincidencias exactas por línea.
- Sugiere revisar una posible modificación cuando hay al menos dos palabras de contenido compartidas y el índice de Jaccard es 0,45 o más.
- Presenta solicitudes sin coincidencia como posibles puntos nuevos para revisión humana.
- Calcula estimaciones con aritmética decimal y rechaza horas o tarifas no positivas.
- Puede consultar una tasa pública de referencia de Frankfurter. Solo envía los tres caracteres de las monedas, nunca el texto del alcance ni el importe; muestra la fecha y advierte sobre cargos y tasas propias de cada banco o procesador.
- Redacta una nota neutral para pedir que ambas partes confirmen alcance, tiempo, precio y fecha antes de empezar.

La comparación es determinista, no una clasificación generada por IA. No entiende sinónimos ni contexto contractual. Las palabras compartidas son una pista para revisar, no una conclusión legal ni de precio.

## Ejecución local

Usa Python 3.10 o posterior y un entorno virtual. Instala `requirements.txt` y configura `AGENT_SEED` mediante un gestor seguro de secretos antes de ejecutar `python agent.py`. No guardes la semilla en el repositorio, el chat, el historial de comandos ni en archivos de texto plano. Si el runtime local lo requiere, también puedes configurar `AGENT_PORT` y `AGENT_ENDPOINT`.

## Despliegue como Hosted Agent de Agentverse

Usa `hosted_agent.py` en el Hosted Code Editor de Agentverse (pestaña Build). Agentverse administra la identidad y el runtime del agente alojado; no pegues una semilla ni sobrescribas la identidad del agente alojado. El editor admite el protocolo de chat de `uagents` y el paquete `requests` usado para la consulta opcional de moneda. Inicia el agente desde su tablero y luego completa el perfil y los ajustes para que se pueda encontrar.

El agente alojado se desplegó en Agentverse el 17 de diciembre de 2026 y actualmente está Running. Perfil público: https://agentverse.ai/agents/details/agent1q297a4fxscs4ssmpw24zwj0nsfjlqvpwqnmhljs7dd99u3tndlrcgmldvlp/profile. El alias generado es `@blank-agent-977`; la dirección estable del agente es `agent1q297a4fxscs4ssmpw24zwj0nsfjlqvpwqnmhljs7dd99u3tndlrcgmldvlp`. Este repositorio no contiene semillas ni claves privadas.

## Privacidad y límites

El código no persiste el texto recibido ni lo escribe en los logs. Agentverse y ASI:One procesan las conversaciones de acuerdo con sus propios términos y políticas de retención; no pegues credenciales, datos bancarios ni información confidencial de clientes. La consulta de moneda transmite solo los códigos de moneda a Frankfurter. Las tasas son referencias, no cotizaciones de pago.

Es una ayuda operativa de redacción, no asesoría legal, fiscal ni financiera. Confirma el acuerdo original, el contexto, el importe y las fechas con el cliente.

## Estado de la candidatura

A 17 de diciembre de 2026, el prototipo público está publicado y el agente alojado en Agentverse está Running. El panel de Merry Shipmas confirma 2/2 reseñas dadas, 2/2 recibidas y 1/1 mejora vinculada. El código fuente está en el [repositorio público de GitHub](https://github.com/sepsopitufoxD/pactorastro). La candidatura oficial aún no se ha enviado y falta grabar el video obligatorio de ASI:One de 3–5 minutos. Este avance no confirma premios ni ingresos.


## Trabajo previo, herramientas, licencias y uso de IA

- **Trabajo previo:** Las versiones 1–3 de PactoRastro se crearon durante Merry Shipmas 2026. La v3 incorpora comentarios de testers e instrucciones de publicación y ejecución en este repositorio. Los ejemplos usan alcances y tarifas ficticios. No se incluyen datos de clientes.
- **Herramientas de desarrollo:** Python 3.10 o posterior, GitHub, GitHub Actions/Pages, ChatGPT Sites, Agentverse Hosted Agents, Agent Chat Protocol (ACP), ASI:One y la API de tasas de referencia de Frankfurter.
- **Dependencias directas del runtime:** [`uagents`](https://github.com/fetchai/uAgents) usa la licencia Apache-2.0. [`requests`](https://github.com/psf/requests) usa Apache-2.0. Ambas aparecen en `requirements.txt`. La biblioteca estándar de Python se rige por la [Python Software Foundation License](https://docs.python.org/3/license.html). Las dependencias se instalan mediante pip y no se incluyen copiadas en este repositorio.
- **Herramientas de IA:** OpenAI Codex (GPT-6 Luna) ayudó con el código, la depuración, la documentación bilingüe y el texto del producto. ASI:One es la interfaz conversacional del agente alojado. La comparación de alcances y los cálculos son lógica determinista de Python. Este repositorio no entrena un modelo ni usa un modelo generativo para clasificar cambios de alcance.
- **Licencia del proyecto:** Este repositorio no incluye un archivo `LICENSE` independiente. La persona propietaria conserva los derechos del proyecto. Las licencias indicadas siguen aplicándose a sus respectivos paquetes.


Plantillas gratuitas de cambios y respuesta al cliente: https://project83781.websitepublisher.ai/free-templates.html
