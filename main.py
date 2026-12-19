from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import requests
from datetime import datetime

app = FastAPI(title="CartSure 3.0 Control Tower API")

# Allow local frontend (index.html) to call this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# APNA ZAPIER WEBHOOK URL YAHAN PASTE KAREIN ZAPIER_WEBHOOK_URL = "https://hooks.zapier.com/hooks/catch/YOUR_ID/YOUR_KEY/"
ZAPIER_WEBHOOK_URL = "https://hooks.zapier.com/hooks/catch/29893167/4iud78v/"


class ScenarioRequest(BaseModel):
    scenario: str = Field(..., min_length=2, description="e.g. rain_shock, phantom_spike, hub_delay")


@app.get("/")
def home():
    return {
        "service": "CartSure 3.0 API",
        "status": "running",
        "docs_url": "/docs"
    }


@app.get("/health")
def health():
    return {"status": "ok", "time": datetime.now().isoformat()}


@app.post("/trigger-ai")
def trigger_zapier_ai(payload: ScenarioRequest):
    if "YOUR_ID" in ZAPIER_WEBHOOK_URL:
        raise HTTPException(
            status_code=400,
            detail="Pehle main.py mein ZAPIER_WEBHOOK_URL ki jagah apna actual Zapier Webhook URL paste karein."
        )

    try:
        response = requests.get(
            ZAPIER_WEBHOOK_URL,
            params={"scenario": payload.scenario},
            timeout=10
        )
        return {
            "status": "success",
            "sent_scenario": payload.scenario,
            "zapier_http_status": response.status_code,
            "zapier_response": response.json() if response.headers.get("content-type", "").startswith("application/json") else response.text,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Zapier webhook call failed: {str(e)}")
