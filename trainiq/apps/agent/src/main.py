from fastapi import FastAPI

app = FastAPI(title="TrainIQ Agent", version="0.1.0")


@app.get("/health")
def health() -> dict:
    return {"service": "agent", "status": "ok"}


@app.get("/v1/tools")
def tools() -> dict:
    return {
        "tools": [
            "get_recent_activities",
            "get_metric_trend",
            "estimate_ftp",
            "estimate_vo2max",
            "detect_overreaching",
            "generate_weekly_plan",
        ]
    }
