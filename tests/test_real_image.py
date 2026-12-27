from pathlib import Path
import tensorflow as tf
import keras
import numpy as np
import json

ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = ROOT / "models" / "PlantCare_AI_V3_Hybrid_Best.keras"

CLASS_PATH = ROOT / "config" / "hybrid_index_to_class.json"

IMAGE_PATH = ROOT / "assets" / "test_leaf.jpg"

print("PlantCare AI V3 - Real Image Testing")
print("=" * 50)

if not IMAGE_PATH.is_file():
    raise FileNotFoundError(
        f"Test image not found: {IMAGE_PATH}"
    )

model = keras.models.load_model(
    MODEL_PATH,
    compile=False
)

with open(CLASS_PATH, encoding="utf-8") as f:
    class_mapping = json.load(f)

# Load image in RGB format
image = tf.io.read_file(str(IMAGE_PATH))

image = tf.io.decode_image(
    image,
    channels=3,
    expand_animations=False
)

# Resize image
image = tf.image.resize(
    image,
    (224, 224),
    method="bilinear",
    antialias=True
)

image = tf.cast(image, tf.float32)

# Add batch dimension
image = tf.expand_dims(image, axis=0)

print("Image shape:", image.shape)
print("Pixel minimum:", float(tf.reduce_min(image)))
print("Pixel maximum:", float(tf.reduce_max(image)))

# Generate prediction
predictions = model.predict(
    image,
    verbose=0
)[0]

predicted_index = int(np.argmax(predictions))

predicted_class = class_mapping[str(predicted_index)]

confidence = float(predictions[predicted_index]) * 100

print("\nPREDICTION RESULT")
print("=" * 50)

print("Predicted class:", predicted_class)
print(f"Confidence score: {confidence:.2f}%")

# Top 3 predictions
top_indices = np.argsort(predictions)[-3:][::-1]

print("\nTOP 3 PREDICTIONS")

for rank, index in enumerate(top_indices, start=1):
    disease = class_mapping[str(index)]
    score = float(predictions[index]) * 100

    print(f"{rank}. {disease}: {score:.2f}%")

print("=" * 50)
print("Real image testing completed!")