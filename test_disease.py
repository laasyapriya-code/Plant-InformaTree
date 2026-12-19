
from PIL import Image
from disease_detection import predict_disease

image_paths = [
    "plant1.jpg",
    "plant2.jpg",
    "plant3.jpg"
]

for image_path in image_paths:
    print("\nIMAGE:", image_path)

    image = Image.open(image_path)
    results = predict_disease(image)

    for result in results:
        print(
            result["label"],
            "->",
            round(result["confidence"] * 100, 2),
            "%"
        )
