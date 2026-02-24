# frontend/app.py

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from backend.predictor import load_model
from backend.utils import get_class_names , STAGE_3_TO_STAGE_2, STAGE_2_TO_STAGE_1
from backend.preprocessing import preprocess_image
import numpy as np
from PIL import Image, UnidentifiedImageError

app = FastAPI(title="Smart Waste Classification API")
app.mount("/assets", StaticFiles(directory="frontend/assets"), name="assets")

# Load model and class names
model = load_model()
class_names = get_class_names()

@app.get("/", response_class=HTMLResponse)
async def index():
    with open("frontend/index.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        image = Image.open(file.file).convert("RGB")
    except UnidentifiedImageError:
        raise HTTPException(status_code=400, detail="Invalid image file")
    
    processed_image = preprocess_image(image)
    predictions = model.predict(processed_image)
    predicted_index = int(np.argmax(predictions))
    predicted_label = class_names[predicted_index]  # fixed
    confidence = float(np.max(predictions))

    return {
       "predicted_label": predicted_label,
        "stage3": predicted_label,
        "stage2": STAGE_3_TO_STAGE_2.get(predicted_label, "Unknown"),
        "stage1": STAGE_2_TO_STAGE_1.get(STAGE_3_TO_STAGE_2.get(predicted_label, ""), "Unknown"),
        "confidence": confidence
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)