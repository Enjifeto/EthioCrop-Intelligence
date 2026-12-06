"""HTTP API for the first EthioCrop Intelligence prototype."""

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from .database import (
    get_history_item,
    get_problem,
    initialize_database,
    list_crops,
    list_history,
    list_all_symptom_ids,
    list_problems,
    list_symptoms,
    save_prediction,
)
from .schemas import PredictionInput, PredictionOutput
from .reasoning import rank_problems


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="EthioCrop Intelligence API",
    description=(
        "A research prototype that ranks evidence-supported cereal problem "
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
    return list_crops()


@app.get("/api/problems")
def get_problems(crop_id: str | None = None) -> list[dict[str, object]]:
    if crop_id and crop_id not in {crop["id"] for crop in list_crops()}:
        raise HTTPException(status_code=404, detail="Crop not found")
    return list_problems(crop_id)


@app.get("/api/problems/{problem_id}")
def get_problem_details(problem_id: str) -> dict[str, object]:
    problem = get_problem(problem_id)
    if problem is None:
        raise HTTPException(status_code=404, detail="Problem not found")
    return problem


@app.get("/api/symptoms")
def get_symptoms(crop_id: str = "maize") -> list[dict[str, str]]:
    if crop_id not in {crop["id"] for crop in list_crops()}:
        raise HTTPException(status_code=404, detail="Crop not found")
    return list_symptoms(crop_id)


@app.post("/api/predictions", response_model=PredictionOutput)
def create_prediction(payload: PredictionInput) -> PredictionOutput:
    if payload.crop_id not in {crop["id"] for crop in list_crops()}:
        raise HTTPException(status_code=404, detail="Crop not found")
    known_symptoms = list_all_symptom_ids()
    unknown = set(payload.symptom_ids) - known_symptoms
    unknown.update(set(payload.absent_symptom_ids) - known_symptoms)
    if unknown:
        raise HTTPException(
            status_code=422,
            detail={"message": "Unknown symptom identifier(s)", "ids": sorted(unknown)},
        )
    overlap = set(payload.symptom_ids).intersection(payload.absent_symptom_ids)
    if overlap:
        raise HTTPException(
            status_code=422,
            detail={"message": "A symptom cannot be both observed and not observed", "ids": sorted(overlap)},
        )

    result = rank_problems(payload.crop_id, payload.symptom_ids, payload.absent_symptom_ids)
    prediction_id = save_prediction(payload, result)
    return PredictionOutput(id=prediction_id, **result)


@app.get("/api/predictions/history")
def get_prediction_history(limit: int = 20) -> list[dict[str, object]]:
    if not 1 <= limit <= 100:
        raise HTTPException(status_code=422, detail="limit must be between 1 and 100")
    return list_history(limit)


@app.get("/api/predictions/{prediction_id}")
def get_prediction(prediction_id: int) -> dict[str, object]:
    prediction = get_history_item(prediction_id)
    if prediction is None:
        raise HTTPException(status_code=404, detail="Prediction not found")
    return prediction


app.mount("/", StaticFiles(directory=Path(__file__).resolve().parents[2] / "frontend", html=True), name="frontend")
