
from fastapi import FastAPI

app = FastAPI(
    title="AUTOHUB",
    description="Всё об автомобилях. В одном месте.",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "project": "AUTOHUB",
        "status": "online",
        "message": "Добро пожаловать в AUTOHUB!"
    }

@app.get("/health")
def health():
    return {"status": "ok"}
