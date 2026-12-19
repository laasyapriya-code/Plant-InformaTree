from pathlib import Path
import numpy as np
import tensorflow as tf
import json


BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "plant_disease_model.keras"
CLASS_PATH = BASE_DIR / "models" / "class_names.json"

# Load the trained model
model = tf.keras.models.load_model(MODEL_PATH)

# Load the class names
with open(CLASS_PATH, "r") as file:
    class_names = json.load(file)


def identify_plant(image, top_k=3):
    """
    Identify the plant category from an uploaded image.

    Returns the top predictions with confidence scores.
    """

    image = image.convert("RGB").resize((160, 160))

    image_array = np.asarray(image, dtype=np.float32)

    image_array = tf.keras.applications.mobilenet_v2.preprocess_input(
        image_array
    )

    image_array = np.expand_dims(image_array, axis=0)

    predictions = model.predict(image_array, verbose=0)[0]

    indices = np.argsort(predictions)[::-1][:top_k]

    results = []

    for index in indices:

        label = class_names[index]

        plant_name = label.split("___")[0].replace("_", " ")

        results.append({
            "plant_name": plant_name,
            "label": label,
            "confidence": float(predictions[index])
        })

    return results
