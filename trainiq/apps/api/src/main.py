from fastapi import FastAPI

app = FastAPI(title="TrainIQ API", version="0.1.0")


@app.get("/health")
def health() -> dict:
    return {"service": "api", "status": "ok"}


@app.get("/v1/capabilities")
def capabilities() -> dict:
    return {
        "ingestion": ["strava", "garmin", "fit", "gpx"],
        "analytics": ["ftp_estimate", "vo2_proxy", "training_load"],
        "interfaces": ["telegram", "whatsapp", "sms"],
    }
