"""HTTP API for the first EthioCrop Intelligence prototype."""

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from .database import initialize_database, list_history, save_prediction
from .knowledge import CROPS, PROBLEMS, SYMPTOMS
from .schemas import PredictionInput, PredictionOutput
from .reasoning import rank_problems


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="EthioCrop Intelligence API",
    description=(
        "A research prototype that ranks evidence-supported maize problem "
        "candidates from reported symptoms. Results are not diagnoses."
    ),
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "ethiocrop-intelligence"}


@app.get("/api/crops")
def get_crops() -> list[dict[str, str]]:
    return CROPS


@app.get("/api/problems")
def get_problems(crop_id: str | None = None) -> list[dict[str, object]]:
    if crop_id and crop_id not in {crop["id"] for crop in CROPS}:
        raise HTTPException(status_code=404, detail="Crop not found")
    return [p for p in PROBLEMS if crop_id is None or p["crop_id"] == crop_id]


@app.get("/api/symptoms")
def get_symptoms(crop_id: str = "maize") -> list[dict[str, str]]:
    if crop_id not in {crop["id"] for crop in CROPS}:
        raise HTTPException(status_code=404, detail="Crop not found")
    return SYMPTOMS if crop_id == "maize" else []


@app.post("/api/predictions", response_model=PredictionOutput)
def create_prediction(payload: PredictionInput) -> PredictionOutput:
    if payload.crop_id not in {crop["id"] for crop in CROPS}:
        raise HTTPException(status_code=404, detail="Crop not found")
    known_symptoms = {symptom["id"] for symptom in SYMPTOMS}
    unknown = set(payload.symptom_ids) - known_symptoms
    if unknown:
        raise HTTPException(
            status_code=422,
            detail={"message": "Unknown symptom identifier(s)", "ids": sorted(unknown)},
        )

    result = rank_problems(payload.crop_id, payload.symptom_ids)
    prediction_id = save_prediction(payload, result)
    return PredictionOutput(id=prediction_id, **result)


@app.get("/api/predictions/history")
def get_prediction_history(limit: int = 20) -> list[dict[str, object]]:
    if not 1 <= limit <= 100:
        raise HTTPException(status_code=422, detail="limit must be between 1 and 100")
    return list_history(limit)


app.mount("/", StaticFiles(directory=Path(__file__).resolve().parents[2] / "frontend", html=True), name="frontend")
