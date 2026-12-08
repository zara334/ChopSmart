from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import recommend

app = FastAPI(
    title="ChopSmart API",
    description="Content-based Nigerian recipe recommender.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(recommend.router)


@app.get("/health")
def health():
    return {"status": "ok"}
