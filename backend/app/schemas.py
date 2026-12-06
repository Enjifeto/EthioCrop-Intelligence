"""Validated API request and response shapes."""

from pydantic import BaseModel, Field


class PredictionInput(BaseModel):
    crop_id: str = Field(min_length=1, max_length=40)
    symptom_ids: list[str] = Field(default_factory=list, max_length=30)
    absent_symptom_ids: list[str] = Field(default_factory=list, max_length=30)
    notes: str | None = Field(default=None, max_length=500)


class PredictionOutput(BaseModel):
    id: int
    status: str
    message: str
    results: list[dict[str, object]]
    limitations: list[str]
    next_steps: list[str]
