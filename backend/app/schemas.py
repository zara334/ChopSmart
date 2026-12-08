from typing import Literal

from pydantic import BaseModel, Field

Region = Literal["Nationwide", "North", "South-West", "South-East", "South-South"]
Course = Literal["main", "soup", "side", "snack", "breakfast"]


class Recipe(BaseModel):
    id: int
    name: str
    region: Region
    course: Course
    vegetarian: bool
    spice_level: int = Field(ge=1, le=3)
    prep_time_minutes: int
    description: str
    ingredients: list[str]
    steps: list[str]


class RecommendRequest(BaseModel):
    ingredients: list[str] = Field(min_length=1, examples=[["rice", "tomato", "onion"]])
    region: Region | None = None
    course: Course | None = None
    vegetarian: bool = False
    max_time: int | None = Field(default=None, gt=0, description="Maximum prep time in minutes")
    limit: int = Field(default=5, ge=1, le=26)


class RecommendationOut(BaseModel):
    recipe: Recipe
    score: float
    matched: list[str]
    missing: list[str]


class RecommendResponse(BaseModel):
    results: list[RecommendationOut]
