from pathlib import Path
import keras
import numpy as np
import json

ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = ROOT / "models" / "PlantCare_AI_V3_Hybrid_Best.keras"

CLASS_PATH = ROOT / "config" / "hybrid_index_to_class.json"

print("PlantCare AI V3 - Prediction Verification")
print("=" * 50)

model = keras.models.load_model(
    MODEL_PATH,
    compile=False
)

with open(CLASS_PATH, encoding="utf-8") as f:
    class_mapping = json.load(f)

print("Model loaded successfully!")
print("Total classes:", len(class_mapping))

# Create a synthetic test image
test_image = np.full(
    (1, 224, 224, 3),
    128,
    dtype=np.float32
)

print("\nRunning test prediction...")

predictions = model.predict(
    test_image,
    verbose=0
)

print("Prediction shape:", predictions.shape)
print("Output sum:", np.sum(predictions))
print("All values finite:", np.isfinite(predictions).all())

predicted_index = int(np.argmax(predictions[0]))

print("Predicted index:", predicted_index)
print("Predicted class:", class_mapping[str(predicted_index)])

print("=" * 50)
print("Prediction test completed!")