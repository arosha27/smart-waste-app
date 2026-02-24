# backend/predictor.py

import tensorflow as tf
from backend.config import MODEL_PATH
from backend.utils import STAGE_3_TO_STAGE_2, STAGE_2_TO_STAGE_1

def load_model():
    model = tf.keras.models.load_model(MODEL_PATH)
    return model

def predict_image(model, image_array, class_names):
    preds = model.predict(image_array)
    predicted_index = int(preds.argmax())
    predicted_label = class_names[predicted_index]
    confidence = float(preds.max())
    
    stage2 = STAGE_3_TO_STAGE_2.get(predicted_label, "Unknown")
    stage1 = STAGE_2_TO_STAGE_1.get(stage2, "Unknown")
    
    return {"stage3": predicted_label, "stage2": stage2, "stage1": stage1, "confidence": confidence}