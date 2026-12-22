from fastapi import FastAPI

from backend.app.routers.auth import router as auth_router
from backend.app.routers.users import router as users_router


app = FastAPI(
    title="AIRBNB : AI Trip War Room",
    description="Collaborative Group Itinerary and Real-Time Logistics Platform",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to AI Trip War Room",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(auth_router)
app.include_router(users_router)
