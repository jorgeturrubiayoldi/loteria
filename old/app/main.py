from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from app.services.soccer import SoccerService
from app.models import Match, Prediction
from typing import List

app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# Initialize Service
soccer_service = None

import logging
logger = logging.getLogger("uvicorn.error")

@app.on_event("startup")
async def startup_event():
    global soccer_service
    logger.info("STARTUP: Initializing SoccerService...")
    try:
        soccer_service = SoccerService()
        logger.info("STARTUP: SoccerService initialized.")
    except Exception as e:
        logger.error(f"STARTUP FAILED: {e}")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "title": "Quiniela AI"})

@app.get("/api/matches", response_model=List[Match])
async def get_matches():
    return soccer_service.get_current_matches()

@app.post("/api/predict")
async def save_prediction(prediction: Prediction):
    # Logic to save prediction (e.g., to DB)
    # For now, just return it with a calculated probability/cost
    return {"status": "success", "prediction": prediction, "cost": 0.5 * len(prediction.selection)}
