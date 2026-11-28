from fastapi import FastAPI
from routes.medicine_route import router as medicine_router

app = FastAPI(
    title="💊 Sanjeevani Vision AI",
    description="Upload Medicine Image & Know Everything About It!",
)

# Apne medicine router ko main app ke sath jod diya
app.include_router(medicine_router)


@app.get("/")
def home():
    return {
        "message": "Sanjeevani Vision Backend Chalu Hai! /docs par jaakar test karein."
    }