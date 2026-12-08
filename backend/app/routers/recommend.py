from functools import lru_cache

from fastapi import APIRouter, Depends, HTTPException, Query

from app.models.recommender import Recommender, normalise
from app.schemas import Course, Recipe, RecommendRequest, RecommendResponse, Region

router = APIRouter(prefix="/api", tags=["recipes"])


@lru_cache
def get_recommender() -> Recommender:
    return Recommender.from_file()


@router.get("/recipes", response_model=list[Recipe])
def list_recipes(
    ingredient: str | None = Query(None, description="Only recipes containing this ingredient"),
    region: Region | None = None,
    course: Course | None = None,
    rec: Recommender = Depends(get_recommender),
):
    recipes = rec.recipes
    if ingredient:
        needle = normalise(ingredient)
        recipes = [r for r in recipes if any(needle in i for i in r["ingredients"])]
    if region:
        recipes = [r for r in recipes if r["region"] == region]
    if course:
        recipes = [r for r in recipes if r["course"] == course]
    return recipes


@router.get("/recipes/{recipe_id}", response_model=Recipe)
def get_recipe(recipe_id: int, rec: Recommender = Depends(get_recommender)):
    for r in rec.recipes:
        if r["id"] == recipe_id:
            return r
    raise HTTPException(status_code=404, detail="Recipe not found")


@router.get("/ingredients", response_model=list[str])
def list_ingredients(rec: Recommender = Depends(get_recommender)):
    return rec.all_ingredients()


@router.post("/recommend", response_model=RecommendResponse)
def recommend(req: RecommendRequest, rec: Recommender = Depends(get_recommender)):
    results = rec.recommend(
        req.ingredients,
        region=req.region,
        course=req.course,
        vegetarian=req.vegetarian,
        max_time=req.max_time,
        limit=req.limit,
    )
    return {"results": [r.__dict__ for r in results]}
