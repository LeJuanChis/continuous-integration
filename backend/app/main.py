from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI(
    title="API de Seguridad Vial",
    description="API simulada para detección de eventos de riesgo en conductores.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Backend API funcionando correctamente",
        "project": "Sistema de monitoreo de seguridad vial"
    }


@app.get("/api/status")
def get_status():
    return {
        "status": "online",
        "service": "backend-api",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/monitoring/demo")
def monitoring_demo():
    return {
        "driver_id": 1,
        "driver_name": "Conductor de prueba",
        "risk_level": "medium",
        "event": "Posible somnolencia detectada",
        "recommendation": "Se recomienda detener el vehículo y descansar.",
        "timestamp": datetime.now().isoformat()
    }