"""Paragraph chunks, semantic retrieval, keyword scoring, role filtering."""
import hashlib
import re
from dataclasses import dataclass
from functools import lru_cache
import numpy as np
from .config import POLICIES, EMBED_MODEL
from .ollama_client import embed, ModelUnavailable

@dataclass(frozen=True)
class Chunk:
    id: str
    title: str
    text: str
    role: str

def chunks():
    result = []
    for path in sorted(POLICIES.glob("*.txt")):
        role = "staff" if path.stem.startswith("internal_") else "public"
        for idx, part in enumerate(path.read_text().strip().split("\n\n"),1):
            title, _, text = part.partition("\n")
            result.append(Chunk(f"{path.stem}:{idx}", title.strip(), text.strip(), role))
    return result

STOP = set("a an the is are can i my me to of for it and what how when do does please will after before".split())
ALIASES = {"returning":"return","returns":"return","damaged":"damage","broken":"damage","refunds":"refund","money":"refund","back":"refund","late":"delay","delays":"delay","delayed":"delay","arrived":"delivery","delivered":"delivery","shipping":"tracking","shipment":"tracking","track":"tracking","missing":"missing","parcel":"parcel","personalised":"personalized"}
def tokens(text):
    return [ALIASES.get(w,w) for w in re.findall(r"[a-z]+",text.lower()) if w not in STOP]

def keyword(query, chunk):
    q=set(tokens(query)); d=set(tokens(chunk.title+" "+chunk.text))
    return len(q&d)/max(1,len(q))

@lru_cache(maxsize=8)
def doc_vectors(model, texts):
    # Cache only approved policy chunks for this process; never cache customer queries.
    return np.asarray(embed(list(texts)),dtype=float)

def search(query, identity, mode="demo", top_k=2):
    allowed=[c for c in chunks() if c.role=="public" or identity.role=="staff"]
    lexical=np.array([keyword(query,c) for c in allowed])
    semantic=None
    if mode=="ollama":
        try:
            mat=doc_vectors(EMBED_MODEL,tuple(c.title+"\n"+c.text for c in allowed))
            vec=np.asarray(embed([query])[0],dtype=float)
            denom=np.linalg.norm(mat,axis=1)*np.linalg.norm(vec)
            similarity=(mat@vec)/np.maximum(denom,1e-12)
            semantic=np.clip(similarity,0,1)
        except (ModelUnavailable, ValueError, TypeError):
            # Safe explicit fallback; no fabricated embedding outputs.
            semantic=None
    # Keyword terms ensure exact business concepts match. Semantic supports paraphrases.
    scores=lexical if semantic is None else 0.65*semantic+0.35*lexical
    threshold=0.01 if semantic is None else 0.23
    ranked=sorted(zip(allowed,scores),key=lambda x:float(x[1]),reverse=True)
    result=[{"id":c.id,"title":c.title,"text":c.text,"score":round(float(score),3)}
            for c,score in ranked if score>=threshold][:top_k]
    return result, "semantic+keyword" if semantic is not None else "keyword demo/fallback"
