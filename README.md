# PactoRastro Scope Agent

![tag:innovationlab](https://img.shields.io/badge/innovationlab-3D8BD3)
![tag:hackathon](https://img.shields.io/badge/hackathon-5F43F1)

PactoRastro helps freelancers compare an agreed written scope with a new client request. It labels exact text matches, possible revisions based on shared words, and possible new items. It can estimate hours × a user-provided rate and, on request, fetch a dated currency reference rate. The person reviews every result; the agent does not decide whether work is contractual or billable.

The primary workflow is an ASI:One conversation over the Agent Chat Protocol (ACP). The public site is a separate local-first prototype for reviewers: https://pactorastro.ardent-kid-9099.chatgpt.site

Agentverse public profile: https://agentverse.ai/agents/details/agent1q297a4fxscs4ssmpw24zwj0nsfjlqvpwqnmhljs7dd99u3tndlrcgmldvlp/profile. Project avatar: `assets/pactorastro-avatar.png`.

## Try it in ASI:One

Send both blocks in one message, with one deliverable per line:

```text
AGREED SCOPE:
- Design a landing page
- Add a contact form
- Include two revision rounds

NEW REQUEST:
- Add an English version
- Change the contact form

HOURS: 4
RATE: 25 USD/h
QUOTE IN: COP
```

Spanish headers are also accepted (`ALCANCE ACORDADO`, `SOLICITUD NUEVA`, `HORAS`, `TARIFA`, `COTIZAR EN`). Include a Spanish header or marker to receive Spanish output; ties default to English. Hours, rate, and target currency are optional.

## What it does

- Normalizes case, accents, and punctuation before checking exact line matches.
- Suggests a possible revision only when at least two content words overlap and the Jaccard score is at least 0.45.
- Lists unmatched requests as possible new items for human review.
- Calculates estimates with decimal arithmetic and rejects non-positive hours or rates.
- Optionally fetches a public Frankfurter reference rate. It sends only the three-letter currency pair, never the scope text or amount, and displays the rate date and a fee warning.
- Drafts a neutral client note that asks both parties to confirm scope, time, price, and date before work starts.

The comparison is deterministic, not a generative-AI classification. It cannot understand synonyms or contract context. Shared vocabulary is a review hint, not a legal or pricing conclusion.

## Run locally

Use Python 3.10 or later and a virtual environment. Install `requirements.txt`, then provide `AGENT_SEED` through a secure secrets manager before running `python agent.py`. Keep the seed out of source control, chat, shell history, and plain-text files. `AGENT_PORT` and `AGENT_ENDPOINT` may be configured for the local runtime when needed.

## Deploy as an Agentverse Hosted Agent

Use `hosted_agent.py` in the Agentverse Hosted Code Editor (Build tab). Agentverse manages the hosted identity and runtime; do not paste a seed or overwrite the hosted agent's identity. The editor supports the `uagents` chat protocol and the `requests` package used for the optional currency lookup. Start the hosted agent from its dashboard, then complete its profile and discoverability settings.

The hosted agent was deployed in Agentverse on 17 December 2026 and is currently Running. Its public profile is linked above. The generated handle is `@blank-agent-977`; the stable agent address is `agent1q297a4fxscs4ssmpw24zwj0nsfjlqvpwqnmhljs7dd99u3tndlrcgmldvlp`. No seed or private key is included in this repository.

## Privacy and limits

The agent code does not persist incoming scope text or write it to logs. Agentverse and ASI:One process conversations under their own terms and retention policies, so do not paste credentials, bank details, or confidential client information. A currency lookup transmits only the currency pair to Frankfurter. Exchange rates are references, not payment quotes.

This is an operational writing aid, not legal, tax, or financial advice. Confirm the original agreement, context, amount, and dates with the client.

## Submission status

As of 17 December 2026, the public prototype is live, and the hosted Agentverse agent is Running. The Merry Shipmas final entry was submitted with v3 on 17 December 2026 at 19:47 COT under receipt `PACTORASTRO-SCOPE-AGENT-R1`. The submitted link is the public prototype. The source repository and public Agentverse profile are linked above. No demo video was attached. The 3–5 minute ASI:One walkthrough for the Fetch.ai sponsor prize has not been recorded or submitted. No prize or revenue is confirmed.

See `ASI-ONE-DEMO-SCRIPT.md` for the requested sponsor walkthrough.

### Demo snapshot — 17 December 2026, 16:38 COT

The public agent answered in ASI:One through ACP. In a Spanish scope-change example it identified Google Calendar booking integration as a new item, calculated 3 × US$35 = US$105, and drafted a client note. This is a demonstration, not revenue. At this snapshot the Agentverse dashboard showed Running, one interaction, and 72% setup completion; the custom avatar and ten-interaction ranking steps remained incomplete. The feedback loop was completed later that evening. The Merry Shipmas v3 entry was submitted at 19:47 COT without a demo video, under receipt `PACTORASTRO-SCOPE-AGENT-R1`. The Fetch.ai sponsor-track video remains outstanding. See `ASI-ONE-DEMO-RESULT.md` for the observed interaction.


## Prior work, tools, licenses, and AI use

- **Prior work:** PactoRastro versions 1–3 were created during Merry Shipmas 2026. Version 3 incorporates tester feedback and the public source and deployment instructions in this repository. The demo examples use fictional scopes and rates. No client records are included.
- **Development tools:** Python 3.10+, GitHub, GitHub Actions/Pages, ChatGPT Sites, Agentverse Hosted Agents, Agent Chat Protocol (ACP), ASI:One, and the Frankfurter reference-rate API.
- **Direct runtime dependencies:** [`uagents`](https://github.com/fetchai/uAgents) is licensed under Apache-2.0. [`requests`](https://github.com/psf/requests) is licensed under Apache-2.0. Both are listed in `requirements.txt`. Python's standard library is covered by the [Python Software Foundation License](https://docs.python.org/3/license.html). Dependencies are installed through pip and are not vendored in this repository.
- **AI tools:** OpenAI Codex (GPT-6 Luna) assisted with code, debugging, bilingual documentation, and product copy. ASI:One provides the conversational surface for the hosted agent. The scope comparison and estimate calculations are deterministic Python logic. This repository does not train a model or use a generative model to classify scope changes.
- **Project license:** This repository has no separate `LICENSE` file. The project owner retains the project rights. The dependency licenses above remain applicable to their respective packages.


## Pilot inquiries / Consultas piloto

Freelancers can [request a scope review](https://project83781.websitepublisher.ai/index.html#interest) in English or Spanish. The form records interest only and does not accept payments. Please do not include confidential client information.

Los profesionales independientes pueden [solicitar una revisión de alcance](https://project83781.websitepublisher.ai/index.html#interest) en español o inglés. El formulario registra interés y no acepta pagos. No incluyas información confidencial de clientes.


Free bilingual change-log and client-response templates:  https://project83781.websitepublisher.ai/free-templates.html
