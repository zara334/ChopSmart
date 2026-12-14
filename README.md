<div align="center">

# 🍲 ChopSmart

### *"Wetin I go chop today?"* — answered by machine learning.

Tell ChopSmart what's in your kitchen, and it tells you which Nigerian dish to cook.
No more staring into the fridge. No more "there's nothing to eat" when there's clearly egusi in the cupboard.

![Vue 3](https://img.shields.io/badge/Vue_3-42b883?style=for-the-badge&logo=vuedotjs&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

</div>

---

## What is this?

ChopSmart is an AI-powered recipe recommender for Nigerian cuisine. Type in the ingredients you have, like *rice, tomato, onion, pepper*, and it ranks dishes by how well they match. For each one it shows:

- ✅ **What you already have**
- 🛒 **What you still need to buy** (or borrow from your neighbour)
- 🌶️ **How spicy it is**, from 🌶️ to 🌶️🌶️🌶️
- ⏱️ **How long it takes**, so you know if it's a Tuesday-night dish or a Sunday project
- 📜 **Step-by-step method**

I built it as a personal portfolio project to put the machine learning from my degree into practice on something I care about: **Nigerian food**.

---

## See it in action

<div align="center">
  <img width="962" alt="ChopSmart screenshot 1" src="https://github.com/user-attachments/assets/ad72a837-89b6-4641-9ab1-27af09196daf" />
  <br /><br />
  <img width="1138" alt="ChopSmart screenshot 2" src="https://github.com/user-attachments/assets/0e731b64-0c13-4cf7-8d6b-02cd80c41269" />
</div>

---

## Features

| | |
| --- | --- |
| 🧠 **Smart matching** | A content-based ML model that knows egusi tells you more about a dish than onion does |
| 🗺️ **Region filter** | North, South-West, South-East, South-South, or Nationwide classics |
| 🍽️ **Course filter** | Mains, soups, sides, snacks and breakfast |
| 🥬 **Vegetarian mode** | Only meat-free dishes |
| ⏱️ **Time filter** | "I'm hungry NOW" mode: set a maximum cooking time |
| 🗣️ **Speaks Naija** | Understands *tatashe*, *ata rodo*, *ugu*, *maggi*, *locust beans* and more |
| 🧂 **Kitchen-staple aware** | It won't tell you to go buy salt. You have salt. |

---

## What's on the menu?

26 dishes from across Nigeria, including:

> **Jollof Rice** (the undisputed champion 🏆) · **Egusi Soup** · **Efo Riro** · **Ayamase** · **Banga Soup** · **Ogbono Soup** · **Okra Soup** · **Edikang Ikong** · **Afang Soup** · **Ofe Onugbu** · **Pepper Soup** · **Suya** · **Nkwobi** · **Abacha** · **Tuwo Shinkafa with Miyan Kuka** · **Masa** · **Moi Moi** · **Akara** · **Ewa Agoyin** · **Asaro** · **Beans Porridge** · **Nigerian Fried Rice** · **Dodo** · **Gizdodo** · **Puff Puff** · **Chin Chin**

---

## How the "smart" part works

ChopSmart uses a **content-based recommender** built with scikit-learn:

1. **Every recipe becomes a vector.** Each recipe's ingredient list goes through a **TF-IDF vectorizer**. That means *rare, distinctive* ingredients (egusi, ogbono, iru, kuka) get a high weight, and ingredients that show up everywhere (onion, pepper 👀) get a lower one.
2. **Your pantry becomes a vector too.** Your ingredients are cleaned up first (so "maggi" becomes "bouillon cube") and then vectorised the same way.
3. **Then the scoring:**

```
score = 0.6 × cosine similarity   (how alike your pantry and the recipe are)
      + 0.4 × ingredient coverage (what share of the recipe you already have)
```

4. **Filters get applied** (region, course, vegetarian, time), and the top matches come back.

So if you type `egusi, palm oil, spinach, beef`, you get **Egusi Soup** at the top, not just whatever happens to use onions.

---

## Project structure

```
chopsmart/
├── backend/  # FastAPI + scikit-learn
│   ├── app/
│   │   ├── main.py # API entry point
│   │   ├── schemas.py # Request/response models
│   │   ├── data/recipes.json # The recipe collection
│   │   ├── models/recommender.py# The ML recommender
│   │   └── routers/recommend.py # API endpoints
│   └── tests/ # pytest suite
└── frontend/# Vue 3 + Vite
    └── src/
        ├── views/HomeView.vue
        └── components/
            ├── IngredientForm.vue
            └── RecipeCard.vue
```

---

## Getting started

### What you need
- Python 3.10+
- Node.js 20+ and npm

### 1. Fire up the backend (the kitchen )

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate # macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

The API is now live at **http://localhost:8000**. Visit **http://localhost:8000/docs** for interactive API docs.

### 2. Fire up the frontend (the dining room)

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:5173** and start cooking! 

### 3. Run the tests

```bash
cd backend
pytest
```

---

## API

| Method | Endpoint | What it does |
| --- | --- | --- |
| `POST` | `/api/recommend` | Send your ingredients, get ranked recipes back |
| `GET` | `/api/recipes` | Browse recipes (filter by `ingredient`, `region`, `course`) |
| `GET` | `/api/recipes/{id}` | Get one recipe |
| `GET` | `/api/ingredients` | Every known ingredient (powers the autocomplete) |

**Example:**

```bash
curl -X POST http://localhost:8000/api/recommend \
  -H "Content-Type: application/json" \
  -d '{"ingredients": ["rice", "tomato", "onion", "pepper"], "vegetarian": false}'
```

---

## Roadmap

- [x] Recipe recommendation based on your ingredients
- [x] Filter by region, course, time and diet
- [ ] Browse-all-recipes page in the frontend
- [ ] More recipes (the jollof debate continues 🇳🇬 vs 🇬🇭)
- [ ] Improve recommendation accuracy with more features (taste profile, cooking method)
- [ ] User accounts and saved favourites 
- [ ] Deploy to AWS 

---

##  Why I built this

I wanted a project that combined my love of Nigerian food with real machine learning practice beyond coursework. ChopSmart is both a portfolio piece and my ongoing playground for learning, and every new feature makes me hungry.

---

## 📄 License

MIT. Feel free to fork it, but if you make jollof with it, save me a plate. 

<div align="center">

</div>
