from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "recipes.json"

# Assumed to be in every kitchen, so never reported as "missing".
STAPLES = {"salt", "water", "vegetable oil", "bouillon cube"}

# Map common alternative names to the names used in the dataset.
SYNONYMS = {
    "pepper": "scotch bonnet pepper",
    "scotch bonnet": "scotch bonnet pepper",
    "ata rodo": "scotch bonnet pepper",
    "tatashe": "red bell pepper",
    "tomatoes": "tomato",
    "onions": "onion",
    "rice": "long grain rice",
    "beans": "black-eyed beans",
    "plantain": "ripe plantain",
    "crayfish": "ground crayfish",
    "egusi": "ground egusi",
    "ogbono": "ground ogbono",
    "maggi": "bouillon cube",
    "knorr": "bouillon cube",
    "stockfish": "stock fish",
    "groundnuts": "groundnut",
    "peanut": "groundnut",
    "peanuts": "groundnut",
    "eggs": "egg",
    "chicken": "chicken stock",
    "locust beans": "iru",
    "pumpkin leaves": "ugu leaves",
    "ugu": "ugu leaves",
}

TOKEN_PATTERN = r"[a-z]+(?:-[a-z]+)*"

W_SIMILARITY = 0.6
W_COVERAGE = 0.4


def normalise(ingredient: str) -> str:
    text = re.sub(r"\s+", " ", ingredient.strip().lower())
    return SYNONYMS.get(text, text)


def _has(user_items: set[str], ingredient: str) -> bool:
    if ingredient in user_items:
        return True
    return any(re.search(rf"\b{re.escape(item)}\b", ingredient) for item in user_items)


@dataclass
class Recommendation:
    recipe: dict
    score: float
    matched: list[str]
    missing: list[str]


class Recommender:
    def __init__(self, recipes: list[dict]):
        self.recipes = recipes
        self.vectorizer = TfidfVectorizer(token_pattern=TOKEN_PATTERN)
        docs = [" ".join(r["ingredients"]) for r in recipes]
        self.matrix = self.vectorizer.fit_transform(docs)

    @classmethod
    def from_file(cls, path: Path = DATA_PATH) -> "Recommender":
        with open(path, encoding="utf-8") as f:
            return cls(json.load(f))

    def all_ingredients(self) -> list[str]:
        return sorted({i for r in self.recipes for i in r["ingredients"]})

    def recommend(
        self,
        ingredients: list[str],
        *,
        region: str | None = None,
        course: str | None = None,
        vegetarian: bool = False,
        max_time: int | None = None,
        limit: int = 5,
    ) -> list[Recommendation]:
        user_items = {normalise(i) for i in ingredients if i.strip()}
        if not user_items:
            return []

        query = self.vectorizer.transform([" ".join(user_items)])
        sims = cosine_similarity(query, self.matrix).ravel()

        results: list[Recommendation] = []
        for idx, recipe in enumerate(self.recipes):
            if region and recipe["region"].lower() != region.lower():
                continue
            if course and recipe["course"].lower() != course.lower():
                continue
            if vegetarian and not recipe["vegetarian"]:
                continue
            if max_time and recipe["prep_time_minutes"] > max_time:
                continue

            key_ingredients = [i for i in recipe["ingredients"] if i not in STAPLES]
            matched = [i for i in key_ingredients if _has(user_items, i)]
            missing = [i for i in key_ingredients if i not in matched]
            if not matched:
                continue

            coverage = len(matched) / len(key_ingredients) if key_ingredients else 0.0
            score = W_SIMILARITY * float(sims[idx]) + W_COVERAGE * coverage
            results.append(Recommendation(recipe, round(score, 4), matched, missing))

        results.sort(key=lambda r: (-r.score, len(r.missing)))
        return results[:limit]
