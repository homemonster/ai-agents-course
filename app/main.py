from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Agents Course - Day1")

class Health(BaseModel):
    status: str
    python: str

@app.get("/health", response_model=Health)
def health():
    import sys
    return {"status": "ok", "python": sys.version.split()[0]}
