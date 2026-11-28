import base64
import io
import os
from dotenv import load_dotenv
from fastapi import APIRouter, File, HTTPException, UploadFile
from groq import Groq
from PIL import Image

# 1. .env file se chupke se API Key nikaalo
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 2. APIRouter banaya (Video 62 Concept)
router = APIRouter(prefix="/api/v1", tags=["Medicine Scanner"])


@router.post("/scan-medicine")
async def scan_medicine(file: UploadFile = File(...)):

    # --- STEP A: IMAGE VALIDATION (Video 72 Secret) ---
    if file.content_type not in ["image/jpeg", "image/png", "image/webp"]:
        raise HTTPException(
            status_code=400,
            detail="Bhai, sirf JPG ya PNG photo hi upload karo!",
        )

    image_bytes = await file.read()

    # Check karo ki photo corrupt ya nakli toh nahi hai
    try:
        img = Image.open(io.BytesIO(image_bytes))
        img.verify()
    except Exception:
        raise HTTPException(
            status_code=400, detail="Ye photo kharab (Corrupt) hai!"
        )

    # --- STEP B: PHOTO KO BASE64 MEIN BADALNA ---
    # Groq ko photo bhejne ke liye use text string (base64) mein pack karna padta hai
    base64_image = base64.b64encode(image_bytes).decode("utf-8")

    # --- STEP C: GROQ AI VISION CALL (With Try-Except Fallback) ---
    prompt = """
    Tum ek expert Indian Pharmacist ho. Is dawa (medicine) ki photo ko dhyan se dekho aur आसान Hinglish mein batao:
    1. 💊 **Dawa ka Naam & Composition** (Salt kya hai?)
    2. 🎯 **Kis kaam aati hai?** (Uses - Jaise bukhar, dard, gas)
    3. ⚠️ **Side Effects & Savdhani** (Kya dhyan rakhna chahiye?)
    4. 🩺 **Disclaimer:** Hamesha likho ki 'Doctor se pooch kar hi dawa lein.'
    Agar photo mein dawa nahi hai, toh pyar se mana kar do.
    """

    try:
        response = client.chat.completions.create(
            # Groq ka latest free Vision Model (Jo photo dekh sakta hai)
            model="qwen/qwen3.8-27b",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            },
                        },
                    ],
                }
            ],
            temperature=0.3,  # Kam rakha taaki AI tukka na maare, sahi jankari de
        )

        ai_answer = response.choices[0].message.content
        return {
            "status": "success",
            "medicine_info": ai_answer,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Groq AI Error: {str(e)}")