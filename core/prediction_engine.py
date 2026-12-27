from PIL import Image, ImageOps
if __package__:
    from .reliability import assess_reliability
else:
    from reliability import assess_reliability
from pathlib import Path
import json
import numpy as np
import tensorflow as tf
import keras
from PIL import Image, ImageOps
try:
    from .disease_database import get_disease_info
except ImportError:
    from disease_database import get_disease_info


BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    BASE_DIR / "models" /
    "PlantCare_AI_V3_Hybrid_Best.keras"
)

CLASS_PATH = (
    BASE_DIR / "config" /
    "hybrid_index_to_class.json"
)


class PredictionEngine:

    def __init__(self):

        print("Loading PlantCare AI V3 model...")

        self.model = keras.models.load_model(
            MODEL_PATH,
            compile=False
        )

        with open(CLASS_PATH, "r", encoding="utf-8") as file:
            self.class_mapping = json.load(file)

        self.image_size = (224, 224)

        print("Prediction engine initialized successfully!")

    def preprocess_image(self, image_path):

        try:
            with Image.open(image_path) as image:
                image = ImageOps.exif_transpose(image)
                image = image.convert("RGB")
                image_array = np.array(
                    image, dtype=np.float32
                )

        except Exception as error:
            raise ValueError(
                f"Invalid image: {error}"
            ) from error

        image_array = tf.image.resize(
            image_array,
            self.image_size,
            method="bilinear",
            antialias=True
        )

        image_array = tf.expand_dims(
            image_array, axis=0
        )

        return image_array

    def predict(self, image_path):

        image = self.preprocess_image(image_path)

        predictions = self.model.predict(
            image,
            verbose=0
        )[0]

        if not np.isfinite(predictions).all():
            raise ValueError("Invalid model output")

        predicted_index = int(np.argmax(predictions))

        predicted_class = self.class_mapping[
            str(predicted_index)
        ]

        confidence = float(
            predictions[predicted_index]
        ) * 100

        if confidence >= 80:
            confidence_level = "High"

        elif confidence >= 60:
            confidence_level = "Moderate"

        else:
            confidence_level = "Uncertain"

        if predicted_class.startswith("Pepper"):
            plant = "Bell Pepper"

        elif predicted_class.startswith("Potato"):
            plant = "Potato"

        elif predicted_class.startswith("Tomato"):
            plant = "Tomato"

        else:
            plant = "Unknown"

        if confidence < 60:
            health_status = "Uncertain"

        elif predicted_class.lower().endswith("healthy"):
            health_status = "Healthy"

        else:
            health_status = "Diseased"

        top_indices = np.argsort(predictions)[-3:][::-1]

        top_predictions = []

        for index in top_indices:

            top_predictions.append({
                "class": self.class_mapping[str(index)],
                "confidence": round(
                    float(predictions[index]) * 100, 2
                )
            })


        reliability = assess_reliability(top_predictions)

        if not reliability["prediction_accepted"]:
            health_status = "Uncertain"

            disease_info = {
                "plant": "Uncertain",
                "disease": "Uncertain",
                "status": "Uncertain",
                "cause": "Unknown",
                "description": (
                    "The AI model is not sufficiently "
                    "confident about this prediction."
                ),
                "symptoms": [],
                "treatment": [
                    "Upload a clearer image of a single leaf.",
                    "Consult an agricultural expert."
                ],
                "prevention": []
            }

        else:
            disease_info = get_disease_info(predicted_class)

        return {
            "plant": plant,
            "predicted_class": predicted_class,
            "health_status": health_status,
            "confidence": round(confidence, 2),
            "confidence_level": reliability["reliability_level"],
            "top_predictions": top_predictions,
            "reliability": reliability,
            "disease_info": disease_info
        }



if __name__ == "__main__":
    engine = PredictionEngine()

    image_path = BASE_DIR / "assets" / "test_leaf.jpg"

    result = engine.predict(image_path)

    print("\n" + "=" * 50)
    print("PLANTCARE AI V3 - PREDICTION RESULT")
    print("=" * 50)

    print(json.dumps(result, indent=4))

    print("=" * 50)
    print("Prediction engine test completed!")
