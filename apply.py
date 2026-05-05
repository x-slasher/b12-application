import hashlib
import hmac
import json
import os
from datetime import datetime, timezone

import requests

# ── Configuration ────────────────────────────────────────────────────────────
NAME = "Nayeem Hasan"
EMAIL = "nayeem.hasanewu@gmail.com"
RESUME_LINK = "https://nayeemhasan.pages.dev/"

# Injected automatically by the GitHub Actions environment
REPOSITORY_LINK = os.environ["REPOSITORY_LINK"]
ACTION_RUN_LINK = os.environ["ACTION_RUN_LINK"]

SIGNING_SECRET = "hello-there-from-b12"
ENDPOINT = "https://b12.io/apply/submission"
# ─────────────────────────────────────────────────────────────────────────────


def build_payload() -> str:
    """Build canonicalized JSON payload (compact, keys sorted, UTF-8)."""
    now = datetime.now(timezone.utc)
    timestamp = now.strftime("%Y-%m-%dT%H:%M:%S.") + f"{now.microsecond // 1000:03d}Z"

    payload = {
        "action_run_link": ACTION_RUN_LINK,
        "email": EMAIL,
        "name": NAME,
        "repository_link": REPOSITORY_LINK,
        "resume_link": RESUME_LINK,
        "timestamp": timestamp,
    }

    # Compact separators + sorted keys — exactly as required by B12
    return json.dumps(payload, separators=(",", ":"), sort_keys=True)


def sign_payload(raw_body: str) -> str:
    """Return HMAC-SHA256 hex digest of the UTF-8-encoded body."""
    digest = hmac.new(
        SIGNING_SECRET.encode("utf-8"),
        raw_body.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
    return f"sha256={digest}"


def submit(raw_body: str, signature: str) -> None:
    """POST the payload to B12 and print the receipt."""
    headers = {
        "Content-Type": "application/json",
        "X-Signature-256": signature,
    }
    response = requests.post(ENDPOINT, data=raw_body.encode("utf-8"), headers=headers)
    response.raise_for_status()

    result = response.json()
    print("✅ Submission successful!")
    print(f"   Receipt: {result['receipt']}")


if __name__ == "__main__":
    raw_body = build_payload()
    print(f"📦 Payload : {raw_body}")

    signature = sign_payload(raw_body)
    print(f"🔏 Signature: {signature}")

    submit(raw_body, signature)
