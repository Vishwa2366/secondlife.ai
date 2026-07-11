from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings

app = FastAPI(
    title="SecondLife AI Engine",
    description="Backend engine mapping waste items to circular economy tracks using Gemini AI",
    version="1.0.0"
)

# Enable CORS so your Next.js frontend can communicate with this API without cross-origin blocks
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Open to all origins for hackathon ease
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root_health_check():
    return {
        "status": "healthy",
        "project": "SecondLife AI",
        "engine": "FastAPI"
    }

# Note: Routers for items, locations, and users will be registered below as we build them.

# Add these imports at the top of backend/app/main.py
from app.api import items, locations, users
from app.database.session import engine, Base

# Add an event listener to auto-build local database files instantly on startup
@app.on_event("startup")
async def startup_event():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Register the routes cleanly under API prefixes
app.include_router(items.router, prefix="/api/v1/items", tags=["Items Engine"])
app.include_router(locations.router, prefix="/api/v1/locations", tags=["Geospatial Engine"])
app.include_router(users.router, prefix="/api/v1/users", tags=["Gamification Engine"])