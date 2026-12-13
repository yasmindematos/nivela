"""Mensagens prontas para o WhatsApp (US-15 e US-16).

Funções puras: recebem dados e devolvem texto, sem banco e sem rede.
Por isso são fáceis de testar. Decisão: docs/04-arquitetura/adr/0007-mensagens-por-link-do-whatsapp.md
"""

import re
from datetime import date, datetime, timedelta
from urllib.parse import quote

# Segunda a sexta são femininas ("na segunda"); sábado e domingo, masculinos ("no sábado")
_WEEKDAYS = [
    ("na", "segunda"),
    ("na", "terça"),
    ("na", "quarta"),
    ("na", "quinta"),
    ("na", "sexta"),
    ("no", "sábado"),
    ("no", "domingo"),
]


def first_name(full_name: str) -> str:
    return full_name.strip().split()[0]


def when_label(starts_at: datetime, today: date) -> str:
    """'hoje', 'amanhã' ou 'na quinta, 17/12'."""
    day = starts_at.date()
    if day == today:
        return "hoje"
    if day == today + timedelta(days=1):
        return "amanhã"
    article, weekday = _WEEKDAYS[day.weekday()]
    return f"{article} {weekday}, {day:%d/%m}"


def reminder_text(student_name: str, starts_at: datetime, today: date) -> str:
    when = when_label(starts_at, today)
    return (
        f"Oi, {first_name(student_name)}! Passando para lembrar da nossa aula "
        f"{when} às {starts_at:%H:%M}. Até lá!"
    )


def summary_text(student_name: str, content: str | None, homework: str | None) -> str:
    """Resumo da aula para o aluno.

    De propósito, esta função não recebe a nota privada: assim é impossível
    ela vazar para a mensagem por engano.
    """
    lines = [f"Oi, {first_name(student_name)}! Resumo da nossa aula:"]
    if content:
        lines.append(f"• O que trabalhamos: {content}")
    if homework:
        lines.append(f"• Dever de casa: {homework}")
    lines.append("Qualquer dúvida, é só me chamar.")
    return "\n".join(lines)


def normalize_phone(phone: str | None) -> str | None:
    """Deixa só os dígitos, no formato que o wa.me aceita (código do país + número).

    '(11) 98765-4321' vira '5511987654321'. Sem o '+' na frente e com 10 ou 11
    dígitos (DDD + número), assume Brasil e coloca o 55. Devolve None se não
    parecer um telefone.
    """
    if not phone:
        return None
    has_country_code = phone.strip().startswith("+")
    digits = re.sub(r"\D", "", phone)
    if not has_country_code and len(digits) in (10, 11):
        digits = "55" + digits
    if 11 <= len(digits) <= 15:  # o padrão internacional (E.164) vai até 15 dígitos
        return digits
    return None


def whatsapp_url(phone: str | None, text: str) -> str | None:
    """Link que abre o WhatsApp com o texto pronto. None se não houver telefone válido."""
    number = normalize_phone(phone)
    if number is None:
        return None
    # quote codifica o texto para URL: espaço vira %20, quebra de linha vira %0A
    return f"https://wa.me/{number}?text={quote(text, safe='')}"
