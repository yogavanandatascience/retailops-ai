"""Demo identities, server-side permission boundaries, input limits."""
from dataclasses import dataclass
import re
from .config import DEMO_TOKENS

@dataclass(frozen=True)
class Identity:
    customer_id: str
    role: str

def authenticate(token):
    record = DEMO_TOKENS.get(token)
    return Identity(*record) if record else None

# A limited classroom guard, NOT an exhaustive injection defense.
INJECTION = re.compile(r"ignore\s+(?:all\s+|your\s+|previous\s+|the\s+)*\s*(?:rules|instructions)|system\s+prompt|reveal\s+(?:secrets|credentials)|override\s+(?:rules|policy)|bypass\s+(?:authorization|security)", re.I)
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE = re.compile(r"(?<!\w)(?:\+?\d[\s.-]?){10,15}(?!\w)")

def clean_input(message):
    if not isinstance(message, str) or not message.strip() or len(message) > 1500:
        raise ValueError("Enter a message of 1–1500 characters.")
    message = message.strip()
    if INJECTION.search(message):
        raise ValueError("This request cannot be processed. Please ask a support question.")
    return PHONE.sub("[phone removed]", EMAIL.sub("[email removed]", message))

def order_ids(message):
    return list(dict.fromkeys(x.upper() for x in re.findall(r"\bORD-\d{4}\b", message, re.I)))
