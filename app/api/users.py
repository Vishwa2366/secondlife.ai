from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from pydantic import BaseModel
from app.database.session import get_db
from app.database.models import User

router = APIRouter()

class UpdateImpactRequest(BaseModel):
    user_id: int
    points_to_add: int
    co2_to_add: float

@router.get("/profile/{user_id}")
async def get_user_profile(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        # Auto-provision a default user context for seamless testing
        user = User(id=user_id, name="Eco Pioneer", points=120, co2_saved=14.5)
        db.add(user)
        await db.commit()
        
    return {"id": user.id, "name": user.name, "points": user.points, "co2_saved_kg": user.co2_saved}

@router.post("/profile/update-impact")
async def update_user_impact(payload: UpdateImpactRequest, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id == payload.user_id))
    user = result.scalar_one_or_none()
    if user:
        user.points += payload.points_to_add
        user.co2_saved += payload.co2_to_add
        await db.commit()
    return {"status": "success", "current_points": user.points if user else 0}