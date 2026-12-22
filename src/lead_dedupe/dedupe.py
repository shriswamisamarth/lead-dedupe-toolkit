"""Lead de-duplication by normalised identity keys."""
from __future__ import annotations

import re


def _norm_email(value):
    return str(value).strip().lower() if value else ""


def _norm_phone(value):
    digits = re.sub(r"\D", "", str(value or ""))
    return digits[-10:] if len(digits) > 10 else digits


def _norm_text(value):
    return "".join(ch for ch in str(value or "").lower() if ch.isalnum())


def lead_key(lead: dict) -> str:
    email = _norm_email(lead.get("email"))
    if email:
        return f"email:{email}"
    phone = _norm_phone(lead.get("phone"))
    if phone:
        return f"phone:{phone}"
    company = _norm_text(lead.get("company"))
    name = _norm_text(lead.get("name"))
    if company and name:
        return f"company:{company}:{name}"
    return ""


def dedupe(leads):
    """Return (unique_leads, duplicate_count); duplicates merge into first."""
    unique, by_key, duplicates = [], {}, 0
    for lead in leads:
        key = lead_key(lead)
        if key and key in by_key:
            duplicates += 1
            kept = by_key[key]
            for field, value in lead.items():
                if value and not kept.get(field):
                    kept[field] = value
            continue
        record = dict(lead)
        unique.append(record)
        if key:
            by_key[key] = record
    return unique, duplicates
