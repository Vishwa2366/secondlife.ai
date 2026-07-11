from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.gemini_service import analyze_waste_image
from app.database.session import get_db
from app.database.models import Item

router = APIRouter()

@router.post("/analyze")
async def analyze_uploaded_item(file: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
    # Read uploaded form multi-part image stream bytes
    contents = await file.read()
    
    # Process through our Gemini structured engine
    analysis_result = await analyze_waste_image(contents)
    
    return analysis_result