"""Minimal local HTTP client. No cloud credentials required."""
import json
from urllib.request import Request, urlopen
from .config import OLLAMA_URL, CHAT_MODEL, EMBED_MODEL, TIMEOUT

class ModelUnavailable(RuntimeError):
    pass

def post(endpoint, data):
    try:
        req = Request(OLLAMA_URL + endpoint, data=json.dumps(data).encode(), headers={"Content-Type":"application/json"})
        with urlopen(req, timeout=TIMEOUT) as response:
            return json.load(response)
    except (OSError, ValueError) as exc:
        raise ModelUnavailable("Local Ollama unavailable or returned invalid data") from exc

def embed(texts):
    result = post("/api/embed", {"model": EMBED_MODEL, "input": texts})
    vectors = result.get("embeddings")
    if not isinstance(vectors, list) or len(vectors) != len(texts):
        raise ModelUnavailable("Invalid embedding result")
    return vectors

def chat_json(system, payload, schema):
    data = post("/api/chat", {"model": CHAT_MODEL, "stream":False,
        "messages":[{"role":"system","content":system},{"role":"user","content":json.dumps(payload)}],
        "format":schema,"options":{"temperature":0}})
    try:
        content = data["message"]["content"]
        value = json.loads(content)
        if not isinstance(value, dict):
            raise ValueError("not an object")
        return value
    except (KeyError, TypeError, ValueError) as exc:
        raise ModelUnavailable("Model did not return the expected JSON") from exc
