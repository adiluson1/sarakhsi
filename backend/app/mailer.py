# -*- coding: utf-8 -*-
"""Отправка писем через SMTP.

Единственное письмо, которое шлёт сайт, — уведомление о новой заявке с формы.
Оно отправляется фоновой задачей: заявка уже лежит в базе и видна в админке,
поэтому недоступный SMTP не должен ломать отправку формы для посетителя.

Настройки берутся из окружения (см. .env.example). Если SMTP_HOST пуст,
отправка просто выключена — так работает локальная разработка.
"""

import logging
import smtplib
from email.message import EmailMessage

from app.config import settings

log = logging.getLogger(__name__)

TIMEOUT_SECONDS = 15


def enabled() -> bool:
    return bool(settings.smtp_host and settings.mail_from)


def _connect() -> smtplib.SMTP:
    """465 — TLS сразу, остальные порты — STARTTLS после приветствия."""
    if settings.smtp_port == 465:
        server: smtplib.SMTP = smtplib.SMTP_SSL(
            settings.smtp_host, settings.smtp_port, timeout=TIMEOUT_SECONDS
        )
    else:
        server = smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=TIMEOUT_SECONDS)
        server.ehlo()
        if settings.smtp_starttls:
            server.starttls()
            server.ehlo()
    if settings.smtp_user:
        server.login(settings.smtp_user, settings.smtp_password)
    return server


def send(to: str, subject: str, body: str, reply_to: str | None = None) -> bool:
    """Отправляет письмо. Возвращает False вместо исключения: вызывающий код
    работает в фоне, и падать ему некуда."""
    if not enabled():
        log.info("SMTP не настроен, письмо %r не отправлено", subject)
        return False

    message = EmailMessage()
    message["From"] = settings.mail_from
    message["To"] = to
    message["Subject"] = subject
    if reply_to:
        message["Reply-To"] = reply_to
    message.set_content(body)

    try:
        with _connect() as server:
            server.send_message(message)
        log.info("письмо отправлено на %s", to)
        return True
    except Exception:
        # Заявка уже в базе — уведомление не критично, но знать о поломке надо.
        log.exception("не удалось отправить письмо на %s", to)
        return False


def submission_notification(to: str, name: str, phone: str, email: str | None,
                            topic: str | None, message: str | None, item_id: int) -> None:
    """Уведомление юристу о новой заявке с формы обратной связи."""
    lines = [
        f"Имя:      {name}",
        f"Телефон:  {phone}",
        f"E-mail:   {email or '—'}",
        f"Тема:     {topic or '—'}",
        "",
        message or "(без описания задачи)",
        "",
        f"Заявка №{item_id}. Все заявки: раздел «Заявки» в админке сайта.",
    ]
    send(
        to=to,
        subject=f"Заявка с сайта: {name}",
        body="\n".join(lines),
        # Ответ уйдёт клиенту напрямую, если он оставил почту.
        reply_to=email or None,
    )
