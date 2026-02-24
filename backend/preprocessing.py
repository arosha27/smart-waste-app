# backend/preprocessing.py
import numpy as np
import cv2
from tensorflow.keras.applications.resnet50 import preprocess_input
from PIL import Image
from backend.config import IMG_SIZE

def preprocess_image(image: Image.Image):
    image = image.convert("RGB")
    image = np.array(image)
    image = cv2.resize(image, (IMG_SIZE, IMG_SIZE))
    image = preprocess_input(image)
    image = np.expand_dims(image, axis=0)
    return image