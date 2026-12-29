from contextlib import asynccontextmanager
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from .config import ROOT, MODE
from .db import initialize
from .security import authenticate
from .agent import answer

@asynccontextmanager
async def lifespan(app):
    initialize()
    yield

app=FastAPI(title="RetailOps AI",version="1.0.0",lifespan=lifespan)
app.mount("/assets",StaticFiles(directory=ROOT/"web"),name="assets")

class ChatRequest(BaseModel):
    message:str=Field(min_length=1,max_length=1500)

@app.get("/",include_in_schema=False)
def home():
    return FileResponse(ROOT/"web"/"index.html")

@app.get("/health")
def health():
    return {"status":"ok","mode":MODE,"note":"Synthetic data, local classroom use"}

@app.post("/api/chat")
def chat(request:ChatRequest, authorization:str=Header(default="")):
    token=authorization.removeprefix("Bearer ") if authorization.startswith("Bearer ") else ""
    identity=authenticate(token)
    if not identity:
        raise HTTPException(status_code=401,detail="Invalid demo identity")
    if MODE not in ("demo","ollama"):
        raise HTTPException(status_code=500,detail="Invalid RETAILOPS_MODE")
    return answer(request.message,identity,MODE)
