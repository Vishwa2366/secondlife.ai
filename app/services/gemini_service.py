import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

# Load environmental variables
load_dotenv()

# Configure the Gemini API client safely
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from the environment configuration.")

genai.configure(api_key=api_key)

async def analyze_waste_image(image_bytes: bytes) -> dict:
    """
    Analyzes an uploaded image bytes object using gemini-1.5-flash
    and forces a strict structured JSON response match.
    """
    # 1. Initialize the correct up-to-date multimodal engine
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    # 2. Craft a precise prompt directing Gemini to return structured data
    prompt = """
    You are an expert sustainability AI. Analyze this image of a waste item and return a strict JSON response.
    Do not wrap the response in markdown code blocks like ```json ... ```. Just return raw JSON.
    
    The JSON structure must match this exact dictionary format:
    {
        "material": "String (e.g., Plastic PET, Cardboard, Glass)",
        "condition": "String (e.g., Crushed, Clean, Torn)",
        "track": "String (Must be exactly one of: UPCYCLE, REPAIR, RECYCLE)",
        "project_name": "String (A creative DIY project name)",
        "steps": ["Step 1...", "Step 2...", "Step 3..."],
        "weight_g": 150
    }
    """
    
    # 3. Structure the multimodal payload containing the file data
    image_part = {
        "mime_type": "image/jpeg",  # Automatically adapts to standard uploads
        "data": image_bytes
    }
    
    try:
        # 4. Request generation from the model
        response = model.generate_content([prompt, image_part])
        
        # Clean any accidental whitespace or markdown formatting out of the raw text
        clean_text = response.text.strip().replace("```json", "").replace("```", "")
        return json.loads(clean_text)
        
    except Exception as e:
        print(f"Gemini Execution Error: {str(e)}")
        raise e