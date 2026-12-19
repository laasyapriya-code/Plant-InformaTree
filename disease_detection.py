
from pathlib import Path
import json
import numpy as np
import tensorflow as tf
from PIL import Image

# Find the model files
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "plant_disease_model.keras"
CLASS_PATH = BASE_DIR / "models" / "class_names.json"

# Load the trained model
model = tf.keras.models.load_model(MODEL_PATH)

# Load class names
with open(CLASS_PATH, "r") as file:
    class_names = json.load(file)


def predict_disease(image, top_k=3):
    # Convert image to RGB and resize
    image = image.convert("RGB").resize((160, 160))

    # Convert image into an array
    image_array = np.asarray(image, dtype=np.float32)

    # Apply MobileNetV2 preprocessing
    image_array = tf.keras.applications.mobilenet_v2.preprocess_input(
        image_array
    )

    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)

    # Get predictions
    predictions = model.predict(image_array, verbose=0)[0]

    # Find top predictions
    indices = np.argsort(predictions)[::-1][:top_k]

    results = []

    for index in indices:
        results.append({
            "label": class_names[index],
            "confidence": float(predictions[index])
        })

    return results
