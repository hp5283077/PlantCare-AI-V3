
from pathlib import Path
import tensorflow as tf
import keras

print("=" * 50)
print("PlantCare AI V3 - Model Verification")
print("=" * 50)

BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = (
    BASE_DIR / "models" /
    "PlantCare_AI_V3_Hybrid_Best.keras"
)

print("TensorFlow:", tf.__version__)
print("Keras:", keras.__version__)
print("Model path:", MODEL_PATH)

if not MODEL_PATH.is_file():
    raise FileNotFoundError("Model file not found!")

print("\nLoading trained model...")

model = keras.models.load_model(
    MODEL_PATH,
    compile=False
)

print("\nModel loaded successfully!")
print("Model name:", model.name)
print("Input shape:", model.input_shape)
print("Output shape:", model.output_shape)
print("Total parameters:", model.count_params())

print("=" * 50)
print("Local model verification completed!")
print("=" * 50)
