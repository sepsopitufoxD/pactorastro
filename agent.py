"""PactoRastro Scope Agent: compare a written scope with a new request."""

from __future__ import annotations

import os
import re
import unicodedata
import asyncio
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from uuid import uuid4

import requests
from uagents import Agent, Context, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    EndSessionContent,
    TextContent,
    chat_protocol_spec,
)


AGENT_NAME = "pactorastro_scope_change_agent"
AGENT_SEED = os.environ.get("AGENT_SEED")
if not AGENT_SEED:
    raise RuntimeError("Set AGENT_SEED with your secrets manager before starting the agent.")

ROOT = Path(__file__).resolve().parent

agent = Agent(
    name=AGENT_NAME,
    seed=AGENT_SEED,
    port=int(os.environ.get("AGENT_PORT", "8000")),
    endpoint=[os.environ.get("AGENT_ENDPOINT", "http://127.0.0.1:8000/submit")],
    mailbox=True,
    publish_agent_details=True,
    readme_path=str(ROOT / "README.md"),
)

chat_protocol = Protocol(spec=chat_protocol_spec)

SECTION_NAMES = {
    "baseline": {
        "alcance acordado",
        "alcance original",
        "alcance",
        "agreed scope",
        "baseline",
        "scope",
    },
    "request": {
        "solicitud nueva",
        "nueva solicitud",
        "solicitud",
        "new request",
        "request",
    },
    "hours": {"horas", "hours"},
    "rate": {"tarifa", "rate"},
    "quote": {"cotizar en", "convertir a", "quote in", "convert to"},
}

STOP_WORDS = {
    "a", "al", "de", "del", "el", "la", "las", "lo", "los", "en",
    "con", "por", "para", "un", "una", "unos", "unas", "y", "o",
    "que", "se", "su", "sus", "the", "an", "and", "or", "of", "to",
    "in", "on", "for", "with",
}

COPY = {
    "es": {
        "baseline": "ALCANCE ACORDADO", "request": "SOLICITUD NUEVA", "hours": "HORAS",
        "rate": "TARIFA", "quote": "COTIZAR EN", "need_both": "Para comparar, envía ambos bloques en un solo mensaje, con un punto por línea:",
        "optional": "Opcional", "missing": "Falta", "and": "y",
        "title": "PactoRastro · Revisión de alcance", "exact_count": "Coincidencias exactas",
        "similar_count": "Posibles ajustes por parecido de palabras", "new_count": "Posibles puntos nuevos",
        "exact_title": "Coincidencias exactas", "review_title": "Posibles ajustes; revisa cada pareja en contexto",
        "new_title": "Posibles puntos nuevos", "no_difference": "No hay diferencias léxicas claras; revisa el contexto de todos modos.",
        "estimate_user": "Estimación indicada por ti", "rate_reference": "Tasa de referencia",
        "rate_warning": "La tasa de referencia no es una oferta de pago; bancos y procesadores aplican sus propias tasas y cargos.",
        "invalid_hours": "No calculé el valor: las horas deben ser mayores que cero.",
        "invalid_rate": "No calculé el valor: la tarifa debe ser mayor que cero.",
        "estimate_prompt": "No calculé el valor: para estimarlo indica HORAS y TARIFA con moneda, por ejemplo 4 y 25 USD/h.",
        "draft_heading": "Borrador para conversar", "disclaimer": "Revisión de texto únicamente: el parecido no demuestra que algo esté incluido o sea cobrable. Confirma el acuerdo y decide tú.",
        "empty": "Pega el alcance acordado y la solicitud nueva en un solo mensaje para comparar.",
        "too_long": "El mensaje es muy largo. Divide el alcance en bloques más pequeños (máximo 12.000 caracteres).",
        "error": "No pude completar la comparación. Revisa el formato y vuelve a intentarlo; este agente no guardó el mensaje.",
        "hello": "Hola:", "intro": "Revisé la nueva solicitud frente al alcance que dejamos por escrito.",
        "added": "Posibles puntos nuevos por revisar:", "reviews": "Puntos parecidos que podrían ser ajustes:",
        "no_changes": "La comparación no detectó diferencias claras en las líneas. Revisemos si cambió lo que debe hacer algún entregable.",
        "estimate_note": "Estimación adicional que propongo, sujeta a revisión:",
        "ask": "¿Te parece si confirmamos juntos el trabajo, el tiempo, el valor y la fecha antes de empezar? Con tu aprobación, dejo el alcance actualizado por escrito.",
        "thanks": "Gracias.",
    },
    "en": {
        "baseline": "AGREED SCOPE", "request": "NEW REQUEST", "hours": "HOURS",
        "rate": "RATE", "quote": "QUOTE IN", "need_both": "To compare, send both blocks in one message, with one deliverable per line:",
        "optional": "Optional", "missing": "Missing", "and": "and",
        "title": "PactoRastro · Scope review", "exact_count": "Exact matches",
        "similar_count": "Possible revisions from shared words", "new_count": "Possible new items",
        "exact_title": "Exact matches", "review_title": "Possible revisions; review each pair in context",
        "new_title": "Possible new items", "no_difference": "No clear lexical differences found; review the context anyway.",
        "estimate_user": "Estimate entered by you", "rate_reference": "Reference rate",
        "rate_warning": "This reference rate is not a payment offer; banks and processors apply their own rates and fees.",
        "invalid_hours": "I did not calculate a value: hours must be greater than zero.",
        "invalid_rate": "I did not calculate a value: the rate must be greater than zero.",
        "estimate_prompt": "I did not calculate a value. To estimate it, include HOURS and RATE with a currency, for example 4 and 25 USD/h.",
        "draft_heading": "Conversation draft", "disclaimer": "Text comparison only: similarity does not prove that work is included or billable. Confirm the agreement and decide for yourself.",
        "empty": "Send the agreed scope and new request in one message so I can compare them.",
        "too_long": "That message is too long. Split the scope into smaller blocks (maximum 12,000 characters).",
        "error": "I could not complete the comparison. Check the format and try again; this agent did not save the message.",
        "hello": "Hello:", "intro": "I reviewed this new request against the scope we put in writing.",
        "added": "Possible new items to review:", "reviews": "Similar items that may be revisions:",
        "no_changes": "The comparison found no clear line differences. Review whether the expected work for any deliverable changed.",
        "estimate_note": "Additional estimate I propose, subject to review:",
        "ask": "Could we confirm the work, time, price, and date together before I start? With your approval, I will update the scope in writing.",
        "thanks": "Thanks.",
    },
}


def detect_language(message: str) -> str:
    normalized = clean_label(message)
    spanish = ("alcance acordado", "alcance original", "solicitud nueva", "nueva solicitud", "alcance", "solicitud", "horas", "tarifa", "cotizar en", "por favor", "compara", "revisar", "hola", "gracias")
    english = ("agreed scope", "new request", "scope", "request", "hours", "rate", "quote in", "convert to", "please", "compare", "review", "hello", "thanks")
    es_score = sum(marker in normalized for marker in spanish)
    en_score = sum(marker in normalized for marker in english)
    return "es" if es_score > en_score else "en"


def clean_label(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def parse_sections(message: str) -> dict[str, list[str]]:
    sections = {name: [] for name in SECTION_NAMES}
    aliases = {
        clean_label(alias): section
        for section, names in SECTION_NAMES.items()
        for alias in names
    }
    current: str | None = None

    for raw_line in message.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        header = re.match(r"^\s*(?:#+\s*)?(?:[-*]\s*)?([^:=]+?)\s*[:=]\s*(.*)$", line)
        if header:
            section = aliases.get(clean_label(header.group(1)))
            if section:
                current = section
                if header.group(2).strip():
                    sections[current].append(header.group(2).strip())
                continue
        if current:
            sections[current].append(line)

    return sections


def clean_scope_item(raw_line: str) -> str:
    item = re.sub(r"^\s*(?:[-*•]\s*|\d+[.)]\s*)", "", raw_line).strip()
    return item.strip(" \t;,")


def normalize_item(value: str) -> str:
    return clean_label(value)


def content_words(value: str) -> set[str]:
    return {
        word
        for word in normalize_item(value).split()
        if len(word) > 2 and word not in STOP_WORDS
    }


def word_similarity(left: str, right: str) -> tuple[int, Decimal]:
    left_words = content_words(left)
    right_words = content_words(right)
    shared = len(left_words & right_words)
    union = len(left_words | right_words)
    score = Decimal(shared) / Decimal(union) if union else Decimal(0)
    return shared, score


def compare_scope(baseline: list[str], requests_list: list[str]) -> dict[str, list]:
    available = [{"item": item, "key": normalize_item(item), "used": False} for item in baseline]
    result: dict[str, list] = {"matched": [], "reviews": [], "added": []}

    for request_item in requests_list:
        request_key = normalize_item(request_item)
        exact = next(
            (entry for entry in available if not entry["used"] and entry["key"] == request_key),
            None,
        )
        if exact:
            exact["used"] = True
            result["matched"].append(request_item)
            continue

        candidate = None
        for entry in available:
            if entry["used"]:
                continue
            shared, score = word_similarity(request_item, entry["item"])
            if shared >= 2 and score >= Decimal("0.45"):
                if candidate is None or score > candidate["score"]:
                    candidate = {"entry": entry, "score": score}

        if candidate:
            candidate["entry"]["used"] = True
            result["reviews"].append(
                {"request": request_item, "baseline": candidate["entry"]["item"]}
            )
        else:
            result["added"].append(request_item)

    return result


def parse_decimal(raw: str) -> Decimal | None:
    match = re.search(r"(?<![\w.])([+-]?\d[\d.,'’ ]*)(?!\w)", raw.strip())
    if not match:
        return None
    try:
        token = match.group(1).replace(" ", "").replace("'", "").replace("’", "")
        if "," in token and "." in token:
            decimal_separator = "," if token.rfind(",") > token.rfind(".") else "."
            grouping_separator = "." if decimal_separator == "," else ","
            token = token.replace(grouping_separator, "")
            if decimal_separator == ",":
                token = token.replace(",", ".")
        elif "," in token or "." in token:
            separator = "," if "," in token else "."
            parts = token.split(separator)
            if len(parts) > 2:
                if len(parts[-1]) in (1, 2):
                    token = "".join(parts[:-1]) + "." + parts[-1]
                else:
                    token = "".join(parts)
            elif len(parts[-1]) == 3:
                token = "".join(parts)
            else:
                token = parts[0] + "." + parts[1]
        return Decimal(token)
    except InvalidOperation:
        return None


def parse_rate(raw: str) -> tuple[Decimal | None, str | None]:
    amount = parse_decimal(raw)
    currency_match = re.search(r"\b([A-Z]{3})\b", raw.upper())
    currency = currency_match.group(1) if currency_match else None
    return amount, currency


def money(amount: Decimal, currency: str) -> str:
    places = Decimal("1") if currency in {"COP", "JPY", "KRW"} else Decimal("0.01")
    rounded = amount.quantize(places, rounding=ROUND_HALF_UP)
    return f"{rounded:,.2f} {currency}" if places != Decimal("1") else f"{rounded:,.0f} {currency}"


def reference_rate(base: str, quote: str) -> tuple[Decimal, str]:
    """Fetch only a currency pair; never send scope text or the quote amount."""
    if not re.fullmatch(r"[A-Z]{3}", base) or not re.fullmatch(r"[A-Z]{3}", quote):
        raise ValueError("Use three-letter currency codes, such as USD and COP.")
    response = requests.get(
        f"https://api.frankfurter.dev/v2/rate/{base.lower()}/{quote.lower()}",
        timeout=6,
    )
    response.raise_for_status()
    payload = response.json()
    return Decimal(str(payload["rate"])), str(payload["date"])


def draft_note(added: list[str], reviews: list[dict[str, str]], estimate: str | None, language: str) -> str:
    t = COPY[language]
    parts = [f"{t['hello']}\n\n{t['intro']}"]
    if added:
        parts.append(t["added"] + "\n" + "\n".join(f"• {item}" for item in added))
    if reviews:
        pairs = [f"• {item['request']} (similar to: {item['baseline']})" if language == "en" else f"• {item['request']} (se parece a: {item['baseline']})" for item in reviews]
        parts.append(t["reviews"] + "\n" + "\n".join(pairs))
    if not added and not reviews:
        parts.append(t["no_changes"])
    if estimate:
        parts.append(f"{t['estimate_note']} {estimate}.")
    parts.append(
        f"{t['ask']}\n\n{t['thanks']}"
    )
    return "\n\n".join(parts)


def process_request(message: str) -> str:
    language = detect_language(message)
    t = COPY[language]
    fields = parse_sections(message)
    baseline = [clean_scope_item(line) for line in fields["baseline"]]
    baseline = [item for item in baseline if item]
    new_items = [clean_scope_item(line) for line in fields["request"]]
    new_items = [item for item in new_items if item]

    missing = []
    if not baseline:
        missing.append(t["baseline"])
    if not new_items:
        missing.append(t["request"])
    if missing:
        missing_text = f" {t['and']} ".join(missing)
        return (
            f"{t['need_both']}\n\n"
            f"{t['baseline']}:\n- ...\n- ...\n\n"
            f"{t['request']}:\n- ...\n- ...\n\n"
            f"{t['optional']}: {t['hours']}: 4 · {t['rate']}: 25 USD/h · {t['quote']}: COP\n\n"
            f"{t['missing']}: {missing_text}."
        )

    comparison = compare_scope(baseline, new_items)
    lines = [
        t["title"],
        "",
        f"{t['exact_count']}: {len(comparison['matched'])}",
        f"{t['similar_count']}: {len(comparison['reviews'])}",
        f"{t['new_count']}: {len(comparison['added'])}",
        "",
    ]

    if comparison["matched"]:
        lines.extend([t["exact_title"], *[f"• {item}" for item in comparison["matched"]], ""])
    if comparison["reviews"]:
        lines.append(t["review_title"])
        lines.extend(
            f"• {item['request']} ↔ {item['baseline']}"
            for item in comparison["reviews"]
        )
        lines.append("")
    if comparison["added"]:
        lines.extend([t["new_title"], *[f"• {item}" for item in comparison["added"]], ""])
    if not comparison["reviews"] and not comparison["added"]:
        lines.append(t["no_difference"] + "\n")

    hours = parse_decimal(" ".join(fields["hours"])) if fields["hours"] else None
    rate_text = " ".join(fields["rate"])
    hourly_rate, source_currency = parse_rate(rate_text) if rate_text else (None, None)
    estimate_text: str | None = None
    estimate_amount: Decimal | None = None
    invalid_estimate = False

    if hours is not None and hours <= 0:
        lines.append(t["invalid_hours"])
        invalid_estimate = True
    if hourly_rate is not None and hourly_rate <= 0:
        lines.append(t["invalid_rate"])
        invalid_estimate = True

    if not invalid_estimate and hours is not None and hourly_rate is not None and source_currency:
        estimate_amount = hours * hourly_rate
        estimate_text = f"{hours} h × {money(hourly_rate, source_currency)}/h = {money(estimate_amount, source_currency)}"
        lines.append(t["estimate_user"])
        lines.append(estimate_text)
        target_currency = " ".join(fields["quote"]).strip().upper()
        if target_currency and target_currency != source_currency:
            try:
                rate, rate_date = reference_rate(source_currency, target_currency)
                converted = estimate_amount * rate
                equivalent_label = "estimated equivalent" if language == "en" else "equivalente estimado"
                lines.append(
                    f"{t['rate_reference']} ({rate_date}): 1 {source_currency} = {rate} {target_currency}; "
                    f"{equivalent_label}: {money(converted, target_currency)}."
                )
                lines.append(t["rate_warning"])
            except (requests.RequestException, ValueError, KeyError, InvalidOperation):
                lines.append("I could not fetch a reference rate right now; the original calculation is still available." if language == "en" else "No pude obtener la tasa de referencia ahora; el cálculo original sigue disponible.")
    elif not invalid_estimate and (hours is not None or rate_text):
        lines.append(t["estimate_prompt"])

    lines.extend(
        [
            "",
            t["draft_heading"],
            draft_note(comparison["added"], comparison["reviews"], estimate_text, language),
            "",
            t["disclaimer"],
        ]
    )
    return "\n".join(lines)


def response_message(text: str, finish: bool = False) -> ChatMessage:
    content = [TextContent(type="text", text=text)]
    if finish:
        content.append(EndSessionContent())
    return ChatMessage(
        timestamp=datetime.now(timezone.utc),
        msg_id=uuid4(),
        content=content,
    )


@chat_protocol.on_message(ChatMessage)
async def handle_chat(ctx: Context, sender: str, message: ChatMessage) -> None:
    await ctx.send(
        sender,
        ChatAcknowledgement(
            timestamp=datetime.now(timezone.utc),
            acknowledged_msg_id=message.msg_id,
        ),
    )
    text_parts = [item.text for item in message.content if isinstance(item, TextContent)]
    user_text = "\n".join(text_parts).strip()
    language = detect_language(user_text) if user_text else "en"
    t = COPY[language]
    if not user_text:
        reply = t["empty"]
    elif len(user_text) > 12_000:
        reply = t["too_long"]
    else:
        try:
            reply = await asyncio.to_thread(process_request, user_text)
        except Exception:
            ctx.logger.exception("Scope analysis failed; message text was not logged.")
            reply = t["error"]
    await ctx.send(sender, response_message(reply, finish=True))


@chat_protocol.on_message(ChatAcknowledgement)
async def handle_acknowledgement(ctx: Context, sender: str, message: ChatAcknowledgement) -> None:
    ctx.logger.info("Received chat acknowledgement.")


agent.include(chat_protocol, publish_manifest=True)


if __name__ == "__main__":
    agent.run()
