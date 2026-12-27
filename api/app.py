import os
from flask import Flask, jsonify

app = Flask(__name__)
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
SERVICE_NAME = os.getenv("SERVICE_NAME", "portal-horas-api")

# Datos 100% ficticios: sin nombres, RUT ni información clínica
FAKE_APPOINTMENTS = [
    {
        "id": "H-001",
        "specialty": "Medicina General",
        "center": "Centro Ambulatorio Norte",
        "slot": "08:30 - 09:00",
        "available": True,
    },
    {
        "id": "H-002",
        "specialty": "Pediatría",
        "center": "Centro Ambulatorio Sur",
        "slot": "09:30 - 10:00",
        "available": True,
    },
    {
        "id": "H-003",
        "specialty": "Kinesiología",
        "center": "Centro Ambulatorio Central",
        "slot": "11:00 - 11:30",
        "available": False,
    },
    {
        "id": "H-004",
        "specialty": "Cardiología",
        "center": "Centro Ambulatorio Norte",
        "slot": "15:00 - 15:30",
        "available": True,
    },
]


@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "service": SERVICE_NAME,
        "version": APP_VERSION,
    }), 200


@app.get("/api/appointments")
def appointments():
    return jsonify({
        "total": len(FAKE_APPOINTMENTS),
        "appointments": FAKE_APPOINTMENTS,
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)