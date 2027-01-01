from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="Kordan Pro")

@app.get("/")
def home():
    return {
        "project": "Kordan Pro",
        "status": "Online",
        "message": "Industrial Monitoring Server",
        "time": datetime.now().isoformat()
    }

@app.get("/api/status")
def status():
    return {"server": "online"}
