from fastapi.testclient import TestClient

from app.main import app
from app.models.recommender import Recommender

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_list_recipes_and_filter():
    all_recipes = client.get("/api/recipes").json()
    assert len(all_recipes) > 20
    north = client.get("/api/recipes", params={"region": "North"}).json()
    assert north and all(r["region"] == "North" for r in north)


def test_get_recipe_404():
    assert client.get("/api/recipes/9999").status_code == 404


def test_jollof_ingredients_rank_jollof_first():
    resp = client.post(
        "/api/recommend",
        json={"ingredients": ["rice", "tomato", "red bell pepper", "tomato paste", "onion"]},
    )
    assert resp.status_code == 200
    results = resp.json()["results"]
    assert results[0]["recipe"]["name"] == "Jollof Rice"


def test_egusi_ranks_egusi_soup_first():
    results = Recommender.from_file().recommend(["egusi", "palm oil", "spinach"])
    assert results[0].recipe["name"] == "Egusi Soup"
    assert "ground egusi" in results[0].matched


def test_vegetarian_filter():
    results = Recommender.from_file().recommend(["beans", "onion", "pepper"], vegetarian=True)
    assert results and all(r.recipe["vegetarian"] for r in results)


def test_staples_never_missing():
    results = Recommender.from_file().recommend(["ripe plantain"])
    dodo = next(r for r in results if r.recipe["name"].startswith("Dodo"))
    assert dodo.missing == []


def test_empty_ingredients_rejected():
    assert client.post("/api/recommend", json={"ingredients": []}).status_code == 422
