"""17TRACK Webhook SHA-256 signature verification helper."""

from __future__ import annotations

import hashlib
import hmac
from typing import Union


def verify_webhook_signature(
    raw_body: Union[bytes, bytearray, str],
    signature: str,
    secret_key: str,
) -> bool:
    """Verify a 17TRACK webhook 'sign' header in constant time.

    Formula: sha256("{raw_body}/{secret_key}") (lowercase hex).
    """
    if not signature or not secret_key:
        return False
    sig = signature.strip().lower()
    if len(sig) != 64:
        return False
    body_str = raw_body.decode("utf-8") if isinstance(raw_body, (bytes, bytearray)) else raw_body
    expected = hashlib.sha256(f"{body_str}/{secret_key}".encode("utf-8")).hexdigest()
    return hmac.compare_digest(expected, sig)
